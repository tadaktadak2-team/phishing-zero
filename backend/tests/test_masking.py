from app.domain.security.masking import mask_phone


def test_하이픈_있는_번호():
    assert mask_phone("연락처 010-1234-5678 입니다") == "연락처 ***-****-**** 입니다"


def test_하이픈_없는_번호():
    assert mask_phone("01012345678로 연락") == "***-****-****로 연락"


def test_띄어쓴_번호():
    assert mask_phone("010 1234 5678") == "***-****-****"


def test_인증번호는_그대로():
    assert mask_phone("인증번호 123456") == "인증번호 123456"


def test_긴_주문번호는_그대로():
    assert mask_phone("주문번호 2026121701012345678") == "주문번호 2026121701012345678"