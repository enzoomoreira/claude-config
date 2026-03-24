---
name: project-setup
description: Generate comprehensive project CLAUDE.md with documentation mapping and project-specific rules
user-invocable: true
argument-hint: "[focus instructions or 'update']"
allowed-tools: Read, Grep, Glob, Bash, Write, Edit
---

## What I do

Generate a complete project-level CLAUDE.md that saves context across sessions.
Also sets up `.claude/rules/` for path-specific conditional rules when needed.

## When to use me

- Setting up Claude Code for a new project
- Updating an existing project CLAUDE.md
- When a project CLAUDE.md feels incomplete or outdated

## Arguments

The optional argument customizes behavior:

- `/project-setup` -- gera CLAUDE.md completo (default)
- `/project-setup foque em API publica` -- enfatiza secao de tutorial/API
- `/project-setup update` -- atualiza existente sem reescrever do zero

When a focus instruction is provided, give extra depth to that area
(more examples, more detail) while still generating the full CLAUDE.md.

## Why This Matters

A well-structured CLAUDE.md means:
- Agent understands the project without re-exploring every session
- Documentation stays mapped (agent knows what is documented where)
- Project-specific rules are captured once, applied always
- Less tokens wasted on repeated discovery
- Auto-memory builds on solid project context

## Step 1: Detect Project Type

Before generating anything, determine the project type. This drives which
sections get more depth and which rules are relevant.

Detection heuristics (check in order):

| Signal | Project Type |
|--------|-------------|
| `[build-system]` + `packages` in pyproject.toml, or `setup.py` with `py_modules`/`packages` | **Library** |
| `FastAPI`, `Flask`, `Django`, `Express`, `Gin` in deps | **Web App** |
| `[project.scripts]` or `[tool.poetry.scripts]` or `bin/` entry points | **CLI Tool** |
| `pipeline/`, `dags/`, `airflow`, `prefect`, `dagster` in deps or dirs | **Data Pipeline** |
| `Dockerfile` + `docker-compose.yml` + service dirs | **Microservice** |
| None of the above | **Generic** (use full template) |

A project can be multiple types (e.g., library + CLI). Combine sections.

## Step 2: Discovery Process

When generating CLAUDE.md for a new project, follow this order:

