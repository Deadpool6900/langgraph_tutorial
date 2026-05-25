### Curriculum

- Foundations of Agentic AI
- LangGraph Fundamentals
- Advanced LangGraph
- AI Agents
- Agentic RAG
- Productanization

---

## Agentic AI System
An Agentic AI system uses one or more LLMs plus:
- Memory
- Planning
- Tool usage
- Decision making
- Multi-step reasoning
- Autonomous actions

It can:
- Break goals into tasks
- Use APIs/tools
- Search the web
- Execute workflows
- Retry if something fails
- Act with minimal human intervention

Flow:
> Goal → Plan → Act → Observe → Improve → Complete


## What is LangGraph?

LangGraph is an orchestration framework that enables you to build **stateful, multi-step, and event-driven workflows** using large language models (LLMs). It’s ideal for designing both **single-agent** and **multi-agent** agentic AI applications.

Think of LangGraph as a **flowchart engine for LLMs** — you define the steps (nodes), how they’re connected (edges), and the logic that governs the transitions. LangGraph takes care of state management, conditional branching, looping, pausing/resuming, and fault recovery — features essential for building robust, production-grade AI systems.

---

## When to Use What?

- Use **LangChain** when you're building **simple, linear workflows** — like a prompt chain, summarizer, or a basic retrieval system.

- Use **LangGraph** when your use case involves **complex, non-linear workflows** that need:

  - Conditional paths
  - Loops
  - Human-in-the-loop steps
  - Multi-agent coordination
  - Asynchronous or event-driven execution

---

### LangChain Vs LangGraph

| | LangChain | LangGraph |
|---|---|---|
| **Best for** | Simple, linear pipelines | Complex, stateful workflows |
| **Structure** | Chain (A → B → C) | Graph (nodes + edges) |
| **Control flow** | Sequential | Conditional / cyclic |
| **State management** | Basic | Built-in, persistent |
| **Learning curve** | Lower | Steeper |
 