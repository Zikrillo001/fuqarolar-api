from django.db import models


class RasmYuklash(models.Model):
    
    class Holat(models.TextChoices):
        KUTILMOQDA = 'K', 'Kutilmoqda'
        BAJARILDI = 'B', 'Bajarildi'
        XATO = 'X', 'Xato'

    rasm = models.ImageField(upload_to='yuklangan_rasmlar/')
    # Aniqlangan yuzlar soni
    yuzlar_soni = models.IntegerField(default=0)
    # Natija rasmi — yuzlar to'rtburchak bilan belgilangan
    natija_rasm = models.ImageField(
        upload_to='natija_rasmlar/',
        null=True,
        blank=True
    )
    holat = models.CharField(
        max_length=1,
        choices=Holat.choices,
        default=Holat.KUTILMOQDA
    )
    xato_xabar = models.TextField(null=True, blank=True)
    yaratilgan = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Rasm'
        verbose_name_plural = 'Rasmlar'
        ordering = ['-yaratilgan']

    def __str__(self):
        return f"Rasm #{self.id} — {self.yuzlar_soni} ta yuz"


class LivenessTest(models.Model):

    class Natija(models.TextChoices):
        KUTILMOQDA = 'K', 'Kutilmoqda'
        JONLI = 'J', 'Jonli odam'
        SOXTA = 'S', 'Soxta (fotosurat)'
        XATO = 'X', 'Xato'

    # Foydalanuvchi yuborgan rasmlar (JSON ro'yxat sifatida)
    session_id = models.CharField(max_length=100, unique=True)
    rasm_1 = models.ImageField(upload_to='liveness/', null=True, blank=True)
    rasm_2 = models.ImageField(upload_to='liveness/', null=True, blank=True)
    rasm_3 = models.ImageField(upload_to='liveness/', null=True, blank=True)

    # Ko'z ochiqlik darajasi har rasm uchun
    ear_1 = models.FloatField(null=True, blank=True)  # Eye Aspect Ratio
    ear_2 = models.FloatField(null=True, blank=True)
    ear_3 = models.FloatField(null=True, blank=True)

    natija = models.CharField(
        max_length=1,
        choices=Natija.choices,
        default=Natija.KUTILMOQDA
    )
    ishonch_darajasi = models.FloatField(default=0.0)  # 0.0 dan 1.0 gacha
    xato_xabar = models.TextField(null=True, blank=True)
    yaratilgan = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Liveness Test'
        ordering = ['-yaratilgan']

    def __str__(self):
        return f"Session {self.session_id} — {self.get_natija_display()}"

class YuzSolishtirish(models.Model):

    class Natija(models.TextChoices):
        KUTILMOQDA = 'K', 'Kutilmoqda'
        BIR_ODAM = 'B', 'Bir odam'
        BOSHQA_ODAM = 'X', 'Boshqa odam'
        XATO = 'E', 'Xato'

    # Pasport rasmi (etalon)
    rasm_1 = models.ImageField(upload_to='solishtirish/')
    # Kamera rasmi (tekshirilayotgan)
    rasm_2 = models.ImageField(upload_to='solishtirish/')

    natija = models.CharField(
        max_length=1,
        choices=Natija.choices,
        default=Natija.KUTILMOQDA
    )
    # O'xshashlik darajasi — 0.0 dan 1.0 gacha
    oxshashlik = models.FloatField(default=0.0)
    # Masofa — qanchalik kichik, shunchalik o'xshash
    masofa = models.FloatField(default=0.0)

    xato_xabar = models.TextField(null=True, blank=True)
    yaratilgan = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Yuz Solishtirish'
        ordering = ['-yaratilgan']

    def __str__(self):
        return f"Solishtirish #{self.id} — {self.get_natija_display()} ({self.oxshashlik:.0%})"