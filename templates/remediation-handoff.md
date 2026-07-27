# {{PRODUCT}} — Engineering Remediation and QA Handoff

## Ownership

The product team owns investigation, implementation, internal verification, and deployment to its QA environment. The external UX-QA team owns the independent regression retest and final finding status.

## Findings

| Finding | Severity | Product-team status | Fix reference | Internal evidence | Ready for QA |
|---|---:|---|---|---|---|
| {{ID}} | {{SEVERITY}} | {{Fixed|Partial|Blocked}} | {{PR_OR_COMMIT}} | {{LINK}} | {{Yes|No}} |

## Required product-team return

- root cause per finding;
- files and services changed;
- migrations or fixture-reset commands;
- automated tests added;
- complete test commands and results;
- QA deployment URL and build identifier;
- before/after evidence;
- remaining limitations;
- data reset timestamp and fixture/run IDs;
- confirmation that prohibited external actions were not executed;
- named owner for unresolved work;
- explicit Ready for QA status.

## Independent acceptance

The product team must not mark the external UX-QA finding Verified. The external UX-QA team independently repeats the scenario and assigns Verified, Reopened, or Blocked.

