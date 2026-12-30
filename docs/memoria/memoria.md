# Memoria final: Proyecto DevOps

Módulo de Introducción a DevOps. Máster en IA, Cloud Computing y DevOps, PontIA.

- **Repositorio:** https://github.com/gcebrianc/intro_devops_m4
- **Imagen en Docker Hub:** https://hub.docker.com/r/maquiferro07/estudiantes-api
- **App en Azure:** Container App `ca-devops-grupo-5`. Está apagada y la arranca el profesor al corregir, así que no incluimos la URL.

## 1. Equipo y reparto del trabajo

| Nombre y apellidos | Parte del trabajo |
|---|---|
| Marc Nebot Ortega | API y tests |
| María Alejandra Quintero Ferro | Docker y pipelines de integración y construcción |
| Gabriel Cebrián Chaustre | Pipeline de despliegue en Azure, README y memoria |

Hemos construido una API para gestionar los estudiantes de un máster y tres pipelines que la llevan desde el código hasta Azure:

1. **Integración:** en cada pull request pasa los tests y comprueba que la imagen se construye.
2. **Construcción:** en cada cambio en `main` publica la imagen en Docker Hub.
3. **Despliegue:** a mano, actualiza la aplicación en Azure con la última imagen.

Cada tarea se hizo en su propia rama y entró en `main` por pull request:

| PR | Autor | Rama | Qué aporta |
|----|-------|------|------------|
| #1 | Marc | `setupesquema-ramamain` | Estructura inicial y reparto del trabajo |
| #2 | Marc | `feature/Marc_A` | API y tests |
| #3 | Alejandra | `feature/docker` | Dockerfile, `.dockerignore` y versión |
| #4 | Gabriel | `feature/Azure_persona_C` | Pipeline de despliegue |
| #5 | Alejandra | `feature/pipeline-integracion` | Pipeline de integración |
| #6 | Alejandra | `feature/pipeline-construccion` | Pipeline de construcción |
| #7 | Alejandra | `docs/memoria-b` | Memoria de Alejandra |
| #8 | Gabriel | `docs/readme` | README y memoria de Gabriel |
| #9 | Marc | `feature/tests-extra` | Tests de email repetido y datos no válidos |
| #10 | Marc | `docs/memoria-api` | Memoria de Marc |
| #11 | Gabriel | `docs/problemas` | Problemas encontrados |
| #12 | Gabriel | `docs/memoria-final` | Memoria final |

La API tiene ahora 11 tests, con un 93 % de cobertura. En la parte de Alejandra aparecen 6 porque la escribió antes de la PR #9.

Las secciones 2, 3 y 4 las ha escrito cada uno en primera persona.

## 2. API

_Escrito por Marc._

Me ha tocado la API y sus tests. El resto del proyecto (Docker, pipelines y despliegue) depende de ella, así que era lo primero que tenía que estar en `main`.

Es una API en FastAPI para gestionar los estudiantes apuntados al máster. Tiene estos endpoints:

| Método | Ruta | Qué hace | Respuestas |
|--------|------|----------|------------|
| GET | `/health` | Comprueba que la API está viva | 200 `{"status": "ok"}` |
| GET | `/estudiantes` | Lista todos los estudiantes | 200 |
| GET | `/estudiantes/{id}` | Devuelve un estudiante | 200, 404 si no existe |
| POST | `/estudiantes` | Da de alta a un estudiante | 201, 409 si el email ya existe, 422 si los datos no son válidos |
| PUT | `/estudiantes/{id}` | Marca si se ha titulado | 200, 404, 422 |
| DELETE | `/estudiantes/{id}` | Da de baja a un estudiante | 204, 404 |

Ejemplo:

    POST /estudiantes
    {
      "nombre": "Marc",
      "apellidos": "Nebot Ortega",
      "email": "marc@example.com",
      "edad": 25,
      "estudios_previos": "Grado en Ingeniería Informática",
      "master": "Máster en DevOps"
    }

## 3. Docker y pipelines de integración y construcción

_Escrito por Alejandra._

Me ha tocado la parte de Docker y los dos primeros pipelines. Antes de empezar revisé la PR de Marc, porque todo lo mío depende de su API, y le dejé algunos comentarios.

**Docker.** He creado el Dockerfile a partir de Python 3.12 slim. Primero se instalan las dependencias y después se copia el código, así no hay que reinstalar todo cada vez que cambia algo en la API. La aplicación se ejecuta con un usuario sin permisos de administrador y la base de datos se guarda en `/data`. También he añadido el `.dockerignore`, para no meter en la imagen archivos que no hacen falta, y un archivo `VERSION`.

