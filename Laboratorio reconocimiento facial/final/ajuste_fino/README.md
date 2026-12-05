# Ajuste fino de MobileFaceNet con BUPT-Balancedface

Carpeta autocontenida para entrenar en otro equipo. Se copia completa, sin `.venv`.

## Objetivo

Ajustar el MobileFaceNet de la app (w600k_mbf de InsightFace) con datos balanceados por grupo para
que confunda menos a personas distintas **dentro** de cada grupo, sobre todo en el que peor está,
sin empeorar en LFW ni en CFP-FP. La evaluación definitiva (FairFace por grupo, con atención a los
grupos latino y afrodescendiente, y la calibración del umbral) se hace después en el PC del
laboratorio con el ONNX que sale de aquí.

## Contenido

| Ruta | Qué es |
|---|---|
| `datos/balancedface/` | BUPT-Balancedface en formato rec de InsightFace (112×112 ya alineado), con `train_balancedface.lst` (identidad y grupo de cada foto). **Licencia solo de investigación: no compartir ni subir a ningún sitio público.** |
| `datos/validacion.npz` | Recortes alineados de LFW y CFP-FP con sus pares oficiales (lo generó `00_preparar_validacion.py`) |
| `modelos/mobilefacenet_w600k_mbf.onnx` | Modelo original |
| `00_preparar_validacion.py` | Ya se corrió en el PC del laboratorio. No hace falta en el equipo de entrenamiento |
| `01_convertir.py` | ONNX → PyTorch, y verifica que da los mismos embeddings |
| `02_entrenar.py` | Ajuste fino. Guarda `salidas/epoca_XX.pt` y `salidas/registro.json` |
| `03_exportar.py` | Elige la época con la regla fijada de antemano y exporta `salidas/mobilefacenet_ajustado.onnx` |
| `src/` | Lector del .rec, modelo y cabeza ArcFace, métricas de validación |

## Pasos en el equipo de entrenamiento

Requisitos: GPU NVIDIA con controlador al día, Python 3.11, unos 10 GB libres.

```bash
# 1. Entorno
python -m venv .venv
# Windows: .venv\Scripts\activate     Linux: source .venv/bin/activate
# PyTorch con CUDA: copiar el comando de https://pytorch.org/get-started/locally/ según la versión de CUDA, p. ej.
pip install torch --index-url https://download.pytorch.org/whl/cu124
pip install -r requirements.txt
python -c "import torch; print(torch.cuda.is_available(), torch.cuda.get_device_name(0))"   # debe decir True

# 2. Conversión (debe imprimir similitud mínima 1.000000)
python 01_convertir.py

# 3. Prueba corta, unos minutos, para ver que todo corre
python 02_entrenar.py --personas 200 --max-pasos 50 --epocas 1 --validar-rapido --salidas salidas_prueba
#    (copiar antes salidas/mobilefacenet_original.pt a salidas_prueba/)

# 4. Entrenamiento completo
python 02_entrenar.py

# 5. Exportación
python 03_exportar.py
```

El número de procesos que leen las fotos se ajusta solo a los núcleos del equipo (hasta 16).

## Configuración por defecto y por qué

| Parámetro | Valor | Razón |
|---|---|---|
| Personas apartadas para validar | 250 por grupo, 5 fotos cada una | Se miden por grupo y nunca se entrenan |
| Muestreo | Mismo peso por grupo | El grupo indio tiene menos fotos por persona |
| Cabeza | ArcFace s = 64, m = 0,5, iniciada con el embedding medio de cada persona | Arranca estable, sin dañar la red |
| Fase 1 | 2000 pasos solo la cabeza | La red no se mueve hasta que la cabeza esté ubicada |
| Capas que aprenden | Últimas 11 (última etapa 7×7, convoluciones finales, capa lineal y BatchNorm) | Las primeras capas detectan bordes y texturas que sirven para todos |
| Tasa de aprendizaje | Red 1e-4, cabeza 1e-3, AdamW, caída coseno | Ajuste suave |
| Destilación | λ = 1, 1 − coseno con el modelo original | Evita el olvido de lo aprendido con WebFace600K |
| Aumentación | Espejo, brillo y contraste, gamma 0,6-1,6, gris 10 % | Simula cámaras de teléfono con poca o mucha luz |
| Épocas | 6 | Con 1,2 M de fotos, basta para ver la tendencia |

## Qué traer de vuelta al PC del laboratorio

- `salidas/mobilefacenet_ajustado.onnx`
- `salidas/registro.json` y `salidas/eleccion.json`

Los `epoca_XX.pt` son opcionales (13 MB cada uno).

## Cita de los datos

Wang, M., Deng, W., Hu, J., Tao, X., Huang, Y. Racial Faces in the Wild: Reducing Racial Bias by
Information Maximization Adaptation Network. ICCV 2019.
