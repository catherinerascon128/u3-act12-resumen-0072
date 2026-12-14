import os
import cv2

os.makedirs("resultados", exist_ok=True)

# 1. Cargar imagen
imagen = cv2.imread("imagenes/Robert plant.jpe")

if imagen is None:
    print("No se encontró la imagen")
else:
    # 2. Aplicar desenfoque (el tamaño del kernel debe ser impar, ej. 15x15)
    desenfocada = cv2.GaussianBlur(imagen, (15, 15), 0)
    # 3. Mostrar original
    cv2.imshow("Imagen original", imagen)
    # 4. Mostrar imagen desenfocada
    cv2.imshow("Imagen desenfocada", desenfocada)
    # 5. Guardar resultado
    cv2.imwrite("resultados/Robert_plant_desenfocado.jpg", desenfocada)
    cv2.waitKey(0)
    cv2.destroyAllWindows()