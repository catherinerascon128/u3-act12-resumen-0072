import os
import cv2

os.makedirs("resultados", exist_ok=True)

# 1. Cargar imagen
imagen = cv2.imread("imagenes/Robert plant.jpe")

if imagen is None:
    print("No se encontró la imagen")
else:
    # 2. Convertir a escala de grises
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    # 3. Detectar bordes con Canny
    bordes = cv2.Canny(gris, 100, 200)
    # 4. Mostrar resultados
    cv2.imshow("Imagen original", imagen)
    cv2.imshow("Deteccion de bordes", bordes)
    # 5. Guardar resultado
    cv2.imwrite("resultados/Robert_plant_bordes.jpg", bordes)
    cv2.waitKey(0)
    cv2.destroyAllWindows()