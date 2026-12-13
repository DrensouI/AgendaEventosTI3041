from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import Categoria, Evento


class PruebasEventos(APITestCase):
    url = "/api/v1/eventos/"

    def setUp(self):
        self.ana = User.objects.create_user("ana")
        self.beto = User.objects.create_user("beto")
        self.datos = {
            "titulo": "Feria de libros",
            "descripcion": "Intercambio de libros usados",
            "lugar": "Plaza de Copiapó",
        }
        self.categoria = Categoria.objects.create(nombre="Cultura")
        evento = Evento.objects.create(**self.datos, categoria=self.categoria, organizador=self.ana)
        self.detalle = f"{self.url}{evento.id}/"

    def test_lista_publica(self):
        respuesta = self.client.get(self.url)
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.data["count"], 1)

    def test_paginacion(self):
        for i in range(6):
            Evento.objects.create(**self.datos, organizador=self.beto)
        pagina = self.client.get(self.url).data
        self.assertEqual(len(pagina["results"]), 6)
        self.assertIsNotNone(pagina["next"])

    def test_buscar_por_lugar(self):
        self.assertEqual(self.client.get(self.url, {"search": "PLAZA"}).data["count"], 1)
        self.assertEqual(self.client.get(self.url, {"search": "estadio"}).data["count"], 0)

    def test_crear_sin_token(self):
        self.assertEqual(self.client.post(self.url, self.datos).status_code, 401)

    def test_organizador_sale_del_usuario(self):
        self.client.force_authenticate(self.ana)
        datos = dict(self.datos, organizador="beto")
        respuesta = self.client.post(self.url, datos, format="json")
        self.assertEqual(respuesta.status_code, 201)
        self.assertEqual(respuesta.data["organizador"], "ana")

    def test_errores_por_campo(self):
        self.client.force_authenticate(self.ana)
        datos = {"titulo": " ab ", "descripcion": "corta"}
        respuesta = self.client.post(self.url, datos, format="json")
        self.assertEqual(respuesta.status_code, 400)
        self.assertEqual(set(respuesta.data), {"titulo", "descripcion", "lugar"})

    def test_otro_usuario_no_puede_editar(self):
        self.client.force_authenticate(self.beto)
        respuesta = self.client.patch(self.detalle, {"titulo": "x"}, format="json")
        self.assertEqual(respuesta.status_code, 403)

    def test_categoria_ocupada(self):
        self.client.force_authenticate(self.ana)
        url = f"/api/v1/categorias/{self.categoria.id}/"
        self.assertEqual(self.client.delete(url).status_code, 409)
        self.assertEqual(self.client.delete(self.detalle).status_code, 204)
        self.assertEqual(self.client.delete(url).status_code, 204)

    def test_ambos_origenes(self):
        for origen in ["http://localhost:3000", "http://127.0.0.1:3000"]:
            respuesta = self.client.options(self.url, HTTP_ORIGIN=origen,
                                            HTTP_ACCESS_CONTROL_REQUEST_METHOD="POST")
            self.assertEqual(respuesta["Access-Control-Allow-Origin"], origen)
