"""Paso 2. Ajuste fino de MobileFaceNet con BUPT-Balancedface.

Qué hace:
  - Aparta 250 personas por grupo (1000 en total) que no se usan al entrenar, para validar.
  - Muestrea las fotos de forma que los cuatro grupos pesen lo mismo en cada lote.
  - Inicializa cada clase de la cabeza ArcFace con el embedding medio que le da el modelo original
    (así la cabeza arranca sabiendo dónde está cada persona y no daña la red al empezar).
  - Fase 1 (--pasos-cabeza): solo aprende la cabeza. Fase 2: además aprenden las últimas
    --descongelar capas de la red, con tasa de aprendizaje baja y caída coseno.
  - Pérdida = ArcFace + lambda · (1 − coseno entre el embedding nuevo y el del modelo original).
    El segundo término evita que la red olvide lo que aprendió con WebFace600K.
  - Aumentación fotométrica: espejo, brillo y contraste, gamma y escala de grises.
  - Al final de cada época valida en LFW, CFP-FP y las personas apartadas (por grupo) y guarda
    salidas/epoca_XX.pt y salidas/registro.json. La época 0 es el modelo original.

Uso típico (GPU NVIDIA):   python 02_entrenar.py
Prueba corta: python 02_entrenar.py --personas 200 --max-pasos 50 --epocas 1 --validar-rapido --salidas salidas_prueba
"""
import argparse
import json
import math
import os
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI / "src"))
import cv2
import numpy as np
import torch
import torch.nn.functional as F
from torch.utils.data import DataLoader, Dataset, WeightedRandomSampler
from tqdm import tqdm

import evaluar
from modelo import ArcFace, congelar
from rec import GRUPOS, LectorRec, leer_lst, preparar, separar


def argumentos():
    p = argparse.ArgumentParser()
    p.add_argument("--datos", default=str(AQUI / "datos" / "balancedface"))
    p.add_argument("--salidas", default=str(AQUI / "salidas"))
    p.add_argument("--epocas", type=int, default=6)
    p.add_argument("--lote", type=int, default=256)
    p.add_argument("--lr-red", type=float, default=1e-4)
    p.add_argument("--lr-cabeza", type=float, default=1e-3)
    p.add_argument("--pasos-cabeza", type=int, default=2000, help="pasos iniciales en que solo aprende la cabeza")
    p.add_argument("--descongelar", type=int, default=11, help="últimas capas con pesos que aprenden; 0 = toda la red")
    p.add_argument("--lambda-dest", type=float, default=1.0, help="peso del término que mantiene cerca al modelo original")
    p.add_argument("--s", type=float, default=64.0)
    p.add_argument("--m", type=float, default=0.5)
    p.add_argument("--trabajadores", type=int, default=min(16, os.cpu_count() or 8), help="procesos que leen las fotos")
    p.add_argument("--personas", type=int, default=0, help="usar solo N personas de entrenamiento (pruebas)")
    p.add_argument("--max-pasos", type=int, default=0, help="cortar cada época a N pasos (pruebas)")
    p.add_argument("--validar-rapido", action="store_true", help="validar con pocas fotos (solo para pruebas)")
    p.add_argument("--semilla", type=int, default=0)
    return p.parse_args()


# --------------------------------------------------------------------------- datos
def aumentar(img, rng):
    if rng.random() < 0.5:
        img = img[:, ::-1]
    img = img.astype(np.float32)
    if rng.random() < 0.8:
        img = img * rng.uniform(0.7, 1.3) + rng.uniform(-25, 25)  # contraste y brillo
    img = np.clip(img, 0, 255)
    if rng.random() < 0.5:
        img = 255.0 * (img / 255.0) ** rng.uniform(0.6, 1.6)  # gamma: subexposición y sobreexposición
    if rng.random() < 0.1:
        img = np.repeat(cv2.cvtColor(img.astype(np.uint8), cv2.COLOR_BGR2GRAY)[..., None], 3, 2)
    return img.astype(np.uint8)


