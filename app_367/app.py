import streamlit as st

# 1. 페이지 레이아웃
st.set_page_config(page_title="모임 회비 관리 계산기", layout="centered")

# 2. 사진과 똑같이 만들기 위한 하드코어 CSS
st.markdown("""
    <style>
    /* 배경 및 타이틀 */
    .stApp { background-color: #FFFFFF; }
    h1 { text-align: center; color: #333; font-weight: 800; font-size: 2.2rem; }
    .stCaption { text-align: center; font-size: 1rem; color: #666; margin-bottom: 2rem; }

    /* 숫자 입력칸 (+/- 버튼 제거) */
    div[data-baseweb="input"] { border: 1px solid #EAEAEA !important; border-radius: 6px !important; }
    button[step="1"], button[step="1000"] { display: none !important; }

    /* 슬라이더 커스텀: 사진처럼 얇은 주황/회색 바 구현 */
    .stSlider [data-baseweb="slider"] { height: 8px !important; border-radius: 4px !important; background: #E0E0E0 !important; }
    .stSlider [data-baseweb="slider"] > div > div { background: #FF7F27 !important; height: 8px !important; border-radius: 4px 0 0 4px !important; }
    
    /* 슬라이더 동그란 버튼 숨기기 (사진에 버튼이 안 보임) */
    .stSlider [role="slider"] { 
        width: 0px !important; height: 0px !important; border: none !important; background: transparent !important; box-shadow: none !important;
    }

    /* 결과창(우측) 스타일 */
    div[data-testid="stTextInput"] input:disabled {
        background-color: #FFFFFF !important;
        border: 1px solid #EAEAEA !important;
        color: #333333 !important;
        opacity: 1 !important;
        -webkit-text-fill-color: #333333 !important;
    }

    /* 하단 버튼 */
    .stButton > button {
        height: 3.5rem !important;
        border-radius: 10px !important;
        font-size: 1.2rem !important;
        font-weight: bold !important;
        border: none !important;
    }
    /* Clear 버튼: 아주 연한 보랏빛 도는 회색 */
    div[data-testid="column"]:nth-child(1) button { background-color: #ECECF1 !important; color: #333; }
    /* Submit 버튼: 쨍한 주황색 */
    div[data-testid="column"]:nth-child(2) button { background-color: #FF7F27 !important; color: white !important; }

    /* 팁 비율 옆의 숫자 칸 디자인 */
    .tip-box-container {
        display: flex; justify-content: flex-end; align-items: center; gap: 5px;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. 화면 구성
st.title("모임 회비 관리 계산기")
st.caption("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

col_left, col_right = st.columns(2)

with col_left:
    total = st.number_input("총 금액 (원)", value=100000)
    people = st.number_input("인원 수 (명)", value=4)
    
    # 사진의 팁 비율 헤더 + 숫자칸 + 리셋 버튼 라인
    t_head, t_box = st.columns([2, 1])
    with t_head:
        st.write("팁/서비스 비율 (%)")
    with t_box:
        # 사진처럼 우측에 붙은 숫자 칸 (새로고침 아이콘은 텍스트로 대체)
        tip_val = st.number_input("tip_num", value=10, label_visibility="collapsed")
        
    # 슬라이더: 노브(손잡이)가 없는 주황색 바
    tip_pct = st.slider("tip_slider", 0, 20, tip_val, label_visibility="collapsed")
    # 사진 하단의 0과 20 표시
    st.markdown("<div style='display:flex; justify-content:space-between; color:#CCC; font-size:12px; margin-top:-15px;'><span>0</span><span>20</span></div>", unsafe_allow_html=True)

# 계산
final_total = int(total * (1 + tip_pct / 100))
per_person = int(final_total / people)

with col_right:
    st.text_input("1인당 금액 (원)", value=f"{per_person:,}", disabled=True)
    st.text_input("팁 포함 총 금액 (원)", value=f"{final_total:,}", disabled=True)

st.write("")

# 4. 하단 버튼
b1, b2 = st.columns(2)
with b1:
    if st.button("Clear"):
        st.rerun()
with b2:
    if st.button("Submit"):
        st.success("계산 완료!")