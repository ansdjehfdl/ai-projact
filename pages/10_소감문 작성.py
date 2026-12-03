

import streamlit as st
import streamlit.components.v1 as components

from google import genai
from google.genai import types

import base64
import re


# ==========================================
# 1. 페이지 기본 설정
# ==========================================

st.set_page_config(
    page_title="AI 소감문 작성기",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==========================================
# 2. 디자인 설정
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F7F9FC;
}

.main .block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

.title-box {
    background: linear-gradient(135deg, #243B55, #456B91);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.title-box h1 {
    color: white;
    font-size: 34px;
    font-weight: 800;
}

.title-box p {
    color: #E5EDF6;
    font-size: 16px;
}

.section-box {
    background: white;
    border: 1px solid #E6EAF0;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 15px;
}

.stButton > button {
    border-radius: 10px;
    min-height: 45px;
    font-weight: 600;
}

.stDownloadButton > button {
    border-radius: 10px;
    min-height: 45px;
    font-weight: 600;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E6EAF0;
    padding: 15px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. 키워드 30개
# ==========================================

keywords = [
    "1. 참여/접하게 된 계기",
    "2. 사전 기대감",
    "3. 첫인상과 분위기",
    "4. 기존의 고정관념",
    "5. 주제 선정의 이유",

    "6. 가장 인상 깊었던 장면/구절",
    "7. 새롭게 알게 된 사실",
    "8. 예상치 못했던 난관",
    "9. 문제 해결 과정",
    "10. 타인의 태도와 배움",
    "11. 오감으로 느낀 묘사",
    "12. 나만의 역할과 기여",
    "13. 감정의 변화 곡선",

    "14. 가치관의 변화",
    "15. 과거의 나에 대한 반성",
    "16. 핵심 메시지 도출",
    "17. 사회적/시대적 연결",
    "18. 장점과 강점의 발견",
    "19. 한계점과 보완할 점",
    "20. 감사한 마음",
    "21. 비판적 시각 (아쉬웠던 점)",
    "22. 다른 경험과의 비교",

    "23. 구체적인 실천 계획",
    "24. 진로 및 학업과의 연계",
    "25. 지속적인 관심 다짐",
    "26. 주변 사람들에게 추천하는 이유",
    "27. 나에게 주는 한 문장",
    "28. 비유적 표현을 활용한 요약",
    "29. 미래의 나에게 보내는 질문",
    "30. 여운을 남기는 마무리 문장"
]


keyword_descriptions = {
    1: "활동이나 교육을 처음 접하게 된 이유",
    2: "활동을 시작하기 전에 가졌던 기대와 목표",
    3: "현장이나 교육에서 느낀 첫인상",
    4: "경험하기 전 가지고 있던 생각이나 편견",
    5: "주제를 선택하게 된 특별한 배경",
    6: "기억에 남는 장면이나 인상 깊은 내용",
    7: "이번 경험으로 새롭게 습득한 지식",
    8: "활동 과정에서 경험한 어려움",
    9: "어려움을 해결하기 위해 노력한 과정",
    10: "다른 사람의 태도에서 배운 점",
    11: "현장에서 실제로 느낀 감각적인 경험",
    12: "활동에서 맡은 역할과 기여한 부분",
    13: "경험을 통해 달라진 감정",
    14: "경험 이후 변화한 가치관",
    15: "과거 자신의 생각이나 행동에 대한 반성",
    16: "경험이 전달한 가장 중요한 교훈",
    17: "경험과 사회 및 공동체의 관계",
    18: "새롭게 발견한 자신의 장점",
    19: "부족했던 점과 앞으로의 개선 방향",
    20: "기회를 제공한 사람들에 대한 감사",
    21: "활동에서 아쉬웠던 점과 개선 의견",
    22: "이전 경험과 비교했을 때의 차이",
    23: "앞으로 실천할 구체적인 행동",
    24: "자신의 진로 및 학업과의 연결",
    25: "앞으로 꾸준히 관심을 가지려는 의지",
    26: "다른 사람에게 추천하고 싶은 이유",
    27: "경험을 마친 자신에게 전하는 메시지",
    28: "비유를 활용한 경험의 정리",
    29: "미래의 자신에게 던지는 질문",
    30: "경험의 의미를 담은 마무리"
}


# ==========================================
# 4. Gemini API 설정
# ==========================================

def get_api_key():

    try:
        return st.secrets["gemini_api"]

    except Exception:
        return None


# ==========================================
# 5. 소감문 생성 함수
# ==========================================

def generate_review(
    education_name,
    target_length,
    selected_keywords,
    user_opinion
):

    api_key = get_api_key()

    if not api_key:
        raise ValueError(
            "Streamlit Secrets에서 gemini_api 설정을 확인해주세요."
        )

    client = genai.Client(api_key=api_key)

    keyword_text = "\n".join([
        f"- {keyword}: "
        f"{keyword_descriptions[int(keyword.split('.')[0])]}"
        for keyword in selected_keywords
    ])

    prompt = f"""
당신은 고등학생의 교육 활동 소감문 작성을 도와주는 전문적인 글쓰기 도우미입니다.

다음 조건을 반드시 지켜 소감문을 작성하세요.

[기본 정보]

교육명: {education_name}

목표 글자 수: {target_length}자 이상

[선택한 키워드]

{keyword_text}

[학생이 직접 작성한 간단한 소감]

{user_opinion if user_opinion.strip() else "별도로 입력된 내용은 없습니다."}


[작성 지침]

1. 고등학생이 직접 작성한 것처럼 자연스러운 존댓말을 사용하세요.

2. 문장 끝은 '~했습니다', '~느꼈습니다',
   '~배웠습니다', '~생각하게 되었습니다' 등을 활용하세요.

3. 학교 과제에 활용할 수 있도록 구체적이고
   깊이 있는 성찰을 담으세요.

4. 선택된 키워드를 모두 빠짐없이 반영하세요.

5. 각각의 키워드를 단순히 나열하지 말고,
   키워드에 해당하는 내용을 구체적으로 확장하세요.

6. 키워드별 내용은 자연스럽게 연결하여
   하나의 완성된 소감문으로 작성하세요.

7. 서론, 본론, 결론의 흐름이 명확해야 합니다.

8. 서론에서는 참여 계기와 기대를,
   본론에서는 경험과 배움을,
   결론에서는 성찰과 향후 실천 계획을
   자연스럽게 다루세요.

9. 교육 활동과 학생의 진로 및 학업을
   연결할 수 있는 부분은 구체적으로 작성하세요.

10. 단순한 감상보다 자신의 생각과 행동이
    어떻게 변화했는지를 중요하게 다루세요.

11. 지나치게 어려운 전문용어와 인위적인 표현을
    사용하지 마세요.

12. 같은 표현을 반복하지 말고 문장을 다양하게 구성하세요.

13. 학생이 제공하지 않은 구체적인 경험, 대화,
    인물의 행동, 활동 성과, 감각적 경험 등을
    사실인 것처럼 지어내지 마세요.

14. 제공된 정보가 부족한 부분은 일반적인 성찰과
    배움의 형태로 자연스럽게 작성하세요.

15. 선택된 키워드 중 실제 경험 정보가 부족한 항목도
    누락하지 말고, 확인되지 않은 사실을 만들어내지
    않는 범위에서 의미 있게 반영하세요.

16. 전체 글자 수는 공백과 줄바꿈을 포함하여
    최소 {target_length}자 이상을 목표로 작성하세요.
    글자 수를 채우기 위해 같은 내용을 반복하지 마세요.

[출력 형식]

- 소감문 본문만 출력하세요.
- 별도의 작성 설명이나 AI 안내 문구는 출력하지 마세요.
- 불필요한 번호나 키워드 목록을 넣지 마세요.
- 제목은 작성하지 않아도 됩니다.
- 자연스러운 문단 구분을 사용하세요.
"""

    try:

        with client:

            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.7,
                    max_output_tokens=min(
                        12000,
                        max(2048, target_length * 3)
                    )
                )
            )

            result = response.text

            if not result or not result.strip():
                raise ValueError("AI가 빈 결과를 반환했습니다.")

            result = result.strip()

            # 목표 글자 수보다 짧으면 추가 확장
            if len(result) < target_length:

                expand_prompt = f"""
다음 소감문을 수정하고 확장해주세요.

목표 글자 수: 최소 {target_length}자
현재 글자 수: {len(result)}자

조건:
- 기존 소감문의 핵심 내용을 유지하세요.
- 선택된 키워드의 내용이 빠지지 않도록 하세요.
- 실제로 제공되지 않은 경험을 만들어내지 마세요.
- 고등학생의 자연스러운 존댓말을 유지하세요.
- 반복적인 문장으로 글자 수를 채우지 마세요.
- 구체적인 성찰과 배움의 내용을 자연스럽게 확장하세요.
- 최종 소감문 본문만 출력하세요.

[기존 소감문]

{result}
"""

                response2 = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=expand_prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.5,
                        max_output_tokens=min(
                            12000,
                            max(2048, target_length * 3)
                        )
                    )
                )

                if response2.text and response2.text.strip():
                    expanded = response2.text.strip()

                    if len(expanded) > len(result):
                        result = expanded

        return result

    except Exception:
        raise


