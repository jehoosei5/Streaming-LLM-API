from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    APP_NAME: str
    ENVIRONMENT: str
    API_KEY: str
    LLM_MODEL: str
    RATE_LIMIT: int
    RATE_WINDOW_SECONDS: int

settings = Settings()