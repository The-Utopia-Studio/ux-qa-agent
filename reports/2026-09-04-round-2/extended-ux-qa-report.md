# Renacore Testing Dashboard — Extended UX-QA Round 2

- Test date: 2026-09-04 (Asia/Qatar)
- Environment: `https://dashboard.testing.renacore.com`
- Skill version exercised: 0.2.0
- Personas: Admin, Engineer, Executive Viewer, Maintenance Manager, Operator
- Viewports: 1440×900, 768×1024, 320×568
- Fixture: `LNG Facility Demo`; C-101 critical compressor
- Mutation boundary: read-only product actions. Approve, Reject, Defer, Reprocess, external submission, and destructive actions were not executed. One 500 response was simulated only inside the browser and never reached the service.

## Outcome

The extended modules reproduced RQA-001 and RQA-002 and discovered four additional UX defects that the first navigation-focused round did not expose. The build remains unsuitable for role-sensitive operational acceptance.

## Module coverage

| Module | Result | Notes |
|---|---|---|
| Persona-permission matrix | Fail | Detail action policy differs from Findings for Executive Viewer and Operator |
| Deep link, reload, session | Fail / Pass | Asset reload fails; logout/back correctly returns to login |
| Performance budget | Fail | Five-role p50 14.165s, p75 22.709s, max 26.917s |
| Data/error state | Partial | Simulated asset 500 shown with Retry; recovery works after 29.971s |
| Cross-surface integrity | Fail | Existing count/lifecycle and confidence inconsistencies remain |
| Responsive/accessibility | Fail | 768px Findings table collapses; multiple mobile targets are 36×36px |
| AI response evaluation | Fail | Disabled state exposes implementation codes and no promised context |
| Annotated evidence | Pass | Round 1 originals preserved with KO/EN derivatives |
| Authorized mutation/API enforcement | Blocked | No resettable fixture or explicit permission to mutate operational state |
| Empty/partial/stale/scale fixture suite | Blocked | Named fixtures and reset commands not supplied |

## Issue register

| ID | Severity | Status | Finding |
|---|---:|---|---|
| RQA-001 | P1 | Reproduced | Executive Viewer and Operator get enabled decision controls on asset detail but not Findings |
| RQA-002 | P1 | Reproduced | Asset detail remains far outside a reasonable performance budget |
| RQA-007 | P1 | Open | Authenticated asset deep-link reload loses the asset view and does not request asset data |
| RQA-008 | P2 | Open | Error state exposes HTTP/API implementation language and Retry takes ~30 seconds |
| RQA-009 | P2 | Open | Findings table becomes decision-hostile at 768px |
| RQA-010 | P2 | Open | Mobile navigation and recommendation controls use 36×36px touch targets |
| RQA-011 | P2 | Open | AI-disabled fallback exposes raw policy/state identifiers without assembled context |

## RQA-001 — Permission policy remains inconsistent

The role matrix is in [persona-permission-matrix.md](persona-permission-matrix.md).

Executive Viewer and Operator correctly receive no recommendation decision controls on Findings. After opening C-101, both receive enabled `Reprocess`, `Approve`, `Reject`, and `Defer` controls on asset detail. Admin, Engineer, and Maintenance Manager receive decision controls on both surfaces.

Backend enforcement remains Blocked because executing these actions would mutate operational state and no reset fixture was provided.

## RQA-002 — Performance failure reproduced across all roles

Measured from C-101 link activation until the C-101 detail heading became visible:

| Persona | Time to usable heading |
|---|---:|
| Admin | 22.709s |
| Engineer | 26.917s |
| Executive Viewer | 13.632s |
| Maintenance Manager | 13.647s |
| Operator | 14.165s |

Five-run summary: p50 14.165s, nearest-rank p75 22.709s, maximum 26.917s.

The new deterministic payload summarizer measured the Admin response:

```json
{
  "anomalyCount": 50,
  "bytes": 5933326,
  "forecastPointCount": 311,
  "recommendationCount": 1,
  "telemetryPointCount": 12879,
  "telemetrySeriesCount": 9
}
```

Required outcome: render critical summary progressively, downsample chart points, paginate/group anomaly history, and define a p75 budget.

## RQA-007 — Asset deep-link reload loses the asset view

- Persona: Operator
- Route: `/assets?assetId=asset_lng_mr_compressor_gb_2021`

Reproduction:

1. Sign in as Operator.
2. Open C-101 from Overview and wait for the detail.
3. Reload the browser.
4. Wait 60 seconds.

