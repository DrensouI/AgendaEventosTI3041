from rest_framework import generics, permissions
from rest_framework import mixins, viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Categoria, Etiqueta, Evento
from .serializers import RegistroSerializer, UsuarioSerializer
from .serializers import CategoriaSerializer, EtiquetaSerializer, EventoSerializer


class ListaYCreacion(mixins.ListModelMixin, mixins.CreateModelMixin, viewsets.GenericViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]


class CategoriaViewSet(ListaYCreacion):
    queryset = Categoria.objects.order_by("nombre")
    serializer_class = CategoriaSerializer


class EtiquetaViewSet(ListaYCreacion):
    queryset = Etiqueta.objects.order_by("nombre")
    serializer_class = EtiquetaSerializer


class EventoViewSet(mixins.RetrieveModelMixin, ListaYCreacion):
    queryset = Evento.objects.select_related("categoria", "organizador").prefetch_related("etiquetas")
    serializer_class = EventoSerializer

    def perform_create(self, serializer):
        serializer.save(organizador=self.request.user)


class RegistroView(generics.CreateAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = RegistroSerializer


class PerfilView(generics.RetrieveAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = UsuarioSerializer

    def get_object(self):
        return self.request.user
