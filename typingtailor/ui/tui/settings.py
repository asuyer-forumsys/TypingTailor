"""Minimal settings controller for layout selection interactions."""

from __future__ import annotations

from typingtailor.application.layouts import LayoutService


class LayoutSettingsController:
    """Tracks a tiny interaction flow for selecting the active layout."""

    def __init__(self, layout_service: LayoutService) -> None:
        self._layout_service = layout_service
        self._pending_layout_id: str | None = None
        self.interaction_count = 0

    def open_settings(self) -> None:
        self.interaction_count += 1

    def select_layout(self, layout_id: str) -> None:
        self.interaction_count += 1
        self._pending_layout_id = layout_id

    def confirm_selection(self) -> None:
        self.interaction_count += 1
        if self._pending_layout_id is None:
            raise ValueError("No layout selected")
        self._layout_service.activate_layout(self._pending_layout_id)
        self._pending_layout_id = None
