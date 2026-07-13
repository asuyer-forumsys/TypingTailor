"""Application service for deterministic run simulation."""

from __future__ import annotations

from collections.abc import Sequence

from typingtailor.application.layouts import LayoutService
from typingtailor.application.modes import ModeRegistry
from typingtailor.domain.models import Run, RunConfig, RunResult, TypingEvent
from typingtailor.infrastructure.layouts_repository import InMemoryLayoutRepository


class SessionRunner:
    """Runs scoring simulations without requiring any TUI integration."""

    def __init__(
        self,
        registry: ModeRegistry | None = None,
        layout_service: LayoutService | None = None,
    ) -> None:
        self._registry = registry or ModeRegistry.default()
        self._layout_service = layout_service or LayoutService(
            repository=InMemoryLayoutRepository.with_builtins()
        )

    def simulate(
        self,
        config: RunConfig,
        events: Sequence[TypingEvent],
        elapsed_seconds: float,
    ) -> RunResult:
        """Create a run aggregate and return deterministic scoring output."""
        self._layout_service.require_layout(config.layout_id)
        run = Run(config=config, events=tuple(events))
        strategy = self._registry.get(config.mode)
        return strategy.finalize(
            config=run.config,
            events=run.events,
            elapsed_seconds=elapsed_seconds,
        )
