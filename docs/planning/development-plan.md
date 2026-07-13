# Detailed Development Plan

## Planning Inputs
- Product scope: [README.md](../../README.md)
- Use cases: [use-cases.md](../../use-cases.md)
- Traceability matrix: [use-case-traceability.md](./use-case-traceability.md)
- Architecture decisions: [architecture-plan.md](../architecture/architecture-plan.md)
- Cross-reviews: [review-core-from-quality.md](../architecture/review-core-from-quality.md), [review-quality-from-core.md](../architecture/review-quality-from-core.md)

## Delivery Principles
- Trunk-based workflow with short-lived feature branches.
- Every feature/bug/refactor issue must map to at least one test change.
- No PR merge without passing CI quality gates.
- Keep domain logic deterministic and independently testable.

## Repository and Workflow Setup
1. Create branch protections on `main`.
2. Require PR reviews (minimum 1 approval).
3. Require CI checks: lint, type-check, unit, integration, coverage gate.
4. Add issue labels from traceability doc.
5. Add issue templates: feature, bug, refactor, test gap.
6. Add PR template with required sections:
   - linked issue
   - use case(s) impacted
   - tests added/updated
   - risk notes

## CI Quality Gates (Initial)
- `ruff` lint and formatting checks.
- `mypy` strictness for core packages (`domain`, `application`, `infrastructure`).
- `pytest` unit + integration suites.
- Coverage threshold:
  - `domain` and `application`: >= 90%
  - project total: >= 80%
- Determinism/replay test job for scoring and learning progression.

## Phased Implementation Plan

### Phase 0: Project Bootstrap and Guardrails
Goal: establish skeleton architecture, developer tooling, and quality gates.

Planned tasks:
1. Create package structure:
   - `typingtailor/domain`
   - `typingtailor/application`
   - `typingtailor/infrastructure`
   - `typingtailor/ui/tui`
2. Add `pyproject.toml` tool config (ruff, mypy, pytest, coverage).
3. Create baseline CI workflow.
4. Implement typed error taxonomy and base contracts.
5. Add seedable clock/RNG interfaces.

Definition of done:
- CI running on PRs.
- Minimal app entrypoint boots to placeholder TUI screen.
- Foundational tests green.

### Phase 1: Core Typing Engine and Shared Session Runner
Goal: implement reusable run lifecycle and deterministic scoring core.

Planned tasks:
1. Implement domain models: `Run`, `RunConfig`, `RunEvent`, `RunResult`, `StatsSnapshot`.
2. Implement canonical event normalization model.
3. Implement scoring service as pure function with version tag.
4. Implement session runner contract used by all modes.
5. Add unit tests for scoring invariants and event processing.

Definition of done:
- Session engine can execute simulated runs without TUI.
- Deterministic replay tests pass.

### Phase 2: Practice Modes (Timed, Word Count, Zen)
Goal: deliver core user-visible practice features.

Planned tasks:
1. Implement `ModeStrategy` interface and registry.
2. Implement timed modes (15/30/60).
3. Implement word-count modes (50/100).
4. Implement zen mode with explicit stop action.
5. Add integration tests for each mode end-to-end.

Definition of done:
- UC-02, UC-03, UC-04 covered by passing integration tests.

### Phase 3: Layout System (Built-in + Custom)
Goal: deliver layout configuration and custom mapping support.

Planned tasks:
1. Implement built-in layout profiles (QWERTY/Colemak/Dvorak).
2. Implement custom layout schema validation.
3. Implement layout service + repository.
4. Add TUI flow for selecting and activating layouts.
5. Add integration tests for import/activate/use.

Definition of done:
- UC-01 and UC-08 complete with validation and error messaging.

### Phase 4: Persistence, Stats, and Recovery
Goal: durable run history and statistics views.

Planned tasks:
1. Implement append-only JSONL run repository with schema version.
2. Implement startup recovery behavior for malformed tail records.
3. Implement stats summary service + stats TUI screen.
4. Implement structured logging without raw typed-content logging by default.
5. Add failure-path tests for write errors and corruption handling.

Definition of done:
- UC-06 and UC-07 complete and resilient.

### Phase 5: Learning Mode
Goal: progressive letter introduction with persisted progression.

Planned tasks:
1. Implement `LearningProfile` state machine.
2. Implement stage content constraints and unlock criteria.
3. Persist learning state and reset behavior.
4. Add property/unit tests for progression invariants.
5. Add integration tests for stage transitions across app restarts.

Definition of done:
- UC-05 complete with deterministic progression behavior.

### Phase 6: Hardening and Release Candidate
Goal: stabilize, optimize UX, and prepare for initial release.

Planned tasks:
1. Enforce latency and responsiveness benchmarks.
2. Validate accessibility defaults (color-independent cues, keyboard-only nav).
3. Resolve open high/medium bugs.
4. Update docs and changelog.
5. Execute full regression suite before release tag.

Definition of done:
- Release checklist complete.
- No critical/high open defects.

## GitHub Backlog Structure
1. Epic: Core Engine and Mode Framework
2. Epic: Layouts and Customization
3. Epic: Persistence and Statistics
4. Epic: Learning Progression
5. Epic: QA/Tooling/CI Hardening

Each epic should include:
- feature issues mapped to use cases
- test issues for missing coverage
- refactor issues for architecture conformance gaps
- bug issues discovered during implementation

## PR Slicing Guidance
- Keep PRs small and single-purpose where possible.
- Preferred order per feature:
  1. domain/model contracts
  2. application orchestration
  3. infrastructure adapters
  4. TUI surfaces
  5. tests and docs
- If implementation risk is high, submit design-only PR first.

## Risk Register and Early Mitigations
1. Input/render latency regressions:
   - Mitigation: add early benchmark harness and p95 tracking.
2. Persistence corruption edge cases:
   - Mitigation: implement and test tail-recovery before broad rollout.
3. Custom layout validation complexity:
   - Mitigation: schema-first validation and focused error UX tests.
4. Learning progression bugs:
   - Mitigation: state-machine/property tests before UI polish.

## Immediate Next Execution Steps
1. Create GitHub epics and initial issues from `use-case-traceability.md`.
2. Implement Phase 0 skeleton and CI in first execution PR.
3. Start Phase 1 core engine implementation with deterministic tests.
