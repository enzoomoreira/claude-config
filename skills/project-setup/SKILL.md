---
name: project-setup
description: Generate comprehensive project CLAUDE.md with documentation mapping and project-specific rules
user-invocable: true
argument-hint: "[project-path]"
allowed-tools: Read, Grep, Glob, Bash, Write, Edit
---

## What I do

Generate a complete project-level CLAUDE.md that saves context across sessions.
Also sets up `.claude/rules/` for path-specific conditional rules when needed.

## When to use me

- Setting up Claude Code for a new project
- Updating an existing project CLAUDE.md
- When a project CLAUDE.md feels incomplete or outdated

## Why This Matters

A well-structured CLAUDE.md means:
- Agent understands the project without re-exploring every session
- Documentation stays mapped (agent knows what is documented where)
- Project-specific rules are captured once, applied always
- Less tokens wasted on repeated discovery
- Auto-memory builds on solid project context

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

### 3. Documentation References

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
1. Use `Glob` to find all `.md` files in the project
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

### 4. Key Patterns and Conventions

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

### 5. External Dependencies Worth Noting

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

### 6. Project-Specific Rules

Anything unique to this project that the global CLAUDE.md doesn't cover.

```markdown
## Project Rules

- All data files go in `data/` with appropriate subdirectory
- Never import from `src/mypackage/core/` in `scripts/` - use the public API
- Environment variables prefixed with `MYAPP_`
- Logging via `structlog`, not stdlib `logging`
```

## Conditional Rules with .claude/rules/

For path-specific rules, create files in `.claude/rules/`:

```yaml
# .claude/rules/api-routes.md
---
paths: ["src/**/api/**/*.py"]
---
All API routes must use dependency injection for auth.
Return types must be APIResponse[T].
```

```yaml
# .claude/rules/scripts.md
---
paths: ["scripts/**/*.py"]
---
Scripts can use print() for output.
No need for type hints on one-off scripts.
```

Use rules/ when a convention only applies to certain file paths.

## Discovery Process

When generating CLAUDE.md for a new project, follow this order:

1. **Read existing CLAUDE.md** (if any) - preserve what's already good
2. **Read pyproject.toml / package.json / go.mod** - understand tech stack and deps
3. **Read README.md** (if exists) - understand project purpose
4. **Explore directory structure** - `ls` top-level, then key subdirectories
5. **Find all .md files** - `Glob **/*.md` to map documentation
6. **Read key entry points** - `__init__.py`, `main.py`, `app.py`, route files
7. **Identify patterns** - base classes, shared types, error hierarchies
8. **Generate CLAUDE.md** with all sections above
9. **Create .claude/rules/ files** if path-specific rules are needed

## Quality Checklist

Before finalizing the CLAUDE.md, verify:

- [ ] Project description is accurate and concise
- [ ] Directory structure matches reality (not aspirational)
- [ ] Every existing .md file is mapped in Documentation References
- [ ] Undocumented areas are explicitly listed
- [ ] Key dependencies mention version-sensitive patterns
- [ ] No placeholder or template text left in

## Updating Existing CLAUDE.md

When run on a project that already has CLAUDE.md:

1. Read the existing file first
2. Check if structure matches the template above
3. Add missing sections (especially Documentation References if absent)
4. Update directory structure if it changed
5. Do NOT remove project-specific rules the user added manually
6. Do NOT rewrite sections that are already well-written
