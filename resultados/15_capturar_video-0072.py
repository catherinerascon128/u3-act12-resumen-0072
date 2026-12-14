import cv2

# 1. Activar cámara web (0 suele ser la cámara integrada)
camara = cv2.VideoCapture(0)

# 2. Comprobar conexión
if not camara.isOpened():
    print("No se pudo abrir la cámara")
else:
    print("Presiona ESC para salir")
    try:
        # 3. Crear ciclo de captura
        while True:
            # 4. Leer cada fotograma
            correcto, fotograma = camara.read()
            if not correcto:
                print("No se pudo obtener el fotograma")
                break

            # 5. Mostrar video
            cv2.imshow("Mi primera camara con OpenCV", fotograma)

            # 6. Salir al presionar ESC (código ASCII 27)
            if cv2.waitKey(1) & 0xFF == 27:
                break
    finally:
        # 7. Liberar cámara y cerrar ventanas siempre al terminar
        camara.release()
        cv2.destroyAllWindows()