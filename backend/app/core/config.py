import os
from typing import Optional, List
from pydantic_settings import BaseSettings
from pydantic import AliasChoices, ConfigDict, Field


class Settings(BaseSettings):
    model_config = ConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    PROJECT_NAME: str = "AarogyaVani Telehealth Platform"
    VERSION: str = "1.0.0"
    API_V1_PREFIX: str = "/api"

    # Database
    DATABASE_URL: str = Field(default=f"sqlite:///{os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'telehealth.db').replace(chr(92), '/')}")

    # JWT & Security (accept either JWT_SECRET or SECRET_KEY from environment)
    JWT_SECRET: str = Field(
        default="super_secret_jwt_key_telehealth_miniproject_2026_change_in_production",
        validation_alias=AliasChoices("JWT_SECRET", "SECRET_KEY"),
    )
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # CORS & Deployment
    CORS_ORIGINS: str = Field(
        default="http://localhost:3000,http://127.0.0.1:3000,http://localhost:5173,http://127.0.0.1:5173,https://jagadheeswarreddynannuri-language.github.io"
    )
    AUTO_SEED_DEMO: bool = True

    # Localization
    DEFAULT_LANGUAGE: str = "eng"
    SUPPORTED_LANGUAGES: List[str] = ["eng", "tel", "hin", "mar", "kan"]

    # External AI / LLM
    GEMINI_API_KEY: str = Field(default="")
    LLM_API_KEY: Optional[str] = Field(default=None)
    GOOGLE_API_KEY: Optional[str] = Field(default=None)
    OLLAMA_BASE_URL: str = Field(default="http://localhost:11434")
    OLLAMA_MODEL: str = Field(default="qwen2.5:0.5b")

    @property
    def cors_origins_list(self) -> List[str]:
        return [origin.strip().rstrip("/") for origin in self.CORS_ORIGINS.split(",") if origin.strip()]


settings = Settings()
