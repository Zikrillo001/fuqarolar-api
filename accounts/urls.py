from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterView, MeView

urlpatterns = [
    # Ro'yxatdan o'tish
    path('register/', RegisterView.as_view(), name='register'),

    # Login — access va refresh token beradi
    path('login/', TokenObtainPairView.as_view(), name='login'),

    # Yangi access token olish (refresh token bilan)
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # O'z ma'lumotlarini ko'rish
    path('me/', MeView.as_view(), name='me'),
]