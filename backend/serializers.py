from rest_framework import serializers
from .models import Categoria, Etiqueta, Evento


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ["id", "nombre"]


class EtiquetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etiqueta
        fields = ["id", "nombre"]


class EventoSerializer(serializers.ModelSerializer):
    # El formulario envía los ids y recibe también el detalle para mostrarlo.
    categoria_detalle = CategoriaSerializer(source="categoria", read_only=True)
    etiquetas_detalle = EtiquetaSerializer(source="etiquetas", many=True, read_only=True)
    organizador = serializers.ReadOnlyField(source="organizador.username")

    class Meta:
        model = Evento
        fields = [
            "id", "titulo", "descripcion", "lugar", "categoria",
            "categoria_detalle", "etiquetas", "etiquetas_detalle", "organizador"
        ]
