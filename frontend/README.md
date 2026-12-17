# frontend (React Native, Expo)

## 폴더 구조

```
frontend/src/
├── domain/                 # 기능·도메인별 폴더
│   ├── check/              # 문자 검사 (입력 화면, 결과 화면)
│   │   ├── screens/        # 화면 단위 컴포넌트
│   │   ├── components/     # 이 도메인 전용 컴포넌트 (위험도 배지, 위험 신호 카드, 설명 카드)
│   │   ├── hooks/          # 이 도메인 전용 훅
│   │   └── api/            # 이 도메인 API 호출
│   └── history/            # 검사 기록 (기기 저장)
├── navigation/             # 하단 탭과 화면 연결
└── shared/                 # 여러 도메인이 같이 쓰는 코드
    ├── components/         # 공용 컴포넌트 (버튼, 카드)
    ├── hooks/              # 공용 훅
    └── api/                # 공용 API client (서버 주소 설정)
```

결과 화면 카드 담당
- 위험도 배지: 동주
- 위험 신호 카드: 하은
- 판단 이유·대처법 카드: 준휘

## 처음 한 번만: 설치

1. 패키지 설치
   ```
   cd frontend
   npm install
   ```
2. `.env.example`을 복사해서 `.env` 파일을 만들고, 내 노트북 IP로 바꾸기
   - Windows: `copy .env.example .env` / Mac: `cp .env.example .env`
   - IP 확인: Windows는 `ipconfig` (Wi-Fi의 IPv4 주소), Mac은 `ipconfig getifaddr en0`
   - 예: `EXPO_PUBLIC_API_URL=http://192.168.0.15:8000`

## 실행

1. 서버를 먼저 켜기 (backend/README.md 참고, `--host 0.0.0.0` 꼭 붙이기)
2. 앱 실행
   ```
   npx expo start
   ```
3. 휴대폰 Expo Go로 QR 스캔 (아이폰은 카메라로 스캔)
4. "서버 연결 테스트" 버튼을 눌러 "서버 연결 성공!"이 나오면 OK

## 연결이 안 될 때

- 노트북과 휴대폰이 같은 와이파이인지 확인
- 휴대폰 브라우저에서 `http://내IP:8000/health`가 열리는지 확인
- 학교·공공 와이파이는 기기끼리 연결이 막힐 수 있음 → 휴대폰 핫스팟 사용
- `.env`를 바꾼 뒤에는 `npx expo start`를 다시 실행
- 아이폰: 설정 → 개인정보 보호 및 보안 → 로컬 네트워크 → Expo Go 켜기