from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Fuqaro
from .serializers import FuqaroSerializer
from .permissions import IsModeratorOrAdmin


class FuqaroViewSet(viewsets.ModelViewSet):
    queryset = Fuqaro.objects.all()
    serializer_class = FuqaroSerializer
    # Endi bu permission ishlatiladi
    permission_classes = [IsModeratorOrAdmin]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['jins']
    search_fields = ['ism', 'familiya', 'pasport_seriya', 'telefon']
    ordering_fields = ['familiya', 'tugilgan_kun', 'yaratilgan']

    def get_permissions(self):
        """
        Har bir action uchun alohida permission belgilash mumkin.
        statistika — faqat admin ko'ra oladi.
        """
        if self.action == 'statistika':
            from rest_framework.permissions import IsAdminUser
            return [IsAdminUser()]
        return super().get_permissions()

    @action(detail=False, methods=['get'], url_path='statistika')
    def statistika(self, request):
        jami = Fuqaro.objects.count()
        erkaklar = Fuqaro.objects.filter(jins='E').count()
        ayollar = Fuqaro.objects.filter(jins='A').count()

        return Response({
            'jami_fuqarolar': jami,
            'erkaklar': erkaklar,
            'ayollar': ayollar,
        })