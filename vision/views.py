from rest_framework import generics, permissions
from rest_framework.response import Response
from django.conf import settings
import os

from .liveness_service import ko_z_aniqlash_haar, liveness_tekshir
import uuid
from .services import yuz_aniqlash
from .models import RasmYuklash, LivenessTest, YuzSolishtirish
from .serializers import RasmYuklashSerializer, LivenessSerializer, YuzSolishtirishSerializer
from .face_service import yuzlarni_solishtir


class YuzSolishtirishView(generics.CreateAPIView):
    """
    POST — ikki rasm yuborish va yuzlarni solishtirish.

    rasm_1 — pasport rasmi (etalon)
    rasm_2 — kamera rasmi (tekshirilayotgan)
    """
    queryset = YuzSolishtirish.objects.all()
    serializer_class = YuzSolishtirishSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        instance = serializer.save(natija=YuzSolishtirish.Natija.KUTILMOQDA)

        try:
            rasm_1_yoli = os.path.join(settings.MEDIA_ROOT, str(instance.rasm_1))
            rasm_2_yoli = os.path.join(settings.MEDIA_ROOT, str(instance.rasm_2))

            bir_odammi, oxshashlik, masofa = yuzlarni_solishtir(
                rasm_1_yoli,
                rasm_2_yoli
            )

            instance.natija = (
                YuzSolishtirish.Natija.BIR_ODAM
                if bir_odammi
                else YuzSolishtirish.Natija.BOSHQA_ODAM
            )
            instance.oxshashlik = oxshashlik
            instance.masofa = masofa
            instance.save()

        except Exception as e:
            instance.natija = YuzSolishtirish.Natija.XATO
            instance.xato_xabar = str(e)
            instance.save()


class YuzSolishtirishListView(generics.ListAPIView):
    queryset = YuzSolishtirish.objects.all()
    serializer_class = YuzSolishtirishSerializer
    permission_classes = [permissions.IsAuthenticated]


class RasmYuklashView(generics.CreateAPIView):
    """
    POST — rasm yuklash va yuzlarni aniqlash.
    Faqat admin va moderator yuklash imkoniga ega.
    """
    queryset = RasmYuklash.objects.all()
    serializer_class = RasmYuklashSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # Avval rasmni saqlaymiz
        instance = serializer.save(holat=RasmYuklash.Holat.KUTILMOQDA)

        try:
            # Rasm to'liq yo'lini olamiz
            rasm_yoli = os.path.join(settings.MEDIA_ROOT, str(instance.rasm))

            # Yuz aniqlash service ni chaqiramiz
            yuzlar_soni, natija_yoli = yuz_aniqlash(rasm_yoli)

            # Natijani saqlaymiz
            instance.yuzlar_soni = yuzlar_soni
            instance.natija_rasm = natija_yoli
            instance.holat = RasmYuklash.Holat.BAJARILDI
            instance.save()

        except Exception as e:
            # Xato bo'lsa — xato xabarini saqlaymiz
            instance.holat = RasmYuklash.Holat.XATO
            instance.xato_xabar = str(e)
            instance.save()


class RasmListView(generics.ListAPIView):
    """
    GET — barcha yuklangan rasmlar ro'yxati.
    """
    queryset = RasmYuklash.objects.all()
    serializer_class = RasmYuklashSerializer
    permission_classes = [permissions.IsAuthenticated]


class LivenessView(generics.CreateAPIView):
    """
    POST — 3 ta rasm yuborish va liveness tekshirish.
    
    Foydalanuvchi:
    1. Ko'z ochiq rasm yuboradi
    2. Ko'z yumiq rasm yuboradi  
    3. Ko'z ochiq rasm yuboradi
    
    Tizim EAR o'zgarishini tekshiradi.
    """
    queryset = LivenessTest.objects.all()
    serializer_class = LivenessSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # Unikal session_id yaratish
        session_id = str(uuid.uuid4())[:8]
        instance = serializer.save(
            session_id=session_id,
            natija=LivenessTest.Natija.KUTILMOQDA
        )

        try:
            # Har bir rasm uchun EAR hisoblash
            ear_1, _ = ko_z_aniqlash_haar(
                os.path.join(settings.MEDIA_ROOT, str(instance.rasm_1))
            )
            ear_2, _ = ko_z_aniqlash_haar(
                os.path.join(settings.MEDIA_ROOT, str(instance.rasm_2))
            )
            ear_3, _ = ko_z_aniqlash_haar(
                os.path.join(settings.MEDIA_ROOT, str(instance.rasm_3))
            )

            # Liveness tekshirish
            jonlimi, ishonch = liveness_tekshir(ear_1, ear_2, ear_3)

            instance.ear_1 = ear_1
            instance.ear_2 = ear_2
            instance.ear_3 = ear_3
            instance.natija = LivenessTest.Natija.JONLI if jonlimi else LivenessTest.Natija.SOXTA
            instance.ishonch_darajasi = ishonch
            instance.save()

        except Exception as e:
            instance.natija = LivenessTest.Natija.XATO
            instance.xato_xabar = str(e)
            instance.save()


class LivenessListView(generics.ListAPIView):
    queryset = LivenessTest.objects.all()
    serializer_class = LivenessSerializer
    permission_classes = [permissions.IsAuthenticated]