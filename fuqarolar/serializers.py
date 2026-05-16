from rest_framework import serializers
from .models import Fuqaro


class FuqaroSerializer(serializers.ModelSerializer):
    
    jins_nomi = serializers.CharField(source='get_jins_display', read_only=True)
    yosh = serializers.SerializerMethodField()

    class Meta:
        model = Fuqaro
        fields = [
            'id',
            'ism',
            'familiya', 
            'tugilgan_kun',
            'jins',
            'jins_nomi',
            'yosh',
            'pasport_seriya',
            'manzil',
            'telefon',
            'yaratilgan',
            'yangilangan',
        ]
        read_only_fields = ['yaratilgan', 'yangilangan']

    def get_yosh(self, obj):
        from datetime import date
        bugun = date.today()
        yosh = bugun.year - obj.tugilgan_kun.year
        if (bugun.month, bugun.day) < (obj.tugilgan_kun.month, obj.tugilgan_kun.day):
            yosh -= 1
        return yosh

    def validate_pasport_seriya(self, value):
        value = value.upper()
        if len(value) != 9:
            raise serializers.ValidationError("Pasport seriyasi 9 ta belgidan iborat bo'lishi kerak.")
        if not value[:2].isalpha():
            raise serializers.ValidationError("Dastlabki 2 ta belgi harf bo'lishi kerak (masalan: AB).")
        if not value[2:].isdigit():
            raise serializers.ValidationError("Oxirgi 7 ta belgi raqam bo'lishi kerak.")
        return value

    def validate_telefon(self, value):
        if not value.startswith('+998'):
            raise serializers.ValidationError("Telefon +998 bilan boshlanishi kerak.")
        if len(value) != 13:
            raise serializers.ValidationError("Telefon formati: +998901234567")
        return value