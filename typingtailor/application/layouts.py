"""Application service for keyboard layout management."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from typingtailor.domain.errors import UserInputError
from typingtailor.domain.layouts import LayoutProfile


class LayoutRepository(Protocol):
    """Repository contract for available/active layout state."""

    def list_layouts(self) -> Sequence[LayoutProfile]:
        """Return known keyboard layouts."""

    def get_active_layout_id(self) -> str:
        """Return active layout id."""

    def set_active_layout_id(self, layout_id: str) -> None:
        """Persist active layout id."""


class LayoutService:
    """Use-case service for listing and switching layouts."""

    def __init__(self, repository: LayoutRepository) -> None:
        self._repository = repository

    def list_layouts(self) -> Sequence[LayoutProfile]:
        return self._repository.list_layouts()

    def get_active_layout(self) -> LayoutProfile:
        active_id = self._repository.get_active_layout_id()
        return self.require_layout(active_id)

    def activate_layout(self, layout_id: str) -> LayoutProfile:
        layout = self.require_layout(layout_id)
        self._repository.set_active_layout_id(layout_id)
        return layout

    def require_layout(self, layout_id: str) -> LayoutProfile:
        for layout in self._repository.list_layouts():
            if layout.layout_id == layout_id:
                return layout
        raise UserInputError(f"Unknown layout id: {layout_id}")
