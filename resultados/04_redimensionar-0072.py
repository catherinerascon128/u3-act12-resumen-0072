import os
import cv2

os.makedirs("resultados", exist_ok=True)

# 1. Cargar imagen
imagen = cv2.imread("imagenes/Robert plant.jpe")

if imagen is None:
    print("No se encontró la imagen")
else:
    # 2. Cambiar dimensiones (ancho, alto)
    nueva = cv2.resize(imagen, (400, 300))
    # 3. Mostrar original
    cv2.imshow("Imagen original", imagen)
    # 4. Mostrar imagen redimensionada
    cv2.imshow("Imagen 400 x 300", nueva)
    # 5. Guardar resultado
    cv2.imwrite("resultados/Robert_plant_redimensionado.jpg", nueva)
    cv2.waitKey(0)
    cv2.destroyAllWindows()