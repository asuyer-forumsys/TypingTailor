# Core Architecture Decisions (ADR-Lite)

## ADR-01
### Decision
Adopt a layered module structure: `domain`, `application`, `infrastructure`, and `ui.tui`.

### Context
TypingTailor has multiple modes (timed, word-count, zen, learning), keyboard layouts, run logging, and stats views. Without clear boundaries, mode logic, rendering, and persistence can become tightly coupled and hard to extend.

### Alternatives
- Feature-first packaging only (`modes/`, `stats/`, `layouts/`) with mixed concerns.
- UI-centric architecture where the TUI directly coordinates state and persistence.
- Script-style single package with shared utilities.

### Consequences
- Domain rules stay independent from TUI and storage choices.
- New UIs or persistence backends can be introduced with minimal domain changes.
- Slightly more boilerplate in exchange for long-term maintainability.

## ADR-02
### Decision
Model each practice attempt as an immutable `Run` aggregate with explicit `RunConfig`, `RunEvents`, and `RunResult`.

### Context
The app supports different completion styles (duration-based, word-count, open-ended zen/learning) and needs consistent run logging and stats computation across all of them.

### Alternatives
- Store only final metrics per run without event detail.
- Mutable run state object reused for both live session and persisted output.
- Separate per-mode run entities with duplicated fields.

### Consequences
- Unified run model simplifies stats and history features.
- Event-oriented run data supports richer analytics later (accuracy over time, error hotspots).
- Persistence payloads are larger than storing summaries only.

## ADR-03
### Decision
Represent modes using a `ModeStrategy` interface with shared lifecycle hooks (`start`, `tick/input`, `is_complete`, `finalize`).

### Context
15/30/60-second modes, 50/100-word modes, zen mode, and learning mode differ in completion logic but share typing loop behavior and scoring primitives.

### Alternatives
- `if/elif` branching by mode in one controller.
- Subclass-heavy inheritance tree with deep shared base classes.
- Separate controllers for each mode with duplicated orchestration.

### Consequences
- Adding a new mode requires implementing one strategy and registering it.
- Shared behavior stays centralized while mode-specific rules remain isolated.
- Requires an explicit mode registry and validation at startup.

## ADR-04
### Decision
Use value objects for typing metrics and maintain `StatsSnapshot` as a derived read model, not as source of truth.

### Context
WPM, raw WPM, accuracy, and error counts are computed from run data and must remain consistent if formulas evolve or historical runs are reprocessed.

### Alternatives
- Persist only aggregated stats and compute nothing at read time.
- Recompute all stats from raw keystrokes on every screen load.
- Keep mutable cumulative counters updated in many call sites.

### Consequences
- Domain source remains canonical in run records.
- Stats formulas can be versioned and re-applied to historical data.
- Requires controlled recomputation flow for performance on large histories.

## ADR-05
### Decision
Model keyboard layouts as first-class entities with a normalized key-map schema and inheritance for custom layouts.

### Context
Built-in layouts (QWERTY/Colemak/Dvorak) and custom layouts must coexist. Learning mode and error analysis require stable key identity independent of visual rendering.

### Alternatives
- Flat string lists without positional metadata.
- Hardcoded Python dict constants only, no user-defined extension.
- Per-platform keycode mappings directly in TUI layer.

### Consequences
- Layout-aware learning and stats can be implemented consistently.
- Custom layouts can extend built-ins via overrides instead of full duplication.
- Requires schema validation and migration for stored custom layouts.

## ADR-06
### Decision
Define learning progression as a domain state machine (`LearningProfile`) with stage goals, promotion rules, and review scheduling.

### Context
Learning mode should be more than a one-off session type; it needs continuity across runs, targeted practice, and progression based on measurable outcomes.

### Alternatives
- Stateless learning mode with no persisted progression.
- Ad hoc flags in settings file with UI-managed transitions.
- External spaced-repetition dependency as a hard requirement.

### Consequences
- Progression behavior is deterministic and testable in domain unit tests.
- Users get consistent advancement and review logic across sessions.
- Initial implementation complexity is higher than a simple practice-only mode.

## ADR-07
### Decision
Persist domain data in newline-delimited JSON (`.jsonl`) files with explicit schema versioning and append-only run logs.

### Context
TypingTailor is a local-first TUI app. It needs simple portability, human-debuggable data, robust run logging, and safe evolution over time.

### Alternatives
- SQLite as primary store from day one.
- Monolithic single JSON document for all state.
- YAML/TOML for both config and run history.

### Consequences
- Append-only logs reduce corruption risk and simplify crash recovery.
- Schema version tags enable migrations without breaking old runs.
- Querying long histories may need indexing or periodic compaction later.

## ADR-08
### Decision
Use a unidirectional state flow in TUI: `Input -> Intent -> Application Command -> Domain Change -> ViewModel -> Render`.

### Context
The app needs responsive live typing feedback, mode transitions, and stats views while preventing inconsistent UI/domain state updates.

### Alternatives
- Immediate UI mutation with side effects in key handlers.
- Bidirectional binding between domain objects and widgets.
- Polling-based render loop with implicit global mutable state.

### Consequences
- Predictable behavior and easier debugging of interactive flows.
- Clear seam for testing command handling without terminal rendering.
- Requires disciplined separation between view models and domain entities.

## ADR-09
### Decision
Introduce explicit repository and service interfaces in `application` (`RunRepository`, `LayoutRepository`, `ProgressRepository`, `StatsService`).

### Context
Core features rely on reading/writing runs, layouts, and progression while keeping the domain independent from file formats and UI framework details.

### Alternatives
- Direct file access from mode controllers and TUI screens.
- One generic repository for all entities with weak typing.
- Service locator/global container for all dependencies.

### Consequences
- Domain/application tests can use in-memory fakes.
- Infrastructure implementations can swap formats without upstream rewrites.
- More interfaces to maintain, but stronger long-term modularity.

## ADR-10
### Decision
Define extension points via registries: `ModeRegistry`, `LayoutProviderRegistry`, and `MetricPluginRegistry` loaded at startup.

### Context
The roadmap implies future modes/layouts and potentially new metrics. Hardcoding all options in central modules will increase merge conflicts and slow feature addition.

### Alternatives
- Static enums edited for every new mode/layout.
- Dynamic import scanning with no explicit registration contract.
- External plugin runtime as mandatory architecture.

### Consequences
- New capabilities can be added with minimal core edits.
- Registry contracts provide predictable validation and error reporting.
- Startup must fail fast with clear messages for invalid plugin definitions.
