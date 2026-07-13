"""Application service for deterministic run simulation."""

from __future__ import annotations

from collections.abc import Sequence

from typingtailor.domain.models import Run, RunConfig, RunResult, TypingEvent
from typingtailor.domain.scoring import score_run


class SessionRunner:
    """Runs scoring simulations without requiring any TUI integration."""

    def simulate(
        self,
        config: RunConfig,
        events: Sequence[TypingEvent],
        elapsed_seconds: float,
    ) -> RunResult:
        """Create a run aggregate and return deterministic scoring output."""
        run = Run(config=config, events=tuple(events))
        return score_run(run=run, elapsed_seconds=elapsed_seconds)
