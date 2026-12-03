
import streamlit as st
import random
import time
import uuid
from streamlit_autorefresh import st_autorefresh

# ==========================================
# 1. 기본 설정
# ==========================================

st.set_page_config(
    page_title="양식조리 FINAL EXAM",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

TOTAL_QUESTIONS = 25
TOTAL_TIME = 40 * 60
TOTAL_SCORE = 100

# ==========================================
# 2. 디자인
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Noto Sans KR', sans-serif;
}

.stApp {
    background: #f5f7fb;
}

.main .block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

.exam-header {
    background: linear-gradient(135deg, #172b4d, #284d78);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.exam-header h1 {
    color: white;
    font-size: 29px;
    font-weight: 800;
}

.exam-header p {
    color: #dce7f5;
}

.stat-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #e5eaf1;
    text-align: center;
}

.stat-number {
    font-size: 27px;
    font-weight: 800;
    color: #203d62;
}

.stat-label {
    font-size: 13px;
    color: #78869a;
}

.question-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #e5eaf1;
    margin-bottom: 15px;
}

.question-title {
    font-size: 17px;
    font-weight: 700;
    line-height: 1.7;
    color: #24364b;
}

.category-tag {
    color: #35689e;
    font-size: 12px;
    font-weight: 700;
}

.result-card {
    background: white;
    border-radius: 16px;
    border: 1px solid #e5eaf1;
    padding: 25px;
    text-align: center;
}

.correct-text {
    color: #16865c;
    font-weight: 700;
}

.wrong-text {
    color: #d64b4b;
    font-weight: 700;
}

div.stButton > button {
    border-radius: 10px;
    font-weight: 700;
    min-height: 45px;
}

div[data-testid="stRadio"] {
    background: #ffffff;
    border-radius: 10px;
    padding: 10px 15px;
}

