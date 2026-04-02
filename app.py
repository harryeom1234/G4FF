import streamlit as st
import google-generativeai as genai

st.set_page_config(page_title="인서의 G4FF AI", page_icon="🤖")
st.title("G4FF: 인서 전용 AI 시스템 ⚓️")

# 하이닉스 주주 멘탈 케어용 문구
st.sidebar.markdown(f"### 📉 계좌 전황\n- 하이닉스 평단: **94만**\n- 엔비디아 평단: **$193**")

# API 키 입력 (보안상 사이드바에 숨김)
api_key = st.sidebar.text_input("Gemini API 키를 입력하세요", type="password")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    user_input = st.text_input("질문을 입력하세요:", "하이닉스 구조대 언제 오나요?")
    
    if st.button("전차 시동 걸기"):
        with st.spinner("AI가 분석 중입니다..."):
            response = model.generate_content(user_input)
            st.write("---")
            st.write(response.text)
else:
    st.warning("왼쪽 사이드바에 API 키를 넣어야 엔진이 돌아갑니다! 🎧")