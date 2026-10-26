from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    GROQ_API_KEY: str
    MODEL_ID: str = "openai/gpt-oss-120b"
    MCP_SERVER_URL: str = "http://localhost:8000/mcp"
    MAX_TOKENS: int = 500
    TEMPERATURE: float = 0.7
    DB_HOST: str
    DB_PORT: int = 5432
    DB_USER: str
    DB_PASSWORD: str
    DB_NAME: str
    DB_ECHO: bool = False


settings = Settings()
