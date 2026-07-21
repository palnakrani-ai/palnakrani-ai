# Pal Nakrani

**AI engineer. I build LLM systems for reliability rather than demos.**

Most AI projects work on cooperative input. Mine are built assuming the input is hostile and the model is wrong — grounded retrieval that refuses instead of fabricating, deterministic validation over model output, prompt-injection screening, and human approval gates before anything irreversible happens.

Currently lead AI engineer at Kyoorious.ai, building LLM evaluation services, semantic deduplication over pgvector, and Go/gRPC microservices.

---

### Deployed systems — all live, all open to adversarial testing

| Project | What it does | Live |
|---|---|---|
| **[LeadTriage](https://github.com/palnakrani-ai/leadtriage)** | AI lead qualification with stored reasoning and human-in-the-loop approval. An injection attempt demanding a score of 100 scored **5**. | [demo](https://leadtriage-one.vercel.app) |
| **[DocSentry](https://github.com/palnakrani-ai/docsentry)** | RAG where grounding is a hard constraint — cites its source section or refuses. Every injection attempt caught before the model. | [demo](https://docsentry-61p5.onrender.com) |
| **[InvoiceLens](https://github.com/palnakrani-ai/invoicelens)** | Multimodal extraction + 7 deterministic checks, so model error can't reach a ledger silently. 51-test suite on the validation layer. | [demo](https://invoicelens.onrender.com) |
| **[TriageDeck](https://github.com/palnakrani-ai/triagedeck)** | Message triage with rule-based escalation. An injection demanding *urgent priority 100* was classified at **urgency 0**. | [demo](https://triagedeck.onrender.com) |

Try to break them. That's what the demos are for.

---

### Currently working on

- Expanding test coverage across the validation and escalation layers
- Adversarial evaluation — where these systems still fail, and why
- Go + gRPC service architecture at Kyoorious.ai

**Recent activity** <sub>· updated daily</sub>

<!-- recent starts -->
_Populating on the next scheduled run._
<!-- recent ends -->

---

### Stack

| | |
|---|---|
| **Languages** | Python · Go · TypeScript · SQL |
| **LLM & AI** | RAG · agents · LLM evaluation · prompt-injection defense · embeddings · structured outputs |
| **Tooling** | LangChain · Gemini / OpenAI / Anthropic APIs · Composio · Trigger.dev · pytest |
| **Backend** | FastAPI · gRPC & Protocol Buffers · Node · microservices |
| **Data & Infra** | PostgreSQL · pgvector · MongoDB · ChromaDB · Docker · Vercel · Render |

---

🌐 **[pal-nakrani.vercel.app](https://pal-nakrani.vercel.app/)** — full portfolio

📍 Surat, India · open to remote contract work

✉️ [palnakrani609@gmail.com](mailto:palnakrani609@gmail.com) · 💼 [LinkedIn](https://www.linkedin.com/in/pal-nakrani/)
