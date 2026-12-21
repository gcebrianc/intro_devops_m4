# Reparto de trabajo – Proyecto final DevOps (PontIA)

> Documento interno del equipo. Aquí se explica **qué le toca a cada uno**, **en qué carpeta trabaja** y **en qué orden**.
> El `README.md` definitivo lo escribe la Persona C al final; este archivo es solo para organizarnos.
>
> Enunciado y plan originales: [docs/enunciado/proyecto_final.pdf](docs/enunciado/proyecto_final.pdf) y [docs/enunciado/prueba_plan.pdf](docs/enunciado/prueba_plan.pdf).

## Equipo

| Rol | Nombre y apellidos | Usuario GitHub | Área |
|-----|--------------------|----------------|------|
| Persona A | _(rellenar)_ | _(rellenar)_ | API + tests |
| Persona B | _(rellenar)_ | _(rellenar)_ | Docker + pipelines 1 y 2 |
| Persona C | _(rellenar)_ | _(rellenar)_ | Azure + pipeline 3 + README + memoria |

## Qué vamos a construir

Una API muy sencilla en **FastAPI** con `/health` y un **CRUD de tareas**, que:

1. Se prueba con **pytest** en cada pull request (pipeline de integración).
2. Se empaqueta en una imagen **Docker** que se publica en **Docker Hub** en cada push a `main` (pipeline de construcción).
3. Se despliega a mano en un **Azure Container App** que nos da el profe (pipeline de despliegue).

---

## Paso 0 – Todos juntos (día 1)

- [ ] Mandar el grupo por Discord (el plazo era el 17/12: escribir hoy al profe).
- [ ] Crear el repo en GitHub y subir esta estructura inicial.
- [ ] Añadir como colaboradores a **joseagcv@gmail.com** y a los 3 miembros.
- [ ] Proteger `main` (Settings → Branches): PR obligatorio, 1 aprobación y que pase el pipeline 1 antes de fusionar.
- [ ] Rellenar la tabla de "Equipo" de arriba.

### Normas de Git (cuentan para la nota)

- **Nadie sube directo a `main`.** Cada tarea va en su rama `feature/xxx`.
- Commits pequeños con mensajes claros, por ejemplo: `Añade endpoint /health`, `Añade test de crear tarea`.
- Cada persona hace **al menos 2 PRs** correctos, en verde y aceptados (abajo tenéis las ramas propuestas).
- Revisión cruzada con comentarios reales: **A revisa a B, B revisa a C, C revisa a A**.
- Nunca subir contraseñas ni tokens: todo va en **GitHub Secrets / Variables**.
- Cualquier problema que os encontréis, apuntadlo en [PROBLEMAS.md](PROBLEMAS.md) en el momento (suma puntos).

---

## Estructura del repo y quién es dueño de cada carpeta

```
.
├── app/                        # Persona A – código de la API (FastAPI)
│   ├── __init__.py
│   ├── main.py                 #   (A) endpoints: /health + CRUD de tareas
│   ├── config.py               #   (A) lectura de variables de entorno
│   ├── database.py             #   (A) conexión a la BD (SQLite)
│   ├── models.py               #   (A) modelos SQLAlchemy
│   └── schemas.py              #   (A) esquemas Pydantic
├── tests/                      # Persona A – tests con pytest (mínimo 5)
│   ├── conftest.py
│   └── test_tasks.py
├── requirements.txt            # Persona A
├── .env.example                # Persona A – variables de entorno de ejemplo (sin secretos)
├── ruff.toml / .flake8         # Persona A – configuración del linter
├── Dockerfile                  # Persona B
├── .dockerignore               # Persona B
├── VERSION                     # Persona B – versión de la imagen (ej. 1.0.0)
├── .github/
│   └── workflows/
│       ├── pull-request.yml    # Persona B – Pipeline 1: integración
│       ├── main.yml            # Persona B – Pipeline 2: construcción y publicación
│       └── deploy.yml          # Persona C – Pipeline 3: despliegue en Azure
├── docs/
│   ├── enunciado/              # PDFs del enunciado (no tocar)
│   └── memoria/
│       ├── persona-a.md        # (A) qué ha hecho A
│       ├── persona-b.md        # (B) qué ha hecho B
│       ├── persona-c.md        # (C) qué ha hecho C
│       └── memoria.md          # (C) memoria final que junta todo
├── README.md                   # Persona C – README definitivo
├── PROBLEMAS.md                # Todos escriben, C lo ordena al final
└── readme_previo.md            # Este archivo
```

