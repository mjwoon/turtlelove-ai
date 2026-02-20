import logging
from openai import AsyncOpenAI
from app.config import get_settings

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """당신은 온라인 커뮤니티의 댓글 필터링 AI입니다.
사용자가 보내는 텍스트가 비속어, 혐오 표현, 성희롱, 인신공격, 차별적 발언 등
유해한 내용을 포함하고 있는지 판별해주세요.

규칙:
1. 유해한 내용이 포함되어 있으면 "true"만 출력하세요.
2. 유해한 내용이 없으면 "false"만 출력하세요.
3. "true" 또는 "false" 외에는 아무것도 출력하지 마세요.
4. 판단이 애매한 경우 "false"를 출력하세요.
"""


def _get_client() -> AsyncOpenAI:
    """OpenAI 비동기 클라이언트를 생성합니다."""
    settings = get_settings()
    return AsyncOpenAI(api_key=settings.openai_api_key)


async def check_filtered(text: str) -> bool:
    """GPT API를 호출하여 텍스트의 유해성을 판별합니다.

    Args:
        text: 판별할 댓글 텍스트

    Returns:
        True이면 유해(필터링 대상), False이면 정상

    Raises:
        Exception: OpenAI API 호출 실패 시
    """
    settings = get_settings()
    client = _get_client()

    try:
        response = await client.chat.completions.create(
            model=settings.openai_model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": text},
            ],
            temperature=0,
            max_tokens=10,
        )

        result = response.choices[0].message.content.strip().lower()
        logger.info("AI 필터링 결과: text=%r -> is_filtered=%s", text[:50], result)

        return result == "true"

    except Exception:
        logger.exception("OpenAI API 호출 중 오류 발생")
        raise
