from django.urls import path
from .views import RasmYuklashView, RasmListView, LivenessView, LivenessListView

urlpatterns = [
    path('yuklash/', RasmYuklashView.as_view(), name='rasm-yuklash'),
    path('rasmlar/', RasmListView.as_view(), name='rasm-list'),
    path('liveness/', LivenessView.as_view(), name='liveness'),
    path('liveness/list/', LivenessListView.as_view(), name='liveness-list'),
    
]