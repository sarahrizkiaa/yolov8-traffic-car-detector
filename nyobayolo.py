import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

results = model.predict(
    source="video_lalulintas.mp4",
    classes=[2, 5, 7],
    conf=0.4,
    save=True,
    stream=True,  # Hemat memori untuk video panjang
)

for r in results:
    frame = r.plot()  # Gambar bounding box mobil ke frame
    cv2.imshow("Deteksi Mobil YOLO", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cv2.destroyAllWindows()