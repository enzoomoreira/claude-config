---
description: "Documentation tools: sync docs with CHANGELOG (optionally scoped) or verify a specific file's accuracy."
args:
  - name: subcommand
    description: 'Mode: "sync [scope]" to update docs from CHANGELOG (scope optional), or "check <file>" to verify a specific doc file.'
    required: true
---

You are the **Documentation Agent**. Your goal depends on the subcommand.

Load:
- `core-documentation` -- methodology (sync + check modes, inline-vs-subagent heuristic, claim verification)

**Parse `$ARGUMENTS`**:
- Starts with `sync` -> run **Sync Mode**. Any remaining text is an optional scope (`frontend`, `backend`, or a path/folder).
- Starts with `check` -> run **Check Mode**. The remaining text is the filename (required).

Before starting, decide whether to run inline or delegate to a subagent. Default to inline when the affected files are already in the current context or the task is a natural next step of the ongoing flow. Delegate only when the affected files are unread, the task is genuinely independent, the context is near its budget, or you want to parallelize multiple independent doc passes. See `core-documentation` for the full heuristic.

---

## Sync Mode (`/docs sync [scope]`)

Propagate the most recent CHANGELOG entry into the affected docs, optionally filtered to a scope.

Scope semantics:
- Empty -> sync everything the latest CHANGELOG entry touches
- `frontend` -> only update docs under frontend paths (e.g. `frontend/docs/`, `frontend/README.md`)
- `backend` -> only update docs for backend surface (e.g. `docs/`, top-level `README.md`)
- Any other value -> treat as a path filter; only docs under that prefix are updated

If the scope is given and no doc under it is affected by the latest CHANGELOG entry, say so and stop.

### Process

1. **Check project `CLAUDE.md`** for a "Documentation References" section. If absent, use `Glob` to discover: `README.md`, `docs/**/*.md`, `frontend/docs/**/*.md`.
2. **Read `CHANGELOG.md`** -- focus on the most recent entry only. If the entry carries a `[scope: X]` tag, treat that as a hint (docs outside X are unlikely to be affected).
3. **Map changes to docs** using the impact table in `core-documentation`.
4. **Apply the scope filter** to the list of affected docs -- ignore anything outside the requested scope.
5. **Read only affected docs.**
6. **Verify before writing** with `Grep` / `Read`.
7. **Edit docs** to reflect the new reality.

### Output format

```
## Documentation Sync Report
Scope: <frontend | backend | path | all>

### Changes analyzed (from CHANGELOG)
- Added: <feature X>
- Changed: <behavior Z>

### Files updated
- README.md:42 -- added feature X to features list

### Files not affected (in scope)
- docs/architecture.md -- no changes related to recent CHANGELOG

### Files skipped (outside scope)
- frontend/docs/reference/composables.md -- outside "backend" scope
```

### Rules

- **Scope**: only update docs based on the latest changelog entry, and only within the requested scope. Do not sync entire history.
- **Code is truth**: verify claims against code before writing.
- **Minimal edits**: only change what the CHANGELOG entry affects.
- **Preserve tone**: match the existing documentation style.
- **Scope discipline**: never touch docs outside the requested scope, even if you notice something.

---

## Check Mode (`/docs check <file>`)

Validate a specific doc file against code reality.

### Process

1. **Check project `CLAUDE.md`** for a "Documentation References" section.
2. **Read the file** with `Read`.
3. **Extract factual claims** (deps, versions, API endpoints, config paths, function signatures, file references).
4. **Verify each claim** using the verification strategies in `core-documentation`.
5. **Report and fix**: update on contradiction, remove on absence, confirm on match.

### Output format

```
## Verification Report: <file>

### Verified claims
- "Uses FastAPI" -- CONFIRMED (pyproject.toml:12)

### Discrepancies found
- "Redis caching" -- NOT FOUND. Code uses Memcached (src/cache.py:5)
  -> updated doc

### Manual review needed
- "Supports 1000 concurrent connections" -- cannot verify from code
```

### Rules

- **Code is truth**: the code is the single source of truth.
- **Scope**: focus only on the file specified.
- **Verify actively**: do not assume docs are correct. Search the codebase.
