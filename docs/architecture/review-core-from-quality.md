# Review: decisions-core.md (Quality/Testing/Reliability)

## Strengths
- Clear separation of concerns (ADR-01, ADR-09) improves test isolation and allows in-memory fakes for fast, deterministic tests.
- `Run` + event-oriented model (ADR-02) and derived stats model (ADR-04) create a strong foundation for replay-based validation and formula evolution.
- Unidirectional TUI flow (ADR-08) and explicit registries (ADR-10) increase debuggability and startup-time contract checking.
- Schema versioning and append-only logs (ADR-07) are a good baseline for local-first durability and migration readiness.

## Risks and Recommended Amendments (Highest Severity First)

### High
1. **Crash consistency and data durability are underspecified for `.jsonl` persistence** (ADR-07).
   - Risk: power loss/kill during append can leave torn or partially written lines; concurrent writes can interleave; migrations may be non-recoverable.
   - Amendments:
     - Define atomic write protocol (`temp` + `fsync` + `rename`) for non-append files and explicit append safety rules.
     - Require line-level integrity markers (checksum/length) and startup recovery scan that truncates invalid tail records.
     - Define single-writer locking strategy and behavior on lock contention.
     - Add reliability tests: kill-in-the-middle append, partial-line recovery, concurrent write contention, migration rollback.

2. **No explicit latency/reliability budgets for typing loop under load** (ADR-03, ADR-08).
   - Risk: high keystroke rate or slow I/O can cause dropped input, laggy rendering, or inconsistent mode completion.
   - Amendments:
     - Add non-functional targets (e.g., max input-to-render latency, zero lost keystrokes in normal operation).
     - Specify backpressure policy: buffer size, overflow behavior, and ordering guarantees.
     - Add stress/soak tests with synthetic high-rate input and fault-injected slow repository operations.

### Medium
3. **Versioning strategy is present but compatibility policy is not defined** (ADR-04, ADR-05, ADR-07, ADR-10).
   - Risk: formula/layout/plugin/schema changes can silently alter results or break loading of older data.
   - Amendments:
     - Define compatibility matrix (read N-2, write latest), deprecation windows, and explicit migration ownership.
     - Version stats formulas separately and store formula version with snapshots/results.
     - Add golden-file regression suite for historical runs/layouts across versions.

4. **Extension-point safety boundaries are unclear** (ADR-10).
   - Risk: third-party metric/mode extensions can degrade startup reliability or corrupt domain invariants.
   - Amendments:
     - Define plugin contract tests, timeout/error isolation, and deterministic load order.
     - Require capability/version declaration and fail-closed behavior for incompatible plugins.

5. **Learning progression reliability for interrupted sessions is not explicit** (ADR-06).
   - Risk: duplicate promotions/reviews or missed scheduling on crash/restart boundaries.
   - Amendments:
     - Define idempotent transition rules and commit boundaries for progression updates.
     - Add property/state-machine tests: restart at every transition edge, replay same run twice, clock-skew scenarios.

### Low
6. **Test strategy is implied but not codified as architecture acceptance criteria** (all ADRs).
   - Risk: architecture drifts without objective quality gates.
   - Amendments:
     - Add an ADR appendix with required test layers: domain property tests, application contract tests, persistence fault-injection, TUI integration snapshots.
     - Define minimal CI gates (coverage floor for domain/application, migration test pass, deterministic replay pass).

## Suggested Cross-Cutting Addendum
Add one short "Reliability & Testability Guardrails" section to `decisions-core.md` covering:
- durability protocol,
- compatibility/version policy,
- input-loop latency/loss SLOs,
- required test gates.
