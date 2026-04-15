---
name: core-manual-testing
description: Manual QA methodology -- discovery, planning, execution with throwaway repros, investigation, BACKLOG.md reporting. Stack-agnostic.
user-invocable: false
---

## What I do

Provide a systematic methodology for manual QA. Covers discovery, test execution, debugging with throwaway repros, and structured bug reporting via `BACKLOG.md`. Stack-specific commands (how to run the CLI, how to hit the API, how to inspect the frontend) come from the `stack-*` skills.

## When to use me

- Testing a new feature or module end-to-end
- Validating CLI commands as a real user would
- Hunting for hidden bugs before a release
- Verifying integration between components (ETL, database, API, frontend flow, etc.)
- After significant refactors to catch regressions

## Phase 1 -- Discovery

1. **Read project `CLAUDE.md`** for:
   - Architecture and module boundaries
   - Testable interfaces (CLI commands, API endpoints, library functions, frontend flows)
   - Database schema and state machines
   - Configuration requirements (`.env`, external services)
   - Key conventions and design decisions

2. **Read implementation code** for each testable interface:
   - Entry points (CLI handlers, route handlers, public functions, Vue views)
   - Internal logic (services, business rules, composables)
   - Data access (DB queries, external API calls, HTTP clients)
   - Error handling paths

3. **Build a mental catalog** of testable interfaces:
   - CLI commands with flags and args
   - HTTP endpoints with methods and payloads
   - Library functions with signatures
   - UI flows with user actions
   - State transitions

## Phase 2 -- Test planning

For each interface, plan tests across these categories:

| Category | What to test | Example |
|---|---|---|
| **Happy path** | Normal usage | `<cli> db init` creates the database |
| **Idempotency** | Same operation twice | `db init` twice does not destroy data |
| **Edge cases** | Empty input, boundaries, special chars | `sync --company ""`, very long names |
| **Error handling** | Invalid input, missing deps, API failures | Nonexistent company, broken API URL |
| **State sequences** | Operations in order, state machine | init -> load -> sync -> status |
| **Data integrity** | Duplicates, constraints, consistency | Re-loading same data |
| **Performance** | Scaling concerns, resource usage | sync --all with large dataset |

Testing order: happy path first to establish baseline, then edge cases and error scenarios.

## Phase 3 -- Test execution

1. **Start from clean state.** Delete database / cache files as needed (ask user permission for destructive ops). Ensure temp directories are clean.

2. **Run tests incrementally.** Execute commands one at a time, observe output. Use verbose / debug flags when available. Capture stdout + stderr. Note exit codes.

3. **When behavior is suspicious, run a throwaway repro.** Prefer inline commands over creating files whenever possible:
   - Python: `uv run python -c "from pkg.mod import fn; print(fn(...))"`
   - Node / TS: `bun run -e "import { fn } from './src/foo'; console.log(fn(...))"` or `bunx tsx -e '...'`
   - Shell: curl / jq one-liners for API checks

   Only create a persistent file in `scripts/debug/` when:
   - The repro is large enough that a `-c` call becomes unreadable
   - The user will need to run it again themselves
   - It produces an artifact referenced in `BACKLOG.md`

   Persistent debug scripts follow the convention:
   - Location: `scripts/debug/`
   - Name: `debug_<topic>.py` / `.ts`
   - Self-contained and independently runnable
   - Uses project imports / config, not hard-coded values
   - Prints clear, structured output

4. **Track each test** with a mental checklist:
   - What was tested
   - What was expected
   - What actually happened
   - Pass or fail

## Phase 4 -- Investigation

When a bug is found:

1. **Trace the code path.** Read the source files involved, follow execution flow.
2. **Identify root cause.** Not just the symptom -- find WHY it happens.
3. **Produce a minimal repro.** A `-c` snippet, a curl, or a short debug script.
4. **Note reproduction steps.** Exact commands to trigger the bug.
5. **Check for related issues.** One bug often reveals a family.
6. **Assess severity:**
   - **Critical**: crash, data loss / corruption, security vulnerability
   - **Medium**: incorrect behavior, performance degradation, usability issue
   - **Low**: cosmetic, minor inconsistency, missing validation
   - **Cosmetic**: logging inconsistency, message formatting

## Phase 5 -- Reporting

Write `BACKLOG.md` at the project root.

### Structure

- Header with test date and debug-scripts location (if any were created)
- Each bug as a section with a unique ID
- Passing tests summary table at the end

### Bug ID format

- `BUG-XXX` -- functional bugs (crash, wrong behavior, data issue)
- `PERF-XXX` -- performance issue
- `DESIGN-XXX` -- design decision to reconsider

### Each bug entry includes

- Severity
- Affected components (file paths)
- Debug script / repro reference
- Problem description
- Exact reproduction steps
- Evidence (actual output, stack trace)
- Root cause analysis
- Suggested fix (brief, not implementation)

## Rules

- **DO NOT modify source code** -- testing only workflow.
- **DO prefer throwaway repros** over creating persistent files.
- **DO create debug scripts** in `scripts/debug/` only when the complexity warrants it.
- **DO reset state** between test groups when needed (ask permission for destructive ops).
- **DO read source code** to understand root causes, not just symptoms.
- **DO link** every finding to its repro (command or script) in `BACKLOG.md`.
- **DO organize** bugs by severity (Critical first).
- **DO include** a summary table of passing tests at the end.

## Anti-patterns

**Don't:**
- Run automated test frameworks (pytest, vitest) -- this is MANUAL testing
- Modify source code to "fix" bugs during testing
- Test only happy paths -- edge cases reveal real bugs
- Create debug scripts that require manual editing to run
- Report symptoms without investigating root causes
- Test in a dirty state (leftover data from previous runs)
- Skip verbose / debug flags when available
- Default to creating files in `scripts/debug/` when a `-c` would do
