from rest_framework import generics, permissions
from django.db.models.deletion import ProtectedError
from rest_framework import filters, mixins, status, viewsets
from rest_framework.response import Response

from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .pagination import PaginacionEventos
from .permissions import EsOrganizador
from .models import Categoria, Etiqueta, Evento
from .serializers import RegistroSerializer, UsuarioSerializer
from .serializers import CategoriaSerializer, EtiquetaSerializer, EventoSerializer


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.order_by("nombre")
    serializer_class = CategoriaSerializer

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"detail": "La categoría tiene eventos asociados."},
                status=status.HTTP_409_CONFLICT
            )


class EtiquetaViewSet(mixins.ListModelMixin, mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = Etiqueta.objects.order_by("nombre")
    serializer_class = EtiquetaSerializer


class EventoViewSet(viewsets.ModelViewSet):
    queryset = Evento.objects.select_related("categoria", "organizador").prefetch_related("etiquetas")
    serializer_class = EventoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, EsOrganizador]

    pagination_class = PaginacionEventos
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["titulo", "descripcion", "lugar"]
    ordering_fields = ["titulo", "id"]
    ordering = ["titulo", "id"]

    def get_queryset(self):
        eventos = super().get_queryset()
        if self.action != "list":
            return eventos

        parametros = self.request.query_params
        categoria = parametros.get("categoria", "")
        if categoria.isdecimal() and len(categoria) <= 18:
            eventos = eventos.filter(categoria_id=int(categoria))

        usuario = self.request.user
        if parametros.get("mios") == "1" and usuario.is_authenticated:
            eventos = eventos.filter(organizador=usuario)
        return eventos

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
