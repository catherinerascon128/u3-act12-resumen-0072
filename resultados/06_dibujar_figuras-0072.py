import cv2
import numpy as np

# 1. Crear una imagen negra de 400 (alto) x 600 (ancho) y 3 canales (BGR)
imagen = np.zeros((400, 600, 3), dtype=np.uint8)

# 2. Dibujar una línea azul
cv2.line(imagen, (50, 50), (300, 50), (255, 0, 0), 3)

# 3. Dibujar un rectángulo verde
cv2.rectangle(imagen, (50, 100), (250, 250), (0, 255, 0), 3)

# 4. Dibujar un círculo rojo
cv2.circle(imagen, (400, 180), 70, (0, 0, 255), 3)

# 5. Mostrar resultado
cv2.imshow("Figuras geometricas", imagen)
cv2.waitKey(0)
cv2.destroyAllWindows()