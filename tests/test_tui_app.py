import asyncio

from typingtailor.ui.tui.app import TypingTailorTextualApp, bootstrap_message


def test_bootstrap_message_mentions_textual_runtime() -> None:
    message = bootstrap_message()
    assert "TypingTailor" in message
    assert "textual" in message.lower()


def test_textual_app_updates_progress_on_keypresses() -> None:
    async def scenario() -> None:
        app = TypingTailorTextualApp(words=("one", "two"))
        async with app.run_test() as pilot:
            await pilot.press("o", "n", "e", "space")
            assert "Progress: 4/7" in app.last_metrics
            assert "one [t]wo" in app.last_stream

    asyncio.run(scenario())
