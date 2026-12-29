"""Modelos SQLAlchemy."""

from sqlalchemy import Boolean, Column, Integer, String

from app.database import Base


class EstudianteDDBB(Base):
    __tablename__ = "estudiantes"
    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    apellidos = Column(String(150), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    edad = Column(Integer, nullable=False)
    estudios_previos = Column(String(200), nullable=False)
    master = Column(String(150), nullable=False)
    titulado = Column(Boolean, nullable=False, default=False)