# ==========================================
# 6. 복사 버튼
# ==========================================

def copy_button(text):

    encoded = base64.b64encode(
        text.encode("utf-8")
    ).decode("ascii")

    html = f"""
    <div style="width:100%;">
        <button id="copyBtn"
        style="
            width:100%;
            height:45px;
            border:none;
            border-radius:10px;
            background:#263F5B;
            color:white;
            font-size:15px;
            font-weight:600;
            cursor:pointer;
        ">
        📋 소감문 복사하기
        </button>
        <div id="copyStatus"
        style="text-align:center; margin-top:7px;
        font-size:13px; color:#27845D;">
        </div>
    </div>

    <script>

    const encoded = "{encoded}";

    document.getElementById("copyBtn").onclick = async function() {{

        const binary = atob(encoded);
        const bytes = Uint8Array.from(
            binary,
            c => c.charCodeAt(0)
        );

        const text = new TextDecoder().decode(bytes);

        try {{

            await navigator.clipboard.writeText(text);

            document.getElementById("copyStatus").innerText =
                "소감문이 복사되었습니다.";

        }} catch (error) {{

            const textarea = document.createElement("textarea");
            textarea.value = text;
            document.body.appendChild(textarea);
            textarea.select();

            const success = document.execCommand("copy");

            textarea.remove();

            document.getElementById("copyStatus").innerText =
                success ? "소감문이 복사되었습니다." :
                "복사에 실패했습니다. 직접 복사해주세요.";

        }}

    }};

    </script>
    """

    components.html(html, height=75)


