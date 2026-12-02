<!-- Shivam Juyal · Engineering Fieldnotes -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg" />
  <img src="assets/banner-light.svg" width="100%" alt="Shivam Juyal — backend and AI systems engineer based in Dehradun, India. Quiet network of six connected nodes with one sage node." />
</picture>

I build retrieval pipelines, human-reviewed agents, and reliable services around them.

[Portfolio](https://shivamjuyal.vercel.app/) · [Email](mailto:shivamjuyal.dev@gmail.com) · [LinkedIn](https://www.linkedin.com/in/shivamjuyal24/)

**Numbers:** [10 merged PRs](https://github.com/search?q=author%3AShivamJuyal24+is%3Amerged+is%3Apr+-user%3AShivamJuyal24&type=pullrequests) across four external projects · [Quill: 54% → 80% Hit@1](https://github.com/ShivamJuyal24/Quill#-evaluation) on 50 questions · [ai-commit: 2,459 downloads](https://www.npmjs.com/package/@the-white-wolf/ai-commit) through 01 Dec 2026

## Currently building

**[Inflow](https://github.com/ShivamJuyal24/Inflow)** · in development

An email agent with a human in the loop. Gmail messages are ingested and classified; replies become reviewable drafts. Sending remains a deliberate, approval-gated action, with reconciliation for uncertain send outcomes. Calendar analysis and scheduling are part of the ongoing work, not a completed public feature.

Gmail → Classify → Draft → Human review → Send (approved only) · Reject → stop · Uncertain → reconcile

<sub>TypeScript · LangGraph · Gmail API · PostgreSQL</sub>

## Selected systems

- **[Quill](https://github.com/ShivamJuyal24/Quill)** — Document Q&A, with retrieval measured rather than assumed. PDF ingestion runs through a background queue; vector and keyword results are fused, then reranked before grounded answer generation. 54% → 80% Hit@1 on a 50-question offline evaluation set, comparing vector-only retrieval with hybrid search and reranking at the documented top-four production setting. [Evaluation methodology](https://github.com/ShivamJuyal24/Quill#-evaluation) · [Live demo](https://quill-pink-xi.vercel.app/).
  <br /><sub>Node.js · PostgreSQL/pgvector · BullMQ · Gemini · Cohere</sub>

- **[PushCloud](https://github.com/ShivamJuyal24/PushCloud)** — Deployment infrastructure / local MVP. From a public GitHub repository to an isolated Docker build, streamed logs, persisted deployment status, and an S3-backed local preview. Built to understand the boundaries of a deployment platform; production orchestration remains future work.
  <br /><sub>Docker · Redis · Socket.IO · PostgreSQL · S3-compatible storage</sub>

- **[ai-commit](https://github.com/ShivamJuyal24/ai-commit)** — Published tool. A CLI that reads staged diffs and proposes Conventional Commit messages with Groq. Published as [@the-white-wolf/ai-commit](https://www.npmjs.com/package/@the-white-wolf/ai-commit). 2,459 npm downloads through 01 Dec 2026.
  <br /><sub>CLI · Groq · Conventional Commits · npm</sub>

## Open source

I contribute fixes that hold up beyond the happy path: payment settlement, accessibility, developer tooling, cross-platform builds, and durable state.

**[Endora Commerce](https://github.com/endora-commerce/endora-commerce)** · 7 merged PRs · Nov 2026

- **Payments** — Transaction-safe, idempotent credit release on deferred-order settlement, with durable retry behavior. [PR #1675](https://github.com/endora-commerce/endora-commerce/pull/1675)
- **Accessibility** — Feedback and rollback on language-preference save failures; keyboard coverage for the audience picker. [#1775](https://github.com/endora-commerce/endora-commerce/pull/1775) · [#1765](https://github.com/endora-commerce/endora-commerce/pull/1765)
- **Windows & migrations** — Storefront path handling, admin-shell test ownership, and deployment-overlay migration guidance. The storefront fix changed 18 existing failing tests to passing in the reported Windows comparison; the full CLI suite remained non-green. [#1962](https://github.com/endora-commerce/endora-commerce/pull/1962) · [#1998](https://github.com/endora-commerce/endora-commerce/pull/1998) · [#2004](https://github.com/endora-commerce/endora-commerce/pull/2004)
- **Email rendering** — Guarded variable-backed image sources in transactional emails. [#1742](https://github.com/endora-commerce/endora-commerce/pull/1742)

**Elsewhere** — [Plannotator #3580](https://github.com/backnotprop/plannotator/pull/3580): persisted session labels across Inbox restarts. [flisk-tools #47](https://github.com/flisk-sh/flisk-tools/pull/47): fixed trailing-slash redirects while preserving query strings. [MATE #383](https://github.com/antiv/mate/pull/383): added FastAPI auth-route return annotations and contract tests. All three PRs are merged.

## Experience

**Webrex Studio** · MERN Developer Intern · Jan–Mar 2026 · Remote

Built the graph-generation step of a Claude Code codebase-retrieval workflow and connected graph context with semantic and keyword search. Worked on incremental re-indexing and debugged Node.js API and MongoDB production issues.

**Education** — B.Tech in Computer Science & Engineering, Graphic Era Hill University · 2025

<sub>Working vocabulary: TypeScript · Python · Node.js · PostgreSQL · Redis · LangGraph · RAG evaluation · BullMQ · Docker · GitHub Actions</sub>

---

Good systems leave room for a human decision.

If you’re working on backend infrastructure or useful AI products, [send me a note](mailto:shivamjuyal.dev@gmail.com). [Portfolio](https://shivamjuyal.vercel.app/) · [GitHub](https://github.com/ShivamJuyal24) · [LinkedIn](https://www.linkedin.com/in/shivamjuyal24/)
