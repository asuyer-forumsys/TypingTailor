from typingtailor.application.typing_session import TypingSessionController


def test_typing_progression_moves_cursor_forward() -> None:
    controller = TypingSessionController(words=("alpha", "beta", "gamma"))

    first = controller.evaluate("al")
    second = controller.evaluate("alpha ")

    assert first.cursor_index == 2
    assert second.cursor_index == 6


def test_typing_accuracy_and_error_counts_are_computed() -> None:
    controller = TypingSessionController(words=("alpha", "beta"))

    snapshot = controller.evaluate("alpza bxta")

    assert snapshot.correct_count == 8
    assert snapshot.incorrect_count == 2
    assert round(snapshot.accuracy_percent, 2) == 80.0


def test_render_stream_keeps_current_character_visible() -> None:
    controller = TypingSessionController(words=("one", "two"))
    snapshot = controller.evaluate("on")

    rendered = controller.render_stream(snapshot)

    assert rendered.plain == "one two"


def test_render_stream_grays_out_typed_prefix() -> None:
    controller = TypingSessionController(words=("one",))
    snapshot = controller.evaluate("on")

    rendered = controller.render_stream(snapshot)

    assert rendered.spans[0].start == 0
    assert rendered.spans[0].end == 2
    assert "grey50" in str(rendered.spans[0].style)