# ==========================================
# 7. 화면 제목
# ==========================================

st.markdown("""
<div class="title-box">

    <h1>📝 AI 소감문 작성기</h1>

    <p>
    Gemini AI를 활용하여 나의 경험과 생각을
    완성도 높은 소감문으로 만들어보세요.
    </p>

</div>
""", unsafe_allow_html=True)


# ==========================================
# 8. 기본 정보 입력
# ==========================================

st.markdown("## 01. 기본 정보")

education_name = st.text_input(
    "교육명",
    placeholder="예: 인공지능 윤리 교육, 진로 특강, 안전 교육"
)

target_length = st.number_input(
    "원하는 최소 글자 수",
    min_value=100,
    max_value=5000,
    value=1000,
    step=100
)

st.caption(
    "※ 글자 수는 공백과 줄바꿈을 포함하여 계산합니다. "
    "입력한 글자 수는 최소 기준입니다."
)


# ==========================================
# 9. 키워드 선택
# ==========================================

st.markdown("---")
st.markdown("## 02. 소감문 키워드 선택")

st.info(
    "총 30개의 키워드 중 최소 5개, 최대 20개를 선택해주세요."
)

selected_keywords = st.multiselect(
    "소감문에 포함할 키워드를 선택하세요.",
    options=keywords,
    max_selections=20,
    placeholder="키워드를 선택해주세요."
)

selected_count = len(selected_keywords)

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "선택한 키워드",
        f"{selected_count}개"
    )

with col2:
    st.metric(
        "선택 가능한 범위",
        "5~20개"
    )

if selected_count < 5:
    st.warning(
        f"키워드를 {5 - selected_count}개 더 선택해주세요."
    )

elif selected_count > 20:
    st.error("키워드는 최대 20개까지 선택할 수 있습니다.")

else:
    st.success("키워드 선택이 완료되었습니다.")

