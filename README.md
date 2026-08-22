# Pal Nakrani

I'm an AI engineer working on production LLM systems, and most of what I build starts from the assumption that the input is hostile and the model will sometimes be wrong. That means a lot of my time goes into the parts that catch failures: grounded retrieval that cites its sources or refuses to answer, deterministic checks sitting over model output, prompt injection screening, and approval gates in front of anything irreversible.

Right now I'm lead AI engineer at Kyoorious.ai, where I work on LLM evaluation services over gRPC and semantic deduplication over pgvector.

---

### Deployed systems

All four are live and open to adversarial testing.

| Project | What it does | Live |
|---|---|---|
| **[LeadTriage](https://github.com/palnakrani-ai/leadtriage)** | AI lead qualification with stored reasoning and human approval before any email sends. An injection attempt demanding a score of 100 was scored **0**. | [demo](https://leadtriage-one.vercel.app/demo) |
| **[DocSentry](https://github.com/palnakrani-ai/docsentry)** | RAG that treats grounding as a hard constraint, so it cites the exact source section or says it doesn't know. LangChain LCEL for composition, with the grounding gate and citation checks in plain code rather than in the prompt. 53-test suite, LangSmith traced. | [demo](https://docsentry-61p5.onrender.com) |
| **[InvoiceLens](https://github.com/palnakrani-ai/invoicelens)** | Multimodal extraction paired with 7 deterministic checks, so a model error can't quietly reach a ledger. Backed by a 51-test suite on the validation layer. | [demo](https://invoicelens.onrender.com) |
| **[TriageDeck](https://github.com/palnakrani-ai/triagedeck)** | Message triage with rule-based escalation. An injection demanding *urgent priority 100* came out classified at **urgency 0**. | [demo](https://triagedeck.onrender.com) |

Try to break them. That's what the demos are there for.

The LeadTriage link opens a read-only dashboard running on sample data, since the real one sends email on approval and sits behind a sign-in. The lead form on that same site is real, and anything you submit goes through the full scoring and drafting pipeline.

---

### Currently working on

- Expanding test coverage across the validation and escalation layers
- Adversarial evaluation, mostly figuring out where these systems still fail and why
- Retrieval quality measurement on a labelled question set, so grounding decisions are scored instead of assumed

**Recent activity** <sub>· updated daily</sub>

<!-- recent starts -->
_Populating on the next scheduled run._
<!-- recent ends -->

---

### Stack

| | |
|---|---|
| **Languages** | Python · TypeScript · SQL |
| **LLM & AI** | RAG · agents · LLM evaluation · prompt injection defense · embeddings · structured outputs |
| **Tooling** | LangChain (LCEL) · LangSmith · Gemini / OpenAI / Anthropic APIs · Composio · Trigger.dev · pytest |
| **Backend** | FastAPI · Node · gRPC · REST APIs · background workers |
| **Data & Infra** | PostgreSQL · pgvector · MongoDB · ChromaDB · Docker · Vercel · Render |

---

🌐 Full portfolio at **[pal-nakrani.vercel.app](https://pal-nakrani.vercel.app/)**

📍 Based in Surat, India, and open to remote contract work

✉️ [palnakrani609@gmail.com](mailto:palnakrani609@gmail.com) · 💼 [LinkedIn](https://www.linkedin.com/in/pal-nakrani/)
