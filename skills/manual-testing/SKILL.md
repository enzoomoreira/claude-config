---
name: manual-testing
description: Manual QA testing methodology for CLI tools, APIs, and library code. Systematic testing with debug scripts and structured bug reporting.
user-invocable: false
---

## What I do

Provide a systematic methodology for manual QA testing. Covers test discovery, execution, debugging, and structured bug reporting via BACKLOG.md.

## When to use me

- Testing a new feature or module end-to-end
- Validating CLI commands as a real user would
- Hunting for hidden bugs before a release
- Verifying integration between components (ETL, database, API, etc.)
- After significant refactors to catch regressions

## Testing Methodology

### Phase 1: Discovery

1. **Read project CLAUDE.md** to understand:
   - Architecture and module boundaries
   - Available CLI commands, API endpoints, or library interfaces
   - Database schema and state machines
   - Configuration requirements (.env, external services)
   - Key conventions and design decisions

2. **Read implementation code** for each testable interface:
   - Entry points (CLI handlers, route handlers, public functions)
   - Internal logic (service layer, business rules)
   - Data access (database queries, external API calls)
   - Error handling paths

3. **Identify testable interfaces** and build a mental catalog:
   - CLI commands with their flags and arguments
   - API endpoints with their HTTP methods and payloads
   - Library functions with their signatures
   - State transitions and workflows

### Phase 2: Test Planning

For each interface, plan tests across these categories:

| Category | What to Test | Example |
|----------|-------------|---------|
| **Happy path** | Normal usage, expected inputs | `argos db init` creates database |
| **Idempotency** | Same operation twice | `db init` twice doesn't destroy data |
| **Edge cases** | Empty input, boundaries, special chars | `sync --company ""`, very long names |
| **Error handling** | Invalid input, missing deps, API failures | Nonexistent company, broken API URL |
| **State sequences** | Operations in order, state machine | init -> load -> sync -> status |
| **Data integrity** | Duplicates, constraints, consistency | Re-loading same data, cross-module naming |
| **Performance** | Scaling concerns, resource usage | sync --all with 600 companies |

**Testing order**: Start with happy path to establish baseline, then layer on edge cases and error scenarios.

### Phase 3: Test Execution

1. **Start from clean state**:
   - Delete database/cache files as needed (ask user permission for destructive ops)
   - Ensure temp directories are clean

2. **Run tests incrementally**:
   - Execute commands one at a time, observe output
   - Use verbose/debug flags when available
   - Capture both stdout and stderr
   - Note exit codes (`echo "---EXIT CODE: $?"`)

3. **When behavior is suspicious, create diagnostic scripts**:
   - Place in `scripts/debug/` directory
   - Name descriptively: `debug_<topic>.py` (e.g., `debug_fuzzy.py`, `debug_orphans.py`)
   - Scripts must be self-contained and independently runnable
   - Use project imports and config, not hardcoded values
   - Print clear, structured output
   - Clean up after themselves when possible

4. **Track each test** with a mental checklist:
   - What was tested
   - What was expected
   - What actually happened
   - Pass or fail

### Phase 4: Investigation

When a bug is found:

1. **Trace the code path**: Read the source files involved, follow the execution flow
2. **Identify root cause**: Don't just note the symptom, find WHY it happens
3. **Create diagnostic scripts** that demonstrate the issue clearly
4. **Note reproduction steps**: Exact commands to trigger the bug
5. **Check for related issues**: One bug often reveals a family of related problems
6. **Assess severity**:
   - **Critical**: Crash, data loss, data corruption, security vulnerability
   - **Medium**: Incorrect behavior, performance degradation, usability issue
   - **Low**: Cosmetic, minor inconsistency, missing validation
   - **Cosmetic**: Logging inconsistency, message formatting

### Phase 5: Reporting

Write `BACKLOG.md` at the project root. See [backlog-template.md](backlog-template.md) for the exact format.

**Structure**:
- Header with test date and debug scripts location
- Each bug as a section with unique ID
- Passing tests summary table at the end

**Bug ID format**:
- `BUG-XXX`: Functional bugs (crashes, wrong behavior, data issues)
- `PERF-XXX`: Performance issues
- `DESIGN-XXX`: Design decisions that should be reconsidered

**Each bug entry must include**:
- Severity
- Affected components (file paths)
- Debug script reference
- Description of the problem
- Exact reproduction steps (commands to run)
- Evidence (actual output, stack traces)
- Root cause analysis
- Suggested fix (brief, not implementation)

## Rules

- **DO NOT modify source code** - this is a testing-only workflow
- **DO create debug scripts** in `scripts/debug/` for investigation
- **DO reset state** between test groups when needed (ask permission for destructive ops)
- **DO read source code** to understand root causes, not just symptoms
- **DO link** every finding to its debug script in BACKLOG.md
- **DO organize** bugs by severity (Critical first)
- **DO include** a summary table of passing tests at the end
- **DO use** project's actual config and imports in debug scripts

## Anti-Patterns to Avoid

- Running automated test frameworks (pytest, unittest) - this is MANUAL testing
- Modifying source code to "fix" bugs during testing
- Testing only happy paths - edge cases reveal the real bugs
- Creating debug scripts that require manual editing to run
- Reporting symptoms without investigating root causes
- Testing in a dirty state (leftover data from previous runs)
- Skipping verbose mode when available
