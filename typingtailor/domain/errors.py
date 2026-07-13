"""Domain-level error taxonomy used across the application."""


class TypingTailorError(Exception):
    """Base class for all application-defined errors."""


class UserInputError(TypingTailorError):
    """Raised when user input is invalid but recoverable."""


class ConfigError(TypingTailorError):
    """Raised for invalid or missing configuration."""


class TerminalCapabilityError(TypingTailorError):
    """Raised when required terminal capabilities are unavailable."""


class InternalInvariantError(TypingTailorError):
    """Raised when an internal invariant is broken."""
