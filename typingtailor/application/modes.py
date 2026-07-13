"""Mode strategy implementations and registry."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from typingtailor.domain.models import RunConfig, RunMode, RunResult, TypingEvent
from typingtailor.domain.scoring import score_events


class ModeStrategy:
    """Contract for mode-specific completion and finalization behavior."""

    def is_complete(
        self, config: RunConfig, events: Sequence[TypingEvent], elapsed_seconds: float
    ) -> bool:
        """Return true when the mode should stop accepting input."""
        raise NotImplementedError

    def finalize(
        self, config: RunConfig, events: Sequence[TypingEvent], elapsed_seconds: float
    ) -> RunResult:
        """Return scored result for the mode-specific run."""
        del config
        return score_events(events=events, elapsed_seconds=elapsed_seconds)


class TimedModeStrategy(ModeStrategy):
    """Timed mode completes when elapsed time reaches configured duration."""

    def is_complete(
        self, config: RunConfig, events: Sequence[TypingEvent], elapsed_seconds: float
    ) -> bool:
        del events
        duration = config.duration_seconds
        if duration is None:
            raise ValueError("Timed mode requires duration_seconds")
        return elapsed_seconds >= float(duration)


class WordCountModeStrategy(ModeStrategy):
    """Word-count mode completes when event count reaches target words."""

    def is_complete(
        self, config: RunConfig, events: Sequence[TypingEvent], elapsed_seconds: float
    ) -> bool:
        del elapsed_seconds
        target = config.target_word_count
        if target is None:
            raise ValueError("Word-count mode requires target_word_count")
        return len(events) >= target


class ZenModeStrategy(ModeStrategy):
    """Zen mode never auto-completes; caller must explicitly stop."""

    def is_complete(
        self, config: RunConfig, events: Sequence[TypingEvent], elapsed_seconds: float
    ) -> bool:
        del config, events, elapsed_seconds
        return False


@dataclass(frozen=True)
class ModeRegistry:
    """Lookup for mode to strategy mappings."""

    strategies: Mapping[RunMode, ModeStrategy]

    @classmethod
    def default(cls) -> ModeRegistry:
        return cls(
            strategies={
                RunMode.TIMED: TimedModeStrategy(),
                RunMode.WORD_COUNT: WordCountModeStrategy(),
                RunMode.ZEN: ZenModeStrategy(),
            }
        )

    def get(self, mode: RunMode) -> ModeStrategy:
        try:
            return self.strategies[mode]
        except KeyError as exc:
            raise ValueError(f"No strategy registered for mode: {mode}") from exc
