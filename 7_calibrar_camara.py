import cv2
import numpy as np
import glob

# Parámetros del tablero
CHESSBOARD_SIZE = (9, 6)
TAMANIO_CUADRO_CM = 2.5  # 🔹 CAMBIA según el cuadro que imprimiste (cm)

# Preparar puntos 3D del tablero
objp = np.zeros((CHESSBOARD_SIZE[0]*CHESSBOARD_SIZE[1], 3), np.float32)
objp[:, :2] = np.mgrid[0:CHESSBOARD_SIZE[0], 0:CHESSBOARD_SIZE[1]].T.reshape(-1, 2)
objp *= TAMANIO_CUADRO_CM

# Listas para guardar puntos
objpoints = []
imgpoints = []

# Cargar fotos
imagenes = glob.glob('calibracion_fotos/*.jpg')

for fname in imagenes:
    img = cv2.imread(fname)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    ret, corners = cv2.findChessboardCorners(gray, CHESSBOARD_SIZE, None)

    if ret:
        objpoints.append(objp)
        corners2 = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1),
                                    (cv2.TermCriteria_EPS + cv2.TermCriteria_MAX_ITER, 30, 0.001))
        imgpoints.append(corners2)
        cv2.drawChessboardCorners(img, CHESSBOARD_SIZE, corners2, ret)
        cv2.imshow('Esquinas detectadas', img)
        cv2.waitKey(100)

cv2.destroyAllWindows()

# Calibración
ret, mtx, dist, rvecs, tvecs = cv2.calibrateCamera(objpoints, imgpoints, gray.shape[::-1], None, None)

# Guardar parámetros
np.save("camera_matrix.npy", mtx)
np.save("dist_coeffs.npy", dist)

print("✅ Calibración completada.")
print("\nMatriz de cámara:\n", mtx)
print("\nCoeficientes de distorsión:\n", dist)