Lo probé en mi ordenador: construí la imagen, arranqué el contenedor y creé un estudiante de prueba desde `/docs`. Después borré el contenedor, lo volví a crear y el estudiante seguía ahí, gracias al volumen.

**Pipeline de integración (`pull-request.yml`).** Se ejecuta con cada PR hacia `main`. Pasa los tests, deja el resultado y la cobertura en un comentario de la propia PR y comprueba que la imagen se puede construir. No la publica, porque ese código todavía no está aprobado.

**Pipeline de construcción (`main.yml`).** Se ejecuta cuando se fusiona algo en `main`. Vuelve a pasar los tests y publica la imagen en Docker Hub con tres etiquetas: `latest`, el SHA del commit, para saber de dónde salió, y la versión. Si llega un cambio nuevo mientras se está ejecutando, cancela el anterior y se queda con el último.

Los dos siguen el ejemplo que nos pasaron para el ejercicio, adaptado a nuestro proyecto.

**Variables y secretos.** He creado el repositorio en Docker Hub y un token con caducidad. El usuario y el nombre del repositorio están en GitHub como variables (`DOCKERHUB_USERNAME` y `DOCKERHUB_REPO`), porque no son datos sensibles. El token sí lo es, así que está guardado como secreto (`DOCKERHUB_TOKEN`).

**Revisiones.** He revisado y aprobado la PR #2 de Marc, después de que corrigiera lo que le comenté, y la #4 de Gabriel, donde comprobé que el nombre de la imagen y la ruta de la base de datos coincidían con lo mío.

### Resultado

Los dos pipelines han salido en verde. El de integración pasa los 6 tests, con un 89 % de cobertura, y construye la imagen. El de construcción se ejecutó al fusionar la PR #6 y publicó la imagen con sus tres etiquetas:

- **Imagen:** `maquiferro07/estudiantes-api`
- **Enlace:** https://hub.docker.com/r/maquiferro07/estudiantes-api

## 4. Despliegue en Azure

_Escrito por Gabriel._

Me he encargado del despliegue en Azure y de la configuración del repositorio.

### Configuración del repositorio

- El repositorio está en mi cuenta de GitHub. Protegí la rama `main` con un ruleset: todos los cambios entran por pull request y con la aprobación de un compañero.
- Creé las dos variables de Azure que usa el despliegue: `AZURE_RESOURCE_GROUP` y `AZURE_CONTAINER_APP_NAME`. Los cuatro secrets de Azure los creó Marc y los de Docker Hub, Alejandra.
- El criterio para separar unos de otras fue sencillo: si un dato permite entrar en un servicio, es un secret; si solo es un nombre, es una variable.

### Pipeline 3: despliegue (`deploy.yml`)

Partimos del pipeline visto en clase, con los mismos comandos, y lo adapté a nuestra API. Se lanza solo a mano y tiene tres pasos:

1. **Login en Azure**, con las cuatro credenciales guardadas como secrets.
2. **Acceso a Docker Hub**, para que el Container App pueda descargar nuestra imagen.
3. **Despliegue**, que actualiza el Container App `ca-devops-grupo-5` con la imagen `maquiferro07/estudiantes-api:latest` y le pasa las variables de entorno.

No descarga el código ni ejecuta tests, porque de eso se encargan los pipelines 1 y 2. Este solo despliega una imagen ya publicada.

### Revisión de compañeros

- **PR #2 (API):** revisé el código y dejé comentarios.
- **PR #3 (Docker):** detecté que el `.dockerignore` solo ignoraba `__pycache__` y `*.db` en la carpeta raíz. Después de la corrección, construí la imagen en local y comprobé que `/health` respondía.
- **PR #5 (pipeline de integración):** comprobé que la cobertura medía la carpeta correcta y que el pipeline falla si falla un test. Sugerí cambiar el nombre del paso "Build and push" a "Build image", porque ahí la imagen no se publica, y Alejandra lo cambió en la PR #6. También propuse recuperar el paso de `ruff`, pero lo dejamos fuera para seguir el ejemplo de clase.
- **PR #6 (pipeline de construcción):** comprobé que la imagen que publica es la misma que descarga mi despliegue.
- **PR #7 (memoria de Alejandra):** la leí para que su parte y la mía contaran lo mismo.

### Resultado

El pipeline ha salido en verde y ha actualizado el Container App `ca-devops-grupo-5` con nuestra imagen.

El primer intento falló por un permiso que faltaba en Azure (problema 15). Se resolvió con el profesor, sin cambiar el código del pipeline.

