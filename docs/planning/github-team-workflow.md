# GitHub Team Workflow

## Goal
Ensure all project work is reviewable and approval-driven through GitHub issues, branches, and pull requests.

## Rules
1. Every code change starts from a GitHub issue.
2. Every branch links to a single primary issue.
3. Every PR includes test evidence and risk notes.
4. No direct code changes to `main` for implementation work.

## Branch Naming Convention
- `feature/<issue-number>-<short-slug>`
- `bugfix/<issue-number>-<short-slug>`
- `refactor/<issue-number>-<short-slug>`
- `chore/<issue-number>-<short-slug>`

Example: `feature/8-deterministic-run-engine`

## Standard Execution Flow
1. Create/select issue.
2. Create branch from latest `main`.
3. Implement scoped changes.
4. Add or update tests.
5. Open PR with linked issue and evidence.
6. Address review feedback.
7. Merge only after checks pass and approval is granted.

## PR Requirements
- Linked issue in PR body (`Closes #<number>`).
- Clear scope and acceptance criteria mapping.
- Test evidence summary.
- Rollback or mitigation note for medium/high risk changes.

## Labels and Ownership
- Use `type:*` and `area:*` labels on each issue.
- Use `priority:*` to help sprint ordering.
- Keep epics (`type:epic`) as parent tracking issues.

## Definition of Done
- Acceptance criteria satisfied.
- Required tests added and passing in CI.
- Documentation updated.
- Issue and PR references are complete for auditability.
