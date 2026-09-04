# Renacore Testing Dashboard — UX-QA Round 1

- Test date: 2026-09-04 (Asia/Qatar)
- Environment: `https://dashboard.testing.renacore.com`
- Build identifier: not exposed in the UI; request from product owner for regression traceability
- Viewports: 1440×900 desktop, 390×844 mobile spot-check
- Personas: Admin, Engineer, Executive Viewer, Maintenance Manager, Operator
- Fixture: `LNG Facility Demo` synthetic reference facility; asset `C-101 · Mixed Refrigerant Compressor`
- Safety boundary: read-only navigation and inspection only. Recommendation decisions, reprocessing, advisory model calls, work-order creation, and external submissions were not executed.
- Credential handling: credentials, tokens, cookies, and OAuth callback parameters are excluded from this report and evidence set.

## Executive summary

All five accounts authenticated successfully and could reach the common workspace. Desktop navigation, mobile home/navigation, overview, facility hierarchy, findings, and work-order surfaces rendered without console errors in the inspected flows.

Release recommendation: **do not accept the current build for role-sensitive operational use** until RQA-001 and RQA-002 are addressed. The highest-risk issue is an inconsistent action boundary: Executive Viewer and Operator correctly see no decision actions on the Findings page, but the same users are shown enabled `Reprocess`, `Approve`, `Reject`, and `Defer` controls on the asset detail page. No mutation was attempted, so backend enforcement remains unverified. Asset detail also required 20.463 seconds in a measured Executive Viewer run and returned about 5.88 MB for one 24-hour asset view.

## Annotated evidence index

Original screenshots remain unchanged. QA callouts are available in both Korean and English.

| Finding surface | Korean | English |
|---|---|---|
| Operator permission and expired window | [KO](evidence/annotated/operator-asset-actions-annotated-ko.png) | [EN](evidence/annotated/operator-asset-actions-annotated-en.png) |
| Slow asset-detail loading | [KO](evidence/annotated/asset-loading-annotated-ko.png) | [EN](evidence/annotated/asset-loading-annotated-en.png) |
| Work-order count contradiction | [KO](evidence/annotated/workflows-contradiction-annotated-ko.png) | [EN](evidence/annotated/workflows-contradiction-annotated-en.png) |
| Expired recommendation | [KO](evidence/annotated/findings-expired-annotated-ko.png) | [EN](evidence/annotated/findings-expired-annotated-en.png) |
| Raw/internal overview language | [KO](evidence/annotated/overview-annotated-ko.png) | [EN](evidence/annotated/overview-annotated-en.png) |
| Confidence and diagnostic-density clarity | [KO](evidence/annotated/asset-detail-annotated-ko.png) | [EN](evidence/annotated/asset-detail-annotated-en.png) |

## Issue register

| ID | Severity | Status | Finding | Personas |
|---|---:|---|---|---|
| RQA-001 | P1 | Open | Read-only roles receive enabled operational decision controls on asset detail | Executive Viewer, Operator |
| RQA-002 | P1 | Open | Asset detail takes ~20 seconds and transfers ~5.88 MB for one 24-hour view | All tested roles |
| RQA-003 | P2 | Open | Work Orders reports zero records while empty state claims an approved decision is awaiting handoff | All tested roles |
| RQA-004 | P2 | Open | Expired intervention window remains presented as an open actionable recommendation | All tested roles |
| RQA-005 | P2 | Open | Diagnostic detail exposes raw model/signal identifiers and a 50-item repetitive anomaly timeline | All tested roles |
| RQA-006 | P3 | Open | Overview exposes backend vocabulary (`not_evaluated`, `API Server`) in user-facing copy | All tested roles |

## Scenario matrix and results