### Contrato entre personas (para poder trabajar en paralelo)

Para que B y C no tengan que esperar a A, acordamos desde ya:

| Cosa | Valor acordado |
|------|----------------|
| Lenguaje / versión | Python **3.12** |
| Framework | FastAPI + uvicorn |
| Comando de arranque | `uvicorn app.main:app --host 0.0.0.0 --port 8000` |
| Puerto | **8000** |
| Endpoint de salud | `GET /health` → `{"status": "ok"}` |
| Dependencias | `requirements.txt` en la raíz (incluye `pytest`, `httpx`, `pytest-cov`, `ruff`) |
| Ejecutar tests | `python -m pytest -v` desde la raíz |
| Variables de entorno | `DATABASE_URL` (por defecto `sqlite:///./tasks.db`), `APP_VERSION` (por defecto `1.0.0`) |
| Ruta BD en el contenedor | `sqlite:////data/tasks.db` |

Si alguien necesita cambiar algo de esta tabla, se avisa al grupo y se actualiza aquí.

---

## Persona A – La API y los tests

**Carpetas:** `app/`, `tests/`, `requirements.txt`, `.env.example`, config del linter, `docs/memoria/persona-a.md`.

### Tareas

- [ ] Crear la API con `/health` y 3-4 endpoints del CRUD de tareas:
  - `POST /tasks` – crear tarea
  - `GET /tasks` – listar tareas
  - `GET /tasks/{id}` – ver una tarea
  - `PUT/PATCH /tasks/{id}` – actualizar (marcar como hecha, cambiar título…)
  - `DELETE /tasks/{id}` – borrar
- [ ] Escribir **mínimo 5 tests** con pytest (usar BD SQLite en memoria en `conftest.py`, como en el repo de referencia).
- [ ] Crear `requirements.txt` con versiones fijadas.
- [ ] Configuración por **variables de entorno** (nada escrito a fuego): `app/config.py` + `.env.example`.
- [ ] Código limpio: nombres claros, carpetas ordenadas y linter (**ruff** o flake8) sin errores.
- [ ] Redactar la sección **"API"** de la memoria en `docs/memoria/persona-a.md` (endpoints, ejemplos de petición/respuesta, cómo correr los tests).

### Ramas / PRs propuestos (mínimo 2)

1. `feature/api-base` – `requirements.txt`, `app/` con `/health` + config por variables de entorno + primeros tests. **Prioridad máxima: B lo necesita para el Dockerfile.**
2. `feature/crud-tareas` – resto del CRUD + tests hasta llegar a 5 o más.
3. `feature/linter` – configuración de ruff/flake8 y limpieza del código.
4. `docs/memoria-api` – sección API de la memoria.

---

## Persona B – Docker y pipelines 1 y 2

**Carpetas:** `Dockerfile`, `.dockerignore`, `VERSION`, `.github/workflows/pull-request.yml`, `.github/workflows/main.yml`, `docs/memoria/persona-b.md`.

### Tareas

- [ ] Escribir el `Dockerfile` (base `python:3.12-slim`, puerto 8000, `DATABASE_URL` apuntando a `/data`) y el `.dockerignore` (venv, `__pycache__`, `.git`, tests, `*.db`…).
- [ ] Probar en local: `docker build -t tareas-api .` y `docker run -p 8000:8000 tareas-api` → abrir `http://localhost:8000/health`.
- [ ] Crear cuenta en **Docker Hub**, un repositorio y un **access token**.
- [ ] Guardar en GitHub: secret `DOCKERHUB_TOKEN`, y `DOCKERHUB_USERNAME` (+ `DOCKERHUB_REPO` como variable, opcional).
- [ ] **Pipeline 1 – integración** (`pull-request.yml`): en cada PR a `main` → instala dependencias, pasa el linter, ejecuta los tests y construye la imagen **sin publicarla** (`push: false`).
- [ ] **Pipeline 2 – construcción** (`main.yml`): en cada push a `main` → tests + build y **push a Docker Hub** con tag `latest`, tag con el **SHA del commit** y tag con `VERSION`.
- [ ] Dejar los dos pipelines **en verde**.
- [ ] Escribir en `docs/memoria/persona-b.md` cómo funciona cada pipeline y qué secretos/variables usa.

