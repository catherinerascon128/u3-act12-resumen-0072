import os
import cv2

os.makedirs("resultados", exist_ok=True)

# 1. Cargar imagen
imagen = cv2.imread("imagenes/Robert plant.jpe")

if imagen is None:
    print("No se encontró la imagen")
else:
    # 2. Obtener dimensiones
    alto, ancho = imagen.shape[:2]

    # 3. Calcular el centro de rotación
    centro = (ancho // 2, alto // 2)

    # 4. Crear matriz de rotación (centro, ángulo en grados, escala)
    matriz = cv2.getRotationMatrix2D(centro, 45, 1.0)

    # 5. Aplicar rotación
    rotada = cv2.warpAffine(imagen, matriz, (ancho, alto))

    # 6. Mostrar imágenes
    cv2.imshow("Original", imagen)
    cv2.imshow("Rotada 45 grados", rotada)

    # 7. Guardar resultado
    cv2.imwrite("resultados/Robert_plant_rotado.jpg", rotada)
    cv2.waitKey(0)
    cv2.destroyAllWindows()