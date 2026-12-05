"""Simulación de identificación en conjunto abierto con las reglas de la app.

Réplica de:
  - FusionEmbeddings.kt: centroide, descarta capturas a más de mediana + 3·MAD, promedio, L2.
  - IdentityMatcher.kt / verify(): vecino más cercano por distancia coseno, acepta si
    distancia <= umbral y si (d2 - d1) / d2 >= margen (0,10) frente al segundo candidato.

Diferencia con la app: allá se fusionan 10 cuadros de video de una misma sesión; aquí se fusionan
fotos distintas de la persona (más variadas que cuadros seguidos).
"""
import numpy as np

MARGEN_APP = 0.10
UMBRALES_APP = {"Equilibrada": 0.84, "Estricta": 0.70}


def fusionar(embs: np.ndarray, k_mad=3.0):
    c = embs.mean(0); c /= np.linalg.norm(c)
    d = 1 - embs @ c
    med = np.median(d)
    utiles = d <= med + k_mad * np.median(np.abs(d - med))
    if utiles.sum() < max(2, round(len(embs) * 0.6)):
        return None
    v = embs[utiles].mean(0)
    return v / np.linalg.norm(v)


def decidir(consultas, galeria, umbral, margen=MARGEN_APP):
    """Devuelve el índice de galería aceptado por consulta, o -1 si la app diría 'desconocido'."""
    d = 1 - consultas @ galeria.T
    orden = np.argsort(d, axis=1)
    d1 = d[np.arange(len(d)), orden[:, 0]]
    acepta = d1 <= umbral
    if galeria.shape[0] > 1:
        d2 = d[np.arange(len(d)), orden[:, 1]]
        acepta &= np.where(d2 > 0, (d2 - d1) / np.maximum(d2, 1e-9), 0) >= margen
    return np.where(acepta, orden[:, 0], -1)


def simular(emb, persona, umbrales, tam_galeria=10, fotos_registro=3, extranos=50,
            repeticiones=200, semilla=0, valido=None, margen=MARGEN_APP):
    """emb: embeddings por imagen. persona: id por imagen. valido: máscara de imágenes que la app
    sí procesaría (rostro detectado y pose dentro de límites); las demás no se usan como consulta.

    Devuelve, por umbral, las tasas promedio sobre las repeticiones:
      tpir: consultas de personas registradas aceptadas con el nombre correcto
      fnir: consultas de personas registradas que quedaron como desconocido
      error_nombre: consultas de personas registradas aceptadas con OTRO nombre
      fpir: consultas de extraños aceptados con algún nombre
    """
    rng = np.random.default_rng(semilla)
    umbrales = sorted({round(float(u), 4) for u in umbrales})  # sin repetidos: se acumularían doble
    valido = np.ones(len(emb), bool) if valido is None else valido
    personas, conteo = np.unique(persona, return_counts=True)
    candidatas = personas[conteo >= fotos_registro + 1]
    acum = {u: np.zeros(4) for u in umbrales}
    for _ in range(repeticiones):
        reg = rng.choice(candidatas, tam_galeria, replace=False)
        galeria, consultas, verdad = [], [], []
        for g, p in enumerate(reg):
            idx = rng.permutation(np.where(persona == p)[0])
            plantilla = fusionar(emb[idx[:fotos_registro]])
            galeria.append(plantilla if plantilla is not None else emb[idx[0]])
            q = idx[fotos_registro:][valido[idx[fotos_registro:]]]
            consultas.append(emb[q]); verdad += [g] * len(q)
        otros = np.where(~np.isin(persona, reg) & valido)[0]
        ext = rng.choice(otros, extranos, replace=False)
        galeria = np.stack(galeria)
        cons = np.vstack(consultas + [emb[ext]])
        verdad = np.array(verdad + [-1] * extranos)
        reg_mask = verdad >= 0
        for u in umbrales:
            dec = decidir(cons, galeria, u, margen)
            acum[u] += [(dec[reg_mask] == verdad[reg_mask]).mean(), (dec[reg_mask] == -1).mean(),
                        ((dec[reg_mask] >= 0) & (dec[reg_mask] != verdad[reg_mask])).mean(),
                        (dec[~reg_mask] >= 0).mean()]
    return {float(u): dict(zip(("tpir", "fnir", "error_nombre", "fpir"), (v / repeticiones).tolist()))
            for u, v in acum.items()}


def fpir_extranos(emb, umbrales, tam_galeria=10, extranos=200, repeticiones=200, semilla=0, margen=MARGEN_APP):
    """FPIR cuando registrados y extraños son del mismo grupo demográfico (FairFace, sin identidades).

    Cada registrado se representa con una sola foto (FairFace no tiene varias fotos por persona) y los
    extraños son otras fotos del mismo grupo. Es el caso exigente: el extraño se parece en grupo a
    los registrados.
    """
    rng = np.random.default_rng(semilla)
    umbrales = sorted({round(float(u), 4) for u in umbrales})
    acum = np.zeros(len(umbrales))
    for _ in range(repeticiones):
        idx = rng.choice(len(emb), tam_galeria + extranos, replace=False)
        galeria, cons = emb[idx[:tam_galeria]], emb[idx[tam_galeria:]]
        acum += [(decidir(cons, galeria, u, margen) >= 0).mean() for u in umbrales]
    return dict(zip(umbrales, (acum / repeticiones).tolist()))
