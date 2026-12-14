import cv2

# 1. Cargar imagen
imagen = cv2.imread("imagenes/Robert plant.jpe")

if imagen is None:
    print("No se encontró la imagen")
else:
    # 2. Convertir a grises
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

    # 3. Aplicar umbralización
    _, binaria = cv2.threshold(gris, 127, 255, cv2.THRESH_BINARY)

    # 4. Encontrar contornos
    contornos, jerarquia = cv2.findContours(
        binaria,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # 5. Dibujar contornos sobre una copia para conservar la original intacta
    resultado = imagen.copy()
    cv2.drawContours(resultado, contornos, -1, (0, 255, 0), 2)

    # 6. Mostrar cantidad de contornos
    print("Contornos encontrados:", len(contornos))

    # 7. Mostrar imagen
    cv2.imshow("Contornos detectados", resultado)
    cv2.waitKey(0)
    cv2.destroyAllWindows()