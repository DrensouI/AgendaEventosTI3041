Instalación y ejecución en Windows

Instala Python 3.12 y Node.js 24. No se necesitan permisos de administrador: el proyecto puede instalarse y ejecutarse desde CMD con los paquetes locales del usuario.

Abre CMD en la carpeta que contiene `manage.py` y `requirements.txt` y ejecuta una sola vez:

```cmd
iniciar_todo.cmd
```

El archivo CMD crea el entorno virtual `.venv`, instala las dependencias, aplica las migraciones y abre dos terminales: Django en el puerto 8000 y Next.js en el puerto 3000. La primera ejecución necesita internet.

- Backend y Swagger: http://127.0.0.1:8000/api/docs/
- Frontend: http://localhost:3000

Para detener los servidores, presiona `Ctrl+C` en las dos terminales que abrió el script.

## Declaración de uso de IA

La IA ayudó a configurar la autenticación JWT y los permisos para que solo el organizador pueda editar o eliminar su evento ya que no pude hacerlo yo. También ayudó a crear el script CMD para automatizar la instalación de dependencias, las migraciones y el inicio de Django y Next.js.
