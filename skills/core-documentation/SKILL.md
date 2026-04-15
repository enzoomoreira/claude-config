---
name: core-documentation
description: When and how to document -- inline-vs-subagent heuristic, sync mode (CHANGELOG -> docs), check mode (doc vs code), claim verification
user-invocable: false
---

## What I do

Keep project documentation aligned with code. Two modes: **sync** (propagate CHANGELOG changes into docs) and **check** (verify a specific doc file against code reality). I own the methodology; stack-specific doc conventions (e.g. where FastAPI route docs live vs where Pinia store docs live) are inferred from the project's `CLAUDE.md` Documentation References section.

## Inline vs subagent -- heuristic (not binary)

The old rule "always run `/docs sync` via subagent" was wrong. Subagents cost a full context transfer (re-reading diff, re-reading docs, re-reading CLAUDE.md), which is often more expensive than doing the work inline in a warm conversation.

**Run inline when:**
- The files affected by the doc update are already loaded into the current conversation
- The task is a natural next step of the current flow (e.g. `/docs sync` immediately after a set of changes we just discussed)
- The conversation carries nuance the subagent would have to reconstruct from a prompt

**Delegate to a subagent (Task tool, Explore or general-purpose) when:**
- The doc update spans files the main conversation has not read and is unlikely to need again
- The task is genuinely independent from the ongoing work (a background audit of a separate module's docs)
- The main context is near its budget and offloading intermediate artifacts is worth the transfer cost
- You want to parallelize: several independent doc-sync passes across unrelated subtrees at once

**When in doubt:** start inline. If you realize mid-task that the scope is much larger than the warm context, stop and delegate then.

## Critical first step (for any mode)

Read the project's `CLAUDE.md` "Documentation References" section. It maps WHAT is documented to WHERE. Do NOT read all docs blindly.

If no `Documentation References` section exists, use `Glob` to discover: `README.md`, `docs/**/*.md`, `CONTRIBUTING.md`, `frontend/docs/**/*.md`.

## Mode: Sync (triggered by `/docs sync`)

### Process

1. **Read `CHANGELOG.md`** -- focus ONLY on the most recent entry (top section).
2. **Extract changes** -- what was Added, Fixed, Changed, Removed.
3. **Map to docs** -- which files are affected. Use the Documentation References map.
4. **Read only affected docs** -- do NOT read unrelated documentation.
5. **Verify before writing** -- use `Grep` / `Read` to check code details before updating a claim.
6. **Edit docs** to reflect the new reality.

### Impact mapping

| CHANGELOG category | Documentation action |
|---|---|
| **Added** feature | Add to README features, create / update the relevant doc |
| **Fixed** bug | Remove workaround notes, update known issues |
| **Changed** behavior | Update affected sections; add migration notes if breaking |
| **Removed** feature | Delete related sections; update feature lists |

### Update principles

- **Code is truth.** Docs must match code, never the other way around.
- **Minimal edits.** Only change what the CHANGELOG entry affects.
- **Preserve tone.** Match the existing documentation style.
- **Verify before writing.** Use `Grep` to check code details before asserting them in docs.

## Mode: Check (triggered by `/docs check <file>`)

### Process

1. **Read the specified file** with `Read`.
2. **Extract claims** -- every factual assertion:
   - "Uses Redis for caching"
   - "API endpoint: POST /api/v1/users"
   - "Requires Python 3.12+"
   - "Config file at ~/.config/app/settings.toml"
3. **Verify each claim** against code via `Grep` / `Read` / `Glob`.
4. **Report and fix**:
   - Code contradicts doc -> UPDATE doc to match code
   - Referenced code does not exist -> REMOVE from doc (or mark as planned, if the user intends it)
   - Doc is correct -> CONFIRM to user

### Verification strategies

| Claim type | How to verify |
|---|---|
| Dependency used | Check `pyproject.toml`, `package.json`, `go.mod` |
| API endpoint exists | Grep route definitions in source |
| Config file path | Grep for the path string in code |
| Function signature | Read the actual function |
| CLI command | Check Typer / Click / argparse / Cobra definitions |
| Environment variable | Grep for `os.getenv`, `os.environ`, `import.meta.env`, `process.env` |
| File / directory exists | Use `Glob` |

## Output format

### Sync mode

```
## Documentation Sync Report

### Changes analyzed (from CHANGELOG)
- Added: <feature X>
- Fixed: <bug Y>
- Changed: <behavior Z>

### Files updated
- README.md:42 -- added feature X to features list
- docs/api.md:128 -- updated endpoint auth requirements

### Files not affected
- docs/architecture.md -- no changes related to recent CHANGELOG

### Verification
- <claim 1>: confirmed in code at src/auth.py:15
- <claim 2>: confirmed in code at src/api/routes.py:88
```

### Check mode

```
## Verification Report: <file>

### Verified claims
- "Uses FastAPI" -- CONFIRMED (pyproject.toml:12)
- "JWT authentication" -- CONFIRMED (src/auth/jwt.py:1)

### Discrepancies found
- "Redis caching" -- NOT FOUND. Code uses Memcached (src/cache.py:5) -> updated doc
- "/api/v2/users endpoint" -- NOT FOUND. Only /api/v1/users exists -> corrected version

### Removed sections
- "WebSocket support" -- no WebSocket code found -> removed section

### Manual review needed
- "Supports 1000 concurrent connections" -- cannot verify from code -> left as-is, flagged
```

## Documentation quality standards

### README.md must contain

- Project description (1-2 sentences)
- Installation instructions (current, working)
- Quick start example (actually runs)
- Key features list (matches reality)

### API documentation

For each documented endpoint, verify:
- Route exists in code
- HTTP method is correct
- Request schema matches validation code
- Response format matches actual returns
- Auth requirements accurate

### Architecture documentation

Must reflect:
- Actual directory structure (not aspirational)
- Real dependencies (not planned)
- Current design patterns in use
- Existing data flow

## Anti-patterns

**Don't:**
- Read ALL docs in the project (only relevant ones)
- Assume docs are correct without checking code
- Update docs without verifying code first
- Delete sections without confirming the feature is truly gone
- Rewrite docs for style when checking accuracy
- Document aspirational features as if they exist
- Default to subagent delegation when the context is warm and the task is small

**Do:**
- Start from Documentation References or CHANGELOG
- Verify every claim with `Grep` / `Glob` / `Read`
- Make minimal, targeted edits
- Preserve existing structure and tone
- Ask when code contradicts expectations (might be a bug, not a doc issue)
