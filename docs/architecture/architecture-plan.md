# TypingTailor Architecture Plan

## Purpose
This document consolidates architecture decisions and review outcomes for the first implementation phase.

## Source Decision Sets
- [Core Decisions](./decisions-core.md)
- [Quality Decisions](./decisions-quality.md)

## Target Architecture (Planned)
### Layered Structure
- `ui.tui`: terminal rendering, key handling, screen navigation.
- `application`: mode orchestration, session lifecycle, command/use-case handlers.
- `domain`: entities/value objects (Run, RunMetrics, LayoutProfile, LearningStage).
- `infrastructure`: persistence, clock/random adapters, configuration, structured logging.

### Primary Components
- Session Runner: shared orchestration for timed, word-count, and zen runs.
- Scoring Service: deterministic metric calculations and error classification.
- Prompt Provider: mode-aware word/prompt generation with constraints.
- Layout Service: built-in/custom profile load, validation, activation.
- Learning Progression Service: stage rules, unlock checks, persistence.
- Run History Repository: append/read/query run data with schema versioning.

### Data and Persistence Strategy
- Canonical run record persisted as JSONL (append-only) with explicit schema version.
- Startup integrity checks skip malformed records and report recoverable issues.
- Last-run summary computed from latest valid persisted record.

### Test and Quality Strategy (Architecture-Level)
- Unit tests for deterministic domain/application logic.
- Integration tests for full mode flows and persistence boundaries.
- Regression tests for each bug fix issue before merge.
- Performance guardrails for TUI responsiveness during long Zen sessions.

## Architecture Risks to Track
1. Timer/input drift in TUI event loop under heavy terminal redraws.
2. Custom layout schema complexity and error-prone user definitions.
3. Learning progression correctness and drift between stage rules and content generation.
4. Persistence corruption handling across abrupt exits and partial writes.

## Planned Mitigations
- Introduce clock abstraction and fake clock test harness.
- Centralize layout validation with strict schema and clear diagnostics.
- Keep progression rules in a single policy module with golden tests.
- Use append-only writes + robust parse/skip-on-error reads.

## Review Artifacts
- [Review: Core from Quality Perspective](./review-core-from-quality.md)
- [Review: Quality from Core Perspective](./review-quality-from-core.md)

## Next Output
- Detailed development plan in `docs/planning/development-plan.md`, aligned to use cases and architecture decisions.

## Accepted Amendments from Cross-Review
1. Define durability protocol for append-only logs, including partial-line recovery and single-writer locking.
2. Add explicit compatibility/version policy across scoring, event schema, layout schema, and run-log schema.
3. Define extension contracts for modes/layout providers/metric plugins with fail-fast startup validation.
4. Add measurable responsiveness SLOs and benchmark protocol for keypress-to-render latency.
5. Add CI governance for flaky tests (quarantine workflow, ownership, and expiration policy).