Como la aplicación está apagada hasta la corrección, no hemos podido comprobar `/health` en Azure. Lo que sí probé fue la imagen construida en local, donde responde bien.

## 5. Variables y secretos utilizados

Se configuran en **Settings > Secrets and variables > Actions**. Lo que permite entrar en un servicio es un secret, y lo que solo es un nombre es una variable.

| Nombre | Tipo | Lo usa |
|---|---|---|
| `AZURE_CLIENT_ID` | Secret | Pipeline 3 |
| `AZURE_CLIENT_SECRET` | Secret | Pipeline 3 |
| `AZURE_SUBSCRIPTION_ID` | Secret | Pipeline 3 |
| `AZURE_TENANT_ID` | Secret | Pipeline 3 |
| `DOCKERHUB_TOKEN` | Secret | Pipelines 2 y 3 |
| `DOCKERHUB_USERNAME` | Variable | Pipelines 2 y 3 |
| `DOCKERHUB_REPO` | Variable | Pipelines 2 y 3 |
| `AZURE_RESOURCE_GROUP` | Variable | Pipeline 3 |
| `AZURE_CONTAINER_APP_NAME` | Variable | Pipeline 3 |

## 6. Problemas encontrados

| # | Quién | PR | Problema | Cómo se resolvió |
|---|-------|----|----------|------------------|
| 1 | Marc | #2 | `time.sleep` dentro de una función asíncrona bloqueaba la aplicación mientras esperaba a la base de datos. | Lo detectó Alejandra al revisar la PR. Se cambió por `await asyncio.sleep`. |
| 2 | Marc | #2 | `.env.example` no se subía al repositorio, porque estaba en el `.gitignore`. | Se quitó del `.gitignore` y se subió como plantilla. El `.env` sigue ignorado. |
| 3 | Marc | #2 | Los ejemplos y los tests tenían un email que parecía real, y el repositorio es público. | Se cambió por `marc@example.com`, para no publicar datos que pudieran ser de alguien. |
| 4 | Marc | #2 | El primer `git push` de su rama dio error, porque la rama todavía no existía en GitHub. | Usó `git push -u origin feature/Marc_A`. |
| 5 | Marc | #2 | Al añadir `import asyncio` al final de la lista, `ruff` falló por el orden de los imports. | Lo arregló con `ruff check --fix` y `ruff format`. |
| 6 | Alejandra | #3 | Su rama no tenía el código de la API, así que no podía construir la imagen. | Probó el Dockerfile sobre la rama que sí tenía la API y después pasó solo sus tres archivos a `feature/docker`. |
| 7 | Alejandra | #3 | Tenía que asegurarse de que los commits salieran con su usuario de GitHub, sin mostrar su correo. | Configuró Git solo para este proyecto, con el correo privado que da GitHub. |
| 8 | Alejandra | #3 | El `.dockerignore` solo ignoraba `__pycache__` y `*.db` en la carpeta raíz. | Lo detectó Gabriel al revisar la PR. Se corrigió con `**/__pycache__` y `**/*.db`. |
| 9 | Alejandra | #5 | Pegó la ruta del archivo del pipeline en la terminal como si fuera un comando y dio error. | Creó primero la carpeta y después el archivo con `New-Item`. |
| 10 | Alejandra | #5 | La cobertura se medía sobre `model`, una carpeta que no tenemos. Los tests pasaban, pero no salía el porcentaje. | Se cambió por `app`, que es donde está nuestro código. |
| 11 | Alejandra | #6 | La primera versión del pipeline de construcción tenía `push: false`, y el archivo de la versión y el nombre del secret del token no eran correctos. | Lo vio al repasarlo y lo corrigió antes del commit. |
| 12 | Gabriel | #4 | El pipeline de clase envía `VERSION`, pero nuestra API lee `APP_VERSION`. El despliegue habría salido en verde sin aplicar el valor. | Se cambió el nombre en `deploy.yml`. |
| 13 | Gabriel | #4 | El usuario de Docker Hub estaba solo como secret y el pipeline lo lee como variable, así que habría llegado vacío. | Se creó también como variable. |
| 14 | Gabriel | #4 | Faltaba el nombre del grupo de recursos de Azure, que no estaba entre los datos iniciales. | Se lo pidió al profesor. |
| 15 | Gabriel | #4 | El primer despliegue falló en `az containerapp registry set`. El login funcionaba, pero a la credencial de Azure le faltaba el permiso `managedEnvironments/join/action` sobre el entorno compartido. | Leyó el error, vio que no era del pipeline y avisó al profesor. Después de que él lo revisara, volvió a lanzarlo sin cambiar el código y salió en verde. |
