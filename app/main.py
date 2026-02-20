import logging
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.config import get_settings
from app.routers import predict

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)


def create_app() -> FastAPI:
    """FastAPI 애플리케이션을 생성하고 라우터를 등록합니다."""
    settings = get_settings()

    application = FastAPI(
        title="TurtleLove AI Filter",
        description="댓글 비속어/혐오 표현 필터링 API (OpenAI GPT 기반)",
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc",
    )

    # 공통 에러 응답: validation 에러를 {"code", "message"} 형식으로 반환
    @application.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ):
        return JSONResponse(
            status_code=400,
            content={
                "code": "VALIDATION_ERROR",
                "message": str(exc.errors()),
            },
        )

    # 라우터 등록
    application.include_router(predict.router)

    @application.get("/api/health", summary="헬스 체크", tags=["Health"])
    async def health_check():
        return {
            "status": "ok",
            "model": settings.openai_model,
        }

    return application


app = create_app()
