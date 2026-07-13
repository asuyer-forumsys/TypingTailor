"""Learning progression domain model and transition rules."""

from __future__ import annotations

from dataclasses import dataclass

STAGES: tuple[str, ...] = (
    "asdfjkl;",
    "asdfjkl;gh",
    "asdfjkl;ghrueiwoqptynmcvbxz",
)

REQUIRED_ACCURACY_PERCENT = 95.0
REQUIRED_WPM = 18.0


@dataclass(frozen=True)
class LearningProfile:
    """Persisted state for learning-mode progression."""

    current_stage_index: int

    @property
    def unlocked_letters(self) -> str:
        return STAGES[self.current_stage_index]

    def advance_if_eligible(self, accuracy_percent: float, wpm: float) -> LearningProfile:
        if accuracy_percent < REQUIRED_ACCURACY_PERCENT or wpm < REQUIRED_WPM:
            return self
        if self.current_stage_index >= len(STAGES) - 1:
            return self
        return LearningProfile(current_stage_index=self.current_stage_index + 1)


def initial_profile() -> LearningProfile:
    """Create the initial learning profile at stage zero."""
    return LearningProfile(current_stage_index=0)
