import os
import cv2

os.makedirs("resultados", exist_ok=True)

# 1. Cargar imagen
imagen = cv2.imread("imagenes/Robert plant.jpe")

if imagen is None:
    print("No se encontró la imagen")
else:
    # 2. Convertir a grises
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    # 3. Aplicar umbralización (umbral = 127, valor máximo = 255)
    valor, binaria = cv2.threshold(gris, 127, 255, cv2.THRESH_BINARY)
    # 4. Mostrar resultados
    cv2.imshow("Imagen en grises", gris)
    cv2.imshow("Imagen binaria", binaria)
    # 5. Guardar resultado
    cv2.imwrite("resultados/Robert_plant_binario.jpg", binaria)
    cv2.waitKey(0)
    cv2.destroyAllWindows()