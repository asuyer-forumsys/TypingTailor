"""Validation helpers for flaky-test quarantine metadata."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class QuarantineEntry:
    test_id: str
    owner: str
    created_at: str
    expires_at: str
    reason: str


def load_entries(path: Path) -> list[QuarantineEntry]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError("quarantine file must contain a JSON array")

    entries: list[QuarantineEntry] = []
    for item in raw:
        if not isinstance(item, dict):
            raise ValueError("each quarantine entry must be a JSON object")
        required = {"test_id", "owner", "created_at", "expires_at", "reason"}
        missing = required.difference(item.keys())
        if missing:
            raise ValueError(f"missing quarantine fields: {sorted(missing)}")
        entries.append(
            QuarantineEntry(
                test_id=str(item["test_id"]),
                owner=str(item["owner"]),
                created_at=str(item["created_at"]),
                expires_at=str(item["expires_at"]),
                reason=str(item["reason"]),
            )
        )
    return entries


def validate_entries(entries: list[QuarantineEntry]) -> tuple[bool, str]:
    today = date.today()
    expired: list[str] = []
    for entry in entries:
        expiry = date.fromisoformat(entry.expires_at)
        if expiry < today:
            expired.append(entry.test_id)

    if expired:
        return False, f"Expired quarantines: {', '.join(expired)}"
    return True, f"Quarantine entries valid: {len(entries)}"
