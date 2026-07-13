from typingtailor.domain.errors import (
    ConfigError,
    InternalInvariantError,
    TerminalCapabilityError,
    TypingTailorError,
    UserInputError,
)


def test_error_taxonomy_inherits_base_error() -> None:
    errors = [
        UserInputError("bad input"),
        ConfigError("bad config"),
        TerminalCapabilityError("terminal unsupported"),
        InternalInvariantError("should never happen"),
    ]

    for err in errors:
        assert isinstance(err, TypingTailorError)
