
import streamlit as st
from chatbot import build_chain, classify

st.set_page_config(
    page_title="LangChain Structured Chatbot",
    page_icon="🤖",
    layout="centered",
)

ROUTE_LABELS = {
    "programming": "💻 Programming Assistant",
    "math": "➗ Math Tutor",
    "general": "💬 General Assistant",
}


@st.cache_resource(show_spinner=False)
def get_chain():
    """Build the LangChain RunnableBranch + RunnableParallel chain once and cache it."""
    return build_chain()


def render_result(result: dict) -> None:
    """Render one assistant turn: main answer + expandable structured details."""
    sa = result["structured_answer"]

    st.markdown(f"**Route:** {ROUTE_LABELS.get(result.get('route'), 'General Assistant')}")
    st.write(sa.answer)

    with st.expander("📋 Structured output (Pydantic)"):
        st.write(f"**Summary:** {sa.summary}")
        st.write(f"**Category:** {sa.category}")
        st.write(f"**Confidence:** {sa.confidence:.2f}")
        st.write(f"**Keywords:** {', '.join(sa.keywords)}")

        diff = result["difficulty"]
        st.write(f"**Difficulty:** {diff.difficulty_level} — {diff.reasoning}")

        fu = result["follow_ups"]
        if fu.questions:
            st.write("**Follow-up questions:**")
            for q in fu.questions:
                st.write(f"- {q}")


# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:
    st.header("ℹ️ About")
    st.write(
        "This chatbot uses **RunnableBranch** to route each question to a "
        "Programming, Mathematics, or General Assistant persona, then uses "
        "**RunnableParallel** to generate the main answer, a difficulty "
        "rating, and follow-up questions at the same time. Every output "
        "conforms to a **Pydantic** schema — not just plain text."
    )
    st.divider()
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.history = []
        st.rerun()

# ---------------------------------------------------------------------------
# Main chat interface
# ---------------------------------------------------------------------------
st.title("🤖 LangChain Structured Chatbot")
st.caption("RunnableBranch · RunnableParallel · Pydantic Structured Output · Groq")

if "history" not in st.session_state:
    st.session_state.history = []  # list of {"question": str, "result": dict}

# Replay existing chat history
for turn in st.session_state.history:
    with st.chat_message("user"):
        st.write(turn["question"])
    with st.chat_message("assistant"):
        render_result(turn["result"])

# New user input
question = st.chat_input("Ask me anything (programming, math, or general)...")

if question:
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                chain = get_chain()
                result = chain.invoke({"question": question})
                result["route"] = classify(question)
                render_result(result)
                st.session_state.history.append({"question": question, "result": result})
            except ValueError as e:
                # Raised by chatbot.get_llm() when GROQ_API_KEY is missing
                st.error(str(e))
            except Exception as e:
                st.error(f"Something went wrong while generating a response: {e}")
