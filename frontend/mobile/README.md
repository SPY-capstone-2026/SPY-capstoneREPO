# Moni Frontend

Moni 프론트엔드는 소비 기록·예산·챌린지·리포트·캐릭터·친구 기능을 제공하는 React Native + Expo 앱입니다. 현재 개발 및 확인은 **Expo Web** 기준이며, 프론트 작업 브랜치는 `feature/frontend`를 사용합니다.

- 배포 웹: https://spy-capstone-repo.vercel.app
- 전체 실행: [설치 및 실행 가이드](../../docs/RUN.md)
- 웹 기능 시연: [Self-Demo 가이드](../../self_demo.md)
- 테스트: [테스트 시나리오](../../docs/test-scenario.md)

## 기술 스택

| 영역 | 기술 |
|---|---|
| Framework | React Native 0.81.5 / React 19.1.0 |
| Runtime | Expo SDK 54 (`~54.0.33`) |
| Language | TypeScript 5.9 계열, strict 설정 |
| Routing | Expo Router 6 |
| Styling | React Native StyleSheet / 공통 테마 Context |
| Icons | lucide-react-native |
| API | FastAPI / JSON / multipart 파일 요청 |
| 실행 기준 | Expo Web |

버전은 `package.json` 선언 기준입니다. 설치 버전은 `package-lock.json`과 로컬 환경에서 확인합니다.

---

## 설치 및 실행

### 1. 사전 설치

- Git: 저장소를 처음 다운로드할 때 필요합니다.
- Node.js: Expo SDK 54 공식 최소 버전은 **20.19.x**, 개발 환경은 **Node.js 22 LTS**를 권장합니다. npm은 Node.js와 함께 설치됩니다.
- Chrome 또는 Edge 등 웹 브라우저
- 로컬 백엔드를 이용한다면 Python과 백엔드 환경도 준비합니다.

Node.js 설치: https://nodejs.org/ · Expo 버전 조건: https://docs.expo.dev/versions/

```powershell
node --version
npm --version
```

Expo CLI를 전역 설치할 필요는 없습니다. `npx expo`로 프로젝트에 설치된 버전을 사용합니다.

### 2. 프로젝트 폴더 이동

처음 설치하는 경우 다음과 같이 저장소를 내려받습니다.

```powershell
git clone https://github.com/SPY-capstone-2026/SPY-capstoneREPO.git
cd SPY-capstoneREPO
```

저장소 루트에서 프론트엔드 폴더로 이동합니다. 이미 `frontend/mobile`에 있다면 이동 명령을 생략합니다.

```powershell
cd frontend/mobile
```

### 3. 패키지 설치

처음 설치하거나 lockfile이 변경된 경우에 실행합니다.

```powershell
npm ci
```

### 4. 환경 변수 설정

현재 폴더(`frontend/mobile`)의 `.env.example`을 복사하여 `.env.local`을 생성합니다. 기존 설정 파일을 덮어쓰지 않도록 합니다.

```powershell
if (-not (Test-Path .env.local)) { Copy-Item .env.example .env.local }
```

macOS/Linux에서는 `test -f .env.local || cp .env.example .env.local`을 사용할 수 있습니다.

로컬 백엔드에 연결하는 경우 `.env.local`을 다음과 같이 설정합니다.

```dotenv
EXPO_PUBLIC_API_BASE_URL=http://localhost:8000
```

배포 백엔드를 사용하는 경우에는 해당 키를 다음 값으로 변경합니다.

```dotenv
EXPO_PUBLIC_API_BASE_URL=https://spy-capstonerepo.onrender.com
```

`services/apiConfig.ts`는 `EXPO_PUBLIC_API_BASE_URL`을 우선 사용하며 미설정 시 localhost:8000을 사용합니다. `.env.production`은 배포용 설정과 구분합니다. API 주소 변경 후 Expo를 종료하고 재실행합니다. `EXPO_PUBLIC_` 값은 웹 번들에 노출되므로 비밀키나 토큰을 넣지 않습니다.

배포 백엔드에 연결한 로컬 프론트의 변경은 배포 DB에 반영될 수 있습니다. 일반 개발에서는 로컬 DB 사용을 권장합니다.

### 5. 웹 실행

```powershell
npx tsc --noEmit
npx expo start --web --clear --port 8081
```

웹 주소: http://localhost:8081

Expo Go 초기 로딩 문제를 고려해 Expo Web 실행 방식을 기준으로 합니다. 포트가 달라질 경우 서버 허용 Origin과 일치하는지 확인합니다.

### 6. 백엔드 실행 (로컬 API 사용 시)

