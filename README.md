# Nesne Tespit ve Sınıflandırma Sistemi

Bu proje, Bursa Teknik Üniversitesi Bilgisayar Mühendisliği bölümünde, Görsel Dil Modelleri dersi kapsamında geliştirilmiş görüntü işlemeye giriş niteliğinde bir öğrenci projesidir.

Amaç, üniversitemizin G452 numaralı laboratuvarındabulunan nesneleri (monitör, klavye, sandalye, mouse) yolo11 mimarisi kullanarak tespit edip sınıflandırmaktır.

Masaüstü tabanlı olarak tasarlanan uygulama, hem bilgisayar kamerasından (webcam) hem de yerel ağ üzerindeki mobil cihazlardan görüntü alarak analiz yapabilir.

## Proje Özellikleri

* **Çift Kaynak Desteği:**
    * **PC Webcam:** Dahili veya harici bilgisayar kamerasını kullanır.
    *  **IP Kamera (Telefon):** Aynı ağdaki bir telefonu IP üzerinden kablosuz kamera olarak kullanılabilir.
* **Uygulama Arayüzü (GUI):** Tkinter kütüphanesi ile oluşturulan kontrol paneli.
* **Görselleştirme:** Tespit edilen nesneler için sınırlayıcı kutular, sınıf isimleri ve güven skorları.

## Teknolojiler ve Kütüphaneler

* **Dil:** Python 3.12
* **Model:** Ultralytics YOLO11
* **Arayüz:** Tkinter
* **Görüntü İşleme:** OpenCV, CVZone
* **Donanım Hızlandırma:** PyTorch (CUDA)

## Proje Dosyaları

* **app.py:** Tkinter arayüzünü oluşturan ve arayüz üzerinden video akışını yöneten ana dosya.
* **detector.py:** YOLO modelinin yüklendiği, CUDA/CPU seçiminin yapıldığı ve görüntü işlemenin gerçekleştiği arka plan sınıfı.
* **best.pt:** Eğitilmiş YOLO ağırlık dosyası.

**Eğitim datasetine ulaşmak için:** https://universe.roboflow.com/yusufemre/ofis-nesneleri-cz6eq/dataset/2
**Çalışma videosu:** https://youtu.be/QxYKRwTvKk8
