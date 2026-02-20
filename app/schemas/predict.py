from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    """댓글 필터링 요청 스키마"""

    text: str = Field(
        ...,
        min_length=1,
        max_length=5000,
        description="필터링할 댓글 텍스트",
        examples=["안녕하세요, 좋은 하루 되세요!"],
    )


class PredictResponse(BaseModel):
    """댓글 필터링 응답 스키마"""

    is_filtered: bool = Field(
        ...,
        description="비속어/혐오 표현 포함 여부 (true = 유해, 필터링됨)",
    )


class ErrorResponse(BaseModel):
    """공통 에러 응답 스키마"""

    code: str = Field(..., description="에러 코드", examples=["VALIDATION_ERROR"])
    message: str = Field(..., description="에러 상세 메시지")
