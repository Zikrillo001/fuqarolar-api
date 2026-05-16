from rest_framework.routers import DefaultRouter
from .views import FuqaroViewSet

router = DefaultRouter()
router.register('fuqarolar', FuqaroViewSet, basename='fuqaro')

urlpatterns = router.urls