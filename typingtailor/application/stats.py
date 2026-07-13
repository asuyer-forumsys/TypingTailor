"""Statistics summary service."""

from __future__ import annotations

from typing import Protocol


class StatsRepository(Protocol):
    """Read contract for run-history-backed statistics."""

    def list_runs(self) -> list[dict[str, object]]:
        """Return all run records in chronological order."""


class StatsSummaryService:
    """Provides last-run summary for stats UI."""

    def __init__(self, repository: StatsRepository) -> None:
        self._repository = repository

    def latest_summary(self) -> dict[str, object] | None:
        runs = self._repository.list_runs()
        if not runs:
            return None
        return runs[-1]
