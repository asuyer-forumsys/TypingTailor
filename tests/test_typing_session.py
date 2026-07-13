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


def test_render_with_cursor_marks_current_character() -> None:
    controller = TypingSessionController(words=("one", "two"))
    snapshot = controller.evaluate("on")

    rendered = controller.render_with_cursor(snapshot)

    assert rendered == "on[e] two"


def test_render_with_cursor_marks_end_when_completed() -> None:
    controller = TypingSessionController(words=("one",))
    snapshot = controller.evaluate("one")

    rendered = controller.render_with_cursor(snapshot)

    assert rendered == "one[END]"
