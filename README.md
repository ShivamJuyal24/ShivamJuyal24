<!-- Shivam Juyal · Engineering Fieldnotes -->

<table width="100%">
  <tr>
    <td width="64%" valign="middle">
      <sub>BACKEND / AI SYSTEMS &nbsp;·&nbsp; DEHRADUN, INDIA</sub>
      <h1>Shivam Juyal</h1>
      <h3>Backend & AI systems engineer.</h3>
      <p>I build retrieval pipelines, human-reviewed agents, and reliable services around them.</p>
      <p><a href="https://shivamjuyal.vercel.app/">Portfolio ↗</a> &nbsp;·&nbsp; <a href="mailto:shivamjuyal.dev@gmail.com">Email ↗</a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/shivamjuyal24/">LinkedIn ↗</a></p>
    </td>
    <td width="36%" align="right" valign="middle">
      <a href="https://github.com/ShivamJuyal24"><img src="https://avatars.githubusercontent.com/u/120201456?v=4" width="130" alt="Shivam Juyal’s GitHub avatar" /></a><br />
      <sub>SHIVAM / 2026</sub>
    </td>
  </tr>
</table>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/metrics-dark.svg" />
  <img src="assets/metrics-light.svg" width="100%" alt="Engineering in numbers: 10 merged pull requests across four external projects; Quill Hit@1 improved from 54% to 80% on a 50-question offline evaluation; ai-commit had 2,459 npm downloads through 1 December 2026." />
</picture>

<sub>10 merged PRs · Quill: 54% → 80% Hit@1 on 50 questions · ai-commit: 2,459 npm downloads through 01 Dec 2026</sub>

<br />

<sub>01 / CURRENTLY BUILDING</sub>

## Inflow <sub>— in development</sub>

**An email agent with a human in the loop.** Gmail messages are ingested and classified; replies become reviewable drafts. Sending remains a deliberate, approval-gated action, with reconciliation for uncertain send outcomes. Calendar analysis and scheduling are part of the ongoing work, not a completed public feature.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/inflow-workflow-dark.svg" />
  <img src="assets/inflow-workflow-light.svg" width="100%" alt="Inflow's publicly documented email flow: Gmail ingestion to classification to drafted reply to human review. Rejected drafts stop; approved drafts can be sent, with uncertain sends reconciled. Calendar workflow is in development." />
</picture>

<sub>GMAIL → CLASSIFY → DRAFT → HUMAN REVIEW → APPROVE &amp; SEND / REJECT · CALENDAR IN DEVELOPMENT</sub>

[Explore Inflow ↗](https://github.com/ShivamJuyal24/Inflow) &nbsp;·&nbsp; TypeScript · LangGraph · Gmail API · PostgreSQL

---

<sub>02 / ENGINEERING IN THE OPEN</sub>

## Changes that made it upstream

I contribute fixes that hold up beyond the happy path: payment settlement, accessibility, developer tooling, cross-platform builds, and durable state.

### [Endora Commerce ↗](https://github.com/endora-commerce/endora-commerce) <sub>· 7 merged PRs · Nov 2026</sub>

**Payments** — Transaction-safe, idempotent credit release on deferred-order settlement, with durable retry behavior. [PR #1675 ↗](https://github.com/endora-commerce/endora-commerce/pull/1675)

**Accessibility** — Feedback and rollback on language-preference save failures; keyboard coverage for the audience picker. [#1775 ↗](https://github.com/endora-commerce/endora-commerce/pull/1775) · [#1765 ↗](https://github.com/endora-commerce/endora-commerce/pull/1765)

**Windows & migrations** — Storefront path handling, admin-shell test ownership, and deployment-overlay migration guidance. The storefront fix changed 18 existing failing tests to passing in the reported Windows comparison; the full CLI suite remained non-green. [#1962 ↗](https://github.com/endora-commerce/endora-commerce/pull/1962) · [#1998 ↗](https://github.com/endora-commerce/endora-commerce/pull/1998) · [#2004 ↗](https://github.com/endora-commerce/endora-commerce/pull/2004)

**Email rendering** — Guarded variable-backed image sources in transactional emails. [#1742 ↗](https://github.com/endora-commerce/endora-commerce/pull/1742)

**Elsewhere** — [Plannotator #3580](https://github.com/backnotprop/plannotator/pull/3580): persisted session labels across Inbox restarts. [flisk-tools #47](https://github.com/flisk-sh/flisk-tools/pull/47): fixed trailing-slash redirects while preserving query strings. [MATE #383](https://github.com/antiv/mate/pull/383): added FastAPI auth-route return annotations and contract tests. All three PRs are merged.

---

<sub>03 / SELECTED SYSTEMS</sub>

## [Quill ↗](https://github.com/ShivamJuyal24/Quill)

**Document Q&A, with retrieval measured rather than assumed.** PDF ingestion runs through a background queue; vector and keyword results are fused, then reranked before grounded answer generation.

> **54% → 80% Hit@1** on a 50-question offline evaluation set, comparing vector-only retrieval with hybrid search and reranking at the documented top-four production setting. [Read the evaluation methodology ↗](https://github.com/ShivamJuyal24/Quill#-evaluation)

[Source](https://github.com/ShivamJuyal24/Quill) &nbsp;·&nbsp; [Live demo](https://quill-pink-xi.vercel.app/) &nbsp;·&nbsp; Node.js · PostgreSQL/pgvector · BullMQ · Gemini · Cohere

<br />

<sub>DEPLOYMENT INFRASTRUCTURE / LOCAL MVP</sub>

### [PushCloud ↗](https://github.com/ShivamJuyal24/PushCloud)

From a public GitHub repository to an isolated Docker build, streamed logs, persisted deployment status, and an S3-backed local preview. Built to understand the boundaries of a deployment platform; production orchestration remains future work.

<sub>Docker · Redis · Socket.IO · PostgreSQL · S3-compatible storage</sub>

<br />

**Published tool** &nbsp; / &nbsp; **[ai-commit ↗](https://github.com/ShivamJuyal24/ai-commit)** — A CLI that reads staged diffs and proposes Conventional Commit messages with Groq. Published as [@the-white-wolf/ai-commit](https://www.npmjs.com/package/@the-white-wolf/ai-commit). **2,459 npm downloads** through 01 Dec 2026.

---

<sub>04 / EXPERIENCE & PRACTICE</sub>

### Webrex Studio <sub>· MERN Developer Intern · Jan–Mar 2026 · Remote</sub>

Built the graph-generation step of a Claude Code codebase-retrieval workflow and connected graph context with semantic and keyword search. Worked on incremental re-indexing and debugged Node.js API and MongoDB production issues.

<table width="100%">
  <tr>
    <td width="24%" valign="top"><strong>Working vocabulary</strong></td>
    <td width="76%" valign="top">TypeScript · Python · Node.js · PostgreSQL · Redis<br />LangGraph · RAG evaluation · BullMQ · Docker · GitHub Actions</td>
  </tr>
</table>

**Education** — B.Tech in Computer Science & Engineering, Graphic Era Hill University · 2025

<br />

---

### Good systems leave room for a human decision.

If you’re working on backend infrastructure or useful AI products, [send me a note](mailto:shivamjuyal.dev@gmail.com). &nbsp; [Portfolio ↗](https://shivamjuyal.vercel.app/) &nbsp;·&nbsp; [GitHub ↗](https://github.com/ShivamJuyal24) &nbsp;·&nbsp; [LinkedIn ↗](https://www.linkedin.com/in/shivamjuyal24/)
