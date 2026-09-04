#!/usr/bin/env python3
"""Summarize a UX-QA asset JSON payload without retaining its contents."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", nargs="?", help="JSON file; omit to read stdin")
    args = parser.parse_args()

    raw = Path(args.path).read_bytes() if args.path else sys.stdin.buffer.read()
    payload = json.loads(raw)
    series = payload.get("telemetrySeries") or []
    summary = {
        "bytes": len(raw),
        "anomalyCount": len(payload.get("anomalies") or []),
        "recommendationCount": len(payload.get("recommendations") or []),
        "telemetrySeriesCount": len(series),
        "telemetryPointCount": sum(len(item.get("points") or []) for item in series),
        "forecastPointCount": sum(len(item.get("forecastPoints") or []) for item in series),
    }
    json.dump(summary, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
