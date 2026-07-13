# Responsiveness Benchmark and SLO Policy

## Goal
Track keypress-to-render responsiveness with measurable SLO thresholds and enforce them in CI.

## SLO Thresholds
- p50 <= 8 ms
- p95 <= 16 ms
- p99 <= 25 ms

## Reproducible Local Run
```bash
source .venv/bin/activate
python scripts/benchmark_responsiveness.py --samples 200 --output benchmark-results/responsiveness.json
```

## CI Gate
CI runs the same script. If SLO thresholds are exceeded, the step fails and blocks merge.

## Output Artifact
The harness writes JSON metrics to `benchmark-results/responsiveness.json`.
