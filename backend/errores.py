from django.http import JsonResponse
from rest_framework.views import exception_handler


def manejar_error(exc, context):
    respuesta = exception_handler(exc, context)
    # SimpleJWT agrega datos extra cuando el token es inválido.
    if respuesta is not None and respuesta.status_code == 401:
        respuesta.data = {"detail": str(respuesta.data["detail"])}
    return respuesta


def no_encontrado(request, exception):
    return JsonResponse({"detail": "Ruta no encontrada."}, status=404)


def error_interno(request):
    return JsonResponse({"detail": "Error del servidor."}, status=500)
