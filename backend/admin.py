from django.contrib import admin
from .models import Categoria, Etiqueta, Evento

admin.site.register([Categoria, Etiqueta, Evento])
