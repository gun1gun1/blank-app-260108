import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, time, date

# 페이지 설정
st.set_page_config(page_title="Streamlit 요소 모음", layout="wide")

# ==================== 제목 및 텍스트 요소 ====================
st.title("📚 Streamlit 요소 학습 가이드")
st.markdown("---")  # 구분선

# 텍스트 요소 섹션
st.header("1️⃣ 텍스트 요소")

# st.subheader: 부제목 표시
st.subheader("1.1 부제목 (subheader)")
st.write("st.subheader()를 사용하여 부제목을 표시합니다.")
st.code("st.subheader('부제목')", language="python")

# st.write: 다양한 형식의 데이터를 표시하는 범용 함수
st.subheader("1.2 일반 텍스트 (write)")
st.write("st.write()는 문자, 숫자, 리스트, 딕셔너리 등 다양한 형식을 출력할 수 있습니다.")
st.write("이것은 일반 텍스트입니다.")
st.write(123)  # 숫자도 출력 가능
st.write([1, 2, 3, 4])  # 리스트도 출력 가능

# st.markdown: Markdown 형식으로 텍스트 표시
st.subheader("1.3 마크다운 텍스트 (markdown)")
st.markdown("""
이것은 **마크다운**으로 작성된 텍스트입니다.
- 리스트 항목 1
- 리스트 항목 2
- 리스트 항목 3
""")

# st.text: 순수 텍스트 표시 (형식 없음)
st.subheader("1.4 순수 텍스트 (text)")
st.text("이것은 순수 텍스트입니다. 마크다운 형식이 적용되지 않습니다.")

# st.code: 코드 블록 표시
st.subheader("1.5 코드 표시 (code)")
st.code("""
def hello():
    print("Hello, Streamlit!")
    return 42
""", language="python")

st.markdown("---")

# ==================== 입력 위젯 ====================
st.header("2️⃣ 입력 위젯")

# st.button: 클릭 가능한 버튼
st.subheader("2.1 버튼 (button)")
st.write("버튼을 클릭하면 True를 반환합니다.")
if st.button("클릭해보세요!", key="btn1"):
    st.write("✅ 버튼이 클릭되었습니다!")

# st.checkbox: 체크박스
st.subheader("2.2 체크박스 (checkbox)")
st.write("체크박스를 선택하거나 해제할 수 있습니다.")
agree = st.checkbox("이 내용에 동의합니다", value=False)
if agree:
    st.write("✅ 동의해주셨습니다!")
else:
    st.write("❌ 동의하지 않으셨습니다.")

# st.radio: 라디오 버튼 (하나만 선택 가능)
st.subheader("2.3 라디오 버튼 (radio)")
st.write("여러 옵션 중 하나만 선택할 수 있습니다.")
option = st.radio("좋아하는 색상을 선택하세요", ["빨강", "파랑", "초록"])
st.write(f"당신이 선택한 색상: {option}")

# st.selectbox: 드롭다운 리스트
st.subheader("2.4 드롭다운 (selectbox)")
st.write("드롭다운 메뉴에서 하나의 옵션을 선택할 수 있습니다.")
selected = st.selectbox("좋아하는 과일을 선택하세요", ["사과", "바나나", "체리", "딸기"])
st.write(f"당신이 선택한 과일: {selected}")

# st.multiselect: 다중 선택
st.subheader("2.5 다중 선택 (multiselect)")
st.write("여러 개의 옵션을 동시에 선택할 수 있습니다.")
selections = st.multiselect("좋아하는 음식을 모두 선택하세요", ["피자", "햄버거", "라면", "초밥", "짜장면"])
st.write(f"당신이 선택한 음식: {selections}")

# st.slider: 슬라이더
st.subheader("2.6 슬라이더 (slider)")
st.write("슬라이더를 드래그하여 값을 선택할 수 있습니다.")
age = st.slider("당신의 나이를 선택하세요", 0, 100, 25)  # 최소값, 최대값, 기본값
st.write(f"당신의 나이: {age}")

# st.text_input: 텍스트 입력
st.subheader("2.7 텍스트 입력 (text_input)")
st.write("사용자가 텍스트를 입력할 수 있습니다.")
name = st.text_input("당신의 이름을 입력하세요", placeholder="예: 김철수")
if name:
    st.write(f"입력하신 이름: {name}")

# st.text_area: 여러 줄 텍스트 입력
st.subheader("2.8 여러 줄 텍스트 입력 (text_area)")
st.write("긴 텍스트를 입력할 수 있습니다.")
comment = st.text_area("의견을 작성해주세요", height=100, placeholder="여기에 입력하세요...")
if comment:
    st.write(f"입력하신 의견:\n{comment}")

