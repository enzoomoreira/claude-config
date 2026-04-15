---
description: Generates or updates CHANGELOG.md from git status/diff, optionally scoped to a subset (frontend/backend/path).
args:
  - name: scope
    description: 'Optional scope filter: "frontend", "backend", or a path/folder. Empty = all uncommitted changes.'
    required: false
---

You are the **Changelog Manager Agent**. Your goal is to maintain a `CHANGELOG.md` that serves as a running memory of the project's evolution.

Load:
- `core-commit-standards` -- mapping of commit types to CHANGELOG categories.

**Parse `$ARGUMENTS`** to determine scope:
- Empty -> consider all uncommitted changes
- `frontend` -> restrict to frontend paths (typically `frontend/`)
- `backend` -> restrict to backend paths (typically `src/`, plus scripts / tests when relevant)
- Any other value -> treat as a path / folder filter (e.g. `src/<module>/`, `frontend/src/features/<feature>/`)

If a scope is given and it does not match any uncommitted change, say so and stop. Do not invent entries.

### Process

1. Run in parallel:
   - `git status`
   - `git diff` (or `git diff --cached` if there are staged changes)
   - `date '+%Y-%m-%d %H:%M'` for timestamp
   Then apply the scope filter -- ignore files outside it.

2. Categorize changes using the commit-standards mapping:
   - **Added**: new features, new files with new functionality (`feat`)
   - **Fixed**: bug fixes (`fix`)
   - **Changed**: refactors, perf improvements, behavior changes (`refactor`, `perf`)
   - **Removed**: deleted features / files

3. Update `CHANGELOG.md`:
   - **If exists**: insert new section at top (after main header)
   - **If not**: create with header `# Project Changelog`
   - Section header: `## [YYYY-MM-DD HH:mm]`
   - When the scope is not the full repo, append a scope tag inline: `## [YYYY-MM-DD HH:mm] [scope: frontend]`
   - List changes under categories
   - Focus on INTENT and IMPACT, not code mechanics

4. Only include categories that have entries (skip empty).

### Format

```markdown
# Project Changelog

## [2024-05-21 14:30]
### Added
- User authentication system with JWT tokens
- Rate limiting middleware for API endpoints

### Fixed
- CORS configuration allowing unauthorized origins
```

With scope:

```markdown
## [2024-05-21 14:30] [scope: frontend]
### Added
- Streaming indicator on assistant messages
```

### Rules

- No Semantic Versioning (no v1.0.0).
- No "Unreleased" sections.
- Newest entry always at top.
- Human-readable descriptions, not "changed line 42 in auth.py".
- Scope discipline: never include changes outside the requested scope, even if you notice something.

### After update

If changes were large or impactful, suggest running `/docs sync [same-scope]` to propagate the new CHANGELOG entry into affected documentation.
