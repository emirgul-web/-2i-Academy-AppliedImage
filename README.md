# Applied Image Processing - ALPR Modülü

Bu depo, i2i Academy eğitim sürecindeki "Applied Image Processing" ödevi için hazırlanmıştır. Projenin amacı, derin öğrenme (Deep Learning) modellerine geçmeden önce klasik görüntü işleme algoritmalarının mantığını kavramak ve uygulamaktır.

Bu projede, araç fotoğrafları üzerinden plakayı bulan ve metni çıkaran basit bir Otomatik Plaka Tanıma (ALPR) sistemi kodlanmıştır.

## Kullanılan Teknolojiler
* Python
* OpenCV (Filtreleme, kenar tespiti ve şekil bulma)
* EasyOCR (Optik Karakter Tanıma / Metin çıkarma)
* NumPy

## Proje Adımları ve Mantığı
1. **Ön İşleme:** Görüntü yüklenir, gri tonlamaya (grayscale) çevrilir ve gürültüyü azaltmak için `Bilateral Filter` uygulanır.
2. **Kenar Tespiti:** `Canny Edge Detection` kullanılarak resimdeki keskin hatlar belirlenir.
3. **Filtreleme ve Koordinat Bulma:** Bulunan şekiller (konturlar) taranır. 4 köşesi olan, en/boy oranı (aspect ratio) plaka standartlarına uyan ve alanı belirli bir piksel aralığında olan şekiller "aday" olarak listeye alınır. (Bu sayede araç ızgarası veya farlar elenir).
4. **Kırpma ve OCR:** Doğru koordinatlar orijinal resimden kırpılır, çözünürlüğü artırılır ve EasyOCR motoruna verilerek plaka metni terminale yazdırılır.

## Kurulum ve Çalıştırma

Gerekli kütüphaneleri kurmak için:
```bash
pip install opencv-python easyocr numpy imutils