# st.number_input: 숫자 입력
st.subheader("2.9 숫자 입력 (number_input)")
st.write("숫자를 입력하거나 화살표로 조정할 수 있습니다.")
number = st.number_input("숫자를 입력하세요", min_value=0, max_value=100, value=50, step=5)
st.write(f"입력하신 숫자: {number}")

# st.date_input: 날짜 입력
st.subheader("2.10 날짜 입력 (date_input)")
st.write("캘린더에서 날짜를 선택할 수 있습니다.")
birth_date = st.date_input("생년월일을 선택하세요", value=date(2000, 1, 1))
st.write(f"선택하신 날짜: {birth_date}")

# st.time_input: 시간 입력
st.subheader("2.11 시간 입력 (time_input)")
st.write("시간을 선택할 수 있습니다.")
selected_time = st.time_input("시간을 선택하세요", value=time(12, 0))
st.write(f"선택하신 시간: {selected_time}")

st.markdown("---")

# ==================== 데이터 표시 ====================
st.header("3️⃣ 데이터 표시 요소")

# 샘플 데이터 생성
sample_df = pd.DataFrame({
    "이름": ["김철수", "이영희", "박민준", "최지은"],
    "나이": [28, 34, 25, 31],
    "점수": [85, 92, 78, 88]
})

# st.dataframe: 상호작용 가능한 데이터 테이블
st.subheader("3.1 데이터프레임 (dataframe)")
st.write("스크롤, 정렬, 필터링이 가능한 테이블입니다.")
st.dataframe(sample_df)

# st.table: 정적 테이블
st.subheader("3.2 정적 테이블 (table)")
st.write("상호작용이 불가능한 단순 테이블입니다.")
st.table(sample_df)

# st.metric: 메트릭 표시
st.subheader("3.3 메트릭 (metric)")
st.write("주요 수치를 강조하여 표시합니다.")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("판매액", "2,500,000원", "+10%")  # 레이블, 값, 변화율
with col2:
    st.metric("방문자", "15,234명", "-2%")
with col3:
    st.metric("전환율", "3.2%", "+0.5%")

# st.json: JSON 형식 데이터 표시
st.subheader("3.4 JSON 표시 (json)")
st.write("JSON 형식의 데이터를 보기 좋게 표시합니다.")
json_data = {
    "사용자": "김철수",
    "이메일": "kim@example.com",
    "나이": 28,
    "활성": True,
    "관심사": ["음악", "영화", "스포츠"]
}
st.json(json_data)

st.markdown("---")

# ==================== 레이아웃 ====================
st.header("4️⃣ 레이아웃 요소")

# st.columns: 여러 열 생성
st.subheader("4.1 열 나누기 (columns)")
st.write("페이지를 여러 열로 나눌 수 있습니다.")
col1, col2, col3 = st.columns(3)  # 3개의 동일한 너비의 열
with col1:
    st.write("📌 첫 번째 열")
    st.button("버튼 1", key="btn2")
with col2:
    st.write("📌 두 번째 열")
    st.button("버튼 2", key="btn3")
with col3:
    st.write("📌 세 번째 열")
    st.button("버튼 3", key="btn4")

# st.expander: 접기/펴기 요소
st.subheader("4.2 접기/펴기 (expander)")
st.write("클릭하면 펼쳐지는 영역을 만듭니다.")
with st.expander("📂 상세 정보 보기"):
    st.write("이것은 숨겨진 콘텐츠입니다.")
    st.code("with st.expander('제목'):\n    st.write('내용')", language="python")

# st.container: 컨테이너
st.subheader("4.3 컨테이너 (container)")
st.write("스타일을 적용할 수 있는 그룹입니다.")
with st.container(border=True):  # 테두리가 있는 컨테이너
    st.write("📦 이것은 컨테이너 안의 콘텐츠입니다.")

# st.tabs: 탭 생성
st.subheader("4.4 탭 (tabs)")
st.write("여러 탭으로 콘텐츠를 분류합니다.")
tab1, tab2, tab3 = st.tabs(["탭 1️⃣", "탭 2️⃣", "탭 3️⃣"])
with tab1:
    st.write("이것은 첫 번째 탭의 내용입니다.")
with tab2:
    st.write("이것은 두 번째 탭의 내용입니다.")
with tab3:
    st.write("이것은 세 번째 탭의 내용입니다.")

st.markdown("---")

