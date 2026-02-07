---
name: commit-standards
description: Git commit message standards following Conventional Commits with practical guidelines for clean history
user-invocable: false
---

## What I do

Provide standardized git commit message guidelines following Conventional Commits.
Ensure clean, meaningful commit history.

## When to use me

- Creating commit messages
- Reviewing commit history quality
- Preparing changelogs from commits

## Commit Message Format

### Structure

```
<type>(<scope>): <subject>

<body>

<footer>
```

- **type**: Required
- **scope**: Optional (module/area affected)
- **subject**: Required (imperative mood, max 50 chars)
- **body**: Optional (explain WHY, not HOW, wrap at 72 chars)
- **footer**: Optional (breaking changes, issue refs)

### Types

| Type | Use When |
|------|----------|
| `feat` | New feature for the user |
| `fix` | Bug fix |
| `docs` | Documentation only changes |
| `style` | Formatting, missing semicolons (not CSS) |
| `refactor` | Code change that neither fixes nor adds |
| `perf` | Performance improvement |
| `test` | Adding or correcting tests |
| `chore` | Build process, auxiliary tools, configs |
| `ci` | CI/CD configuration |
| `revert` | Reverting a previous commit |

### Subject Rules

- Imperative mood: "add" not "added" or "adds"
- Lowercase first letter
- No period at the end
- Max 50 characters (including type and scope)
- Be specific: "add JWT validation" not "update auth"

### Good Examples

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

### Bad Examples

```
feat(auth): Implemented JWT tokens.
  -> Capitalized, past tense, period

fix: fixed bug
  -> Too vague, past tense

feat: add new feature for authentication and authorization
  -> Too long, redundant "new feature"

update stuff
  -> No type, vague description

WIP
  -> Not a valid commit message
```

### Body Guidelines

Include a body when:
- Change is non-trivial
- Motivation isn't obvious from the subject
- Multiple files affected for a single logical change
- Breaking changes need explanation

Body explains **what** and **why**, never **how** (the diff shows how).

### Footer

**Breaking changes:**
```
feat(api): change user response format

BREAKING CHANGE: /api/users returns { users: [...] } instead of [...]
```

**Issue references:**
```
fix(ui): resolve mobile rendering glitch

Fixes #123
Closes #456
```

## Commit Hygiene

### Before Committing

- Remove debug/print statements
- Remove commented-out code
- Remove unused imports
- Check staged files (`git diff --cached`)

### Never Commit

- Secrets, API keys, tokens
- `.env` files (use `.env.example`)
- `node_modules/`, `__pycache__/`, `.venv/`
- Build artifacts (unless intentional)
- Personal IDE configs

### Atomic Commits

Each commit should:
- Do ONE logical thing
- Be independently revertible
- Be complete (not half a feature)

**Good:**
```
feat(auth): add JWT token generation
feat(auth): add JWT validation middleware
feat(api): protect user endpoints with auth
```

**Bad:**
```
feat: add authentication (token gen + validation + API changes + docs)
```

## Changelog Integration

Commits map to CHANGELOG categories:
- `feat` -> **Added**
- `fix` -> **Fixed**
- `refactor`, `perf` -> **Changed**
- Removed features -> **Removed**

Good commit subjects translate directly to changelog entries:
```
feat(auth): implement OAuth2 integration
-> CHANGELOG: Added OAuth2 authentication support

fix(api): resolve rate limiting bypass
-> CHANGELOG: Fixed rate limiting vulnerability
```

## Scope Conventions

### Python Projects
Common scopes: `core`, `api`, `cli`, `config`, `db`, `utils`, `models`

### Go Projects
Common scopes: `cmd`, `pkg`, `internal`, `api`, `config`

### Frontend Projects
Common scopes: `components`, `views`, `store`, `router`, `api`, `utils`
