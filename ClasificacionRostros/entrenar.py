import cv2
import numpy as np
import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET = os.path.join(BASE_DIR, "dataset")

imagenes = []
etiquetas = []
nombres = {}

if not os.path.exists(DATASET):
    print(f"No existe la carpeta {DATASET}. Ejecuta primero captura_rostros.py")
    raise SystemExit

id_actual = 0
for nombre in sorted(os.listdir(DATASET)):
    carpeta = os.path.join(DATASET, nombre)
    if not os.path.isdir(carpeta):
        continue

    fotos_persona = 0
    for archivo in os.listdir(carpeta):
        img = cv2.imread(os.path.join(carpeta, archivo), cv2.IMREAD_GRAYSCALE)
        if img is not None:
            imagenes.append(img)
            etiquetas.append(id_actual)
            fotos_persona += 1

    if fotos_persona > 0:
        nombres[id_actual] = nombre
        id_actual += 1

# Ahora sí revisa solo si no se cargó ninguna imagen válida
if len(imagenes) == 0:
    print("No hay fotos en la carpeta dataset. Ejecuta primero captura_rostros.py")
    raise SystemExit

print(f"Entrenando con {len(imagenes)} fotos de {len(nombres)} persona(s)...")
reconocedor = cv2.face.LBPHFaceRecognizer_create()
reconocedor.train(imagenes, np.array(etiquetas))

reconocedor.write(os.path.join(BASE_DIR, "modelo.yml"))
with open(os.path.join(BASE_DIR, "nombres.json"), "w", encoding="utf-8") as f:
    json.dump(nombres, f, ensure_ascii=False, indent=2)

print("Listo: modelo.yml y nombres.json guardados")