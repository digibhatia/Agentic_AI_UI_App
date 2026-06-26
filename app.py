import os
import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# ── Load environment variables ─────────────────────────────
load_dotenv()

# ── Initialize LLM ─────────────────────────────────────────
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# ── Streamlit Page Config ──────────────────────────────────
st.set_page_config(page_title="Agentic AI Demo", layout="wide")

st.title("🤖 Agentic AI Demo (LLM + HITL)")
st.markdown("### Perception → Cognition → Action → Human-in-the-Loop")

# ── Session State Setup ────────────────────────────────────
if "result" not in st.session_state:
    st.session_state["result"] = ""

if "plan" not in st.session_state:
    st.session_state["plan"] = ""

if "history" not in st.session_state:
    st.session_state["history"] = []

# ── User Input ─────────────────────────────────────────────
query = st.text_area(
    "Enter your query:",
    "Top 3 real-world use cases of Agentic AI in 2026 with company examples and outcomes"
)

# ── Run Agent Button ───────────────────────────────────────
if st.button("🚀 Run Agent"):

    status = st.empty()
    status.info("🧠 Agent is thinking...")

    # Step 1: Planning (Agent reasoning)
    planning_prompt = f"""
    You are an AI agent.

    Step 1: Understand the user query
    Step 2: Break it into sub-parts
    Step 3: Plan how to answer

    Query: {query}
    """

    plan = llm.invoke(planning_prompt).content
    st.session_state["plan"] = plan

    # Step 2: Final Answer
    final_prompt = f"""
    Based on this reasoning:

    {plan}

    Provide a structured answer with:
    - 3 use cases
    - Company examples
    - Measurable outcomes (numbers, % improvements, etc.)
    """

    answer = llm.invoke(final_prompt).content
    st.session_state["result"] = answer

    # Save history
    st.session_state["history"].append({
        "query": query,
        "response": answer
    })

    status.success("✅ Agent completed successfully!")

# ── Display Reasoning ──────────────────────────────────────
if st.session_state["plan"]:
    with st.expander("🧠 Agent Reasoning (Click to expand)"):
        st.write(st.session_state["plan"])

# ── Display Result ─────────────────────────────────────────
if st.session_state["result"]:
    st.subheader("🤖 Generated Answer")
    st.markdown(st.session_state["result"])

    st.markdown("---")

    # ── HITL Section ───────────────────────────────────────
    st.subheader("👤 Human-in-the-Loop Feedback")

    feedback = st.text_area("Suggest improvements or corrections:")

    col1, col2 = st.columns(2)

    with col1:
        approve = st.button("✅ Approve")

    with col2:
        improve = st.button("🔧 Improve")

    if approve:
        st.success("Approved ✅")

    if improve and feedback:
        with st.spinner("🔧 Improving answer..."):

            improved = llm.invoke(
                f"""
                Improve this answer based on feedback:

                Answer:
                {st.session_state['result']}

                Feedback:
                {feedback}
                """
            ).content

            st.session_state["result"] = improved
            st.success("✅ Answer improved!")

            st.markdown(st.session_state["result"])

# ── History Section ────────────────────────────────────────
if st.session_state["history"]:
    st.markdown("---")
    st.subheader("📜 Previous Queries")

    for i, item in enumerate(reversed(st.session_state["history"]), 1):
        with st.expander(f"Query {i}"):
            st.markdown(f"**Q:** {item['query']}")
            st.markdown(f"**A:** {item['response']}")