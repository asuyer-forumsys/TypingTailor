#!/usr/bin/env python3
"""Deterministic responsiveness benchmark harness for CI SLO checks."""

from __future__ import annotations

import argparse
import statistics
import time
from pathlib import Path

from typingtailor.benchmarks.responsiveness import evaluate_slo, save_results


def _measure_fixture(samples: int) -> list[float]:
    # Simulate keypress-to-render work with deterministic computation.
    timings_ms: list[float] = []
    for _ in range(samples):
        start = time.perf_counter()
        _ = sum(i * i for i in range(1500))
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        timings_ms.append(elapsed_ms)
    return timings_ms


def _percentile(values: list[float], percentile: float) -> float:
    values_sorted = sorted(values)
    if not values_sorted:
        return 0.0
    index = int(round((len(values_sorted) - 1) * percentile))
    return values_sorted[index]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=200)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("benchmark-results/responsiveness.json"),
    )
    args = parser.parse_args()

    timings = _measure_fixture(samples=args.samples)
    result = {
        "p50_ms": round(_percentile(timings, 0.50), 4),
        "p95_ms": round(_percentile(timings, 0.95), 4),
        "p99_ms": round(_percentile(timings, 0.99), 4),
        "mean_ms": round(statistics.fmean(timings), 4),
        "samples": float(args.samples),
    }

    save_results(args.output, {k: float(v) for k, v in result.items() if k.endswith("_ms")})
    passed, message = evaluate_slo(
        p50_ms=result["p50_ms"],
        p95_ms=result["p95_ms"],
        p99_ms=result["p99_ms"],
    )
    print(message)
    print(f"Results written to: {args.output}")
    return 0 if passed else 2


if __name__ == "__main__":
    raise SystemExit(main())
