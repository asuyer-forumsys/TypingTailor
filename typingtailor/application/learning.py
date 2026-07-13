"""Application service for learning progression updates."""

from __future__ import annotations

from typing import Protocol

from typingtailor.domain.learning import LearningProfile, initial_profile


class LearningProgressRepository(Protocol):
    """Persistence contract for learning profile state."""

    def load(self) -> LearningProfile | None:
        """Load profile if it exists."""

    def save(self, profile: LearningProfile) -> None:
        """Persist the profile state."""


class LearningService:
    """Coordinates progression transitions and persistence."""

    def __init__(self, repository: LearningProgressRepository) -> None:
        self._repository = repository

    def get_profile(self) -> LearningProfile:
        return self._repository.load() or initial_profile()

    def record_result(self, accuracy_percent: float, wpm: float) -> LearningProfile:
        current = self.get_profile()
        updated = current.advance_if_eligible(accuracy_percent=accuracy_percent, wpm=wpm)
        self._repository.save(updated)
        return updated

    def reset_progress(self) -> LearningProfile:
        fresh = initial_profile()
        self._repository.save(fresh)
        return fresh
