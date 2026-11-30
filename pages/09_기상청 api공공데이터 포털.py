
import streamlit as st
import requests
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from urllib.parse import unquote

# ==========================================
# 1. 기본 설정
# ==========================================

st.set_page_config(
    page_title="오늘의 날씨",
    page_icon="☀️",
    layout="wide"
)

KST = ZoneInfo("Asia/Seoul")

# 전국 주요 도시와 기상청 격자 좌표
CITIES = {
    "서울특별시": (60, 127, "서울"),
    "부산광역시": (98, 76, "부산"),
    "대구광역시": (89, 90, "대구"),
    "인천광역시": (55, 124, "인천"),
    "광주광역시": (58, 74, "광주"),
    "대전광역시": (67, 100, "대전"),
    "울산광역시": (102, 84, "울산"),
    "세종특별자치시": (66, 103, "세종"),
    "수원시": (60, 121, "경기"),
    "춘천시": (73, 134, "강원"),
    "강릉시": (92, 131, "강원"),
    "청주시": (69, 107, "충북"),
    "전주시": (63, 89, "전북"),
    "목포시": (50, 67, "전남"),
    "포항시": (102, 94, "경북"),
    "창원시": (90, 77, "경남"),
    "제주시": (52, 38, "제주")
}

BASE_URL = (
    "https://apis.data.go.kr/1360000/"
    "VilageFcstInfoService_2.0"
)

AIR_URL = (
    "https://apis.data.go.kr/B552584/"
    "ArpltnInforInqireSvc/getCtprvnRltmMesureDnsty"
)


# ==========================================
# 2. 디자인 CSS
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #F5FAFF;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

.main-title {
    font-size: 35px;
    font-weight: 800;
    color: #193B59;
}

.sub-title {
    color: #7791A8;
    font-size: 15px;
}