### Ramas / PRs propuestos (mínimo 2)

1. `feature/docker` – `Dockerfile`, `.dockerignore`, `VERSION`.
2. `feature/pipeline-integracion` – `pull-request.yml`. (Este es el que hay que marcar como obligatorio en la protección de `main`.)
3. `feature/pipeline-construccion` – `main.yml`.

> Mientras A termina la API, B puede ir preparando el Dockerfile contra el "contrato" de arriba.

---

## Persona C – Azure, README y memoria

**Carpetas:** `.github/workflows/deploy.yml`, `README.md`, `PROBLEMAS.md`, `docs/memoria/persona-c.md`, `docs/memoria/memoria.md`.

### Tareas

- [ ] Pedir al profe los datos del **Azure Container App** (grupo de recursos, nombre de la app, credenciales).
- [ ] Guardar en GitHub:
  - Secrets: `AZURE_CLIENT_ID`, `AZURE_CLIENT_SECRET`, `AZURE_SUBSCRIPTION_ID`, `AZURE_TENANT_ID` (o un único `AZURE_CREDENTIALS`).
  - Variables: `AZURE_RESOURCE_GROUP`, `AZURE_CONTAINER_APP_NAME`.
- [ ] **Pipeline 3 – despliegue** (`deploy.yml`): solo con `workflow_dispatch` (manual). Login en Azure → configurar registro de Docker Hub → `az containerapp update` con la imagen publicada por el pipeline 2.
- [ ] Comprobar que la app responde en la **URL pública** (`https://<app>/health`).
- [ ] Escribir el **README.md** definitivo: nombres y apellidos de los 3, qué hace el proyecto, estructura de carpetas, cómo funciona cada pipeline, cómo ejecutarlo en local (con y sin Docker).
- [ ] Mantener **PROBLEMAS.md** (cada problema + cómo se resolvió).
- [ ] Montar la **memoria final** en `docs/memoria/memoria.md` juntando las partes de A, B y C, con el link al repo y el reparto del trabajo.

### Ramas / PRs propuestos (mínimo 2)

1. `feature/pipeline-despliegue` – `deploy.yml`.
2. `docs/readme` – README definitivo.
3. `docs/memoria` – memoria final + `PROBLEMAS.md` ordenado.

> C puede empezar ya con el README y el borrador de `deploy.yml`; para probar el despliegue necesita que el pipeline 2 haya publicado la imagen.

---

## Calendario recomendado

| Días | Qué se hace |
|------|-------------|
| 1-2 | Paso 0. A empieza `feature/api-base`, B empieza `feature/docker`. C pide datos de Azure y empieza el README. |
| 3-4 | API + Docker listos. Pipeline 1 en verde. |
| 5-6 | Pipeline 2 publicando en Docker Hub. C hace el pipeline 3 con la imagen ya publicada. |
| 7 | Pruebas finales, README, memoria y PROBLEMAS.md. |

## Revisión cruzada de PRs

| Autor del PR | Revisor |
|--------------|---------|
| Persona A | Persona C |
| Persona B | Persona A |
| Persona C | Persona B |

## Checklist final (antes de entregar)

- [ ] Los 3 pipelines en verde
- [ ] App corriendo en Azure y `/health` respondiendo
- [ ] Profe (joseagcv@gmail.com) añadido como colaborador
- [ ] README con nombres y apellidos completos
- [ ] Sin contraseñas ni tokens en el código
- [ ] Cada persona con al menos 2 PRs aceptados
- [ ] Memoria con el link al repo y el reparto del trabajo
