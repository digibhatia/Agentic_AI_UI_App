# Demonstrates: Perception, Cognition, Action, HITL
 
import os
from dotenv import load_dotenv
 
from langchain_openai import ChatOpenAI
from langchain.agents import create_react_agent, AgentExecutor
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.prompts import PromptTemplate
from langchain import hub
 
# Load API key from .env file
load_dotenv()
 
# ── 1. LLM Brain (Cognition Module) ─────────────────────────
llm = ChatOpenAI(
    model="gpt-4o-mini",   # Fast and cheap — perfect for demos
    temperature=0,          # 0 = deterministic, no hallucination risk
    verbose=True
)
 
# ── 2. Tools (Action Module) ─────────────────────────────────
search_tool = DuckDuckGoSearchRun()
 
tools = [search_tool]
 
# Give our tool a clear description — the LLM reads this to decide when to use it
search_tool.description = (
    "Useful for searching the internet for current information about AI, technology, "
    "news, and any topic where up-to-date facts are needed."
)
# ── 3. ReAct Prompt (Planning Module) ───────────────────────
# Pull the standard ReAct prompt from LangChain Hub
# ReAct = Reasoning + Acting — agent thinks out loud before each action
prompt = hub.pull("hwchase17/react")
 
# ── 4. Create the Agent ──────────────────────────────────────
agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)
 
# AgentExecutor runs the Sense → Plan → Act loop
executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,           # Shows agent's thought process live
    max_iterations=5,       # Safety limit — stops infinite loops
    handle_parsing_errors=True  # Graceful error handling
)
# ── 5. Run It! ───────────────────────────────────────────────
if __name__ == '__main__':
    query = (
        "What are the top 3 real-world use cases of Agentic AI in 2025? Give me "
        "specific company examples and measurable outcomes."
    )
 
    print("\n" + "="*60)
    print(f"AGENT QUERY: {query}")
    print("="*60 + "\n")
 
    result = executor.invoke({
        "input": query
    })
 
    print("\n" + "="*60)
    print("FINAL ANSWER:")
    print("="*60)
    print(result["output"])
