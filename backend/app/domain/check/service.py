from app.domain.check.schemas import CheckRequest, CheckResponse


def check_message(req: CheckRequest) -> CheckResponse:
    """통합 검사 (팀원 B)

    순서: 마스킹(security) → 규칙·링크 분석(security) → 위험도 점수(classifier)
          → AI 설명(explain) → 결과 합치기

    TODO: 지금은 연결 확인용 가짜 결과를 돌려줌. 각 도메인이 완성되면 하나씩 연결.
    """
    return CheckResponse(
        risk_score=0,
        risk_level="안전",
        impersonation_type=None,
        signals=[],
        links=[],
        explanation="서버 연결 성공! 아직 분석 기능은 개발 중이에요.",
        actions=[],
        sources=[],
    )
