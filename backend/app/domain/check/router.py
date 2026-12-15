from fastapi import APIRouter

from app.domain.check.schemas import CheckRequest, CheckResponse
from app.domain.check.service import check_message

router = APIRouter(tags=["check"])


@router.post("/check", response_model=CheckResponse)
def check(req: CheckRequest) -> CheckResponse:
    """문자를 받아 스미싱 위험도와 설명을 돌려줌"""
    return check_message(req)
