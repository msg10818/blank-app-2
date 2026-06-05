import streamlit as st

# 1. 웹 앱 제목 설정
st.title("🍿 영화관 세트 메뉴 안내")
st.markdown("현재 주문 가능한 **모든 세트 메뉴 조합**을 확인해보세요!")
st.write("---") # 구분선

# 2. 제공해주신 원본 리스트 데이터
popcorn_options = ["기본", "카라멜", "어니언"]
drink_options = ["생수", "탄산음료"]

# 3. 원본 코드의 이중 for문 구조를 그대로 활용
for popcorn in popcorn_options:
    for drink in drink_options:
        # 터미널에 출력하던 print 대신 st.write를 사용하여 웹 화면에 출력
        st.write(f"🍱 **세트메뉴**: {popcorn} 팝콘 + {drink}")