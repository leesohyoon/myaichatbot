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
# 2. LOVE TALK 디자인
# ==========================================
st.markdown("""
<style>
:root {
    --pink: #F16F96;
    --pink-light: #FFF5F7;
    --pink-soft: #FFE3EB;
    --lemon: #FFF4A3;
    --lemon-dark: #F4E68B;
    --text: #393238;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stHeader"] {
    background-color: var(--pink-light) !important;
    color: var(--text);
}

.main .block-container {
    max-width: 900px;
    padding-top: 3rem;
    padding-bottom: 5rem;
}

[data-testid="stSidebar"],
[data-testid="stSidebar"] > div:first-child {
    background-color: var(--lemon) !important;
    border-right: 1px solid var(--lemon-dark);
}

[data-testid="stSidebar"] .block-container {
    padding: 2rem 1.2rem !important;
}

h1, h2, h3,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: var(--pink) !important;
}

h1 {
    font-size: 2.65rem !important;
    font-weight: 800 !important;
    letter-spacing: -1.5px;
}

p, label {
    color: var(--text);
}

[data-testid="stChatMessage"] {
    border-radius: 20px !important;
    padding: 18px 20px !important;
    margin-bottom: 14px !important;
    border: 1px solid #F8D9E1 !important;
    background-color: #FFFFFF !important;
    box-shadow: 0 3px 12px rgba(241, 111, 150, 0.05);
}

[data-testid="stChatMessage"] p {
    color: var(--text) !important;
    line-height: 1.8;
    font-size: 15px;
}

[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    background-color: var(--pink-soft) !important;
}

[data-testid="stBottom"],
[data-testid="stBottom"] > div,
[data-testid="stBottomBlockContainer"] {
    background-color: var(--pink-light) !important;
}

[data-testid="stChatInput"] {
    background-color: #FFFFFF !important;
    border: 1.5px solid #F16F96 !important;
    border-radius: 18px !important;
    box-shadow: 0 3px 12px rgba(241, 111, 150, 0.07);
}

[data-testid="stChatInput"]:focus-within {
    border: 2px solid var(--pink) !important;
}

.stButton > button {
    background-color: var(--pink) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 14px !important;
    font-weight: 600;
    min-height: 42px;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background-color: #E75B85 !important;
    color: #FFFFFF !important;
    transform: translateY(-1px);
}

[data-testid="stSidebar"] input,
[data-testid="stSidebar"] textarea {
    border-radius: 10px !important;
}

hr {
    border-color: #F5D9E0 !important;
}

.topic-card {
    background: #FFFFFF;
    border: 1px solid #F8DCE4;
    border-radius: 18px;
    padding: 18px;
    min-height: 116px;
    margin-bottom: 8px;
    box-shadow: 0 3px 12px rgba(241, 111, 150, 0.04);
}

.topic-emoji {
    font-size: 25px;
    margin-bottom: 7px;
}

.topic-title {
    color: #E85D88;
    font-weight: 700;
    font-size: 16px;
}

.topic-description {
    color: #927D83;
    font-size: 12px;
    margin-top: 5px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. 세션 상태 초기화
# ==========================================
WELCOME_MESSAGE = """
안녕하세요. LOVE TALK입니다. 💗

누군가에게 쉽게 꺼내지 못했던 이야기,
혼자서 반복해서 생각하던 고민이 있나요?

상대방의 행동이 이해되지 않을 때도,
내 마음이 왜 이렇게 복잡한지 모르겠을 때도
편하게 이야기해 주세요.

당신의 이야기를 함께 들여다볼게요. 💌
"""

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": WELCOME_MESSAGE}
    ]

if "topic_started" not in st.session_state:
    st.session_state.topic_started = False

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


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
        type="password",
        help="Groq 콘솔에서 발급받은 API Key를 입력하세요."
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

    default_system_prompt = """
너는 LOVE TALK의 전문 연애 상담 AI야.

사용자의 연애 고민을 경청하고, 상황을 객관적으로 분석하며
현실적이고 구체적인 조언을 제공해.

[상담 원칙]

1. 공감과 경청
사용자의 감정을 충분히 이해하고 따뜻하고 자연스러운 말투로 대화해.

2. 객관적인 분석
사용자의 이야기만 듣고 상대방을 무조건 비난하지 마.
상대방의 심리를 분석하되 추측을 사실처럼 단정하지 마.

3. 연애 심리
애착 유형, 의사소통 방식, 관계의 역학, 갈등 해결 방법 등을 활용해 분석해.

4. 솔직한 조언
무조건 사용자의 편만 들지 마.
사용자에게도 개선할 점이 있다면 비난하지 않는 방식으로 솔직하게 말해.

5. 건강한 관계
집착, 통제, 가스라이팅, 일방적인 희생 등 건강하지 않은 관계의 징후를 구분해.

6. 상담 방식
친한 친구와 깊은 연애 이야기를 나누듯 따뜻하고 편안하게 대화해.
매번 똑같은 인사말을 반복하지 말고, 사용자가 방금 한 말에 직접 답해.

7. 상담의 연속성
현재 대화에서 공유된 상황과 인물 관계를 계속 참고해.
한 번에 질문을 여러 개 쏟아내지 말고, 필요한 질문을 한 번에 하나씩 해.

8. 답변 방식
먼저 사용자의 말에 구체적으로 반응한 뒤, 필요한 경우 상황을 분석하고 조언해.
정보가 부족하면 단정하지 말고 확인 질문을 해.

너의 목표는 사용자가 자신의 감정을 이해하고 더 건강한 관계를 만들어 가도록 돕는 것이야.
"""

    system_prompt = st.text_area(
        "AI 상담사의 성격과 역할을 설정하세요",
        value=default_system_prompt,
        height=300
    )

    st.divider()

    if st.button("🗑️ 대화 초기화", use_container_width=True):

        st.session_state.messages = [
            {"role": "assistant", "content": WELCOME_MESSAGE}
        ]

        st.session_state.topic_started = False
        st.session_state.pending_prompt = None

        st.rerun()


# ==========================================
# 5. 브랜드 헤더
# ==========================================
st.title("💗 LOVE TALK")

st.caption("마음을 읽고, 관계를 이해하다.")

st.markdown(
    "당신의 연애 고민을 함께 들여다보는 AI 상담소입니다. "
    "편하게 이야기해 주세요. 당신의 이야기를 듣겠습니다. 💌"
)


# ==========================================
# 6. 상담 주제 선택 카드
# ==========================================
topics = [
    ("💔", "이별 후 마음 정리", "이별의 아픔과 감정 회복"),
    ("💌", "썸과 밀당 고민", "상대방의 마음과 관계의 방향"),
    ("👫", "연애 중 갈등", "반복되는 다툼과 관계 개선"),
    ("🧠", "상대방의 심리 분석", "상대방의 행동과 심리 이해"),
    ("💬", "카카오톡 대화 분석", "메시지 속 감정과 대화 방식"),
    ("❤️", "나의 연애 패턴 알아보기", "나의 애착 유형과 연애 습관")
]

if not st.session_state.topic_started:

    st.markdown(
        """
        <div style="text-align:center; margin:32px 0 22px;">
            <h2>어떤 이야기를 나눠볼까요? 💗</h2>
            <p style="color:#927D83;">
                지금 가장 마음에 걸리는 고민을 선택해 주세요.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    for row in range(3):

        cols = st.columns(2)

        for col, idx in zip(cols, range(row * 2, row * 2 + 2)):

            emoji, title, description = topics[idx]

            with col:

                st.markdown(
                    f"""
                    <div class="topic-card">
                        <div class="topic-emoji">{emoji}</div>
                        <div class="topic-title">{title}</div>
                        <div class="topic-description">{description}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    f"{title} 상담하기 →",
                    key=f"topic_{idx}",
                    use_container_width=True
                ):

                    st.session_state.topic_started = True

                    st.session_state.pending_prompt = (
                        f"나는 '{title}'에 대해 상담하고 싶어. "
                        f"{description}. "
                        "이 주제에 맞게 나의 상황과 감정을 이해할 수 있도록 "
                        "따뜻하게 상담을 시작해 줘. "
                        "처음부터 여러 질문을 한꺼번에 하지 말고 "
                        "가장 중요한 질문부터 하나씩 물어봐 줘."
                    )

                    st.rerun()


# ==========================================
# 7. 기존 대화 출력
# ==========================================
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# ==========================================
# 8. 사용자 메시지 입력 및 상담 처리
# ==========================================
typed_prompt = st.chat_input(
    "당신의 연애 고민을 이야기해 주세요..."
)

# 주제 카드에서 넘어온 메시지가 있으면 우선 처리
if st.session_state.pending_prompt:
    prompt = st.session_state.pending_prompt
else:
    prompt = typed_prompt


if prompt:

    if not groq_api_key:

        st.warning("먼저 왼쪽 기본 설정에서 Groq API Key를 입력해 주세요.")

        if st.session_state.pending_prompt is None:
            st.session_state.pending_prompt = prompt

    else:

        st.session_state.pending_prompt = None

        # 사용자 메시지를 먼저 대화 기록에 저장
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        # AI 응답 생성
        with st.chat_message("assistant"):

            with st.spinner("당신의 이야기를 듣고 있어요... 💗"):

                try:

                    client = Groq(
                        api_key=groq_api_key
                    )

                    # 시스템 프롬프트와 전체 대화 기록 전달
                    api_messages = [
                        {
                            "role": "system",
                            "content": system_prompt
                        }
                    ] + [
                        {
                            "role": msg["role"],
                            "content": msg["content"]
                        }
                        for msg in st.session_state.messages
                    ]

                    completion = client.chat.completions.create(

                        model=selected_model,

                        messages=api_messages,

                        temperature=0.7,

                        max_tokens=2048
                    )

                    answer = completion.choices[0].message.content

                    answer = (
                        answer.strip()
                        if answer
                        else "답변을 생성하지 못했어요. 다시 한 번 말씀해 주세요."
                    )

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:

                    st.error(f"응답을 가져오지 못했습니다: {e}")