| ID | Journey | Persona | Viewport | Expected | Result |
|---|---|---|---|---|---|
| S01 | Microsoft sign-in | All five | Desktop | Dedicated account reaches its assigned workspace | Pass |
| S02 | Persona identity | All five | Desktop | Correct role label is visible | Pass |
| S03 | Primary navigation | All five | Desktop | Overview, Facilities, Assets, Findings, Workflows are reachable | Pass |
| S04 | Fleet overview | Admin | Desktop | Metrics and tenant-scoped asset list render | Pass with copy issues (RQA-006) |
| S05 | Facility hierarchy | Admin | Desktop | Facility → system → assets hierarchy renders | Pass |
| S06 | Critical asset detail | All five | Desktop | Detail becomes usable within a reasonable wait | Fail (RQA-002) |
| S07 | Recommendation action visibility | All five | Desktop | Action controls are consistent with persona permissions across surfaces | Fail (RQA-001) |
| S08 | Open recommendation integrity | Admin | Desktop | Time window and current action state are coherent | Fail (RQA-004) |
| S09 | Work-order empty state | Admin | Desktop | Counts and empty-state explanation agree | Fail (RQA-003) |
| S10 | Diagnostic scanability | Admin | Desktop | Human-readable, bounded evidence supports a decision | Fail (RQA-005) |
| S11 | Mobile home | Admin | 390×844 | Prompt and primary actions fit the viewport | Pass |
| S12 | Mobile navigation drawer | Admin | 390×844 | Menu and account entry are operable and labeled | Pass |

## Detailed findings

### RQA-001 — Read-only roles receive operational decision controls on asset detail

- Severity: P1
- Status: Open
- Confidence: High for UI exposure; backend authorization unverified because no mutation was executed
- Personas: Executive Viewer, Operator
- Surface: Asset detail vs. Findings

Reproduction:

1. Sign in as Operator or Executive Viewer.
2. Open **Findings** and inspect the C-101 recommendation: Approve/Reject/Defer controls are absent.
3. Open **Overview**, select C-101, and wait for asset detail.
4. Scroll to Pipeline Status and Recommendation Review.
5. Observe enabled `Reprocess`, `Approve`, `Reject`, and `Defer` controls.

Expected: a persona without decision controls on Findings should not receive equivalent or more powerful controls through asset detail. Authorization and explanation should be consistent on every entry point.

Observed: the Findings page hides decision controls for Executive Viewer and Operator, while asset detail exposes enabled operational controls for both roles.

Impact: users may attempt actions outside their intended responsibility; if backend checks are also missing, this becomes an authorization and operational-integrity defect. Even with backend enforcement, the current UI creates false affordance and avoidable failure paths.

Evidence:

- [Operator asset actions](evidence/operator-asset-actions-visible.png)
- [Operator Findings without actions](evidence/operator-findings-no-actions.png)

Acceptance criteria:

- [ ] Every operational action uses one centrally defined permission policy across Findings, asset detail, and deep links.
- [ ] Executive Viewer and Operator either do not see prohibited actions or see a clearly disabled control with a useful reason.
- [ ] Direct API attempts for unauthorized roles return 403 without state change.
- [ ] Automated role-matrix tests cover Reprocess, Approve, Reject, and Defer on every entry point.

### RQA-002 — Asset detail is too slow and payload-heavy

- Severity: P1
- Status: Open
- Personas: All tested roles
- Surface: `/assets?assetId=asset_lng_mr_compressor_gb_2021`

Reproduction:

1. From Overview, open C-101 with the 24H range.
2. Measure from link activation until the C-101 detail heading replaces `Loading asset detail`.
3. Inspect the asset-dashboard response.

Expected: core asset context and risk summary become usable quickly; long histories load progressively or on demand.

Observed in a measured Executive Viewer run:

- usable heading after **20.463 seconds**;
- asset dashboard response approximately **5,875,813 bytes**;
- **12,870 telemetry points** across 9 signals for the initial view;
- **50 anomaly records** included immediately;
- browser resource timing recorded repeated asset requests lasting about 19.7–37.4 seconds.

Impact: operators cannot triage critical equipment promptly, slow links may appear hung, and repeated navigation multiplies API/browser cost.

Evidence:

- [Executive Viewer still loading after 12 seconds](evidence/executive-asset-loading-12s.png)
- [Operator still loading after 12 seconds](evidence/operator-asset-loading-12s.png)
- [Loaded asset detail](evidence/admin-asset-detail.png)

Acceptance criteria:

- [ ] Critical summary and first chart become usable within the agreed performance budget (recommended p75 ≤ 3 seconds on the test profile).
- [ ] Telemetry is downsampled to the chart's pixel/decision resolution or fetched per signal on demand.
- [ ] Anomalies are paginated/grouped and not shipped as an unbounded initial history.
- [ ] Navigation cancels or deduplicates superseded asset requests.
- [ ] Performance tests record payload bytes, server duration, and time-to-usable-detail.

