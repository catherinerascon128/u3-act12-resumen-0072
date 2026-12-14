import os
import cv2

os.makedirs("resultados", exist_ok=True)

# 1. Cargar imagen
imagen = cv2.imread("imagenes/Robert plant.jpe")

if imagen is None:
    print("No se encontró la imagen")
else:
    # 2. Agregar texto
    cv2.putText(
        imagen,
        "Mi primer proyecto OpenCV",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )
    # 3. Mostrar imagen
    cv2.imshow("Imagen con texto", imagen)
    # 4. Guardar imagen
    cv2.imwrite("resultados/Robert_plant_texto.jpg", imagen)
    cv2.waitKey(0)
    cv2.destroyAllWindows()