from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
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
    titulo = serializers.CharField(min_length=3, max_length=200)
    descripcion = serializers.CharField(min_length=10)

    # El formulario env�a los ids y recibe tambi�n el detalle para mostrarlo.
    categoria_detalle = CategoriaSerializer(source="categoria", read_only=True)
    etiquetas_detalle = EtiquetaSerializer(source="etiquetas", many=True, read_only=True)
    organizador = serializers.ReadOnlyField(source="organizador.username")

    class Meta:
        model = Evento
        fields = [
            "id", "titulo", "descripcion", "lugar", "categoria",
            "categoria_detalle", "etiquetas", "etiquetas_detalle", "organizador"
        ]


class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]


class RegistroSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, trim_whitespace=False)
    password2 = serializers.CharField(write_only=True, trim_whitespace=False)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password", "password2"]

    def validate_password(self, value):
        usuario = User(username=str(self.initial_data.get("username", "")),
                       email=str(self.initial_data.get("email", "")))
        validate_password(value, usuario)
        return value

    def validate_password2(self, value):
        if value != self.initial_data.get("password"):
            raise serializers.ValidationError("Las contraseñas no coinciden.")
        return value

    def create(self, validated_data):
        validated_data.pop("password2")
        return User.objects.create_user(**validated_data)
