
import streamlit as st
import random
import time
from collections import defaultdict

# ==========================================
# 1. 기본 설정
# ==========================================

st.set_page_config(
    page_title="양식조리 실전 모의고사",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stApp {
        background-color: #F5F7FA;
    }

    .main-title {
        font-size: 34px;
        font-weight: 800;
        color: #20334D;
        margin-bottom: 5px;
    }

    .sub-title {
        color: #64748B;
        font-size: 15px;
    }

    .info-card {
        background: white;
        padding: 20px;
        border-radius: 14px;
        border: 1px solid #E2E8F0;
        margin-bottom: 12px;
    }

    .question-card {
        background: white;
        padding: 22px;
        border-radius: 14px;
        border: 1px solid #E2E8F0;
        margin-bottom: 15px;
    }

    .question-number {
        color: #2563EB;
        font-weight: 800;
        font-size: 14px;
    }

    .question-text {
        color: #1E293B;
        font-size: 18px;
        font-weight: 700;
        line-height: 1.6;
    }

    .result-card {
        background: white;
        border-radius: 14px;
        padding: 22px;
        border: 1px solid #E2E8F0;
    }

    div.stButton > button {
        border-radius: 9px;
        font-weight: 700;
        min-height: 43px;
    }

    [data-testid="stMetric"] {
        background: white;
        padding: 15px;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# 2. 문제 은행
# ==========================================

QUESTIONS = [

    # -------------------------
    # 소스
    # -------------------------

    {
        "category": "소스",
        "difficulty": "중",
        "question": "서양요리에서 소스의 가장 기본적인 역할로 가장 적절한 것은?",
        "options": [
            "주재료의 수분을 완전히 제거하는 것",
            "요리의 맛과 색, 수분, 질감을 보완하는 것",
            "식재료의 크기를 일정하게 만드는 것",
            "음식의 조리 시간을 반드시 단축하는 것",
            "주재료의 영양소를 완전히 보존하는 것"
        ],
        "answer": 1,
        "explanation": "소스는 음식의 맛과 냄새, 수분, 질감 등을 보완하여 요리의 완성도를 높이는 역할을 한다."
    },

    {
        "category": "소스",
        "difficulty": "상",
        "question": "다음 중 소스의 6가지 기본 맛에 해당하지 않는 것은?",
        "options": [
            "단맛",
            "짠맛",
            "신맛",
            "쓴맛",
            "매운맛"
        ],
        "answer": 4,
        "explanation": "학습 자료에서 제시한 소스의 6가지 기본 맛은 단맛, 짠맛, 신맛, 쓴맛, 감칠맛, 지방맛이다."
    },

    {
        "category": "소스",
        "difficulty": "상",
        "question": "루(Roux)를 만들 때 일반적으로 사용하는 밀가루와 버터의 비율은?",
        "options": [
            "밀가루 2 : 버터 1",
            "밀가루 1 : 버터 2",
            "밀가루 1 : 버터 1",
            "밀가루 3 : 버터 1",
            "밀가루 1 : 버터 3"
        ],
        "answer": 2,
        "explanation": "루는 일반적으로 밀가루와 버터를 1:1 중량 비율로 혼합하여 만든다."
    },

    {
        "category": "소스",
        "difficulty": "상",
        "question": "화이트 루(White Roux)에 대한 설명으로 옳은 것은?",
        "options": [
            "갈색이 진하게 날 때까지 볶는다.",
            "색이 나기 직전까지 볶아 사용한다.",
            "토마토 페이스트를 넣어 만든다.",
            "갈색 스테이크 소스에 주로 사용한다.",
            "버터 없이 밀가루만 볶아 만든다."
        ],
        "answer": 1,
        "explanation": "화이트 루는 색이 나기 직전까지 볶은 것으로, 화이트 계열 소스 등에 사용한다."
    },

    {
        "category": "소스",
        "difficulty": "중",
        "question": "브라운 루의 특징으로 가장 적절한 것은?",
        "options": [
            "밀가루를 볶지 않고 사용한다.",
            "색이 전혀 나지 않도록 만든다.",
            "약간의 갈색이 될 때까지 볶는다.",
            "버터 대신 올리브유만 사용한다.",
            "생크림을 넣어 완성한다."
        ],
        "answer": 2,
        "explanation": "브라운 루는 밀가루와 버터를 볶아 진한 갈색을 낸 루이며 갈색 소스 등에 사용한다."
    },

    {
        "category": "소스",
        "difficulty": "상",
        "question": "대량으로 루를 만들어 보관하고 사용하는 경우 버터의 양을 최소화하는 이유로 가장 적절한 것은?",
        "options": [
            "밀가루의 색을 완전히 제거하기 위해",
            "지방의 양을 줄여 보관과 사용을 용이하게 하기 위해",
            "소스의 산도를 높이기 위해",
            "루의 수분 함량을 증가시키기 위해",
            "밀가루의 단백질을 제거하기 위해"
        ],
        "answer": 1,
        "explanation": "학습 자료에서는 대량으로 만들어 사용하는 경우 버터 양을 최소화하여 밀가루 4kg당 1kg 정도의 버터를 넣는다고 설명한다."
    },

    {
        "category": "소스",
        "difficulty": "상",
        "question": "다음 중 토마토 페이스트에 대한 설명으로 가장 적절한 것은?",
        "options": [
            "토마토를 물에 담가 만든 액체이다.",
            "토마토를 익히지 않고 잘게 자른 것이다.",
            "토마토를 농축하여 진한 형태로 만든 것이다.",
            "토마토에 생크림을 섞은 것이다.",
            "토마토를 냉동하여 만든 것이다."
        ],
        "answer": 2,
        "explanation": "토마토 페이스트는 토마토를 농축한 제품으로 토마토의 진한 맛과 색을 낼 때 사용한다."
    },

    {
        "category": "소스",
        "difficulty": "중",
        "question": "마요네즈를 만들 때 달걀노른자의 가장 중요한 역할은?",
        "options": [
            "소스의 갈색을 만드는 역할",
            "유화 작용을 돕는 역할",
            "소스의 수분을 완전히 제거하는 역할",
            "단맛을 증가시키는 역할",
            "소스의 온도를 낮추는 역할"
        ],
        "answer": 1,
        "explanation": "달걀노른자는 유화 작용을 도와 기름과 수분이 분리되지 않도록 한다."
    },

    {
        "category": "소스",
        "difficulty": "상",
        "question": "홀랜다이즈 소스에 대한 설명으로 옳은 것은?",
        "options": [
            "토마토를 기본으로 만든 냉소스이다.",
            "밀가루와 우유를 이용해 만드는 소스이다.",
            "버터와 달걀노른자를 이용하는 대표적인 버터 소스이다.",
            "브라운 루를 기본으로 만드는 소스이다.",
            "마요네즈와 같은 차가운 유화 소스이다."
        ],
        "answer": 2,
        "explanation": "홀랜다이즈 소스는 녹인 버터와 달걀노른자를 이용하여 만드는 대표적인 버터 소스이다."
    },

    {
        "category": "소스",
        "difficulty": "상",
        "question": "마요네즈 제조 시 기름을 한꺼번에 많이 넣으면 발생하기 쉬운 문제는?",
        "options": [
            "소스가 지나치게 단단해진다.",
            "기름과 수분이 분리되어 유화가 깨질 수 있다.",
            "소스의 색이 갈색으로 변한다.",
            "소스의 산도가 완전히 사라진다.",
            "달걀노른자가 단단하게 응고된다."
        ],
        "answer": 1,
        "explanation": "기름을 조금씩 넣으면서 저어야 안정적인 유화 상태를 유지할 수 있다."
    },

    # -------------------------
    # 마리네이드 / 미르포아
    # -------------------------

    {
        "category": "마리네이드",
        "difficulty": "중",
        "question": "미르포아(Mirepoix)의 기본 구성으로 옳은 것은?",
        "options": [
            "양파, 당근, 셀러리",
            "양파, 마늘, 감자",
            "당근, 감자, 양배추",
            "양파, 토마토, 파프리카",
            "셀러리, 브로콜리, 양파"
        ],
        "answer": 0,
        "explanation": "미르포아는 양파, 당근, 셀러리를 혼합하여 소스와 요리의 풍미를 더하는 재료이다."
    },

    {
        "category": "마리네이드",
        "difficulty": "상",
        "question": "학습 자료에서 제시한 미르포아의 기본 배합 비율은?",
        "options": [
            "양파 1 : 당근 2 : 셀러리 1",
            "양파 2 : 당근 1 : 셀러리 1",
            "양파 1 : 당근 1 : 셀러리 2",
            "양파 2 : 당근 2 : 셀러리 1",
            "양파 3 : 당근 1 : 셀러리 2"
        ],
        "answer": 1,
        "explanation": "미르포아의 기본 비율은 양파 2, 당근 1, 셀러리 1이다."
    },

    {
        "category": "마리네이드",
        "difficulty": "중",
        "question": "마리네이드의 주요 목적으로 가장 적절한 것은?",
        "options": [
            "식재료의 수분을 완전히 제거하는 것",
            "식재료의 풍미를 더하고 육질을 부드럽게 하는 것",
            "식재료의 크기를 증가시키는 것",
            "모든 식재료의 색을 갈색으로 만드는 것",
            "조리 과정에서 지방을 완전히 제거하는 것"
        ],
        "answer": 1,
        "explanation": "마리네이드는 식재료에 양념과 향을 더하고 육질을 부드럽게 하는 데 사용한다."
    },

    {
        "category": "마리네이드",
        "difficulty": "상",
        "question": "마리네이드 드라이 방식에 대한 설명으로 옳은 것은?",
        "options": [
            "식재료를 액체에 완전히 담근다.",
            "마리네이드 액체를 사용하지 않고 향신료와 재료를 이용한다.",
            "반드시 생크림을 사용한다.",
            "식재료를 끓는 물에 담근다.",
            "기름만을 이용하여 식재료를 튀긴다."
        ],
        "answer": 1,
        "explanation": "드라이 방식은 액체에 담그지 않고 향신료 등의 재료를 이용하는 방법이다."
    },

    {
        "category": "마리네이드",
        "difficulty": "상",
        "question": "마리네이드 습식 방법의 특징으로 옳은 것은?",
        "options": [
            "액체를 이용하여 식재료를 재운다.",
            "건조한 향신료만 사용한다.",
            "식재료를 반드시 튀겨야 한다.",
            "식재료를 물에 담그지 않는다.",
            "소금만으로 식재료를 코팅한다."
        ],
        "answer": 0,
        "explanation": "습식 마리네이드는 액체 형태의 재료를 이용하여 식재료를 재우는 방법이다."
    },

    # -------------------------
    # 육류
    # -------------------------

    {
        "category": "육류",
        "difficulty": "상",
        "question": "소고기 부위 중 안심의 특징으로 옳은 것은?",
        "options": [
            "지방이 많고 결합조직이 강하다.",
            "근육이 질기고 운동량이 많다.",
            "지방이 적고 부드러운 육질을 가지고 있다.",
            "콜라겐이 매우 많아 장시간 조리가 필수이다.",
            "뼈가 많이 포함된 부위이다."
        ],
        "answer": 2,
        "explanation": "안심은 지방이 적고 부드러운 부위로 스테이크 등에 사용한다."
    },

    {
        "category": "육류",
        "difficulty": "상",
        "question": "다음 중 스테이크용으로 주로 사용되는 부위의 특징을 가장 잘 설명한 것은?",
        "options": [
            "지방이 전혀 없고 질긴 결합조직이 많다.",
            "적당한 지방과 근육의 특성으로 맛과 식감이 좋다.",
            "뼈와 힘줄만으로 구성되어 있다.",
            "수분이 거의 없어서 반드시 삶아야 한다.",
            "콜라겐만으로 구성되어 있다."
        ],
        "answer": 1,
        "explanation": "스테이크는 부위에 따라 다르지만 적당한 지방과 근육의 특성이 맛과 식감에 영향을 준다."
    },

    {
        "category": "육류",
        "difficulty": "중",
        "question": "육류의 마블링이란 무엇인가?",
        "options": [
            "고기의 표면에 붙은 소금",
            "근육 사이에 분포한 지방",
            "고기 내부의 뼈 조직",
            "고기의 수분 함량",
            "근육을 둘러싼 껍질"
        ],
        "answer": 1,
        "explanation": "마블링은 근육 사이에 분포하는 지방을 의미한다."
    },

    {
        "category": "육류",
        "difficulty": "상",
        "question": "육류의 결합조직이 많은 부위를 조리할 때 일반적으로 적합한 방법은?",
        "options": [
            "짧은 시간 동안 강한 열로만 조리한다.",
            "장시간 가열하여 조직을 부드럽게 한다.",
            "조리하지 않고 바로 제공한다.",
            "냉동 상태에서만 조리한다.",
            "항상 센 불로 표면만 익힌다."
        ],
        "answer": 1,
        "explanation": "결합조직이 많은 부위는 장시간 가열하는 조리법을 활용하여 조직을 부드럽게 할 수 있다."
    },

    {
        "category": "육류",
        "difficulty": "중",
        "question": "소고기 부위 중 양지의 특징으로 옳은 것은?",
        "options": [
            "섬유가 적고 매우 부드럽다.",
            "지방과 결합조직이 적어 주로 스테이크에 사용한다.",
            "섬유가 섞여 있으며 미트볼이나 브레이징 등에 활용할 수 있다.",
            "지방이 전혀 없어 튀김에만 사용한다.",
            "뼈가 대부분을 차지한다."
        ],
        "answer": 2,
        "explanation": "학습 자료에서는 양지를 섬유가 섞인 부위로 설명하며 미트볼, 햄버거 패티, 브레이징 등에 활용한다고 제시한다."
    },

    {
        "category": "육류",
        "difficulty": "상",
        "question": "다음 중 갈비 부위에 대한 설명으로 가장 적절한 것은?",
        "options": [
            "근육 내 지방이 소량 분포하며 스테이크에 적합하다.",
            "지방이 적고 섬유질이 전혀 없다.",
            "마블링이 좋으며 약간 질긴 특징이 있다.",
            "지방이 없어 미트볼에만 사용한다.",
            "주로 생으로 먹는 부위이다."
        ],
        "answer": 2,
        "explanation": "학습 자료의 갈비는 마블링이 좋으며 약간 질긴 특징을 가진 부위로 설명되어 있다."
    },

    # -------------------------
    # 파스타
    # -------------------------

    {
        "category": "파스타",
        "difficulty": "중",
        "question": "이탈리아 밀가루 Typo 00의 특징으로 옳은 것은?",
        "options": [
            "회분 함량이 가장 높다.",
            "회분 함량이 0.5% 이하로 낮은 편이다.",
            "반드시 통밀로만 제조한다.",
            "단백질 함량이 가장 높다.",
            "파스타 제조에는 사용할 수 없다."
        ],
        "answer": 1,
        "explanation": "학습 자료에서는 Typo 00을 회분 함량이 0.5% 이하로 가장 적은 밀가루로 설명한다."
    },

    {
        "category": "파스타",
        "difficulty": "상",
        "question": "Typo 00 밀가루의 특징에 대한 설명으로 옳은 것은?",
        "options": [
            "껍질 부분을 많이 포함한다.",
            "회분 함량이 높고 색이 진하다.",
            "회분 함량이 낮고 부드러운 조직을 가진다.",
            "밀가루가 아닌 전분으로 만든다.",
            "반드시 빵 제조에만 사용한다."
        ],
        "answer": 2,
        "explanation": "Typo 00은 회분 함량이 낮고 부드러운 조직을 가진 밀가루이다."
    },

    {
        "category": "파스타",
        "difficulty": "중",
        "question": "건조 파스타의 일반적인 특징으로 옳은 것은?",
        "options": [
            "수분 함량이 높아 보관 기간이 짧다.",
            "밀가루와 물 등을 이용해 반죽하고 건조한다.",
            "반드시 달걀만을 이용한다.",
            "냉동 보관만 가능하다.",
            "삶지 않고 바로 제공한다."
        ],
        "answer": 1,
        "explanation": "건조 파스타는 반죽을 성형한 후 건조하여 보관성과 활용도를 높인다."
    },

    {
        "category": "파스타",
        "difficulty": "상",
        "question": "생면 파스타에 대한 설명으로 가장 적절한 것은?",
        "options": [
            "수분이 거의 없는 형태이다.",
            "건조 파스타보다 수분 함량이 높다.",
            "반드시 튀겨서 만든다.",
            "밀가루를 전혀 사용하지 않는다.",
            "삶는 과정이 필요하지 않다."
        ],
        "answer": 1,
        "explanation": "생면 파스타는 건조 파스타보다 수분 함량이 높고 부드러운 특징을 가진다."
    },

    {
        "category": "파스타",
        "difficulty": "상",
        "question": "파스타를 삶을 때 일반적으로 필요한 물의 양으로 학습 자료에서 제시한 것은?",
        "options": [
            "100g당 물 100mL",
            "100g당 물 300mL",
            "100g당 물 500mL",
            "100g당 물 1L",
            "100g당 물 3L"
        ],
        "answer": 3,
        "explanation": "학습 자료에서는 파스타 100g당 물 1L 정도를 사용한다고 설명한다."
    },

    {
        "category": "파스타",
        "difficulty": "상",
        "question": "파스타를 삶는 과정에서 소금을 넣는 주된 이유는?",
        "options": [
            "파스타의 색을 갈색으로 만들기 위해",
            "파스타에 간을 더하고 풍미를 살리기 위해",
            "파스타의 크기를 증가시키기 위해",
            "면의 수분을 완전히 제거하기 위해",
            "파스타를 튀김 상태로 만들기 위해"
        ],
        "answer": 1,
        "explanation": "소금은 파스타 자체에 간을 더하여 풍미를 살리는 데 사용한다."
    },

    {
        "category": "파스타",
        "difficulty": "상",
        "question": "파스타를 삶을 때 면수를 사용하는 이유로 가장 적절한 것은?",
        "options": [
            "소스의 농도를 조절하고 면과 소스가 잘 어우러지도록 하기 위해",
            "소스의 색을 무조건 하얗게 만들기 위해",
            "파스타의 지방을 완전히 제거하기 위해",
            "면을 다시 건조하기 위해",
            "소스의 온도를 낮추기 위해"
        ],
        "answer": 0,
        "explanation": "면수는 전분을 포함하고 있어 소스의 농도와 유화에 도움을 줄 수 있다."
    },

    {
        "category": "파스타",
        "difficulty": "상",
        "question": "스파게티와 같이 길고 가는 면에 어울리는 소스의 특징은?",
        "options": [
            "재료가 매우 크고 무거운 소스",
            "면에 잘 묻고 가벼운 소스",
            "고기 덩어리만 들어간 소스",
            "수분이 전혀 없는 소스",
            "굳은 버터만으로 만든 소스"
        ],
        "answer": 1,
        "explanation": "길고 가는 면은 가볍고 면에 잘 묻는 소스와 어울린다."
    },

    {
        "category": "파스타",
        "difficulty": "상",
        "question": "펜네와 같은 짧은 관 모양 파스타에 적합한 소스의 특징은?",
        "options": [
            "면에 소스가 잘 묻고 재료가 들어갈 수 있는 소스",
            "반드시 물처럼 묽은 소스",
            "소스 없이 소금만 사용하는 조리",
            "기름만으로 만든 소스",
            "면과 분리되어야 하는 소스"
        ],
        "answer": 0,
        "explanation": "펜네와 같은 관 모양 파스타는 소스가 면 안쪽과 표면에 잘 어우러지는 소스와 적합하다."
    },

    {
        "category": "파스타",
        "difficulty": "중",
        "question": "리카토니(Rigatoni)의 특징으로 옳은 것은?",
        "options": [
            "얇고 긴 실 모양의 파스타",
            "넓고 속이 빈 관 모양의 파스타",
            "작은 쌀알 모양의 파스타",
            "얇은 판 모양의 파스타",
            "속을 채운 원형 파스타"
        ],
        "answer": 1,
        "explanation": "리카토니는 굵고 속이 빈 관 모양의 파스타이다."
    },

    {
        "category": "파스타",
        "difficulty": "중",
        "question": "파케리(Paccheri)에 대한 설명으로 옳은 것은?",
        "options": [
            "크고 굵은 원통형 파스타이다.",
            "매우 가는 실 모양의 파스타이다.",
            "작은 나비 모양의 파스타이다.",
            "얇고 넓은 판 형태의 파스타이다.",
            "쌀알처럼 작은 파스타이다."
        ],
        "answer": 0,
        "explanation": "파케리는 크고 굵은 원통형 파스타로, 속을 채우거나 소스와 함께 활용할 수 있다."
    },

    {
        "category": "파스타",
        "difficulty": "상",
        "question": "다음 중 파스타의 조리 상태인 알 덴테(Al Dente)에 대한 설명으로 옳은 것은?",
        "options": [
            "면이 완전히 풀어져 형태가 사라진 상태",
            "면의 중심에 약간의 단단함이 남아 있는 상태",
            "면을 삶지 않은 생면 상태",
            "면을 바삭하게 튀긴 상태",
            "면을 찬물에만 불린 상태"
        ],
        "answer": 1,
        "explanation": "알 덴테는 면의 중심에 약간의 단단함이 남아 있는 상태를 말한다."
    },

    # -------------------------
    # 조리 용어 / 기타
    # -------------------------

    {
        "category": "조리 용어",
        "difficulty": "중",
        "question": "부케가르니(Bouquet Garni)의 주요 목적은?",
        "options": [
            "음식의 색을 진하게 만드는 것",
            "육수와 소스에 향을 더하는 것",
            "재료의 수분을 제거하는 것",
            "고기의 지방을 분리하는 것",
            "음식의 단맛을 증가시키는 것"
        ],
        "answer": 1,
        "explanation": "부케가르니는 허브 등을 묶어 육수와 소스에 향을 더하기 위해 사용하는 것이다."
    },

    {
        "category": "조리 용어",
        "difficulty": "상",
        "question": "부케가르니에 대한 설명으로 가장 적절한 것은?",
        "options": [
            "조리 후에도 재료를 모두 잘게 다져 제공한다.",
            "허브 등을 묶어 조리 중 향을 우려낸 후 제거할 수 있다.",
            "육류를 튀기기 위한 반죽이다.",
            "토마토를 농축한 소스이다.",
            "밀가루와 버터를 볶은 것이다."
        ],
        "answer": 1,
        "explanation": "부케가르니는 허브 등을 묶어 조리 중 향을 우려낸 뒤 제거하기 편리하도록 만든다."
    },

    {
        "category": "조리 용어",
        "difficulty": "중",
        "question": "파스타를 조리할 때 알 덴테 상태를 유지하는 것이 중요한 이유는?",
        "options": [
            "면의 형태와 씹는 식감을 유지하기 위해",
            "면을 완전히 녹이기 위해",
            "면의 수분을 모두 제거하기 위해",
            "면을 튀김처럼 만들기 위해",
            "소스의 색을 바꾸기 위해"
        ],
        "answer": 0,
        "explanation": "알 덴테는 면의 형태와 적당한 탄력 및 식감을 유지하는 조리 상태이다."
    },

    {
        "category": "조리 용어",
        "difficulty": "상",
        "question": "다음 중 미트볼과 햄버거 패티에 활용되는 소고기 부위로 학습 자료에 제시된 것은?",
        "options": [
            "안심",
            "등심",
            "양지",
            "우둔",
            "갈비"
        ],
        "answer": 2,
        "explanation": "학습 자료의 소고기 부위별 활용 표에서 양지는 미트볼과 햄버거 패티 등에 활용되는 것으로 제시되어 있다."
    },

    {
        "category": "조리 용어",
        "difficulty": "상",
        "question": "다음 중 토마토 소스를 만들 때 사용하는 토마토 가공 형태에 대한 설명으로 옳은 것은?",
        "options": [
            "토마토 페이스트는 농축된 형태이다.",
            "토마토 퓌레는 반드시 생크림을 넣은 것이다.",
            "토마토 펄프는 토마토를 완전히 건조한 것이다.",
            "토마토 쿨리는 고기를 갈아서 만든 것이다.",
            "모든 토마토 가공품은 농도와 형태가 같다."
        ],
        "answer": 0,
        "explanation": "토마토 페이스트는 토마토를 농축한 형태이다. 토마토 가공품은 형태와 농도가 서로 다르다."
    }

]


# ==========================================
# 3. 세션 상태 초기화
# ==========================================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "exam" not in st.session_state:
    st.session_state.exam = []

if "answers" not in st.session_state:
    st.session_state.answers = {}

if "results" not in st.session_state:
    st.session_state.results = []

if "wrong_questions" not in st.session_state:
    st.session_state.wrong_questions = []

if "exam_start" not in st.session_state:
    st.session_state.exam_start = None

if "exam_mode" not in st.session_state:
    st.session_state.exam_mode = "normal"

if "history" not in st.session_state:
    st.session_state.history = []


# ==========================================
# 4. 시험 생성
# ==========================================

def make_exam(mode="normal"):

    bank = QUESTIONS.copy()

    if mode == "wrong":
        wrong_ids = [
            item["question"]
            for item in st.session_state.wrong_questions
        ]

        bank = [
            q for q in bank
            if q["question"] in wrong_ids
        ]

    if not bank:
        return []

    count = min(25, len(bank))

    selected = random.sample(bank, count)

    exam = []

    for q in selected:

        options = list(enumerate(q["options"]))
        random.shuffle(options)

        new_options = [x[1] for x in options]

        new_answer = next(
            i for i, x in enumerate(options)
            if x[0] == q["answer"]
        )

        exam.append({
            "category": q["category"],
            "difficulty": q["difficulty"],
            "question": q["question"],
            "options": new_options,
            "answer": new_answer,
            "explanation": q["explanation"]
        })

    return exam


def start_exam(mode="normal"):

    exam = make_exam(mode)

    if not exam:
        st.warning("다시 풀 수 있는 오답 문제가 없습니다.")
        return

    st.session_state.exam = exam
    st.session_state.answers = {}
    st.session_state.results = []
    st.session_state.exam_start = time.time()
    st.session_state.exam_mode = mode
    st.session_state.page = "exam"

    st.rerun()


# ==========================================
# 5. 채점
# ==========================================

def submit_exam():

    exam = st.session_state.exam
    answers = st.session_state.answers

    results = []

    correct_count = 0

    for i, q in enumerate(exam):

        user_answer = answers.get(i)

        correct = (
            user_answer is not None
            and user_answer == q["answer"]
        )

        if correct:
            correct_count += 1

        results.append({
            **q,
            "user_answer": user_answer,
            "correct": correct
        })

    total = len(exam)
    score = round(correct_count / total * 100)

    st.session_state.results = results

    # 오답 누적
    previous = {
        item["question"]: item
        for item in st.session_state.wrong_questions
    }

    for item in results:

        if not item["correct"]:
            previous[item["question"]] = {
                "question": item["question"],
                "category": item["category"],
                "options": item["options"],
                "answer": item["answer"],
                "explanation": item["explanation"]
            }

        elif item["question"] in previous:
            del previous[item["question"]]

    st.session_state.wrong_questions = list(previous.values())

    st.session_state.history.append({
        "score": score,
        "correct": correct_count,
        "total": total,
        "date": time.strftime("%Y-%m-%d %H:%M")
    })

    st.session_state.page = "result"

    st.rerun()


# ==========================================
# 6. 사이드바
# ==========================================

with st.sidebar:

    st.markdown("## 🍳 양식조리 실전 대비")

    st.caption("FINAL EXAM PRACTICE")

    st.divider()

    if st.button("🏠 메인 화면", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

    if st.button("📝 모의고사", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

    if st.button("📖 오답노트", use_container_width=True):
        st.session_state.page = "wrong"
        st.rerun()

    if st.button("📊 학습 분석", use_container_width=True):
        st.session_state.page = "analysis"
        st.rerun()

    st.divider()

    st.markdown("### 시험 정보")

    st.write(f"전체 문제: {len(QUESTIONS)}개")
    st.write("실전 출제: 최대 25문항")
    st.write("선택 방식: 5지선다")
    st.write("OX 문제: 없음")

    st.divider()

    st.caption("양식조리 기말고사 대비 학습 프로그램")


# ==========================================
# 7. 메인 화면
# ==========================================

if st.session_state.page == "home":

    st.markdown(
        '<div class="main-title">🍳 양식조리 실전 모의고사</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">기말고사 대비 · 실전형 5지선다 학습 시스템</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("문제 은행", f"{len(QUESTIONS)}문항")

    with col2:
        st.metric("시험 문항", "25문항")

    with col3:
        st.metric("총점", "100점")

    st.write("")

    st.markdown("### 📋 시험 안내")

    st.markdown("""
    <div class="info-card">
    <b>시험 진행 방법</b><br><br>
    ① 25문항이 무작위로 출제됩니다.<br>
    ② 모든 문제는 5지선다형입니다.<br>
    ③ 문제와 선택지의 순서는 매 시험마다 바뀝니다.<br>
    ④ 모든 답안을 선택한 뒤 제출합니다.<br>
    ⑤ 제출 후 정답과 해설을 확인할 수 있습니다.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📚 출제 분야")

    categories = defaultdict(int)

    for q in QUESTIONS:
        categories[q["category"]] += 1

    cols = st.columns(3)

    for i, (category, count) in enumerate(categories.items()):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="info-card">
                <b>{category}</b><br>
                <span style="color:#64748B">{count}문항</span>
            </div>
            """, unsafe_allow_html=True)

    st.write("")

    st.markdown("### 🎯 시험 시작")

    st.info("권장 풀이 시간은 40분입니다. 실제 자동 시간 제한은 적용하지 않습니다.")

    if st.button(
        "🚀 실전 모의고사 시작하기",
        type="primary",
        use_container_width=True
    ):
        start_exam("normal")

    if st.button(
        "🔁 틀린 문제만 다시 풀기",
        use_container_width=True
    ):
        if st.session_state.wrong_questions:
            start_exam("wrong")
        else:
            st.warning("현재 오답노트가 비어 있습니다.")


# ==========================================
# 8. 시험 화면
# ==========================================

elif st.session_state.page == "exam":

    exam = st.session_state.exam

    st.title("📝 양식조리 실전 시험")

    st.caption("정답은 시험을 제출한 후 확인할 수 있습니다.")

    answered = len(st.session_state.answers)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("전체 문항", len(exam))

    with col2:
        st.metric("응답 완료", f"{answered}/{len(exam)}")

    with col3:
        st.metric("남은 문항", len(exam) - answered)

    st.progress(answered / len(exam))

    st.divider()

    st.markdown("### 문제 풀기")

    for i, q in enumerate(exam):

        with st.container(border=True):

            st.markdown(
                f"**문제 {i+1} / {len(exam)}**"
            )

            col1, col2 = st.columns([3, 1])

            with col1:
                st.caption(q["category"])

            with col2:
                st.caption(f"난이도: {q['difficulty']}")

            st.markdown(f"#### {q['question']}")

            selected = st.radio(
                "정답을 선택하세요.",
                options=list(range(5)),
                format_func=lambda x: (
                    f"{['①','②','③','④','⑤'][x]}  "
                    f"{q['options'][x]}"
                ),
                index=st.session_state.answers.get(i),
                key=f"answer_{i}",
                label_visibility="collapsed"
            )

            if selected is not None:
                st.session_state.answers[i] = selected

    st.divider()

    st.markdown("### 답안 제출")

    answered = len(st.session_state.answers)

    st.write(
        f"현재 {answered}개 문항을 선택했습니다."
    )

    if answered < len(exam):
        st.warning(
            f"{len(exam) - answered}개 문항이 아직 선택되지 않았습니다."
        )

    if st.button(
        "📨 시험 제출 및 채점하기",
        type="primary",
        use_container_width=True
    ):

        if answered != len(exam):
            st.error("모든 문제의 답을 선택한 후 제출해 주세요.")

        else:
            submit_exam()


# ==========================================
# 9. 시험 결과
# ==========================================

elif st.session_state.page == "result":

    results = st.session_state.results

    if not results:
        st.warning("시험 결과가 없습니다.")
        st.stop()

    correct_count = sum(
        1 for q in results if q["correct"]
    )

    total = len(results)

    score = round(correct_count / total * 100)

    wrong_count = total - correct_count

    st.title("📊 시험 결과")

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("최종 점수", f"{score}점")

    with col2:
        st.metric("정답", f"{correct_count}문항")

    with col3:
        st.metric("오답", f"{wrong_count}문항")

    if score >= 60:
        st.success("연습 시험 기준 60점 이상입니다!")
    else:
        st.warning("연습 시험 기준 60점 미만입니다. 오답을 복습해 보세요.")

    st.progress(score / 100)

    st.divider()

    st.markdown("### 📚 분야별 성적")

    category_stats = defaultdict(
        lambda: {"correct": 0, "total": 0}
    )

    for q in results:

        category_stats[q["category"]]["total"] += 1

        if q["correct"]:
            category_stats[q["category"]]["correct"] += 1

    for category, data in category_stats.items():

        percent = round(
            data["correct"] / data["total"] * 100
        )

        st.write(
            f"**{category}** "
            f"{data['correct']}/{data['total']}문항 · {percent}%"
        )

        st.progress(percent / 100)

    st.divider()

    st.markdown("### 📝 전체 문제 해설")

    for i, q in enumerate(results):

        with st.expander(
            f"{'✅' if q['correct'] else '❌'} {i+1}번. {q['question']}"
        ):

            st.write(f"분야: {q['category']}")

            st.write(
                f"내 답안: "
                f"{'미응답' if q['user_answer'] is None else ['①','②','③','④','⑤'][q['user_answer']] + ' ' + q['options'][q['user_answer']]}"
            )

            st.write(
                f"정답: "
                f"{['①','②','③','④','⑤'][q['answer']]} "
                f"{q['options'][q['answer']]}"
            )

            st.info(q["explanation"])

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "🔁 새로운 시험 보기",
            use_container_width=True
        ):
            start_exam("normal")

    with col2:
        if st.button(
            "📖 오답노트 확인",
            use_container_width=True
        ):
            st.session_state.page = "wrong"
            st.rerun()


# ==========================================
# 10. 오답노트
# ==========================================

elif st.session_state.page == "wrong":

    st.title("📖 오답노트")

    wrong = st.session_state.wrong_questions

    st.caption("시험에서 틀린 문제를 모아 복습할 수 있습니다.")

    st.metric("누적 오답", f"{len(wrong)}문항")

    st.divider()

    if not wrong:

        st.success("현재 틀린 문제가 없습니다!")

    else:

        for i, q in enumerate(wrong):

            with st.expander(
                f"❌ {i+1}. {q['question']}"
            ):

                st.write(f"분야: {q['category']}")

                for j, option in enumerate(q["options"]):

                    marker = " ✅" if j == q["answer"] else ""

                    st.write(
                        f"{['①','②','③','④','⑤'][j]} {option}{marker}"
                    )

                st.info(q["explanation"])

        st.divider()

        if st.button(
            "🔁 오답 문제 다시 풀기",
            type="primary",
            use_container_width=True
        ):
            start_exam("wrong")

        if st.button(
            "🗑️ 오답노트 초기화",
            use_container_width=True
        ):
            st.session_state.wrong_questions = []
            st.rerun()


# ==========================================
# 11. 학습 분석
# ==========================================

elif st.session_state.page == "analysis":

    st.title("📈 학습 분석")

    history = st.session_state.history

    if not history:

        st.info("아직 시험 기록이 없습니다. 모의고사를 먼저 풀어보세요.")

    else:

        scores = [x["score"] for x in history]

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("응시 횟수", f"{len(history)}회")

        with col2:
            st.metric("평균 점수", f"{round(sum(scores)/len(scores))}점")

        with col3:
            st.metric("최고 점수", f"{max(scores)}점")

        st.divider()

        st.markdown("### 📊 시험 점수 변화")

        st.line_chart(
            {
                "시험 점수": scores
            }
        )

        st.markdown("### 📝 시험 기록")

        for i, item in enumerate(reversed(history)):

            st.markdown(
                f"""
                **{len(history)-i}회차**
                - 날짜: {item['date']}
                - 점수: {item['score']}점
                - 정답: {item['correct']}/{item['total']}
                """
            )

            st.divider()

    st.markdown("### 🎯 현재 취약 분야")

    if st.session_state.wrong_questions:

        weak_stats = defaultdict(int)

        for q in st.session_state.wrong_questions:
            weak_stats[q["category"]] += 1

        for category, count in sorted(
            weak_stats.items(),
            key=lambda x: x[1],
            reverse=True
        ):

            st.write(f"**{category}** : 오답 {count}개")

    else:

        st.success("현재 누적 오답이 없습니다.")

