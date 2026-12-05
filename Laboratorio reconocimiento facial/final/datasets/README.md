# Datasets

Las imágenes no se copian aquí. Viven en `../../04_datasets/` y el código las lee desde allá
(ruta configurada en `src/rutas.py`).

| Dataset | Carpeta en `04_datasets/` | Contenido | Para qué se usa | Paper original | Fuente de descarga |
|---|---|---|---|---|---|
| LFW | `lfw/lfw/` | 13 233 imágenes, 5 749 identidades, `pairs.txt` oficial (10 folds × 300 + 300) | Exp. 1 (detección en condiciones controladas), 2, 3 y 4 (verificación con protocolo oficial), 5 (lado genuino por grupo) | Huang, Ramesh, Berg y Learned-Miller (2007), Technical Report 07-49, UMass Amherst | Kaggle `jessicali9530/lfw-dataset` |
| LFW attributes | `lfw_attributes/lfw_attributes.txt` | Puntajes continuos de 73 atributos por imagen (13 143 filas), entre ellos Asian, White, Black, Indian | Exp. 5, asignar grupo a cada identidad de LFW | Kumar, Berg, Belhumeur y Nayar (2009), "Attribute and Simile Classifiers for Face Verification", ICCV | cs.columbia.edu/CAVE/databases/pubfig/download/lfw_attributes.txt (descargado 2026-10-25) |
| CFP-FP | `cfp_fp/` | 500 identidades, 10 frontales + 4 perfiles cada una, landmarks (`Fiducial/`), protocolo FF y FP de 10 splits | Exp. 2, 3 y 4 (verificación frontal contra perfil) | Sengupta et al. (2016), "Frontal to Profile Face Verification in the Wild", WACV | cfpw.io (formulario) |
| WIDER FACE | `wider_face/` | 32 203 imágenes, anotaciones con dificultad Easy/Medium/Hard | Exp. 1 (detección en escenas reales con rostros pequeños) | Yang, Luo, Loy y Tang (2016), "WIDER FACE: A Face Detection Benchmark", CVPR | Kaggle `iamprateek/wider-face-a-face-detection-dataset` |
| FairFace | `fairface/` | 97 698 imágenes (86 744 train + 10 954 val), margen 0.25, etiquetas de raza (7 grupos), género y edad | Exp. 5 (detección por grupo, falsas aceptaciones por grupo) | Kärkkäinen y Joo (2021), "FairFace: Face Attribute Dataset for Balanced Race, Gender, and Age", WACV | github.com/joojs/fairface (imágenes `fairface-img-margin025-trainval` + CSV de etiquetas) |

## Supuestos y límites declarados

- **LFW** está saturado (los extractores modernos superan 99 %) y es cerca de 70 % caucásico. Sirve
  como referencia, no para separar modelos.
- **LFW attributes** son salidas de un clasificador, no etiquetas humanas. El grupo de cada imagen se
  asigna por el puntaje más alto entre Asian, White, Black e Indian. No hay categoría latina.
- **FairFace** no tiene identidades. Se supone una persona distinta por imagen (las fotos vienen de
  YFCC-100M y la repetición es posible pero rara). Solo sirve para pares impostores y para detección.
  Para falsas aceptaciones se usan solo adultos (20 años o más).
- **CFP-FP** no tiene etiquetas demográficas.
