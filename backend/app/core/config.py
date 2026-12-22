from functools import lru_cache

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    environment: str = "development"
    database_url: str = "postgresql+psycopg://royal:local_dev_only@localhost:5432/royal"
    public_origin: str = "http://localhost:8080"
    session_hours: int = 12
    cookie_secure: bool = False

    @model_validator(mode="after")
    def validate_production(self):
        if self.environment == "production":
            if not self.cookie_secure or not self.public_origin.startswith("https://"):
                raise ValueError("Production requires HTTPS and secure cookies")
            if "local_dev_only" in self.database_url:
                raise ValueError("Development database credentials are forbidden in production")
        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
