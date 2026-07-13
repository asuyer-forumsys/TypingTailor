#!/usr/bin/env python3
"""Validate flaky-test quarantine metadata and enforce expiry."""

from __future__ import annotations

from pathlib import Path

from typingtailor.qa.flaky_quarantine import load_entries, validate_entries


def main() -> int:
    path = Path("flaky-tests/quarantine.json")
    entries = load_entries(path)
    ok, message = validate_entries(entries)
    print(message)
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
