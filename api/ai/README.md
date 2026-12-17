# Moni AI 엔진

소비 예측, 데일리 챌린지 생성, 월간·주간 리포트 총평, 다음 달 예산 추천을 맡는 모듈입니다.
백엔드가 `moni_engine`을 직접 import해서 호출합니다.

금액 계산과 카테고리 선정은 모두 코드(통계 모델과 규칙)가 하고, LLM(OpenAI)은 계산이 끝난 결과를 안내 문장으로 바꾸는 데만 씁니다.

## 빠르게 시작하기

Python 3.12 기준입니다. AI 엔진은 따로 의존성 파일이 없고 서버와 같은 `api/requirements.txt`를 씁니다.

```bash
cd api
pip install -r requirements.txt

cd ai
MONI_SKIP_LLM=1 python test_challenge.py
```

Windows PowerShell에서는 `$env:MONI_SKIP_LLM=1; python test_challenge.py`로 실행합니다.

백엔드 시드 데이터(`api/seed_transactions.csv`)로 챌린지를 생성해서 출력합니다. DB와 API 키 없이 돌아갑니다.

```
기준 날짜 2026-09-15 / 생성된 챌린지 3개

[식비] 금지형 · Hard · XP 30
  문구 : 오늘은 식비 지출 없이 하루를 보내보세요.
  한도 : 0원  (압박도 1.95, 모델 arima)
  월말 예상 586,015원 / 예산 300,000원
...
```

날짜를 넘기면 그날 기준으로 생성합니다(`python test_challenge.py 2026-09-15`). `MONI_SKIP_LLM=1` 대신 `OPENAI_API_KEY`를 설정하면 문구가 GPT로 바뀝니다.

스크립트는 `api/ai` 폴더에서 실행해야 `moni_engine`을 찾을 수 있습니다. 서버에서는 `api/main.py`가 이 경로를 추가해 줍니다.

## 구성

| 파일 | 역할 |
|---|---|
| `moni_engine/preprocessing.py` | 거래내역을 카테고리별 하루 지출 시계열로 변환 |
| `moni_engine/prediction.py` | 월말 예상 지출 예측(ARIMA), 예산 압박도 계산 |
| `moni_engine/challenge.py` | 오늘의 한도, 챌린지 유형, XP 계산 |
| `moni_engine/llm_client.py` | OpenAI 호출 |
| `moni_engine/engine.py` | 챌린지 생성 진입점 `get_today_challenges()` |
| `moni_engine/report.py` | 주간·월간 리포트 총평 |
| `moni_engine/budget.py` | 다음 달 예산 추천 |
| `test_challenge.py` | 챌린지 생성 실행 예제 |
| `test_report_mock.py` | 리포트 총평 확인 (BE 응답 mock) |
| `test_comment_quality.py` | 월간 총평 품질을 여러 번 돌려 측정 (실제 API 호출, 비용 발생) |

자주 나오는 말:
- **예산 압박도**: 월말 예상 지출 ÷ 예산. 1을 넘으면 이대로 가면 예산을 넘긴다는 뜻입니다.
- **폴백**: 데이터가 부족하거나 모델·LLM이 실패했을 때 쓰는 단순한 대체 경로입니다.
- **streak**: 한 카테고리에 연속으로 지출하지 않은 날 수입니다.

## 데일리 챌린지

### 호출

```python
from datetime import date
from moni_engine.engine import get_today_challenges

results = get_today_challenges(
    transactions_df=transactions_df,            # 거래내역 DataFrame
    user_profile=user_profile,                  # {"user_id": ..., "valid_data_start_date": ...}
    category_settings_df=category_settings_df,  # 카테고리별 예산 DataFrame
    target_date=date(2026, 11, 15),             # KST 기준
)
```

`results`는 0~4개의 dict 리스트이고, 하나가 `Daily_Challenges` 한 행입니다. 예산 압박도가 높은 카테고리 3개에 챌린지를 하나씩 만들고, 연속 무지출 중인 카테고리가 있으면 보너스 챌린지를 하나 더 붙입니다.

입력 컬럼:
- `transactions_df`: `user_id`, `tx_date`, `amount`, `final_category`
- `category_settings_df`: `user_id`, `category_name`, `budget_limit`, `is_daily_challenge` (True인 카테고리만 대상)

`final_category`와 `category_name`은 같은 문자열이어야 매칭됩니다.

반환되는 dict의 주요 키:

| 키 | 내용 |
|---|---|
| `category_name`, `challenge_date` | 대상 카테고리와 날짜 |
| `challenge_type` | 유지형, 제한형, 강한 제한형, 금지형, streak형 |
| `difficulty`, `xp_reward` | 난이도와 보상 XP |
| `challenge_text` | 사용자에게 보여줄 문구 |
| `ai_metadata` | 예측값, 압박도, 한도, 사용 모델 등. JSON 컬럼에 그대로 저장 |

### 생성 과정

