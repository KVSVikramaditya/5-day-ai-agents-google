# 5-Day AI Agents Intensive Course with Google

[![Course](https://img.shields.io/badge/Kaggle-5--Day%20AI%20Agents%20Intensive-20BEFF?logo=kaggle&logoColor=white)](https://www.kaggle.com/learn-guide/5-day-agents)
[![Framework](https://img.shields.io/badge/Google-ADK%20%2B%20Gemini-4285F4?logo=google&logoColor=white)](https://google.github.io/adk-docs/)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Protocols](https://img.shields.io/badge/Protocols-MCP%20%7C%20A2A-6C47FF)](#architecture-progression)

Hands-on engineering portfolio documenting my work through the **[Google & Kaggle 5-Day AI Agents Intensive Course](https://www.kaggle.com/learn-guide/5-day-agents)**—covering agent architectures, custom tools & Model Context Protocol (MCP), context engineering (sessions & long-term memory), observability & evaluation, and production deployment with Agent2Agent (A2A).

> **Portfolio approach:** Rather than uploading raw notebooks alone, each day includes (1) cleaned Kaggle codelab notebooks, (2) modular, runnable Python implementations built with **Google ADK**, (3) architecture notes & key takeaways, and (4) automated tests/evaluations.

---

## Course Progress & Deliverables

| Day | Topic | Core Concepts & Tech | Status | Folder |
| :---: | :--- | :--- | :---: | :--- |
| **Day 1** | **Introduction to Agents** | Single agents, Gemini + Google Search grounding, multi-agent orchestration patterns (`Sequential`, `Parallel`, `Loop`) | 🟡 In Progress | [`day-01-intro-to-agents/`](day-01-intro-to-agents/) |
| **Day 2** | **Agent Tools & Interoperability (MCP)** | Custom Python function tools, Model Context Protocol (MCP), long-running operations & human-in-the-loop approvals | ⬜ Planned | [`day-02-tools-and-mcp/`](day-02-tools-and-mcp/) |
| **Day 3** | **Context Engineering: Sessions & Memory** | Stateful sessions, working context compaction, cross-session persistent long-term memory | ⬜ Planned | [`day-03-sessions-and-memory/`](day-03-sessions-and-memory/) |
| **Day 4** | **Agent Quality** | Observability (Logs, Traces, Metrics), trajectory & response evaluation, LLM-as-a-Judge | ⬜ Planned | [`day-04-observability-and-evals/`](day-04-observability-and-evals/) |
| **Day 5** | **Prototype to Production** | Agent2Agent (A2A) protocol, multi-service agent interoperability, Vertex AI Agent Engine deployment | ⬜ Planned | [`day-05-a2a-and-production/`](day-05-a2a-and-production/) |
| **Capstone** | **End-to-End Multi-Agent System** | Original production-style project combining tools, MCP, memory, evals, and deployment | ⬜ Planned | [`capstone/`](capstone/) |

*(Status legend: ⬜ Planned · 🟡 In Progress · ✅ Completed)*

---

## Architecture Progression

```mermaid
flowchart LR
    D1["Day 1: Core & Multi-Agent\n(Gemini + ADK)"] --> D2["Day 2: Tools & MCP\n(Function Tools + HITL)"]
    D2 --> D3["Day 3: Context Engineering\n(Sessions + Long-Term Memory)"]
    D3 --> D4["Day 4: Agent Quality\n(Logs, Traces, Metrics & Evals)"]
    D4 --> D5["Day 5: Production\n(A2A Protocol + Deployment)"]
    D5 --> CAP["Capstone\nEnd-to-End Agentic System"]
```

---

## Repository Structure

```text
5-day-ai-agents-google/
├── day-01-intro-to-agents/         # Day 1 notes, Kaggle notebooks, refactored ADK code
├── day-02-tools-and-mcp/           # Day 2 custom tools, MCP servers/clients, HITL flows
├── day-03-sessions-and-memory/     # Day 3 session state, compaction, persistent memory
├── day-04-observability-and-evals/ # Day 4 logging, tracing, metrics, eval datasets & runs
├── day-05-a2a-and-production/      # Day 5 A2A multi-agent communication & deployment configs
├── capstone/                       # Original end-to-end portfolio project
├── docs/                           # Workflow & contribution notes
├── tests/                          # Environment & regression tests
├── .env.example                    # Safe environment variable template (never commit .env)
├── pyproject.toml                  # Project & linter/test configuration
└── requirements.txt                # Pinned/core Python dependencies
```

Each day folder follows a consistent layout:
- `README.md` — Concept summary, architecture diagram, implementation walkthrough, and takeaways
- `notebooks/` — Cleaned Kaggle `.ipynb` codelabs (with outputs preserved and credentials stripped)
- `src/` — Clean, modular Python ADK agents runnable from the CLI

---

## Quickstart

### 1. Clone and set up the Python environment

```bash
git clone https://github.com/KVSVikramaditya/5-day-ai-agents-google.git
cd 5-day-ai-agents-google

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure API credentials

Create a local `.env` file from the template (never commit `.env`):

```bash
cp .env.example .env
# Add your Google AI Studio API key to GOOGLE_API_KEY in .env
```

### 3. Verify the environment

```bash
pytest
```

---

## Tech Stack

- **Agent Framework**: [Google Agent Development Kit (ADK)](https://google.github.io/adk-docs/)
- **Models & SDK**: Gemini via `google-genai`
- **Interoperability**: Model Context Protocol (`mcp`), Agent2Agent (`A2A`)
- **Notebooks & Testing**: Jupyter, `pytest`, `ruff`

---

## Reference

- Course Guide: [5-Day AI Agents Intensive Course with Google (Kaggle)](https://www.kaggle.com/learn-guide/5-day-agents)
- Daily workflow guide: [`docs/WORKFLOW.md`](docs/WORKFLOW.md)
