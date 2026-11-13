from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[1]

class Settings(BaseSettings):
    APP_NAME : str = "Task Management System"
    APP_VERSION : str = "1.0.0"
    DEBUG : bool = False

    DATA_FILE : Path = BASE_DIR / "data" / "tasks.json"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

settings = Settings()