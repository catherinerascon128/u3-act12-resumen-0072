import cv2

# 1. Cargar la imagen
imagen = cv2.imread("imagenes/Robert plant.jpe")

# 2. Comprobar que existe
if imagen is None:
    print("No se pudo cargar la imagen")
else:
    # 3. Mostrar la imagen
    cv2.imshow("Mi primera imagen con OpenCV", imagen)
    # 4. Esperar una tecla
    cv2.waitKey(0)
    # 5. Cerrar las ventanas
    cv2.destroyAllWindows()