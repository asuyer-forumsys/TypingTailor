from typingtailor.ui.tui.app import bootstrap_message


def test_bootstrap_message_mentions_interactive_tui() -> None:
    message = bootstrap_message()
    assert "TypingTailor" in message
    assert "interactive" in message.lower()
