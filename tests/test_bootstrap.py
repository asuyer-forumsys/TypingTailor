from typingtailor.ui.tui.app import bootstrap_message


def test_bootstrap_message_mentions_placeholder_screen() -> None:
    message = bootstrap_message()
    assert "TypingTailor" in message
    assert "placeholder" in message.lower()
