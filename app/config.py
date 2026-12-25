"""Configuración de la aplicación leída desde variables de entorno."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "sqlite:///./estudiantes.db"
    app_version: str = "1.0.0"


settings = Settings()
