import cv2
import numpy as np
from scipy.spatial import distance
import os
from django.conf import settings


def ko_z_ochiqlik_darajasi(ko_z_nuqtalari):
    """
    EAR — Eye Aspect Ratio hisoblash.
    Ko'z 6 ta nuqta bilan ifodalanadi:
    
         1
      2     6
      3     5
         4
    
    EAR = (|1-4| + |2-5| + |3-6|) / (2 * |sol-ong|)
    """
    # Vertikal masofalar
    A = distance.euclidean(ko_z_nuqtalari[1], ko_z_nuqtalari[5])
    B = distance.euclidean(ko_z_nuqtalari[2], ko_z_nuqtalari[4])
    # Gorizontal masofa
    C = distance.euclidean(ko_z_nuqtalari[0], ko_z_nuqtalari[3])

    ear = (A + B) / (2.0 * C)
    return ear


def ko_z_aniqlash_haar(rasm_yoli):
    """
    Haar Cascade orqali ko'zlarni aniqlab EAR hisoblaydi.
    To'liq dlib o'rniga oddiyroq yondashuv.
    """
    face_cascade = cv2.CascadeClassifier(
        os.path.join(settings.BASE_DIR, 'haarcascade_frontalface_default.xml')
    )
    eye_cascade = cv2.CascadeClassifier(
        os.path.join(settings.BASE_DIR, 'haarcascade_eye.xml')
    )

    rasm = cv2.imread(rasm_yoli)
    if rasm is None:
        raise ValueError("Rasm o'qilmadi.")

    kulrang = cv2.cvtColor(rasm, cv2.COLOR_BGR2GRAY)

    # Yuzni aniqla
    yuzlar = face_cascade.detectMultiScale(kulrang, 1.1, 5, minSize=(80, 80))
    if len(yuzlar) == 0:
        raise ValueError("Rasmda yuz aniqlanmadi.")

    # Eng katta yuzni ol
    yuz = max(yuzlar, key=lambda r: r[2] * r[3])
    x, y, w, h = yuz

    # Faqat yuz sohasida ko'z qidirish
    yuz_kulrang = kulrang[y:y+h, x:x+w]
    yuz_rasm = rasm[y:y+h, x:x+w]

    ko_zlar = eye_cascade.detectMultiScale(
        yuz_kulrang,
        scaleFactor=1.1,
        minNeighbors=10,
        minSize=(20, 20)
    )

    ko_zlar_soni = len(ko_zlar)

    # Ko'zlar ochiq bo'lsa — katta EAR, yumiq bo'lsa — kichik EAR
    # Haar bilan aniq EAR hisoblash qiyin, shuning uchun ko'zlar soniga qarab
    if ko_zlar_soni >= 2:
        ear = 0.35  # Ikki ko'z ko'rinadi — ochiq
    elif ko_zlar_soni == 1:
        ear = 0.20  # Bir ko'z — yarim yumiq
    else:
        ear = 0.05  # Ko'z ko'rinmaydi — yumiq

    # Natija rasmini saqlash
    for (ex, ey, ew, eh) in ko_zlar:
        cv2.rectangle(yuz_rasm, (ex, ey), (ex+ew, ey+eh), (255, 0, 0), 2)
    cv2.rectangle(rasm, (x, y), (x+w, y+h), (0, 255, 0), 2)

    natija_papka = os.path.join(settings.MEDIA_ROOT, 'liveness_natija')
    os.makedirs(natija_papka, exist_ok=True)
    natija_fayl = f"liveness_{os.path.basename(rasm_yoli)}"
    cv2.imwrite(os.path.join(natija_papka, natija_fayl), rasm)

    return ear, ko_zlar_soni


def liveness_tekshir(ear_1, ear_2, ear_3):
    """
    3 ta rasmdan olingan EAR qiymatlari asosida
    jonli odam yoki fotosurat ekanligini aniqlaydi.

    Mantiq:
    - Fotosuratta ko'z doim bir xil holatda bo'ladi
    - Jonli odamda ko'z kamida bir marta yumiladi
    """
    EAR_YUMIQ = 0.15   # Shu dan past — ko'z yumiq
    EAR_OCHIQ = 0.25   # Shu dan yuqori — ko'z ochiq

    earlar = [ear_1, ear_2, ear_3]

    # O'zgarish bormi?
    max_ear = max(earlar)
    min_ear = min(earlar)
    farq = max_ear - min_ear

    # Fotosuratta farq deyarli nol
    if farq < 0.05:
        ishonch = 0.1
        return False, ishonch  # Soxta

    # Kamida bir marta yumilganmi?
    yumildi = any(e < EAR_YUMIQ for e in earlar)
    ochiq_bor = any(e > EAR_OCHIQ for e in earlar)

    if yumildi and ochiq_bor:
        # Blink aniqlandi — jonli odam
        ishonch = min(1.0, farq * 3)
        return True, round(ishonch, 2)
    elif farq >= 0.10:
        # Katta o'zgarish — ehtimol jonli
        ishonch = 0.6
        return True, ishonch
    else:
        ishonch = 0.3
        return False, ishonch