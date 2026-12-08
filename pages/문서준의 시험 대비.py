
st.markdown("""
<style>
html, body, [class*="css"] {
    font-size: 17px !important;
}

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 4rem;
    max-width: 1100px;
}

/* 메인 제목 */
h1 {
    font-size: 2.5rem !important;
    font-weight: 800 !important;
}

h2 {
    font-size: 2rem !important;
    font-weight: 750 !important;
}

h3 {
    font-size: 1.55rem !important;
    font-weight: 700 !important;
}

/* 일반 설명 글씨 */
p, li, label, .stMarkdown {
    font-size: 17px !important;
    line-height: 1.7 !important;
}

/* 문제 카드 */
.question-card {
    background: white;
    border: 1px solid #dbe3ef;
    border-radius: 16px;
    padding: 24px;
    margin-top: 20px;
    margin-bottom: 14px;
}

.question-title {
    font-size: 21px !important;
    font-weight: 750;
    line-height: 1.6;
    color: #172554;
}

.small-text {
    color: #64748b;
    font-size: 15px !important;
}

/* 선택지 */
.stRadio label {
    font-size: 17px !important;
    line-height: 1.7 !important;
}

/* 버튼 */
.stButton button,
.stFormSubmitButton button {
    font-size: 18px !important;
    font-weight: 700 !important;
    min-height: 48px;
    border-radius: 10px;
}

/* 점수 및 입력 요소 */
[data-testid="stMetricValue"] {
    font-size: 2.2rem !important;
}

[data-testid="stMetricLabel"] {
    font-size: 16px !important;
}

[data-testid="stExpander"] {
    font-size: 17px !important;
}

/* 진행률 및 안내 */
.stProgress {
    margin-top: 10px;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)