.weather-card {
    background: linear-gradient(135deg, #DFF1FF, #B9E1FF);
    border-radius: 24px;
    padding: 32px;
    color: #174D78;
    text-align: center;
    margin-top: 15px;
    margin-bottom: 20px;
}

.temperature {
    font-size: 76px;
    font-weight: 800;
    line-height: 1.2;
}

.weather-status {
    font-size: 23px;
    font-weight: 600;
}

.weather-detail {
    font-size: 17px;
    margin-top: 15px;
}

.info-card {
    background: white;
    border: 1px solid #E1EDF7;
    border-radius: 16px;
    padding: 18px;
    text-align: center;
    min-height: 105px;
}

.info-name {
    color: #8196AA;
    font-size: 14px;
}

.info-value {
    color: #244D70;
    font-size: 23px;
    font-weight: 700;
    margin-top: 8px;
}

.section-title {
    color: #244D70;
    font-size: 23px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 12px;
}

div[data-testid="stDataFrame"] {
    border-radius: 14px;
}

div[data-testid="stSelectbox"] {
    background: white;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. API 키
# ==========================================

try:
    KMA_KEY = unquote(str(st.secrets["kma_api"]).strip())
except Exception:
    st.error(
        "기상청 API 키를 찾을 수 없습니다. "
        "Streamlit Secrets에 kma_api를 등록해주세요."
    )
    st.stop()

AIR_KEY = ""
try:
    AIR_KEY = unquote(
        str(st.secrets["airkorea_api"]).strip()
    )
except Exception:
    pass


# ==========================================
# 4. API 공통 함수
# ==========================================

def api_request(url, params):
    params["serviceKey"] = KMA_KEY if url.startswith(BASE_URL) else AIR_KEY

    try:
        response = requests.get(
            url,
            params=params,
            timeout=15
        )
        response.raise_for_status()

        data = response.json()

        header = data.get("response", {}).get("header", {})

        if header.get("resultCode") != "00":
            raise ValueError(
                header.get("resultMsg", "API 응답 오류")
            )

        return data["response"]["body"]["items"]["item"]

    except requests.exceptions.Timeout:
        raise RuntimeError("API 응답 시간이 초과되었습니다.")

    except requests.exceptions.RequestException:
        raise RuntimeError("API 서버에 연결할 수 없습니다.")

    except (ValueError, KeyError, TypeError):
        raise RuntimeError(
            "API 데이터를 읽을 수 없습니다. 인증키와 API 응답을 확인해주세요."
        )


# ==========================================
# 5. 기상청 발표시간 계산
# ==========================================

def get_nx_time():
    now = datetime.now(KST)

    # 초단기실황은 매시 정각 자료
    check = now - timedelta(minutes=10)
    return check.strftime("%Y%m%d"), check.strftime("%H00")


def get_fcst_base():
    now = datetime.now(KST)

    # 예보 발표시간
    base_hours = [2, 5, 8, 11, 14, 17, 20, 23]

    check = now - timedelta(minutes=10)

    for hour in reversed(base_hours):
        if check.hour >= hour:
            base = check.replace(
                hour=hour,
                minute=0,
                second=0,
                microsecond=0
            )
            return base.strftime("%Y%m%d"), base.strftime("%H00")

    previous = check.date() - timedelta(days=1)
    return previous.strftime("%Y%m%d"), "2300"


# ==========================================
# 6. 현재 날씨 조회
# ==========================================

@st.cache_data(ttl=600, show_spinner=False)
def get_current_weather(nx, ny):

    base_date, base_time = get_nx_time()

    items = api_request(
        BASE_URL + "/getUltraSrtNcst",
        {
            "pageNo": 1,
            "numOfRows": 100,
            "dataType": "JSON",
            "base_date": base_date,
            "base_time": base_time,
            "nx": nx,
            "ny": ny
        }
    )

    result = {}

    for item in items:
        result[item["category"]] = item["obsrValue"]

    return result


# ==========================================
# 7. 3일 예보 조회
# ==========================================

@st.cache_data(ttl=600, show_spinner=False)
def get_forecast(nx, ny):

    base_date, base_time = get_fcst_base()

    items = api_request(
        BASE_URL + "/getVilageFcst",
        {
            "pageNo": 1,
            "numOfRows": 1000,
            "dataType": "JSON",
            "base_date": base_date,
            "base_time": base_time,
            "nx": nx,
            "ny": ny
        }
    )

    forecast = {}

    for item in items:
        date = item["fcstDate"]
        time = item["fcstTime"]
        category = item["category"]
        value = item["fcstValue"]

        if date not in forecast:
            forecast[date] = {}

        if time not in forecast[date]:
            forecast[date][time] = {}

        forecast[date][time][category] = value

    return forecast


# ==========================================
# 8. 날씨 상태 변환
# ==========================================

def get_weather_status(sky, pty):

    pty = str(pty)
    sky = str(sky)

    if pty == "1":
        return "🌧️", "비"
    elif pty == "2":
        return "🌨️", "비 또는 눈"
    elif pty == "3":
        return "❄️", "눈"
    elif pty == "4":
        return "🌦️", "소나기"
    elif pty == "5":
        return "🌦️", "빗방울"
    elif pty == "6":
        return "🌨️", "빗방울과 눈날림"
    elif pty == "7":
        return "❄️", "눈날림"

    if sky == "1":
        return "☀️", "맑음"
    elif sky == "3":
        return "⛅", "구름 많음"
    elif sky == "4":
        return "☁️", "흐림"

    return "🌤️", "정보 없음"


# ==========================================
# 9. 최고 / 최저기온
# ==========================================

def get_min_max(forecast, today):

    day_data = forecast.get(today, {})

    min_temp = None
    max_temp = None

    for values in day_data.values():

        if "TMN" in values:
            min_temp = values["TMN"]

        if "TMX" in values:
            max_temp = values["TMX"]

    # TMN / TMX가 아직 발표되지 않은 경우
    if min_temp is None or max_temp is None:

        temps = []

        for values in day_data.values():
            if "TMP" in values:
                try:
                    temps.append(float(values["TMP"]))
                except ValueError:
                    pass

        if temps:
            if min_temp is None:
                min_temp = str(min(temps))

            if max_temp is None:
                max_temp = str(max(temps))

    return min_temp, max_temp


# ==========================================
# 10. 시간대별 예보
# ==========================================

def get_time_forecast(day_data, target_hour):

    if not day_data:
        return None

    candidates = []

    for time, values in day_data.items():

        hour = int(time[:2])

        # 시간대에 맞는 자료만 사용
        if "TMP" not in values:
            continue

        candidates.append(
            (abs(hour - target_hour), hour, values)
        )

    if not candidates:
        return None

    candidates.sort(key=lambda x: (x[0], x[1]))

    return candidates[0][2]


def format_rain(value):

    if value is None:
        return "자료 없음"

    if value == "강수없음":
        return "0mm"

    return value


# ==========================================
# 11. 미세먼지 조회
# ==========================================

@st.cache_data(ttl=1800, show_spinner=False)
def get_air_quality(sido):

    if not AIR_KEY:
        return None

    params = {
        "pageNo": 1,
        "numOfRows": 100,
        "returnType": "json",
        "sidoName": sido,
        "ver": "1.0"
    }

    try:
        params["serviceKey"] = AIR_KEY

        response = requests.get(
            AIR_URL,
            params=params,
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        items = data.get(
            "response", {}
        ).get(
            "body", {}
        ).get(
            "items", []
        )

        valid = [
            item for item in items
            if item.get("pm10Value", "-") not in ["-", ""]
        ]

        if not valid:
            return None

        pm10_values = [
            int(item["pm10Value"])
            for item in valid
            if item["pm10Value"].isdigit()
        ]

        pm25_values = [
            int(item["pm25Value"])
            for item in valid
            if item.get("pm25Value", "").isdigit()
        ]

        pm10 = (
            round(sum(pm10_values) / len(pm10_values))
            if pm10_values else None
        )

        pm25 = (
            round(sum(pm25_values) / len(pm25_values))
            if pm25_values else None
        )

        return pm10, pm25

    except Exception:
        return None


def dust_grade(value, fine=False):

    if value is None:
        return "자료 없음"

    if fine:
        if value <= 15:
            return "좋음"
        elif value <= 35:
            return "보통"
        elif value <= 75:
            return "나쁨"
        return "매우 나쁨"

    if value <= 30:
        return "좋음"
    elif value <= 80:
        return "보통"
    elif value <= 150:
        return "나쁨"

    return "매우 나쁨"


# ==========================================
# 12. 화면 제목
# ==========================================

st.markdown(
    '<div class="main-title">☀️ 오늘의 날씨</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    '기상청 데이터를 활용한 전국 날씨 예보 서비스'
    '</div>',
    unsafe_allow_html=True
)

st.write("")


# ==========================================
# 13. 지역 선택
# ==========================================

city = st.selectbox(
    "📍 날씨를 확인할 지역을 선택하세요.",
    list(CITIES.keys())
)

nx, ny, sido = CITIES[city]

now = datetime.now(KST)

st.caption(
    f"기준 시각: {now.strftime('%Y년 %m월 %d일 %H:%M')}"
)


# ==========================================
# 14. 날씨 데이터 불러오기
# ==========================================

try:

    with st.spinner("날씨 정보를 불러오는 중입니다..."):

        current = get_current_weather(nx, ny)
        forecast = get_forecast(nx, ny)

    # 현재 기온
    temp = current.get("T1H", "--")

    # 현재 하늘 상태
    sky = "1"
    pty = "0"

    today = now.strftime("%Y%m%d")

    # 현재 상태는 초단기실황의 PTY를 우선 활용하고,
    # SKY는 초단기예보 자료가 있으면 활용
    today_data = forecast.get(today, {})

    future_times = sorted(today_data.keys())

    if future_times:
        closest_time = min(
            future_times,
            key=lambda t: abs(
                int(t[:2]) * 60 + int(t[2:])
                - now.hour * 60 - now.minute
            )
        )

        sky = today_data[closest_time].get("SKY", "1")
        pty = current.get("PTY", "0")

    icon, status = get_weather_status(sky, pty)

    min_temp, max_temp = get_min_max(
        forecast, today
    )

    if min_temp is None:
        min_text = "자료 없음"
    else:
        min_text = f"{min_temp}°"

    if max_temp is None:
        max_text = "자료 없음"
    else:
        max_text = f"{max_temp}°"

    # ======================================
    # 15. 메인 날씨 카드
    # ======================================

    st.markdown(
        f"""
        <div class="weather-card">
            <div style="font-size:20px;font-weight:600;">
                {city}
            </div>
            <div style="font-size:65px;margin:12px;">
                {icon}
            </div>
            <div class="temperature">
                {temp}°
            </div>
            <div class="weather-status">
                {status}
            </div>
            <div class="weather-detail">
                최고 {max_text}
                &nbsp;&nbsp; | &nbsp;&nbsp;
                최저 {min_text}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ======================================
    # 16. 3일 예보
    # ======================================

    st.markdown(
        '<div class="section-title">'
        '📅 3일간 날씨 예보'
        '</div>',
        unsafe_allow_html=True
    )

    # 오전 / 점심 / 저녁 대표 시간
    periods = [
        ("아침", 9),
        ("점심", 12),
        ("저녁", 18)
    ]

    rows = []

    for offset in range(3):

        date_obj = now.date() + timedelta(days=offset)
        date_key = date_obj.strftime("%Y%m%d")

        day_data = forecast.get(date_key, {})

        row = {
            "날짜": (
                "오늘" if offset == 0
                else "내일" if offset == 1
                else "모레"
            ),
            "일자": date_obj.strftime("%m/%d")
        }

        for period_name, target_hour in periods:

            values = get_time_forecast(
                day_data, target_hour
            )

            if values is None:
                row[period_name] = "자료 없음"
                continue

            temp_value = values.get("TMP", "--")
            sky_value = values.get("SKY", "1")
            pty_value = values.get("PTY", "0")

            weather_icon, weather_name = get_weather_status(
                sky_value, pty_value
            )

            pop = values.get("POP", "-")
            rain = format_rain(values.get("PCP"))
            humidity = values.get("REH", "-")
            wind = values.get("WSD", "-")

            row[period_name] = (
                f"{weather_icon} {temp_value}° "
                f"({weather_name})\n"
                f"강수확률 {pop}%"
            )

            row[period_name + "_상세"] = (
                f"강수량: {rain} | "
                f"습도: {humidity}% | "
                f"풍속: {wind}m/s"
            )

        rows.append(row)

    import pandas as pd

    df = pd.DataFrame(rows)

    # 표에 표시할 정보
    display_df = df[
        ["날짜", "일자", "아침", "점심", "저녁"]
    ].copy()

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )

    # 시간대별 상세 정보
    st.markdown(
        '<div class="section-title">'
        '🌧️ 시간대별 상세 정보'
        '</div>',
        unsafe_allow_html=True
    )

    for row in rows:

        with st.expander(
            f"{row['날짜']} ({row['일자']}) 상세 예보"
        ):

            for period_name, _ in periods:

                st.markdown(f"**{period_name}**")

                detail = row.get(
                    period_name + "_상세",
                    "자료 없음"
                )

                st.write(detail)

    # ======================================
    # 17. 강수 / 습도 / 풍속 정보
    # ======================================

    st.markdown(
        '<div class="section-title">'
        '🌤️ 현재 기상 정보'
        '</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "강수량",
            format_rain(current.get("RN1"))
        )

    with col2:
        st.metric(
            "습도",
            f"{current.get('REH', '--')}%"
        )

    with col3:
        st.metric(
            "풍속",
            f"{current.get('WSD', '--')} m/s"
        )

    # ======================================
    # 18. 미세먼지
    # ======================================

    st.markdown(
        '<div class="section-title">'
        '🍃 미세먼지 정보'
        '</div>',
        unsafe_allow_html=True
    )

    if not AIR_KEY:

        st.info(
            "미세먼지 정보를 사용하려면 "
            "에어코리아 API 키를 추가해주세요. "
            "기상청 API 키와 별도입니다."
        )

    else:

        air = get_air_quality(sido)

        if air is None:

            st.warning(
                "현재 해당 지역의 미세먼지 정보를 "
                "가져오지 못했습니다."
            )

        else:

            pm10, pm25 = air

            a, b = st.columns(2)

            with a:
                st.metric(
                    "미세먼지 (PM10)",
                    f"{pm10} μg/m³" if pm10 is not None else "자료 없음",
                    dust_grade(pm10)
                )

            with b:
                st.metric(
                    "초미세먼지 (PM2.5)",
                    f"{pm25} μg/m³" if pm25 is not None else "자료 없음",
                    dust_grade(pm25, True)
                )

    # ======================================
    # 19. 안내
    # ======================================

    st.divider()

    st.caption(
        "자료 제공: 기상청 단기예보 조회서비스 / "
        "한국환경공단 에어코리아"
    )

    st.caption(
        "예보는 발표 시각과 지역에 따라 "
        "실제 날씨와 차이가 발생할 수 있습니다."
    )

except Exception as e:

    st.error("날씨 정보를 불러오지 못했습니다.")

    st.warning(str(e))

    st.info(
        "API 인증키, 활용 신청 상태, "
        "기상청 API 응답 상태를 확인해주세요."
    )


# ==========================================
# 20. 새로고침
# ==========================================

if st.button("🔄 날씨 정보 새로고침", use_container_width=True):

    st.cache_data.clear()
    st.rerun()
