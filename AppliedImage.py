import cv2
import easyocr
import numpy as np


image_path = 'arac_resmi.jpg'
image = cv2.imread(image_path)

if image is None:
    print(f"Hata: '{image_path}' bulunamadı.")
else:
    
    image = cv2.resize(image, (800, 600))
    
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.bilateralFilter(gray, 13, 15, 15)

    
    edged = cv2.Canny(blur, 50, 200)

    
    contours, _ = cv2.findContours(edged, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    
    contours = sorted(contours, key=cv2.contourArea, reverse=True)[:30]

    locations = [] 
    
    for contour in contours:
        
        epsilon = 0.015 * cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, epsilon, True)
        
        if len(approx) == 4:
            x, y, w, h = cv2.boundingRect(approx)
            aspect_ratio = w / float(h)
            area = w * h # Şeklin alanını (piksel cinsinden) hesaplıyoruz
            
            
            if 2.0 < aspect_ratio < 6.0 and 1000 < area < 25000:
                locations.append(approx)

   
    if not locations:
        print("Hata: Görüntüde oranlara ve alana uyan hiçbir şekil bulunamadı!")
    else:
        print(f"Sistem {len(locations)} adet mantıklı plaka adayı buldu. OCR testi başlıyor...")
        reader = easyocr.Reader(['en'])
        plate_found = False
        
        for i, loc in enumerate(locations):
            mask = np.zeros(gray.shape, np.uint8)
            cv2.drawContours(mask, [loc], 0, 255, -1)
            
            (x, y) = np.where(mask == 255)
            (topx, topy) = (np.min(x), np.min(y))
            (bottomx, bottomy) = (np.max(x), np.max(y))
            cropped_image = gray[topx:bottomx+1, topy:bottomy+1]
            
            cropped_image = cv2.resize(cropped_image, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
            
            cv2.imwrite(f"aday_plaka_{i+1}.jpg", cropped_image)
            
            result = reader.readtext(cropped_image, allowlist='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ')
            
            if result:
                plate_text = " ".join([res[1] for res in result])
                
                
                if len(plate_text.replace(" ", "")) > 5:
                    print("\n--- BULDUM! ---")
                    print(f"Doğru Plaka Adayı: aday_plaka_{i+1}.jpg")
                    print(f"Tespit Edilen Metin: {plate_text}")
                    print("---------------")
                    plate_found = True
                    break 
                    
        if not plate_found:
            print("\nAdaylar kırpıldı ancak hiçbirinden plaka metni okunamadı.")
            print("Klasördeki aday_plaka fotoğraflarına göz atın.")