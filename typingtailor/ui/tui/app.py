"""Textual app implementation for TypingTailor."""

from __future__ import annotations

from textual.app import App, ComposeResult
from textual.containers import Vertical
from textual.widgets import Footer, Header, Input, Static

from typingtailor.application.typing_session import TypingSessionController, TypingSnapshot


def bootstrap_message() -> str:
    """Startup banner for the Textual runtime."""
    return "TypingTailor interactive Textual TUI"


class TypingTailorTextualApp(App[None]):
    """Full-screen typing practice app with live cursor progression."""

    TITLE = "TypingTailor"
    SUB_TITLE = "Typing practice"
    CSS = """
    #stream {
      height: 5;
      border: solid green;
      padding: 1;
    }

    #metrics {
      height: 3;
      border: solid cyan;
      padding: 1;
    }
    """

    BINDINGS = [
        ("escape", "quit", "Quit"),
        ("ctrl+c", "quit", "Quit"),
    ]

    def __init__(self, words: tuple[str, ...] | None = None) -> None:
        super().__init__()
        self._controller = TypingSessionController(
            words=words or ("alpha", "beta", "gamma", "delta")
        )
        self.last_stream = ""
        self.last_metrics = ""

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Vertical():
            yield Static(id="stream")
            yield Input(placeholder="Start typing the words above...", id="typing_input")
            yield Static(id="metrics")
        yield Footer()

    def on_mount(self) -> None:
        initial = self._controller.evaluate("")
        self._render_snapshot(initial)
        self.query_one("#typing_input", Input).focus()

    def on_input_changed(self, event: Input.Changed) -> None:
        snapshot = self._controller.evaluate(event.value)
        self._render_snapshot(snapshot)

    def _render_snapshot(self, snapshot: TypingSnapshot) -> None:
        stream = self._controller.render_stream(snapshot)
        metrics = (
            f"Progress: {snapshot.cursor_index}/{len(snapshot.target_text)}  "
            f"Accuracy: {snapshot.accuracy_percent:.1f}%  "
            f"Errors: {snapshot.incorrect_count}"
        )
        self.last_stream = stream.plain
        self.last_metrics = metrics

        self.query_one("#stream", Static).update(stream)
        self.query_one("#metrics", Static).update(metrics)
