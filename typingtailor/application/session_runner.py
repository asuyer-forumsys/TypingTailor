"""Application service for deterministic run simulation."""

from __future__ import annotations

from collections.abc import Sequence

from typingtailor.application.modes import ModeRegistry
from typingtailor.domain.models import Run, RunConfig, RunResult, TypingEvent


class SessionRunner:
    """Runs scoring simulations without requiring any TUI integration."""

    def __init__(self, registry: ModeRegistry | None = None) -> None:
        self._registry = registry or ModeRegistry.default()

    def simulate(
        self,
        config: RunConfig,
        events: Sequence[TypingEvent],
        elapsed_seconds: float,
    ) -> RunResult:
        """Create a run aggregate and return deterministic scoring output."""
        run = Run(config=config, events=tuple(events))
        strategy = self._registry.get(config.mode)
        return strategy.finalize(
            config=run.config,
            events=run.events,
            elapsed_seconds=elapsed_seconds,
        )
