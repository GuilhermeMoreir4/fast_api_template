import os

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL = os.environ.get("DATABASE_URL")
    SECRET_KEY = os.environ.get("SECRET_KEY")

    class Config:
        env_file = ".env"

settings = Settings()
