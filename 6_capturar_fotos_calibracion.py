import cv2
import os

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

os.makedirs("calibracion_fotos", exist_ok=True)
i = 0

print("Presiona ESPACIO para guardar una foto, ESC para salir.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Captura de Calibración", frame)
    key = cv2.waitKey(1) & 0xFF

    if key == 27:  # ESC
        break
    elif key == 32:  # SPACE
        filename = f"calibracion_fotos/foto_{i:02d}.jpg"
        cv2.imwrite(filename, frame)
        print(f"✅ Foto guardada: {filename}")
        i += 1

cap.release()
cv2.destroyAllWindows()