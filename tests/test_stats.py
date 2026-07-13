from pathlib import Path

from typingtailor.application.stats import StatsSummaryService
from typingtailor.infrastructure.run_history_repository import JsonlRunHistoryRepository
from typingtailor.ui.tui.stats_screen import render_stats_screen


def test_stats_summary_returns_latest_valid_run(tmp_path: Path) -> None:
    repo = JsonlRunHistoryRepository(tmp_path / "history.jsonl")
    repo.append_run(
        {
            "run_id": "run-1",
            "mode": "timed",
            "layout_id": "qwerty",
            "elapsed_seconds": 15.0,
            "total_events": 10,
            "error_count": 1,
            "accuracy_percent": 95.0,
            "wpm": 72.0,
        }
    )
    repo.append_run(
        {
            "run_id": "run-2",
            "mode": "zen",
            "layout_id": "colemak",
            "elapsed_seconds": 40.0,
            "total_events": 22,
            "error_count": 2,
            "accuracy_percent": 90.0,
            "wpm": 55.0,
        }
    )

    service = StatsSummaryService(repository=repo)
    latest = service.latest_summary()

    assert latest is not None
    assert latest["run_id"] == "run-2"


def test_stats_screen_empty_state_when_no_runs(tmp_path: Path) -> None:
    repo = JsonlRunHistoryRepository(tmp_path / "history.jsonl")
    service = StatsSummaryService(repository=repo)

    rendered = render_stats_screen(service.latest_summary())

    assert "No runs yet" in rendered
    assert "Start a practice run" in rendered


def test_stats_screen_renders_key_metrics(tmp_path: Path) -> None:
    repo = JsonlRunHistoryRepository(tmp_path / "history.jsonl")
    repo.append_run(
        {
            "run_id": "run-3",
            "mode": "word_count",
            "layout_id": "dvorak",
            "elapsed_seconds": 25.0,
            "total_events": 50,
            "error_count": 3,
            "accuracy_percent": 94.0,
            "wpm": 60.0,
        }
    )
    service = StatsSummaryService(repository=repo)

    rendered = render_stats_screen(service.latest_summary())

    assert "Last Run Statistics" in rendered
    assert "Mode: word_count" in rendered
    assert "Layout: dvorak" in rendered
    assert "WPM: 60.0" in rendered
    assert "Accuracy: 94.0%" in rendered
