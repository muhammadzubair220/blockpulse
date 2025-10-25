from pydantic import BaseModel
import os

class Settings(BaseModel):
    APP_ENV: str = os.getenv("APP_ENV", "dev")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    RPC_HTTP_URL: str = os.getenv("RPC_HTTP_URL", "http://localhost:8545")
    RPC_WS_URL: str = os.getenv("RPC_WS_URL", "")
    API_KEY: str = os.getenv("API_KEY", "change_me")
    JWT_SECRET: str = os.getenv("JWT_SECRET", "change_me")
    JWT_TTL_SECONDS: int = int(os.getenv("JWT_TTL_SECONDS", "900"))
    CHAIN_ID: int = int(os.getenv("CHAIN_ID", "1337"))

settings = Settings()
