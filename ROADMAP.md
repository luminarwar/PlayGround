# Roadmap

Starting point: basic Python + ML/DL fundamentals.
Goal: build and ship real AI applications, and understand the field well enough to discuss it and spot opportunities.

This is a living plan — reorder it whenever the news says something matters more.
Each phase ends with a project that goes into `projects/`.

```mermaid
flowchart LR
    P0[0 · Python for AI] --> P1[1 · How LLMs work]
    P1 --> P2[2 · LLM APIs & prompting]
    P2 --> P3[3 · RAG]
    P3 --> P4[4 · Agents & MCP]
    P4 --> P5[5 · Evals]
    P5 --> P6[6 · Open models & fine-tuning]
    P6 --> P7[7 · Shipping]
    P7 --> P8[8 · Job ready]
```

## Phase 0 — Python for AI engineering
- [x] Python foundations (bridge): read a typed function line by line
- [ ] Functions in depth: parameters, return, scope, functions as values, `*args` / `**kwargs`
- [ ] OOP from zero: classes, objects, `__init__`, `self`, methods
- [ ] OOP in depth: dunder methods, `@property`, `@classmethod`, dataclasses
- [ ] OOP: inheritance, polymorphism, composition
- [ ] Capstone: errors, modules and type hints, all together
- [ ] Git & GitHub workflow
- [ ] Virtual envs, `pip`, `.env` files and secrets
- [ ] HTTP, JSON and calling APIs with `requests` / `httpx`
- [ ] `async` basics
- **Project:** a CLI tool that calls a public API and saves results

## Phase 1 — How LLMs actually work
- [ ] Tokenization and embeddings
- [ ] Transformer and attention refresher (builds on the DL course)
- [ ] Pre-training → instruction tuning → RLHF / RL post-training
- [ ] Context windows, sampling (temperature, top-p), reasoning models
- **Project:** a notebook that visualizes tokens and embedding similarity

## Phase 2 — Working with LLM APIs
- [ ] Claude API and OpenAI API basics, streaming, cost and tokens
- [ ] Prompt engineering and system prompts
- [ ] Structured outputs (JSON), tool use / function calling
- [ ] Prompt caching, batching, rate limits
- **Project:** a structured-data extractor (e.g. resumes or invoices to JSON)

## Phase 3 — RAG (Retrieval-Augmented Generation)
- [ ] Embeddings and vector databases
- [ ] Chunking strategies, hybrid search, reranking
- [ ] Measuring retrieval quality
- **Project:** chat with your own documents

## Phase 4 — Agents
- [ ] Agent loop: think → call a tool → observe → repeat
- [ ] MCP (Model Context Protocol) and building an MCP server
- [ ] Agent SDKs and multi-agent patterns
- [ ] Guardrails and human-in-the-loop
- **Project:** an agent that researches and writes a report

## Phase 5 — Evaluation & reliability
- [ ] Building evaluation sets, LLM-as-judge
- [ ] Observability and tracing
- [ ] Hallucinations, prompt injection, safety basics
- **Project:** an eval harness for an earlier project

## Phase 6 — Open models & fine-tuning
- [ ] Hugging Face ecosystem
- [ ] Running models locally (Ollama / llama.cpp), quantization
- [ ] LoRA / QLoRA fine-tuning
- **Project:** fine-tune a small model for a narrow task

## Phase 7 — Shipping
- [ ] FastAPI backends, Streamlit / Gradio frontends
- [ ] Docker basics
- [ ] Deploying (Hugging Face Spaces, Render, cloud basics)
- **Project:** deploy one earlier project publicly

## Phase 8 — Job ready
- [ ] Portfolio README for each project
- [ ] Resume and LinkedIn aligned with projects
- [ ] System design for AI apps
- [ ] Mock interviews (ML fundamentals + LLM engineering)

## Side track — SQL (for days off Python)
Short sessions alongside the phases above, in `docs/sql/`.
- [ ] Basics: `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`, `COUNT` / `SUM` / `AVG`, `GROUP BY`
- [ ] Joining tables: keys, `JOIN`, `LEFT JOIN`
- [ ] Creating and changing data: `CREATE`, `INSERT`, `UPDATE`, `DELETE`, `NULL`
- [ ] Interview level: `HAVING`, subqueries, `WITH`, window functions
- **Project:** answer real questions from a public dataset using only SQL

## Ongoing
- `/newsbooth` — stay current
