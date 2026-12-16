# Moni 설치 및 실행 가이드

배포 웹사이트에서 바로 이용하는 방법과 처음 저장소를 다운로드하여 로컬에서 실행하는 방법을 구분합니다. Windows PowerShell, Expo Web 기준입니다.

## 1. 설치 없이 이용 (배포 웹)

- 웹 서비스: https://spy-capstone-repo.vercel.app
- 백엔드 설정 주소: https://spy-capstonerepo.onrender.com
- 테스트 계정: `student@moni.app` / `moni1234`

Chrome, Edge 또는 모바일 브라우저에서 웹 서비스에 접속하고 로그인합니다. 기능별 절차는 [Self-Demo](../self_demo.md)를 참고하세요. 배포 서버와 계정이 이용 가능한 환경이어야 하며, 공유 계정의 이메일·비밀번호 변경이나 기존 데이터 삭제는 하지 않습니다. 서버 연결이 지연되면 잠시 후 다시 시도하고, 반복 실패 시 요청 주소와 응답을 확인합니다.

## 2. 로컬 실행에 필요한 프로그램

| 도구 | 조건 |
|---|---|
| Git | 저장소를 내려받기 위해 설치 |
| Python | `api/runtime.txt` 기준 3.12.11 권장 |
| Node.js | Expo SDK 54의 공식 최소 20.19.x, 22 LTS 권장 |
| npm | Node.js와 함께 설치 |
| 브라우저 | Chrome, Edge 등 |
| DB | 기본 SQLite; PostgreSQL은 해당 환경을 이용할 때만 준비 |

Node.js: https://nodejs.org/ · Expo SDK 버전 조건: https://docs.expo.dev/versions/

```powershell
git --version
python --version
node --version
npm --version
```

## 3. 저장소 다운로드

```powershell
git clone https://github.com/SPY-capstone-2026/SPY-capstoneREPO.git
cd SPY-capstoneREPO
```

이미 저장소를 가지고 있다면 현재 변경사항을 보존하고 해당 저장소 루트에서 시작합니다. 모든 `cd` 명령은 별도로 언급하지 않는 한 저장소 루트를 기준으로 합니다.

## 4. 백엔드 실행

### 4.1 의존성 설치

첫 번째 터미널에서 실행합니다. 가상환경의 Python 실행 파일을 직접 사용하므로 PowerShell의 스크립트 실행 정책을 바꿀 필요가 없습니다.

```powershell
cd api
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4.2 환경 변수

`api/.env`가 없다면 생성합니다. 기존 파일은 덮어쓰지 않습니다.

```powershell
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))"
```

출력한 값을 `SECRET_KEY`에 붙여넣습니다.

```dotenv
SECRET_KEY=REPLACE_WITH_GENERATED_RANDOM_KEY
DATABASE_URL=sqlite:///./moni.db
```

| 변수 | 용도 | 설정 조건 |
|---|---|---|
| `SECRET_KEY` | JWT 서명 | 필수. 실제 랜덤 비밀키 사용 |
| `DATABASE_URL` | DB 연결 | 선택. 미설정 시 SQLite 기본값 |
| `OPENAI_API_KEY` | 챌린지 문구 및 리포트 총평 | 선택. 없으면 규칙 기반 대체 문구 |
| `MONI_LLM_MODEL` | LLM 모델 선택 | 선택 |
| `MONI_SKIP_LLM` | LLM 호출 생략 | 개발용 선택 (`1`) |
| `CRON_SECRET` | 내부 정산 API 보호 | 자동 정산 연동 시 필요 |

PostgreSQL을 사용한다면 백엔드 담당자가 제공한 연결 문자열을 `DATABASE_URL`에 설정합니다. 실제 비밀키·DB 암호·토큰을 GitHub에 올리거나 프론트의 `EXPO_PUBLIC_` 변수에 넣지 않습니다.

### 4.3 서버 시작

`api` 디렉터리에서 다음을 실행합니다.

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000
```

- API 기본 주소: http://localhost:8000
- Swagger: http://localhost:8000/docs

`/docs`가 열리는지와 서버 로그를 확인합니다. 서비스 로그인 및 조회는 별도로 확인합니다.

### 4.4 데이터베이스와 테스트 계정

신규 로컬 SQLite 파일은 서버 시작 시 SQLModel의 `create_all()`로 테이블을 생성합니다. 새 계정을 회원가입하여 이용할 수 있으며, 배포 시연용 계정과 데이터가 자동 복제되지는 않습니다. 기존 DB의 누락 컬럼은 `create_all()`로 추가되지 않습니다.

