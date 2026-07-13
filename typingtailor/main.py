"""CLI entrypoint for TypingTailor."""

from pathlib import Path

from typingtailor.ui.tui.app import ConsoleIO, TypingTailorApp


def main() -> int:
    """Run the interactive TypingTailor application."""
    app = TypingTailorApp(io=ConsoleIO(), history_path=Path("data/run-history.jsonl"))
    return app.run()


if __name__ == "__main__":
    raise SystemExit(main())
