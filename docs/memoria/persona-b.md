# Memoria – Persona B

**Nombre y apellidos:** María Alejandra Quintero Ferro

## Qué he hecho

Me ha tocado la parte de Docker y los dos primeros pipelines. Antes de empezar revisé la PR de Marc, porque todo lo mío depende de su API, y le dejé algunos comentarios.

**Docker.** He creado el Dockerfile a partir de Python 3.12 slim. Primero se instalan las dependencias y después se copia el código, así no hay que reinstalar todo cada vez que cambia algo en la API. La aplicación se ejecuta con un usuario sin permisos de administrador y la base de datos se guarda en `/data`. También he añadido el `.dockerignore`, para no meter en la imagen archivos que no hacen falta, y un archivo `VERSION`.

Lo probé en mi ordenador: construí la imagen, arranqué el contenedor y creé un estudiante de prueba desde `/docs`. Después borré el contenedor, lo volví a crear y el estudiante seguía ahí, gracias al volumen.

**Pipeline de integración (`pull-request.yml`).** Se ejecuta con cada PR hacia `main`. Pasa ruff y los tests y, si todo va bien, comprueba que la imagen se puede construir. No la publica, porque ese código todavía no está aprobado.

**Pipeline de construcción (`main.yml`).** Se ejecuta cuando se fusiona algo en `main`. Vuelve a pasar los tests y publica la imagen en Docker Hub con tres etiquetas: `latest`, el SHA del commit, para saber de dónde salió, y la versión.

**Secretos.** He creado el repositorio en Docker Hub y un token con caducidad. En GitHub están guardados como `DOCKERHUB_USERNAME` y `DOCKERHUB_TOKEN`, así no aparecen en el código, que es público.

## PRs realizados

| PR | Rama | Descripción |
|----|------|-------------|
| #3 | `feature/docker` | Dockerfile, .dockerignore y versión de la imagen |

## Problemas encontrados

- **Mi rama no tenía el código de la API.** Tenía que crearla desde `main`, pero ahí todavía no estaba la API y sin ella no se podía construir la imagen. Lo que hice fue probar el Dockerfile sobre la rama donde sí estaba el código y, cuando funcionó, pasar solo mis tres archivos a `feature/docker`.
- **Tuve que configurar mi cuenta de Git.** Antes del primer commit quise asegurarme de que saliera con mi usuario de GitHub. Lo configuré solo para este proyecto, con el correo privado que da GitHub para no dejar el mío visible en un repo público.
- **Me lie al crear el archivo del pipeline.** Pegué la ruta `.github/workflows/pull-request.yml` en la terminal como si fuera un comando y me dio error. Al final creé primero la carpeta y luego el archivo con `New-Item`.
- **Me equivoqué en el pipeline de construcción.** Había puesto `push: false`, con lo que la imagen no se habría publicado, y el archivo de la versión y el nombre del secreto del token tampoco estaban bien. Lo vi al repasarlo y lo corregí antes de hacer el commit.