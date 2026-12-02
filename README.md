<!-- Shivam Juyal · Engineering Fieldnotes -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg" />
  <img src="assets/banner-light.svg" width="100%" alt="Shivam Juyal — backend and AI systems engineer based in Dehradun, India. Quiet network of six connected nodes with one sage node." />
</picture>

I build retrieval pipelines, human-reviewed agents, and reliable services around them.

[Portfolio](https://shivamjuyal.vercel.app/) · [Email](mailto:shivamjuyal.dev@gmail.com) · [LinkedIn](https://www.linkedin.com/in/shivamjuyal24/) · [GitHub](https://github.com/ShivamJuyal24)

Numbers: [10 merged PRs](https://github.com/search?q=author%3AShivamJuyal24+is%3Amerged+is%3Apr+-user%3AShivamJuyal24&type=pullrequests) across four external projects · [Quill 54% → 80% Hit@1](https://github.com/ShivamJuyal24/Quill#-evaluation), 50 questions · [ai-commit 2,459 downloads](https://www.npmjs.com/package/@the-white-wolf/ai-commit), through 01 Dec 2026

## 🔨 Currently building

**[Inflow](https://github.com/ShivamJuyal24/Inflow)** · in development — human-reviewed email agent for Gmail triage, reviewable drafts, approval-gated sending, and uncertain-send reconciliation. Calendar analysis and scheduling remain ongoing, not a completed public feature.

Gmail → Classify → Draft → Human review → Send (approved only) · Reject → stop · Uncertain → reconcile<br />
`TypeScript` · `LangGraph` · `Gmail API` · `PostgreSQL`

## 🚀 Selected systems

- **[Quill](https://github.com/ShivamJuyal24/Quill)** — PDF Q&A: queued ingestion, vector + keyword retrieval, fusion, reranking, grounded answers. Hit@1 54% → 80% on a 50-question offline eval (vector-only vs. hybrid + reranking; documented top-four production setting). [Evaluation](https://github.com/ShivamJuyal24/Quill#-evaluation) · [Demo](https://quill-pink-xi.vercel.app/). `Node.js` · `PostgreSQL/pgvector` · `BullMQ` · `Gemini` · `Cohere`
- **[PushCloud](https://github.com/ShivamJuyal24/PushCloud)** — Local deployment MVP: isolated Docker builds from public GitHub repos, streamed logs, persisted status, S3-backed previews; production orchestration is future work. `Docker` · `Redis` · `Socket.IO` · `PostgreSQL` · `S3-compatible storage`
- **[ai-commit](https://github.com/ShivamJuyal24/ai-commit)** — Published Groq CLI proposes Conventional Commit messages from staged diffs; 2,459 npm downloads through 01 Dec 2026. [npm package](https://www.npmjs.com/package/@the-white-wolf/ai-commit). `CLI` · `Groq` · `Conventional Commits` · `npm`

## 🌍 Open source

Contributions: payment settlement, accessibility, developer tooling, cross-platform builds, durable state.

**[Endora Commerce](https://github.com/endora-commerce/endora-commerce)** · 7 merged PRs · Nov 2026

- 💳 Payments: transaction-safe, idempotent deferred-order credit release; durable retries. [#1675](https://github.com/endora-commerce/endora-commerce/pull/1675)
- ♿ Accessibility: language-preference failure feedback + rollback; audience-picker keyboard coverage. [#1775](https://github.com/endora-commerce/endora-commerce/pull/1775) · [#1765](https://github.com/endora-commerce/endora-commerce/pull/1765)
- 🪟 Windows & migrations: storefront paths, admin-shell test ownership, overlay migration guidance; 18 existing failing tests passed after the fix in the reported Windows comparison; full CLI suite remained non-green. [#1962](https://github.com/endora-commerce/endora-commerce/pull/1962) · [#1998](https://github.com/endora-commerce/endora-commerce/pull/1998) · [#2004](https://github.com/endora-commerce/endora-commerce/pull/2004)
- ✉️ Email rendering: guarded variable-backed transactional-email image sources. [#1742](https://github.com/endora-commerce/endora-commerce/pull/1742)

Elsewhere: [Plannotator #3580](https://github.com/backnotprop/plannotator/pull/3580) — session labels persist across Inbox restarts · [flisk-tools #47](https://github.com/flisk-sh/flisk-tools/pull/47) — trailing-slash redirects preserve query strings · [MATE #383](https://github.com/antiv/mate/pull/383) — FastAPI auth-route return annotations + contract tests. All three PRs merged.

## 💼 Experience

**Webrex Studio** · MERN Developer Intern · Jan–Mar 2026 · Remote — built Claude Code retrieval graph generation with graph + semantic/keyword search; incremental re-indexing; debugged Node.js APIs and MongoDB production issues.

## 🎓 Education

B.Tech in Computer Science & Engineering · Graphic Era Hill University · 2025

## 🧰 Stack

`TypeScript` · `Python` · `Node.js` · `PostgreSQL` · `Redis` · `LangGraph` · `RAG evaluation` · `BullMQ` · `Docker` · `GitHub Actions`

Good systems leave room for a human decision. · [Contact](mailto:shivamjuyal.dev@gmail.com)