class Balancedface(Dataset):
    def __init__(self, carpeta, filas, etiquetas, aumentar_=True):
        self.lector, self.filas, self.etq, self.aum = LectorRec(carpeta), filas, etiquetas, aumentar_

    def __len__(self):
        return len(self.filas)

    def __getitem__(self, i):
        img = self.lector.imagen(int(self.filas[i]))
        if self.aum:
            img = aumentar(img, np.random.default_rng())
        return torch.from_numpy(preparar(img[None])[0]), int(self.etq[i])


# --------------------------------------------------------------------------- utilidades
@torch.no_grad()
def embeber(modelo, imgs_bgr, disp, lote=512):
    salida = []
    for i in range(0, len(imgs_bgr), lote):
        x = torch.from_numpy(preparar(imgs_bgr[i:i + lote])).to(disp)
        with torch.autocast(disp.type, enabled=disp.type == "cuda"):
            salida.append(F.normalize(modelo(x).float()).cpu())
    return torch.cat(salida).numpy()


def validar(modelo, val, disp):
    modelo.eval()
    res = {}
    for nombre in ("LFW", "CFPFP"):
        e = embeber(modelo, val[f"{nombre}_recortes"], disp)
        res[nombre] = evaluar.pares(e, val[f"{nombre}_a"], val[f"{nombre}_b"], val[f"{nombre}_mismo"])
    e = embeber(modelo, val["bf_imgs"], disp)
    res["Balancedface_apartadas"] = evaluar.grupos(e, val["bf_ids"], val["bf_grupos"])
    return res


@torch.no_grad()
def centros(maestro, carpeta, filas, etiquetas, clases, disp, args):
    """Embedding medio normalizado de cada persona según el modelo original (sin aumentación)."""
    suma = torch.zeros(clases, 512)
    cargador = DataLoader(Balancedface(carpeta, filas, etiquetas, aumentar_=False), batch_size=args.lote,
                          num_workers=args.trabajadores, shuffle=False)
    for x, y in tqdm(cargador, desc="centros de clase"):
        with torch.autocast(disp.type, enabled=disp.type == "cuda"):
            e = F.normalize(maestro(x.to(disp)).float()).cpu()
        suma.index_add_(0, y, e)
    return F.normalize(suma)


