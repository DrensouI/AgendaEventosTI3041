from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include("backend.urls")),
]

handler404 = "backend.errores.no_encontrado"
handler500 = "backend.errores.error_interno"
