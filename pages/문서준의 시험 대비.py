
import streamlit as st
import random
import time
from collections import defaultdict

# =========================================================
# 1. 페이지 설정
# =========================================================

st.set_page_config(
    page_title="양식조리 기말고사 대비",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stApp {
        background-color: #f7f9fc;
    }

    .main-title {
        font-size: 34px;
        font-weight: 800;
        color: #24364b;
        margin-bottom: 5px;
    }

    .sub-title {
        color: #718096;
        font-size: 15px;
        margin-bottom: 25px;
    }

    .question-box {
        background: white;
        padding: 24px;
        border-radius: 15px;
        border: 1px solid #e3e8ef;
        margin-bottom: 15px;
    }

    .question-number {
        color: #3182ce;
        font-weight: 700;
        font-size: 14px;
    }

    .question-text {
        font-size: 20px;
        font-weight: 700;
        color: #24364b;
        line-height: 1.6;
    }

    .result-box {
        background: white;
        border: 1px solid #e3e8ef;
        border-radius: 15px;
        padding: 22px;
        margin: 12px 0;
    }

    div.stButton > button {
        border-radius: 10px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


# =========================================================
# 2. 문제은행
# 정답 번호는 0부터 시작
# =========================================================

QUESTIONS = []


def add(category, question, options, answer, explanation):
    QUESTIONS.append({
        "category": category,
        "question": question,
        "options": options,
        "answer": answer,
        "explanation": explanation
    })


# ---------------------------------------------------------
# 소스 조리
# ---------------------------------------------------------

S = "소스 조리"

add(S, "학습지에서 설명하는 소스의 가장 기본적인 역할은?",
    ["주재료의 수분을 완전히 제거하는 것",
     "요리에 맛과 냄새, 수분, 질감을 제공하는 것",
     "식재료의 크기를 일정하게 만드는 것",
     "음식의 조리 시간을 줄이는 것",
     "재료의 색을 모두 동일하게 만드는 것"],
    1, "소스는 요리에 맛과 냄새, 수분, 질감을 제공하여 음식의 완성도를 높인다.")

add(S, "소스를 더했을 때 기대할 수 있는 효과로 가장 적절한 것은?",
    ["각 재료의 맛을 완전히 없앤다",
     "음식의 수분을 모두 제거한다",
     "각 재료의 맛을 통합하고 섬세한 맛을 표현한다",
     "주재료의 조리 과정을 생략한다",
     "음식의 온도를 항상 낮춘다"],
    2, "소스는 각 재료의 맛을 통합하여 미세하고 섬세한 맛을 느낄 수 있게 한다.")

add(S, "학습지에서 제시한 소스의 기본 맛에 해당하지 않는 것은?",
    ["단맛", "짠맛", "신맛", "감칠맛", "지방맛"],
    1, "학습지의 소스 기본 맛은 단맛, 짠맛, 신맛, 쓴맛, 감칠맛, 지방맛이다.")

add(S, "소스의 6가지 기본 맛에 포함되는 조합은?",
    ["단맛·짠맛·신맛·쓴맛·감칠맛·지방맛",
     "단맛·매운맛·떫은맛·쓴맛·향신맛·지방맛",
     "짠맛·매운맛·탄맛·신맛·감칠맛·향신맛",
     "단맛·신맛·고소한맛·탄맛·매운맛·쓴맛",
     "짠맛·쓴맛·매운맛·떫은맛·향신맛·감칠맛"],
    0, "학습지에는 소스의 6가지 기본 맛으로 단맛, 짠맛, 신맛, 쓴맛, 감칠맛, 지방맛이 제시되어 있다.")

add(S, "학습지에서 주식에 사용하는 소스의 단맛 범위로 제시한 것은?",
    ["0~5%", "0~10%", "10~15%", "15~20%", "20~25%"],
    1, "학습지에는 주식에 사용하는 소스의 단맛 범위가 0~10%로 제시되어 있다.")

add(S, "디저트 및 간식에 사용하는 소스의 단맛 범위는?",
    ["0~5%", "0~10%", "10~15%", "15~20%", "20~30%"],
    2, "학습지에는 디저트 및 간식용 소스의 단맛 범위가 10~15%로 정리되어 있다.")

add(S, "소스의 감칠맛이 풍부한 육수는 주로 무엇에서 추출한 맛을 포함하는가?",
    ["밀가루와 버터", "고기와 뼈", "설탕과 소금", "식초와 레몬", "우유와 생크림"],
    1, "학습지에서는 고기와 뼈에서 추출한 감칠맛이 풍부한 육수를 설명한다.")

add(S, "부케가르니의 프랑스어 의미는?",
    ["작은 냄비", "꽃다발", "향신료 가루", "채소 혼합물", "고기 육수"],
    1, "부케가르니는 프랑스어로 꽃다발을 의미한다.")

add(S, "부케가르니에 대한 설명으로 옳은 것은?",
    ["밀가루와 버터를 섞은 농후제이다",
     "육수와 수프, 스튜 제조에 사용하는 허브 묶음이다",
     "토마토를 농축하여 만든 소스이다",
     "고기를 연하게 만드는 양념이다",
     "달걀노른자와 기름을 섞은 소스이다"],
    1, "부케가르니는 허브를 묶어 육수, 수프, 스튜 등에 향미를 더하는 재료이다.")

add(S, "부케가르니를 허브 묶음 형태로 사용하는 주된 이유는?",
    ["허브의 색을 제거하기 위해",
     "허브의 향을 완전히 없애기 위해",
     "사용 후 허브를 한 번에 간단히 꺼내기 위해",
     "소스의 농도를 높이기 위해",
     "기름과 물을 유화시키기 위해"],
    2, "허브를 묶어 사용하면 소스에 섞인 허브를 하나씩 꺼내지 않고 한 번에 제거할 수 있다.")

add(S, "학습지에서 제시한 부케가르니의 기본 구성으로 옳은 것은?",
    ["파슬리·타임·월계수",
     "양파·당근·셀러리",
     "바질·오레가노·로즈마리",
     "마늘·생강·대파",
     "후추·소금·설탕"],
    0, "학습지에는 파슬리, 타임, 월계수를 기본 구성으로 제시하고 있다.")

add(S, "학습지에서 제시한 부케가르니의 파슬리 줄기 수는?",
    ["1줄기", "2줄기", "3줄기", "4줄기", "5줄기"],
    2, "학습지의 기본 비율은 파슬리 3줄기, 타임, 월계수 1장이다.")

add(S, "미르포아의 기본 재료 조합은?",
    ["파슬리·타임·월계수",
     "양파·당근·셀러리",
     "토마토·마늘·바질",
     "밀가루·버터·우유",
     "달걀·식초·식용유"],
    1, "미르포아는 양파, 당근, 셀러리를 혼합한 향미 채소이다.")

add(S, "학습지에서 제시한 미르포아의 재료 비율은?",
    ["양파 1 : 당근 1 : 셀러리 1",
     "양파 2 : 당근 1 : 셀러리 1",
     "양파 1 : 당근 2 : 셀러리 1",
     "양파 1 : 당근 1 : 셀러리 2",
     "양파 2 : 당근 2 : 셀러리 1"],
    1, "학습지에는 양파 2, 당근 1, 셀러리 1의 비율로 제시되어 있다.")

add(S, "루(Roux)를 만드는 기본 재료는?",
    ["밀가루와 버터", "밀가루와 설탕", "달걀과 버터", "우유와 생크림", "식초와 식용유"],
    0, "루는 밀가루와 버터를 혼합하여 볶아 만드는 농후제이다.")

add(S, "학습지에서 설명한 루의 밀가루와 버터의 이상적인 비율은?",
    ["1:1", "1:2", "1:3", "2:1", "3:1"],
    0, "학습지에는 밀가루와 버터의 비율을 1:1로 설명하고 있다.")

add(S, "화이트 루의 특징으로 가장 적절한 것은?",
    ["짙은 갈색이 될 때까지 볶는다",
     "색이 거의 나지 않도록 볶는다",
     "토마토를 넣어 붉게 만든다",
     "달걀노른자를 넣어 굳힌다",
     "식초를 넣어 산미를 높인다"],
    1, "화이트 루는 색이 나지 않도록 볶아 흰색 계열의 소스에 사용한다.")

add(S, "블론드 루의 특징은?",
    ["전혀 볶지 않은 상태",
     "약간의 갈색이 돌 때까지 볶은 상태",
     "검은색이 될 때까지 볶은 상태",
     "토마토와 함께 졸인 상태",
     "버터를 넣지 않은 상태"],
    1, "블론드 루는 약간의 갈색이 돌 때까지 볶은 루이다.")

add(S, "브라운 루의 특징으로 옳은 것은?",
    ["색이 나지 않도록 짧게 볶는다",
     "약간의 노란색이 나도록 볶는다",
     "짙은 갈색이 나도록 볶는다",
     "밀가루를 물에 풀어 사용한다",
     "달걀흰자를 넣어 만든다"],
    2, "브라운 루는 짙은 갈색을 띠도록 볶아 만든다.")

add(S, "화이트 루가 주로 사용되는 소스는?",
    ["갈색 계열 소스", "흰색 계열 소스", "토마토 소스", "발사믹 소스", "마요네즈"],
    1, "화이트 루는 베샤멜과 같은 흰색 계열의 소스를 만드는 데 사용한다.")

add(S, "블론드 루의 대표적인 사용 용도로 학습지에서 제시한 것은?",
    ["크림 수프와 벨루테", "토마토 페이스트", "마요네즈", "홀랜다이즈", "발사믹 식초"],
    0, "블론드 루는 크림 수프나 벨루테를 만드는 데 사용한다고 설명되어 있다.")

add(S, "브라운 루가 주로 사용되는 소스는?",
    ["흰색 소스", "갈색 계열 소스", "마요네즈", "홀랜다이즈", "토마토 쿨리"],
    1, "브라운 루는 갈색을 띠는 소스에 주로 사용한다.")

add(S, "농후제의 역할로 가장 적절한 것은?",
    ["소스의 농도를 조절하는 것",
     "식재료의 크기를 일정하게 만드는 것",
     "음식의 수분을 완전히 제거하는 것",
     "향신료의 향을 없애는 것",
     "소스의 색을 항상 흰색으로 만드는 것"],
    0, "농후제는 소스나 음식의 농도를 조절하는 데 사용한다.")

add(S, "다음 중 학습지의 농후제 종류에 포함되는 것은?",
    ["루", "부케가르니", "미르포아", "월계수", "타임"],
    0, "학습지의 농후제 항목에는 루가 포함되어 있다.")

add(S, "토마토 소스를 만들 때 필요한 토마토의 상태는?",
    ["덜 익은 토마토", "잘 익은 토마토", "냉동된 토마토만", "말린 토마토만", "껍질이 두꺼운 토마토만"],
    1, "학습지에는 토마토 소스를 만들기 위해 잘 익은 토마토가 필요하다고 설명되어 있다.")

add(S, "토마토 홀에 대한 설명으로 가장 적절한 것은?",
    ["토마토를 갈아 수분을 완전히 제거한 것",
     "토마토에 향신료를 많이 넣은 것",
     "토마토의 껍질을 벗겨 통조림으로 만든 것",
     "토마토를 강하게 농축한 반죽",
     "토마토를 버터와 볶은 것"],
    2, "토마토 홀은 토마토의 껍질을 벗겨 통조림으로 만든 형태이다.")

add(S, "토마토 페이스트의 특징은?",
    ["토마토에 물을 많이 첨가한 것",
     "토마토를 강하게 농축하여 수분을 날린 것",
     "토마토 껍질만 모아 만든 것",
     "토마토에 우유를 섞은 것",
     "토마토를 생으로 잘게 자른 것"],
    1, "토마토 페이스트는 토마토를 강하게 농축하여 수분을 날린 형태이다.")

add(S, "토마토 쿨리에 대한 설명으로 학습지 내용과 일치하는 것은?",
    ["토마토를 농축하여 만든 반죽",
     "토마토를 어느 정도 갈아 향신료를 가미한 것",
     "토마토 껍질을 벗겨 통조림으로 만든 것",
     "토마토를 말려 가루로 만든 것",
     "토마토를 버터에 튀긴 것"],
    1, "학습지에는 토마토 쿨리를 토마토를 갈아 향신료를 가미한 것으로 설명한다.")

add(S, "마요네즈를 만들 때 달걀노른자의 상태로 적절한 것은?",
    ["냉동된 상태", "차가운 상태", "실온에 둔 상태", "끓인 상태", "완전히 굳힌 상태"],
    2, "학습지에서는 냉장고에서 꺼내 실온 상태로 사용해야 실패를 줄일 수 있다고 설명한다.")

add(S, "마요네즈를 만들 때 학습지에서 권장한 노른자의 최소 사용 개수는?",
    ["1개", "2개", "3개", "4개", "5개"],
    1, "학습지에는 적어도 두 알 이상의 노른자를 사용하는 것이 쉽다고 적혀 있다.")

add(S, "마요네즈를 만들 때 겨자를 조금 넣는 이유로 가장 적절한 것은?",
    ["색을 하얗게 만들기 위해",
     "유화가 더 쉽게 이루어지도록 하기 위해",
     "기름을 굳히기 위해",
     "산미를 완전히 제거하기 위해",
     "수분을 증발시키기 위해"],
    1, "학습지에서는 약간의 겨자를 넣으면 더 쉽게 유화된다고 설명한다.")

add(S, "마요네즈 제조 시 기름에 잘 녹지 않는 재료를 먼저 넣는 것으로 제시된 것은?",
    ["레몬·식초·후추·소금",
     "버터·밀가루·우유·설탕",
     "양파·당근·셀러리·마늘",
     "토마토·바질·타임·월계수",
     "생크림·치즈·달걀흰자·설탕"],
    0, "학습지에는 레몬, 식초, 후추, 소금을 먼저 넣는 방법이 제시되어 있다.")

add(S, "홀랜다이즈 소스의 기본 재료 조합은?",
    ["난황과 정제된 버터", "달걀흰자와 식용유", "토마토와 버터", "밀가루와 우유", "식초와 설탕"],
    0, "홀랜다이즈 소스는 난황과 정제된 버터를 사용하여 만든다.")

add(S, "홀랜다이즈 소스의 조리 방법으로 옳은 것은?",
    ["강한 불에서 튀긴다",
     "중탕하면서 만든다",
     "냉동하여 만든다",
     "밀가루와 함께 끓인다",
     "오븐에서 건조한다"],
    1, "학습지에서는 난황과 정제 버터를 사용하여 중탕하면서 만드는 더운 소스로 설명한다.")

add(S, "홀랜다이즈 소스의 대표적인 사용 음식은?",
    ["에그 베네딕트", "피자", "라자냐", "리소토", "샌드위치"],
    0, "학습지에는 홀랜다이즈 소스가 에그 베네딕트에 주로 사용된다고 적혀 있다.")


# ---------------------------------------------------------
# 육류 조리
# ---------------------------------------------------------

M = "육류 조리"

add(M, "학습지에서 수육류에 해당하는 것으로 제시된 것은?",
    ["소고기·돼지고기·양고기",
     "닭고기·오리고기·칠면조",
     "토끼고기·말고기·사슴고기",
     "생선·조개·새우",
     "달걀·우유·치즈"],
    0, "학습지의 육류 분류에서 수육류에는 소고기, 돼지고기, 양고기 등이 포함된다.")

add(M, "학습지의 가금류 분류에 해당하는 것은?",
    ["소고기", "돼지고기", "닭고기", "양고기", "말고기"],
    2, "가금류에는 닭고기와 오리고기 등 가금류 고기가 포함된다.")

add(M, "학습지의 육류 분류에서 기타 식육에 해당하는 예시는?",
    ["소고기", "돼지고기", "닭고기", "토끼고기", "오리고기"],
    3, "학습지에서는 수육류와 가금류 외에 기타 식육을 별도로 구분한다.")

add(M, "육류에 소금을 사용했을 때의 작용으로 학습지에서 설명한 것은?",
    ["육류의 수분을 완전히 제거한다",
     "육류의 맛과 식감에 영향을 준다",
     "육류의 단백질을 모두 없앤다",
     "육류의 색을 항상 흰색으로 만든다",
     "육류의 지방을 모두 제거한다"],
    1, "학습지의 소금과 육류 항목에서는 소금이 육류의 맛과 식감에 영향을 주는 내용을 다룬다.")

add(M, "마리네이드의 주요 목적과 가장 가까운 것은?",
    ["육류에 풍미를 더하고 조리 특성에 영향을 주는 것",
     "육류의 크기를 일정하게 만드는 것",
     "육류를 완전히 건조시키는 것",
     "육류의 모든 지방을 제거하는 것",
     "육류의 색을 투명하게 만드는 것"],
    0, "학습지의 마리네이드 항목은 육류의 맛과 조리 특성에 미치는 효과를 다룬다.")

add(M, "마리네이드 방법에 대한 설명으로 적절한 것은?",
    ["재료에 마리네이드액을 적용하는 과정이다",
     "고기를 삶은 뒤 냉동하는 과정이다",
     "고기를 튀긴 뒤 건조하는 과정이다",
     "고기를 갈아 반죽하는 과정이다",
     "고기를 굽고 난 뒤 소스를 제거하는 과정이다"],
    0, "마리네이드는 육류에 양념액을 적용하는 조리 전 처리 방법이다.")

add(M, "학습지에서 마리네이드와 관련하여 다루는 효과가 아닌 것은?",
    ["풍미 부여", "육류의 조리 특성", "육류의 상태 변화", "마리네이드 방법", "파스타 면의 건조"],
    4, "파스타 면의 건조는 마리네이드의 효과가 아니라 파스타 조리 영역에 해당한다.")

add(M, "마리네이드에 관한 학습지의 내용과 가장 관련이 깊은 단원은?",
    ["소스 조리", "육류 조리", "파스타 조리", "달걀 조리", "빵 조리"],
    1, "마리네이드는 학습지의 육류 조리 영역에 포함되어 있다.")

add(M, "학습지에서 향신료에 관해 정리한 핵심 내용은?",
    ["향신료의 종류와 특징",
     "향신료의 가격과 판매량",
     "향신료의 포장 디자인",
     "향신료의 원산지별 수출량",
     "향신료의 보관 용기 크기"],
    0, "학습지에는 향신료의 종류와 특징이 정리되어 있다.")

add(M, "학습지의 향신료 분류를 학습할 때 가장 적절한 방법은?",
    ["이름만 외우고 특징은 구분하지 않는다",
     "종류와 특징을 함께 비교한다",
     "모든 향신료를 같은 것으로 취급한다",
     "향신료의 색만 외운다",
     "향신료의 가격만 비교한다"],
    1, "학습지에는 향신료의 종류와 특징이 함께 제시되어 있으므로 두 항목을 연결해 학습해야 한다.")

add(M, "소고기 부위별 특징을 학습할 때 핵심적으로 연결해야 할 내용은?",
    ["부위와 조리법",
     "부위와 접시의 색",
     "부위와 소스의 단맛",
     "부위와 파스타 모양",
     "부위와 밀가루 종류"],
    0, "학습지에는 소고기 부위별 특징과 조리법이 함께 정리되어 있다.")

add(M, "학습지에서 소고기 부위로 다루는 항목이 아닌 것은?",
    ["등심", "안심", "양지", "우둔", "파케리"],
    4, "파케리는 파스타 형태이며 소고기 부위가 아니다.")

add(M, "학습지에서 소고기 부위로 제시한 것은?",
    ["등심", "펜네", "리가토니", "부가티니", "파케리"],
    0, "등심은 학습지의 소고기 부위 표에 포함되어 있다.")

add(M, "학습지에서 소고기 부위로 제시한 것은?",
    ["안심", "부가티니", "펜네", "파케리", "오레키에테"],
    0, "안심은 학습지의 소고기 부위 표에 포함되어 있다.")

add(M, "학습지에서 소고기 부위로 제시한 것은?",
    ["양지", "콘킬리에", "리가토니", "부가티니", "파케리"],
    0, "양지는 학습지의 소고기 부위 표에 포함되어 있다.")

add(M, "학습지에서 소고기 부위로 제시한 것은?",
    ["우둔", "펜네", "파케리", "오레키에테", "콘킬리에"],
    0, "우둔은 학습지의 소고기 부위 표에 포함되어 있다.")

add(M, "학습지에서 소고기 부위로 제시한 것은?",
    ["갈비", "리가토니", "펜네", "부가티니", "콘킬리에"],
    0, "갈비는 학습지의 소고기 부위 표에 포함되어 있다.")

add(M, "학습지에서 소고기 부위로 제시한 것은?",
    ["채끝살", "파케리", "펜네", "부가티니", "오레키에테"],
    0, "채끝살은 학습지의 소고기 부위 표에 포함되어 있다.")

add(M, "소고기 부위별 조리법을 학습할 때 적절한 접근은?",
    ["모든 부위에 같은 조리법을 적용한다고 외운다",
     "부위별 특징과 적합한 조리법을 연결한다",
     "부위의 이름만 외운다",
     "부위별 색깔만 외운다",
     "부위와 관계없이 소스만 구분한다"],
    1, "학습지에서는 부위별 특징과 조리법을 연결하여 정리하고 있다.")

add(M, "학습지에서 다루는 양고기 내용으로 적절한 것은?",
    ["부위별 특징과 조리법",
     "양고기의 수출 통계",
     "양고기 요리의 역사 연도",
     "양고기 가격의 변동",
     "양고기 포장 방법"],
    0, "양고기 역시 부위별 특징과 조리법을 학습하는 내용으로 제시되어 있다.")

add(M, "학습지에서 양고기 부위별 특징을 학습하는 목적은?",
    ["부위에 맞는 조리법을 구분하기 위해",
     "양고기의 색을 모두 같게 만들기 위해",
     "양고기의 지방을 전부 제거하기 위해",
     "양고기의 보관 용기를 정하기 위해",
     "양고기의 판매 가격을 계산하기 위해"],
    0, "부위별 특징을 이해하면 부위에 맞는 조리법을 구분할 수 있다.")

add(M, "다음 중 파스타의 형태가 아닌 육류 부위는?",
    ["펜네", "파케리", "리가토니", "등심", "부가티니"],
    3, "등심은 소고기 부위이며 나머지는 파스타 형태이다.")

add(M, "다음 중 소고기 부위가 아닌 것은?",
    ["안심", "양지", "우둔", "갈비", "오레키에테"],
    4, "오레키에테는 파스타의 형태이다.")

add(M, "육류 학습지에서 마리네이드와 함께 다루는 내용은?",
    ["향신료의 종류와 특징",
     "파스타 밀가루의 등급",
     "토마토의 농축 정도",
     "소스의 단맛 비율",
     "부케가르니의 구성"],
    0, "육류 학습지에는 마리네이드와 향신료 관련 내용이 포함되어 있다.")

add(M, "소고기와 양고기의 부위별 조리법을 공부할 때 가장 중요한 것은?",
    ["모든 부위의 조리법을 동일하게 암기한다",
     "각 부위의 특징을 구별하여 조리법과 연결한다",
     "고기의 이름을 무시하고 색으로만 구분한다",
     "파스타 소스와 연결하여 외운다",
     "모든 부위를 생으로 사용하는 것으로 외운다"],
    1, "학습지의 표는 각 부위의 특징과 조리법을 구분해 이해하도록 구성되어 있다.")

add(M, "다음 중 육류 조리 단원에 속하는 내용을 모두 올바르게 묶은 것은?",
    ["마리네이드·향신료·소고기 부위",
     "루·토마토 홀·마요네즈",
     "Tipo 00·건조 파스타·펜네",
     "부케가르니·미르포아·홀랜다이즈",
     "토마토 쿨리·브라운 루·파케리"],
    0, "마리네이드, 향신료, 소고기 부위는 육류 조리 학습지에 포함된다.")

add(M, "학습지에서 육류의 부위별 특징과 함께 확인해야 하는 항목은?",
    ["조리법", "파스타의 삶는 시간", "토마토의 농축 정도", "소스의 단맛 범위", "밀가루의 종류"],
    0, "육류 부위별 특징과 조리법이 함께 제시되어 있다.")

add(M, "다음 중 육류 조리 단원의 내용이 아닌 것은?",
    ["마리네이드", "향신료", "소고기 부위", "양고기 부위", "Tipo 00 밀가루"],
    4, "Tipo 00은 파스타 밀가루의 종류를 설명하는 내용이다.")

add(M, "학습지의 소고기 부위 표를 활용한 학습 방법으로 가장 적절한 것은?",
    ["부위 이름과 특징, 조리법을 한꺼번에 비교한다",
     "부위 이름만 반복해서 읽는다",
     "모든 부위의 특징이 같다고 외운다",
     "조리법은 무시하고 부위만 외운다",
     "부위별 특징을 파스타 형태와 연결한다"],
    0, "부위 이름, 특징, 조리법을 함께 연결하는 것이 학습지의 표 구성에 맞는 학습 방법이다.")

add(M, "마리네이드 학습에서 가장 적절한 내용 정리 방식은?",
    ["효과와 방법을 구분해 정리한다",
     "향신료 이름만 나열한다",
     "육류 부위를 파스타 모양으로 분류한다",
     "소스의 농도만 계산한다",
     "토마토 가공 형태와 비교한다"],
    0, "학습지에는 마리네이드의 효과와 방법이 구분되어 정리되어 있다.")


# ---------------------------------------------------------
# 파스타 조리
# ---------------------------------------------------------

P = "파스타 조리"

add(P, "파스타 학습지에서 다루는 이탈리아 밀가루 종류는?",
    ["Tipo 00, 0, 1, 2",
     "Tipo 1, 3, 5, 7",
     "Tipo A, B, C, D",
     "Tipo 10, 20, 30, 40",
     "Tipo 2, 4, 6, 8"],
    0, "학습지에는 Tipo 00, Tipo 0, Tipo 1, Tipo 2가 정리되어 있다.")

add(P, "학습지에서 Tipo 00 밀가루에 대한 설명으로 적절한 것은?",
    ["입자가 매우 거친 밀가루",
     "입자가 매우 곱고 부드러운 밀가루",
     "파스타와 관계없는 밀가루",
     "통밀만을 의미하는 밀가루",
     "옥수수만으로 만든 밀가루"],
    1, "학습지에서는 Tipo 00을 매우 곱고 부드러운 밀가루로 설명한다.")

add(P, "학습지에서 Tipo 0에 대해 설명한 특징은?",
    ["입자가 매우 거칠다",
     "Tipo 00보다 조금 더 거친 입자이다",
     "쌀가루와 동일하다",
     "밀가루가 아닌 전분이다",
     "파스타에 사용할 수 없다"],
    1, "학습지에서는 Tipo 0을 Tipo 00보다 조금 더 거친 입자로 설명한다.")

add(P, "학습지에서 Tipo 1과 Tipo 2의 특징을 구분할 때 중심이 되는 것은?",
    ["입자의 굵기 차이",
     "소스의 색깔",
     "면의 길이",
     "고기의 부위",
     "달걀의 크기"],
    0, "학습지의 밀가루 분류는 입자의 굵기와 관련하여 구분한다.")

add(P, "파스타 학습지에서 Tipo 00, 0, 1, 2를 구분하는 기준과 가장 관련 깊은 것은?",
    ["밀가루의 입자 정도",
     "파스타 소스의 종류",
     "파스타 접시의 크기",
     "삶은 면의 색깔",
     "고기의 지방 함량"],
    0, "학습지에서는 밀가루의 종류를 입자 정도에 따라 구분하고 있다.")

add(P, "파스타의 기본 분류로 학습지에서 제시한 것은?",
    ["건조 파스타와 생면 파스타",
     "튀김 파스타와 구이 파스타",
     "차가운 파스타와 뜨거운 파스타",
     "육류 파스타와 어류 파스타",
     "토마토 파스타와 크림 파스타"],
    0, "학습지에서는 파스타를 건조 파스타와 생면 파스타로 구분한다.")

add(P, "건조 파스타와 생면 파스타를 구분하는 기준으로 가장 적절한 것은?",
    ["수분 상태와 제조 형태",
     "소스의 색깔",
     "접시의 크기",
     "고기의 종류",
     "향신료의 개수"],
    0, "건조 파스타와 생면 파스타는 제조 형태와 수분 상태를 기준으로 구분한다.")

add(P, "학습지에서 파스타의 기본 부재료로 다루는 것은?",
    ["올리브유", "미르포아", "부케가르니", "브라운 루", "홀랜다이즈"],
    0, "파스타 기본 부재료에 올리브유가 포함되어 있다.")

add(P, "다음 중 학습지에서 파스타 기본 부재료로 다루는 것이 아닌 것은?",
    ["후추", "소금", "토마토", "치즈", "브라운 루"],
    4, "브라운 루는 소스 조리 단원의 내용이며 파스타 기본 부재료 목록과 다르다.")

add(P, "다음 중 파스타의 기본 부재료로 학습지에 제시된 조합은?",
    ["올리브유·후추·소금",
     "부케가르니·미르포아·루",
     "난황·정제버터·식초",
     "양파·당근·셀러리",
     "파슬리·타임·월계수"],
    0, "파스타의 기본 부재료에는 올리브유, 후추, 소금 등이 포함된다.")

add(P, "다음 중 파스타의 기본 부재료에 해당하는 것은?",
    ["치즈", "브라운 루", "미르포아", "토마토 페이스트", "부케가르니"],
    0, "학습지에는 치즈가 파스타 기본 부재료로 제시되어 있다.")

add(P, "학습지에서 파스타에 사용하는 기본 부재료로 제시한 향미 재료는?",
    ["허브와 스파이스",
     "부케가르니와 미르포아만",
     "루와 뵈르 마니에",
     "난황과 정제버터",
     "생크림과 우유만"],
    0, "파스타 기본 부재료에 허브와 스파이스가 포함되어 있다.")

add(P, "파스타를 삶을 때 학습지에서 다루는 내용이 아닌 것은?",
    ["물과 파스타의 비율",
     "소금 사용",
     "알덴테",
     "파스타 삶기",
     "소고기 부위별 특징"],
    4, "소고기 부위별 특징은 육류 조리 단원에 해당한다.")

add(P, "파스타 삶기에서 학습지에 제시된 핵심 개념은?",
    ["알덴테", "브라운 루", "미르포아", "부케가르니", "홀랜다이즈"],
    0, "파스타 삶기 항목에는 알덴테가 제시되어 있다.")

add(P, "알덴테와 관련하여 파스타 삶기에서 확인해야 하는 것은?",
    ["면의 삶은 정도",
     "소스의 단맛 비율",
     "고기의 지방 비율",
     "토마토의 농축 정도",
     "향신료의 원산지"],
    0, "알덴테는 파스타 면의 삶은 정도와 관련된 개념이다.")

add(P, "파스타를 삶을 때 물과 파스타의 비율을 학습하는 이유와 가장 가까운 것은?",
    ["삶는 과정의 기준을 이해하기 위해",
     "파스타 소스의 색을 결정하기 위해",
     "육류의 부위를 구분하기 위해",
     "밀가루의 원산지를 알아보기 위해",
     "접시의 크기를 정하기 위해"],
    0, "학습지에서는 파스타 삶기 기준으로 물과 파스타의 비율을 다룬다.")

add(P, "파스타 삶기에서 소금의 사용을 함께 학습하는 이유와 가장 가까운 것은?",
    ["면을 삶는 과정의 기본 조건이기 때문",
     "파스타를 건조시키기 위해",
     "면의 형태를 바꾸기 위해",
     "밀가루를 농축하기 위해",
     "토마토를 통조림으로 만들기 위해"],
    0, "학습지에는 파스타 삶기의 기본 내용으로 소금 사용이 포함되어 있다.")

add(P, "파스타 소스를 선택할 때 학습지에서 강조하는 것은?",
    ["파스타 종류에 따른 소스 선택",
     "모든 파스타에 동일한 소스 사용",
     "고기 부위에 따라 밀가루 선택",
     "토마토의 크기에 따라 면의 길이 결정",
     "접시의 색에 따라 소스의 맛 결정"],
    0, "학습지에는 파스타 종류에 따른 소스 선택이 정리되어 있다.")

add(P, "파스타 종류에 따라 소스를 선택하는 이유로 가장 적절한 것은?",
    ["파스타 형태와 소스의 조화를 고려하기 위해",
     "모든 소스의 농도를 같게 만들기 위해",
     "면의 색깔을 없애기 위해",
     "면의 수분을 완전히 제거하기 위해",
     "파스타의 무게를 늘리기 위해"],
    0, "학습지에서는 파스타 형태에 맞는 소스 선택을 다루고 있다.")

add(P, "다음 중 학습지에서 제시된 파스타 형태는?",
    ["리가토니", "등심", "안심", "양지", "우둔"],
    0, "리가토니는 학습지의 파스타 형태 표에 포함되어 있다.")

add(P, "다음 중 학습지에서 제시된 파스타 형태는?",
    ["펜네", "갈비", "채끝살", "양지", "안심"],
    0, "펜네는 학습지의 파스타 형태 표에 포함되어 있다.")

add(P, "다음 중 학습지에서 제시된 파스타 형태는?",
    ["파케리", "등심", "우둔", "갈비", "안심"],
    0, "파케리는 학습지의 파스타 형태 표에 포함되어 있다.")

add(P, "다음 중 학습지에서 제시된 파스타 형태는?",
    ["부가티니", "양지", "갈비", "우둔", "채끝살"],
    0, "부가티니는 학습지의 파스타 형태 표에 포함되어 있다.")

add(P, "다음 중 파스타 형태가 아닌 것은?",
    ["콘킬리에", "오레키에테", "부가티니", "리가토니", "등심"],
    4, "등심은 소고기 부위이며 파스타 형태가 아니다.")

add(P, "다음 중 파스타 형태가 아닌 것은?",
    ["펜네", "파케리", "부가티니", "우둔", "리가토니"],
    3, "우둔은 소고기 부위이며 파스타 형태가 아니다.")

add(P, "다음 중 파스타 형태를 올바르게 묶은 것은?",
    ["펜네·파케리·리가토니",
     "등심·안심·양지",
     "화이트 루·블론드 루·브라운 루",
     "부케가르니·미르포아·홀랜다이즈",
     "토마토 홀·쿨리·페이스트"],
    0, "펜네, 파케리, 리가토니는 파스타 형태이다.")

add(P, "학습지에서 파스타 형태로 제시한 콘킬리에와 오레키에테는 무엇에 해당하는가?",
    ["파스타의 형태",
     "소고기 부위",
     "농후제의 종류",
     "향미 채소",
     "마요네즈 재료"],
    0, "콘킬리에와 오레키에테는 파스타의 형태를 나타내는 이름이다.")

add(P, "건조 파스타와 생면 파스타를 공부할 때 가장 적절한 비교 항목은?",
    ["제조 형태와 특징",
     "육류의 부위",
     "소스의 단맛 비율",
     "루의 볶은 정도",
     "부케가르니의 구성"],
    0, "학습지에서는 건조 파스타와 생면 파스타의 특징을 비교한다.")

add(P, "파스타 학습지의 기본 부재료와 관련 없는 것은?",
    ["올리브유", "후추", "소금", "치즈", "미르포아"],
    4, "미르포아는 양파, 당근, 셀러리로 구성된 향미 채소이다.")

add(P, "파스타의 기본 부재료로 학습지에 제시된 재료를 모두 올바르게 묶은 것은?",
    ["올리브유·후추·소금·토마토",
     "루·난황·정제버터·식초",
     "부케가르니·미르포아·밀가루",
     "양파·당근·셀러리·월계수",
     "화이트 루·블론드 루·브라운 루"],
    0, "올리브유, 후추, 소금, 토마토 등은 파스타의 기본 부재료에 포함된다.")

add(P, "파스타 삶기와 관련된 학습 내용으로 가장 적절한 조합은?",
    ["물과 파스타의 비율·소금·알덴테",
     "루의 색·농후제·미르포아",
     "소고기 부위·마리네이드·향신료",
     "토마토 홀·토마토 쿨리·토마토 페이스트",
     "난황·정제버터·중탕"],
    0, "학습지의 파스타 삶기 부분에는 물과 파스타의 비율, 소금, 알덴테가 포함되어 있다.")

add(P, "파스타 학습지에서 밀가루의 종류를 학습하는 이유와 가장 가까운 것은?",
    ["파스타 제조에 사용하는 밀가루의 차이를 이해하기 위해",
     "소고기의 부위를 구분하기 위해",
     "마요네즈의 유화 원리를 이해하기 위해",
     "루의 색깔을 결정하기 위해",
     "미르포아의 비율을 계산하기 위해"],
    0, "Tipo 분류는 파스타 제조에 사용하는 밀가루의 종류를 이해하기 위한 내용이다.")

add(P, "파스타 형태와 소스 선택에 대한 설명으로 가장 적절한 것은?",
    ["파스타 형태에 따라 어울리는 소스를 고려한다",
     "모든 파스타에 같은 소스만 사용한다",
     "소스의 종류와 면의 형태는 관계가 없다",
     "면의 색으로만 소스를 정한다",
     "고기의 부위로만 파스타 형태를 결정한다"],
    0, "학습지에서는 파스타 종류에 따른 소스 선택을 다루고 있다.")

add(P, "다음 중 파스타 조리 단원에 해당하는 내용만으로 구성된 것은?",
    ["Tipo 밀가루·건조 파스타·알덴테",
     "마리네이드·소고기 부위·향신료",
     "루·미르포아·홀랜다이즈",
     "토마토 홀·브라운 루·마요네즈",
     "부케가르니·양지·등심"],
    0, "Tipo 밀가루, 건조 파스타, 알덴테는 파스타 조리 단원에 해당한다.")

add(P, "파스타 학습지의 내용을 종합할 때 올바른 설명은?",
    ["파스타의 종류, 기본 부재료, 삶기, 소스 선택을 함께 학습한다",
     "파스타는 육류 부위에 따라 분류한다",
     "파스타는 루의 색깔로만 분류한다",
     "파스타는 토마토 홀만 사용한다",
     "파스타 삶기에는 소금을 사용하지 않는다"],
    0, "학습지에는 파스타의 종류, 기본 부재료, 삶기, 소스 선택이 정리되어 있다.")


# =========================================================
# 3. 세션 상태 초기화
# =========================================================

defaults = {
    "page": "홈",
    "exam_questions": [],
    "exam_answers": {},
    "exam_submitted": False,
    "exam_start": None,
    "exam_duration": 0,
    "exam_title": "",
    "wrong_questions": [],
    "history": [],
    "practice_questions": [],
    "practice_answers": {},
    "practice_submitted": False,
    "practice_mode": "",
    "practice_index": 0,
    "last_result": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# 4. 공통 함수
# =========================================================

def reset_exam():
    st.session_state.exam_questions = []
    st.session_state.exam_answers = {}
    st.session_state.exam_submitted = False
    st.session_state.exam_start = None
    st.session_state.page = "홈"


def make_question_copy(q, shuffle_options=True):
    item = q.copy()
    item["options"] = q["options"][:]
    item["answer"] = q["answer"]

    if shuffle_options:
        correct_text = item["options"][item["answer"]]
        random.shuffle(item["options"])
        item["answer"] = item["options"].index(correct_text)

    return item


def start_exam(count, duration, title):
    pool = QUESTIONS[:]
    selected = random.sample(pool, min(count, len(pool)))

    st.session_state.exam_questions = [
        make_question_copy(q, True) for q in selected
    ]

    st.session_state.exam_answers = {}
    st.session_state.exam_submitted = False
    st.session_state.exam_start = time.time()
    st.session_state.exam_duration = duration * 60
    st.session_state.exam_title = title
    st.session_state.page = "실전 모의고사"


def calculate_result(questions, answers):
    correct = 0
    category_total = defaultdict(int)
    category_correct = defaultdict(int)
    wrong = []

    for i, q in enumerate(questions):
        category = q["category"]
        category_total[category] += 1

        if answers.get(i) == q["answer"]:
            correct += 1
            category_correct[category] += 1
        else:
            wrong.append({
                "question": q,
                "selected": answers.get(i)
            })

    total = len(questions)
    score = round(correct / total * 100, 1) if total else 0

    return {
        "correct": correct,
        "total": total,
        "score": score,
        "wrong": wrong,
        "category_total": dict(category_total),
        "category_correct": dict(category_correct)
    }


def show_question(q, number, selected=None, key_prefix="q"):
    st.markdown('<div class="question-box">', unsafe_allow_html=True)
    st.markdown(
        f'<div class="question-number">QUESTION {number} · {q["category"]}</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div class="question-text">{q["question"]}</div>',
        unsafe_allow_html=True
    )
    st.markdown("</div>", unsafe_allow_html=True)

    labels = ["①", "②", "③", "④", "⑤"]
    options = [
        f"{labels[i]}  {option}"
        for i, option in enumerate(q["options"])
    ]

    index = st.radio(
        "정답을 선택하세요.",
        range(5),
        format_func=lambda x: options[x],
        index=selected,
        key=f"{key_prefix}_{number}",
        label_visibility="collapsed"
    )
    return index


def show_answer(q, selected, number):
    correct = q["answer"]
    st.markdown("---")

    if selected == correct:
        st.success("정답입니다!")
    else:
        st.error("오답입니다.")

    st.markdown(f"**정답: {q['options'][correct]}**")
    st.info(q["explanation"])


# =========================================================
# 5. 사이드바
# =========================================================

with st.sidebar:
    st.title("🍳 양식조리 학습실")
    st.caption("기말고사 대비 문제은행")

    st.markdown("---")

    menu = st.radio(
        "메뉴",
        [
            "홈",
            "실전 모의고사",
            "단원별 학습",
            "오답노트",
            "학습 분석"
        ],
        index=[
            "홈",
            "실전 모의고사",
            "단원별 학습",
            "오답노트",
            "학습 분석"
        ].index(st.session_state.page)
    )

    st.session_state.page = menu

    st.markdown("---")
    st.metric("전체 문제 수", f"{len(QUESTIONS)}문제")
    st.metric("저장된 오답", f"{len(st.session_state.wrong_questions)}문제")


# =========================================================
# 6. 홈 화면
# =========================================================

if st.session_state.page == "홈":

    st.markdown('<div class="main-title">양식조리 기말고사 대비</div>',
                unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-title">학습지 기반 문제은행 · 실전 모의고사 · 오답 관리</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("전체 문제은행", f"{len(QUESTIONS)}문제")

    with col2:
        st.metric("저장된 오답", f"{len(st.session_state.wrong_questions)}문제")

    with col3:
        st.metric("응시한 시험", f"{len(st.session_state.history)}회")

    st.markdown("---")
    st.subheader("학습 단원")

    cols = st.columns(3)

    categories = ["소스 조리", "육류 조리", "파스타 조리"]

    for i, category in enumerate(categories):
        count = sum(1 for q in QUESTIONS if q["category"] == category)

        with cols[i]:
            st.markdown(f"### {category}")
            st.write(f"등록된 문제: {count}문제")

    st.markdown("---")

    st.subheader("실전 모의고사 바로 시작")

    a, b, c = st.columns(3)

    with a:
        if st.button("30문제 시험", use_container_width=True):
            start_exam(30, 40, "30문제 실전 모의고사")
            st.rerun()

    with b:
        if st.button("40문제 시험", use_container_width=True):
            start_exam(40, 50, "40문제 실전 모의고사")
            st.rerun()

    with c:
        if st.button("50문제 시험", use_container_width=True):
            start_exam(50, 60, "50문제 실전 모의고사")
            st.rerun()

    st.markdown("---")
    st.info(
        "실전 모의고사는 시험을 제출한 후에 정답과 해설을 확인할 수 있습니다. "
        "단원별 학습에서는 문제를 풀고 바로 해설을 확인할 수 있습니다."
    )


# =========================================================
# 7. 실전 모의고사 설정
# =========================================================

elif st.session_state.page == "실전 모의고사":

    st.title("📝 실전 모의고사")

    if not st.session_state.exam_questions:

        st.write("실제 시험처럼 문제를 풀어보세요.")
        st.caption("시험 중에는 정답과 해설이 공개되지 않습니다.")

        count = st.selectbox(
            "문제 수 선택",
            [30, 40, 50],
            index=0
        )

        duration_map = {
            30: 40,
            40: 50,
            50: 60
        }

        st.info(
            f"{count}문제 · 제한 시간 {duration_map[count]}분"
        )

        if st.button("시험 시작하기", type="primary", use_container_width=True):
            start_exam(
                count,
                duration_map[count],
                f"{count}문제 실전 모의고사"
            )
            st.rerun()

    else:

        questions = st.session_state.exam_questions

        if not st.session_state.exam_submitted:

            elapsed = time.time() - st.session_state.exam_start
            remaining = st.session_state.exam_duration - elapsed

            if remaining <= 0:
                st.session_state.exam_submitted = True
                st.rerun()

            minutes = int(max(0, remaining) // 60)
            seconds = int(max(0, remaining) % 60)

            st.markdown(f"### {st.session_state.exam_title}")

            st.metric(
                "남은 시간",
                f"{minutes:02d}:{seconds:02d}"
            )

            answered = len(st.session_state.exam_answers)

            st.progress(
                answered / len(questions),
                text=f"답안 작성 {answered}/{len(questions)}"
            )

            st.markdown("---")

            jump = st.selectbox(
                "문제 번호로 이동",
                list(range(1, len(questions) + 1))
            )

            for i, q in enumerate(questions):

                if i + 1 == jump:
                    selected = st.session_state.exam_answers.get(i)

                    st.markdown(f"## {i + 1}번 문제")

                    answer = show_question(
                        q,
                        i + 1,
                        selected=selected,
                        key_prefix="exam"
                    )

                    st.session_state.exam_answers[i] = answer

                    st.markdown("---")

            st.subheader("답안 작성 현황")

            cols = st.columns(5)

            for i in range(len(questions)):
                with cols[i % 5]:
                    if i in st.session_state.exam_answers:
                        st.markdown(f"**{i+1}번: 완료**")
                    else:
                        st.markdown(f"{i+1}번: 미선택")

            st.markdown("---")

            if st.button(
                "시험 제출하기",
                type="primary",
                use_container_width=True
            ):
                st.session_state.exam_submitted = True
                st.rerun()

        else:

            result = calculate_result(
                questions,
                st.session_state.exam_answers
            )

            st.title("시험 결과")

            a, b, c = st.columns(3)

            with a:
                st.metric("점수", f"{result['score']}점")

            with b:
                st.metric("정답", f"{result['correct']}개")

            with c:
                st.metric("오답", f"{len(result['wrong'])}개")

            st.progress(result["score"] / 100)

            st.markdown("---")
            st.subheader("단원별 결과")

            for category, total in result["category_total"].items():
                correct = result["category_correct"].get(category, 0)
                rate = correct / total * 100

                st.write(
                    f"**{category}**: {correct}/{total}문제 "
                    f"({rate:.1f}%)"
                )

                st.progress(rate / 100)

            st.markdown("---")
            st.subheader("문제별 정답 및 해설")

            for i, q in enumerate(questions):

                selected = st.session_state.exam_answers.get(i)

                with st.expander(f"{i+1}번 · {q['category']}"):

                    st.write(q["question"])

                    if selected is None:
                        st.warning("답안을 선택하지 않았습니다.")
                    elif selected == q["answer"]:
                        st.success(f"내 답: {q['options'][selected]}")
                    else:
                        st.error(f"내 답: {q['options'][selected]}")

                    st.info(f"정답: {q['options'][q['answer']]}")
                    st.write(q["explanation"])

            for item in result["wrong"]:
                q = item["question"]

                if not any(
                    x["question"]["question"] == q["question"]
                    for x in st.session_state.wrong_questions
                ):
                    st.session_state.wrong_questions.append(item)

            st.session_state.history.append({
                "title": st.session_state.exam_title,
                "score": result["score"],
                "correct": result["correct"],
                "total": result["total"],
                "date": time.strftime("%Y-%m-%d %H:%M")
            })

            if st.button("새로운 모의고사 시작", use_container_width=True):
                reset_exam()
                st.rerun()


# =========================================================
# 8. 단원별 학습
# =========================================================

elif st.session_state.page == "단원별 학습":

    st.title("📚 단원별 학습")

    category = st.selectbox(
        "학습할 단원 선택",
        ["소스 조리", "육류 조리", "파스타 조리"]
    )

    pool = [q for q in QUESTIONS if q["category"] == category]

    mode = st.radio(
        "문제 풀이 방식",
        ["전체 문제", "10문제 연습", "20문제 연습"],
        horizontal=True
    )

    if st.button("학습 시작", type="primary"):
        if mode == "전체 문제":
            selected = pool[:]
        elif mode == "10문제 연습":
            selected = random.sample(pool, min(10, len(pool)))
        else:
            selected = random.sample(pool, min(20, len(pool)))

        st.session_state.practice_questions = [
            make_question_copy(q, True) for q in selected
        ]
        st.session_state.practice_answers = {}
        st.session_state.practice_submitted = False
        st.session_state.practice_mode = category
        st.session_state.page = "단원별 학습 진행"
        st.rerun()

    st.markdown("---")
    st.write(f"**{category} 등록 문제: {len(pool)}문제**")


# =========================================================
# 9. 단원별 학습 진행
# =========================================================

elif st.session_state.page == "단원별 학습 진행":

    questions = st.session_state.practice_questions

    if not questions:
        st.warning("먼저 학습을 시작해주세요.")
        st.stop()

    st.title(f"📖 {st.session_state.practice_mode}")

    if not st.session_state.practice_submitted:

        for i, q in enumerate(questions):

            selected = st.session_state.practice_answers.get(i)

            answer = show_question(
                q,
                i + 1,
                selected=selected,
                key_prefix="practice"
            )

            st.session_state.practice_answers[i] = answer

            st.markdown("---")

        if st.button(
            "채점하기",
            type="primary",
            use_container_width=True
        ):
            st.session_state.practice_submitted = True
            st.rerun()

    else:

        result = calculate_result(
            questions,
            st.session_state.practice_answers
        )

        st.metric("학습 점수", f"{result['score']}점")
        st.write(
            f"정답 {result['correct']}개 / "
            f"전체 {result['total']}개"
        )

        for i, q in enumerate(questions):

            selected = st.session_state.practice_answers.get(i)

            with st.expander(f"{i+1}번 문제 결과"):

                st.write(q["question"])

                if selected == q["answer"]:
                    st.success("정답")
                else:
                    st.error("오답")

                st.write(f"정답: {q['options'][q['answer']]}")
                st.info(q["explanation"])

        if st.button("다른 문제 풀기", use_container_width=True):
            st.session_state.practice_questions = []
            st.session_state.practice_answers = {}
            st.session_state.practice_submitted = False
            st.session_state.page = "단원별 학습"
            st.rerun()


# =========================================================
# 10. 오답노트
# =========================================================

elif st.session_state.page == "오답노트":

    st.title("📕 오답노트")

    wrong = st.session_state.wrong_questions

    if not wrong:
        st.success("아직 저장된 오답이 없습니다.")
        st.info("실전 모의고사에서 틀린 문제는 자동으로 저장됩니다.")

    else:

        st.metric("저장된 오답", f"{len(wrong)}문제")

        for i, item in enumerate(wrong):

            q = item["question"]
            selected = item.get("selected")

            with st.expander(f"{i+1}번 · {q['category']}"):

                st.write(q["question"])

                if selected is not None:
                    st.error(f"내가 선택한 답: {q['options'][selected]}")

                st.success(f"정답: {q['options'][q['answer']]}")
                st.info(q["explanation"])

        st.markdown("---")

        if st.button(
            "오답 문제 다시 풀기",
            type="primary",
            use_container_width=True
        ):

            st.session_state.practice_questions = [
                make_question_copy(item["question"], True)
                for item in wrong
            ]

            st.session_state.practice_answers = {}
            st.session_state.practice_submitted = False
            st.session_state.practice_mode = "오답 복습"
            st.session_state.page = "오답 복습 진행"
            st.rerun()


# =========================================================
# 11. 오답 복습 진행
# =========================================================

elif st.session_state.page == "오답 복습 진행":

    questions = st.session_state.practice_questions

    st.title("🔁 오답 다시 풀기")

    if not questions:
        st.info("다시 풀 오답이 없습니다.")
        st.stop()

    if not st.session_state.practice_submitted:

        for i, q in enumerate(questions):

            answer = show_question(
                q,
                i + 1,
                selected=st.session_state.practice_answers.get(i),
                key_prefix="wrong"
            )

            st.session_state.practice_answers[i] = answer
            st.markdown("---")

        if st.button("오답 복습 채점", type="primary"):
            st.session_state.practice_submitted = True
            st.rerun()

    else:

        result = calculate_result(
            questions,
            st.session_state.practice_answers
        )

        st.metric("복습 점수", f"{result['score']}점")

        for i, q in enumerate(questions):

            selected = st.session_state.practice_answers.get(i)

            with st.expander(f"{i+1}번 결과"):

                st.write(q["question"])

                if selected == q["answer"]:
                    st.success("정답")
                else:
                    st.error("오답")

                st.write(f"정답: {q['options'][q['answer']]}")
                st.info(q["explanation"])

        if st.button("오답노트로 돌아가기"):
            st.session_state.practice_questions = []
            st.session_state.practice_answers = {}
            st.session_state.practice_submitted = False
            st.session_state.page = "오답노트"
            st.rerun()


# =========================================================
# 12. 학습 분석
# =========================================================

elif st.session_state.page == "학습 분석":

    st.title("📊 학습 분석")

    history = st.session_state.history

    if not history:
        st.info("아직 시험 기록이 없습니다. 모의고사를 먼저 풀어보세요.")

    else:

        st.subheader("시험 기록")

        for i, record in enumerate(reversed(history)):

            with st.expander(
                f"{record['date']} · {record['title']} · {record['score']}점"
            ):
                st.write(f"점수: {record['score']}점")
                st.write(
                    f"정답: {record['correct']} / {record['total']}"
                )

        st.markdown("---")

        scores = [x["score"] for x in history]

        st.subheader("점수 변화")

        st.line_chart(scores)

        st.metric(
            "평균 점수",
            f"{sum(scores) / len(scores):.1f}점"
        )

        st.metric("최고 점수", f"{max(scores):.1f}점")

        st.metric("최근 점수", f"{scores[-1]:.1f}점")

    st.markdown("---")
    st.subheader("단원별 문제 수")

    category_counts = {
        category: sum(1 for q in QUESTIONS if q["category"] == category)
        for category in ["소스 조리", "육류 조리", "파스타 조리"]
    }

    st.bar_chart(category_counts)

    st.markdown("---")
    st.caption(
        "학습 분석과 오답 기록은 현재 브라우저 세션에 저장됩니다. "
        "앱을 새로 실행하거나 세션이 초기화되면 기록이 사라질 수 있습니다."
    )


# =========================================================
# 13. 하단 정보
# =========================================================

st.markdown("---")
st.caption(
    "양식조리 기말고사 대비 학습 앱 | 학습지 기반 문제은행"
)

