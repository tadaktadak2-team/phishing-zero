from pydantic import BaseModel, Field


class CheckRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=1000, description="검사할 문자 내용")
    sender: str | None = Field(None, description="발신번호 (선택)")


class Signal(BaseModel):
    type: str
    message: str


class LinkInfo(BaseModel):
    display: str            # 무력화된 링크 (hxxps://..., [.])
    is_shortened: bool
    similar_to: str | None  # 흉내 낸 공식 도메인


class Source(BaseModel):
    name: str
    url: str | None = None


class CheckResponse(BaseModel):
    risk_score: int         # 0~100
    risk_level: str         # 안전 / 주의 / 위험
    impersonation_type: str | None
    signals: list[Signal]
    links: list[LinkInfo]
    explanation: str
    actions: list[str]
    sources: list[Source]
