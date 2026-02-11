import tkinter as tk
from tkinter import messagebox 
import cv2
from PIL import Image, ImageTk
from detector import Detector, WEBCAM_ID, PHONE_URL

class App:

    def __init__(self, root):
        self.root = root
        self.root.title("YOLO11 Nesne Tespit Sistemi")
        self.root.geometry("1300x750")
        self.root.configure(bg = "#2b2b2b")

        # Dedektörü başlat
        self.detector = Detector()
        self.cap = None
        self.running = False

        # Arayüz frame
        self.control_frame = tk.Frame(root, bg = "#2b2b2b")
        self.control_frame.pack(pady = 10)

        # Webcam butonu
        self.btn_webcam = tk.Button(
            self.control_frame, text = "Webcam Başlat", 
            command = self.start_webcam, 
            bg = "#4CAF50", fg = "white", font = ("Arial", 12)
        )
        self.btn_webcam.pack(side = tk.LEFT, padx = 15)

        # Telefon butonu
        self.btn_phone = tk.Button(
            self.control_frame, text = "Telefon Kamerasını Başlat", 
            command = self.start_phone, 
            bg = "#2196F3", fg = "white", font = ("Arial", 12)
        )
        self.btn_phone.pack(side = tk.LEFT, padx = 15)

        # Durdur butonu
        self.btn_stop = tk.Button(
            self.control_frame, text = "Durdur", 
            command = self.stop_stream, 
            bg = "#f44336", fg = "white", font = ("Arial", 12)
        )
        self.btn_stop.pack(side = tk.LEFT, padx = 15)

        # Video alanı
        self.video_label = tk.Label(root, bg = "black")
        self.video_label.pack(expand = True, fill = "both", padx = 20, pady = 10)

        # Durum çubuğu
        self.status_var = tk.StringVar()
        device_status = "GPU" if self.detector.device == '0' else "CPU"
        self.status_var.set(f"Sistem Hazır. Tespit Modu: {device_status}")
        
        self.status_bar = tk.Label(
            root, textvariable = self.status_var, 
            bd = 1, relief = tk.SUNKEN, anchor = tk.W
        )
        self.status_bar.pack(side = tk.BOTTOM, fill = tk.X)

    def start_webcam(self):
        self.stop_stream()
        self.status_var.set("Webcam başlatılıyor...")
        self.root.update()
        self.cap = cv2.VideoCapture(self.detector.WEBCAM_ID)
        
        if not self.cap.isOpened():
            messagebox.showerror("Hata", "Webcam açılamadı!")
            self.status_var.set("Hata: Webcam bulunamadı.")
            return

        self.cap.set(3, 1280)
        self.cap.set(4, 720)
        self.running = True
        self.status_var.set(f"Kaynak: PC Webcam (Cihaz: {self.detector.device})")
        self.update_frame()

    def start_phone(self):
        self.stop_stream()
        self.status_var.set(f"Telefon aranıyor: {PHONE_URL} ...")
        self.root.update()        
        self.cap = cv2.VideoCapture(PHONE_URL)

        if not self.cap.isOpened():
            messagebox.showerror("Bağlantı Hatası", f"Telefon kamerasına bağlanılamadı!\nIP: {PHONE_URL}")
            self.status_var.set("Hata: Telefona bağlanılamadı.")
            return

        self.running = True
        self.status_var.set(f"Kaynak: Telefon (Cihaz: {self.detector.device})")
        self.update_frame()

    def stop_stream(self):
        self.running = False
        if self.cap:
            self.cap.release()
        self.video_label.config(image = "")
        self.status_var.set("Yayın durduruldu.")

    def update_frame(self):
        if self.running and self.cap and self.cap.isOpened():
            ret, frame = self.cap.read()
            
            if ret:
                try:
                    # Dedektör işlemi
                    frame = self.detector.process_frame(frame)
                    
                    # OpenCV BGR -> RGB
                    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    img = Image.fromarray(frame)
                    
                    # Resize
                    img = img.resize((1000, 600), Image.Resampling.LANCZOS)
                    
                    imgtk = ImageTk.PhotoImage(image = img)
                    self.video_label.imgtk = imgtk
                    self.video_label.configure(image = imgtk)

                except Exception as e:
                    print(f"Hata: {e}")
                    self.status_var.set(f"Hata oluştu: {str(e)}")
            
            else:
                print("Görüntü akışı kesildi.")
                self.stop_stream()

            # Döngü
            self.root.after(10, self.update_frame)

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()