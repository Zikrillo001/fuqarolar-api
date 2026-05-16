from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth.models import User
from .serializers import RegisterSerializer, UserSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    # Bu endpoint uchun token kerak emas — hamma ro'yxatdan o'ta oladi
    permission_classes = [permissions.AllowAny]


class MeView(APIView):
    # Faqat login qilgan foydalanuvchi o'zini ko'ra oladi
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)