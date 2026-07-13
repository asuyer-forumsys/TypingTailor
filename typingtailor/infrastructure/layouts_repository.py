"""Infrastructure repository for built-in layouts and active selection."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from typingtailor.domain.layouts import LayoutProfile


@dataclass
class InMemoryLayoutRepository:
    """In-memory layout store used in early implementation and tests."""

    _layouts: list[LayoutProfile]
    _active_layout_id: str

    @classmethod
    def with_builtins(cls) -> InMemoryLayoutRepository:
        layouts = [
            LayoutProfile(layout_id="qwerty", display_name="QWERTY"),
            LayoutProfile(layout_id="colemak", display_name="Colemak"),
            LayoutProfile(layout_id="dvorak", display_name="Dvorak"),
        ]
        return cls(_layouts=layouts, _active_layout_id="qwerty")

    def list_layouts(self) -> Sequence[LayoutProfile]:
        return tuple(self._layouts)

    def get_active_layout_id(self) -> str:
        return self._active_layout_id

    def set_active_layout_id(self, layout_id: str) -> None:
        self._active_layout_id = layout_id

    def add_layout(self, layout: LayoutProfile) -> None:
        self._layouts.append(layout)
