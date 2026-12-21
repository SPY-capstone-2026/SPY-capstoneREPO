# Moni — AI 기반 소비 습관 코칭 서비스

> 소비 내역을 확인하는 데서 그치지 않고, 앞으로의 지출을 예측해, 예산 상황에 맞는 **오늘의 소비 개선 챌린지**를 제안하는 소비 습관 코칭 앱

![React Native](https://img.shields.io/badge/React_Native-0.81.5-20232A?logo=react&logoColor=61DAFB)
![Expo](https://img.shields.io/badge/Expo-SDK_54-000020?logo=expo&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5.9-3178C6?logo=typescript&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.136.1-009688?logo=fastapi&logoColor=white)
![Forecast](https://img.shields.io/badge/Forecast-ARIMA-455A9C)

## 빠르게 확인하기

| 항목 | 바로가기 | 설명 |
| --- | --- | --- |
| Moni 웹 서비스 | [웹사이트 접속](https://spy-capstone-repo.vercel.app) | 별도 설치 없이 배포 웹 서비스 이용 |
| Self-Demo 가이드 | [self_demo.md](./self_demo.md) | 시연용 계정, 화면별 이용 방법 및 기능 확인 절차 |
| 설치 및 실행 가이드 | [docs/RUN.md](./docs/RUN.md) | 처음 설치하는 사용자를 위한 로컬 실행 및 환경 설정 방법 |
| 테스트 시나리오 | [docs/test-scenario.md](./docs/test-scenario.md) | 웹 화면 및 코드·API 기준의 실행 환경과 기능별 검증 절차 |
| 프론트엔드 README | [frontend/mobile/README.md](./frontend/mobile/README.md) | Expo Web 개발 환경 및 프론트엔드 구조 |
| 시스템 아키텍처 | [docs/architecture.md](./docs/architecture.md) | 시스템 구성 및 데이터 처리 흐름 |
| API 명세 | [docs/api.md](./docs/api.md) | 서버 API의 요청·응답 및 인증 방식 |

서비스를 직접 체험하려면 **웹사이트와 Self-Demo 가이드**를, 개발 환경에서 실행하려면 **설치 및 실행 가이드**를 먼저 참고하세요. 기능별 확인 절차와 테스트 환경은 **테스트 시나리오**에서 확인할 수 있습니다.

## 목차

- [1. 프로젝트 소개](#1-프로젝트-소개)
- [2. 서비스 이용 흐름](#2-서비스-이용-흐름)
- [3. 주요 기능](#3-주요-기능)
- [4. 핵심 기술](#4-핵심-기술)
- [5. 시스템 아키텍처](#5-시스템-아키텍처)
- [6. 기술 스택](#6-기술-스택)
- [7. 설치 및 실행 방법](#7-설치-및-실행-방법)
- [8. 저장소 구조](#8-저장소-구조)
- [9. 테스트 및 검증](#9-테스트-및-검증)
- [10. 관련 문서](#10-관련-문서)
- [11. 팀 구성](#11-팀-구성)

---

## 1. 프로젝트 소개

### 개발 배경 및 문제 정의

가계부와 금융 관리 서비스는 사용자가 자신의 소비 내역과 예산 사용 현황을 파악하도록 돕습니다. 그러나 지출이 발생한 뒤 통계를 확인하는 것만으로는 당장 어떤 소비를 줄여야 하는지, 어느 정도까지 지출해도 되는지 판단하기 어려울 수 있습니다. 또한 소비 기록과 예산 관리를 장기간 지속하려면 반복적인 입력과 확인을 유도하는 동기가 필요합니다.

Moni는 이러한 문제를 해결하기 위해 다음 세 가지에 중점을 둡니다.

| 문제 | Moni의 접근 방식 |
| --- | --- |
| 지출 현황을 파악해도 다음 행동을 결정하기 어려움 | 과거 소비와 현재 지출을 바탕으로 월말 지출을 예측하고 구체적인 일일 목표 제안 |
| 예산에 맞는 소비 목표를 스스로 정하기 어려움 | 카테고리별 예상 지출과 남은 예산에 따라 목표 한도 및 난이도 조정 |
| 소비 관리를 꾸준히 지속하기 어려움 | 목표 달성 검증과 경험치·레벨·캐릭터 꾸미기를 연결하여 지속적인 참여 지원 |

### 서비스의 핵심 가치

- **소비 전 개입:** 지출이 발생하기 전에 확인하고 실천할 수 있는 소비 목표를 제공합니다. 결제를 차단하거나 금융 거래를 실시간 감시하는 방식은 아닙니다.
- **데이터 기반 개인화:** 동일한 목표를 모든 사용자에게 일괄 제공하는 대신, 개인의 소비 기록과 카테고리별 예산을 기준으로 목표를 산정합니다.
- **기록 기반 검증:** 사용자가 목표를 완료했다고 표시하면, 이후 등록된 지출 내역을 기준으로 금액 조건을 검증하고 결과를 확정합니다.
- **성장과 보상:** 검증 결과를 경험치와 레벨업, 아이템 구매 및 꾸미기로 연결합니다.

### 기존 서비스와의 차이

| 구분 | 가계부·통합 금융 서비스의 일반적인 기능 | Moni의 중점 |
| --- | --- | --- |
| 소비 분석 | 거래 내역, 소비 통계, 예산 관리 | 소비 패턴을 분석해 미래 지출 예측 |
| 소비 전 지원 | 예산 설정, 알림 및 추천 | 예측 결과와 예산에 따른 일일 소비 한도 제안 |
| 실천 확인 | 서비스별 기록 및 참여 방식 | 완료 표시 후 등록 지출을 활용한 목표 검증 |
| 동기부여 | 정보, 혜택 및 포인트 등 | 챌린지 달성, XP, 레벨, 캐릭터 성장 및 방 꾸미기 |
| 사용자 경험 | 금융 현황의 이해와 관리 | 분석 결과를 실천 목표와 보상으로 연결 |

Moni의 차별점은 개별 기능의 존재 여부보다 **지출 예측 → 목표 제안 → 실천 검증 → 성장 보상**을 하나의 서비스 흐름으로 통합한다는 점에 있습니다. 상세한 시장 및 서비스 비교는 [PMF 문서](./docs/PMF.md)를 참고하세요.

### 기대 효과

사용자가 소비 전에 자신의 예산 상황을 고려하고, 조절이 필요한 소비 항목을 구체적으로 파악할 수 있도록 돕습니다. 또한 챌린지와 캐릭터 성장을 통해 소비 관리에 대한 참여 동기를 제공하며, 주간·월간 리포트로 자신의 소비 패턴과 목표 달성 결과를 돌아볼 수 있도록 설계했습니다. 실제 소비 감소율이나 장기 이용률 개선은 별도의 사용자 평가를 통해 측정할 지표입니다.

---

## 2. 서비스 이용 흐름

```mermaid
flowchart TD
    A[회원가입 및 로그인] --> B[소비 기록 및 카테고리별 예산 설정]
    B --> C[과거 소비 데이터 전처리]
    C --> D[카테고리별 월말 지출 예측]
    D --> E[예산 압박도 및 남은 예산 계산]
    E --> F[오늘의 소비 챌린지 제안]
    F --> G[목표 실천 및 소비 기록]
    G --> H[챌린지 완료 표시]
    H --> I[다음 날 등록 지출 기준 검증]
    I --> J{검증 결과}
    J -->|성공| K[XP 지급 및 레벨업 보상]
    J -->|실패| L[실패 결과 반영]
    K --> M[캐릭터 성장 및 아이템 꾸미기]
    G --> N[주간 및 월간 리포트]
    I --> N
```

1. 회원가입 후 로그인하고 자신의 소비 내역과 카테고리별 예산을 관리합니다.
2. 소비 기록은 직접 입력하거나 지원되는 CSV/XLSX 파일을 통해 가져올 수 있습니다.
3. 서버는 누적된 기록과 예산을 분석하여 당일 실천할 소비 목표를 제안합니다.
4. 사용자는 목표를 확인하고 일상에서 실천한 뒤 완료 여부를 표시합니다.
5. 완료 표시된 목표는 다음 날 검증 대상이 되며, 성공 시 경험치를 획득합니다. 레벨업에 따라 포인트 및 지정 보상이 지급됩니다.
6. 캐릭터와 방을 꾸미고, 리포트에서 소비 변화와 챌린지 성과를 확인하며 다시 소비 계획을 세웁니다.

소비 기록이 충분하지 않은 신규 사용자에게는 데이터 상황에 따라 평균 기반 예측이나 서버의 기본 챌린지를 제공할 수 있습니다. 모든 사용자와 카테고리에 ARIMA를 일괄 적용하는 것은 아닙니다.

---

## 3. 주요 기능

### 3.1. 홈

로그인 후 처음 접하는 대시보드입니다. 이번 달 현재 지출, 월말 예상 지출, 예산 관련 안내, 오늘의 챌린지 및 캐릭터 성장 상태를 확인할 수 있습니다. 캐릭터 방과 상점, 보유 아이템, 소비 기록, 리포트로 이동하는 주요 경로도 제공합니다.

### 3.2. 소비 기록 및 파일 가져오기

- 날짜, 금액, 결제처, 카테고리 및 메모를 입력하여 지출을 기록하고 기존 기록을 수정하거나 삭제합니다.
- 거래처를 바탕으로 서버의 카테고리 추천·자동 분류를 활용할 수 있습니다. 사용자가 직접 고르거나 고친 카테고리는 거래처별로 기억해 다음 추천에 반영하며, 추천 결과는 항상 해당 사용자가 가진 카테고리 안에서 제안합니다.
- CSV/XLSX 가져오기는 파일 선택, 미리보기, 행 선택, 카테고리 지정, 확정 등록으로 구성됩니다.
- 서버의 가져오기 기능은 수입·환불 등 제외 대상의 구분, 중복 등록 방지 및 등록 결과 반환을 지원합니다. 지원 형식은 CSV/XLSX이며 파일당 최대 5 MiB입니다.

### 3.3. 카테고리별 예산 관리

소비 탭의 **항목별 예산**에서 카테고리별 월 예산, 알림 기준 및 데일리 챌린지 대상 여부를 설정할 수 있습니다. 실제 월 누적 지출과 예산을 비교하여 사용률을 확인하고, 예산 변경 이력을 리포트에 반영합니다.

현재 지출이 예산을 초과했거나 예상 지출에 따른 압박도가 높으면 관련 화면에서 예산 점검을 안내합니다. 예산을 늘렸고 해당 카테고리가 챌린지 대상이면, 오늘 아직 완료 표시하지 않은 챌린지만 새 예산 기준으로 다시 만들도록 예약됩니다.

### 3.4. 데일리 챌린지

카테고리별 예상 지출, 월 예산 및 남은 예산을 바탕으로 하루에 실천할 목표를 생성합니다. 압박도 상위 카테고리에서 최대 3개, 조건을 만족하는 무지출 연속 보너스 목표를 최대 1개 생성하여 하루 최대 4개의 챌린지를 제안합니다.

챌린지 화면에서 목표 문구, 난이도, 소비 한도, 달성 시 획득할 XP 및 진행 상태를 확인할 수 있습니다. 완료 표시는 즉시 성공을 의미하지 않으며, 서버의 검증을 거쳐 최종 결과를 확정합니다.

서버는 지난 챌린지를 날짜별로 조회하는 기록 API(기본 최근 30일, 결과별 필터 지원)와 주간 달성 개수, 연속 달성일, 카테고리별 달성률 통계를 제공합니다.

### 3.5. 주간·월간 소비 리포트

| 구분 | 제공 정보 |
| --- | --- |
| 주간 리포트 | 주간 총지출, 지난주와의 비교, 일별 추이, 카테고리별 소비 비교 |
| 월간 리포트 | 월 누적 지출, 월 예산, 월말 전망, 주차별·요일별 소비 패턴 |
| 공통 | 챌린지 성과, 경험치, 예산 변경 내역 및 소비 분석 총평 |

홈·리포트의 월말 전망은 현재 월 지출 속도를 이용한 계산이며, 챌린지 생성에 사용되는 ARIMA 기반 예측과 계산 경로가 다릅니다. AI 총평은 서버가 집계한 소비 정보를 바탕으로 생성됩니다. 이 밖에 최근 여러 달의 카테고리별 월 지출 합계를 한 번에 조회하는 API도 제공합니다.

### 3.6. 캐릭터 성장, 상점 및 방 꾸미기

챌린지 검증에 성공하면 XP를 획득하며 누적 경험치에 따라 레벨이 상승합니다. 레벨업 시 포인트와 지정 아이템 보상을 받을 수 있습니다. 포인트로 상점의 아이템을 구매하고 보유 아이템 화면에서 캐릭터 색상, 액세서리, 벽지·바닥, 가구 및 소품 등을 적용하거나 해제할 수 있습니다.

- 기본 화면 테마는 버터색이며, 장착한 캐릭터 컬러 스킨에 따라 공통 테마가 변경됩니다.
- 가구 편집에서는 배치 위치와 크기를 조정하고 저장할 수 있습니다. 세부 배치 정보는 현재 기기의 계정별로 보존되며, 친구 프로필이나 다른 기기에 동일한 좌표·크기가 공유되지는 않습니다.

### 3.7. 소셜 및 마이페이지

소셜 화면에서 닉네임을 이용해 친구를 검색하고, 친구 요청·수락·거절·취소·삭제 및 공개 프로필 조회를 이용할 수 있습니다. 친구의 레벨, 캐릭터 및 공개된 꾸미기 정보를 확인할 수 있으며, 개인 소비 내역이나 예산 등 금융정보는 친구 공개 프로필에 포함하지 않습니다.

서버는 나와 친구를 챌린지 달성 개수 순으로 비교하는 친구 랭킹(주간·월간·전체)도 제공합니다. 랭킹에는 달성 개수만 공개하며, 어떤 카테고리의 챌린지였는지나 실패·미도전 정보는 내보내지 않습니다.

마이페이지에서는 닉네임, 이메일, 소득 유형, 수입일, 소비 성향 등 계정 정보를 수정하고 성장 상태 및 알림 선호 설정을 관리합니다. 알림 선호 설정과 실제 푸시 알림 전송은 구분됩니다.

> 화면별 조작 방법은 [Self-Demo 가이드](./self_demo.md), 파일 등록·정산 등 API 연동과 유지보수 점검 항목은 [테스트 시나리오](./docs/test-scenario.md#16-코드api-계약-및-유지보수-점검)에서 확인할 수 있습니다.

---

## 4. 핵심 기술

### 4.1. 소비 시계열 전처리 및 지출 예측

AI 엔진은 거래 일자, 금액, 최종 카테고리 등을 이용하여 사용자별·카테고리별 일 단위 소비 시계열을 구성합니다. 이번 달에 이미 발생한 지출과 남은 기간의 예상 지출을 합산하여 월말 예상 지출을 산정합니다.

```text
월말 예상 지출 = 이번 달 누적 실제 지출 + 월말까지 남은 기간의 예상 지출
```

주 예측 모델은 statsmodels의 **ARIMA(AutoRegressive Integrated Moving Average)**입니다. ARIMA는 시계열의 과거 관측값과 오차 구조 등을 활용하여 미래 값을 추정하는 통계적 예측 모델입니다.

| 항목 | 적용 기준 |
| --- | --- |
| 관측 데이터 | 일 단위 관측값 90개 이상 |
| 소비 빈도 | 비영 지출일 비율 20% 이상 또는 원본 거래 50건 이상 |
| 예측 기간 | 월말까지 남은 기간이 1일 이상 |
| 기본 모델 | ARIMA(7, 0, 1) |
| 적합 실패 시 | ARIMA(1, 0, 0) 재시도, 필요 시 평균 기반 예측 |
| ARIMA 진입 조건 미충족 | 평균 기반 예측 또는 데이터 없음 처리 |

관측값에는 지출이 없는 날이 포함될 수 있으므로 관측값 90개와 거래 90건은 동일한 의미가 아닙니다. 모델 진입 조건과 비정상 예측을 제한하는 방어 로직을 함께 사용합니다.

**홈·리포트 전망과 챌린지 예측의 구분**

- 챌린지 엔진: 과거 소비 시계열과 현재 월의 실제 지출을 이용한 ARIMA 또는 평균 기반 예측.
- 홈·월간 리포트: 진행 중인 월의 누적 지출을 경과 일수로 나누어 해당 월 일수에 맞춰 환산하는 지출 속도 기반 전망. 종료된 월은 실제 합계를 사용합니다.

관련 코드: [preprocessing.py](./api/ai/moni_engine/preprocessing.py), [prediction.py](./api/ai/moni_engine/prediction.py), [reports_router.py](./api/routers/reports_router.py).

### 4.2. 예산 압박도 및 챌린지 생성

예산 압박도는 예상 월말 지출이 월 예산에 비해 어느 정도인지를 나타내는 지표입니다. 월 예산이 양수인 경우 아래와 같이 이해할 수 있습니다.

```text
예산 압박도 = 카테고리별 월말 예상 지출 / 해당 카테고리의 월 예산
```

예를 들어 카페 월 예산이 100,000원이고 예상 월말 지출이 120,000원이라면 압박도는 1.2, 즉 예산의 120%에 해당합니다. 이 값은 실제 예산 사용률(현재 월 누적 지출 / 월 예산)과 다릅니다.

| 예산 압박도 | 기본 조정계수 |
| --- | ---: |
| 0.8 미만 | 1.0 |
| 0.8 이상 1.1 미만 | 0.7 |
| 1.1 이상 1.5 미만 | 0.4 |
| 1.5 이상 | 0.0 |

서버는 압박도에 따른 기본 조정계수와 실제 남은 예산 등을 반영하여 최종 조정계수를 결정합니다. 최종 조정계수가 낮을수록 더 강한 지출 제한을 제안합니다.

| 최종 조정계수 | 챌린지 유형 | 난이도 | 성공 시 XP |
| --- | --- | --- | ---: |
| 0.8 이상 | 유지형 | 쉬움 (Easy) | 10 |
| 0.55 이상 0.8 미만 | 제한형 | 보통 (Medium) | 20 |
| 0.3 이상 0.55 미만 | 강한 제한형 | 조금 어려움 (Medium-Hard) | 25 |
| 0 이상 0.3 미만 | 금지형 | 어려움 (Hard) | 30 |

예상 하루 지출에 최종 조정계수를 적용한 한도를 500원 단위로 반올림합니다. 남은 예산이 없거나 계산된 한도가 최소 기준인 2,000원에 미달하면 금지형 처리 규칙이 적용됩니다. 월 예산이 0인 경우에도 별도 예외 처리를 적용합니다.

**무지출 연속 보너스 (streak)**

평소 소비 빈도가 높은 카테고리(비영 지출일 비율 40% 이상)에서 2일 이상 연속으로 지출하지 않은 경우 추가 챌린지 대상이 될 수 있습니다. 대상 중 연속 무지출 기간이 가장 긴 카테고리를 선정하여 최대 1개를 생성합니다.

```text
보너스 XP = min(15 + 연속 무지출 일수 × 5, 60)
```

**챌린지 예시 (설명용)**

| 카테고리 | 유형 | 목표 예시 | 성공 시 XP |
| --- | --- | --- | ---: |
| 식비 | 제한형 | 오늘 식비를 5,000원 이하로 유지하기 | 20 |
| 카페 | 금지형 | 오늘 카페 지출 없이 하루 보내기 | 30 |
| 카페 | 무지출 보너스 | 4일 연속 무지출 기록을 5일째까지 이어가기 | 35 |

위 금액과 문구는 동작 설명을 위한 예시이며, 실제 목표는 사용자의 소비 기록과 예산을 바탕으로 산정합니다. 관련 코드: [challenge.py](./api/ai/moni_engine/challenge.py), [engine.py](./api/ai/moni_engine/engine.py).

### 4.3. LLM 기반 코칭 문구 및 리포트 총평

지출 금액 예측, 목표 한도, 유형, 난이도 및 경험치 등 수치와 규칙은 서버 내부 분석 모듈에서 결정합니다. OpenAI API를 활용하는 LLM(대규모 언어 모델)은 산정된 목표와 소비 통계를 바탕으로 사용자가 이해하기 쉬운 챌린지 안내 문구 및 리포트 총평을 생성합니다.

LLM 키가 설정되지 않거나 호출에 실패하는 경우 규칙 기반 대체 문구를 사용할 수 있습니다. 따라서 목표 산정과 자연어 문구 생성은 서로 구분되며, 핵심 서비스의 수치 결정을 LLM 응답에만 의존하지 않습니다.

관련 코드: [llm_client.py](./api/ai/moni_engine/llm_client.py), [report.py](./api/ai/moni_engine/report.py).

### 4.4. 챌린지 검증과 성장 보상

| 상태 | 의미 |
| --- | --- |
| `PENDING` | 아직 완료 표시하지 않은 목표 |
| `VERIFYING` | 완료 표시 후 최종 검증 대기 중인 목표 |
| `SUCCESS` | 검증에 성공하여 달성이 확정된 목표 |
| `FAILED` | 검증 실패 또는 포기한 목표 |

```mermaid
stateDiagram-v2
    [*] --> PENDING
    PENDING --> VERIFYING: 완료 표시
    VERIFYING --> PENDING: 당일 완료 표시 취소
    VERIFYING --> SUCCESS: 검증 성공
    VERIFYING --> FAILED: 검증 실패
    PENDING --> FAILED: 포기
    SUCCESS --> [*]
    FAILED --> [*]
```

GitHub Actions의 예약 작업은 한국 시간 매일 00:05에 보호된 서버 검증 API를 호출하도록 설정되어 있습니다. 예약 실행이 지연될 수 있으며, 서버의 조회 과정에서도 날짜가 변경된 후 밀린 정산을 보정할 수 있습니다.

금액 한도가 있는 목표는 해당 일자·카테고리의 등록 지출과 한도를 비교하여 성공 여부를 결정합니다. 금액 한도가 없는 기본 챌린지는 별도의 승인 정책을 따릅니다. 완료 표시 자체로는 XP가 지급되지 않으며, 성공 확정 시 XP, 레벨업 시 포인트 및 지정 보상을 처리합니다. 검증 요청이 반복되더라도 보상이 중복 지급되지 않도록 상태 및 보상 처리를 설계했습니다.

관련 코드: [challenges_router.py](./api/routers/challenges_router.py), [challenge_verification_service.py](./api/services/challenge_verification_service.py), [leveling.py](./api/services/leveling.py), [verify-challenges.yml](./.github/workflows/verify-challenges.yml).

### 4.5. 백엔드 설계 및 구현

FastAPI 서버는 **라우터(HTTP 입출력) → 서비스(도메인 로직) → 모델(DB)** 3계층으로 구성했습니다. 정산·통계·소셜·예산 재생성처럼 규칙이 복잡한 로직은 `services/`로 분리했습니다.

| 영역 | 구현 내용 |
| --- | --- |
| 챌린지 정산 | 완료 표시는 `VERIFYING` 전환만 하고, XP·포인트는 정산에서만 지급합니다. 챌린지 대상 날짜의 지출로 판정하고 상태 변경과 보상을 한 번의 커밋으로 확정하며, 행 잠금과 상태 전이로 중복 지급을 막습니다. 스케줄러 호출에 더해 사용자 조회 시에도 밀린 정산을 보정합니다. |
| 레벨·포인트 | 레벨업마다 포인트를 지급하고 5의 배수 레벨에는 보너스와 전용 아이템을 지급합니다. 포인트 변동은 잔액과 함께 기록합니다. |
| 예산 변경 | 변경 이력을 남기고, 예산을 늘리면 오늘 완료 표시하지 않은 챌린지만 백그라운드에서 새 예산 기준으로 재생성합니다. |
| 카테고리 자동 분류 | 사용자가 고른 카테고리를 거래처별로 기억하고, 없으면 키워드 사전으로 추천합니다. 추천은 항상 사용자가 가진 카테고리 안에서 합니다. |
| 리포트 | 종료된 기간은 캐시해 LLM 총평 중복 호출을 막고, 거래 변경이나 정산 시 캐시를 무효화합니다. |
| 소셜 | 친구 관계는 `pair_key` 유니크 제약으로 중복을 막고, 친구 랭킹은 달성 개수만 공개합니다. 친구에게 보이는 응답에는 금융정보를 포함하지 않습니다. |
| 동시성 | PostgreSQL advisory lock으로 챌린지 생성을 직렬화하고, 유니크 제약 위반은 409로 변환합니다. |
| 시간 처리 | 서버가 UTC이므로 챌린지 날짜·정산 기준은 KST 헬퍼(`time_utils.py`)로 계산합니다. |
| 테스트 | `api/test/`의 테스트는 임시 SQLite에서 실행하며 AI 엔진·LLM은 대역으로 대체합니다. |

관련 코드: [routers/](./api/routers/), [services/](./api/services/), [challenge_verification_service.py](./api/services/challenge_verification_service.py), [category_classifier.py](./api/services/category_classifier.py), [social_service.py](./api/services/social_service.py).

---

## 5. 시스템 아키텍처

```mermaid
flowchart TB
    U[사용자 웹 브라우저] --> FE[React Native / Expo Web]
    FE <-->|HTTP API / JSON / JWT| BE[FastAPI]
    subgraph Server[백엔드 내부]
        BE <-->|데이터 조회 및 저장| ORM[SQLModel / SQLAlchemy]
        BE <-->|Python 함수 호출| AI[소비 전처리 및 ARIMA 예측]
        AI --> RULE[예산 압박도 및 목표 산정]
        BE --> VERIFY[챌린지 검증 및 보상 처리]
    end
    ORM <--> DB[(PostgreSQL 또는 SQLite)]
    RULE <-->|문구 생성| LLM[OpenAI API]
    BE <-->|리포트 총평| LLM
    CRON[GitHub Actions] -->|보호된 정산 API 호출| BE
```

### 구성 요소별 역할

| 구성 요소 | 역할 |
| --- | --- |
| 프론트엔드 | 화면 표시, 사용자 입력, API 요청, 인증 토큰 처리 및 결과 표시 |
| 백엔드 | 회원·거래·예산·리포트·챌린지·성장·소셜 API와 데이터 검증 및 저장 |
| AI 엔진 | 소비 데이터 전처리, 예상 지출, 압박도 및 목표 산정 |
| LLM | 사용자 대상 코칭 문구 및 리포트 총평 생성 |
| 데이터베이스 | 계정, 거래, 카테고리, 예산, 챌린지, 보상, 아이템, 친구 관계 등 관리 |
| 예약 작업 | 외부 스케줄에 따라 서버의 챌린지 검증 API 호출 |

AI 엔진은 FastAPI 서버에서 Python 함수로 호출하는 내부 모듈입니다. 별도의 AI 서버나 별도 포트를 실행할 필요가 없습니다. 데이터베이스 연결은 `DATABASE_URL`로 지정하며, 별도 설정이 없는 로컬 환경에서는 SQLite를 기본값으로 사용합니다.

인증이 필요한 API는 JWT 기반으로 접근을 제어합니다. 자동 정산 API는 일반 사용자 인증과 별개인 서버 비밀값으로 보호됩니다. 비밀키 및 외부 API 키는 서버 환경 변수에서 관리합니다.

상세 설계 및 API 명세는 [시스템 아키텍처](./docs/architecture.md)와 [API 문서](./docs/api.md)를 참고하세요.

---

## 6. 기술 스택

| 영역 | 기술 | 사용 목적 |
| --- | --- | --- |
| Frontend | React Native 0.81.5, React 19.1.0, Expo SDK 54 | 웹 및 모바일 기반 사용자 인터페이스 |
| Language / Routing | TypeScript 5.9, Expo Router 6 | 타입 기반 개발 및 화면 이동 |
| Backend | Python 3.12.11 권장, FastAPI 0.136.1, Uvicorn | HTTP API 구현 및 서버 실행 |
| ORM / DB | SQLModel, SQLAlchemy, PostgreSQL, SQLite | 관계형 데이터 관리 및 로컬 개발 |
| AI / Forecast | Pandas, NumPy, statsmodels ARIMA | 소비 데이터 처리 및 시계열 예측 |
| LLM | OpenAI API | 챌린지 코칭 문구 및 소비 리포트 총평 |
| Authentication | JWT, bcrypt / passlib | 인증 토큰 및 비밀번호 해시 처리 |
| File Processing | CSV, openpyxl, python-multipart | 거래 파일 읽기 및 업로드 처리 |
| Deployment | Vercel, Render (저장소 배포 설정 기준) | 프론트엔드 및 백엔드 웹 배포 |
| Scheduling | GitHub Actions | 일일 챌린지 정산 예약 |
| Version Control | Git, GitHub | 소스 코드 및 협업 이력 관리 |

프론트엔드 의존성은 [package.json](./frontend/mobile/package.json)과 [package-lock.json](./frontend/mobile/package-lock.json), 서버용 Python 의존성은 [api/requirements.txt](./api/requirements.txt)를 기준으로 합니다.

---

## 7. 설치 및 실행 방법

### 7.1. 배포 웹사이트 이용

**[Moni 웹 서비스 열기](https://spy-capstone-repo.vercel.app)**

배포 환경에서는 별도의 프로그램 설치 없이 PC 또는 모바일 브라우저에서 서비스에 접속할 수 있습니다. 회원가입 또는 로그인을 통해 서비스를 이용합니다. 화면별 시연 절차는 [Self-Demo 가이드](./self_demo.md)를 참고하세요.

| 항목 | 주소 또는 문서 |
| --- | --- |
| 프론트엔드 웹 | https://spy-capstone-repo.vercel.app |
| 백엔드 배포 설정 주소 | https://spy-capstonerepo.onrender.com |
| 기능별 이용 및 시연 | [Self-Demo 가이드](./self_demo.md) |
| 실행 및 기능 검증 | [테스트 시나리오](./docs/test-scenario.md) |

배포 환경은 저장소의 로컬 실행 환경과 별개의 서비스 및 데이터베이스를 사용하므로 두 환경의 데이터가 자동으로 공유되는 것은 아닙니다.

### 7.2. 로컬 실행 준비

다음 안내는 Windows PowerShell 및 Expo Web을 기준으로 작성했습니다. 상세한 설치 방법, 환경 변수와 문제 해결은 [통합 설치 및 실행 가이드](./docs/RUN.md)에 정리되어 있습니다.

| 프로그램 | 설치 조건 |
| --- | --- |
| Git | 저장소 다운로드 |
| Python | 3.12.11 권장 (`api/runtime.txt` 기준) |
| Node.js | Expo SDK 54 기준 최소 20.19.x, 22 LTS 권장 |
| npm | Node.js 설치 시 함께 제공 |
| 웹 브라우저 | Chrome, Edge 등 |
| PostgreSQL | 해당 DB를 사용할 경우에만 별도 준비. 기본 로컬 DB는 SQLite |

```powershell
git clone https://github.com/SPY-capstone-2026/SPY-capstoneREPO.git
cd SPY-capstoneREPO
```

이미 저장소가 있다면 기존 파일을 보존하고 저장소 최상위 폴더에서 시작합니다.

### 7.3. 백엔드 실행

첫 번째 터미널에서 저장소 최상위 폴더를 기준으로 다음 명령을 실행합니다.

```powershell
cd api
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

JWT 서명에 사용할 비밀키를 생성합니다.

```powershell
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))"
```

`api/.env` 파일이 없다면 생성하고 아래 값을 설정합니다. `SECRET_KEY`에는 위 명령으로 생성한 실제 값을 입력합니다. 기존 환경 파일이 있다면 덮어쓰지 않습니다.

```dotenv
SECRET_KEY=REPLACE_WITH_GENERATED_RANDOM_KEY
DATABASE_URL=sqlite:///./moni.db
```

| 환경 변수 | 설명 |
| --- | --- |
| `SECRET_KEY` | 필수. JWT 서명 비밀키 |
| `DATABASE_URL` | DB 연결 문자열. 미설정 시 SQLite 기본값 사용 |
| `OPENAI_API_KEY` | 선택. LLM 코칭 문구 및 리포트 총평 생성에 사용 |
| `MONI_LLM_MODEL` | 선택. 사용할 LLM 모델 지정 |
| `CRON_SECRET` | 외부 예약 작업을 연동할 때 사용하는 정산 API 인증값 |

실제 비밀키, API 키 및 DB 비밀번호는 저장소에 커밋하지 않습니다.

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000
```

- 백엔드: http://localhost:8000
- Swagger API 문서: http://localhost:8000/docs

신규 SQLite 환경에서는 서버 기동 시 현재 모델을 바탕으로 테이블을 생성합니다. 배포 환경의 사용자·거래·상점 데이터가 자동 복제되는 것은 아닙니다. 기존 DB의 스키마 갱신 및 시드 데이터 준비는 [통합 설치 및 실행 가이드](./docs/RUN.md)를 참고하세요. 데이터 삭제를 포함하는 `seed_all.py`는 일반적인 실행 과정에서 사용하지 않습니다.

### 7.4. 프론트엔드 실행

새 터미널을 열고 저장소 최상위 폴더를 기준으로 실행합니다.

```powershell
cd frontend/mobile
npm ci
if (-not (Test-Path .env.local)) { Copy-Item .env.example .env.local }
```

`frontend/mobile/.env.local`에서 API 접속 주소를 확인합니다.

```dotenv
EXPO_PUBLIC_API_BASE_URL=http://localhost:8000
```

```powershell
npx tsc --noEmit
npx expo start --web --clear --port 8081
```

- 로컬 웹 서비스: **http://localhost:8081**
- 두 터미널의 백엔드 및 프론트엔드 프로세스를 모두 실행한 상태에서 이용합니다.
- `EXPO_PUBLIC_API_BASE_URL`을 통해 로컬 또는 배포 API를 선택할 수 있습니다. 배포 API를 선택하면 공유 환경의 데이터에 영향을 줄 수 있습니다.

실제 Expo 애플리케이션은 `frontend/mobile/`에 있습니다. `frontend/index.html`은 README를 표시하는 별도의 정적 페이지입니다.

### 7.5. 실행 관련 문서 안내

| 문서 | 참고할 내용 |
| --- | --- |
| [Self-Demo 가이드](./self_demo.md) | 배포 웹과 로컬 접속 방법, 화면별 이용 순서 및 기능 체험 |
| [테스트 시나리오](./docs/test-scenario.md) | 실행 환경, 웹 기반 기능 테스트, 코드/API 검증 |
| [통합 설치 및 실행 가이드](./docs/RUN.md) | 최초 설치, 의존성, 환경 변수, DB 설정, 서버 실행 및 문제 해결 |
| [프론트엔드 README](./frontend/mobile/README.md) | Expo Web 설치와 실행, 프론트 구조 및 연동 방법 |

일반 서비스 실행 시 AI 서버를 추가로 시작할 필요는 없습니다. AI 모듈 단독 검증이 필요한 경우 서버용 의존성과 별도의 테스트 입력을 준비한 개발 환경에서 수행합니다.

---

## 8. 저장소 구조

```text
SPY-capstoneREPO/
├── README.md                         # 프로젝트 종합 소개
├── self_demo.md                      # 서비스 이용 및 시연 가이드
├── Procfile                          # 백엔드 배포 실행 명령
├── .github/
│   └── workflows/
│       └── verify-challenges.yml      # 일일 챌린지 정산 예약
├── api/                              # FastAPI 백엔드
│   ├── main.py                       # 서버 진입점 및 라우터 구성
│   ├── auth.py                       # 인증 처리 (JWT, 비밀번호 해시)
│   ├── models.py                     # DB 모델
│   ├── schemas.py                    # API 요청·응답 관련 스키마
│   ├── serializers.py                # 응답 데이터 변환 (친구 공개 정보 분리 포함)
│   ├── routers/                      # 기능별 API
│   │   ├── auth_router.py            # 회원가입·로그인
│   │   ├── users_router.py           # 내 정보 조회·수정
│   │   ├── transactions_router.py    # 거래 CRUD, 카테고리 추천, 파일 가져오기
│   │   ├── categories_router.py      # 카테고리별 예산, 예산 변경 이력
│   │   ├── reports_router.py         # 주간·월간·카테고리별 월 합계 리포트
│   │   ├── challenges_router.py      # 챌린지 생성·조회·상태 변경·기록·통계
│   │   ├── shop_router.py            # 상점·인벤토리·장착
│   │   ├── social_router.py          # 친구·공개 프로필·랭킹
│   │   └── internal_router.py        # 외부 스케줄러용 정산 API (CRON_SECRET)
│   ├── services/                     # 도메인 로직 및 데이터 처리
│   │   ├── challenge_verification_service.py   # 자정 정산 및 보상 확정
│   │   ├── challenge_regeneration_service.py   # 예산 증액 시 챌린지 재생성
│   │   ├── challenge_service.py                # 기본 챌린지, 생성 직렬화(advisory lock)
│   │   ├── challenge_history_service.py        # 지난 챌린지 날짜별 조회
│   │   ├── challenge_stats_service.py          # 달성 개수·연속 달성일·카테고리 통계
│   │   ├── leveling.py                         # XP·레벨·포인트 보상
│   │   ├── budget_service.py                   # 예산 변경 이력
│   │   ├── category_classifier.py              # 거래처 기반 카테고리 자동 분류
│   │   ├── transaction_import_service.py       # CSV/XLSX 가져오기
│   │   ├── reports_service.py                  # 리포트 집계 계산
│   │   ├── report_cache_service.py             # 종료된 기간 리포트 캐시
│   │   ├── shop_service.py                     # 아이템 구매·장착
│   │   ├── social_service.py                   # 친구 관계·랭킹
│   │   ├── common_service.py                   # 기본 카테고리 설정
│   │   └── time_utils.py                       # KST 기준 시간 헬퍼
│   ├── migrations/                   # 기존 DB 스키마 변경 이력
│   ├── test/                         # 백엔드 테스트
│   │   ├── test_challenge_verification.py      # 정산·보상 검증
│   │   ├── test_challenge_history.py           # 챌린지 기록 조회
│   │   ├── test_budget_and_regeneration.py     # 예산 변경·챌린지 재생성
│   │   ├── test_social.py                      # 친구 관계
│   │   ├── test_signup_nickname_ranking.py     # 닉네임·친구 랭킹
│   │   ├── test_transaction_import.py          # 파일 가져오기
│   │   ├── test_category_monthly.py            # 카테고리별 월 합계
│   │   ├── test_seed_generation.py             # 시드 데이터 생성
│   │   └── pg_concurrency_check.py             # PostgreSQL 동시성 점검 스크립트
│   ├── conftest.py                   # 테스트 설정 (임시 SQLite, AI 엔진 대역)
│   ├── seed_all.py                    # 개발용 데이터 초기화 스크립트
│   ├── seed_shop_catalog.py           # 상점 데이터 관련 스크립트
│   ├── requirements.txt              # 서버 의존성
│   ├── runtime.txt                   # Python 버전 설정
│   └── ai/                           # AI 소비 예측 및 코칭 엔진
│       ├── moni_engine/
│       │   ├── preprocessing.py      # 일 단위 소비 시계열 및 전처리
│       │   ├── prediction.py         # ARIMA 및 평균 기반 예측
│       │   ├── budget.py             # 예산 관련 분석
│       │   ├── challenge.py          # 챌린지 산정 규칙
│       │   ├── engine.py             # 엔진 통합 진입점
│       │   ├── llm_client.py         # LLM 호출 및 대체 문구
│       │   └── report.py             # 리포트 관련 분석·총평
│       ├── notebooks/                # 분석 및 모델 실험
│       ├── test_challenge.py         # 챌린지 생성 실행 예제
│       ├── test_report_mock.py       # 리포트 총평 확인
│       └── README.md                 # AI 엔진 설명 및 실행 방법
├── frontend/
│   ├── index.html                    # README 정적 뷰어
│   └── mobile/                       # 실제 React Native / Expo 앱
│       ├── app/                      # 화면 및 Expo Router 라우팅
│       ├── components/               # 공통 UI 및 캐릭터·방 구성
│       ├── contexts/                 # 공통 테마 및 공유 상태
│       ├── services/                 # API 호출 및 데이터 가공
│       ├── constants/                # UI 상수 및 스타일 설정
│       ├── types/                    # TypeScript 타입 정의
│       ├── utils/                    # 유틸리티
│       ├── .env.example              # API 주소 설정 예시
│       ├── package.json
│       ├── package-lock.json
│       └── README.md                 # 프론트엔드 개발 가이드
└── docs/                             # 프로젝트 문서
    ├── RUN.md                        # 통합 설치 및 실행
    ├── api.md                        # API 명세
    ├── architecture.md               # 시스템 아키텍처
    ├── test-scenario.md              # 테스트 절차 및 기대 결과
    ├── PMF.md                        # 문제 및 서비스 적합성 분석
    ├── AI 예측모델 비교리포트.md       # 예측 모델 비교 과정
    ├── elevator_speech.md            # 프로젝트 소개 자료
    ├── Team_Ground_Rule.md           # 팀 협업 규칙
    └── 2026-2-meetings.md            # 회의록
```

### 기능별 주요 소스 코드

| 기능 | 코드 위치 |
| --- | --- |
| 회원 및 프로필 | [auth_router.py](./api/routers/auth_router.py), [users_router.py](./api/routers/users_router.py), [auth.py](./api/auth.py) |
| 지출 관리 및 파일 가져오기 | [transactions_router.py](./api/routers/transactions_router.py), [transaction_import_service.py](./api/services/transaction_import_service.py) |
| 카테고리 자동 분류 | [category_classifier.py](./api/services/category_classifier.py) |
| 카테고리 및 예산 | [categories_router.py](./api/routers/categories_router.py), [budget_service.py](./api/services/budget_service.py) |
| 예산 변경에 따른 챌린지 재생성 | [challenge_regeneration_service.py](./api/services/challenge_regeneration_service.py) |
| 리포트 | [reports_router.py](./api/routers/reports_router.py), [reports_service.py](./api/services/reports_service.py), [report_cache_service.py](./api/services/report_cache_service.py) |
| 챌린지 | [challenges_router.py](./api/routers/challenges_router.py), [challenge_verification_service.py](./api/services/challenge_verification_service.py) |
| 챌린지 기록·통계 | [challenge_history_service.py](./api/services/challenge_history_service.py), [challenge_stats_service.py](./api/services/challenge_stats_service.py) |
| 자동 정산 (내부 API) | [internal_router.py](./api/routers/internal_router.py), [time_utils.py](./api/services/time_utils.py) |
| AI 분석 | [moni_engine/](./api/ai/moni_engine/) |
| 성장 및 상점 | [leveling.py](./api/services/leveling.py), [shop_router.py](./api/routers/shop_router.py), [shop_service.py](./api/services/shop_service.py) |
| 소셜 | [social_router.py](./api/routers/social_router.py), [social_service.py](./api/services/social_service.py) |
| 화면 및 라우팅 | [app/](./frontend/mobile/app/) |
| 캐릭터·방 편집 | [CharacterRoom.tsx](./frontend/mobile/components/CharacterRoom.tsx) |
| 공통 테마 | [MoniThemeContext.tsx](./frontend/mobile/contexts/MoniThemeContext.tsx) |

---

## 9. 테스트 및 검증

기능 테스트는 화면에서 사용자 흐름을 확인하는 웹 테스트와 서버 요청·응답·데이터를 확인하는 코드/API 테스트로 구분합니다. 세부 절차, 기대 결과 및 유지보수 점검 항목은 [테스트 시나리오](./docs/test-scenario.md)를 참고하세요.

| 검증 대상 | 주요 확인 항목 |
| --- | --- |
| 인증 | 회원가입, 로그인, 프로필 조회·수정, 로그아웃 |
| 소비 및 예산 | 지출 추가·수정·삭제, 자동 분류, 예산 변경 및 이력 |
| 파일 가져오기 | 미리보기, 제외 대상, 카테고리 선택, 확정 등록 및 중복 처리 |
| AI 및 챌린지 | 데이터 조건별 모델 선택, 목표 산정, 완료 대기, 성공·실패 검증 및 중복 보상 방지 |
| 리포트 | 주간·월간 조회, 기간 이동, 지출 합계, 예산 변경, 총평 |
| 성장 및 꾸미기 | XP·레벨, 포인트, 아이템 장착·해제, 테마 변경 및 가구 배치 저장 |
| 소셜 | 친구 검색, 요청, 수락, 공개 프로필 조회 및 친구 랭킹 |
| 웹 UI | PC 및 모바일 브라우저의 화면 배치, 입력, 탐색 및 표시 상태 |

### 백엔드 자동 테스트

`api/test/`의 테스트는 챌린지 정산·보상, 챌린지 기록, 예산 변경과 재생성, 친구 관계, 닉네임·랭킹, 거래 가져오기, 카테고리별 월 합계, 시드 생성을 다룹니다. `conftest.py`는 기본적으로 임시 SQLite를 사용하고, 무거운 AI 엔진·LLM 모듈은 대역으로 대체합니다.

```powershell
# api/ 에서 실행 (pytest가 설치되어 있어야 합니다)
.\.venv\Scripts\python.exe -m pytest test -q
```

`TEST_DATABASE_URL`을 지정하면 해당 DB에서 테스트를 실행할 수 있습니다. 테스트가 테이블을 삭제하고 다시 만들기 때문에, **배포 환경 DB 주소는 절대 지정하지 않습니다.** PostgreSQL 환경의 동시성 점검은 `test/pg_concurrency_check.py`로 별도 수행합니다.

### 개발용 확인 명령어

프론트엔드 TypeScript 타입 검사 (`frontend/mobile/`에서 실행):

```powershell
npx tsc --noEmit
```

백엔드 Python 문법 확인 (`api/`에서 실행):

```powershell
.\.venv\Scripts\python.exe -m compileall -q routers services ai/moni_engine
```

위 명령은 타입·문법을 확인하기 위한 것이며 웹 기능 검증 및 실제 AI 예측 평가와는 구분합니다. 정산·DB 변경·데이터 초기화 테스트는 공유 배포 환경과 분리된 개발용 데이터베이스에서 수행하는 것을 권장합니다.

---

## 10. 관련 문서

| 문서 | 설명 |
| --- | --- |
| [Self-Demo 가이드](./self_demo.md) | 배포 웹 및 로컬 환경에서 기능을 이용하고 시연하는 방법 |
| [설치 및 실행 가이드](./docs/RUN.md) | 처음 설치하는 사용자를 위한 실행 및 환경 설정 안내 |
| [테스트 시나리오](./docs/test-scenario.md) | 웹 화면·코드/API 테스트 절차 및 기대 결과 |
| [API 명세](./docs/api.md) | 엔드포인트, 요청·응답 및 인증 방식 |
| [시스템 아키텍처](./docs/architecture.md) | 시스템 설계, 데이터 처리 구조 및 주요 모듈 |
| [프론트엔드 README](./frontend/mobile/README.md) | Expo 환경 설정, 화면 구성 및 프론트 연동 |
| [AI README](./api/ai/README.md) | AI 엔진 구성과 실행 방법. 현재 운영 예측 모델과 조건은 본 문서 및 `prediction.py` 기준 |
| [AI 예측모델 비교리포트](./docs/AI%20예측모델%20비교리포트.md) | 예측 모델 비교 및 실험 과정 |
| [PMF](./docs/PMF.md) | 서비스 기획 및 문제·시장 분석 |
| [Elevator Speech](./docs/elevator_speech.md) | 프로젝트 소개 자료 |
| [Team Ground Rule](./docs/Team_Ground_Rule.md) | 팀 협업 및 운영 규칙 |
| [회의록](./docs/2026-2-meetings.md) | 개발 과정 및 회의 기록 |

---

## 11. 팀 구성

**팀명: SPY**

| 담당 분야 | 팀원 | 주요 영역 |
| --- | --- | --- |
| AI / 예측 엔진 | 신희조 | 소비 데이터 전처리, 지출 예측, 챌린지 분석 및 AI 코칭 |
| Backend | 윤수연 | 인증·사용자·거래 API, DB 모델링, 챌린지 검증·정산과 보상 로직, 예산·리포트·소셜 API, 상점·인벤토리 구조 설계 및 API, 거래처 기반 카테고리 자동 분류, 시드 데이터, 배포 |
| Backend | 박은수 | 서버 API, 데이터 관리 및 서비스 기능 연동 |
| Frontend (Mobile / Web) | 박은수 | 사용자 인터페이스, 화면 구성 및 API 연동 |

---

**Moni는 소비 예측을 오늘의 실천으로, 검증된 실천을 지속적인 성장으로 연결하는 소비 습관 코칭 서비스입니다.**
