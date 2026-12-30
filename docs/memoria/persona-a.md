# Memoria – Persona A

Marc Nebot Ortega

## Qué he hecho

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


## PRs realizados

| PR | Rama | Descripción |
|----|------|-------------|
| #1 | `setupesquema-ramamain` | Esqueleto del repo y reparto del trabajo (`Plan_práctico.md`) |
| #2 | `feature/Marc_A` | API con `/health` y CRUD de estudiantes, tests, configuración y ruff |
| #9 | `feature/tests-extra` | Tests de email repetido y datos no válidos |
| #10 | `docs/memoria-api` | Memoria de la Persona A |
## Problemas encontrados
- El primer git push de la rama Me dio error porque la rama no existía todavía en GitHub. Se soluciona con `git push -u origin feature/Marc_A`.

- Time.sleep dentro de una función asíncrona.
Para los reintentos de conexión a la base de datos usé time.sleep(3) dentro del lifespan, que es asíncrono.Bloquee toda la aplicación mientras espera, y ruff lo marca como error (ASYNC251). Alejandra lo vio en la revisión y lo cambié por `await asyncio.sleep(3)`
- Los imports y ruff.
 Al añadir `import asyncio` lo puse al final de la lista y ruff falló por el orden. Lo arreglé con `ruff check --fix` y `ruff format`.
- Un email que parecía real en un repo público.
En los ejemplos y en los tests puse un email con pinta de real. No era el mío, pero lo cambié por `marc@example.com` para no publicar datos que pudieran ser de alguien.