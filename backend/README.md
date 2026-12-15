# backend (Python, FastAPI)

## 폴더 구조

```
backend/
├── app/
│   ├── main.py             # 서버 시작점, 라우터 연결, 헬스체크
│   ├── core/               # 여러 도메인이 같이 쓰는 코드
│   │   ├── config.py       # 환경변수(.env) 읽기
│   │   └── exceptions.py   # 공통 예외 처리
│   └── domain/             # 기능·도메인별 패키지
│       ├── check/          # 통합 검사 API (팀원 B) - 모든 분석 결과를 모아서 앱에 전달
│       ├── security/       # 보안 탐지 (팀장) - 마스킹, 규칙 탐지, 링크 분석
│       ├── classifier/     # AI 위험도 분류 (팀원 B) - 모델 점수
│       └── explain/        # AI 설명 RAG (팀원 A) - 사례 검색, 설명 생성
├── data/                   # 키워드 사전, 공식 도메인 목록 등
│   └── models/             # 학습된 모델 파일 (GitHub에 안 올림)
├── tests/                  # 테스트 코드
├── requirements.txt        # 패키지 목록
└── .env.example            # 환경변수 예시 (키 값은 비워 둠)
```

도메인 폴더 안 파일 역할
- `router.py`: API 주소 (엔드포인트)
- `service.py`: 실제 로직
- `schemas.py`: 요청·응답 데이터 형식

## 처음 한 번만: 가상환경 만들기

**Windows**
```
cd backend
py -3.13 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

**Mac**
```
cd backend
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

터미널 앞에 `(.venv)`가 보이면 가상환경이 켜진 상태입니다.

## 서버 실행

```
uvicorn app.main:app --reload --host 0.0.0.0
```

- 브라우저에서 http://localhost:8000/health 를 열면 `{"status":"ok"}`
- http://localhost:8000/docs 에서 API를 직접 눌러 볼 수 있음
- 휴대폰 앱에서 접속할 때는 `localhost` 대신 노트북 IP 주소 사용

## 패키지를 새로 설치했을 때

```
pip install 패키지이름
pip freeze > requirements.txt
```
requirements.txt를 같이 커밋해야 다른 팀원도 같은 패키지를 설치할 수 있습니다.
