"""Pure scoring functions for deterministic run evaluation."""

from __future__ import annotations

from collections.abc import Sequence

from typingtailor.domain.models import Run, RunResult, TypingEvent

SCORING_VERSION = "1.0"


def _correct_char_count(expected: str, typed: str) -> int:
    return sum(
        1 for expected_char, typed_char in zip(expected, typed) if expected_char == typed_char
    )


def score_events(events: Sequence[TypingEvent], elapsed_seconds: float) -> RunResult:
    """Score a sequence of typing events with deterministic formulas."""
    if elapsed_seconds <= 0:
        raise ValueError("elapsed_seconds must be greater than zero")

    total_events = len(events)
    error_count = sum(1 for event in events if event.expected != event.typed)

    total_chars = 0
    correct_chars = 0
    for event in events:
        total_chars += len(event.expected)
        correct_chars += _correct_char_count(event.expected, event.typed)

    accuracy_percent = 100.0 if total_chars == 0 else (correct_chars / total_chars) * 100.0
    minutes = elapsed_seconds / 60.0
    wpm = 0.0 if minutes == 0 else (correct_chars / 5.0) / minutes

    return RunResult(
        scoring_version=SCORING_VERSION,
        elapsed_seconds=elapsed_seconds,
        total_events=total_events,
        error_count=error_count,
        correct_chars=correct_chars,
        total_chars=total_chars,
        accuracy_percent=accuracy_percent,
        wpm=wpm,
    )


def score_run(run: Run, elapsed_seconds: float) -> RunResult:
    """Score an immutable run aggregate."""
    return score_events(events=run.events, elapsed_seconds=elapsed_seconds)