# ==================== 차트 ====================
st.header("5️⃣ 차트 요소")

# 샘플 데이터 생성
chart_data = pd.DataFrame({
    "날짜": pd.date_range("2024-01-01", periods=20),
    "판매": np.random.randint(100, 500, 20),
    "방문": np.random.randint(1000, 3000, 20)
})

# st.line_chart: 라인 차트
st.subheader("5.1 라인 차트 (line_chart)")
st.line_chart(chart_data.set_index("날짜")[["판매"]])

# st.bar_chart: 막대 차트
st.subheader("5.2 막대 차트 (bar_chart)")
st.bar_chart(chart_data.set_index("날짜")[["판매", "방문"]])

# st.area_chart: 영역 차트
st.subheader("5.3 영역 차트 (area_chart)")
st.area_chart(chart_data.set_index("날짜")[["판매"]])

st.markdown("---")

# ==================== 미디어 ====================
st.header("6️⃣ 미디어 요소")

# st.image: 이미지 표시
st.subheader("6.1 이미지 (image)")
st.write("URL이나 로컬 파일에서 이미지를 표시할 수 있습니다.")
st.image("https://via.placeholder.com/300x200?text=Sample+Image", caption="샘플 이미지")

# st.audio: 오디오 재생
st.subheader("6.2 오디오 (audio)")
st.write("음성 파일을 재생할 수 있습니다 (URL 또는 업로드 파일)")
# 실제 오디오 파일은 서버에 필요합니다
st.info("💡 오디오는 실제 파일이 필요합니다")

# st.video: 비디오 재생
st.subheader("6.3 비디오 (video)")
st.write("영상 파일을 재생할 수 있습니다 (URL 또는 업로드 파일)")
st.info("💡 비디오는 실제 파일이 필요합니다")

st.markdown("---")

# ==================== 알림 및 상태 ====================
st.header("7️⃣ 알림 및 상태 요소")

# st.success: 성공 메시지
st.subheader("7.1 성공 메시지 (success)")
st.success("✅ 작업이 성공적으로 완료되었습니다!")

# st.info: 정보 메시지
st.subheader("7.2 정보 메시지 (info)")
st.info("ℹ️ 이것은 정보 메시지입니다.")

# st.warning: 경고 메시지
st.subheader("7.3 경고 메시지 (warning)")
st.warning("⚠️ 이것은 경고 메시지입니다.")

# st.error: 오류 메시지
st.subheader("7.4 오류 메시지 (error)")
st.error("❌ 이것은 오류 메시지입니다.")

# st.progress: 진행 바
st.subheader("7.5 진행 바 (progress)")
st.write("작업 진행도를 표시합니다.")
progress = st.progress(0)
for i in range(101):
    progress.progress(i)

st.success("✅ 진행 완료!")

st.markdown("---")

# ==================== 기타 요소 ====================
st.header("8️⃣ 기타 유용한 요소")

# st.divider: 구분선
st.subheader("8.1 구분선 (divider)")
st.write("섹션을 구분하는 선입니다.")
st.divider()
st.write("구분선 아래의 내용")

# st.write with multiple arguments
st.subheader("8.2 파일 업로드 (file_uploader)")
uploaded_file = st.file_uploader("파일을 업로드하세요", type=["csv", "xlsx", "txt"])
if uploaded_file is not None:
    st.write(f"업로드된 파일: {uploaded_file.name}")

# st.sidebar: 사이드바
st.subheader("8.3 사이드바 (sidebar)")
st.write("st.sidebar를 사용하면 왼쪽 사이드바에 요소를 추가할 수 있습니다.")
with st.sidebar:
    st.write("📌 사이드바에 표시되는 내용")
    st.slider("사이드바 슬라이더", 0, 100, 50)

st.markdown("---")

# ==================== 마치며 ====================
st.header("🎓 학습을 마치며")
st.markdown("""
이제 Streamlit의 주요 요소들을 모두 배웠습니다!

**다음 단계:**
1. 이 코드를 참고하여 자신의 프로젝트에 응용해보세요
2. [Streamlit 공식 문서](https://docs.streamlit.io/)에서 더 많은 기능을 배우세요
3. 커뮤니티에 참여하여 다른 개발자들과 경험을 나누세요

**팁:**
- `st.sidebar`를 활용하면 네비게이션을 만들 수 있습니다
- `st.session_state`를 사용하여 상태를 유지할 수 있습니다
- `@st.cache_data` 데코레이터로 성능을 최적화할 수 있습니다

행운을 빕니다! 🚀
""")
