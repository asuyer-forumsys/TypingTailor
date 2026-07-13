from __future__ import annotations

import json
from pathlib import Path

import pytest

from typingtailor.infrastructure.run_history_repository import JsonlRunHistoryRepository


def _sample_run(run_id: str) -> dict[str, object]:
    return {
        "run_id": run_id,
        "mode": "timed",
        "layout_id": "qwerty",
        "elapsed_seconds": 15.0,
        "total_events": 10,
        "error_count": 1,
    }


def test_append_and_read_runs_with_schema_version(tmp_path: Path) -> None:
    repo = JsonlRunHistoryRepository(tmp_path / "history.jsonl")

    repo.append_run(_sample_run("run-1"))
    repo.append_run(_sample_run("run-2"))

    runs = repo.list_runs()

    assert len(runs) == 2
    assert runs[0]["schema_version"] == 1
    assert runs[1]["schema_version"] == 1


def test_list_runs_skips_malformed_tail_record(tmp_path: Path) -> None:
    history = tmp_path / "history.jsonl"
    repo = JsonlRunHistoryRepository(history)

    repo.append_run(_sample_run("run-1"))
    with history.open("a", encoding="utf-8") as file:
        file.write('{"invalid_json": true')

    runs = repo.list_runs()
    assert len(runs) == 1
    assert runs[0]["run_id"] == "run-1"


def test_append_fails_when_lock_already_held(tmp_path: Path) -> None:
    history = tmp_path / "history.jsonl"
    repo = JsonlRunHistoryRepository(history)
    lock_path = history.with_suffix(".lock")
    lock_path.write_text("busy", encoding="utf-8")

    with pytest.raises(RuntimeError, match="lock"):
        repo.append_run(_sample_run("run-1"))


def test_records_are_json_objects_per_line(tmp_path: Path) -> None:
    history = tmp_path / "history.jsonl"
    repo = JsonlRunHistoryRepository(history)
    repo.append_run(_sample_run("run-1"))

    lines = history.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 1
    parsed = json.loads(lines[0])
    assert parsed["run_id"] == "run-1"
