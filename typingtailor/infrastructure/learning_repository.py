"""In-memory learning profile repository for early delivery and tests."""

from __future__ import annotations

from dataclasses import dataclass

from typingtailor.domain.learning import LearningProfile


@dataclass
class InMemoryLearningProgressRepository:
    """Simple in-memory storage for learning progression state."""

    _profile: LearningProfile | None = None

    def load(self) -> LearningProfile | None:
        return self._profile

    def save(self, profile: LearningProfile) -> None:
        self._profile = profile
