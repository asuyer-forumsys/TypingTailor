# TypingTailor Use Cases

## Scope
This document defines primary user-facing use cases for the first planning phase of TypingTailor, a Python TUI typing practice application.

## Actors
- User: person practicing typing in the TUI.
- TypingTailor System: app components responsible for session setup, input capture, scoring, and persistence.

## Shared Definitions
- WPM: words per minute, based on a standard 5-character word.
- Accuracy: percentage of correctly typed characters or words (implementation-defined, but consistent across modes).
- Run: one completed typing session in any practice mode.
- Last run stats: summary metrics from the most recently completed run.

## UC-01: Start App and Choose Keyboard Layout
### Goal
Allow the user to launch TypingTailor and select a typing layout profile (QWERTY, Colemak, Dvorak, or custom).

### Preconditions
- TypingTailor is installed and executable.
- A terminal is available.

### Trigger
- User starts the app.

### Main Flow
1. System shows the main menu.
2. User opens layout settings.
3. System shows built-in options: QWERTY, Colemak, Dvorak.
4. User selects one layout.
5. System stores selection as active layout for the current session (and optionally as default).
6. System returns user to main menu with active layout visible.

### Alternate/Exception Flows
- A1: User selects custom layout.
  1. System prompts for custom layout definition source (file/input).
  2. User provides mapping.
  3. System validates mapping.
  4. If valid, system saves and activates custom layout.
- E1: Invalid custom mapping.
  1. System reports validation errors.
  2. User edits mapping or cancels.

### Postconditions
- One layout is active for upcoming practice runs.

### Acceptance Criteria
- User can activate any built-in layout in <= 3 interactions from main menu.
- Invalid custom mappings are rejected with actionable errors.

## UC-02: Timed Practice Run (15/30/60 seconds)
### Goal
Allow the user to complete a timed typing run using generated/provided words.

### Preconditions
- App is running.
- Active keyboard layout is set.

### Trigger
- User selects Timed Mode.

### Main Flow
1. System shows timed options: 15s, 30s, 60s.
2. User selects a duration.
3. System presents word list/prompt and starts timer at first keystroke or explicit start.
4. User types words until timer ends.
5. System stops input capture at timeout.
6. System calculates run metrics (e.g., WPM, accuracy, errors).
7. System saves run to history.
8. System makes run available as last run stats.

### Alternate/Exception Flows
- A1: User exits early.
  1. System asks to discard or save partial run (policy-defined).
- E1: Terminal input interruption.
  1. System ends run safely.
  2. System preserves consistent state (no corrupted log entry).

### Postconditions
- Timed run results are persisted and visible in stats.

### Acceptance Criteria
- Timer enforcement is accurate to within one second in TUI context.
- Completed run appears in history immediately.

## UC-03: Fixed-Word Practice Run (50/100 words)
### Goal
Allow the user to type a fixed number of words as quickly and accurately as possible.

### Preconditions
- App is running.
- Active keyboard layout is set.

### Trigger
- User selects Word Count Mode.

### Main Flow
1. System shows options: 50 words, 100 words.
2. User selects target count.
3. System presents prompt containing at least target number of words.
4. User types until target count is completed.
5. System stops timer on completion.
6. System calculates metrics (elapsed time, WPM, accuracy, errors).
7. System saves run and updates last run stats.

### Alternate/Exception Flows
- A1: User cancels run mid-way.
  1. System confirms cancellation.
  2. Partial result handling follows configured policy.

### Postconditions
- Completed fixed-word run is logged.

### Acceptance Criteria
- Run ends exactly when target word count is satisfied.
- Metrics reflect only the active run window.

## UC-04: Zen Practice Run (No Limit)
### Goal
Allow free-form continuous typing practice without hard time or word limits.

### Preconditions
- App is running.
- Active keyboard layout is set.

### Trigger
- User selects Zen Mode.

### Main Flow
1. System starts an unlimited session and displays prompt stream.
2. User types continuously.
3. System tracks live metrics during session.
4. User explicitly ends session.
5. System computes final run metrics from session duration and input.
6. System saves run and exposes as last run stats.

