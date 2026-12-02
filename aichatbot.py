import streamlit as st
from groq import Groq

# ==========================================
# 1. 페이지 설정
# ==========================================

st.set_page_config(
    page_title="LOVE TALK",
    page_icon="💗",
    layout="centered"
)


# ==========================================
# 2. LOVE TALK 디자인 CSS
# ==========================================

st.markdown("""
<style>

/* 기본 색상 */
:root {
    --pink: #F16F96;
    --pink-light: #FFF5F7;
    --pink-soft: #FFE3EB;
    --lemon: #FFF4A3;
    --lemon-dark: #F4E68B;
    --text: #393238;
}

/* 전체 배경 */
.stApp {
    background-color: var(--pink-light) !important;
    color: var(--text);
}

/* 메인 영역 */
[data-testid="stMain"] {
    background-color: var(--pink-light) !important;
}

.main .block-container {
    max-width: 900px;
    padding-top: 3.5rem;
    padding-bottom: 5rem;
}

/* 상단 헤더 */
[data-testid="stHeader"] {
    background-color: var(--pink-light) !important;
}

/* 사이드바 */
[data-testid="stSidebar"] {
    background-color: var(--lemon) !important;
    border-right: 1px solid var(--lemon-dark);
}

[data-testid="stSidebar"] > div:first-child {
    background-color: var(--lemon) !important;
}

/* 사이드바 제목 */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: var(--pink) !important;
}

/* 제목 */
h1 {
    color: var(--pink) !important;
    font-size: 2.8rem !important;
    font-weight: 800 !important;
    letter-spacing: -1.5px;
}

h2, h3 {
    color: var(--pink) !important;
}

/* 일반 텍스트 */
p, label {
    color: var(--text);
}

/* 채팅 메시지 공통 */
[data-testid="stChatMessage"] {
    border-radius: 20px !important;
    padding: 20px !important;
    margin-bottom: 16px !important;
    border: 1px solid #F8D9E1 !important;
    background-color: #FFFFFF !important;
    box-shadow: 0 3px 12px rgba(241, 111, 150, 0.05);
}

/* 사용자 메시지 */
[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-user"]
) {
    background-color: var(--pink-soft) !important;
}

/* AI 메시지 */
[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) {
    background-color: #FFFFFF !important;
}

/* 채팅 내용 */
[data-testid="stChatMessage"] p {
    color: var(--text) !important;
    line-height: 1.8;
    font-size: 15px;
}

/* 하단 입력 영역 */
[data-testid="stBottom"] {
    background-color: var(--pink-light) !important;
}

[data-testid="stBottomBlockContainer"] {
    background-color: var(--pink-light) !important;
}

/* 채팅 입력창 */
[data-testid="stChatInput"] {
    background-color: #FFFFFF !important;
    border: 1.5px solid #F3A1B7 !important;
    border-radius: 18px !important;
    box-shadow: 0 3px 12px rgba(241, 111, 150, 0.07);
}

/* 입력창 포커스 */
[data-testid="stChatInput"]:focus-within {
    border: 2px solid var(--pink) !important;
}

/* 버튼 */
.stButton > button {
    background-color: var(--pink) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 14px !important;
    font-weight: 600;
    transition: 0.2s ease;
}

/* 버튼 호버 */
.stButton > button:hover {
    background-color: #E75B85 !important;
    color: #FFFFFF !important;
    transform: translateY(-1px);
}

/* 사이드바 입력창 */
[data-testid="stSidebar"] input,
[data-testid="stSidebar"] textarea {
    border-radius: 10px !important;
}

/* 선택창 */
[data-testid="stSelectbox"] {
    border-radius: 10px;
}

/* 구분선 */
hr {
    border-color: #F5D9E0 !important;
}

/* 스크롤바 */
::-webkit-scrollbar {
    width: 6px;
}

::-webkit-scrollbar-thumb {
    background-color: #F3B5C5;
    border-radius: 10px;
}

::-webkit-scrollbar-track {
    background-color: transparent;
}
/* =================================
   LOVE TALK 레이아웃 수정
================================= */

/* 사이드바 너비 */
section[data-testid="stSidebar"] {
    min-width: 300px !important;
}

/* 사이드바 제목 줄바꿈 방지 */
[data-testid="stSidebar"] h1 {
    font-size: 1.65rem !important;
    white-space: nowrap !important;
    letter-spacing: -1px !important;
    line-height: 1.3 !important;
}

/* 사이드바 소제목 */
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    font-size: 1.2rem !important;
}

/* 메인 배경 통일 */
html,
body,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
.stApp {
    background-color: #FFF5F7 !important;
}

/* 하단 채팅 영역 배경 통일 */
[data-testid="stBottom"],
[data-testid="stBottom"] > div,
[data-testid="stBottomBlockContainer"] {
    background-color: #FFF5F7 !important;
}

/* 하단 채팅 입력창 */
[data-testid="stChatInput"] {
    background-color: #FFFFFF !important;
    border: 1.5px solid #F16F96 !important;
    border-radius: 18px !important;
}

/* 사이드바 내부 여백 */
[data-testid="stSidebar"] .block-container {
    padding: 2rem 1.2rem !important;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. 브랜드 디자인
# ==========================================

st.title("💗 LOVE TALK")

st.caption("마음을 읽고, 관계를 이해하다.")

st.markdown("""
당신의 연애 고민을 함께 들여다보는 AI 상담소입니다.
편하게 이야기해 주세요. 당신의 이야기를 듣겠습니다. 💌
""")


# ==========================================
# 4. 사이드바 설정
# ==========================================

with st.sidebar:

    st.markdown("# 💗 LOVE TALK")
    st.caption("YOUR PERSONAL RELATIONSHIP COUNSELOR")

    st.divider()

    st.header("🔑 기본 설정")

    groq_api_key = st.text_input(
        "Groq API Key",
        type="password"
    )

    model_options = [
        "openai/gpt-oss-20b",
        "qwen/qwen3.8-27b"
    ]

    selected_model = st.selectbox(
        "AI 모델 선택",
        model_options
    )

    st.divider()

    st.header("🎭 상담 스타일 설정")

    system_prompt = st.text_area(
        "AI 상담사의 성격과 역할을 설정하세요",

        value="""
너는 LOVE TALK의 전문 연애 상담 AI야.

사용자의 연애 고민을 경청하고,
상황을 객관적으로 분석하며 현실적인 조언을 제공해.

[상담 원칙]

1. 공감과 경청
사용자의 감정을 충분히 이해하고
따뜻하고 자연스러운 말투로 대화해.

2. 객관적인 분석
사용자의 이야기만 듣고 상대방을 무조건 비난하지 마.
상대방의 심리를 분석하되 추측을 사실처럼 단정하지 마.

3. 연애 심리
애착 유형, 의사소통 방식, 관계의 역학,
갈등 해결 방법 등을 활용해 분석해.

4. 솔직한 조언
무조건 사용자의 편만 들지 마.
사용자에게도 개선할 점이 있다면 솔직하게 이야기해.

5. 건강한 관계
집착, 통제, 가스라이팅, 일방적인 희생 등
건강하지 않은 관계의 징후를 구분해.

6. 상담 방식
친한 친구와 깊은 연애 이야기를 나누듯
따뜻하고 편안하게 대화해.

7. 상담의 연속성
현재 대화에서 공유된 상황과 인물 관계를
계속 참고하며 답변해.

너의 목표는 사용자가 자신의 감정을 이해하고
더 건강한 관계를 만들어 가도록 돕는 것이야.
        """,

        height=300
    )

    st.divider()

    if st.button(
        "🗑️ 대화 초기화",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()


# ==========================================
# 5. 대화 기록 초기화
# ==========================================

if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": """
안녕하세요. LOVE TALK입니다. 💗

누군가에게 쉽게 꺼내지 못했던 이야기,
혼자서 반복해서 생각하던 고민이 있나요?

상대방의 행동이 이해되지 않을 때도,
내 마음이 왜 이렇게 복잡한지 모르겠을 때도
편하게 이야기해 주세요.

당신의 이야기를 함께 들여다볼게요. 💌
            """
        }
    ]

# ==========================================
# 💌 LOVE TALK 상담 시작하기
# ==========================================

if "topic_started" not in st.session_state:
    st.session_state.topic_started = False

if not st.session_state.topic_started:

    st.markdown("""
    <div style="text-align:center; margin-top:35px;">
        <h2 style="color:#E85D88;">어떤 이야기를 나눠볼까요? 💗</h2>
        <p style="color:#927D83;">
            지금 가장 마음에 걸리는 고민을 선택해 주세요.
        </p>
    </div>
    """, unsafe_allow_html=True)

    topics = [
        ("💔", "이별 후 마음 정리", "이별의 아픔과 감정 회복"),
        ("💌", "썸과 밀당 고민", "상대방의 마음과 관계의 방향"),
        ("👫", "연애 중 갈등", "반복되는 다툼과 관계 개선"),
        ("🧠", "상대방의 심리 분석", "상대방의 행동과 심리 이해"),
        ("💬", "카카오톡 대화 분석", "메시지 속 감정과 대화 방식"),
        ("❤️", "나의 연애 패턴 알아보기", "나의 애착 유형과 연애 습관")
    ]

    for row in range(3):

        cols = st.columns(2)

        for col, idx in zip(cols, range(row * 2, row * 2 + 2)):

            emoji, title, description = topics[idx]

            with col:

                st.markdown(f"""
                <div style="
                    background:white;
                    border:1px solid #F8DCE4;
                    border-radius:18px;
                    padding:18px;
                    margin-bottom:5px;
                    min-height:105px;
                ">
                    <div style="font-size:25px;">{emoji}</div>
                    <div style="
                        color:#E85D88;
                        font-weight:700;
                        font-size:16px;
                        margin-top:8px;
                    ">{title}</div>
                    <div style="
                        color:#927D83;
                        font-size:12px;
                        margin-top:5px;
                    ">{description}</div>
                </div>
                """, unsafe_allow_html=True)

                if st.button(
                    f"{title} 상담하기 →",
                    key=f"topic_{idx}",
                    use_container_width=True
                ):

                    st.session_state.topic_started = True

                    st.session_state.pending_prompt = (
                        f"나는 '{title}'에 대해 상담하고 싶어. "
                        f"이 주제에 맞게 나의 상황과 감정을 이해할 수 있도록 "
                        f"따뜻하게 상담을 시작해 줘. "
                        f"처음부터 여러 질문을 한꺼번에 하지 말고 "
                        f"가장 중요한 질문부터 하나씩 물어봐 줘."
                    )

                    st.rerun()
# ==========================================
# 6. 기존 대화 출력
# ==========================================

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# ==========================================
# 7. 사용자 메시지 입력
# ==========================================

typed_prompt = st.chat_input(
    "당신의 연애 고민을 이야기해 주세요..."
)

if st.session_state.get("pending_prompt"):

    prompt = st.session_state.pending_prompt
    st.session_state.pending_prompt = None

else:

    prompt = typed_prompt

if prompt:


    # ======================================
    # 8. AI 응답 생성
    # ======================================

    with st.chat_message("assistant"):

        with st.spinner("당신의 이야기를 듣고 있어요... 💗"):

            try:

                client = Groq(
                    api_key=groq_api_key
                )

                api_messages = [
                    {
                        "role": "system",
                        "content": system_prompt
                    }
                ]

                for msg in st.session_state.messages:

                    api_messages.append({
                        "role": msg["role"],
                        "content": msg["content"]
                    })

                completion = client.chat.completions.create(

                    model=selected_model,

                    messages=api_messages,

                    temperature=0.7,

                    max_tokens=2048
                )

                answer = completion.choices[0].message.content.strip()

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:

                st.error(f"오류가 발생했습니다: {e}")
