import os
import cv2

os.makedirs("resultados", exist_ok=True)

# 1. Cargar la imagen original
imagen = cv2.imread("imagenes/Robert plant.jpe")

if imagen is None:
    print("No se encontró la imagen")
else:
    # 2. Convertir a escala de grises
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    # 3. Mostrar imagen original
    cv2.imshow("Imagen original", imagen)
    # 4. Mostrar imagen en grises
    cv2.imshow("Imagen en escala de grises", gris)
    # 5. Guardar resultado
    cv2.imwrite("resultados/Robert_plant_gris.jpg", gris)
    cv2.waitKey(0)
    cv2.destroyAllWindows()