# --------------------------------------------------------------------------- principal
def main():
    args = argumentos()
    torch.manual_seed(args.semilla)
    disp = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    salidas = Path(args.salidas)
    salidas.mkdir(exist_ok=True)
    print("dispositivo:", disp, torch.cuda.get_device_name(0) if disp.type == "cuda" else "")

    # Datos
    ids, grupos = leer_lst(args.datos)
    filas_ent, filas_val = separar(ids, grupos)
    if args.personas:
        elegidas = np.random.default_rng(args.semilla).choice(np.unique(ids[filas_ent]), args.personas, replace=False)
        filas_ent = filas_ent[np.isin(ids[filas_ent], elegidas)]
    ids_ent = np.unique(ids[filas_ent])
    mapa = {int(p): k for k, p in enumerate(ids_ent)}
    etq = np.array([mapa[int(p)] for p in ids[filas_ent]])
    clases = len(ids_ent)
    print(f"entrenamiento: {len(filas_ent):,} fotos de {clases:,} personas; validación: {len(filas_val):,} fotos")

    lector = LectorRec(args.datos)
    val = dict(np.load(AQUI / "datos" / "validacion.npz"))
    if args.validar_rapido:  # primer fold de cada base (iguales y distintos) y 50 personas por grupo
        for n in ("LFW", "CFPFP"):
            sel = np.arange(600)
            for c in ("a", "b", "mismo"):
                val[f"{n}_{c}"] = val[f"{n}_{c}"][sel]
        filas_val = filas_val[np.isin(ids[filas_val], np.unique(ids[filas_val])[::5])]
    val["bf_imgs"] = np.stack([lector.imagen(int(f)) for f in tqdm(filas_val, desc="fotos apartadas")])
    val["bf_ids"], val["bf_grupos"] = ids[filas_val], grupos[filas_val]

    # Modelos
    maestro = torch.load(salidas / "mobilefacenet_original.pt", weights_only=False).to(disp).eval()
    for p in maestro.parameters():
        p.requires_grad = False
    alumno = torch.load(salidas / "mobilefacenet_original.pt", weights_only=False).to(disp).eval()
    entrenables = congelar(alumno, args.descongelar)
    print("capas que aprenden:", entrenables)

    registro = {"argumentos": vars(args), "capas_entrenables": entrenables, "personas_entrenamiento": clases,
                "fotos_entrenamiento": int(len(filas_ent)), "epocas": []}
    r0 = validar(alumno, val, disp)
    registro["epocas"].append({"epoca": 0, **r0})
    print("época 0 (original):", json.dumps(r0, ensure_ascii=False))

    cabeza = ArcFace(512, clases, args.s, args.m).to(disp)
    cabeza.peso.data = centros(maestro, args.datos, filas_ent, etq, clases, disp, args).to(disp)

    # Muestreo con el mismo peso para cada grupo
    g_ent = grupos[filas_ent]
    peso = 1.0 / np.bincount(g_ent, minlength=4)[g_ent]
    muestreador = WeightedRandomSampler(torch.from_numpy(peso), num_samples=len(filas_ent), replacement=True)
    cargador = DataLoader(Balancedface(args.datos, filas_ent, etq), batch_size=args.lote, sampler=muestreador,
                          num_workers=args.trabajadores, drop_last=True, pin_memory=disp.type == "cuda",
                          persistent_workers=args.trabajadores > 0)

    pasos_epoca = min(len(cargador), args.max_pasos) if args.max_pasos else len(cargador)
    total = pasos_epoca * args.epocas
    opt = torch.optim.AdamW([
        {"params": [p for p in alumno.parameters() if p.requires_grad], "lr": args.lr_red, "weight_decay": 1e-4},
        {"params": cabeza.parameters(), "lr": args.lr_cabeza, "weight_decay": 1e-4}])

    def factor_red(paso):  # 0 durante la fase de la cabeza, luego caída coseno
        if paso < args.pasos_cabeza:
            return 0.0
        t = (paso - args.pasos_cabeza) / max(1, total - args.pasos_cabeza)
        return 0.5 * (1 + math.cos(math.pi * min(t, 1.0)))

    def factor_cabeza(paso):
        return 0.5 * (1 + math.cos(math.pi * min(paso / max(1, total), 1.0)))

    sched = torch.optim.lr_scheduler.LambdaLR(opt, [factor_red, factor_cabeza])
    escalador = torch.amp.GradScaler(enabled=disp.type == "cuda")

    paso = 0
    for epoca in range(1, args.epocas + 1):
        inicio = time.time()
        suma = {"arcface": 0.0, "destilacion": 0.0, "acierto": 0.0}
        barra = tqdm(cargador, total=pasos_epoca, desc=f"época {epoca}")
        for k, (x, y) in enumerate(barra):
            if k >= pasos_epoca:
                break
            x, y = x.to(disp, non_blocking=True), y.to(disp, non_blocking=True)
            with torch.autocast(disp.type, enabled=disp.type == "cuda"):
                e = alumno(x).float()
                with torch.no_grad():
                    e0 = maestro(x).float()
                logits = cabeza(e, y)
                l_arc = F.cross_entropy(logits, y)
                l_dest = (1 - F.cosine_similarity(e, e0)).mean()
                perdida = l_arc + args.lambda_dest * l_dest
            opt.zero_grad(set_to_none=True)
            escalador.scale(perdida).backward()
            escalador.step(opt)
            escalador.update()
            sched.step()
            paso += 1
            suma["arcface"] += l_arc.item()
            suma["destilacion"] += l_dest.item()
            suma["acierto"] += (logits.argmax(1) == y).float().mean().item()
            barra.set_postfix(arc=f"{l_arc.item():.3f}", dest=f"{l_dest.item():.4f}")

        r = validar(alumno, val, disp)
        fila = {"epoca": epoca, "minutos": round((time.time() - inicio) / 60, 1),
                **{f"{c}_media": round(v / pasos_epoca, 4) for c, v in suma.items()}, **r}
        registro["epocas"].append(fila)
        torch.save(alumno.state_dict(), salidas / f"epoca_{epoca:02d}.pt")
        (salidas / "registro.json").write_text(json.dumps(registro, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"época {epoca}:", json.dumps(r, ensure_ascii=False))

    print("Listo. Siguiente paso: python 03_exportar.py")


if __name__ == "__main__":
    main()
