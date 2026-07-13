"""Stats screen rendering helpers."""

from __future__ import annotations


def render_stats_screen(summary: dict[str, object] | None) -> str:
    """Render a textual stats screen for the most recent run."""
    if summary is None:
        return "No runs yet. Start a practice run to see statistics."

    mode = summary.get("mode", "unknown")
    layout = summary.get("layout_id", "unknown")
    wpm = summary.get("wpm", 0.0)
    accuracy = summary.get("accuracy_percent", 0.0)
    errors = summary.get("error_count", 0)

    return (
        "Last Run Statistics\n"
        f"Mode: {mode}\n"
        f"Layout: {layout}\n"
        f"WPM: {wpm}\n"
        f"Accuracy: {accuracy}%\n"
        f"Errors: {errors}"
    )
