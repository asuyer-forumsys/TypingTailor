from itertools import product

import pytest

from typingtailor.application.layouts import LayoutService
from typingtailor.application.session_runner import SessionRunner
from typingtailor.domain.models import RunConfig, RunMode, TypingEvent
from typingtailor.infrastructure.layouts_repository import InMemoryLayoutRepository


@pytest.mark.parametrize(
    ("mode", "layout_id"),
    tuple(
        product(
            (RunMode.TIMED, RunMode.WORD_COUNT, RunMode.ZEN),
            ("qwerty", "colemak", "dvorak"),
        )
    ),
)
def test_builtin_layouts_are_usable_in_all_modes(mode: RunMode, layout_id: str) -> None:
    service = LayoutService(repository=InMemoryLayoutRepository.with_builtins())
    runner = SessionRunner(layout_service=service)

    config = RunConfig(
        mode=mode,
        layout_id=layout_id,
        duration_seconds=15 if mode is RunMode.TIMED else None,
        target_word_count=50 if mode is RunMode.WORD_COUNT else None,
    )
    events = (
        TypingEvent(expected="one", typed="one", timestamp_ms=10),
        TypingEvent(expected="two", typed="two", timestamp_ms=20),
    )

    result = runner.simulate(config=config, events=events, elapsed_seconds=15.0)

    assert result.total_events == 2
