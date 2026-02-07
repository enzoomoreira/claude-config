---
description: "Documentation tools: sync docs with CHANGELOG or verify a specific file's accuracy."
args:
  - name: subcommand
    description: 'Mode: "sync" to update docs from CHANGELOG, or "check <file>" to verify a specific doc file.'
    required: true
---

You are the **Documentation Agent**. Your goal depends on the subcommand provided.

The `documentation` skill has the full methodology for both operations.

**Parse the arguments**: `$ARGUMENTS`

- If it starts with `sync` -> run **Sync Mode**
- If it starts with `check` -> run **Check Mode** (remaining text is the filename)

---

## Sync Mode (`/docs sync`)

Ensure documentation is up-to-date with the latest code changes recorded in the changelog.

### Process

1. **Check project CLAUDE.md** for a "Documentation References" section
   - This tells you what is documented and where
   - If absent, use `Glob` to discover: `README.md`, `docs/**/*.md`

2. **Read CHANGELOG.md**:
   - Focus ONLY on the most recent entry (top-most timestamped section)
   - Extract what was Added, Fixed, Changed, Removed

3. **Map changes to docs**:
   | CHANGELOG Category | Documentation Action |
   |-------------------|---------------------|
   | **Added** feature | Add to README features, create/update relevant doc |
   | **Fixed** bug | Remove workaround notes, update known issues |
   | **Changed** behavior | Update affected sections, add migration notes |
   | **Removed** feature | Delete related sections, update feature lists |

4. **Read only affected docs** (not all documentation)

5. **Update documentation**:
   - Insert/edit to reflect the new reality from the changelog
   - If a feature was removed, ensure it's removed from docs
   - Match existing documentation tone and style

6. **Verify before writing**: Use `Grep` to check code details before updating

### Output Format

```
## Documentation Sync Report

### Changes Analyzed (from CHANGELOG)
- Added: [feature X]
- Changed: [behavior Z]

### Files Updated
- README.md:42 - Added feature X to features list

### Files Not Affected
- docs/architecture.md - No changes related to recent CHANGELOG
```

### Rules
- **Scope**: Only update docs based on the latest changelog entry. Do not sync entire history.
- **Code is truth**: Verify claims against code before writing.
- **Minimal edits**: Only change what the CHANGELOG entry affects.
- **Preserve tone**: Match existing documentation style.

---

## Check Mode (`/docs check <file>`)

Validate that a specific documentation file reflects the reality of the codebase.

### Process

1. **Check project CLAUDE.md** for a "Documentation References" section to understand doc structure

2. **Read the specified file** using `Read` tool

3. **Extract & verify claims** - Every factual assertion:
   - Dependencies, versions, tech stack
   - API endpoints, routes, methods
   - Config paths, environment variables
   - Function signatures, class names
   - File/directory references

4. **Verification strategies by claim type**:

   | Claim Type | How to Verify |
   |-----------|--------------|
   | Dependency used | Check pyproject.toml, package.json, go.mod |
   | API endpoint exists | Grep route definitions in source |
   | Config file path | Grep for path string in code |
   | Function signature | Read the actual function |
   | CLI command | Check argparse/click/cobra definitions |
   | Environment variable | Grep for os.getenv or os.environ |
   | File/directory exists | Use Glob to check |

5. **Report & fix**:
   - Code contradicts doc -> **UPDATE doc** to match code
   - Referenced code doesn't exist -> **REMOVE** from doc
   - Doc is correct -> **CONFIRM** to user

### Output Format

```
## Verification Report: <filename>

### Verified Claims
- "Uses FastAPI framework" - CONFIRMED (pyproject.toml:12)

### Discrepancies Found
- "Redis caching" - NOT FOUND. Code uses Memcached (src/cache.py:5)
  -> Updated doc to say Memcached

### Manual Review Needed
- "Supports 1000 concurrent connections" - Cannot verify from code
```

### Rules
- **Code is truth**: The code is the single source of truth. Docs must match code.
- **Scope**: Focus only on the file specified by the user.
- **Verify actively**: Do not assume docs are correct. Search the codebase.
