# TypingTailor Architecture Decisions (Quality, Reliability, Testing)

## ADR-Q01: Layered Test Architecture with Fast Feedback

### Decision
Adopt a three-layer test strategy: unit tests for core domain logic, integration tests for mode workflows and persistence boundaries, and end-to-end TUI interaction tests for critical user journeys.

### Context
TypingTailor combines timing logic, scoring, keyboard-layout mapping, mode-specific behavior, and terminal rendering. Bugs often appear at boundaries (input -> mode engine -> score -> persistence -> display), so confidence requires more than unit tests.

### Alternatives
- Unit tests only.
- E2E-heavy testing with minimal unit coverage.
- Manual regression testing before each release.

### Consequences
- Faster local iteration from a large, stable unit suite.
- Better reliability at integration boundaries without over-reliance on slow E2E tests.
- Requires fixture discipline and clear ownership of test scopes.

## ADR-Q02: Deterministic Time and Randomness in Core Engines

### Decision
Inject clock and randomness providers into timed/scoring/session engines; prohibit direct calls to system time or ambient randomness in domain logic.

### Context
Modes like timed and learning can depend on elapsed time, while learning prompts may use randomized item selection. Non-determinism causes flaky tests and inconsistent score reproducibility.

### Alternatives
- Use `time.time()` and global RNG directly.
- Freeze time globally in tests only.
- Snapshot-test full runs without deterministic internals.

### Consequences
- Repeatable tests and reproducible bug reports via seed/session metadata.
- Slightly more plumbing in constructors and mode setup.
- Clear separation between deterministic core and environment adapters.

## ADR-Q03: Canonical Input Event Normalization

### Decision
Normalize raw key events into a canonical, layout-aware event model before mode logic consumes them.

### Context
TypingTailor supports multiple keyboard layouts and custom layouts. Raw terminal key codes vary by platform/terminal, and mode logic should not encode device-specific conditionals.

### Alternatives
- Let each mode parse terminal key events independently.
- Maintain per-terminal compatibility logic throughout the app.
- Store raw events and interpret at score time.

### Consequences
- Reduced duplication and fewer cross-platform regressions.
- Easier test generation by asserting on canonical events.
- Requires strict validation and versioning of layout mappings.

## ADR-Q04: Strict Configuration and Custom Layout Validation

### Decision
Validate all user-provided configuration and custom layout files at load time against a schema and semantic rules, failing fast with actionable diagnostics.

### Context
Custom layouts and mode settings are high-risk inputs. Silent coercion can produce misleading scores or crashes mid-session.

### Alternatives
- Best-effort parsing with defaults.
- Validate only on first usage of each field.
- Rely on documentation and manual correction.

### Consequences
- Users receive immediate, localized error messages with line/field context.
- Lower runtime failure rate in active typing sessions.
- Additional maintenance burden when schema evolves.

## ADR-Q05: Error Taxonomy and Recovery Policy

### Decision
Use a typed error taxonomy (`UserInputError`, `ConfigError`, `IOError`, `TerminalCapabilityError`, `InternalInvariantError`) with explicit recovery policy per class.

### Context
A TUI app must preserve user trust: avoid stack traces for expected mistakes, but surface deep faults for debugging. Not all failures should terminate the run.

### Alternatives
- Generic exception handling with one fallback message.
- Let exceptions bubble to the terminal.
- Broad retry-on-failure behavior for all errors.

### Consequences
- Predictable UX: user-fixable errors guide correction; system faults create clear bug-report artifacts.
- Better testability of failure paths and resilience behavior.
- Requires disciplined mapping from low-level exceptions to domain error types.

## ADR-Q06: Structured Run Logging with Privacy Boundaries

### Decision
Log each run as structured records (JSONL or equivalent) with stable fields for mode, config hash, seed, timing, score components, and error metadata, while excluding raw typed content by default.

### Context
Stats, diagnostics, and reliability analysis need machine-readable telemetry. Typing content may include sensitive text, so logs must avoid unnecessary capture.

### Alternatives
- Human-readable freeform text logs.
- No logs beyond aggregate stats.
- Log all keystrokes for maximal debugging detail.

### Consequences
- Strong observability for regressions and score disputes.
- Safer default privacy posture.
- Debugging rare edge cases may require opt-in verbose/session-specific capture modes.

## ADR-Q07: Deterministic Scoring Contract and Versioning

### Decision
Define scoring as a pure function over canonical event stream + mode parameters, and stamp each persisted score with a scoring rules version.

### Context
Users expect comparable results over time, but scoring rules may evolve. Without versioning, historical stats can become ambiguous or silently shift.

### Alternatives
- Compute score inline with UI updates and no contract.
- Store only final aggregate score.
- Recompute historical scores automatically on upgrades.

### Consequences
- Reproducible results and explicit backward-compatibility boundaries.
- Safer migrations and clearer communication when scoring changes.
- Requires migration/display logic for mixed-version histories.

## ADR-Q08: Performance Budgets for TUI Responsiveness

### Decision
Adopt explicit performance budgets: keypress-to-render latency target under 16 ms for common paths, no blocking disk/network I/O in the input/render loop, and bounded memory usage for long zen sessions.

### Context
Typing applications are interaction-sensitive. Latency spikes or frame stalls degrade user trust and perceived typing accuracy.

### Alternatives
- Optimize opportunistically only when users complain.
- Prioritize feature velocity over responsiveness.
- Use background threads without strict ownership of shared state.

### Consequences
- Measurable non-functional targets for profiling and CI checks.
- Better sustained responsiveness across modes.
- May require queueing, batching, and async boundaries that increase architectural complexity.

## ADR-Q09: Accessibility and Usability Defaults in Terminal UI

### Decision
Enforce accessibility-oriented TUI defaults: color-independent status signals, configurable contrast themes, keyboard-only navigation, focus visibility, and concise, plain-language prompts/errors.

### Context
Terminal users may have color-vision limitations, low-contrast terminals, or screen reader workflows. A typing trainer is only useful if interaction cues are clear under varied terminal environments.

### Alternatives
- Color-only feedback for speed/accuracy states.
- Dense status widgets with minimal text.
- Assume modern terminals with full ANSI capabilities.

### Consequences
- Broader usability and fewer support issues from unreadable UI states.
- Additional theme-testing matrix and fallback logic.
- Slightly more verbose UI copy and status rendering paths.

## ADR-Q10: Reliability Gates in CI and Release Process

### Decision
Require release gates for quality-critical checks: deterministic test rerun stability, property-based tests for scoring invariants, integration tests for all modes, and minimum branch coverage thresholds on core engines.

### Context
TypingTailor behavior can regress subtly (timing drift, layout mismatch, scoring inconsistencies). A release process without reliability gates risks silent trust erosion.

### Alternatives
- Run tests in CI but allow release on partial failures.
- Coverage-only gate without invariant/property testing.
- Manual pre-release smoke tests.

### Consequences
- Higher confidence that releases preserve correctness and UX reliability.
- Longer CI duration and potentially more maintenance for flaky tests.
- Encourages architectural modularity to keep critical paths testable and fast.
