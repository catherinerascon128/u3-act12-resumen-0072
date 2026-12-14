import os
import cv2

os.makedirs("resultados", exist_ok=True)

# 1. Cargar imagen
imagen = cv2.imread("imagenes/Robert plant.jpe")

if imagen is None:
    print("No se encontró la imagen")
else:
    alto, ancho = imagen.shape[:2]
    # 2. Recortar una región asegurando que no exceda el tamaño real
    y1, y2 = min(50, alto), min(250, alto)
    x1, x2 = min(100, ancho), min(300, ancho)
    recorte = imagen[y1:y2, x1:x2]

    if recorte.size == 0:
        print("Error: la imagen es demasiado pequeña para esas coordenadas de recorte")
    else:
        # 3. Mostrar imagen original
        cv2.imshow("Imagen original", imagen)
        # 4. Mostrar recorte
        cv2.imshow("Imagen recortada", recorte)
        # 5. Guardar recorte
        cv2.imwrite("resultados/Robert_plant_recortado.jpg", recorte)
        cv2.waitKey(0)
        cv2.destroyAllWindows()