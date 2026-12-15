# 피싱제로 (Phishing Zero)

문자와 링크를 분석해 스미싱 위험도를 판단하고, 실제 사기 수법 사례를 근거로 "왜 위험한지"와 대처법까지 설명해 주는 AI 앱

## 폴더 구조

```
phishing-zero/
├── frontend/   # React Native (Expo) 앱
├── backend/    # Python (FastAPI) 서버
├── docs/       # 문서 (상세 문서는 구글 독스)
└── .github/    # PR 템플릿
```

## 개발 환경

| 도구 | 버전 |
|---|---|
| Node.js | 26 (`.nvmrc`) |
| Python | 3.13 (`.python-version`) |
| 에디터 | VS Code |

## 실행 방법

- 서버: [backend/README.md](backend/README.md)
- 앱: [frontend/README.md](frontend/README.md)

## 협업 규칙

- `main`에 바로 올리지 않고, 브랜치를 만들어 작업한 뒤 PR로 합치기
- 브랜치 이름: `feat/기능이름`, `fix/버그이름`, `docs/문서이름`
- 커밋 메시지: `feat:` 새 기능 / `fix:` 버그 수정 / `docs:` 문서 / `chore:` 설정 / `refactor:` 구조 정리
- API 키는 `.env`에만 넣고 절대 올리지 않기 (`.env.example` 참고)

## 팀

| 이름 | 담당 |
|---|---|
| 팀장 | 보안 탐지 엔진(규칙·링크 분석) + 개인정보 마스킹 |
| 팀원 A | AI 설명 (RAG) |
| 팀원 B | 문자 검사 화면 + AI 위험도 분류 |
