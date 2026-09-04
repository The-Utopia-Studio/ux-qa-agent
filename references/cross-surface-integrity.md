# Cross-surface integrity

Use this module when the same entity or lifecycle appears in summaries, lists, details, notifications, dialogs, or external handoffs.

## Reconciliation table

| Entity/metric | Summary | List | Detail | Persisted/API | Expected invariant |
|---|---|---|---|---|---|

Check counts, status, severity, confidence definition, timestamps/time zone, ownership, action availability, and identifiers. Refresh and revisit the entity after any authorized mutation. Zero-count and empty-state messages must derive from the same lifecycle model.

Treat two numerically different confidence values as acceptable only when both are named, defined, and tied to distinct evidence. Treat expired or stale timestamps as a state, not merely a date string.
