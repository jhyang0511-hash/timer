import streamlit as st
import time

# 페이지 기본 설정
st.set_page_config(page_title="Streamlit Focus Timer", page_icon="⏱️")

st.title("⏱️ Focus Timer")
st.write("집중할 시간을 선택하세요.")

# 세션 상태 초기화 (타이머 실행 중인지 확인)
if 'running' not in st.session_state:
    st.session_state.running = False

# 타이머 로직 함수
def start_timer(total_seconds):
    placeholder = st.empty()
    stop_button_placeholder = st.empty()
    
    # 타이머 실행 중 상태 설정
    st.session_state.running = True
    
    # 중지 버튼 표시
    with stop_button_placeholder.container():
        if st.button("⏹️ 초기화 (Reset)", key="stop_btn"):
            st.session_state.running = False
            st.experimental_rerun()

    while total_seconds > 0 and st.session_state.running:
        # 분:초 형식으로 변환
        mins, secs = divmod(total_seconds, 60)
        time_format = '{:02d}:{:02d}'.format(mins, secs)
        
        # 화면에 큰 글씨로 시간 표시
        placeholder.markdown(f"<h1 style='text-align: center; font-size: 80px;'>{time_format}</h1>", unsafe_allow_html=True)
        
        time.sleep(1)
        total_seconds -= 1

    # 시간이 다 되었거나 중지되었을 때 처리
    if total_seconds == 0 and st.session_state.running:
        placeholder.markdown("<h1 style='text-align: center; font-size: 80px; color: red;'>Time's Up!</h1>", unsafe_allow_html=True)
        st.success("⏰ 설정한 시간이 종료되었습니다!")
        st.balloons() # 화면 알림 효과 (풍선)
        st.session_state.running = False
    
    # 초기화 버튼 정리
    stop_button_placeholder.empty()

# --- UI 레이아웃 (버튼 배치) ---
col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("3분 (3 Min)", use_container_width=True):
        start_timer(3 * 60)

with col2:
    if st.button("5분 (5 Min)", use_container_width=True):
        start_timer(5 * 60)

with col3:
    if st.button("10분 (10 Min)", use_container_width=True):
        start_timer(10 * 60)

with col4:
    if st.button("15분 (15 Min)", use_container_width=True):
        start_timer(15 * 60)

# --- 수동 리셋 버튼 (타이머가 돌지 않을 때 보임) ---
if not st.session_state.running:
    st.markdown("---")
    if st.button("🔄 화면 새로고침 (전체 초기화)", use_container_width=True):
        st.rerun()
