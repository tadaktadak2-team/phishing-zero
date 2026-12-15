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

결과 화면 카드 담당: 위험도 배지 = 팀원 B / 위험 신호 카드 = 팀장 / 판단 이유·대처법 카드 = 팀원 A

## Expo 프로젝트 만들기 (0주차에 한 명만, 한 번만)

이 폴더에는 아직 Expo 프로젝트가 없습니다. 0주차에 한 명이 아래 순서로 만들어서 올립니다.

1. 저장소 맨 위 폴더(phishing-zero)에서 터미널 열기
2. 임시 폴더에 Expo 프로젝트 만들기
   ```
   npx create-expo-app@latest expo-temp --template blank
   ```
3. `expo-temp` 안의 파일을 **숨김 파일까지 전부** `frontend/` 안으로 옮기기
4. 빈 `expo-temp` 폴더 삭제
5. 실행 확인 후 커밋, push

## 실행 방법 (Expo 프로젝트를 만든 뒤)

```
cd frontend
npm install
npx expo start
```

휴대폰에서 Expo Go 앱으로 QR 코드를 찍으면 실행됩니다. (노트북과 휴대폰이 같은 와이파이)
