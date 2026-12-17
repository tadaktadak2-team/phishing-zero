from app.domain.security.masking import mask, mask_account, mask_card, mask_phone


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



def test_카드번호_하이픈():
    assert mask_card("카드 1234-5678-9012-3456 결제") == "카드 ****-****-****-**** 결제"


def test_카드번호_붙여쓴():
    assert mask_card("카드번호 1234567890123456") == "카드번호 ****-****-****-****"


def test_계좌번호_하이픈():
    assert mask_account("입금계좌 110-123-456789 신한") == "입금계좌 ***-***-****** 신한"


def test_계좌번호_묶음4개():
    assert mask_account("농협 352-1234-5678-91") == "농협 ***-***-******"


def test_계좌번호_은행단어_뒤_숫자():
    assert mask_account("농협 3521234567891로 입금") == "농협 **********로 입금"


def test_날짜는_그대로():
    assert mask_account("날짜 2026-12-17") == "날짜 2026-12-17"


def test_대표번호는_그대로():
    assert mask_account("대표번호 1588-1234") == "대표번호 1588-1234"


def test_전체_마스킹():
    text = "010-1234-5678로 연락, 계좌 110-123-456789"
    assert mask(text) == "***-****-****로 연락, 계좌 ***-***-******"