import re

# 휴대폰 번호: 010-1234-5678, 01012345678, 010 1234 5678 등
# (?<!\d), (?!\d): 앞뒤에 다른 숫자가 붙어 있으면 잡지 않음 (주문번호 오탐 방지)
PHONE_PATTERN = re.compile(r"(?<!\d)01[016789][-.\s]?\d{3,4}[-.\s]?\d{4}(?!\d)")

# 카드번호: 4자리씩 4묶음 (하이픈·띄어쓰기 있어도, 없어도)
CARD_PATTERN = re.compile(r"(?<!\d)\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}(?!\d)")

# 하이픈 계좌번호: 숫자 묶음 3~4개 (자릿수 합계는 아래 함수에서 10~14자리인지 확인)
ACCOUNT_PATTERN = re.compile(r"(?<!\d)\d{2,6}(?:-\d{2,7}){2,3}(?!\d)")

# 하이픈 없는 계좌번호: 은행 관련 단어 바로 뒤의 10~14자리 숫자만
ACCOUNT_KEYWORD_PATTERN = re.compile(
    r"((?:계좌|입금|송금|은행|농협|국민|신한|우리|하나|기업|카카오뱅크|토스|새마을|우체국)\D{0,10}?)"
    r"(\d{10,14})(?!\d)"
)

# 이름: 한글 2~4글자 바로 뒤에 "님, 고객님, 회원님, 씨"가 붙은 경우
NAME_PATTERN = re.compile(r"(?<![가-힣])([가-힣]{2,4})(\s?)(고객님|회원님|님|씨)")

# 이 단어로 끝나면 이름이 아니라 호칭이라서 가리지 않음 (고객님, 택배기사님, 선생님 등)
NOT_NAME_ENDINGS = (
    "고객", "회원", "기사", "선생", "사장", "부장", "과장", "대리", "팀장", "실장",
    "원장", "교수", "엄마", "아빠", "언니", "오빠", "누나", "형", "담당자", "관리자",
    "수령인", "판매자", "구매자", "사용자", "택배",
)


def mask_phone(text: str) -> str:
    """휴대폰 번호를 ***-****-**** 로 가림"""
    return PHONE_PATTERN.sub("***-****-****", text)


def mask_card(text: str) -> str:
    """카드번호를 ****-****-****-**** 로 가림"""
    return CARD_PATTERN.sub("****-****-****-****", text)


def _mask_if_account(match: re.Match) -> str:
    digits = re.sub(r"\D", "", match.group())
    # 날짜(2026-12-17, 8자리)나 대표번호 같은 짧은 숫자는 그대로 둠
    if 10 <= len(digits) <= 14:
        return "***-***-******"
    return match.group()


def mask_account(text: str) -> str:
    """계좌번호를 가림 (하이픈 있는 형태 + 은행 단어 뒤의 숫자)"""
    text = ACCOUNT_PATTERN.sub(_mask_if_account, text)
    return ACCOUNT_KEYWORD_PATTERN.sub(lambda m: m.group(1) + "**********", text)



def _mask_if_name(match: re.Match) -> str:
    word = match.group(1)
    if word.endswith(NOT_NAME_ENDINGS):
        return match.group()
    return "***" + match.group(2) + match.group(3)


def mask_name(text: str) -> str:
    """이름을 ***로 가림 (님·고객님·회원님·씨 앞의 이름)"""
    return NAME_PATTERN.sub(_mask_if_name, text)


def mask(text: str) -> str:
    """외부 AI로 보내기 전에 개인정보를 가림
    순서가 중요함: 전화번호 → 카드번호 → 계좌번호 (카드번호가 계좌번호로 잘못 잡히지 않게)
    """
    text = mask_phone(text)
    text = mask_card(text)
    text = mask_account(text)
    text = mask_name(text)
    return text

   