기존 DB를 사용하는 경우 먼저 백업하고 현재 스키마와 Alembic 이력을 확인하세요. 마이그레이션은 기존 테이블을 전제하는 변경도 포함하며 Alembic은 현재 서버 의존성 목록에 별도 추가가 필요합니다. 신규 DB에 무조건 `alembic upgrade head`를 실행하지 않습니다. 백엔드 담당자가 실제 DB에 맞는 절차를 정한 후 적용합니다.

`api/seed_all.py`는 기존 데이터를 삭제하는 초기화 스크립트입니다. 일반 설치 절차에 포함하지 않습니다. 시연 계정·카테고리·상점 목록이 필요한 경우 운영 DB 대신 별도의 개발용 DB에 담당자가 준비합니다.

## 5. 프론트엔드 실행

백엔드 터미널은 켜 둔 상태에서 **새 터미널을 저장소 루트에서** 엽니다.

```powershell
cd frontend/mobile
npm ci
if (-not (Test-Path .env.local)) { Copy-Item .env.example .env.local }
```

`.env.local`의 API 주소를 확인합니다.

```dotenv
EXPO_PUBLIC_API_BASE_URL=http://localhost:8000
```

기존 `.env.local`이 있다면 다른 설정을 보존하고 해당 키만 조정합니다. 로컬 Expo에서 배포 백엔드에 연결할 때는 다음 주소로 교체할 수 있습니다.

```dotenv
EXPO_PUBLIC_API_BASE_URL=https://spy-capstonerepo.onrender.com
```

배포 API에 연결하면 공유 데이터에 영향을 줄 수 있습니다. 로컬 DB와 배포 DB를 혼동하지 않습니다. `.env.production`은 배포 설정이며 로컬용 `.env.local`과 구분합니다.

```powershell
npx tsc --noEmit
npx expo start --web --clear --port 8081
```

웹 브라우저에서 http://localhost:8081 에 접속합니다. 서버가 포트를 변경하는 경우 CORS 허용 Origin과 일치해야 합니다. 환경 변수를 수정했다면 Expo를 종료하고 재실행합니다.

## 6. AI 및 자동 정산

AI 모듈은 FastAPI 내부에서 실행되므로 별도 터미널이 필요하지 않습니다. 운영 의존성은 `api/requirements.txt` 기준입니다. LLM 키를 설정하지 않아도 대체 문구를 사용할 수 있습니다.

GitHub Actions 정산 예약은 매일 00:05 KST이며, 배포 환경의 `API_BASE_URL`과 `CRON_SECRET` 설정이 필요합니다. 일반 로컬 시연에서는 운영 정산 API를 호출하거나 미래 날짜로 검증을 강제하지 않습니다. 정산 성공/실패 및 중복 보상 검증은 격리된 DB에서 수행합니다.

## 7. 실행 후 확인

| 항목 | 확인 위치 |
|---|---|
| API 기동 | `http://localhost:8000/docs` 및 터미널 로그 |
| 웹앱 기동 | `http://localhost:8081` |
| 인증 | 가입 또는 준비된 계정 로그인 → 홈 → 마이 |
| 기본 기능 | 소비 기록 추가·조회 → 예산·리포트 → 챌린지 |
| 세부 화면 | [Self-Demo](../self_demo.md) |
| 검증 및 결과 기록 | [테스트 시나리오](./test-scenario.md) |

## 8. 자주 발생하는 문제

| 증상 | 확인 사항 |
|---|---|
| SECRET_KEY 오류 | `api/.env` 위치 및 값 확인 |
| Python 모듈 누락 | 가상환경의 Python으로 의존성을 설치했는지 확인 |
| Expo 또는 npm 실행 실패 | Node.js 버전 및 `npm ci` 결과 확인 |
| CORS / 요청 실패 | 실제 API 주소, 브라우저 Origin, 서버 로그 확인. 500 오류도 CORS처럼 보일 수 있음 |
| 로컬 테스트 계정 로그인 실패 | 로컬 DB에 실제 계정이 있는지 확인; 배포 계정과 구분 |
| DB 컬럼 관련 오류 | 기존 DB의 스키마·마이그레이션 이력 확인; DB 삭제로 우회하지 않음 |
| 파일 업로드 오류 | CSV/XLSX, 최대 5 MiB 기준 및 서버 응답 확인 |

종료 시 각 터미널에서 `Ctrl+C`를 누릅니다.
