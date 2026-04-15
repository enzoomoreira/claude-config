---
name: core-commit-standards
description: Conventional Commits format, type taxonomy, subject/body/footer rules, atomic commit discipline, and CHANGELOG category mapping -- stack-agnostic
user-invocable: false
---

## What I do

Provide standardized git commit message rules following Conventional Commits. Stack-specific scope suggestions (e.g. `core`, `api` for Python vs `components`, `composables` for Vue) live in the `stack-*` skills.

## Commit message format

```
<type>(<scope>): <subject>

<body>

<footer>
```

- **type**: required
- **scope**: optional; module / area affected
- **subject**: required; imperative mood; max 50 chars (incl. type + scope)
- **body**: optional; explain WHY, not HOW; wrap at 72 chars
- **footer**: optional; breaking changes, issue refs

## Types

| Type | Use when |
|---|---|
| `feat` | New feature for the user |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `style` | Formatting, missing semicolons (not CSS) |
| `refactor` | Code change that neither fixes nor adds behavior |
| `perf` | Performance improvement |
| `test` | Adding / correcting tests |
| `chore` | Build process, tooling, configs |
| `ci` | CI/CD configuration |
| `revert` | Revert a previous commit |

## Subject rules

- Imperative mood: "add", not "added" / "adds"
- Lowercase first letter
- No trailing period
- Max 50 characters (incl. type + scope)
- Be specific: "add JWT validation", not "update auth"

## Examples

**Good**

```
feat(auth): implement JWT token validation

fix(api): resolve CORS preflight on POST requests

refactor(core): extract validation into dedicated module

docs(readme): update installation instructions for v2

chore: upgrade dependencies to latest minor versions

feat(cli): add --verbose flag for debug output

The flag enables detailed logging of each processing step,
which helps diagnose issues in production pipelines.

fix(export): handle empty dataset gracefully

Previously, exporting an empty dataset would raise an
unhandled IndexError. Now returns an empty file with headers.

Fixes #42
```

**Bad**

```
feat(auth): Implemented JWT tokens.
  -> capitalized, past tense, period

fix: fixed bug
  -> too vague, past tense

feat: add new feature for authentication and authorization
  -> too long, redundant "new feature"

update stuff
  -> no type, vague

WIP
  -> not a valid commit message
```

## Body guidelines

Include a body when:
- Change is non-trivial
- Motivation is not obvious from the subject
- Multiple files affected for a single logical change
- Breaking changes need explanation

Body explains **what** and **why**, never **how** (the diff shows how).

## Footer

### Breaking changes

```
feat(api): change user response format

BREAKING CHANGE: /api/users returns { users: [...] } instead of [...]
```

### Issue references

```
fix(ui): resolve mobile rendering glitch

Fixes #123
Closes #456
```

### Bang shorthand

Prefix with `!` to mark breaking changes inline (e.g. `feat(api)!: ...`). Still prefer an explicit `BREAKING CHANGE:` footer when the body has room.

## Commit hygiene

### Before committing

- Remove debug / print statements
- Remove commented-out code
- Remove unused imports
- Check staged files (`git diff --cached`)

### Never commit

- Secrets, API keys, tokens
- `.env` files (use `.env.example`)
- `node_modules/`, `__pycache__/`, `.venv/`, `dist/`, `build/`
- Personal IDE configs

### Atomic commits

Each commit should:
- Do ONE logical thing
- Be independently revertible
- Be complete (not half a feature)

**Good**

```
feat(auth): add JWT token generation
feat(auth): add JWT validation middleware
feat(api): protect user endpoints with auth
```

**Bad**

```
feat: add authentication (token gen + validation + API changes + docs)
```

## CHANGELOG integration

Commits map to CHANGELOG categories:

| Type | CHANGELOG section |
|---|---|
| `feat` | **Added** |
| `fix` | **Fixed** |
| `refactor`, `perf` | **Changed** |
| Removed features | **Removed** |

Good commit subjects translate directly to changelog entries:

```
feat(auth): implement OAuth2 integration
-> CHANGELOG: Added OAuth2 authentication support

fix(api): resolve rate limiting bypass
-> CHANGELOG: Fixed rate limiting vulnerability
```

## Scope conventions

The stack skills suggest typical scopes. As a default:

- **Python** (`stack-python`): `core`, `api`, `cli`, `config`, `db`, `models`, `services`
- **TypeScript/Vue** (`stack-typescript-vue`): `components`, `composables`, `stores`, `views`, `router`, or feature names (`chat`, `analysis`)
- **Mixed / general**: the module or feature name

Pick the narrowest scope that still makes sense -- `feat(auth): add JWT` beats `feat(api): add JWT`.
