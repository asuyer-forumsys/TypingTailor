"""CLI entrypoint for TypingTailor."""

from pathlib import Path

from typingtailor.ui.tui.app import TypingTailorTextualApp


def main() -> int:
    """Run the interactive Textual TypingTailor application."""
    Path("data").mkdir(exist_ok=True)
    app = TypingTailorTextualApp()
    app.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
