# 🧠 Multi-Agent Research Assistant (LangChain + LangGraph)

A **production-grade, multi-agent research assistant** built using **LangChain** and **LangGraph**, powered by **Google Gemini**.
The system autonomously decomposes a research topic, gathers evidence from multiple sources, synthesizes findings, critiques quality, and iterates until a confidence threshold is met.

## 🚀 Key Features

* **Multi-agent architecture** (Planner, Researcher, Synthesizer, Critic)
* **LangGraph-based orchestration** with conditional edges and loops
* **Automatic quality control** via critic-driven feedback
* **Web + arXiv research tools**
* **Google Gemini LLM & embeddings**
* **Centralized LLM output normalization** (Gemini-safe)
* **Pydantic state validation** for robustness
* **Testable & GitHub-ready structure**

## 🧠 System Overview

### What the system does

Given a topic, the system:

1. Breaks it into focused sub-questions
2. Searches the web and arXiv
3. Aggregates and synthesizes findings
4. Critically evaluates completeness and consistency
5. Iterates until a confidence threshold is reached
6. Produces a structured research summary

### Agent Roles

| Agent           | Responsibility                           |
| --------------- | ---------------------------------------- |
| **Planner**     | Decomposes topic into research questions |
| **Researcher**  | Performs web + paper searches            |
| **Synthesizer** | Produces a unified research summary      |
| **Critic**      | Evaluates quality and assigns confidence |

## 🧩 Architecture

### Graph Logic (LangGraph)

* Directed state graph with shared `ResearchState`
* Conditional edges for re-searching when confidence is low
* Iterative loop with max-iteration guardrail

--- Graph Visualization ---
           +-----------+          
           | __start__ |          
           +-----------+          
                 |                
                 v                
            +---------+           
            | planner |           
            +---------+           
                 |                
                 v                
            +----------+          
            | research |<---------+
            +----------+          |
                 |                |
                 v                |
          +-------------+         |
          | synthesizer |         |
          +-------------+         |
                 |                |
                 v                |
            +--------+            |
            | critic |            |
            +--------+            |
           /          \           |
          v            v          |
      +-------+   +------------+  |
      |__end__|   | (research) |--+
      +-------+   +------------+  

## 📁 Project Structure

Multi_Agent_Research_Assistant/
├── main.py                     # Entry point
├── config/
│   └── settings.py             # Model & system configuration
│   └── __init__.py
├── app/
│   ├── __init__.py
│   ├── graph/
│   │   ├── graph.py             # LangGraph topology
│   │   ├── __init__.py           
│   ├── agents/
│   │   ├── planner.py
│   │   ├── researcher.py
│   │   ├── synthesizer.py
│   │   └── critic.py
│   │   ├── __init__.py
│   ├── prompts/
│   │   ├── planner_prompt.py
│   │   ├── researcher_prompt.py
│   │   ├── synthesizer_prompt.py
│   │   └── critic_prompt.py
│   ├── state/
│   │   └── research_state.py
│   │   ├── __init__.py
│   ├── tools/
│   │   ├── web_search.py
│   │   └── arxiv_search.py
│   │   ├── __init__.py
│   └── utils/
│       └── llm_output.py        # Gemini output normalization
├── tests/
│   └── test_graph.py
├── .env
├── .gitignore
└── README.md
├── requirements.txt

## ⚙️ Configuration

### Environment Variables

Create a `.env` file 

```env
GOOGLE_API_KEY=your_gemini_api_key
```

### `config/settings.py`

* Loads environment variables
* Instantiates Gemini LLM and embeddings
* Defines confidence threshold and iteration limits

## ▶️ Running the System

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the research assistant

```bash
python main.py
```

## 🧪 Running Tests

```bash
python -m pytest
```

Tests validate:

* Graph termination
* Loop behavior
* State integrity
* Agent wiring

## 🛡️ Reliability & Safety

* **Centralized LLM output normalization** ensures Gemini compatibility
* **Iteration guardrails** prevent infinite loops
* **Fail-fast config validation** for missing API keys

## 📌 Use Cases

* Automated literature reviews
* Technical landscape analysis
* Research assistance for engineers & scientists
* Foundation for RAG / citation systems
* Advanced AI agent experimentation

## 🔮 Possible Extensions

* Structured JSON critic output
* Citation grounding & verification
* PDF / Markdown report generation
* Vector database memory (RAG)
* LangSmith tracing & observability
* UI (Streamlit / FastAPI)

## 📜 License

This project is for educational purposes.

