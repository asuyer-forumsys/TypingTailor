from __future__ import annotations

from typingtailor.application.learning import LearningService
from typingtailor.infrastructure.learning_repository import InMemoryLearningProgressRepository


def test_initial_profile_starts_at_first_stage() -> None:
    repo = InMemoryLearningProgressRepository()
    service = LearningService(repository=repo)

    profile = service.get_profile()

    assert profile.current_stage_index == 0
    assert profile.unlocked_letters == "asdfjkl;"


def test_progression_advances_when_threshold_met() -> None:
    repo = InMemoryLearningProgressRepository()
    service = LearningService(repository=repo)

    updated = service.record_result(accuracy_percent=98.0, wpm=20.0)

    assert updated.current_stage_index == 1
    assert updated.unlocked_letters == "asdfjkl;gh"


def test_progression_does_not_advance_when_threshold_not_met() -> None:
    repo = InMemoryLearningProgressRepository()
    service = LearningService(repository=repo)

    updated = service.record_result(accuracy_percent=85.0, wpm=12.0)

    assert updated.current_stage_index == 0


def test_progress_persists_across_service_instances() -> None:
    repo = InMemoryLearningProgressRepository()

    service_a = LearningService(repository=repo)
    service_a.record_result(accuracy_percent=99.0, wpm=21.0)

    service_b = LearningService(repository=repo)
    profile = service_b.get_profile()

    assert profile.current_stage_index == 1


def test_reset_restores_initial_stage() -> None:
    repo = InMemoryLearningProgressRepository()
    service = LearningService(repository=repo)
    service.record_result(accuracy_percent=99.0, wpm=21.0)

    reset = service.reset_progress()

    assert reset.current_stage_index == 0
    assert reset.unlocked_letters == "asdfjkl;"
