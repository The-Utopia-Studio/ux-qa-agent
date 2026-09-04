# Persona-permission matrix

Use this module when two or more roles share authenticated product surfaces or when an action affects operational state.

## Contract before execution

Create one row per capability and obtain the expected role result from product policy when available:

| Capability | Entry points | Role | UI expectation | API expectation | Mutation class | Fixture/reset |
|---|---|---|---|---|---|---|

Do not infer backend authorization from hidden or visible controls. If no authoritative role contract exists, test cross-surface consistency and label the expected policy as unresolved.

## Read-only pass

For every role:

1. Record the displayed identity and role.
2. Compare navigation and control visibility on list, detail, dialog, mobile, and direct deep-link entry points.
3. Reload and use back/forward navigation to detect client-only guards.
4. Record enabled, disabled-with-reason, hidden, and failed-load states separately.
5. Compare equivalent actions across surfaces.

## Authorized mutation pass

Run only with explicit authorization and a resettable fixture. Capture before state, perform one action, verify the response and persisted state, attempt a duplicate, then reset. An unauthorized role must receive a 403 or equivalent denial with no state change. A UI-only failure is not sufficient evidence of backend enforcement.

## Severity guide

- P0/P1: unauthorized sensitive mutation succeeds or cross-tenant data is exposed.
- P1: a role receives a credible enabled control for an operational action on one entry point but not another.
- P2: a restriction is enforced but produces misleading affordances or poor recovery.