### RQA-003 — Work-order counts contradict the empty-state explanation

- Severity: P2
- Status: Open
- Persona: All tested roles
- Surface: Workflows / Work Orders

Expected: zero total work orders should produce a true no-records message, or an awaiting-handoff item should be represented in the count/list with its lifecycle state.

Observed: summary cards show Total 0, Submitted 0, Failed 0, Completed 0, while the page states, “The decision is approved and awaiting tenant maintenance-system configuration.”

Impact: the user cannot tell whether a work item exists, whether action is required, or whether a handoff was lost.

Evidence: [Work Orders contradiction](evidence/admin-workflows.png)

Acceptance criteria:

- [ ] Summary totals, list rows, and empty-state copy are derived from the same lifecycle model.
- [ ] An approved-but-not-submitted item is visible and counted under a named state, or the message makes clear that no work-order record exists yet.
- [ ] The page names the next responsible actor and action when configuration is missing.

### RQA-004 — Expired intervention window remains actionable without warning

- Severity: P2
- Status: Open
- Surface: Findings and asset detail

Observed on 2026-09-04: the only open critical recommendation shows an intervention window of Aug 31, 2026, 10:48 AM through Sep 1, 2026, 10:48 AM. The row remains open and actionable without an expired/overdue treatment.

Impact: decision-makers can mistake stale timing for a current operational window, weakening urgency and auditability.

Evidence: [Open recommendation with past window](evidence/admin-findings.png)

Acceptance criteria:

- [ ] Past windows are labeled Overdue/Expired with elapsed time.
- [ ] The system defines whether decision actions remain valid after expiry and communicates that rule.
- [ ] Synthetic fixture generation keeps current-state scenarios temporally coherent or explicitly labels stale fixtures.

### RQA-005 — Diagnostic detail is not decision-scalable

- Severity: P2
- Status: Open
- Surface: Asset detail

Observed: the initial page renders 50 repetitive anomaly records, raw names such as `anomaly_detection_ensemble`, raw signal identifiers, internal model-availability prose, and high-precision physics values. The visible document contained roughly 24K characters during the run.

Impact: the decisive risk/recommendation is buried, scanning cost is high, and internal implementation terms are likely to be misread as operational language.

Evidence: [Asset detail](evidence/admin-asset-detail.png)

Acceptance criteria:

- [ ] Repeated anomalies are grouped into episodes or summarized with drill-down.
- [ ] User-facing labels replace raw model, signal, and rule identifiers.
- [ ] Numeric precision and units follow domain-appropriate formatting.
- [ ] The recommendation, evidence confidence, trend, and latest meaningful change remain above deep diagnostic history.

### RQA-006 — Overview exposes backend vocabulary

- Severity: P3
- Status: Open
- Surface: Overview

Observed: three assets display `not_evaluated`; supporting copy says “Assets returned by the API Server” and “API-returned tenant scope.”

Impact: business users receive implementation language instead of a clear operational status and next step.

Evidence: [Overview](evidence/admin-overview-desktop.png)

Acceptance criteria:

- [ ] `not_evaluated` is rendered as a human label such as “Not evaluated,” with reason/next update where available.
- [ ] Backend implementation wording is replaced with task-oriented copy.

## Passing evidence

- [Admin home — desktop](evidence/admin-home-desktop.png)
- [Facility hierarchy](evidence/admin-facility-map.png)
- [Admin home — mobile](evidence/admin-home-mobile-390x844.png)
- [Mobile navigation drawer](evidence/admin-nav-mobile-390x844.png)

## Limitations and retest requirements

- Product acceptance criteria, formal role-permission definitions, fixture reset instructions, and a build identifier were not supplied. RQA-001 is based on the explicit role labels and the product's own cross-surface behavior; product owner should confirm the intended matrix.
- Mutating controls were not activated. Backend authorization, persistence, duplicate prevention, work-order submission, advisory generation, and external integrations remain untested.
- Accessibility coverage was a semantic/keyboard-target spot-check, not a full WCAG audit with assistive technologies or contrast tooling.
- Regression requires a new QA build identifier and the same five dedicated personas. Each finding should be marked Verified, Reopened, or Blocked only after independent retest.
