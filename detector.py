import math
import torch
from ultralytics import YOLO
import cvzone

MODEL_PATH = "best.pt"
WEBCAM_ID = 0
PHONE_URL = "ip_webcam_url"

class Detector:
    def __init__(self):

        self.WEBCAM_ID = WEBCAM_ID
        self.PHONE_URL = PHONE_URL

        # Cihaz Seçimi
        if torch.cuda.is_available():
            self.device = "cuda:0"
            device_name = torch.cuda.get_device_name(0)
            print(f"GPU Bulundu: {device_name}")
        else:
            self.device = "cpu"
            print("GPU Bulunamadı! CPU kullanılıyor.")

        print(f"Model yükleniyor: {MODEL_PATH}...")
        self.model = YOLO(MODEL_PATH)
        self.classNames = self.model.names

    def process_frame(self, img):
        """Görüntüyü alır, nesne tespiti yapar ve sonucu döndürür"""
        
        results = self.model(img, stream = True, verbose = False, conf = 0.6, device = self.device)

        for r in results:
            boxes = r.boxes
            
            for box in boxes:
                # Koordinatlar
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                w, h = x2 - x1, y2 - y1
                
                # Sınıf ve Güven
                cls = int(box.cls[0])
                currentClass = self.classNames[cls]
                conf = math.ceil((box.conf[0] * 100)) / 100
                
                color = (0, 255, 0) if conf > 0.6 else (0, 0, 255)
                
                # Kutucuk çizimi
                cvzone.cornerRect(img, (x1, y1, w, h), l = 9, rt = 2, colorR = color)
                cvzone.putTextRect(
                    img, 
                    f'{currentClass} %{int(conf*100)}', 
                    (max(0, x1), max(35, y1)), 
                    scale = 1, 
                    thickness = 1, 
                    offset = 3, 
                    colorR = color
                )
        return img