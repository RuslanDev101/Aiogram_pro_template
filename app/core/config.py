# Application configuration, loaded from environment variables / .env file.
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    BOT_TOKEN: str

    # Optional: Telegram user id notified on startup/shutdown and, later, on
    # unexpected errors. Leave unset to disable admin notifications entirely.
    ADMIN_ID: int | None = None

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
