from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "OPSMIND API"
    environment: str = "development"
    database_url: str = "postgresql+psycopg://opsmind:opsmind@localhost:5432/opsmind"
    redis_url: str = "redis://localhost:6379/0"
    cors_origins: list[str] = ["http://localhost:3000"]
    auto_create_schema: bool = True


settings = Settings()
