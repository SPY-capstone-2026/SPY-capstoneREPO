"""
챌린지 생성 실행 예제.

BE 시드 데이터(api/seed_transactions.csv)로 get_today_challenges()를 돌려
그날 생성되는 챌린지를 출력한다. DB 없이 실행된다.

실행 (api/ai 폴더에서):
    MONI_SKIP_LLM=1 python test_challenge.py              # LLM 없이 규칙 문구로
    OPENAI_API_KEY=... python test_challenge.py           # 실제 GPT 문구로
    MONI_SKIP_LLM=1 python test_challenge.py 2026-09-15   # 기준 날짜 지정
"""
import sys
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

from moni_engine.engine import get_today_challenges

SEED_TX = Path(__file__).resolve().parent.parent / "seed_transactions.csv"
USER_ID = "user-office-001"

# api/seed_all.py 의 USERS_SEED / CATEGORY_SETTINGS_SEED 와 같은 값
USER_PROFILE = {"user_id": USER_ID, "valid_data_start_date": None}
CATEGORY_SETTINGS = pd.DataFrame([
    {"user_id": USER_ID, "category_name": "카페",   "budget_limit": 80000,  "is_daily_challenge": True},
    {"user_id": USER_ID, "category_name": "식비",   "budget_limit": 300000, "is_daily_challenge": True},
    {"user_id": USER_ID, "category_name": "의류",   "budget_limit": 100000, "is_daily_challenge": True},
    {"user_id": USER_ID, "category_name": "화장품", "budget_limit": 60000,  "is_daily_challenge": True},
    {"user_id": USER_ID, "category_name": "교통",   "budget_limit": 50000,  "is_daily_challenge": False},
])


def main():
    tx = pd.read_csv(SEED_TX)

    if len(sys.argv) > 1:
        target = date.fromisoformat(sys.argv[1])
    else:
        # 시드 데이터 마지막 날의 다음 날
        target = date.fromisoformat(tx["tx_date"].max()) + timedelta(days=1)

    results = get_today_challenges(tx, USER_PROFILE, CATEGORY_SETTINGS, target)

    print(f"기준 날짜 {target} / 생성된 챌린지 {len(results)}개\n")
    for c in results:
        m = c["ai_metadata"]
        print(f"[{c['category_name']}] {c['challenge_type']} · {c['difficulty']} · XP {c['xp_reward']}")
        print(f"  문구 : {c['challenge_text']}")
        if m.get("challenge_origin") == "pressure":
            print(f"  한도 : {m['daily_limit']:,}원  (압박도 {m['budget_pressure']:.2f}, 모델 {m['model_used']})")
            print(f"  월말 예상 {m['predicted_monthly_spend']:,.0f}원 / 예산 {m['budget_limit']:,.0f}원")
        print()


if __name__ == "__main__":
    main()
