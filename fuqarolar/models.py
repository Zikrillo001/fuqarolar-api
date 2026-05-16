from django.db import models


class Fuqaro(models.Model):
    
    class JinsChoices(models.TextChoices):
        ERKAK = 'E', 'Erkak'
        AYOL = 'A', 'Ayol'

    ism = models.CharField(max_length=100)
    familiya = models.CharField(max_length=100)
    tugilgan_kun = models.DateField()
    jins = models.CharField(max_length=1, choices=JinsChoices.choices)
    pasport_seriya = models.CharField(max_length=9, unique=True)  # AB1234567
    manzil = models.CharField(max_length=255)
    telefon = models.CharField(max_length=13, unique=True)  # +998901234567
    yaratilgan = models.DateTimeField(auto_now_add=True)
    yangilangan = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Fuqaro'
        verbose_name_plural = 'Fuqarolar'
        ordering = ['familiya', 'ism']

    def __str__(self):
        return f"{self.familiya} {self.ism} ({self.pasport_seriya})"