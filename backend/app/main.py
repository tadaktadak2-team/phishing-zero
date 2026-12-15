from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.exceptions import register_exception_handlers
from app.domain.check.router import router as check_router

app = FastAPI(title="피싱제로 API")

# 개발 중에는 모든 출처 허용 (배포 전에 좁히기)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

register_exception_handlers(app)
app.include_router(check_router, prefix="/api")


@app.get("/health")
def health():
    """서버가 살아 있는지 확인"""
    return {"status": "ok"}
