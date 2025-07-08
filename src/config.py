import os
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).parent.parent
DOTENV = os.path.join(os.path.join(BASE_DIR, ".env"))


class Settings(BaseSettings):
    """Class Settings"""

    model_config = SettingsConfigDict(
        env_file=DOTENV,
        env_file_encoding="utf-8",
        extra="ignore",
    )
    base_dir: str = str(BASE_DIR)
    debug: bool = True
    logs_dir: str = "logs"


settings = Settings()
