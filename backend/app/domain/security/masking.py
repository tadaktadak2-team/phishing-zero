import re

# 휴대폰 번호: 010-1234-5678, 01012345678, 010 1234 5678 등
# (?<!\d), (?!\d): 앞뒤에 다른 숫자가 붙어 있으면 잡지 않음 (주문번호 오탐 방지)
PHONE_PATTERN = re.compile(r"(?<!\d)01[016789][-.\s]?\d{3,4}[-.\s]?\d{4}(?!\d)")


def mask_phone(text: str) -> str:
    """휴대폰 번호를 ***-****-**** 로 가림"""
    return PHONE_PATTERN.sub("***-****-****", text)


def mask(text: str) -> str:
    """외부 AI로 보내기 전에 개인정보를 가림 (전화번호 → 계좌번호 → 이름 순서로 추가 예정)"""
    text = mask_phone(text)
    return text