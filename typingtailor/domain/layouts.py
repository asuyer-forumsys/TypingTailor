"""Layout domain models."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LayoutProfile:
    """Keyboard layout profile descriptor."""

    layout_id: str
    display_name: str
    keys: tuple[str, ...] = ()
