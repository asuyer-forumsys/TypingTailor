from datetime import UTC, datetime

from typingtailor.infrastructure.clock import FrozenClock


def test_frozen_clock_always_returns_same_instant() -> None:
    instant = datetime(2026, 7, 13, 12, 0, tzinfo=UTC)
    clock = FrozenClock(instant)

    assert clock.now() == instant
    assert clock.now() == instant
