"""Typing-session controller logic for the Textual TUI."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TypingSnapshot:
    """Derived typing state for rendering and metrics."""

    target_text: str
    typed_text: str
    cursor_index: int
    correct_count: int
    incorrect_count: int
    accuracy_percent: float
    completed: bool


class TypingSessionController:
    """Evaluates typed input against a fixed word-stream target."""

    def __init__(self, words: tuple[str, ...]) -> None:
        if not words:
            raise ValueError("words must not be empty")
        self._target_text = " ".join(words)

    @property
    def target_text(self) -> str:
        return self._target_text

    def evaluate(self, typed_text: str) -> TypingSnapshot:
        limited = typed_text[: len(self._target_text)]
        correct = 0
        for typed_char, expected_char in zip(limited, self._target_text):
            if typed_char == expected_char:
                correct += 1

        cursor_index = len(limited)
        incorrect = cursor_index - correct
        accuracy = 100.0 if cursor_index == 0 else (correct / cursor_index) * 100.0
        completed = cursor_index >= len(self._target_text)

        return TypingSnapshot(
            target_text=self._target_text,
            typed_text=limited,
            cursor_index=cursor_index,
            correct_count=correct,
            incorrect_count=incorrect,
            accuracy_percent=accuracy,
            completed=completed,
        )

    def render_with_cursor(self, snapshot: TypingSnapshot) -> str:
        """Render target stream with cursor marker at current progression point."""
        text = snapshot.target_text
        index = snapshot.cursor_index
        if snapshot.completed:
            return f"{text}[END]"
        return f"{text[:index]}[{text[index]}]{text[index + 1:]}"
