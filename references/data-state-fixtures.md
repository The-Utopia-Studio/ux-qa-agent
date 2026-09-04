# Data-state fixtures

Use this module when decisions depend on freshness, completeness, lifecycle state, or collection size.

## Required fixture catalog

Prefer named, resettable fixtures for:

- empty and first-use;
- normal success;
- partial data or one missing dependency;
- stale data with a known age;
- malformed or out-of-domain values;
- permission denied, not found, conflict, throttling, and server failure;
- slow response and interrupted response;
- large collections, long labels, and pagination boundaries.

For each fixture record its ID, creation/reset command, owner, timestamp, expected UI, and whether the state is synthetic. Never create destructive states in production.

## Evaluation

Check that the user can distinguish no data, not yet evaluated, stale data, loading, permission denial, and system failure. Error and empty states must name the affected object, preserve safe input, explain the next action, and avoid showing a success summary that contradicts the state.
