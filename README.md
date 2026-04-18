# Flask MVC Developer Profile

Proyecto Flask con estructura MVC mínima que muestra el perfil de un developer.

## Ejecutar con Docker

1. Asegúrate de tener instalado Docker.
2. Desde la carpeta del proyecto (`c:\AS-TECSUP\CLAVES\aws-python`), construye la imagen:

```bash
docker build -t flask-developer-profile .
```

3. Ejecuta el contenedor y expone el puerto 5000. La aplicación se ejecuta dentro del contenedor en `0.0.0.0` para que el puerto se pueda mapear correctamente:

```bash
docker run --rm -p 5000:5000 flask-developer-profile
```

4. Abre tu navegador en:

```text
http://127.0.0.1:5000/
```

## Contenido del proyecto

- `app.py`: aplicación Flask y ruta principal
- `controllers/profile_controller.py`: controlador del perfil
- `models/developer.py`: modelo `Developer`
- `templates/index.html`: vista HTML
- `static/css/style.css`: estilos

## Notas

- El servidor se ejecuta en modo debug dentro del contenedor.
- Si deseas detener el contenedor, presiona `Ctrl+C`.