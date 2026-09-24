from deepface import DeepFace
import os


def yuzlarni_solishtir(rasm_1_yoli, rasm_2_yoli):
    """
    Ikki rasmni solishtiradi — bir odammi yoki yo'q.

    Qaytaradi:
        bir_odammi (bool) — True/False
        oxshashlik (float) — 0.0 dan 1.0 gacha
        masofa (float) — vektorlar orasidagi masofa
    """

    natija = DeepFace.verify(
        img1_path=rasm_1_yoli,
        img2_path=rasm_2_yoli,
        model_name='Facenet',      # Ishlatilayotgan model
        detector_backend='opencv', # Yuz aniqlash uchun OpenCV
        enforce_detection=True,    # Yuz topilmasa xato bersin
    )

    # DeepFace natijasi:
    # natija['verified']  — True/False
    # natija['distance']  — masofa (kichik = o'xshash)
    # natija['threshold'] — chegara (shu dan past = bir odam)

    bir_odammi = natija['verified']
    masofa = round(natija['distance'], 4)

    # Oxshashlikni foizga aylantirish
    # threshold odatda 0.4 — shu dan past bo'lsa bir odam
    threshold = natija['threshold']
    if masofa <= threshold:
        oxshashlik = round(1 - (masofa / threshold), 2)
        oxshashlik = max(0.0, min(1.0, oxshashlik))
    else:
        oxshashlik = 0.0

    return bir_odammi, oxshashlik, masofa