hr {
    border-color: #e5eaf1;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. 문제 은행
# ==========================================

QUESTIONS = [

    {
        "id": 1,
        "category": "소스",
        "question": "소스(Sauce)에 대한 설명으로 가장 적절한 것은?",
        "options": [
            "주요리의 맛과 색, 수분, 질감을 보완하는 것이다.",
            "음식의 수분을 완전히 제거하는 것이다.",
            "식재료의 크기를 일정하게 만드는 것이다.",
            "식품의 보존 기간만 늘리는 것이다."
        ],
        "answer": "주요리의 맛과 색, 수분, 질감을 보완하는 것이다.",
        "explanation": "소스는 음식의 맛과 색, 수분, 질감을 보완하여 요리의 완성도를 높이는 역할을 한다."
    },

    {
        "id": 2,
        "category": "소스",
        "question": "서양 요리의 기본 구성 요소로 알맞은 것은?",
        "options": [
            "주재료, 부재료, 소스",
            "주재료, 향신료, 음료",
            "육류, 곡류, 과일",
            "주재료, 물, 설탕"
        ],
        "answer": "주재료, 부재료, 소스",
        "explanation": "서양 요리의 기본 구성은 주재료와 부재료, 소스로 이루어진다."
    },

    {
        "id": 3,
        "category": "소스",
        "question": "다음 중 소스의 6가지 기본 맛에 해당하지 않는 것은?",
        "options": [
            "단맛",
            "짠맛",
            "신맛",
            "매운맛"
        ],
        "answer": "매운맛",
        "explanation": "학습 자료에서 제시한 6가지 기본 맛은 단맛, 짠맛, 신맛, 쓴맛, 감칠맛, 지방맛이다."
    },

    {
        "id": 4,
        "category": "소스",
        "question": "주식에 사용하는 소스의 단맛 범위로 알맞은 것은?",
        "options": [
            "0~10%",
            "10~15%",
            "20~30%",
            "30~40%"
        ],
        "answer": "0~10%",
        "explanation": "학습 자료에 따르면 주식에 사용하는 소스의 단맛 범위는 0~10%이다."
    },

    {
        "id": 5,
        "category": "소스",
        "question": "소스의 감칠맛은 주로 어디에서 얻을 수 있는가?",
        "options": [
            "고기와 뼈에서 추출한 육수",
            "설탕을 녹인 물",
            "밀가루와 버터",
            "생크림과 우유"
        ],
        "answer": "고기와 뼈에서 추출한 육수",
        "explanation": "고기와 뼈에서 추출한 육수에는 감칠맛을 내는 성분이 풍부하다."
    },

    {
        "id": 6,
        "category": "루",
        "question": "루(Roux)를 만드는 기본 재료의 조합은?",
        "options": [
            "밀가루와 버터",
            "설탕과 생크림",
            "달걀과 우유",
            "토마토와 올리브유"
        ],
        "answer": "밀가루와 버터",
        "explanation": "루는 밀가루와 버터를 혼합하여 가열한 것으로 소스의 농도를 조절하는 데 사용한다."
    },

    {
        "id": 7,
        "category": "루",
        "question": "밀가루와 버터를 사용하는 루의 일반적인 비율은?",
        "options": [
            "1:1",
            "1:2",
            "2:1",
            "3:1"
        ],
        "answer": "1:1",
        "explanation": "루는 일반적으로 밀가루와 버터를 1:1 비율로 사용한다."
    },

    {
        "id": 8,
        "category": "루",
        "question": "화이트 루(White Roux)의 특징으로 알맞은 것은?",
        "options": [
            "색이 나기 전까지 볶은 루이다.",
            "진한 갈색이 될 때까지 볶은 루이다.",
            "검은색에 가깝게 볶은 루이다.",
            "밀가루를 볶지 않고 사용하는 것이다."
        ],
        "answer": "색이 나기 전까지 볶은 루이다.",
        "explanation": "화이트 루는 색이 나기 전까지 볶으며, 화이트 소스 등에 사용한다."
    },

    {
        "id": 9,
        "category": "루",
        "question": "블론드 루(Blond Roux)에 대한 설명으로 알맞은 것은?",
        "options": [
            "약간의 갈색이 나타날 때까지 볶은 것이다.",
            "완전히 검은색이 될 때까지 볶은 것이다.",
            "밀가루와 버터를 차갑게 섞은 것이다.",
            "설탕을 넣어 캐러멜화한 것이다."
        ],
        "answer": "약간의 갈색이 나타날 때까지 볶은 것이다.",
        "explanation": "블론드 루는 약간의 갈색이 나타날 때까지 볶으며 크림 수프나 벨루테 등에 사용한다."
    },

    {
        "id": 10,
        "category": "루",
        "question": "브라운 루(Brown Roux)의 특징은?",
        "options": [
            "진한 갈색이 나타날 때까지 볶는다.",
            "색이 나기 전에 바로 불을 끈다.",
            "밀가루를 물에 풀어서 만든다.",
            "버터 없이 설탕으로 만든다."
        ],
        "answer": "진한 갈색이 나타날 때까지 볶는다.",
        "explanation": "브라운 루는 진한 갈색이 나타날 때까지 볶으며 스테이크 소스 등에 사용한다."
    },

    {
        "id": 11,
        "category": "루",
        "question": "대량으로 루를 만들어 보관할 때 학습 자료에서 강조한 사항은?",
        "options": [
            "버터 양을 최소화한다.",
            "설탕을 많이 넣는다.",
            "물을 최대한 많이 넣는다.",
            "반드시 냉동 상태로만 보관한다."
        ],
        "answer": "버터 양을 최소화한다.",
        "explanation": "대량으로 만들어 보관하는 경우 버터 양을 최소화하여 사용하는 내용이 학습 자료에 제시되어 있다."
    },

    {
        "id": 12,
        "category": "토마토 소스",
        "question": "토마토 소스를 만들 때 필요한 토마토의 상태로 가장 적절한 것은?",
        "options": [
            "잘 익은 토마토",
            "완전히 덜 익은 토마토",
            "상한 토마토",
            "냉동된 토마토만 사용"
        ],
        "answer": "잘 익은 토마토",
        "explanation": "토마토 소스 제조에는 충분히 익은 토마토를 사용하는 것이 적절하다."
    },

    {
        "id": 13,
        "category": "마요네즈",
        "question": "마요네즈 제조 시 달걀의 상태로 알맞은 것은?",
        "options": [
            "실온 상태",
            "얼어 있는 상태",
            "끓는 상태",
            "완전히 건조한 상태"
        ],
        "answer": "실온 상태",
        "explanation": "학습 자료에서는 달걀을 냉장고에서 꺼내 실온 상태로 사용하도록 설명하고 있다."
    },

    {
        "id": 14,
        "category": "마요네즈",
        "question": "마요네즈 제조 시 약간의 겨자를 넣는 이유로 알맞은 것은?",
        "options": [
            "유화가 쉽게 이루어지도록 돕기 위해",
            "마요네즈를 얼리기 위해",
            "수분을 완전히 제거하기 위해",
            "기름을 굳히기 위해"
        ],
        "answer": "유화가 쉽게 이루어지도록 돕기 위해",
        "explanation": "겨자는 유화가 안정적으로 이루어지도록 돕는 역할을 한다."
    },

    {
        "id": 15,
        "category": "마요네즈",
        "question": "마요네즈에 대한 설명으로 가장 적절한 것은?",
        "options": [
            "기름과 수분이 유화된 소스이다.",
            "밀가루와 버터를 볶아 만든 소스이다.",
            "토마토만 갈아서 만든 소스이다.",
            "고기 육수를 졸여 만든 소스이다."
        ],
        "answer": "기름과 수분이 유화된 소스이다.",
        "explanation": "마요네즈는 기름과 수분이 유화되어 만들어지는 대표적인 유화 소스이다."
    },

    {
        "id": 16,
        "category": "육류",
        "question": "소고기 안심의 특징으로 가장 적절한 것은?",
        "options": [
            "지방이 적고 부드럽다.",
            "지방이 매우 많고 질기다.",
            "근육이 발달하여 매우 질기다.",
            "뼈가 많아 육수 전용으로 사용한다."
        ],
        "answer": "지방이 적고 부드럽다.",
        "explanation": "안심은 지방이 적고 부드러운 부위로 스테이크 등에 사용한다."
    },

    {
        "id": 17,
        "category": "육류",
        "question": "소고기 등심의 일반적인 조리법으로 가장 적절한 것은?",
        "options": [
            "스테이크",
            "잼 만들기",
            "과일 절임",
            "젤리 만들기"
        ],
        "answer": "스테이크",
        "explanation": "등심은 스테이크에 적합한 대표적인 소고기 부위이다."
    },

    {
        "id": 18,
        "category": "육류",
        "question": "소고기 목살의 활용 예로 학습 자료에 제시된 것은?",
        "options": [
            "미트볼과 햄버거 패티",
            "마카롱과 쿠키",
            "푸딩과 젤리",
            "생크림 케이크"
        ],
        "answer": "미트볼과 햄버거 패티",
        "explanation": "학습 자료의 소고기 부위별 표에서는 목살의 활용 예로 미트볼과 햄버거 패티 등을 제시한다."
    },

    {
        "id": 19,
        "category": "육류",
        "question": "소고기 부위 중 스테이크에 주로 활용되는 부위는?",
        "options": [
            "안심",
            "우족",
            "사골",
            "도가니"
        ],
        "answer": "안심",
        "explanation": "안심은 부드러운 식감으로 스테이크에 활용되는 대표적인 부위이다."
    },

    {
        "id": 20,
        "category": "파스타",
        "question": "이탈리아 밀가루 Typo 00에 대한 설명으로 알맞은 것은?",
        "options": [
            "회분 함량이 0.5% 이하로 가장 적다.",
            "회분 함량이 10% 이상이다.",
            "밀가루가 아닌 쌀가루이다.",
            "반드시 통밀만 사용한다."
        ],
        "answer": "회분 함량이 0.5% 이하로 가장 적다.",
        "explanation": "학습 자료에서는 Typo 00을 회분 함량이 0.5% 이하로 가장 적은 밀가루로 설명한다."
    },

    {
        "id": 21,
        "category": "파스타",
        "question": "건조 파스타에 주로 사용하는 밀가루는?",
        "options": [
            "듀럼밀 세몰리나",
            "박력분",
            "옥수수 전분",
            "찹쌀가루"
        ],
        "answer": "듀럼밀 세몰리나",
        "explanation": "건조 파스타는 주로 듀럼밀 세몰리나를 이용하여 제조한다."
    },

    {
        "id": 22,
        "category": "파스타",
        "question": "생면 파스타의 특징으로 알맞은 것은?",
        "options": [
            "밀가루와 달걀 등을 사용하여 만든다.",
            "반드시 물 없이 제조한다.",
            "쌀만 사용하여 만든다.",
            "완성 후 반드시 장기간 건조한다."
        ],
        "answer": "밀가루와 달걀 등을 사용하여 만든다.",
        "explanation": "생면 파스타는 밀가루와 달걀 등을 활용하여 만드는 파스타이다."
    },

    {
        "id": 23,
        "category": "파스타",
        "question": "파스타를 삶을 때 물과 파스타의 일반적인 비율은?",
        "options": [
            "물 1L에 파스타 100g",
            "물 100mL에 파스타 1kg",
            "물 500mL에 파스타 500g",
            "물 2L에 파스타 1kg"
        ],
        "answer": "물 1L에 파스타 100g",
        "explanation": "학습 자료에 제시된 기준은 물 1L에 파스타 약 100g이다."
    },

    {
        "id": 24,
        "category": "파스타",
        "question": "파스타를 삶을 때 중간중간 저어 주는 주된 이유는?",
        "options": [
            "파스타끼리 달라붙는 것을 방지하기 위해",
            "파스타의 색을 검게 만들기 위해",
            "파스타의 크기를 줄이기 위해",
            "소스의 농도를 높이기 위해"
        ],
        "answer": "파스타끼리 달라붙는 것을 방지하기 위해",
        "explanation": "파스타를 삶는 동안 저어 주면 서로 달라붙는 것을 방지할 수 있다."
    },

    {
        "id": 25,
        "category": "파스타",
        "question": "리가토니(Rigatoni)의 특징으로 알맞은 것은?",
        "options": [
            "굵고 속이 빈 튜브 형태이며 표면에 세로 홈이 있다.",
            "얇고 긴 실 모양이다.",
            "납작하고 넓은 리본 모양이다.",
            "작고 둥근 공 모양이다."
        ],
        "answer": "굵고 속이 빈 튜브 형태이며 표면에 세로 홈이 있다.",
        "explanation": "리가토니는 굵고 속이 빈 튜브 형태이며 표면에 세로 홈이 있는 파스타이다."
    },

    {
        "id": 26,
        "category": "파스타",
        "question": "펜네(Penne)의 형태적 특징은?",
        "options": [
            "양 끝을 사선으로 자른 원통형",
            "속이 꽉 찬 둥근 공 모양",
            "납작한 리본 형태",
            "긴 실처럼 가느다란 형태"
        ],
        "answer": "양 끝을 사선으로 자른 원통형",
        "explanation": "펜네는 원통형 파스타로 양 끝이 사선으로 잘려 있는 것이 특징이다."
    },

    {
        "id": 27,
        "category": "파스타",
        "question": "파케리(Paccheri)에 대한 설명으로 알맞은 것은?",
        "options": [
            "크고 굵은 원통형 파스타이다.",
            "아주 가는 실 모양의 파스타이다.",
            "작은 별 모양의 파스타이다.",
            "얇고 넓은 리본 모양의 파스타이다."
        ],
        "answer": "크고 굵은 원통형 파스타이다.",
        "explanation": "파케리는 크고 굵은 원통형 파스타로 속을 채우거나 소스와 함께 활용한다."
    },

    {
        "id": 28,
        "category": "파스타",
        "question": "부카티니(Bucatini)의 특징으로 알맞은 것은?",
        "options": [
            "스파게티보다 굵고 가운데 구멍이 있다.",
            "납작한 사각형 형태이다.",
            "작은 조개 모양이다.",
            "속이 꽉 찬 짧은 원통형이다."
        ],
        "answer": "스파게티보다 굵고 가운데 구멍이 있다.",
        "explanation": "부카티니는 스파게티보다 굵고 가운데 구멍이 뚫려 있는 긴 원통형 파스타이다."
    },

    {
        "id": 29,
        "category": "파스타",
        "question": "파스타를 삶을 때 소금을 넣는 이유로 가장 적절한 것은?",
        "options": [
            "파스타의 풍미를 높이기 위해",
            "파스타를 갈색으로 만들기 위해",
            "파스타의 수분을 모두 제거하기 위해",
            "파스타를 부풀리지 않기 위해"
        ],
        "answer": "파스타의 풍미를 높이기 위해",
        "explanation": "삶는 물에 소금을 넣으면 파스타의 기본적인 맛과 풍미를 높이는 데 도움이 된다."
    },

    {
        "id": 30,
        "category": "파스타",
        "question": "알덴테(Al dente)에 대한 설명으로 알맞은 것은?",
        "options": [
            "면의 중심에 약간의 단단함이 남아 있는 상태",
            "면이 완전히 풀어져 흐물흐물한 상태",
            "면을 튀겨서 바삭하게 만든 상태",
            "면을 차갑게 얼린 상태"
        ],
        "answer": "면의 중심에 약간의 단단함이 남아 있는 상태",
        "explanation": "알덴테는 파스타를 삶았을 때 중심부에 약간의 씹는 식감이 남아 있는 상태이다."
    }

]


# ==========================================
# 4. 세션 상태 초기화
# ==========================================

defaults = {
    "page": "home",
    "exam_questions": [],
    "deadline": None,
    "attempt": 0,
    "exam_id": None,
    "exam_label": "정규 모의고사",
    "confirm_submit": False,
    "result": None,
    "history": [],
    "wrong_bank": [],
    "last_result": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# 5. 시험 생성
# ==========================================

def prepare_questions(pool, count, label):

    selected = random.sample(pool, min(count, len(pool)))

    prepared = []

    for q in selected:

        options = q["options"].copy()
        random.shuffle(options)

        item = q.copy()
        item["display_options"] = options
        item["display_answer"] = q["answer"]

        prepared.append(item)

    st.session_state.exam_questions = prepared
    st.session_state.deadline = time.time() + TOTAL_TIME
    st.session_state.attempt += 1
    st.session_state.exam_id = str(uuid.uuid4())
    st.session_state.exam_label = label
    st.session_state.confirm_submit = False
    st.session_state.result = None

    st.session_state.page = "exam"


def start_exam():

    prepare_questions(
        QUESTIONS,
        TOTAL_QUESTIONS,
        "정규 모의고사"
    )


# ==========================================
# 6. 채점
# ==========================================

def finish_exam():

    questions = st.session_state.exam_questions

    correct_count = 0
    details = []
    wrong_questions = []

    for q in questions:

        key = f"ans_{st.session_state.attempt}_{q['id']}"
        selected = st.session_state.get(key)

        is_correct = selected == q["answer"]

        if is_correct:
            correct_count += 1
        else:
            wrong_questions.append(q)

        details.append({
            "question": q["question"],
            "category": q["category"],
            "selected": selected,
            "answer": q["answer"],
            "correct": is_correct,
            "explanation": q["explanation"]
        })

    total = len(questions)

    score = round(
        (correct_count / total) * 100
    ) if total else 0

    result = {
        "score": score,
        "correct": correct_count,
        "total": total,
        "details": details,
        "label": st.session_state.exam_label,
        "date": time.strftime("%Y-%m-%d %H:%M"),
        "wrong_questions": wrong_questions
    }

    st.session_state.result = result
    st.session_state.last_result = result

    st.session_state.history.append({
        "date": result["date"],
        "label": result["label"],
        "score": score,
        "correct": correct_count,
        "total": total
    })

    st.session_state.wrong_bank = wrong_questions.copy()

    st.session_state.page = "result"
    st.session_state.confirm_submit = False


# ==========================================
# 7. 상단 디자인
# ==========================================

st.markdown("""
<div class="exam-header">
    <h1>🍽️ WESTERN COOKING</h1>
    <p>양식조리 기말고사 실전 모의고사</p>
    <p>실제 시험처럼 풀고, 결과를 분석하고, 부족한 부분을 복습하세요.</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 8. 메인 화면
# ==========================================

if st.session_state.page == "home":

    st.subheader("시험 준비")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">25</div>
            <div class="stat-label">출제 문항</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">40분</div>
            <div class="stat-label">제한 시간</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">100점</div>
            <div class="stat-label">총점</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.info(
        "문제은행에서 25문제를 무작위로 출제합니다. "
        "모든 문항은 4지선다 객관식이며 OX 문제는 없습니다."
    )

    st.subheader("시험 응시 전 확인")

    st.markdown("""
    1. 시험 시간은 40분입니다.
    2. 시험 중에는 정답과 해설을 확인할 수 없습니다.
    3. 제출하면 자동으로 채점됩니다.
    4. 미응답 문제가 있다면 제출 전에 확인할 수 있습니다.
    5. 시험 시간이 끝나면 자동으로 제출됩니다.
    6. 제출 후 오답과 정답 해설을 확인할 수 있습니다.
    """)

    st.divider()

    st.subheader("문제 출제 범위")

    categories = [
        "소스",
        "루",
        "토마토 소스",
        "마요네즈",
        "육류",
        "파스타"
    ]

    cols = st.columns(3)

    for i, category in enumerate(categories):
        with cols[i % 3]:
            st.markdown(
                f"""
                <div class="stat-card">
                    <b>{category}</b>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("")
    st.write("")

    if st.button(
        "시험 시작하기",
        type="primary",
        use_container_width=True
    ):
        start_exam()
        st.rerun()

    if st.session_state.history:

        st.divider()
        st.subheader("최근 시험 기록")

        for item in reversed(st.session_state.history[-5:]):

            st.write(
                f"📅 {item['date']} | "
                f"{item['label']} | "
                f"**{item['score']}점**"
            )


# ==========================================
# 9. 시험 화면
# ==========================================

elif st.session_state.page == "exam":

    # 시간 자동 갱신
    st_autorefresh(
        interval=1000,
        key="exam_timer"
    )

    remaining = max(
        0,
        int(st.session_state.deadline - time.time())
    )

    # 시간 초과
    if remaining <= 0:
        st.warning("시험 시간이 종료되어 자동 제출되었습니다.")
        finish_exam()
        st.rerun()

    minutes = remaining // 60
    seconds = remaining % 60

    questions = st.session_state.exam_questions

    st.subheader("실전 모의고사")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("전체 문항", f"{len(questions)}문항")

    with col2:
        st.metric("제한 시간", "40분")

    with col3:
        st.metric(
            "남은 시간",
            f"{minutes:02d}:{seconds:02d}"
        )

    st.progress(
        remaining / TOTAL_TIME
    )

    st.divider()

    answered = 0

    for i, q in enumerate(questions):

        key = f"ans_{st.session_state.attempt}_{q['id']}"

        st.markdown(
            f"""
            <div class="question-card">
                <div class="category-tag">
                    {q['category']} · {i+1}번 · 4점
                </div>
                <div class="question-title">
                    {i+1}. {q['question']}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        selected = st.radio(
            "정답을 선택하세요.",
            q["display_options"],
            index=None,
            key=key,
            label_visibility="collapsed"
        )

        if selected is not None:
            answered += 1

        st.write("")

    unanswered = len(questions) - answered

    st.divider()

    st.subheader("답안 제출")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("응답 완료", f"{answered}/{len(questions)}")

    with col2:
        st.metric("미응답", f"{unanswered}문항")

    if unanswered:
        st.warning(
            f"아직 {unanswered}문항을 풀지 않았습니다."
        )

    if st.button(
        "답안 제출 및 채점",
        type="primary",
        use_container_width=True
    ):

        if unanswered > 0:
            st.session_state.confirm_submit = True
            st.rerun()
        else:
            finish_exam()
            st.rerun()

    if st.session_state.confirm_submit:

        st.warning(
            f"미응답 문항이 {unanswered}개 있습니다. "
            "정말 제출하시겠습니까?"
        )

        c1, c2 = st.columns(2)

        with c1:
            if st.button(
                "미응답 포함 제출",
                type="primary",
                use_container_width=True
            ):
                finish_exam()
                st.rerun()

        with c2:
            if st.button(
                "계속 시험 보기",
                use_container_width=True
            ):
                st.session_state.confirm_submit = False
                st.rerun()


# ==========================================
# 10. 결과 화면
# ==========================================

elif st.session_state.page == "result":

    result = st.session_state.result

    if result is None:
        st.session_state.page = "home"
        st.rerun()

    score = result["score"]

    st.subheader("시험 결과")

    if score >= 90:
        st.success("훌륭합니다! 매우 좋은 결과입니다.")
    elif score >= 80:
        st.success("좋은 결과입니다! 조금만 더 복습해 보세요.")
    elif score >= 60:
        st.info("기본 개념을 다시 확인하면 더 좋아질 수 있습니다.")
    else:
        st.warning("틀린 문제를 중심으로 차근차근 복습해 봅시다.")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="stat-label">최종 점수</div>
                <div class="stat-number">{score}점</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with c2:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="stat-label">정답</div>
                <div class="stat-number">{result['correct']}개</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with c3:
        wrong_count = result["total"] - result["correct"]

        st.markdown(
            f"""
            <div class="result-card">
                <div class="stat-label">오답</div>
                <div class="stat-number">{wrong_count}개</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    st.subheader("단원별 성적 분석")

    category_stats = {}

    for item in result["details"]:

        cat = item["category"]

        if cat not in category_stats:
            category_stats[cat] = {
                "correct": 0,
                "total": 0
            }

        category_stats[cat]["total"] += 1

        if item["correct"]:
            category_stats[cat]["correct"] += 1

    for category, stats in category_stats.items():

        rate = round(
            stats["correct"] / stats["total"] * 100
        )

        st.write(
            f"**{category}** "
            f"({stats['correct']}/{stats['total']})"
        )

        st.progress(rate / 100)

    st.divider()

    st.subheader("문제별 정답 및 해설")

    filter_type = st.radio(
        "문제 보기",
        ["전체 문제", "틀린 문제", "맞힌 문제"],
        horizontal=True
    )

    for i, item in enumerate(result["details"]):

        if filter_type == "틀린 문제" and item["correct"]:
            continue

        if filter_type == "맞힌 문제" and not item["correct"]:
            continue

        with st.expander(
            f"{i+1}번 · {item['category']} · "
            f"{'정답' if item['correct'] else '오답'}"
        ):

            if item["correct"]:
                st.markdown(
                    '<p class="correct-text">정답입니다.</p>',
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    '<p class="wrong-text">틀렸습니다.</p>',
                    unsafe_allow_html=True
                )

            st.write(f"**문제:** {item['question']}")

            st.write(
                f"내가 선택한 답: {item['selected'] or '미응답'}"
            )

            st.write(
                f"정답: {item['answer']}"
            )

            st.info(
                f"해설: {item['explanation']}"
            )

    st.divider()

    st.subheader("다음 학습")

    c1, c2 = st.columns(2)

    with c1:

        if st.button(
            "오답만 다시 풀기",
            use_container_width=True,
            disabled=len(result["wrong_questions"]) == 0
        ):

            prepare_questions(
                result["wrong_questions"],
                len(result["wrong_questions"]),
                "오답 재시험"
            )

            st.rerun()

    with c2:

        if st.button(
            "새로운 모의고사",
            type="primary",
            use_container_width=True
        ):

            start_exam()
            st.rerun()

    if st.button(
        "처음 화면으로 돌아가기",
        use_container_width=True
    ):

        st.session_state.page = "home"
        st.rerun()


# ==========================================
# 11. 사이드바
# ==========================================

with st.sidebar:

    st.title("🍽️ 양식조리")

    st.caption("FINAL EXAM")

    st.divider()

    st.write("**시험 기록**")

    st.write(
        f"총 응시 횟수: {len(st.session_state.history)}회"
    )

    if st.session_state.history:

        scores = [
            x["score"]
            for x in st.session_state.history
        ]

        st.metric(
            "평균 점수",
            f"{sum(scores) / len(scores):.1f}점"
        )

        st.metric(
            "최고 점수",
            f"{max(scores)}점"
        )

    st.divider()

    st.caption(
        "양식조리 기말고사 대비용 학습 프로그램"
    )

    st.caption(
        "문제은행은 학습 자료를 바탕으로 구성되었습니다."
    )