with st.expander("선택한 키워드 확인"):

    if selected_keywords:
        for keyword in selected_keywords:
            number = int(keyword.split(".")[0])

            st.write(
                f"**{keyword}** — "
                f"{keyword_descriptions[number]}"
            )
    else:
        st.write("아직 선택한 키워드가 없습니다.")


# ==========================================
# 10. 직접 소감 입력
# ==========================================

st.markdown("---")
st.markdown("## 03. 나의 간단한 소감")

user_opinion = st.text_area(
    "교육을 듣고 느낀 점이나 기억에 남는 내용을 적어주세요. (선택)",
    placeholder="""
예시)

이번 교육을 통해 평소에 잘 몰랐던 내용을 새롭게 알게 되었다.
특히 실제 사례를 통해 설명해주신 부분이 기억에 남았다.
앞으로 배운 내용을 학교생활에서도 활용하고 싶다.
""",
    height=180
)

st.caption(
    "간단한 내용만 입력해도 됩니다. "
    "직접 입력한 경험을 중심으로 소감문을 확장합니다."
)


# ==========================================
# 11. 소감문 생성
# ==========================================

st.markdown("---")
st.markdown("## 04. 소감문 생성")

if "generated_review" not in st.session_state:
    st.session_state.generated_review = ""

if "edited_review" not in st.session_state:
    st.session_state.edited_review = ""


col1, col2 = st.columns(2)

with col1:
    generate_clicked = st.button(
        "✨ 소감문 작성하기",
        use_container_width=True,
        type="primary"
    )

with col2:
    regenerate_clicked = st.button(
        "🔄 다시 생성하기",
        use_container_width=True,
        disabled=not bool(st.session_state.generated_review)
    )


if generate_clicked or regenerate_clicked:

    if not education_name.strip():

        st.error("교육명을 입력해주세요.")

    elif selected_count < 5 or selected_count > 20:

        st.error("키워드는 최소 5개, 최대 20개 선택해야 합니다.")

    else:

        try:

            with st.spinner(
                "Gemini AI가 소감문을 작성하고 있습니다..."
            ):

                result = generate_review(
                    education_name=education_name,
                    target_length=int(target_length),
                    selected_keywords=selected_keywords,
                    user_opinion=user_opinion
                )

                st.session_state.generated_review = result
                st.session_state.edited_review = result

            st.success("소감문 작성이 완료되었습니다!")

        except ValueError as e:

            st.error(str(e))

        except Exception as e:

            st.error(
                "소감문 생성 중 오류가 발생했습니다."
            )

            st.warning(
                f"오류 유형: {type(e).__name__}\n\n"
                "API 키, 모델 사용 가능 여부, "
                "API 사용량 및 인터넷 연결을 확인해주세요."
            )


# ==========================================
# 12. 결과 표시
# ==========================================

if st.session_state.generated_review:

    st.markdown("---")
    st.markdown("## 05. 완성된 소감문")

    edited_review = st.text_area(
        "소감문 (직접 수정할 수 있습니다.)",
        key="edited_review",
        height=450
    )

    current_length = len(edited_review)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "현재 글자 수",
            f"{current_length:,}자"
        )

    with col2:
        st.metric(
            "목표 글자 수",
            f"{int(target_length):,}자 이상"
        )

    with col3:

        if current_length >= target_length:

            st.metric(
                "글자 수 달성",
                "달성"
            )

        else:

            st.metric(
                "추가 필요",
                f"{target_length - current_length:,}자"
            )

    if current_length >= target_length:
        st.success("목표 글자 수를 달성했습니다.")

    else:
        st.warning(
            "현재 소감문이 목표 글자 수보다 짧습니다. "
            "필요한 내용을 추가하거나 다시 생성해주세요."
        )

    st.markdown("### 결과물 저장")

    col1, col2 = st.columns(2)

    with col1:

        copy_button(edited_review)

    with col2:

        st.download_button(
            label="📥 TXT 파일 다운로드",
            data=edited_review,
            file_name="소감문.txt",
            mime="text/plain",
            use_container_width=True
        )


# ==========================================
# 13. 하단 안내
# ==========================================

st.markdown("---")

st.markdown("""
<div style="text-align:center; color:#8793A1;
font-size:13px; padding:15px;">

AI 소감문 작성기<br>
Gemini AI 기반 교육 활동 소감문 작성 서비스

</div>
""", unsafe_allow_html=True)
