# UX-QA Round Workflow

## 1. Intake

- Identify product owner and QA owner.
- Record testing URL and build identifier.
- Define personas and expected permissions.
- Confirm fixtures, reset method, and freshness thresholds.
- List actions that are prohibited or require confirmation.
- Convert permitted actions into an explicit mutation boundary: read-only, resettable test mutation, external submission, and prohibited.
- Record the immutable build identifier or mark it unavailable.

## 2. Plan

Create a scenario matrix containing:

| ID | Journey | Persona | Viewport | Data state | Expected result | Risk |
|---|---|---|---|---|---|---|

Prioritize workflows that combine business impact, external integrations, authorization, persistence, and irreversible actions.

For each role-sensitive scenario, add the expected UI control state and expected API result. For each performance-sensitive scenario, add a measurable budget. If the expected permission or budget is unknown, record the dependency instead of assuming it.

## 3. Execute

For each scenario:

1. Reset or identify the test fixture.
2. Record role, viewport, timestamp, and fixture ID.
3. Execute the smallest complete user journey.
4. Compare the visible and persisted result with the expected outcome.
5. Capture screenshots at decisive moments.
6. Stop before prohibited external actions.

When an extended module applies, follow its reference procedure and attach its matrix or measurement output to the round:

- permissions: `references/persona-permission-matrix.md`;
- data states: `references/data-state-fixtures.md`;
- performance: `references/performance-budget.md`;
- consistency and persistence: `references/cross-surface-integrity.md`;
- AI surfaces: `references/ai-response-evaluation.md`;
- annotated evidence: `references/annotated-evidence.md`.

## 4. Synthesize

- Deduplicate symptoms that share one root cause.
- Separate data/setup blockers from product defects.
- Rank findings by user and operational impact.
- Record passing regression scenarios so fixes do not regress.
- Distinguish product defects from missing role contracts, unavailable fixtures, and intentionally blocked mutations.

## 5. Handoff

Send the product owner:

- issue register;
- evidence;
- reproduction steps;
- acceptance criteria;
- requested build and fixture identifiers;
- Ready for QA handoff requirements.

## 6. Independent retest

- Use the product owner’s new QA build.
- Repeat the original scenario without relying only on developer evidence.
- Mark Verified, Reopened, or Blocked.
- Update the final report and issue tracker.
