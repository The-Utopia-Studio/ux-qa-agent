---
name: ux-qa-agent
description: Execute evidence-driven UX and QA validation for authenticated web products across personas, permissions, workflows, responsive layouts, data states, performance, AI behavior, and regression rounds. Use for approved non-production testing and reporting; do not use to mutate production or perform unapproved destructive or external actions.
---

# UX-QA Agent

Use [AGENT.md](AGENT.md) for the operating principles and [workflows/ux-qa-round.md](workflows/ux-qa-round.md) for the core round.

## Select the smallest useful modules

Read only the references needed for the requested scope:

- For role visibility, direct URLs, and API authorization, read [references/persona-permission-matrix.md](references/persona-permission-matrix.md).
- For empty, partial, stale, failure, and scale states, read [references/data-state-fixtures.md](references/data-state-fixtures.md).
- For load time, payload size, duplicate requests, and performance budgets, read [references/performance-budget.md](references/performance-budget.md).
- For counts, summaries, detail views, and workflow persistence, read [references/cross-surface-integrity.md](references/cross-surface-integrity.md).
- For copilots, advisory systems, or generated recommendations, read [references/ai-response-evaluation.md](references/ai-response-evaluation.md).
- For screenshot callouts, bilingual evidence, manifests, and secret checks, read [references/annotated-evidence.md](references/annotated-evidence.md).

## Non-negotiable boundaries

- Treat credentials and authenticated state as secrets; never place them in reports, screenshots, commands saved to Git, or generated fixtures.
- Establish a mutation boundary before execution. Viewing and navigation do not authorize approval, rejection, reprocessing, deletion, purchases, external submission, or production changes.
- A visible action is not proof that the backend authorizes it. Verify API enforcement only with explicit authorization and a resettable fixture.
- Record missing role contracts, acceptance criteria, build IDs, fixtures, or reset instructions as test limitations instead of inventing expected behavior.
- Preserve original evidence. Save annotations as language-suffixed derivatives and link both original and annotated artifacts.

## Completion standard

Deliver a scenario matrix, pass/fail/blocked results, severity-ranked findings, decisive evidence, remediation acceptance criteria, and a retest plan. A customer-reported fix becomes Verified only after independent repetition of the original scenario.
