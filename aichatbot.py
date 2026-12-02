import streamlit as st
from groq import Groq

# 1. 페이지 설정
st.set_page_config(
    page_title="LOVE TALK",
    page_icon="💗",
    layout="centered"
)
```python
# 1-1. LOVE TALK Pink & Lemon Design

st.markdown("""
<style>

/* =================================
   1. 전체 화면
================================= */

.stApp {
    background-color: #FFF5F6;
    color: #45343A;
}

.main .block-container {
    max-width: 1000px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* 하단 입력 영역 */
[data-testid="stBottom"] {
    background-color: #FFF5F6 !important;
}

/* =================================
   2. 사이드바
================================= */

[data-testid="stSidebar"] {
    background-color: #FFF4A8;
    border-right: 1px solid #F4E58A;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 2rem;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #E85F87 !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #59464A !important;
}

/* =================================
   3. 메인 타이틀
================================= */

h1 {
    color: #E85F87 !important;
    font-size: 2.8rem !important;
    font-weight: 800 !important;
    letter-spacing: -1.5px;
}

h2, h3 {
    color: #E85F87 !important;
}

/* =================================
   4. 채팅 메시지
================================= */

[data-testid="stChatMessage"] {
    border-radius: 20px;
    padding: 20px;
    margin-bottom: 18px;
    border: 1px solid #F9D6DF;
    box-shadow: 0 3px 12px rgba(220, 120, 150, 0.06);
}

/* 사용자 메시지 */
[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-user"]
) {
    background-color: #FFE0E9;
    border: 1px solid #F7C1D0;
}

/* AI 메시지 */
[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) {
    background-color: #FFFFFF;
    border: 1px solid #F9D6DF;
}

/* =================================
   5. 채팅 입력창
================================= */

[data-testid="stChatInput"] {
    background-color: #FFFFFF;
    border: 2px solid #F3A3B8;
    border-radius: 20px;
    box-shadow: 0 4px 15px rgba(220, 120, 150, 0.08);
}

[data-testid="stChatInput"]:focus-within {
    border-color: #E
# 2. 브랜드 디자인
st.title("💗 LOVE TALK")
st.caption("마음을 읽고, 관계를 이해하다.")

st.markdown("""
당신의 연애 고민을 함께 들여다보는 AI 상담소입니다.
편하게 이야기해 주세요. 당신의 이야기를 듣겠습니다. 💌
""")

# 3. 사이드바 설정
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


```python
# 4. 대화 기록 초기화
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
```


# 5. 기존 대화 출력
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# 6. 사용자 메시지 입력
if prompt := st.chat_input(
    "당신의 연애 고민을 이야기해 주세요..."
):

    if not groq_api_key:
        st.warning("먼저 Groq API Key를 입력해 주세요.")
        st.stop()

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # 7. AI 응답 생성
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
