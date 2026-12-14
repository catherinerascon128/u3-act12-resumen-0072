import cv2
import numpy as np

# 1. Cargar imagen
imagen = cv2.imread("imagenes/Robert plant.jpe")

if imagen is None:
    print("No se encontró la imagen")
else:
    # 2. Convertir de BGR a HSV
    hsv = cv2.cvtColor(imagen, cv2.COLOR_BGR2HSV)

    # 3. Definir rango del color verde en HSV
    inferior = np.array([35, 50, 50])
    superior = np.array([85, 255, 255])

    # 4. Crear una máscara binaria (blanco = dentro del rango, negro = fuera)
    mascara = cv2.inRange(hsv, inferior, superior)

    # 5. Obtener solamente el color detectado
    resultado = cv2.bitwise_and(imagen, imagen, mask=mascara)

    # 6. Mostrar resultados
    cv2.imshow("Imagen original", imagen)
    cv2.imshow("Mascara verde", mascara)
    cv2.imshow("Color detectado", resultado)
    cv2.waitKey(0)
    cv2.destroyAllWindows()