from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import api

router = DefaultRouter()
router.register("categorias", api.CategoriaViewSet)
router.register("etiquetas", api.EtiquetaViewSet)
router.register("eventos", api.EventoViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
