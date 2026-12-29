# Imagen base con Python 3.12 ligero
FROM python:3.12-slim

# Carpeta de trabajo dentro del contenedor
WORKDIR /code

# Ruta de la base de datos
ENV DATABASE_URL=sqlite:////data/estudiantes.db

# Primero las dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Después el código de la API
COPY app ./app

# Usuario sin permisos de administrador, dueño de /data
RUN useradd --create-home appuser && mkdir /data && chown appuser /data
USER appuser

# Puerto de la API
EXPOSE 8000

# Arranque de la API
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]