별도 터미널을 저장소 루트에서 열고 다음을 실행합니다. 최초 설치 및 `SECRET_KEY` 등 환경 변수 설정은 [전체 실행 가이드](../../docs/RUN.md#4-백엔드-실행)를 먼저 참고합니다.

```powershell
cd api
.\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000
```

가상환경이 아닌 기존 Python에 의존성을 설치했다면 `python -m uvicorn main:app --reload --port 8000`으로 실행해도 됩니다.

Swagger: http://localhost:8000/docs

기존 DB에 필요한 컬럼이 없으면 서버가 기동되어도 인증 및 데이터 조회가 실패할 수 있습니다. 프론트 패치에서 서버 코드나 DB를 임의로 변경하지 않습니다.

---

## 주요 화면

| 화면 | 주요 기능 |
|---|---|
| 인증 | JSON 로그인·회원가입, 토큰 저장, 수입 유형·수입일·소비 성향 입력 |
| 홈 | 이번 달 현재 지출, 월말 전망, 예산 상태, 챌린지 요약, 성장 및 캐릭터 방, 상점·보유 아이템 이동 |
| 챌린지 | 목록 조회/생성, 난이도 필터, 목표 한도·XP, 완료 대기/확정 상태, 당일 표시 취소 |
| 리포트 | 주간·월간 선택, 기간 이동, 지출 추이·카테고리 비교, 예산 변경 이력, 성과 및 총평 |
| 소비 | 날짜·거래처·금액·카테고리·메모 입력, CRUD, 자동 분류, CSV/XLSX 미리보기 및 등록, 항목별 예산 설정 |
| 소셜 | 닉네임 검색, 친구 요청·수락·거절·취소·삭제, 친구 프로필·캐릭터·방 미리보기 |
| 마이 | 닉네임·이메일·수입 유형·수입일·소비 성향 수정, 레벨/XP/포인트, 알림 선호 및 로그아웃 |
| 상점·보유 아이템 | 포인트 구매, 레벨 해금, 장착/해제, 캐릭터 컬러·액세서리·테마·가구·소품 |
| 방 편집 | 가구 이동·크기 조절·기본 배치·저장/취소 |

- 회원가입 화면에는 닉네임 입력이 없으며 마이페이지의 **내 정보 수정**에서 설정합니다.
- 독립 예산 탭은 숨김 처리되어 있으며 소비 화면의 **항목별 예산**에서 설정합니다.
- 챌린지 예산 경고는 소비 화면으로 이동할 수 있는 안내입니다.
- 알림 선호 설정과 실제 푸시 발송은 구분합니다.
- 상점 및 보유 아이템은 홈 또는 소셜 등의 화면 내 바로가기에서 진입합니다.
- 가구 배치 좌표 및 크기는 기기별 현재 계정에 저장되며 다른 기기·친구 프로필로 공유되지 않습니다.

## API 연동

| 영역 | 주요 요청 |
|---|---|
| 인증/사용자 | `POST /signup`, `POST /login`, `GET /me`, `PATCH /me` |
| 소비 | `GET/POST /transactions`, `PATCH/DELETE /transactions/{tx_id}`, `POST /transactions/classify` |
| 파일 | `POST /transactions/import/preview`, `POST /transactions/import/confirm` |
| 예산 | `GET /categories`, `PATCH /categories/{category_id}`, `/categories/budget-history` |
| 리포트 | `GET /reports/weekly`, `GET /reports/monthly`, 챌린지 통계 및 예산 이력 |
| 챌린지 | `GET /challenges/today`, `POST /challenges/generate`, `PATCH /challenges/{challenge_id}/status` |
| 소셜/상점 | 친구 검색·프로필·요청·목록·삭제, 상점·구매·인벤토리·장착 API |

상세 명세는 [docs/api.md](../../docs/api.md)를 참고합니다. 거래의 `final_category` 생략 시 서버 자동 분류를 사용하며, 메모 빈 문자열은 삭제입니다.

### 연동 유지보수 기준

프론트 호출 경로·필수 필드·응답 형태를 서버 라우터 및 스키마에 맞춰 점검합니다.

| 항목 | 현재 소스 기준 점검 내용 |
|---|---|
| 정산 팝업 | 프론트 `/challenges/settlements?days=14`와 서버 `/challenges/history` 경로 및 응답 변환 |
| 파일 확정 | 서버 필수 `source_format` 전달 |
| 파일 미리보기 | `occurred_at`, `kind`, `importable`, `include`, 환불 상태 매핑 |
| 파일 결과 | `inserted`, `skipped_duplicate`, `cancelled`와 토스트·목록 갱신 매핑 |
| 파일 제한 | 서버 CSV/XLSX·5 MiB와 프론트 XLS·15 MiB 선택 조건 일치 |
| 알림 기준 | 서버 1~100%와 프론트 0% 허용 검사 일치 |
| 친구 랭킹 | 서버 API와 별도 화면 연결 여부 |

세부 절차와 확인 결과 기록 방식은 [테스트 시나리오](../../docs/test-scenario.md#16-코드api-계약-및-유지보수-점검)를 참고합니다.

---

## AI / 챌린지 연결

프론트는 모델을 직접 실행하지 않습니다. FastAPI의 `get_today_challenges()` 결과를 사용합니다.

- 챌린지 예측은 statsmodels ARIMA 및 평균 기반 대체 예측입니다. 서버가 목표 한도·유형·난이도·XP를 계산하고 LLM은 문구를 생성합니다.
- 데이터가 부족하면 기본 챌린지가 반환될 수 있습니다.
- 생성 상태는 PENDING, 완료 표시는 VERIFYING입니다. 검증 성공 후 XP가 지급되고 레벨업 시 포인트·지정 보상이 반영됩니다.
- 00:05 KST는 예약 정산 시각이며, 서버는 날짜 변경 이후 접속 시 보정 정산도 수행합니다.

## 폴더 구조

```text
frontend/mobile/
├─ app/
│  ├─ (tabs)/
│  │  ├─ _layout.tsx
│  │  ├─ home.tsx / challenge.tsx / social.tsx
│  │  ├─ report.tsx / transactions.tsx / mypage.tsx
│  │  ├─ character.tsx      # 숨김 탭 경로
│  │  └─ budget.tsx         # 소비 화면으로 리다이렉트
│  ├─ auth/login.tsx / auth/signup.tsx
│  ├─ social/[userId].tsx
│  ├─ shop.tsx / inventory.tsx
│  └─ _layout.tsx / index.tsx
├─ components/
│  ├─ AppTabBar.tsx / GlassCard.tsx / CharacterRoom.tsx
│  ├─ CsvImportCard.tsx / TransactionDatePicker.tsx
│  ├─ ChallengeSettlementPopup.tsx
│  └─ mascot/ / 기타 공통 컴포넌트
├─ contexts/
│  ├─ MoniThemeContext.tsx / ToastContext.tsx
│  └─ MissionContext.tsx
├─ constants/ / types/ / utils/
├─ services/
│  ├─ apiClient.ts / apiConfig.ts / tokenStorage.ts
│  ├─ authApi.ts / authService.ts
│  ├─ categoryApi.ts / categoryService.ts
│  ├─ challengeApi.ts / challengeService.ts
│  ├─ reportApi.ts / reportService.ts
│  ├─ transactionApi.ts / transactionService.ts
│  ├─ transactionImportApi.ts / socialApi.ts / publicInventory.ts
│  └─ shopApi.ts / shopService.ts / shopCatalog.ts / roomLayout.ts
├─ .env.example / .env.production
├─ package.json / package-lock.json / vercel.json
└─ README.md
```

### 공용 컴포넌트

| 컴포넌트 | 역할 |
|---|---|
| `AppTabBar` | 하단 탭 UI |
| `GlassCard` | 외곽선 없는 공통 카드, 기존 tone/delay 호환 |
| `CharacterRoom` | 캐릭터·장착 가구·방 표시 및 편집 |
| `MoniMascot` / `WanderingMascot` | 캐릭터 표현 및 움직임 |
| `CsvImportCard` | CSV/XLSX 선택 및 미리보기 |
| `TransactionDatePicker` | 거래 날짜 선택 |
| `ChallengeSettlementPopup` | 지난 정산 결과 모달 |
| `AppToast` / `AppScreenHeader` | 알림 및 상단 제목 |
| `EmptyState` / `EmptyStateCard` | 데이터 없음 |
| `AnimatedButton` / `AnimatedProgressBar` | 버튼·진행률 |

기존 컴포넌트 파일의 존재만으로 실제 화면에서 활성화되었다고 판단하지 않습니다.

### API 레이어

`*Api.ts`는 경로와 요청을 캡슐화하며, `*Service.ts`는 일부 응답을 화면용으로 가공합니다. 일부 화면은 `apiRequest`를 직접 사용하고 파일 업로드는 multipart 호출 함수를 사용합니다. 토큰 저장은 `loginApi()`에서 수행합니다.

## 데이터 흐름 및 계산 기준

```text
로그인: POST /login → access_token 저장 → GET /me → 홈
소비 추가: POST /transactions → 서버 분류/저장 → 목록 재조회
소비 수정: PATCH /transactions/{tx_id} → 캐시 무효화 → 목록 재조회
예산 수정: PATCH /categories/{category_id} → 목록 갱신 → 조건부 PENDING 목표 재생성 예약
챌린지 완료: SUCCESS 요청 → VERIFYING → 다음 날 검증 → XP 반영
완료 취소: 당일 VERIFYING → PENDING (보상 전)
```

확정 SUCCESS/FAILED는 일반 체크로 되돌리지 않습니다. 날짜 수정 시 이전 기간과 새 기간의 집계를 함께 점검합니다.

- **월말 예상 지출(홈·리포트)**: 해당 월 지출 합계 ÷ 기준일 일자 × 월 일수. 종료 월은 실제 합계입니다. 챌린지용 ARIMA 결과와 구분합니다.
- **소비 탭 예산 게이지**: 이번 달 실제 카테고리 지출 ÷ 월 예산. 예산 0 및 초과 상태의 문구와 게이지를 점검합니다.
- **테마**: 캐릭터 색상 미장착 시 기본 버터색, 장착 시 해당 CHARACTER 컬러 아이템 기준 공통 테마입니다. 가구·벽지는 앱 컬러를 바꾸지 않으며 친구 색이 본인 테마를 덮어쓰지 않습니다.

---

## 테스트 및 개발 기준

```powershell
# frontend/mobile에서 실행
npx tsc --noEmit
```

타입 검사는 화면 및 서버 동작 테스트와 별개입니다. [Self-Demo](../../self_demo.md)의 화면 순서와 [테스트 시나리오](../../docs/test-scenario.md)의 코드/API 확인 항목을 함께 사용합니다.

| 기능 | 웹에서 확인할 내용 |
|---|---|
| 인증 | 로그인·로그아웃·회원가입·프로필 저장 |
| 소비 | 과거 날짜·추가·수정·삭제·메모·자동 분류 |
| 예산 | 변경 저장 및 사용률·리포트 이력 |
| 리포트 | 주간/월간 전환·기간 이동·합계·캐시 갱신 |
| 챌린지 | 완료 대기·당일 취소·다음 날 검증 및 보상 |
| 소셜 | 두 계정의 요청·수락·친구 프로필 |
| 파일 | CSV/XLSX 미리보기·선택·등록·중복 방지 |
| 꾸미기 | 아이템 적용/해제·테마·가구 이동/크기 저장 |
| 화면 | 좁은 화면 겹침·스크롤·계정별 상태 초기화 |

### 문제 해결

- **Expo Go 무한 로딩**: Expo Web 방식으로 실행합니다.
- **API/CORS 오류**: 실제 Origin, Request URL, 서버 로그를 확인합니다. 서버 500 응답이 CORS처럼 보일 수 있습니다.
- **401**: 토큰 저장 및 Authorization 헤더를 확인합니다. 토큰을 공개하지 않습니다.
- **500**: 서버 Traceback과 DB 스키마·서버 버전·입력값을 확인합니다.
- **Swagger Authorize 422**: JSON 로그인과 OAuth2 form 요청의 차이를 확인합니다.
- **파일 업로드 라우트 서버 기동 오류**: 서버용 Python에 python-multipart 및 openpyxl이 설치되었는지 확인합니다.
- **테마 타입 오류**: `GlassCard` tone/delay 호환과 `useMoniUi()` 범위를 확인합니다.

개발은 `feature/frontend`에서 작업하고 main 대상 PR로 반영합니다. 프론트 범위 밖의 변경은 담당자와 협의하며, 서버 경로·필수 필드·응답·오류 코드를 대조하고 타입 검사 및 웹 화면을 점검합니다. 사용자 화면에 불필요한 개발용 문구를 노출하지 않습니다.

## 관련 문서 및 코드

- [전체 README](../../README.md) · [실행 가이드](../../docs/RUN.md) · [Self-Demo](../../self_demo.md) · [API 명세](../../docs/api.md) · [AI 개발 참고 문서](../../api/ai/README.md) · [테스트 시나리오](../../docs/test-scenario.md)
- [package.json](./package.json) · [apiConfig.ts](./services/apiConfig.ts) · [테마 Context](./contexts/MoniThemeContext.tsx) · [CharacterRoom.tsx](./components/CharacterRoom.tsx) · [정산 팝업](./components/ChallengeSettlementPopup.tsx) · [파일 API](./services/transactionImportApi.ts)
