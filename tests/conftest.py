"""Fixtures de pytest: BD SQLite en memoria y cliente de pruebas."""

from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
TestingSessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


@pytest.fixture()
def client() -> Generator[TestClient]:
    Base.metadata.create_all(bind=engine)

    def override_get_db() -> Generator[Session]:
        with TestingSessionLocal() as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def marc() -> dict:
    return {
        "nombre": "Marc",
        "apellidos": "Nebot Ortega",
        "email": "marcneor@gmail.com",
        "edad": 25,
        "estudios_previos": "Grado en Ingeniería Informática",
        "master": "Máster en DevOps",
    }


@pytest.fixture()
def lucia() -> dict:
    return {
        "nombre": "Lucía",
        "apellidos": "Martín Sanz",
        "email": "lucia.martin@example.com",
        "edad": 32,
        "estudios_previos": "Grado en Matemáticas",
        "master": "Máster en DevOps",
    }
