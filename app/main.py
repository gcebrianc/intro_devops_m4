"""API de estudiantes apuntados al máster: /health + CRUD de estudiantes."""

import logging
import sys
import time
from contextlib import asynccontextmanager
from typing import Annotated
import asyncio

from fastapi import Depends, FastAPI, HTTPException, Path, Request, Response, status
from fastapi.exception_handlers import request_validation_exception_handler
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, OperationalError
from sqlalchemy.orm import Session

from app.config import settings
from app.database import Base, engine, get_db
from app.models import EstudianteDDBB
from app.schemas import EstudianteCreate, EstudianteResponse, EstudianteTitulacion

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)
logger = logging.getLogger("crud-api")

EstudID = Annotated[int, Path(ge=1, le=2147483647)]
DbSession = Annotated[Session, Depends(get_db)]


@asynccontextmanager
async def lifespan(app: FastAPI):
    for intento in range(1, 11):
        try:
            Base.metadata.create_all(bind=engine)
            break
        except OperationalError:
            logger.warning(f"Base de datos no disponible, reintento {intento}/10")
            await asyncio.sleep(3)
    else:
        logger.error("No se pudo conectar con la base de datos")
        sys.exit(1)
    logger.info("Conectado a la base de datos, tablas listas")
    yield
    logger.info("Aplicación detenida")


app = FastAPI(title="CRUD API Estudiantes", version=settings.app_version, lifespan=lifespan)


@app.middleware("http")
async def log_peticiones(request: Request, call_next):
    inicio = time.perf_counter()
    response = await call_next(request)
    ms = (time.perf_counter() - inicio) * 1000
    logger.info(f"{request.method} {request.url.path} -> {response.status_code} ({ms:.1f} ms)")
    return response


@app.exception_handler(RequestValidationError)
async def error_validacion(request: Request, exc: RequestValidationError):
    errores = [f"{'.'.join(map(str, e['loc']))}: {e['msg']}" for e in exc.errors()]
    logger.warning(f"Datos no válidos en {request.method} {request.url.path}: {errores}")
    return await request_validation_exception_handler(request, exc)


@app.exception_handler(OperationalError)
async def error_base_datos(request: Request, exc: OperationalError):
    logger.error(f"Error de base de datos en {request.method} {request.url.path}: {exc}")
    return JSONResponse(status_code=503, content={"detail": "Base de datos no disponible"})


def buscar_estudiante(estudiante_id: int, db: Session) -> EstudianteDDBB:
    estudiante = db.get(EstudianteDDBB, estudiante_id)
    if not estudiante:
        logger.warning(f"Estudiante con ID {estudiante_id} no encontrado")
        raise HTTPException(status_code=404, detail="No existe estudiante")
    return estudiante


@app.get("/")
def root():
    return {"message": "CRUD API Estudiantes"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/estudiantes", response_model=list[EstudianteResponse])
def listar_estudiantes(db: DbSession):
    """Lista todos los estudiantes apuntados al máster"""
    estudiantes = db.query(EstudianteDDBB).order_by(EstudianteDDBB.id).all()
    logger.info(f"Listado de estudiantes: {len(estudiantes)} encontrados")
    return estudiantes


@app.get("/estudiantes/{estudiante_id}", response_model=EstudianteResponse)
def obtener_estudiante(estudiante_id: EstudID, db: DbSession):
    """Recupera un estudiante concreto"""
    estudiante = buscar_estudiante(estudiante_id, db)
    logger.info(f"Estudiante con ID {estudiante_id} recuperado")
    return estudiante


@app.post("/estudiantes", response_model=EstudianteResponse, status_code=status.HTTP_201_CREATED)
def crear_estudiante(estudiante: EstudianteCreate, db: DbSession):
    """Apunta a una persona al máster"""
    nuevo = EstudianteDDBB(**estudiante.model_dump())
    db.add(nuevo)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        logger.warning("Alta rechazada: el email ya está registrado")
        raise HTTPException(status_code=409, detail="Email ya utilizado") from exc
    db.refresh(nuevo)
    logger.info(f"Estudiante con ID {nuevo.id} creado")
    return nuevo


@app.put("/estudiantes/{estudiante_id}", response_model=EstudianteResponse)
def marcar_titulado(estudiante_id: EstudID, titulacion: EstudianteTitulacion, db: DbSession):
    """Marca si un estudiante se ha titulado"""
    estudiante = buscar_estudiante(estudiante_id, db)
    estudiante.titulado = titulacion.titulado
    db.commit()
    db.refresh(estudiante)
    logger.info(f"Estudiante con ID {estudiante_id} titulado={estudiante.titulado}")
    return estudiante


@app.delete("/estudiantes/{estudiante_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_estudiante(estudiante_id: EstudID, db: DbSession):
    """Da de baja a un estudiante que se desapunta del máster"""
    estudiante = buscar_estudiante(estudiante_id, db)
    db.delete(estudiante)
    db.commit()
    logger.info(f"Estudiante con ID {estudiante_id} eliminado")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
