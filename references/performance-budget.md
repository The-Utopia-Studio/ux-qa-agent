# Performance budget

Use this module for dashboards, large datasets, charts, AI responses, or any observed wait that interrupts a primary task.

## Measure the user-visible boundary

Record navigation start, first meaningful summary, first usable control, and completed background detail separately. Do not use network-idle as the sole UX metric.

Capture:

- time to usable content, with p50/p75/p95 when repeated runs are feasible;
- response duration, encoded bytes, and decoded bytes when exposed;
- collection counts such as telemetry points, anomalies, and rows;
- duplicate or superseded requests;
- rendering or interaction stalls;
- cache-warm and cache-cold behavior;
- cancellation when the user navigates away.

If the product has no budget, propose one and label it as a recommendation. A useful dashboard starting point is p75 ≤ 3 seconds for the critical summary while deep history loads progressively.

Use `scripts/summarize_asset_payload.py` for JSON payloads that contain `anomalies`, `telemetrySeries`, or `recommendations`.
