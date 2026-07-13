"""CLI entrypoint for TypingTailor."""

from typingtailor.ui.tui.app import bootstrap_message


def main() -> int:
    """Run TypingTailor with a placeholder Phase 0 screen."""
    print(bootstrap_message())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
