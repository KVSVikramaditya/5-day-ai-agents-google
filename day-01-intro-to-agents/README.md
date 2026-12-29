# Day 1 — Introduction to Agents

> **Status:** 🟡 In Progress · [Course Guide](https://www.kaggle.com/learn-guide/5-day-agents)

## Overview
Foundations of AI agent architectures—how autonomous agents differ from standard LLM prompt-response apps, core ADK primitives (`Agent`, `Runner`, `Tool`), Google Search grounding, and multi-agent orchestration patterns (`Sequential`, `Parallel`, `Loop`, and coordinator/specialist delegation).

## Checklist
- [x] Read/listen to Unit 1 whitepaper: *Introduction to Agents* ([Study Notes](notes/unit-1-whitepaper-notes.md))
- [ ] Codelab 1A: Build your first AI agent with Gemini & ADK (with Google Search)
- [ ] Codelab 1B: Build multi-agent workflows with ADK
- [ ] Export cleaned notebooks into `notebooks/`
- [ ] Refactor key agent(s) into runnable Python modules in `src/`
- [ ] Document architecture & key takeaways below

## Architecture
*(Add a Mermaid diagram of your Day 1 multi-agent pipeline once implemented. See [Unit 1 Whitepaper Notes](notes/unit-1-whitepaper-notes.md) for the core agent stack diagram.)*

## Key Takeaways
- **Core Agent Stack:** Combines an LLM (**brain**), tools (**hands**—OpenAPI/function calls, RAG vector DBs, and sandboxed code execution), and an **orchestration control loop** guided by system persona instructions and short-/long-term memory.
- **5-Level Autonomy Taxonomy (Levels 0–4):** Scales from standalone parametric chat (Level 0) → tool-connected problem solving (Level 1) → multi-step context chaining (Level 2) → multi-agent specialist delegation (Level 3) → feedback-driven self-evolving systems (Level 4).
- **Cost & Quality Engineering:** Model routing allocates heavy reasoning vs. lightweight tasks efficiently; non-deterministic outputs require **LLM-as-a-Judge**, golden datasets, observability logs/traces, and a user-feedback regression loop.
- **Security by Design:** Assigning each agent a verifiable **digital ID** and routing Agent→Tool and Agent→Agent calls through a centralized **security gateway** enforces least-privilege access control.

See full study notes in [`notes/unit-1-whitepaper-notes.md`](notes/unit-1-whitepaper-notes.md).

## How to Run
```bash
# Example once src/ modules are added:
# python -m day-01-intro-to-agents.src.main
```
