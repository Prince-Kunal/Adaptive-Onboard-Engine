import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    model: str = os.getenv("MODEL", "gpt-4o-mini")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
