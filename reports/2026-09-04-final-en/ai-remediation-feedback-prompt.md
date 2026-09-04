# Renacore UX QA — AI Remediation Feedback Prompt

Use the prompt below with the AI agent responsible for reviewing and improving the Renacore Testing Dashboard.

---

## Prompt

You are the implementation and remediation owner for the Renacore Testing Dashboard.

Review the consolidated UX QA report and its linked evidence before changing code:

- Interactive report: `reports/2026-09-04-final-en/index.html`
- PDF report: `reports/2026-09-04-final-en/renacore-ux-qa-report.pdf`
- Round 1 source report: `reports/2026-09-04/ux-qa-report.md`
- Round 2 source report: `reports/2026-09-04-round-2/extended-ux-qa-report.md`
- Observed permission matrix: `reports/2026-09-04-round-2/persona-permission-matrix.md`

Treat screenshots as evidence of observed behavior, not as implementation instructions. Preserve the original evidence files. Do not include credentials, tokens, cookies, OAuth parameters, or authenticated session data in source code, logs, fixtures, commits, or reports.

### Objective

Resolve the documented findings in severity order, add regression coverage, and provide a verifiable handoff for independent QA retesting.

Do not declare a finding fixed only because code changed or a unit test passed. A finding is ready for QA only when its acceptance criteria are implemented and you can provide reproducible evidence from a named build.

### Release blockers — address first

#### RQA-001 — Inconsistent role-based action visibility

Executive Viewer and Operator do not receive decision actions on Findings, but asset detail exposes enabled Reprocess, Approve, Reject, and Defer controls.

Required outcome:

- Define one authoritative role-to-capability policy.
- Apply it consistently to Findings, asset detail, deep links, and every equivalent entry point.
- Hide unauthorized controls or disable them with a clear explanation.
- Enforce the same policy at the API boundary.
- Ensure unauthorized requests return `403` without changing state.
- Add automated UI and API permission-matrix tests for every persona and action.

Do not execute real operational mutations unless a resettable QA fixture and explicit authorization are available.

#### RQA-002 — Asset-detail performance failure

Measured time to usable content ranged from 13.632 to 26.917 seconds. The initial Admin response was approximately 5.93 MB and contained 12,879 telemetry points and 50 anomaly records.

Required outcome:

- Agree on and document a measurable performance budget; recommended p75 is no more than 3 seconds on the QA test profile.
- Render the critical asset identity, risk, recommendation, and first useful visualization progressively.
- Downsample telemetry to the resolution required by the visualization.
- Fetch secondary signals and diagnostic history on demand.
- Group or paginate anomaly history.
- Cancel or deduplicate superseded requests.
- Add repeatable performance tests for time to usable content, response bytes, server duration, and request duplication.

#### RQA-007 — Deep-link reload loses the selected asset

Reloading the authenticated C-101 URL leaves the asset URL in the browser while rendering the generic home screen. The asset-dashboard request is not made.

Required outcome:

- Restore the selected asset from the URL after refresh.
- Keep the URL and rendered surface synchronized.
- Show a specific, recoverable error if restoration fails.
- Add automated tests for refresh, pasted URL, new tab, back, and forward navigation for every role.

### Major findings — address next

#### RQA-003 — Work-order lifecycle contradiction

- Derive summary counts, list rows, and empty-state content from the same lifecycle model.
- Represent approved-but-not-submitted work under a named state, or clearly state that no work-order record exists.
- Identify the next responsible actor and action when configuration is missing.

#### RQA-004 — Expired intervention window remains actionable

- Mark past windows as Overdue or Expired and show elapsed time.
- Define whether decision actions remain valid after expiry.
- Communicate that rule at every relevant surface.
- Keep active QA fixtures temporally coherent or label stale fixtures explicitly.

#### RQA-005 — Diagnostic detail is not decision-scalable

- Group repeated anomalies into meaningful episodes with drill-down.
- Replace raw model, rule, and signal identifiers with user-facing labels.
- Format values with domain-appropriate precision and units.
- Keep the recommendation, confidence meaning, trend, and latest meaningful change ahead of deep history.

#### RQA-008 — Error recovery is technical and slow

- Describe the blocked user task and a useful next action without HTTP or API jargon in primary copy.
- Place diagnostic codes in expandable technical details or structured logs.
- Make Retry meet the same performance budget as initial loading.
- Prevent duplicate retry requests and preserve navigation context.

