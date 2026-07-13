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

    def add_layout(self, layout: LayoutProfile) -> None:
        """Persist a newly defined layout profile."""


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

    def import_custom_layout(self, payload: dict[str, object]) -> LayoutProfile:
        """Validate and persist a custom layout definition."""
        required_fields = {"layout_id", "display_name", "keys"}
        missing = sorted(required_fields.difference(payload.keys()))
        if missing:
            raise UserInputError(f"Missing required fields: {', '.join(missing)}")

        layout_id = payload["layout_id"]
        display_name = payload["display_name"]
        keys = payload["keys"]

        if not isinstance(layout_id, str) or not layout_id:
            raise UserInputError("layout_id must be a non-empty string")
        if not isinstance(display_name, str) or not display_name:
            raise UserInputError("display_name must be a non-empty string")
        if not isinstance(keys, list) or not all(isinstance(k, str) and k for k in keys):
            raise UserInputError("keys must be a non-empty list of non-empty strings")

        if len(set(keys)) != len(keys):
            raise UserInputError("Custom layout contains duplicate keys")

        existing_ids = {layout.layout_id for layout in self._repository.list_layouts()}
        if layout_id in existing_ids:
            raise UserInputError(f"Layout '{layout_id}' already exists")

        profile = LayoutProfile(layout_id=layout_id, display_name=display_name, keys=tuple(keys))
        self._repository.add_layout(profile)
        return profile
