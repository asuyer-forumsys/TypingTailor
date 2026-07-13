"""Interactive TUI runtime for TypingTailor."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from uuid import uuid4

from typingtailor.application.layouts import LayoutService
from typingtailor.application.session_runner import SessionRunner
from typingtailor.application.stats import StatsSummaryService
from typingtailor.domain.models import RunConfig, RunMode, TypingEvent
from typingtailor.infrastructure.layouts_repository import InMemoryLayoutRepository
from typingtailor.infrastructure.run_history_repository import JsonlRunHistoryRepository
from typingtailor.ui.tui.settings import LayoutSettingsController
from typingtailor.ui.tui.stats_screen import render_stats_screen


class ConsoleIO:
    """Real terminal I/O adapter."""

    def prompt(self, text: str) -> str:
        return input(text)

    def write(self, text: str) -> None:
        print(text)


@dataclass
class InMemoryIO:
    """Test I/O adapter for deterministic interactive flow tests."""

    inputs: list[str]
    outputs: list[str] = field(default_factory=list)

    def prompt(self, text: str) -> str:
        self.outputs.append(text)
        if not self.inputs:
            raise RuntimeError("No more scripted input available")
        return self.inputs.pop(0)

    def write(self, text: str) -> None:
        self.outputs.append(text)


def bootstrap_message() -> str:
    """Startup banner shown before interactive loop starts."""
    return "TypingTailor interactive TUI"


class TypingTailorApp:
    """Main interactive runtime loop for TypingTailor."""

    def __init__(self, io: ConsoleIO | InMemoryIO, history_path: Path) -> None:
        self.io = io
        self.history_repository = JsonlRunHistoryRepository(history_path)
        self.layout_service = LayoutService(repository=InMemoryLayoutRepository.with_builtins())
        self.session_runner = SessionRunner(layout_service=self.layout_service)
        self.stats_service = StatsSummaryService(repository=self.history_repository)

    def run(self) -> int:
        self.io.write(bootstrap_message())

        while True:
            self.io.write(self._menu_text())
            choice = self.io.prompt("Select option: ").strip()

            if choice == "0":
                self.io.write("Goodbye.")
                return 0
            if choice == "1":
                self._run_timed_mode()
                continue
            if choice == "2":
                self._run_word_count_mode()
                continue
            if choice == "3":
                self._run_zen_mode()
                continue
            if choice == "4":
                self._open_layout_settings()
                continue
            if choice == "5":
                self._show_stats()
                continue

            self.io.write("Unknown option.")

    def _menu_text(self) -> str:
        active_layout = self.layout_service.get_active_layout().layout_id
        return (
            "\nTypingTailor Main Menu\n"
            "1) Timed practice\n"
            "2) Word-count practice\n"
            "3) Zen practice\n"
            "4) Layout settings\n"
            "5) View last run stats\n"
            "0) Exit\n"
            f"Active layout: {active_layout}"
        )

    def _run_timed_mode(self) -> None:
        duration = int(self.io.prompt("Duration (15/30/60): ").strip())
        config = RunConfig(
            mode=RunMode.TIMED,
            layout_id=self.layout_service.get_active_layout().layout_id,
            duration_seconds=duration,
        )
        self._run_practice(config=config, elapsed_seconds=float(duration))

    def _run_word_count_mode(self) -> None:
        target = int(self.io.prompt("Target words (50/100): ").strip())
        config = RunConfig(
            mode=RunMode.WORD_COUNT,
            layout_id=self.layout_service.get_active_layout().layout_id,
            target_word_count=target,
        )
        elapsed_seconds = max(1.0, target / 4.0)
        self._run_practice(config=config, elapsed_seconds=elapsed_seconds)

    def _run_zen_mode(self) -> None:
        config = RunConfig(
            mode=RunMode.ZEN,
            layout_id=self.layout_service.get_active_layout().layout_id,
        )
        elapsed_seconds = float(self.io.prompt("Seconds spent typing: ").strip() or "30")
        self._run_practice(config=config, elapsed_seconds=elapsed_seconds)

    def _run_practice(self, config: RunConfig, elapsed_seconds: float) -> None:
        prompt_words = ("alpha", "beta", "gamma")
        typed_words = self.io.prompt("Type words: ").split()
        events = tuple(
            TypingEvent(
                expected=expected,
                typed=typed_words[index] if index < len(typed_words) else "",
                timestamp_ms=index * 100,
            )
            for index, expected in enumerate(prompt_words)
        )

        result = self.session_runner.simulate(
            config=config,
            events=events,
            elapsed_seconds=elapsed_seconds,
        )
        self.history_repository.append_run(
            {
                "run_id": str(uuid4()),
                "mode": config.mode.value,
                "layout_id": config.layout_id,
                "elapsed_seconds": result.elapsed_seconds,
                "total_events": result.total_events,
                "error_count": result.error_count,
                "accuracy_percent": round(result.accuracy_percent, 2),
                "wpm": round(result.wpm, 2),
            }
        )
        self.io.write("Run complete.")

    def _open_layout_settings(self) -> None:
        controller = LayoutSettingsController(layout_service=self.layout_service)
        controller.open_settings()
        self.io.write("Available layouts: qwerty, colemak, dvorak")
        layout_id = self.io.prompt("Select layout id: ").strip()
        controller.select_layout(layout_id)
        controller.confirm_selection()
        active = self.layout_service.get_active_layout().layout_id
        self.io.write(f"Layout changed to {active}")

    def _show_stats(self) -> None:
        summary = self.stats_service.latest_summary()
        self.io.write(render_stats_screen(summary))
