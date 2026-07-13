# Flaky Test Governance

## Purpose
Track and control flaky tests so reliability issues are visible, owned, and time-bounded.

## Policy
1. Flaky tests must be quarantined explicitly, never silently ignored.
2. Each quarantine entry requires:
   - `test_id`
   - `owner`
   - `created_at` (YYYY-MM-DD)
   - `expires_at` (YYYY-MM-DD)
   - `reason`
3. Quarantine entries expire automatically; expired items fail CI.
4. Quarantined tests are still tracked in reports and should be prioritized for repair.

## Workflow
1. Identify flake via repeated failure evidence.
2. Add entry to `flaky-tests/quarantine.json` with owner + expiry <= 14 days.
3. Open/attach repair issue and link in PR.
4. Remove entry after test is stabilized.

## Visibility
- CI prints quarantine summary every run.
- CI fails if any entry is expired or malformed.
