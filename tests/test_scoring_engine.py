from typingtailor.application.session_runner import SessionRunner
from typingtailor.domain.models import RunConfig, RunMode, TypingEvent
from typingtailor.domain.scoring import score_events


def test_scoring_is_deterministic_for_same_inputs() -> None:
    events = (
        TypingEvent(expected="hello", typed="hello", timestamp_ms=100),
        TypingEvent(expected="world", typed="worle", timestamp_ms=250),
    )

    result1 = score_events(events=events, elapsed_seconds=30.0)
    result2 = score_events(events=events, elapsed_seconds=30.0)

    assert result1 == result2
    assert result1.scoring_version == "1.0"


def test_scoring_invariants() -> None:
    events = (
        TypingEvent(expected="cat", typed="cat", timestamp_ms=100),
        TypingEvent(expected="dog", typed="dot", timestamp_ms=200),
    )

    result = score_events(events=events, elapsed_seconds=20.0)

    assert 0.0 <= result.accuracy_percent <= 100.0
    assert result.error_count == 1
    assert result.total_events == 2


def test_session_runner_supports_simulation_without_tui() -> None:
    config = RunConfig(mode=RunMode.TIMED, layout_id="qwerty", duration_seconds=15)
    events = (
        TypingEvent(expected="alpha", typed="alpha", timestamp_ms=50),
        TypingEvent(expected="beta", typed="beta", timestamp_ms=150),
    )

    runner = SessionRunner()
    result = runner.simulate(config=config, events=events, elapsed_seconds=15.0)

    assert result.total_events == 2
    assert result.error_count == 0
    assert result.accuracy_percent == 100.0


def test_session_runner_replay_is_deterministic() -> None:
    config = RunConfig(mode=RunMode.WORD_COUNT, layout_id="qwerty", target_word_count=50)
    events = (
        TypingEvent(expected="one", typed="one", timestamp_ms=10),
        TypingEvent(expected="two", typed="two", timestamp_ms=20),
    )

    runner = SessionRunner()
    first = runner.simulate(config=config, events=events, elapsed_seconds=5.0)
    second = runner.simulate(config=config, events=events, elapsed_seconds=5.0)

    assert first == second
