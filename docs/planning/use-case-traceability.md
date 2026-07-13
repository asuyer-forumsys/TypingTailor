# Use Case Traceability Matrix

## Purpose
This matrix maps each defined use case (`UC-01`..`UC-08`) to implementation components, test coverage expectations, and GitHub issue scaffolding.

## GitHub Label Suggestions
- `type:feature`
- `type:bug`
- `type:refactor`
- `area:tui`
- `area:domain`
- `area:persistence`
- `area:testing`
- `area:ux`

## Matrix
| Use Case | Feature Scope | Implementation Targets (Planned) | Test Coverage (Planned) | GitHub Issue Templates (Planned) |
|---|---|---|---|---|
| UC-01 Start App and Choose Keyboard Layout | Main menu + layout configuration + activation | `typingtailor/ui/main_menu.py`, `typingtailor/layouts/service.py`, `typingtailor/layouts/models.py` | Unit: layout selection state; Unit: layout validation for built-ins; Integration: menu->settings->activate flow | `feat: layout selection screen`, `feat: active layout persistence`, `test: layout settings integration` |
| UC-02 Timed Practice Run | 15/30/60 second typed session with enforced timeout | `typingtailor/modes/timed_mode.py`, `typingtailor/engine/session_runner.py`, `typingtailor/scoring/service.py` | Unit: timer boundary behavior; Unit: scoring snapshot at timeout; Integration: end-to-end timed run | `feat: timed mode core`, `test: timed mode timing and scoring`, `bug: timeout edge cases` |
| UC-03 Fixed-Word Practice Run | 50/100-word completion-based run | `typingtailor/modes/word_count_mode.py`, `typingtailor/engine/session_runner.py`, `typingtailor/scoring/service.py` | Unit: completion at exact word threshold; Unit: elapsed-time metrics; Integration: full 50/100 flow | `feat: word count mode`, `test: completion threshold accuracy`, `bug: off-by-one word completion` |
| UC-04 Zen Practice Run | Unlimited run with explicit user stop | `typingtailor/modes/zen_mode.py`, `typingtailor/engine/session_runner.py`, `typingtailor/ui/session_controls.py` | Unit: explicit stop behavior; Integration: long-running session stability; Reliability: interrupt handling | `feat: zen mode`, `test: long-run stability`, `bug: interrupted session recovery` |
| UC-05 Learning Mode (Letter Progression) | Progressive unlock of letters with deterministic criteria | `typingtailor/learning/progression.py`, `typingtailor/learning/content.py`, `typingtailor/learning/state_repo.py` | Unit: unlock criteria; Unit: stage prompt constraints; Integration: multi-stage progression | `feat: learning progression`, `feat: learning state persistence`, `test: deterministic unlock rules` |
| UC-06 View Last Run Statistics | Post-run summary screen for latest run | `typingtailor/stats/summary_service.py`, `typingtailor/ui/stats_screen.py` | Unit: summary metric formatting; Integration: run completion -> stats screen; UX: empty-state behavior | `feat: stats screen`, `test: stats empty state`, `refactor: stats formatting consistency` |
| UC-07 Persist and Maintain Run History | Durable storage of all completed runs and resilience on failures | `typingtailor/storage/run_history_repo.py`, `typingtailor/storage/schema.py`, `typingtailor/storage/recovery.py` | Unit: serialize/deserialize; Unit: write failure handling; Integration: startup with partial corruption | `feat: run history persistence`, `bug: storage failure handling`, `test: corruption recovery` |
| UC-08 Define and Use Custom Keyboard Layout | User-provided layout import/validation/activation | `typingtailor/layouts/custom_layout_repo.py`, `typingtailor/layouts/validator.py`, `typingtailor/ui/layout_import.py` | Unit: schema validation; Unit: required key checks; Integration: import->activate->use in mode | `feat: custom layout support`, `test: custom layout validation`, `bug: malformed mapping errors` |

## Cross-Cutting Test Strategy Mapping
- Determinism: scoring and progression logic should be unit-tested with fixed fixtures.
- Integration: each mode requires at least one full run-path integration test.
- Reliability: persistence and interrupt scenarios require negative-path tests.
- Regression: for each bug fix issue, add/extend a regression test in the same PR.

## Issue Breakdown Starter (Epic Structure)
1. Epic: Core typing engine and mode framework (`UC-02`, `UC-03`, `UC-04`)
2. Epic: Layout system and customization (`UC-01`, `UC-08`)
3. Epic: Learning progression (`UC-05`)
4. Epic: Statistics and persistence (`UC-06`, `UC-07`)
5. Epic: Test harness and CI quality gates (cross-cutting)
