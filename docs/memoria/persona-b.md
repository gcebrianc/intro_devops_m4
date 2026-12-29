# Memoria – Persona B

**Nombre y apellidos:** María Alejandra Quintero Ferro

## Qué he hecho

Me ha tocado la parte de Docker y los dos primeros pipelines. Antes de empezar revisé la PR de Marc, porque todo lo mío depende de su API, y le dejé algunos comentarios.

**Docker.** He creado el Dockerfile a partir de Python 3.12 slim. Primero se instalan las dependencias y después se copia el código, así no hay que reinstalar todo cada vez que cambia algo en la API. La aplicación se ejecuta con un usuario sin permisos de administrador y la base de datos se guarda en `/data`. También he añadido el `.dockerignore`, para no meter en la imagen archivos que no hacen falta, y un archivo `VERSION`.

Lo probé en mi ordenador: construí la imagen, arranqué el contenedor y creé un estudiante de prueba desde `/docs`. Después borré el contenedor, lo volví a crear y el estudiante seguía ahí, gracias al volumen.

**Pipeline de integración (`pull-request.yml`).** Se ejecuta con cada PR hacia `main`. Pasa los tests, deja el resultado y la cobertura en un comentario de la propia PR y comprueba que la imagen se puede construir. No la publica, porque ese código todavía no está aprobado.

**Pipeline de construcción (`main.yml`).** Se ejecuta cuando se fusiona algo en `main`. Vuelve a pasar los tests y publica la imagen en Docker Hub con tres etiquetas: `latest`, el SHA del commit, para saber de dónde salió, y la versión. Si llega un cambio nuevo mientras se está ejecutando, cancela el anterior y se queda con el último.

Los dos siguen el ejemplo que nos pasaron para el ejercicio, adaptado a nuestro proyecto.

**Variables y secretos.** He creado el repositorio en Docker Hub y un token con caducidad. El usuario y el nombre del repositorio están en GitHub como variables (`DOCKERHUB_USERNAME` y `DOCKERHUB_REPO`), porque no son datos sensibles. El token sí lo es, así que está guardado como secreto (`DOCKERHUB_TOKEN`).

**Revisiones.** He revisado y aprobado la PR #2 de Marc, después de que corrigiera lo que le comenté, y la #4 de Gabriel, donde comprobé que el nombre de la imagen y la ruta de la base de datos coincidían con lo mío.

## Resultado

Los dos pipelines han salido en verde. El de integración pasa los 6 tests, con un 89 % de cobertura, y construye la imagen. El de construcción se ejecutó al fusionar la PR #6 y publicó la imagen con sus tres etiquetas:

- **Imagen:** `maquiferro07/estudiantes-api`
- **Enlace:** https://hub.docker.com/r/maquiferro07/estudiantes-api

## PRs realizados

| PR | Rama | Descripción |
|----|------|-------------|
| #3 | `feature/docker` | Dockerfile, .dockerignore y versión de la imagen |
| #5 | `feature/pipeline-integracion` | Pipeline de integración: tests, cobertura y construcción de la imagen |
| #6 | `feature/pipeline-construccion` | Pipeline de construcción: publica la imagen en Docker Hub |
| #7 | `docs/memoria-b` | Memoria de la Persona B |

## Problemas encontrados

- **Mi rama no tenía el código de la API.** Tenía que crearla desde `main`, pero ahí todavía no estaba la API y sin ella no se podía construir la imagen. Lo que hice fue probar el Dockerfile sobre la rama donde sí estaba el código y, cuando funcionó, pasar solo mis tres archivos a `feature/docker`.
- **Tuve que configurar mi cuenta de Git.** Antes del primer commit quise asegurarme de que saliera con mi usuario de GitHub. Lo configuré solo para este proyecto, con el correo privado que da GitHub para no dejar el mío visible en un repo público.
- **El `.dockerignore` no ignoraba todo lo que yo creía.** Había puesto `__pycache__` y `*.db`, pero así solo se aplica a la carpeta raíz. Gabriel lo vio al revisar mi PR y lo corregí con `**/__pycache__` y `**/*.db`.
- **Me lie al crear el archivo del pipeline.** Pegué la ruta `.github/workflows/pull-request.yml` en la terminal como si fuera un comando y me dio error. Al final creé primero la carpeta y luego el archivo con `New-Item`.
- **Me equivoqué en la primera versión del pipeline de construcción.** Había puesto `push: false`, con lo que la imagen no se habría publicado, y el archivo de la versión y el nombre del secreto del token tampoco estaban bien. Lo vi al repasarlo y lo corregí antes de hacer el commit.
- **La cobertura apuntaba a una carpeta que no tenemos.** Al adaptar el ejemplo vi que se medía sobre `model`, pero nuestro código está en `app`. Con esa ruta los tests pasaban igual, pero no salía el porcentaje de cobertura, así que la cambié.