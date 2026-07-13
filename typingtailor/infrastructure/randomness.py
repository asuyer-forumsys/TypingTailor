"""Randomness adapters used to keep core behavior reproducible."""

from __future__ import annotations

from dataclasses import dataclass, field
from random import Random
from typing import Protocol


class RandomSource(Protocol):
    """Contract for deterministic random number generation."""

    def randint(self, a: int, b: int) -> int:
        """Return random integer N such that a <= N <= b."""


@dataclass
class PythonRandomSource:
    """Wrapper around random.Random with optional seeding."""

    seed: int | None = None
    _random: Random = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self._random = Random(self.seed)

    def randint(self, a: int, b: int) -> int:
        return self._random.randint(a, b)
