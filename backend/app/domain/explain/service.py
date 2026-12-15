"""AI 설명 RAG (팀원 A)

- 반드시 마스킹된 문자만 받기 (security.mask 결과)
- search_cases(masked_text): 벡터 DB에서 비슷한 사례 검색
- explain(masked_text, analysis): 판단 이유, 대처법, 출처 생성
"""


def explain(masked_text: str, analysis: dict) -> dict:
    # TODO: 사례 검색 + LLM 설명 생성
    return {"explanation": "", "actions": [], "sources": []}