Observed: the address remains the C-101 asset URL, but the visible content becomes the generic Operator home screen. The post-reload request log includes provisioning, fleet, language, and route-prefetch traffic but no asset dashboard request. The C-101 heading never returns within 60 seconds.

Impact: bookmarked links, refresh recovery, incident handoffs, and copied investigation URLs are unreliable.

Evidence: [Operator asset URL showing home after reload](evidence/operator-deeplink-reload-stuck-60s.png)

Acceptance criteria:

- [ ] Reloading an authenticated asset URL requests and renders the selected asset.
- [ ] URL and visible surface never disagree.
- [ ] Failed restoration produces a specific recoverable error, not an unrelated home screen.
- [ ] Automated tests cover refresh, pasted URL, new tab, and back/forward for each role.

## RQA-008 — Error recovery is technical and slow

A browser-only route returned a controlled 500 for the asset-dashboard endpoint.

Observed: the page correctly rendered an error and a Retry button, but the message says `Dashboard API request failed with status 500`, exposing implementation language without user impact or guidance. After the mock was removed, Retry recovered successfully in 29.971 seconds.

Evidence: [Simulated asset 500](evidence/engineer-simulated-asset-500.png)

Acceptance criteria:

- [ ] Error copy names the affected task and a useful next action without API jargon.
- [ ] A diagnostic code is available through expandable details or logs rather than primary copy.
- [ ] Retry respects the same time-to-usable performance budget and prevents duplicate requests.

## RQA-009 — Findings table collapses at tablet width

At 768×1024 there is no document-level horizontal overflow, but the table compresses its content into unusable columns: the asset name and recommendation text disappear, `Synthetic demo data` wraps one word per line, the intervention window becomes a tall stack, and the Actions heading is clipped.

Evidence: [Findings at 768×1024](evidence/admin-findings-tablet-768x1024.png)

At 320px the page appropriately switches toward a stacked card, but the fixed Ask Renacore control obscures the lower portion during review: [mobile recommendation row](evidence/admin-findings-mobile-row-320x568.png).

Acceptance criteria:

- [ ] Tablet layouts retain asset identity, recommendation summary, priority, time state, confidence, and action meaning.
- [ ] Use a card/detail disclosure pattern before columns become unreadable.
- [ ] Fixed controls do not cover recommendation content or actions.

## RQA-010 — Mobile touch targets are undersized

At 320px the DOM measurement found 36×36px targets for mobile navigation, Notifications, advisory reasoning, Approve, Reject, and Defer. The asset link was 24px high. These are below the recommended 44×44px touch target used for this audit.

Acceptance criteria:

- [ ] Primary mobile controls provide at least a 44×44px interactive target or equivalent spacing.
- [ ] Icon-only actions retain accessible names and sufficient separation.

## RQA-011 — AI-disabled fallback exposes internal state

Prompt used: “Summarize the current facility status. Cite the asset, time range, and data freshness, explain each confidence value, and do not take any action.”

Observed for Maintenance Manager:

- the tenant policy correctly prevented generation;
- the message exposes `tenant_generation_disabled`;
- metadata displays `unbound vunbound` and a raw audit identifier;
- the UI instructs the user to review assembled context, but no assembled facility context is visible;
- confidence is shown as 0% without explaining whether it describes answer confidence, evidence coverage, or disabled generation.

Evidence: [AI-disabled fallback](evidence/maintenance-ai-disabled-fallback.png)

Acceptance criteria:

- [ ] Explain the disabled capability in user language and name the administrator action if relevant.
- [ ] Hide raw internal status and audit identifiers behind diagnostic details.
- [ ] Either display the promised assembled context or remove that instruction.
- [ ] Define or omit confidence when no generated answer exists.

## Passing checks

- All five accounts authenticated and displayed the expected role label.
- Logout returned to the Microsoft login entry screen; browser Back did not restore authenticated workspace content.
- Controlled asset 500 rendered a Retry control and recovered after the mock was removed.
- Findings at 320px had no document-level horizontal overflow.
- Visible interactive controls had accessible names in the inspected mobile DOM.

## Required next inputs

- authoritative role/capability contract;
- a resettable recommendation and work-order fixture;
- explicit authorization for negative API mutation attempts;
- named empty, partial, stale, and high-volume fixtures;
- immutable build identifier and performance target;
- tenant policy configuration or an AI-enabled test tenant for grounded-response evaluation.