1. **Read existing CLAUDE.md** (if any) -- preserve what's already good
2. **Read pyproject.toml / package.json / go.mod** -- tech stack, deps, project type
3. **Read README.md** (if exists) -- project purpose
4. **Explore directory structure** -- `ls` top-level, then key subdirectories
5. **Find all .md files** -- `Glob **/*.md` to map documentation
6. **Read key entry points** -- `__init__.py`, `main.py`, `app.py`, route files
7. **Identify patterns** -- base classes, shared types, error hierarchies
8. **Read public API surface** -- exported symbols, method signatures, type hints
9. **Check .claude/rules/** -- preserve existing rules during updates
10. **Generate CLAUDE.md** with all sections below
11. **Generate .claude/rules/** -- path-specific rules (see Rules section)

## CLAUDE.md Structure

The project CLAUDE.md should contain these sections in order:

### 1. Project Overview

Brief description: what the project does, who it's for, what stage it's in.

```markdown
# Project Name

Brief description of the project purpose and current state.
Tech stack: Python 3.12, FastAPI, DuckDB, Pydantic v2.
Package manager: uv.
```

Keep it to 2-4 lines. Enough for the agent to understand context immediately.

### 2. Project Structure

Actual directory tree with brief annotations. Only include meaningful directories.

```markdown
## Project Structure

src/mypackage/
  core/           # Business logic and domain models
  api/            # FastAPI routes and middleware
  services/       # External service integrations
  utils/          # Shared utilities
scripts/          # Automation and manual test scripts
docs/             # Project documentation
data/
  raw/            # Input data (gitignored)
  outputs/        # Generated outputs
```

**How to generate:** Run `ls` or use `Glob` to see actual structure. Do NOT guess.

### 3. Usage Tutorial (by project type)

This section is critical. It teaches the agent (and future sessions) how to
actually use the project's public interface. The depth and format depend on
the project type detected in Step 1.

**General principle:** Include real, working code snippets that an agent can
copy-paste into a debug script to verify behavior. Cover the happy path first,
then edge cases and error handling.

#### Library

Focus: public API with imports, method signatures, parameters, return types.

```markdown
## Tutorial: API Publica

### Fluxo basico

\`\`\`python
import mylib

# Step 1: Initialize
client = mylib.create_client(api_key="...")

# Step 2: Basic operation
result = client.fetch("resource_id")
# Returns: pd.DataFrame with columns [A, B, C]

# Step 3: Advanced usage
result = client.fetch("resource_id", filters={"status": "active"}, limit=100)
\`\`\`

### Method signatures

\`\`\`python
client.fetch(
    resource_id,          # str, required
    *,
    filters=None,         # dict[str, str] | None
    limit=100,            # int
    columns=None,         # list[str] | None -- None = all columns
) -> pd.DataFrame
\`\`\`

### Error handling

\`\`\`python
from mylib.exceptions import NotFoundError, RateLimitError

try:
    result = client.fetch("bad_id")
except NotFoundError:
    ...
except RateLimitError:
    ...
\`\`\`
```

**How to generate:**
1. Read `__init__.py` -- find all public exports
2. Read each exported class/function signature (type hints, defaults, docstrings)
3. Identify the typical user workflow (what order do they call things?)
4. Write end-to-end examples with comments showing return types
5. Document the exception hierarchy if one exists

#### Web App

Focus: endpoints, request/response shapes, auth flow.

```markdown
## Tutorial: API Endpoints

### Auth
POST /auth/login -- body: {email, password} -> {token}
All other endpoints require: Authorization: Bearer {token}

### Core Resources
GET    /api/users          -> paginated list
POST   /api/users          -> create user
GET    /api/users/{id}     -> single user
PATCH  /api/users/{id}     -> update user
DELETE /api/users/{id}     -> 204 No Content

### Response shape
All endpoints return: {"data": T, "meta": {"page": int, "total": int}}
Errors return: {"error": {"code": str, "message": str}}
```

**How to generate:**
1. Find route definitions (decorators like `@app.get`, `@router.post`, etc.)
2. Read request/response models (Pydantic, dataclasses, TypedDict)
3. Identify auth middleware and common middleware
4. Document the standard response envelope

#### CLI Tool

Focus: commands, flags, typical invocations.

```markdown
## Tutorial: CLI Commands

### Basic usage
myapp process --input data.csv --output results.parquet
myapp validate --schema config.yaml

### Common flags
--verbose / -v    Show detailed output
--dry-run         Preview without executing
--format          Output format: json | csv | table (default: table)
```

**How to generate:**
1. Find entry point in `pyproject.toml` `[project.scripts]`
2. Read CLI framework setup (click, typer, argparse)
3. List all commands with their arguments and flags
4. Include 2-3 real invocation examples

#### Data Pipeline

Focus: data flow, stages, how to run.

```markdown
## Tutorial: Pipeline

### Data flow
raw/ -> stage_1 (clean) -> stage_2 (transform) -> stage_3 (aggregate) -> output/

### Running
uv run python -m pipeline.run --stage clean --date 2024-01-01
uv run python -m pipeline.run --all  # full pipeline

### Key tables/files
- raw/events/*.parquet -- source events
- processed/daily_agg.parquet -- daily aggregates
```

**How to generate:**
1. Find pipeline entry points (DAG definitions, main scripts)
2. Trace data flow from input to output
3. Document how to run individual stages and full pipeline
4. List key data artifacts

### 4. Documentation References

Map every documented topic to its file. This is critical for the `documentation` skill.

```markdown
## Documentation References

- README.md: Installation, quickstart, feature overview
- docs/api.md: REST API endpoints, request/response schemas
- docs/architecture.md: System design, data flow, key decisions
- docs/deployment.md: Deploy process, environment variables
- CHANGELOG.md: Chronological change history
```

**How to generate:**
1. Use `Glob` to find all `.md` files in the project (exclude `.venv/`, `node_modules/`)
2. Read the first 20 lines of each to understand its purpose
3. Map topic to file path
4. If a topic has NO documentation, list it under "Undocumented" so the agent
   knows not to waste time looking for it

```markdown
### Undocumented (code-only)
- Internal caching strategy
- Background job processing
- Data migration scripts
```

### 5. Key Patterns and Conventions

Project-specific patterns that differ from or extend global CLAUDE.md rules.

```markdown
## Conventions

- All API routes return `APIResponse[T]` wrapper type
- Database access only through repository classes in `src/mypackage/repos/`
- Config loaded from environment via `src/mypackage/config.py`
- Errors use custom hierarchy: `AppError` -> `NotFoundError`, `ValidationError`
```

**How to discover:**
- Check `__init__.py` for public API patterns
- Look at existing routes/endpoints for response patterns
- Check for base classes or shared abstractions
- Look at import patterns across files

### 6. External Dependencies Worth Noting

Only list dependencies that affect how the agent should write code (not every pip package).

```markdown
## Key Dependencies

- **FastAPI** (0.104+): Async framework, use dependency injection
- **DuckDB**: In-process analytics, query Parquet files directly
- **Pydantic v2**: Use model_validator, field_validator (not v1 validators)
- **HTTPX**: Async HTTP client (not requests)
```

**How to discover:** Read `pyproject.toml` dependencies, focus on ones that have
specific patterns or version-sensitive APIs.

### 7. Project-Specific Rules

Anything unique to this project that the global CLAUDE.md doesn't cover.

```markdown
## Project Rules

- All data files go in `data/` with appropriate subdirectory
- Never import from `src/mypackage/core/` in `scripts/` - use the public API
- Environment variables prefixed with `MYAPP_`
- Logging via `structlog`, not stdlib `logging`
```

## Conditional Rules with .claude/rules/

### What are rules?

Files in `.claude/rules/` with a `paths` frontmatter. They are **only loaded
into context when the agent is reading/editing files that match the glob pattern**.
This saves context tokens and avoids irrelevant instructions.

### When to create a rule vs. keep in CLAUDE.md

| Situation | Where |
|-----------|-------|
| Rule applies to the **entire project** | CLAUDE.md |
| Rule only matters when editing **specific paths** | `.claude/rules/` |
| Rule is about **architecture or flow** across modules | CLAUDE.md |
| Rule is about **patterns within** a specific directory | `.claude/rules/` |

**Decision test:** "Would this instruction be noise if I'm editing a completely
different part of the codebase?" If yes, make it a rule.

### How to create rules

```yaml
# .claude/rules/rule-name.md
---
paths: ["glob/pattern/**/*.py"]
---
Rule content here. Keep concise -- 3-5 lines max.
Focus on what to DO, not background explanation.
```

### Common rule patterns by directory

Evaluate which of these apply to the project and create only the relevant ones:

#### tests/
```yaml
---
paths: ["tests/**/*.py"]
---
Run with: uv run pytest tests/ -v
Integration tests use fixtures from conftest.py (no real HTTP).
Contract tests use @pytest.mark.contract (real external calls).
Never create tests proactively -- only via /create-tests.
```

#### providers/ or services/ (classes with inheritance)
```yaml
---
paths: ["src/**/providers/**/*.py"]
---
Collectors inherit from BaseCollector. Explorers inherit from BaseExplorer.
New read() must call _validate_required_params, _validate_columns, _finalize_read.
New list() must delegate to _base_list() and implement _build_list_conditions().
```

#### api/ or routes/ (web endpoints)
```yaml
---
paths: ["src/**/api/**/*.py", "src/**/routes/**/*.py"]
---
All routes return APIResponse[T] wrapper.
Use dependency injection for auth (Depends(get_current_user)).
Validate request bodies with Pydantic models, not manual checks.
```

#### scripts/ (automation scripts)
```yaml
---
paths: ["scripts/**/*.py"]
---
Scripts can use print() for output.
Type hints optional on one-off scripts.
Use the project's public API (import mypackage), not internal modules.
```

#### migrations/ (database migrations)
```yaml
---
paths: ["migrations/**/*.py", "alembic/**/*.py"]
---
Every migration must be reversible (implement downgrade).
Test migration on a copy before applying to shared environments.
Never modify a migration that has already been applied in production.
```

#### config/ or infra/ (infrastructure code)
```yaml
---
paths: ["src/**/infra/**/*.py", "src/**/config/**/*.py"]
---
Settings use pydantic-settings with env_prefix.
Never hardcode paths or credentials -- use environment variables.
Cache paths resolved via platformdirs (cross-platform).
```

### Rules to NOT create

- Rules that just restate what's in CLAUDE.md
- Rules for directories with < 3 files (not worth the overhead)
- Rules about code style (that's the linter's job)
- Rules that are obvious from reading the code (e.g., "this file uses pandas")

## Quality Checklist

Before finalizing, verify:

- [ ] Project description is accurate and concise
- [ ] Directory structure matches reality (not aspirational)
- [ ] Project type correctly detected and tutorial section matches
- [ ] Tutorial has real, working code examples (not placeholders)
- [ ] Method signatures include parameter types, defaults, and return types
- [ ] Exception/error hierarchy documented if one exists
- [ ] Every existing .md file is mapped in Documentation References
- [ ] Undocumented areas are explicitly listed
- [ ] Key dependencies mention version-sensitive patterns
- [ ] No placeholder or template text left in
- [ ] Rules created only for paths that need them (not every directory)
- [ ] Each rule is concise (3-5 lines) and actionable

## Updating Existing CLAUDE.md

When run on a project that already has CLAUDE.md:

1. Read the existing CLAUDE.md first
2. Check if structure matches the template above
3. Add missing sections (especially Tutorial and Documentation References)
4. Update directory structure if it changed
5. Update tutorial if public API changed (new methods, changed signatures)
6. Do NOT remove project-specific rules the user added manually
7. Do NOT rewrite sections that are already well-written

For `.claude/rules/`:

1. Read all existing files in `.claude/rules/`
2. Preserve rules the user added manually
3. Update rules if the patterns they reference changed (renamed dirs, etc.)
4. Add new rules only if new directories emerged that warrant them
5. Remove rules for directories that no longer exist
