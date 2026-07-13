"""Responsiveness SLO helpers and reproducible benchmark persistence."""

from __future__ import annotations

import json
from pathlib import Path

SLO_P50_MS = 8.0
SLO_P95_MS = 16.0
SLO_P99_MS = 25.0


def evaluate_slo(p50_ms: float, p95_ms: float, p99_ms: float) -> tuple[bool, str]:
    """Evaluate responsiveness metrics against SLO thresholds."""
    passed = p50_ms <= SLO_P50_MS and p95_ms <= SLO_P95_MS and p99_ms <= SLO_P99_MS
    if passed:
        return True, (
            f"PASS p50={p50_ms:.2f}ms p95={p95_ms:.2f}ms p99={p99_ms:.2f}ms "
            f"(limits {SLO_P50_MS}/{SLO_P95_MS}/{SLO_P99_MS}ms)"
        )
    return False, (
        f"FAIL p50={p50_ms:.2f}ms p95={p95_ms:.2f}ms p99={p99_ms:.2f}ms "
        f"(limits {SLO_P50_MS}/{SLO_P95_MS}/{SLO_P99_MS}ms)"
    )


def save_results(path: Path, result: dict[str, float]) -> None:
    """Save benchmark metrics to JSON for reproducible reporting."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")


def load_results(path: Path) -> dict[str, float]:
    """Load benchmark metrics from JSON."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Benchmark file must contain a JSON object")
    return {
        "p50_ms": float(data["p50_ms"]),
        "p95_ms": float(data["p95_ms"]),
        "p99_ms": float(data["p99_ms"]),
    }
