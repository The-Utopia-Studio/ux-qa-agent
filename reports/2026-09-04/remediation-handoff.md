# Renacore — Engineering Remediation and QA Handoff

## Ownership

The Renacore product team owns investigation, implementation, internal verification, and QA deployment. External UX-QA owns independent regression and final status.

## Requested order

1. RQA-001: reconcile authorization policy across asset detail, Findings, and API endpoints.
2. RQA-002: reduce initial asset payload and establish a time-to-usable-detail budget.
3. RQA-003/RQA-004: make lifecycle, counts, and time-window states coherent.
4. RQA-005/RQA-006: replace raw diagnostics with progressive, human-readable disclosure.

## Product-team return package

- root cause per finding;
- changed repositories, files, migrations, and services;
- exact role-permission matrix for all five personas;
- API authorization tests for Reprocess/Approve/Reject/Defer;
- before/after asset payload size and p50/p75/p95 time-to-usable-detail;
- automated tests added and complete command output;
- QA deployment URL and immutable build/commit identifier;
- fixture generation/reset timestamp;
- confirmation that external submissions and production mutations were not performed;
- explicit **Ready for QA** status.

## Independent acceptance

The product team should not mark these findings Verified. After a Ready for QA handoff, repeat the original role and performance scenarios and assign Verified, Reopened, or Blocked with fresh evidence.
