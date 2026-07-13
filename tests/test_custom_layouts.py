import pytest

from typingtailor.application.layouts import LayoutService
from typingtailor.domain.errors import UserInputError
from typingtailor.infrastructure.layouts_repository import InMemoryLayoutRepository


def test_import_custom_layout_and_activate_it() -> None:
    repo = InMemoryLayoutRepository.with_builtins()
    service = LayoutService(repository=repo)

    service.import_custom_layout(
        {
            "layout_id": "my_layout",
            "display_name": "My Layout",
            "keys": ["a", "b", "c", "d"],
        }
    )

    assert any(layout.layout_id == "my_layout" for layout in service.list_layouts())

    service.activate_layout("my_layout")
    assert service.get_active_layout().layout_id == "my_layout"


def test_import_custom_layout_requires_required_fields() -> None:
    repo = InMemoryLayoutRepository.with_builtins()
    service = LayoutService(repository=repo)

    with pytest.raises(UserInputError, match="Missing required fields"):
        service.import_custom_layout({"layout_id": "broken"})


def test_import_custom_layout_rejects_duplicate_layout_id() -> None:
    repo = InMemoryLayoutRepository.with_builtins()
    service = LayoutService(repository=repo)

    with pytest.raises(UserInputError, match="already exists"):
        service.import_custom_layout(
            {
                "layout_id": "qwerty",
                "display_name": "Duplicate Qwerty",
                "keys": ["a", "b", "c"],
            }
        )


def test_import_custom_layout_rejects_duplicate_keys() -> None:
    repo = InMemoryLayoutRepository.with_builtins()
    service = LayoutService(repository=repo)

    with pytest.raises(UserInputError, match="duplicate keys"):
        service.import_custom_layout(
            {
                "layout_id": "bad_keys",
                "display_name": "Bad Keys",
                "keys": ["a", "a", "b"],
            }
        )
