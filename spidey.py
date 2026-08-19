import streamlit as st
import folium
from streamlit_folium import st_folium

st.set_page_config(
    page_title = 'SPIDEY TRAKER MOBILE',
    page_icon = '🕷',
    layout = 'centered'
    )

# 모바일 UI 스타일링 (CSS 주입)
st.markdown('''
    <style>
    .stApp { 
        background-color: #080b14; 
        background-image: 
            radial-gradient(circle at 50% 50%, transparent 0%, #080b14 70%),
            linear-gradient(rgba(214, 40, 40, 0.05) 1px, transparent 1px),
            linear-gradient(90deg, rgba(214, 40, 40, 0.05) 1px, transparent 1px);
        background-size: 100% 100%, 25px 25px, 25px 25px;
        color: #e0e6ed; 
    }
  .neon-title {
        text-align: center; 
        color: #ff3b3b; 
        font-weight: 900;
        font-size: 28px;
        letter-spacing: 2px;
        text-shadow: 
            0 0 5px #ff3b3b,
            0 0 10px #ff3b3b,
            0 0 20px #ff0000;
        margin-bottom: 20px;
        animation: blink 2s infinite alternate;
    }
    
    /* [모바일 전용 탭 디자인] 탭 메뉴를 더 사이버틱하게 변경 */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: rgba(255, 255, 255, 0.05);
        padding: 5px;
        border-radius: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        color: #8892b0 !important;
        font-weight: bold;
    }
    .stTabs [aria-selected="true"] {
        color: #ff3b3b !important;
        border-bottom-color: #ff3b3b !important;
    }

    /* [스파이더맨 전용 버튼] 터치하기 좋게 크고 테두리가 빛나는 레드 버튼 */
    div.stButton > button:first-child {
        width: 100%;
        height: 55px;
        font-size: 18px;
        font-weight: bold;
        background: linear-gradient(135deg, #d62828 0%, #9b111e 100%);
        color: white;
        border-radius: 12px;
        border: 1px solid #ff3b3b;
        box-shadow: 0 0 10px rgba(214, 40, 40, 0.5);
        transition: all 0.3s ease;
    }
    div.stButton > button:first-child:active {
        transform: scale(0.98);
        box-shadow: 0 0 5px rgba(214, 40, 40, 0.8);
    }
    
    /* 글자 깜빡임 효과(지지직거리는 SF 느낌 연출) */
    @keyframes blink {
        0%, 100% { opacity: 1; }
        95% { opacity: 1; }
        96% { opacity: 0.8; }
        97% { opacity: 1; }
        99% { opacity: 0.9; }
    }
    </style>
''', unsafe_allow_html=True)

st.markdown("<div class='neon-title'>🕷️ SPIDEY TRACKER v1.2</div>", unsafe_allow_html=True)

tab1, tab2 = st.tabs(['🌐 스파이더맨 실시간 위치', '📸 출몰 제보하기'])

# --- 탭 1: 스파이더맨 전용 지도 화면 ---
with tab1:
    st.caption('현재 전 세계에서 확인된 실시간 스파이더맨 동선')
    
    # 지도 불러오는 동안 로딩
    with st.spinner("🕷️ 스파이더맨 동선 확인 중..."):
        m = folium.Map(
            location=[20.0, 0.0], 
            zoom_start=1.5, 
            tiles="CartoDB dark_matter",
            width="100%",
            height=400
        )
        
        # [스파이더맨 마커 등록]
        folium.Marker(
            location=[37.5665, 126.9780], 
            popup="<b>스파이더맨 확인!</b><br>남산타워 인근 웹스윙",
            icon=folium.Icon(color="red", icon="spider", prefix="fa")
        ).add_to(m)
        
        folium.Marker(
            location=[40.7128, -74.0060], 
            popup="<b>스파이더맨 확인!</b><br>브루클린 브릿지 통과 중",
            icon=folium.Icon(color="red", icon="spider", prefix="fa")
        ).add_to(m)

        # 지도 화면에 렌더링
        st_folium(m, width="100%", height=400, returned_objects=[])

# --- 탭 2: 모바일 창 ---
with tab2:
    st.subheader("스파이디 출몰을 공유하세요")
    st.caption("시민 여러분의 제보가 스파이더맨의 동선 파악에 큰 도움이 됩니다.")
    
    # 입력 필드 단순화
    country = st.selectbox("목격 국가", ["대한민국", "미국", "영국", "프랑스", "일본"])
    city = st.text_input("목격 도시/장소", placeholder="예: 서울 강남역, 뉴욕 타임스퀘어")
    
    uploaded_file = st.file_uploader(
        "📸 스파이더맨 목격 사진 첨부 (선택)",
        type=["jpg", "jpeg", "png"]
    )
    
    if uploaded_file is not None:
        st.image(uploaded_file, caption="업로드된 제보 사진 미리보기", use_container_width=True)
        
    desc = st.text_area("상세 상황", placeholder="예: 빨간 수트를 입고 빌딩 사이를 날아가고 있었어요!")
    
    # 전송 버튼
    if st.button("네드 리즈의 서버로 제보 전송"):
        if city and desc:
            with st.spinner('📡 네드 리즈의 서버로 제보 데이터 및 이미지 전송 중...'):
                import time
                time.sleep(1.2)
            st.success(f"⚡ 제보가 완료되었습니다! [{city}] 위치 정보 분석에 들어갑니다.")
            st.balloons()
        else:
            st.error('장소 입력과 이미지 업로드를 모두 완료해 주세요.')
