# Problemas encontrados y cómo los resolvimos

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
