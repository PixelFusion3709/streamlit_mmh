import random

import streamlit as st


st.title("중앙고 오늘의 점심 & 행운 룰렛")

mood = st.radio(
    "오늘 기분을 선택해주세요",
    ("피곤함", "보통", "최고"),
    horizontal=True,
)

menus = ["김치찌개", "비빔밥", "떡볶이", "돈까스", "샌드위치"]
messages = [
    "오늘도 한 걸음씩 힘내요!",
    "당신의 하루는 분명 좋은 일이 생길 거예요!",
    "오늘은 맛있는 음식과 함께 행복한 하루!",
]
colors = ["빨강", "주황", "노랑", "초록", "파랑", "보라"]

if st.button("오늘의 추천 뽑기!", use_container_width=True):
    menu = random.choice(menus)
    message = random.choice(messages)
    color = random.choice(colors)

    with st.container(border=True):
        st.subheader("오늘의 추천")
        st.write(f"**기분:** {mood}")
        st.write(f"**추천 메뉴:** {menu}")
        st.write(f"**오늘의 응원:** {message}")
        st.write(f"**행운의 색깔:** {color}")

    st.balloons()
