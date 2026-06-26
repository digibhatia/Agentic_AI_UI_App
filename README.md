# 🤖 Agentic AI Demo using LangChain + Streamlit + Human-in-the-Loop (HITL)

A simple yet powerful demonstration of an **Agentic AI application** built using **LangChain**, **OpenAI GPT-4o-mini**, and **Streamlit**. This project illustrates how an AI agent performs **reasoning, planning, execution, and Human-in-the-Loop (HITL)** validation before delivering a final response.

---

## 🚀 Features

* ✅ Agentic AI Planning & Reasoning
* ✅ Multi-step LLM Workflow
* ✅ Human-in-the-Loop (HITL) Feedback
* ✅ Interactive Streamlit Interface
* ✅ Conversation History
* ✅ OpenAI GPT-4o-mini Integration
* ✅ LangChain Integration
* ✅ Editable AI Responses

---

# 🏗 Architecture

```
                    User Query
                        │
                        ▼
              ┌──────────────────┐
              │   Streamlit UI   │
              └──────────────────┘
                        │
                        ▼
              Perception (User Input)
                        │
                        ▼
              Planning / Reasoning
               (LangChain + GPT)
                        │
                        ▼
              Structured Plan
                        │
                        ▼
               Final Response
                        │
                        ▼
          Human-in-the-Loop Review
          (Approve / Improve)
                        │
          ┌─────────────┴─────────────┐
          │                           │
          ▼                           ▼
      Approved                 Feedback Given
                                      │
                                      ▼
                           GPT Improves Response
                                      │
                                      ▼
                               Final Answer
```

---

# 📌 Agentic AI Workflow

The application demonstrates the following Agentic AI lifecycle:

```
Perception
      │
      ▼
Reasoning
      │
      ▼
Planning
      │
      ▼
Action
      │
      ▼
Human Validation
      │
      ▼
Improved Response
```

---

# 🧠 How It Works

## Step 1 – User enters a query

Example:

> Top 3 real-world use cases of Agentic AI in 2026 with company examples and outcomes

---

## Step 2 – Agent Planning

The agent first **does not answer immediately**.

Instead it creates an internal reasoning plan.

Example:

* Understand the question
* Break it into sub-problems
* Decide answer structure
* Identify examples

---

## Step 3 – Final Response Generation

Using the generated reasoning, the LLM creates a structured answer containing:

* Real-world use cases
* Company examples
* Business outcomes
* Measurable improvements

---

## Step 4 – Human-in-the-Loop (HITL)

The user can:

* ✅ Approve the answer
* 🔧 Provide improvement suggestions

The AI regenerates the answer using human feedback.

---

## Step 5 – Session History

Every interaction is stored during the session, allowing users to review previous questions and responses.

---

# 📂 Project Structure

```
agentic_demo/
│
├── app.py                 # Streamlit Application
├── agent.py               # Agent Logic (optional)
├── .env                   # OpenAI API Key (not committed)
├── .gitignore
├── requirements.txt
└── README.md
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/<your-github-username>/Agentic_AI_UI_App.git
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file.

```
OPENAI_API_KEY=your_openai_api_key
```

---

## Run Application

```bash
streamlit run app.py
```

The application will launch at:

```
http://localhost:8501
```

---

# 💡 Concepts Demonstrated

* Agentic AI
* Planning & Reasoning
* Prompt Chaining
* Human-in-the-Loop (HITL)
* LangChain Integration
* OpenAI GPT-4o-mini
* Session Memory
* Interactive AI Applications
* Streamlit UI Development

---

# 🛠 Technology Stack

* Python
* Streamlit
* LangChain
* OpenAI GPT-4o-mini
* python-dotenv

---

# 🎯 Learning Outcomes

After exploring this project, you will understand:

* What is Agentic AI?
* Difference between a chatbot and an AI agent.
* How AI agents reason before answering.
* How Human-in-the-Loop improves AI reliability.
* How LangChain orchestrates LLM workflows.
* How to build an interactive AI application using Streamlit.

---

# 🚀 Future Enhancements

* Multi-Agent Collaboration
* Tool Calling
* RAG (Retrieval-Augmented Generation)
* Memory Management
* Agent Routing
* Supervisor Agent
* Reflection Pattern
* Evaluation Framework
* Azure OpenAI Support

---

# 📄 License

This project is provided for educational and demonstration purposes.

---

