import cv2
import numpy as np
import os
from django.conf import settings


def yuz_aniqlash(rasm_yoli):
    """
    Rasmdan yuzlarni aniqlab, natija rasmini qaytaradi.
    
    rasm_yoli — yuklanganrasm fayl yo'li
    Qaytaradi — (yuzlar_soni, natija_rasm_yoli)
    """

    # Haarcascade model faylini yuklash
    cascade_yoli = os.path.join(settings.BASE_DIR, 'haarcascade_frontalface_default.xml')
    face_cascade = cv2.CascadeClassifier(cascade_yoli)

    # Rasmni o'qish
    rasm = cv2.imread(rasm_yoli)
    if rasm is None:
        raise ValueError("Rasm o'qilmadi — fayl noto'g'ri yoki yo'q.")

    # Kulrang rangga o'tkazish — yuz aniqlash kulrang rasmda yaxshiroq ishlaydi
    kulrang = cv2.cvtColor(rasm, cv2.COLOR_BGR2GRAY)

    # Yuzlarni aniqlash
    # scaleFactor — har iteratsiyada rasm qanchalik kichrayishi
    # minNeighbors — nechta qo'shni to'rtburchak bo'lsa yuz deb hisoblanadi
    # minSize — eng kichik yuz o'lchami (piksel)
    yuzlar = face_cascade.detectMultiScale(
        kulrang,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    # Har bir yuz atrofiga to'rtburchak chizish
    for (x, y, w, h) in yuzlar:
        cv2.rectangle(
            rasm,
            (x, y),           # yuqori chap burchak
            (x + w, y + h),   # quyi o'ng burchak
            (0, 255, 0),      # yashil rang (BGR formatda)
            2                  # chiziq qalinligi
        )
        # Yuz ustiga matn qo'shish
        cv2.putText(
            rasm,
            'Yuz',
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 255, 0),
            2
        )

    # Natija rasmini saqlash
    natija_papka = os.path.join(settings.MEDIA_ROOT, 'natija_rasmlar')
    os.makedirs(natija_papka, exist_ok=True)

    natija_fayl_nomi = f"natija_{os.path.basename(rasm_yoli)}"
    natija_yoli = os.path.join(natija_papka, natija_fayl_nomi)
    cv2.imwrite(natija_yoli, rasm)

    # Media papkasiga nisbatan yo'l qaytarish
    natija_relative = f"natija_rasmlar/{natija_fayl_nomi}"

    return len(yuzlar), natija_relative