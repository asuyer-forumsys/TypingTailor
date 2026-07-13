"""JSONL repository for durable run-history persistence."""

from __future__ import annotations

import json
import os
from contextlib import contextmanager
from pathlib import Path
from typing import Any


class JsonlRunHistoryRepository:
    """Append-only JSONL run history with simple lock-file coordination."""

    def __init__(self, file_path: Path, schema_version: int = 1) -> None:
        self._file_path = file_path
        self._lock_path = file_path.with_suffix(".lock")
        self._schema_version = schema_version

    @contextmanager
    def _acquire_lock(self) -> Any:
        try:
            fd = os.open(self._lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError as exc:
            raise RuntimeError("run-history lock is already held") from exc

        try:
            os.close(fd)
            yield
        finally:
            self._lock_path.unlink(missing_ok=True)

    def append_run(self, run: dict[str, object]) -> None:
        """Append a run record as one JSON object line."""
        record = {"schema_version": self._schema_version, **run}
        self._file_path.parent.mkdir(parents=True, exist_ok=True)

        with self._acquire_lock():
            with self._file_path.open("a", encoding="utf-8") as file:
                file.write(json.dumps(record, sort_keys=True))
                file.write("\n")
                file.flush()
                os.fsync(file.fileno())

    def list_runs(self) -> list[dict[str, object]]:
        """Return all parseable run records, skipping malformed tail lines."""
        if not self._file_path.exists():
            return []

        runs: list[dict[str, object]] = []
        lines = self._file_path.read_text(encoding="utf-8").splitlines()

        for index, line in enumerate(lines):
            if not line.strip():
                continue
            try:
                data = json.loads(line)
            except json.JSONDecodeError:
                # Tail corruption recovery: only ignore malformed trailing record.
                if index == len(lines) - 1:
                    break
                raise RuntimeError("Malformed non-tail run-history record encountered")

            if not isinstance(data, dict):
                raise RuntimeError("Run-history record must be a JSON object")
            runs.append(data)

        return runs