1. 카테고리마다 최근 365일의 하루 지출 시계열을 만듭니다.
2. ARIMA(7,0,1)로 남은 기간 지출을 예측하고, 이번 달 실제 지출과 더해 월말 예상 지출을 구합니다.
   - 데이터가 90일 미만이거나 지출이 드문 카테고리는 최근 평균으로 예측합니다.
   - 모델은 저장해 두지 않고 호출할 때마다 새로 맞춥니다(카테고리당 약 0.2초).
3. 예산 압박도 순으로 상위 3개 카테고리를 고릅니다.
4. 오늘의 한도를 정합니다. 오늘 예상 지출에 감축률을 곱하는데, 감축률은 압박도가 높을수록, 남은 예산이 적을수록 작아집니다. 이미 예산을 넘긴 카테고리는 지출 금지가 됩니다.
5. 감축률에 따라 유형과 XP가 정해집니다.

| 유형 | 난이도 | XP |
|---|---|---|
| 유지형 | Easy | 10 |
| 제한형 | Medium | 20 |
| 강한 제한형 | Medium-Hard | 25 |
| 금지형 | Hard | 30 |
| streak형 (보너스) | Special | 15~60 |

6. LLM이 카테고리, 유형, 한도를 받아 안내 문구를 씁니다. 실패하면 규칙 문구("오늘은 카페 지출을 3,000원 이하로 유지해보세요.")를 씁니다.

구간 경계값, 최소 한도 같은 세부 수치는 `challenge.py`와 `prediction.py` 위쪽 상수에 모여 있습니다.

## 리포트 총평

```python
from moni_engine.report import generate_weekly_comment, generate_monthly_comment

weekly = generate_weekly_comment(weekly_report, challenge_stats)

monthly = generate_monthly_comment(
    monthly_report,     # GET /reports/monthly 응답
    challenge_stats,    # GET /challenges/stats/by-category 응답
    budget_history,     # 예산 변경 기록
    category_history=[{"category_name": "식비", "year_month": "2026-09", "total_spent": 152000}, ...],
    category_settings=[{"category_name": "식비", "budget_limit": 300000}, ...],
)
```

BE 응답은 `{"status": ..., "data": ...}` 형태 그대로 넘겨도 됩니다. `category_history`는 리포트 달을 포함한 최근 6개월치를 넘깁니다(예산 추천용).

반환값:
- `comment`: 총평. 예산 추천이 있으면 빈 줄 다음에 이어 붙습니다.
- `comment_source`: `llm`, `rule_fallback`(LLM 실패 또는 검증 탈락), `rule_insufficient_data`(쓸 내용이 부족함)
- `highlights`: 총평의 근거가 된 사실 목록
- 월간만: `budget_recommendations`, `budget_recommendation_text`, `budget_recommendation_status`

총평은 리포트에서 뽑은 사실(예산 사용 비율, 예산을 넘긴 카테고리와 날짜, 달성 수 등)만 LLM에 넘겨서 만듭니다. 결과 문장에 입력에 없던 숫자가 있으면 버리고 규칙 문구로 바꿉니다.

다음 달 예산 추천은 LLM을 쓰지 않습니다. 최근 몇 달의 카테고리별 실제 지출을 기준으로 하되, 챌린지 달성률이 높으면 조금 더 빠듯하게, 낮으면 여유 있게 잡습니다. 진행 중인 달 리포트에서는 20일 이후에만 추천합니다.

## 환경 변수

| 변수 | 설명 |
|---|---|
| `OPENAI_API_KEY` | 없으면 LLM 없이 규칙 문구로 동작합니다 |
| `MONI_LLM_MODEL` | 사용할 모델. 기본값 `gpt-4.1-mini` |
| `MONI_SKIP_LLM` | `1`이면 LLM을 호출하지 않습니다 (테스트용) |

## 예측 모델을 ARIMA로 정한 이유

Prophet, LSTM을 거쳐 단순평균, ARIMA, Prophet, LSTM, Transformer 다섯 가지를 같은 조건으로 비교했고, 카테고리별 월말 예측에서 ARIMA가 가장 정확했습니다. 사용자 한 명의 1년치 데이터로는 딥러닝 모델이 학습할 양이 부족했습니다. 실험 방법과 결과는 [docs/AI 예측모델 비교리포트.md](../../docs/AI%20예측모델%20비교리포트.md)에 있습니다.

`prediction.py`에 남아 있는 `_predict_with_lstm()`, `_predict_with_prophet()`과 `*_FOR_LSTM` 상수 이름은 이전 버전의 흔적이며 호출되지 않습니다.

## 한계

- 실제 사용자로 효과(소비 감소, 지속 사용)를 검증하지 않았습니다.
- 월급날, 명절 같은 외부 요인은 반영하지 않습니다. 갑작스러운 큰 지출은 예측하지 못합니다.
- 챌린지 문구는 리포트 총평과 달리 자동 숫자 검증을 거치지 않습니다. 프롬프트로 한도 금액 외의 숫자를 쓰지 않도록 제한하고 있습니다.
