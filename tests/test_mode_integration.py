from typingtailor.application.session_runner import SessionRunner
from typingtailor.domain.models import RunConfig, RunMode, TypingEvent


def test_timed_mode_integration_path() -> None:
    runner = SessionRunner()
    config = RunConfig(mode=RunMode.TIMED, layout_id="qwerty", duration_seconds=15)
    events = (
        TypingEvent(expected="one", typed="one", timestamp_ms=100),
        TypingEvent(expected="two", typed="two", timestamp_ms=200),
    )

    result = runner.simulate(config=config, events=events, elapsed_seconds=15.0)

    assert result.total_events == 2
    assert result.accuracy_percent == 100.0


def test_word_count_mode_integration_path() -> None:
    runner = SessionRunner()
    config = RunConfig(mode=RunMode.WORD_COUNT, layout_id="qwerty", target_word_count=50)
    events = tuple(
        TypingEvent(expected=f"w{i}", typed=f"w{i}", timestamp_ms=i) for i in range(50)
    )

    result = runner.simulate(config=config, events=events, elapsed_seconds=20.0)

    assert result.total_events == 50
    assert result.error_count == 0


def test_zen_mode_integration_path() -> None:
    runner = SessionRunner()
    config = RunConfig(mode=RunMode.ZEN, layout_id="qwerty")
    events = (
        TypingEvent(expected="alpha", typed="alpha", timestamp_ms=10),
        TypingEvent(expected="beta", typed="beta", timestamp_ms=20),
        TypingEvent(expected="gamma", typed="gammx", timestamp_ms=30),
    )

    result = runner.simulate(config=config, events=events, elapsed_seconds=30.0)

    assert result.total_events == 3
    assert result.error_count == 1
