from typingtailor.application.modes import (
    ModeRegistry,
    TimedModeStrategy,
    WordCountModeStrategy,
    ZenModeStrategy,
)
from typingtailor.domain.models import RunConfig, RunMode, TypingEvent


def test_mode_registry_returns_strategy_for_known_modes() -> None:
    registry = ModeRegistry.default()
    assert isinstance(registry.get(RunMode.TIMED), TimedModeStrategy)
    assert isinstance(registry.get(RunMode.WORD_COUNT), WordCountModeStrategy)
    assert isinstance(registry.get(RunMode.ZEN), ZenModeStrategy)


def test_timed_mode_completion_boundary_exact_limit() -> None:
    strategy = TimedModeStrategy()
    config = RunConfig(mode=RunMode.TIMED, layout_id="qwerty", duration_seconds=15)

    assert strategy.is_complete(config=config, events=(), elapsed_seconds=14.99) is False
    assert strategy.is_complete(config=config, events=(), elapsed_seconds=15.0) is True


def test_word_count_mode_completion_boundary_exact_target() -> None:
    strategy = WordCountModeStrategy()
    config = RunConfig(mode=RunMode.WORD_COUNT, layout_id="qwerty", target_word_count=50)

    forty_nine = tuple(
        TypingEvent(expected="w", typed="w", timestamp_ms=i) for i in range(49)
    )
    fifty = tuple(TypingEvent(expected="w", typed="w", timestamp_ms=i) for i in range(50))

    assert strategy.is_complete(config=config, events=forty_nine, elapsed_seconds=12.0) is False
    assert strategy.is_complete(config=config, events=fifty, elapsed_seconds=12.0) is True


def test_zen_mode_never_auto_completes() -> None:
    strategy = ZenModeStrategy()
    config = RunConfig(mode=RunMode.ZEN, layout_id="qwerty")

    events = tuple(TypingEvent(expected="x", typed="x", timestamp_ms=i) for i in range(100))

    assert strategy.is_complete(config=config, events=events, elapsed_seconds=999.0) is False


def test_strategy_finalize_returns_scored_result() -> None:
    strategy = TimedModeStrategy()
    config = RunConfig(mode=RunMode.TIMED, layout_id="qwerty", duration_seconds=15)
    events = (
        TypingEvent(expected="hello", typed="hello", timestamp_ms=10),
        TypingEvent(expected="world", typed="worle", timestamp_ms=20),
    )

    result = strategy.finalize(config=config, events=events, elapsed_seconds=15.0)

    assert result.total_events == 2
    assert result.error_count == 1
