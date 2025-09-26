from functools import lru_cache

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env.local",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    APP_NAME: str = "MINT-Lite"
    APP_PORT: int = 8003

    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "postgres"
    POSTGRES_DB: str = "mintlite"
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_URL: str | None = None

    REDIS_URL: str = "redis://localhost:6379/0"
    API_PREFIX: str = "/api/v1"

    @model_validator(mode="after")
    def assemble_postgres_url(self):
        if not self.POSTGRES_URL:
            object.__setattr__(
                self,
                "POSTGRES_URL",
                (
                    f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
                    f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
                ),
            )
        return self


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
