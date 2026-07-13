from typingtailor.application.layouts import LayoutService
from typingtailor.infrastructure.layouts_repository import InMemoryLayoutRepository
from typingtailor.ui.tui.settings import LayoutSettingsController


def test_builtin_layouts_are_available() -> None:
    service = LayoutService(repository=InMemoryLayoutRepository.with_builtins())

    layout_ids = {layout.layout_id for layout in service.list_layouts()}

    assert layout_ids == {"qwerty", "colemak", "dvorak"}


def test_activation_switches_active_layout() -> None:
    service = LayoutService(repository=InMemoryLayoutRepository.with_builtins())

    assert service.get_active_layout().layout_id == "qwerty"
    service.activate_layout("colemak")
    assert service.get_active_layout().layout_id == "colemak"


def test_settings_flow_switches_layout_within_three_interactions() -> None:
    service = LayoutService(repository=InMemoryLayoutRepository.with_builtins())
    controller = LayoutSettingsController(layout_service=service)

    controller.open_settings()
    controller.select_layout("dvorak")
    controller.confirm_selection()

    assert controller.interaction_count == 3
    assert service.get_active_layout().layout_id == "dvorak"