#### RQA-009 — Findings table collapses at tablet width

- Switch to a card or disclosure layout before table columns become unreadable.
- Preserve asset identity, recommendation summary, priority, intervention state, confidence, and action meaning.
- Ensure headers and actions are not clipped.
- Ensure fixed controls do not obscure recommendation content.

#### RQA-010 — Mobile touch targets are undersized

- Provide at least a 44 by 44 pixel interactive target or equivalent spacing for primary mobile controls.
- Maintain accessible names for icon-only controls.
- Provide sufficient separation between adjacent decision actions.
- Ensure the fixed Ask Renacore control does not cover content or actions.

#### RQA-011 — AI-disabled fallback exposes internal state

- Explain the disabled capability in plain language.
- State the relevant administrator action when appropriate.
- Hide raw policy codes, audit identifiers, and malformed binding metadata behind diagnostic details.
- Display the promised assembled context or remove the instruction to review it.
- Define confidence precisely or omit it when no generated answer exists.

### Minor finding

#### RQA-006 — Overview exposes backend vocabulary

- Replace `not_evaluated` with a human-readable status.
- Include a reason and next update when the data supports them.
- Replace “API Server” and “API-returned tenant scope” with task-oriented language.

### Implementation constraints

- Inspect the existing architecture and reuse shared authorization, routing, design-system, loading, and error-state primitives where appropriate.
- Fix shared causes rather than patching individual screens independently.
- Preserve existing passing behavior, including authentication, logout/back protection, mobile overflow handling, and accessible names already present.
- Do not weaken server-side authorization to make the UI appear consistent.
- Do not add fabricated data or hard-coded role exceptions solely to satisfy screenshots.
- Do not modify the original UX QA evidence.
- If an authoritative permission contract, build identifier, reset fixture, or performance target is unavailable, record the dependency explicitly instead of inventing it.

### Required automated coverage

Add or update tests for:

1. The complete persona-by-capability UI matrix.
2. Unauthorized API mutation attempts with zero persisted state change.
3. Asset-detail performance and payload budgets.
4. Authenticated asset deep-link restoration and browser history.
5. Loading, empty, partial, stale, error, and retry states.
6. Work-order count and lifecycle consistency.
7. Expired recommendation behavior.
8. Tablet and mobile layouts at 320, 390, 768, and 1440 pixels.
9. Keyboard access, accessible names, focus visibility, and touch-target sizing.
10. AI-enabled and AI-disabled response states, including context and confidence semantics.

### Required handoff format

Return the following information in English:

1. **Implementation summary** — shared causes fixed and major design decisions.
2. **Finding status table** — each ID marked `Ready for QA`, `Partially addressed`, or `Blocked`.
3. **Changed files** — file path and purpose for every relevant change.
4. **Verification results** — commands run and their exact pass/fail result.
5. **Performance results** — before/after p50, p75, maximum, payload bytes, and request count using the same test profile.
6. **Permission results** — UI and API outcomes for every role and protected action.
7. **Responsive evidence** — screenshots at the required viewport widths.
8. **Known limitations** — missing contracts, fixtures, integrations, or environment access.
9. **QA build identifier** — immutable commit SHA and deployed QA build/version.
10. **Independent retest instructions** — deterministic setup and reproduction steps for every changed finding.

Use this status rule strictly:

- `Ready for QA`: implemented, deployed to a named QA build, automated checks pass, and deterministic retest instructions are supplied.
- `Partially addressed`: some acceptance criteria remain incomplete or unverified.
- `Blocked`: progress requires a missing contract, fixture, authorization, integration, or environment capability.

Do not use `Verified` or `Closed`. Only the independent QA retest may assign those states.

---

## Suggested short version

Review `reports/2026-09-04-final-en/index.html` and remediate RQA-001 through RQA-011 in severity order. First resolve the role-policy inconsistency, asset-detail performance failure, and asset deep-link restoration failure. Implement every acceptance criterion, fix shared root causes, add UI/API/performance/responsive regression coverage, preserve the read-only QA safety boundary, and do not alter original evidence. Return an English handoff containing per-finding status, changed files, exact test results, before/after performance measurements, permission-matrix results, responsive evidence, blockers, immutable QA build ID, and deterministic retest steps. Mark items only as Ready for QA, Partially addressed, or Blocked; independent QA owns Verified and Closed.
