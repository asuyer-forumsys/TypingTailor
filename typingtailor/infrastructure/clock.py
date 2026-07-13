"""Clock adapters used to make time-dependent logic deterministic in tests."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Protocol


class Clock(Protocol):
    """Contract for components that provide current time."""

    def now(self) -> datetime:
        """Return the current UTC timestamp."""


@dataclass(frozen=True)
class FrozenClock:
    """Test clock that always returns a fixed instant."""

    instant: datetime

    def now(self) -> datetime:
        return self.instant


class SystemClock:
    """Production clock using the host system time."""

    def now(self) -> datetime:
        return datetime.now(tz=UTC)
