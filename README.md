# UX&QA Agent

Evidence-driven UX/UI quality assurance for teams validating authenticated web products across personas, workflows, responsive breakpoints, data states, and role permissions.

## What it does

The agent turns a product URL, test accounts, personas, scope, and acceptance criteria into:

- an executable UX-QA plan;
- role- and journey-based browser tests;
- timestamped screenshot evidence;
- severity-ranked findings;
- remediation handoffs for the product owner;
- regression results with Verified, Reopened, and Blocked decisions;
- an optional report dashboard or Markdown/PDF report;
- persona-permission matrices with UI and API expectations;
- performance and payload measurements tied to user-visible waits;
- bilingual annotated evidence while preserving original screenshots.

## Intended users

- UX and product designers
- QA engineers
- product managers
- implementation teams preparing a build for external UX-QA
- client-service teams validating a customer-owned testing environment

## Operating model

The product owner fixes issues in its own repositories and environments. The UX&QA Agent independently validates the testing build and produces evidence. A product owner’s internal verification does not automatically close an external UX-QA finding.

```mermaid
flowchart LR
    A["Product owner deploys QA build"] --> B["UX&QA Agent tests"]
    B --> C["Evidence and findings"]
    C --> D["Product owner remediates"]
    D --> E["Product owner marks Ready for QA"]
    E --> F["UX&QA Agent independently retests"]
    F --> G["Verified, Reopened, or Blocked"]
```

## Quick start

1. Open the agent in Codex or the approved Studio OS runtime.
2. Provide the testing URL.
3. Provide the test scope, personas, and role expectations.
4. Provide dedicated test accounts through an approved secret-sharing method.
5. Identify actions that are safe to execute and actions that must stop before external submission.
6. Ask the agent to create the test plan.
7. Review the plan and authorize execution.
8. Receive the evidence-backed report and remediation handoff.
9. After the product team returns a fixed build, ask for an independent regression retest.

## Required inputs

- testing-environment URL;
- test scope and target journeys;
- personas and expected permissions;
- dedicated test accounts or an existing authenticated browser session;
- known data fixtures and reset instructions;
- acceptance criteria;
- prohibited or high-risk actions;
- issue tracker or reporting destination, if applicable.

## Outputs

- UX-QA test plan;
- scenario matrix;
- screenshots and annotations;
- issue register with severity, impact, reproduction, and required action;
- product-owner remediation handoff;
- regression verification matrix;
- optional Linear/8090 updates;
- optional shareable report dashboard.

## Connectors

See [docs/connectors.md](docs/connectors.md).

## Safety

- Never include passwords, tokens, cookies, or customer secrets in reports or Git history.
- Use dedicated non-production test accounts.
- Do not perform real external submissions, purchases, destructive actions, or production mutations without explicit authorization.
- Separate product-owner internal verification from independent UX-QA acceptance.

## Package contents

- [SKILL.md](SKILL.md): Codex skill entrypoint and module router
- [AGENT.md](AGENT.md): reusable agent instructions
- [agent.yaml](agent.yaml): registry metadata
- [workflows/ux-qa-round.md](workflows/ux-qa-round.md): execution workflow
- [references](references): permission, data-state, performance, integrity, AI, and evidence modules
- [scripts/summarize_asset_payload.py](scripts/summarize_asset_payload.py): deterministic asset payload summary
- [templates/finding.md](templates/finding.md): finding format
- [templates/remediation-handoff.md](templates/remediation-handoff.md): customer engineering handoff
- [docs/connectors.md](docs/connectors.md): connector status and requirements
