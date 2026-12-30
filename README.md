# API de estudiantes con CI/CD

Proyecto final del módulo de Introducción a DevOps del Máster en IA, Cloud Computing y DevOps de PontIA.

Es una API sencilla para gestionar los estudiantes apuntados a un máster. Lo importante del proyecto es el camino que sigue el código: se prueba solo en cada pull request, se empaqueta en una imagen Docker que se publica en Docker Hub y se despliega en Azure Container Apps.

## Equipo

| Nombre y apellidos | Parte del trabajo |
|---|---|
| Marc Nebot Ortega | API y tests |
| María Alejandra Quintero Ferro | Docker y pipelines de integración y construcción |
| Gabriel Cebrián Chaustre | Pipeline de despliegue en Azure, README y memoria |

## Cómo funciona

```
Pull request  ->  Pipeline 1: tests + construir la imagen
      |
Merge a main  ->  Pipeline 2: tests + publicar la imagen en Docker Hub
      |
Botón manual  ->  Pipeline 3: desplegar la imagen en Azure Container Apps
```

## La API

Hecha con FastAPI, SQLAlchemy y SQLite, en Python 3.12.

| Método | Ruta | Qué hace |
|---|---|---|
| GET | `/` | Mensaje de bienvenida |
| GET | `/health` | Comprueba que la API está viva. Devuelve `{"status": "ok"}` |
| GET | `/estudiantes` | Lista todos los estudiantes |
| GET | `/estudiantes/{id}` | Devuelve un estudiante |
| POST | `/estudiantes` | Crea un estudiante |
| PUT | `/estudiantes/{id}` | Marca si un estudiante se ha titulado |
| DELETE | `/estudiantes/{id}` | Elimina un estudiante |

Si el estudiante no existe devuelve un 404, si el email ya está registrado un 409 y si los datos no son válidos un 422.

La documentación interactiva, donde se puede probar todo, está en `/docs`.

### Variables de entorno

| Variable | Para qué sirve | Valor por defecto |
|---|---|---|
| `DATABASE_URL` | Dónde está la base de datos | `sqlite:///./estudiantes.db` (en Docker, `sqlite:////data/estudiantes.db`) |
| `APP_VERSION` | Versión que se muestra en `/docs` | `1.0.0` |

En `.env.example` hay una plantilla. La API lee el archivo `.env` si existe, y ese archivo no se sube al repositorio.

## Ejecutarlo en local

### Con Docker

Usando la imagen ya publicada:

```bash
docker run --rm -p 8000:8000 maquiferro07/estudiantes-api:latest
```

O construyéndola desde el código:

```bash
docker build -t estudiantes-api .
docker run --rm -p 8000:8000 estudiantes-api
```

Los datos se pierden al borrar el contenedor. Para conservarlos, añade un volumen: `-v estudiantes-data:/data`.

### Sin Docker

Hace falta Python 3.12.

```bash
python -m venv .venv
source .venv/bin/activate      # En Windows (PowerShell): .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

En los dos casos la API queda en http://localhost:8000 y la documentación en http://localhost:8000/docs.

### Tests y linter

```bash
python -m pytest -v
ruff check .
```

Los tests usan una base de datos en memoria, así que no tocan los datos locales.

## Pipelines

Están en `.github/workflows/`. Los tres parten de los que vimos en clase, adaptados a nuestro proyecto.

### 1. Integración (`pull-request.yml`)

Se ejecuta en cada pull request hacia `main`:

1. Instala las dependencias y pasa los tests.
2. Publica el resultado y la cobertura como comentario en la pull request.
3. Construye la imagen Docker, sin publicarla, para comprobar que funciona.

### 2. Construcción (`main.yml`)

Se ejecuta en cada cambio que llega a `main`:

1. Vuelve a pasar los tests. Si fallan, no sigue.
2. Construye la imagen y la publica en Docker Hub con tres etiquetas: `latest`, el SHA del commit y la versión del archivo `VERSION`.

Imagen publicada: https://hub.docker.com/r/maquiferro07/estudiantes-api

### 3. Despliegue (`deploy.yml`)

Se lanza solo a mano, desde **Actions > Despliegue de la imagen > Run workflow**:

1. Inicia sesión en Azure.
2. Da acceso al Container App a nuestro Docker Hub.
3. Actualiza el Container App con la imagen `latest` y sus variables de entorno.

Antes de lanzarlo, el pipeline 2 tiene que haber publicado la imagen.

En Azure no hemos configurado almacenamiento persistente, así que los datos se pueden perder si el contenedor se reinicia.

### Secrets y variables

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

## Estructura del repositorio

```
.
├── .github/workflows/
│   ├── pull-request.yml     # Pipeline 1: integración
│   ├── main.yml             # Pipeline 2: construcción y publicación
│   └── deploy.yml           # Pipeline 3: despliegue en Azure
├── app/
│   ├── main.py              # Endpoints
│   ├── config.py            # Lectura de las variables de entorno
│   ├── database.py          # Conexión a la base de datos
│   ├── models.py            # Tablas
│   └── schemas.py           # Validación de los datos de entrada y salida
├── tests/                   # Tests con pytest
├── docs/memoria/            # Memoria del proyecto
├── Dockerfile
├── VERSION                  # Versión de la imagen
├── requirements.txt         # Dependencias
├── ruff.toml                # Configuración del linter
├── .env.example             # Plantilla de variables de entorno
├── PROBLEMAS.md             # Problemas encontrados y cómo los resolvimos
└── Plan_práctico.md         # Reparto inicial del trabajo
```

## Forma de trabajo

- Nadie sube directamente a `main`. Cada tarea va en su rama y entra por pull request.
- Para fusionar hace falta la aprobación de otra persona del equipo y que pase el check `PR - Test`.
- Las contraseñas y los tokens están en GitHub Secrets, nunca en el código.
