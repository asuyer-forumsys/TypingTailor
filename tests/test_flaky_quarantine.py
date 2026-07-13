import json
from datetime import date, timedelta
from pathlib import Path

import pytest

from typingtailor.qa.flaky_quarantine import load_entries, validate_entries


def test_load_entries_rejects_missing_fields(tmp_path: Path) -> None:
    path = tmp_path / "q.json"
    path.write_text('[{"test_id": "tests/test_x.py::test_y"}]', encoding="utf-8")

    with pytest.raises(ValueError, match="missing quarantine fields"):
        load_entries(path)


def test_validate_entries_fails_when_expired(tmp_path: Path) -> None:
    yesterday = (date.today() - timedelta(days=1)).isoformat()
    path = tmp_path / "q-expired.json"
    path.write_text(
        json.dumps(
            [
                {
                    "test_id": "tests/test_x.py::test_y",
                    "owner": "qa-team",
                    "created_at": date.today().isoformat(),
                    "expires_at": yesterday,
                    "reason": "intermittent race",
                }
            ]
        ),
        encoding="utf-8",
    )

    loaded = load_entries(path)
    ok, message = validate_entries(loaded)
    assert ok is False
    assert "Expired quarantines" in message


def test_validate_entries_passes_for_non_expired(tmp_path: Path) -> None:
    tomorrow = (date.today() + timedelta(days=1)).isoformat()
    path = tmp_path / "q-valid.json"
    path.write_text(
        json.dumps(
            [
                {
                    "test_id": "tests/test_x.py::test_y",
                    "owner": "qa-team",
                    "created_at": date.today().isoformat(),
                    "expires_at": tomorrow,
                    "reason": "intermittent race",
                }
            ]
        ),
        encoding="utf-8",
    )

    loaded = load_entries(path)
    ok, message = validate_entries(loaded)

    assert ok is True
    assert "valid" in message
