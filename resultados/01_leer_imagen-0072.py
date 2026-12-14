import cv2

# 1. Indicar la ubicación de la imagen
ruta = "imagenes/Robert plant.jpe"

# 2. Leer la imagen
imagen = cv2.imread(ruta)

# 3. Comprobar si se cargó correctamente
if imagen is None:
    print("Error: no se encontró la imagen")
else:
    print("Imagen cargada correctamente")
    # 4. Mostrar las dimensiones (alto, ancho, canales)
    print("Tamaño de la imagen:", imagen.shape)