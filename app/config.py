from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """애플리케이션 설정 — 환경변수 또는 .env 파일에서 로드합니다."""

    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"

    # FastAPI 서버 설정
    app_host: str = "0.0.0.0"
    app_port: int = 8000

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
    }


@lru_cache
def get_settings() -> Settings:
    return Settings()
