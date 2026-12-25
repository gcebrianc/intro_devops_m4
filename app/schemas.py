"""Esquemas Pydantic de entrada y salida."""

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class EstudianteCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    nombre: str = Field(min_length=2, max_length=100, examples=["Marc"])
    apellidos: str = Field(min_length=2, max_length=150, examples=["Nebot Ortega"])
    email: EmailStr = Field(max_length=255, examples=["marcneor@gmail.com"])
    edad: int = Field(ge=18, le=99, examples=[25])
    estudios_previos: str = Field(
        min_length=2, max_length=200, examples=["Grado en Ingeniería Informática"]
    )
    master: str = Field(min_length=2, max_length=150, examples=["Máster en DevOps"])


class EstudianteTitulacion(BaseModel):
    titulado: bool = Field(examples=[True])


class EstudianteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    nombre: str
    apellidos: str
    email: str
    edad: int
    estudios_previos: str
    master: str
    titulado: bool
