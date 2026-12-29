# Memoria: Persona C

**Nombre y apellidos:** Gabriel Cebrián

## Qué he hecho

Me he encargado del despliegue en Azure y de la configuración del repositorio.

### Configuración del repositorio

- El repositorio está en mi cuenta de GitHub. Protegí la rama `main` con un ruleset: todos los cambios entran por pull request y con la aprobación de un compañero.
- Creé las dos variables de Azure que usa el despliegue: `AZURE_RESOURCE_GROUP` y `AZURE_CONTAINER_APP_NAME`. Los secrets los creó Alejandra.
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

## PRs realizados

| PR | Rama | Descripción |
|----|------|-------------|
| #4 | `feature/Azure_persona_C` | Pipeline de despliegue manual en Azure |
| _(rellenar)_ | `docs/readme` | README del proyecto |
| _(rellenar)_ | `docs/memoria-c` | Mi parte de la memoria |

## Problemas encontrados

- **Error 403 al hacer push.** Windows usaba mi cuenta de GitHub del trabajo, que no tiene acceso a este repositorio. Lo resolví indicando mi usuario personal en la dirección del remoto.
- **La variable de la versión tenía otro nombre.** El pipeline de clase usa `VERSION`, pero nuestra API lee `APP_VERSION`. El despliegue habría salido en verde sin aplicar el valor.
- **El usuario de Docker Hub estaba solo como secret.** El pipeline lo lee como variable, así que habría llegado vacío. Se creó también como variable.
- **Faltaba el grupo de recursos.** No estaba entre los datos iniciales, así que se lo pedí al profesor.
