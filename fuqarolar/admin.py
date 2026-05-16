from django.contrib import admin
from .models import Fuqaro


@admin.register(Fuqaro)
class FuqaroAdmin(admin.ModelAdmin):
    # Ro'yxatda qaysi ustunlar ko'rinsin
    list_display = ['familiya', 'ism', 'pasport_seriya', 'telefon', 'jins', 'yaratilgan']
    
    # O'ng tomonda filter paneli
    list_filter = ['jins']
    
    # Qidiruv qaysi fieldlar bo'yicha ishlaydi
    search_fields = ['ism', 'familiya', 'pasport_seriya']
    
    # Ro'yxatda nechta element ko'rinsin
    list_per_page = 25