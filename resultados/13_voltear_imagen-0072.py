import os
import cv2

os.makedirs("resultados", exist_ok=True)

# 1. Cargar imagen
imagen = cv2.imread("imagenes/Robert plant.jpe")

if imagen is None:
    print("No se encontró la imagen")
else:
    # 2. Voltear horizontalmente (1 = eje Y / espejo)
    horizontal = cv2.flip(imagen, 1)

    # 3. Voltear verticalmente (0 = eje X / de cabeza)
    vertical = cv2.flip(imagen, 0)

    # 4. Mostrar resultados
    cv2.imshow("Original", imagen)
    cv2.imshow("Horizontal", horizontal)
    cv2.imshow("Vertical", vertical)

    # 5. Guardar resultados
    cv2.imwrite("resultados/Robert_plant_horizontal.jpg", horizontal)
    cv2.imwrite("resultados/Robert_plant_vertical.jpg", vertical)
    cv2.waitKey(0)
    cv2.destroyAllWindows()