import streamlit as st

# 웹페이지 제목 설정
st.title("🎢 놀이기구 탑승 가능 여부 확인기")
st.write("키를 입력하시면 탑승 가능 여부를 바로 확인하실 수 있습니다.")

# 구분선
st.divider()

# 스트림릿 UI: 슬라이더로 키 입력 받기 (최소 50cm ~ 최대 250cm, 기본값 150cm)
height = st.slider("당신의 키(cm)를 선택하세요", min_value=50, max_value=250, value=150)

# 입력받은 키 출력
st.subheader(f"입력된 키: {height} cm")

# 조건문 처리 및 결과 시각화
if height < 100:
    st.error("🚫 탑승 불가 (키가 100cm 미만입니다.)")
elif height < 130:
    st.warning("⚠️ 보호자 동행 시 탑승 가능")
elif height < 195:
    st.success("✅ 탑승 가능! 즐거운 시간 되세요.")
else:
    st.error("🚫 탑승 불가 (키가 195cm 이상입니다.)")