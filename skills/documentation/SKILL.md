---
name: documentation
description: Synchronize and verify project documentation against code reality using CHANGELOG and codebase analysis
user-invocable: false
---

## What I do

Keep project documentation accurate by:
- Syncing docs with CHANGELOG entries
- Verifying documentation claims against actual code
- Updating outdated information
- Removing references to deleted features

## When to use me

- After significant code changes that affect documented features
- When syncing docs with recent CHANGELOG entries
- When verifying a specific doc file is still accurate
- When preparing releases

## Critical First Step

**Before doing anything**, check the project's CLAUDE.md for a "Documentation References" section:

```markdown
## Documentation References
- README.md: Installation, quickstart, features
- docs/api.md: API endpoint documentation
- docs/architecture.md: System architecture
```

This tells you WHAT is documented and WHERE. Do NOT read all docs blindly.

If no "Documentation References" section exists, use `Glob` to discover:
```
README.md
docs/**/*.md
CONTRIBUTING.md
```

## Mode: Sync (triggered by /docs-sync)

### Process

1. **Read CHANGELOG.md** - Focus ONLY on the most recent entry (top section)
2. **Extract changes** - What was Added, Fixed, Changed, Removed
3. **Map to docs** - Which documentation files are affected by these changes
4. **Read only affected docs** - Do NOT read unrelated documentation
5. **Update** - Edit docs to reflect the new reality

### Impact Mapping

| CHANGELOG Category | Documentation Action |
|-------------------|---------------------|
| **Added** feature | Add to README features, create/update relevant doc |
| **Fixed** bug | Remove workaround notes, update known issues |
| **Changed** behavior | Update affected sections, add migration notes if breaking |
| **Removed** feature | Delete related sections, update feature lists |

### Update Principles

- **Code is truth**: Docs must match code, never the other way around
- **Minimal edits**: Only change what the CHANGELOG entry affects
- **Preserve tone**: Match existing documentation style
- **Verify before writing**: Use `Grep` to check code details before updating docs

## Mode: Check (triggered by /docs-checker <file>)

### Process

1. **Read the specified file** using `Read` tool
2. **Extract claims** - Every factual assertion in the document:
   - "Uses Redis for caching"
   - "API endpoint: POST /api/v1/users"
   - "Requires Python 3.11+"
   - "Config file at ~/.config/app/settings.toml"

3. **Verify each claim** against code:
   ```
   Claim: "Uses Redis for caching"
   -> Grep "redis" in requirements/pyproject.toml
   -> Grep "redis" in source code imports
   -> Result: Found/Not found
   ```

4. **Report and fix**:
   - Code contradicts doc -> UPDATE doc to match code
   - Referenced code doesn't exist -> REMOVE from doc or mark as planned
   - Doc is correct -> Confirm to user

### Verification Strategies

| Claim Type | How to Verify |
|-----------|--------------|
| Dependency used | Check pyproject.toml, package.json, go.mod |
| API endpoint exists | Grep route definitions in source |
| Config file path | Grep for path string in code |
| Function signature | Read the actual function |
| CLI command | Check argparse/click/cobra definitions |
| Environment variable | Grep for os.getenv or os.environ |
| File/directory exists | Use Glob to check |

## Output Format

### For Sync mode

```
## Documentation Sync Report

### Changes Analyzed (from CHANGELOG)
- Added: [feature X]
- Fixed: [bug Y]
- Changed: [behavior Z]

### Files Updated
- README.md:42 - Added feature X to features list
- docs/api.md:128 - Updated endpoint auth requirements

### Files Not Affected
- docs/architecture.md - No changes related to recent CHANGELOG

### Verification
- [claim 1]: Confirmed in code at src/auth.py:15
- [claim 2]: Confirmed in code at src/api/routes.py:88
```

### For Check mode

```
## Verification Report: path/to/document.md

### Verified Claims
- "Uses FastAPI framework" - CONFIRMED (pyproject.toml:12)
- "JWT authentication" - CONFIRMED (src/auth/jwt.py:1)

### Discrepancies Found
- "Redis caching" - NOT FOUND. Code uses Memcached (src/cache.py:5)
  -> Updated doc to say Memcached
- "/api/v2/users endpoint" - NOT FOUND. Only /api/v1/users exists
  -> Corrected version in doc

### Removed Sections
- "WebSocket support" - No WebSocket code found in codebase
  -> Removed section from doc

### Manual Review Needed
- "Supports 1000 concurrent connections" - Cannot verify from code alone
  -> Left as-is, flagged for developer
```

## Documentation Quality Standards

### README.md

Must contain (verify these exist):
- Project description (1-2 sentences)
- Installation instructions (current and working)
- Quick start example (actually works)
- Key features list (matches reality)

### API Documentation

For each documented endpoint, verify:
- Route exists in code
- HTTP method is correct
- Request schema matches validation code
- Response format matches actual returns
- Auth requirements are accurate

### Architecture Documentation

Must reflect:
- Actual directory structure (not aspirational)
- Real dependencies (not planned ones)
- Current design patterns in use
- Existing data flow

## Anti-Patterns

**Don't:**
- Read ALL docs in the project (only relevant ones)
- Assume docs are correct without checking code
- Update docs without verifying the code first
- Delete sections without confirming feature is truly gone
- Rewrite docs for style when checking accuracy
- Document aspirational features as if they exist

**Do:**
- Start from Documentation References or CHANGELOG
- Verify every claim with Grep/Glob/Read
- Make minimal, targeted edits
- Preserve existing structure and tone
- Ask when code contradicts expectations (might be a bug, not a doc issue)
