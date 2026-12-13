# Agenda de eventos

Evaluación 4 de Programación Back End, TI3041. El backend usa Django REST Framework y SQLite. La carpeta backend/templates/Frontend_Eventos contiene la aplicación entregada por el profesor. El frontend se ejecuta con Next.js. Django usa config/ para la configuración y backend/ para la aplicación.

## Ejecutar en Windows

Con Python 3.12 y Node.js 24 instalados, abrir dos terminales de PowerShell en la carpeta del proyecto. La primera instalación necesita internet.

1. En la primera ejecutar `.\iniciar.cmd`. Crea el entorno virtual, instala las dependencias y aplica las migraciones. Esperar a que Django escuche en el puerto 8000.
2. En la segunda ejecutar `.\iniciar_front.cmd`. Esperar a que Next.js esté listo.
3. Abrir [la agenda](http://localhost:3000), registrar un usuario de prueba e iniciar sesión. Crear una categoría, una etiqueta y un evento.
4. Abrir [el diagnóstico](http://localhost:3000/diagnostico) y ejecutar la verificación. Crea datos de prueba. Usar una base de desarrollo.
5. Para detener los servidores presionar Ctrl+C en cada terminal.

La base de datos, las claves y los paquetes instalados quedan fuera de Git. La clave local de desarrollo se genera al iniciar. La API está en http://127.0.0.1:8000/api/v1/ y Swagger en http://127.0.0.1:8000/api/docs/.

## Pruebas

Desde la raíz, ejecutar `.\.venv\Scripts\python.exe manage.py test`. Django utiliza una base temporal. Para ejecutar el verificador del profesor con el backend encendido, abrir otra terminal en backend/templates/Frontend_Eventos y ejecutar `npm.cmd run verificar`.

Con la extensión REST Client de VS Code, abrir pruebas.http y ejecutar las solicitudes en orden. El usuario de prueba incluye la hora de registro. Usar solamente datos de prueba. La base SQLite se crea con las migraciones al iniciar.

## Cómo seguir una petición

- Las rutas de backend/urls.py llevan a las vistas de backend/api.py. El modelo Evento tiene una categoría opcional y varias etiquetas.
- En backend/serializers.py se validan los campos. El título debe tener 3 caracteres y la descripción 10 como mínimo, después de quitar espacios en los extremos.
- perform_create toma al organizador del usuario identificado. En backend/permissions.py se compara al usuario con el organizador antes de editar o borrar.
- Un token de acceso dura 30 minutos. El de renovación dura un día. El perfil se obtiene a partir del token de acceso.
- Una petición de edición sin identificación recibe 401. Después se comprueba si existe el evento (404), si pertenece al usuario (403) y si los datos son válidos (400).
- Al borrar una categoría en uso, PROTECT impide perder la relación y la vista responde 409. Borrar un evento devuelve 204 sin cuerpo.

## Ejercicio para la defensa

En una rama de práctica, agregar un filtro opcional por lugar dentro de get_queryset. Probar con un lugar que exista y otro que no exista. El segundo debe devolver count igual a 0. Sin parámetro, el listado debe seguir igual. Repetir las pruebas y el diagnóstico.

## Uso de IA

Se usó ChatGPT con Codex para revisar la pauta y las presentaciones, generar el backend, las pruebas y la documentación, y ejecutar el verificador por consola. Se adaptaron los ejemplos de clase para paginar solo eventos de seis en seis, incluir el lugar en la búsqueda y devolver únicamente detail ante un JWT inválido. El frontend proviene del material docente. El historial se reorganizó a partir de la implementación anterior para separar las funciones y colocar el material del profesor al inicio. No representa 15 sesiones de laboratorio.
