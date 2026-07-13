"""Core domain models for run simulation and scoring."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class RunMode(StrEnum):
    """Supported run mode identifiers."""

    TIMED = "timed"
    WORD_COUNT = "word_count"
    ZEN = "zen"
    LEARNING = "learning"


@dataclass(frozen=True)
class RunConfig:
    """Configuration for an individual run."""

    mode: RunMode
    layout_id: str
    duration_seconds: int | None = None
    target_word_count: int | None = None
    random_seed: int | None = None


@dataclass(frozen=True)
class TypingEvent:
    """A single expected-vs-typed word attempt at a point in time."""

    expected: str
    typed: str
    timestamp_ms: int


@dataclass(frozen=True)
class Run:
    """Immutable run aggregate used as scoring input."""

    config: RunConfig
    events: tuple[TypingEvent, ...]


@dataclass(frozen=True)
class RunResult:
    """Calculated scoring output for a run."""

    scoring_version: str
    elapsed_seconds: float
    total_events: int
    error_count: int
    correct_chars: int
    total_chars: int
    accuracy_percent: float
    wpm: float
