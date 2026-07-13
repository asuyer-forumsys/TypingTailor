from pathlib import Path

from typingtailor.ui.tui.app import InMemoryIO, TypingTailorApp


def test_app_exits_cleanly_from_menu(tmp_path: Path) -> None:
    io = InMemoryIO(inputs=["0"])
    app = TypingTailorApp(io=io, history_path=tmp_path / "run-history.jsonl")

    result = app.run()

    assert result == 0
    assert any("Goodbye" in line for line in io.outputs)


def test_layout_switch_flow_updates_active_layout(tmp_path: Path) -> None:
    io = InMemoryIO(inputs=["4", "colemak", "0"])
    app = TypingTailorApp(io=io, history_path=tmp_path / "run-history.jsonl")

    app.run()

    assert app.layout_service.get_active_layout().layout_id == "colemak"
    assert any("Active layout: colemak" in line for line in io.outputs)


def test_run_then_stats_screen_shows_last_run(tmp_path: Path) -> None:
    io = InMemoryIO(inputs=["1", "15", "alpha beta gamma", "5", "0"])
    app = TypingTailorApp(io=io, history_path=tmp_path / "run-history.jsonl")

    app.run()

    rendered = "\n".join(io.outputs)
    assert "Run complete" in rendered
    assert "Last Run Statistics" in rendered
    assert "Mode: timed" in rendered
