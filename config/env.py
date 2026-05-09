# config/env.py
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "turbo-backend"
    debug: bool = False
    log_level: str = "INFO"
    environment: str = "development"
    base_url: str = "https://openrouter.ai/api/v1"

    # API Keys
    anthropic_api_key: str = ""
    openrouter_api_key: str = ""   # optional for now

    # Database
    database_url: str = SettingsConfigDict(env_file=".env", extra="ignore")

    # Auth
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()