from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CompanyViewSet

# Crear el router y registrar el viewset
router = DefaultRouter()
router.register(r'companies', CompanyViewSet, basename='company')

urlpatterns = [
    path('api/', include(router.urls)),
]