### Alternate/Exception Flows
- A1: User pauses and resumes (if supported).
  1. System handles pause state without counting paused time.
- E1: Abrupt app termination.
  1. System recovers gracefully on next launch.
  2. Incomplete run is either discarded or flagged as incomplete.

### Postconditions
- A user-terminated Zen run is persisted.

### Acceptance Criteria
- Zen mode can run indefinitely without forced timeout.
- User has a clear and reliable session-end action.

## UC-05: Learning Mode (Introduce One Letter at a Time)
### Goal
Guide skill development by progressively introducing letters.

### Preconditions
- App is running.
- Learning progression rules are defined.

### Trigger
- User selects Learning Mode.

### Main Flow
1. System determines current learning stage (letter set).
2. System builds prompts constrained to unlocked letters.
3. User completes a practice run for the stage.
4. System evaluates completion criteria (e.g., minimum accuracy/WPM threshold across one or more runs).
5. If criteria met, system unlocks next letter.
6. System stores updated progression state.

### Alternate/Exception Flows
- A1: Criteria not met.
  1. System keeps current stage.
  2. System suggests retry with feedback.
- A2: User resets learning progress.
  1. System requests confirmation.
  2. System resets stage to initial state.

### Postconditions
- Learning progress is persisted between app sessions.

### Acceptance Criteria
- Prompts for a stage contain only allowed letters for that stage.
- Unlock logic is deterministic and persisted.

## UC-06: View Last Run Statistics
### Goal
Allow user to quickly review performance after a run.

### Preconditions
- At least one run has been completed.

### Trigger
- User opens Statistics screen.

### Main Flow
1. System loads most recent completed run.
2. System displays summary metrics (mode, duration/word count, WPM, accuracy, error counts, timestamp).
3. User returns to main menu.

### Alternate/Exception Flows
- E1: No prior runs.
  1. System displays an empty-state message.
  2. System suggests starting a practice run.

### Postconditions
- No data changes required.

### Acceptance Criteria
- Stats screen opens without failure after every completed run.
- Empty state is handled without crashing.

## UC-07: Persist and Maintain Run History
### Goal
Keep a durable log of all completed runs for later analysis.

### Preconditions
- Writable storage location is available.

### Trigger
- Any run completes.

### Main Flow
1. System serializes run data in a consistent schema.
2. System appends/stores record in history datastore.
3. System confirms successful write.
4. Future stats queries read from this datastore.

### Alternate/Exception Flows
- E1: Write failure (permission/disk/full/path error).
  1. System warns user.
  2. System keeps app usable.
  3. System retries or queues write based on policy.
- E2: Corrupted history entry.
  1. System skips invalid entries safely.
  2. System reports recoverable corruption.

### Postconditions
- Completed runs are retrievable across restarts.

### Acceptance Criteria
- No completed run is silently dropped.
- Corrupt history data does not crash app startup.

## UC-08: Define and Use a Custom Keyboard Layout
### Goal
Allow users outside built-in layouts to practice with personal keyboard mappings.

### Preconditions
- User has a valid layout definition.

### Trigger
- User chooses Custom Layout from layout settings.

### Main Flow
1. System requests custom layout details.
2. User provides layout mapping.
3. System validates required keys and mapping consistency.
4. System saves custom layout profile.
5. User activates custom layout.
6. Practice modes use the custom profile.

### Alternate/Exception Flows
- E1: Missing required keys.
  1. System identifies missing/duplicate entries.
  2. User revises definition.

### Postconditions
- Custom layout is available for future sessions.

### Acceptance Criteria
- Custom layout can be saved, selected, and used in all practice modes.
- Validation catches structural mapping errors before activation.

## Non-Functional Notes for Planning
- Reliability: app should handle interrupts and storage errors without data loss for completed runs.
- Performance: TUI input/render loop should remain responsive during long Zen sessions.
- Testability: each use case should map to automated tests (unit for scoring/progression, integration for mode flows, persistence tests for history).
- UX clarity: mode setup and run termination actions should be explicit in terminal UI.
