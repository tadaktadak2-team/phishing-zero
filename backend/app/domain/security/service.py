"""보안 탐지 (팀장)

- mask(text): 이름·전화번호·계좌번호 마스킹 → 2주차까지 완성해서 explain에 전달
- detect_rules(text, sender): 위험 키워드, 압박 표현, 발신번호 형태
- analyze_links(text): 링크 추출, 단축 URL, 유사 도메인, 의심 주소 형태, 무력화
"""


def mask(text: str) -> str:
    # TODO: 정규표현식으로 마스킹
    return text


def detect_rules(text: str, sender: str | None = None) -> list[dict]:
    # TODO
    return []


def analyze_links(text: str) -> list[dict]:
    # TODO
    return []
