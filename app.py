"""
간단한 실시간 투표 프로그램
- 이름과 객관식 선택 입력
- CSV 파일에 저장
- 항목별 투표자 이름 나열 표시
"""

import streamlit as st
import pandas as pd
from datetime import datetime
import os

# 투표 항목
VOTE_OPTIONS = [
    "AI 기술 역량 확보",
    "AGS 활용 확대",
    "고객 만족도 개선",
]

# CSV 파일 경로
CSV_FILE = "votes.csv"


def load_votes():
    """저장된 투표 데이터 불러오기"""
    if os.path.exists(CSV_FILE):
        return pd.read_csv(CSV_FILE, encoding="utf-8-sig")
    return pd.DataFrame(columns=["이름", "선택", "제출시간"])


def save_vote(name: str, choice: str):
    """투표 결과 CSV에 저장"""
    df = load_votes()
    new_row = pd.DataFrame(
        [{"이름": name, "선택": choice, "제출시간": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}]
    )
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(CSV_FILE, index=False, encoding="utf-8-sig")


def main():
    st.set_page_config(page_title="실시간 투표", page_icon="🗳️", layout="wide")

    st.title("🗳️ 실시간 투표")
    st.markdown("---")

    # === 투표 입력 폼 ===
    with st.form("vote_form", clear_on_submit=True):
        st.subheader("투표하기")
        name = st.text_input("이름을 입력하세요", placeholder="홍길동")
        choice = st.radio("선택하세요", options=VOTE_OPTIONS)
        submitted = st.form_submit_button("제출")

        if submitted:
            if not name.strip():
                st.error("이름을 입력해주세요!")
            else:
                save_vote(name.strip(), choice)
                st.success(f"✅ {name}님의 투표가 저장되었습니다!")

    st.markdown("---")
    st.subheader("📊 실시간 투표 결과")

    # === 결과: 항목별 투표자 이름 나열 ===
    df = load_votes()

    if df.empty:
        st.info("아직 투표가 없습니다. 위 폼에서 투표해보세요!")
    else:
        for option in VOTE_OPTIONS:
            voters = df[df["선택"] == option]["이름"].tolist()
            voter_list = ", ".join(voters) if voters else "(투표 없음)"
            st.markdown(f"**{option}** — {voter_list}")

        # 상세 결과 테이블 (접을 수 있게)
        with st.expander("📋 전체 투표 목록 보기"):
            st.dataframe(df, use_container_width=True)

    st.markdown("---")
    st.caption("투표 결과는 votes.csv 파일에 저장됩니다.")


if __name__ == "__main__":
    main()
