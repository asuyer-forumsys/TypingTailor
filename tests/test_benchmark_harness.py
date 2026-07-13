from pathlib import Path

from typingtailor.benchmarks.responsiveness import evaluate_slo, load_results, save_results


def test_evaluate_slo_passes_for_good_metrics() -> None:
    passed, message = evaluate_slo(p50_ms=4.0, p95_ms=10.0, p99_ms=15.0)
    assert passed is True
    assert "PASS" in message


def test_evaluate_slo_fails_for_bad_metrics() -> None:
    passed, message = evaluate_slo(p50_ms=9.0, p95_ms=22.0, p99_ms=30.0)
    assert passed is False
    assert "FAIL" in message


def test_save_and_load_results_roundtrip(tmp_path: Path) -> None:
    output = tmp_path / "benchmark.json"
    save_results(output, {"p50_ms": 4.0, "p95_ms": 12.0, "p99_ms": 18.0})

    loaded = load_results(output)
    assert loaded["p50_ms"] == 4.0
    assert loaded["p95_ms"] == 12.0
    assert loaded["p99_ms"] == 18.0
