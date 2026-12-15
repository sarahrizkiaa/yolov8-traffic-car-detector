# yolov8-traffic-car-detector
Real-time car detection in traffic videos using YOLOv8 and OpenCV in Python.
# Traffic Car Detection with YOLOv8

Proyek computer vision sederhana untuk mendeteksi objek **mobil** pada rekaman video lalu lintas menggunakan model pretrained **YOLOv8** (`yolov8n.pt`) dari Ultralytics dan **OpenCV**.

## Fitur
- **Filter Kelas Spesifik:** Memfilter deteksi hanya pada kelas `car` (COCO Class ID `2`) untuk mengurangi gangguan dari objek lain.
- **Tampilan Real-Time & Penyimpanan Otomatis:** Menampilkan bounding box hasil deteksi secara langsung melalui OpenCV (`cv2.imshow`) sekaligus menyimpan output video ke folder `runs/detect/predict/`.
- **Hemat Memori (`stream=True`):** Menggunakan mode streaming generator agar pemrosesan video berdurasi panjang tetap ringan di RAM.

## Prasyarat & Instalasi

Pastikan Python (disarankan Python 3.10+) sudah terpasang, lalu instal dependensi yang dibutuhkan:

```bash
pip install ultralytics opencv-python
