import logging
from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.schemas.predict import PredictRequest, PredictResponse
from app.services.ai_filter import check_filtered

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api", tags=["AI Filter"])


@router.post(
    "/predict",
    response_model=PredictResponse,
    summary="댓글 유해성 판별",
    description="텍스트를 받아 비속어/혐오 표현 포함 여부를 반환합니다.",
)
async def predict(request: PredictRequest) -> PredictResponse:
    """Spring Boot 서버에서 호출하는 댓글 필터링 엔드포인트.

    - 입력: {"text": "댓글 내용"}
    - 출력: {"is_filtered": true/false}
    """
    try:
        is_filtered = await check_filtered(request.text)
        return PredictResponse(is_filtered=is_filtered)
    except Exception as e:
        logger.exception("필터링 처리 중 오류 발생")
        return JSONResponse(
            status_code=503,
            content={
                "code": "AI_SERVICE_ERROR",
                "message": f"AI 필터링 서비스 일시 장애: {e}",
            },
        )
