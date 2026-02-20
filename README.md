# 🐢 TurtleLove AI — 댓글 필터링 서버

> OpenAI GPT 기반 비속어/혐오 표현 필터링 API (FastAPI)

TurtleLove 플랫폼의 AI 백엔드 서버입니다. Spring Boot 메인 서버가 내부 네트워크를 통해 호출하며, 댓글의 유해성을 판별하여 `is_filtered` 값을 반환합니다.

## 아키텍처 위치

```
Spring Boot (메인 서버)
    │
    │ POST /api/predict (Docker 내부 네트워크)
    ▼
┌──────────────────────────┐
│  FastAPI (이 서버)        │
│  - Port: 8000 (내부 전용) │
│  - OpenAI GPT 호출       │
└──────────────────────────┘
```

## 기술 스택

| 구분 | 기술 |
|------|------|
| Framework | FastAPI (Python 3.11) |
| AI | OpenAI GPT API (`gpt-4o-mini`) |
| 패키지 관리 | uv |
| 컨테이너 | Docker |

## 프로젝트 구조

```
turtlelove-ai/
├── app/
│   ├── config.py              # 환경변수 & 설정 관리
│   ├── main.py                # FastAPI 앱 생성 & 라우터 등록
│   ├── routers/
│   │   └── predict.py         # POST /api/predict 엔드포인트
│   ├── schemas/
│   │   └── predict.py         # Request/Response/Error 모델
│   └── services/
│       └── ai_filter.py       # OpenAI GPT 호출 로직
├── main.py                    # uvicorn 엔트리포인트
├── Dockerfile
├── pyproject.toml
└── .env.example
```

## API 엔드포인트

### `POST /api/predict` — 댓글 유해성 판별

```json
// Request
{ "text": "필터링할 댓글 내용" }

// Response (정상)
{ "is_filtered": false }

// Response (유해 댓글)
{ "is_filtered": true }
```

### `GET /api/health` — 헬스 체크

```json
{ "status": "ok", "model": "gpt-4o-mini" }
```

### 에러 응답 (공통)

```json
{ "code": "VALIDATION_ERROR", "message": "에러 상세 메시지" }
{ "code": "AI_SERVICE_ERROR", "message": "AI 필터링 서비스 일시 장애: ..." }
```

## 시작하기

### 1. 환경변수 설정

```bash
cp .env.example .env
```

`.env` 파일에 OpenAI API 키를 입력합니다:

```env
OPENAI_API_KEY=sk-your-api-key-here
OPENAI_MODEL=gpt-4o-mini
```

### 2. 의존성 설치 & 실행

```bash
# 의존성 설치
uv sync

# 서버 실행 (개발)
uv run python main.py
```

서버가 `http://localhost:8000` 에서 시작됩니다.

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 3. Docker 실행

```bash
docker build -t turtlelove-ai .
docker run -p 8000:8000 --env-file .env turtlelove-ai
```

## 테스트

```bash
# 헬스 체크
curl http://localhost:8000/api/health

# 댓글 필터링 테스트
curl -X POST http://localhost:8000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "안녕하세요, 좋은 하루 되세요!"}'
```

## 환경변수

| 변수명 | 설명 | 기본값 |
|--------|------|--------|
| `OPENAI_API_KEY` | OpenAI API 키 (필수) | — |
| `OPENAI_MODEL` | 사용할 GPT 모델 | `gpt-4o-mini` |
| `APP_HOST` | 서버 호스트 | `0.0.0.0` |
| `APP_PORT` | 서버 포트 | `8000` |
