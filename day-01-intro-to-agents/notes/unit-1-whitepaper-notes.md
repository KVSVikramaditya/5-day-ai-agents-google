# Unit 1 Whitepaper Notes — Introduction to Agents

> **Source:** Google & Kaggle 5-Day AI Agents Intensive Course — Unit 1 Whitepaper & Podcast Summary  
> **Status:** Completed study notes (paired with [Day 1 README](../README.md))

---

## 1. Core Agent Anatomy

An AI agent goes beyond a plain prompt-response LLM by combining three core components in a continuous control loop:

```mermaid
flowchart LR
    U["User Goal"] --> O["Orchestration Layer\n(Persona + Thought→Action→Observation Loop)"]
    O -->|"Reasoning & Planning\n(Model Router)"| M["Model (Brain)\nLLM"]
    M -->|"Tool / Handoff Request"| O
    O -->|"Authorized via Gateway"| T["Tools (Hands)\nSearch · RAG · APIs · Sandbox"]
    T -->|"Observation"| O
    O <-->|"Session & Cross-Session"| MEM["Memory\nShort-Term + Long-Term"]
    O -->|"Verified Output"| RES["Final Response"]
```

- **Model ("Brain"):** The LLM reasoning engine responsible for understanding goals, breaking down tasks, and deciding the next step.
- **Tools ("Hands"):** External interfaces—Google Search, vector databases, REST APIs, and sandboxed code execution—that allow the agent to retrieve live knowledge and execute actions.
- **Orchestration Layer ("Control Loop"):** The runtime loop (`Thought → Action → Observation`) guided by **system instructions (persona, rules, constraints)** that feeds context and memory into the model, executes tool calls or sub-agent handoffs, and iterates until the goal is complete.

---

## 2. The 5-Level Agent Taxonomy (Levels 0–4)

| Level | Name | Capabilities | Concrete Example |
| :---: | :--- | :--- | :--- |
| **0** | **Core Reasoning System** | Standalone LLM answering strictly from static training data; no external tools. | Cannot answer *"What was the score of this morning's match?"* because it has no live web/tool access. |
| **1** | **Connected Problem-Solver** | LLM connected to external tools (Google Search, databases, APIs) to fetch up-to-date information. | Queries Google Search or a sports database to retrieve today's match score accurately. |
| **2** | **Strategic Problem-Solver** | Multi-step planning and **working context management**—chaining intermediate outputs from one step into the next. | **Midpoint Restaurant Search:** (1) Find the midpoint between *Exchange Place* and *Weehawken* → identifies **Hoboken**; (2) retain *Hoboken* in context; (3) search for restaurants near Hoboken rated 4.0+. |
| **3** | **Collaborative Multi-Agent System** | An orchestrator agent delegates specialized sub-goals to expert sub-agents and synthesizes their outputs. | **Architecture Design:** Orchestrator delegates schema, connectivity, and cost design to a **Database Agent**, delegates threat modeling and access control to a **Security Agent**, and merges both into a cohesive plan. |
| **4** | **Self-Evolving System** | Detects gaps in its own capabilities and uses observability + feedback to refine prompts, create/register new tools, or spawn new sub-agents. | Identifies recurring failures from logs/evals, tests a new tool or updated instruction in a sandbox, verifies against golden evals, and promotes the improvement. |

---

## 3. Model Routing (Intelligent Resource Allocation)

Not every step in an agentic workflow needs a frontier reasoning model. A **model router** sits in front of model calls like an intelligent load balancer:

- **Large reasoning models:** Reserved for high-complexity planning, ambiguity resolution, multi-agent coordination, and evaluation judging.
- **Smaller / faster models:** Used for high-volume, repetitive, or straightforward tasks (text extraction, scraping cleanup, summarization, classification), cutting latency and cost while preserving quality where deep reasoning matters.

---

## 4. Information Retrieval & Tool Execution

### Retrieval-Augmented Generation (RAG)
- Domain knowledge is embedded and stored in a **vector database**.
- The model queries the vector DB using natural language to retrieve relevant grounding context at runtime rather than relying solely on parametric memory.
- In agentic workflows (**Agentic RAG**), retrieval is exposed as a tool so the agent can decide *when* to query and refine its search if initial results are insufficient.

### Structured Tool Execution & Sandboxes
- **Function Calling & OpenAPI Specs:** External tools and APIs expose explicit contracts (OpenAPI specifications defining endpoints, expected request parameters, and response schemas) so the model knows exactly how to invoke them.
- **Sandboxed Code Execution:** For deterministic computation, data processing, or programmatic tool orchestration, the agent can write Python scripts and run them inside a **secure, isolated sandbox** scoped strictly to permitted capabilities.

---

## 5. Persona & Memory Architecture

- **System Instructions (Persona & Guardrails):** Define the agent's identity, boundaries, and responsibilities—critical for ensuring both single agents and multi-agent orchestrators know what they own and what to delegate.
- **Short-Term Memory (Session Memory):** Ephemeral working memory scoped to the **active session/task** (conversation turns, intermediate tool outputs, and working state).
- **Long-Term Memory (Cross-Session Memory):** Persistent knowledge retained **across sessions** (user preferences, recurring facts, and past outcomes) stored externally (e.g., a memory service or vector DB) and retrieved dynamically into context when relevant.

---

## 6. Agent Quality: Evaluation, Observability & Feedback Loops

Because LLMs are **non-deterministic**—producing valid answers with different phrasing on every run—traditional exact-match assertions break down.

- **LLM-as-a-Judge:** Use a strong evaluator model paired with a **golden dataset** and explicit verification rules/rubrics to grade both **final response quality** and **step-by-step trajectory** (tool selection and arguments).
- **Observability (Logs, Traces & Metrics):** Multi-step failures are difficult to debug from final outputs alone. Observability logs and traces capture every reasoning step, decision, tool call, latency, and error so engineers can pinpoint the exact failure point.
- **User Feedback → Golden Dataset Flywheel:**
  1. Capture a user-reported failure.
  2. Reproduce the exact scenario using observability logs/traces.
  3. Identify and fix the root cause (prompt, tool, routing, or retrieval).
  4. **Add the scenario to the golden dataset** so it becomes a permanent regression test for every future loop.

---

## 7. Security: Agent Identity & Centralized Gateways

As agents interact with sensitive data and with one another, security must be enforced structurally:

- **Digital Identity per Agent:** Every agent is assigned a verifiable **digital ID** used to enforce **least-privilege access control** (e.g., an agent may be authorized to query a **Student Vector DB** while being strictly denied access to the **HR DB**).
- **Centralized Security Gateway:** Every **Agent → Tool** and **Agent → Agent** call routes through a governed gateway acting as a unified policy enforcement point for:
  - Identity verification and permission checks (preventing unauthorized cross-agent escalation),
  - Input/output guardrails and data sanitization, and
  - Complete audit logging of who accessed what and when.

---

## 8. Closing the Loop: Safe Self-Improvement

Improving an agent—and moving toward **Level 4 self-evolving systems**—relies on feeding **observability logs, evals, and user feedback** into three continuous improvement levers:

1. **System Prompt / Instruction Refinement** — tightening rules, reasoning guidance, and handoff criteria based on observed failure traces.
2. **Tool Expansion & Creation** — adding (or safely generating and testing in a sandbox) new tools to close capability gaps.
3. **Model & Routing Upgrades** — upgrading underlying models or adjusting router policies when traces show reasoning limits.

Anchored by **golden eval regressions**, **sandboxed execution**, and **security gateways**, this loop turns production feedback into measurable reliability gains.
