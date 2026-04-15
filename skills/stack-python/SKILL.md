---
name: stack-python
description: Python/uv stack conventions -- pytest runner, ruff/mypy tooling, type hints, naming, error handling, data modeling, plus pytest idioms and Python-specific audit hot-spots
user-invocable: false
---

## What I do

Provide Python-specific conventions and tooling for any command that detects Python files in scope. Pairs with `core-*` skills:
- `core-test-methodology` -> supplies test *methodology*; I supply pytest *idioms* and the runner.
- `core-code-audit` -> supplies audit *methodology*; I supply Python-specific *hot-spots* to watch.
- `core-commit-standards` -> supplies commit *format*; I supply Python-typical *scopes*.

Load me when the scope includes `*.py` files, `pyproject.toml`, or Python package directories.

## Stack detection signals

- `pyproject.toml` at repo root (or any ancestor of the scope)
- `*.py` files in the diff / scope
- `src/<pkg>/`, `tests/`, `scripts/` Python layout
- `uv.lock`, `uv`-managed project

## Tooling

### Runner and environment

- Package manager: **uv** (`uv run`, `uvx`). Never `pip`, `pip install`, `poetry`, `pipenv`.
- Run project code: `uv run python ...`, `uv run python -m <module>`, `uv run <entry-point>`.
- One-shot tools: `uvx ruff`, `uvx mypy`, `uvx pytest` if project pins deps.

### Tests

- Runner: `uv run pytest tests/ -v`
- File layout: tests under `tests/`, files named `test_*.py`, classes named `Test*`, functions named `test_*`.
- Shared fixtures live in `tests/conftest.py`. Always check it before inventing a fixture.
- Use `pytest.raises(ExceptionType, match="pattern")` for error assertions.
- Use `pytest.mark.asyncio` / `pytest-anyio` for async tests if the project has async I/O.
- Use `tmp_path` fixture for filesystem tests. Never hardcode `/tmp/...`.

### Lint / format / type check

- Formatter + linter: `uvx ruff format .` and `uvx ruff check .` (with `--fix` to auto-fix).
- Type checker: `uvx mypy src/` when the project has `[tool.mypy]` configured.
- Run targeted: `uvx ruff check <file>` to keep feedback tight.

### Dependency management (agent may NOT run)

These are user-only operations. Do NOT run:
- `uv add`, `uv remove`, `uv sync`, `uv lock`, `uv venv`
- `uv pip install`, `uv pip uninstall`
- Any edit to `[project].dependencies` in `pyproject.toml`

If a code change requires a new package: implement the code, then at the end of your reply add:
```
ACAO NECESSARIA: Instalar dependencia
Execute: uv add <nome-do-pacote>
```

### Files you must NOT create or edit

- `requirements.txt`, `setup.py`, `setup.cfg`
- `[project].dependencies` in `pyproject.toml`

Editable sections of `pyproject.toml`: `[build-system]`, `[tool.*]`, and `[project]` fields other than `dependencies` (i.e. name, version, description, readme, requires-python).

## Naming conventions

| Element | Convention | Example |
|---|---|---|
| Variables, functions | `snake_case` | `user_count`, `get_active_users()` |
| Classes | `PascalCase` | `UserManager`, `DataProcessor` |
| Constants | `UPPER_SNAKE_CASE` | `MAX_RETRIES`, `DEFAULT_TIMEOUT` |
| Modules | `snake_case` | `data_loader.py` |
| Packages | lowercase, no underscores preferred | `mypackage` |
| Exceptions | `PascalCase` + `Error` suffix | `ValidationError` |
| Booleans | `is_`, `has_`, `can_`, `should_` prefixes | `is_valid` |

Nuances:
- Leading `_name`: internal by convention. Not imported by `from m import *`.
- Double leading `__name`: triggers name mangling. Use only for clash-avoidance in class hierarchies, NOT as privacy.
- Trailing `class_`: avoids keyword conflict.
- Acronyms in PascalCase: capitalize all letters per PEP 8 (`HTTPServer`, `JSONParser`).

## Type hints -- MANDATORY on every function

No exceptions. All parameters AND return types annotated.

### Modern syntax (3.10+, prefer over `typing` legacy)

```python
# Modern (use)          # Legacy (avoid)
int | str               # Union[int, str]
int | None              # Optional[int]
list[int]               # List[int]
dict[str, int]          # Dict[str, int]
tuple[int, ...]         # Tuple[int, ...]
collections.abc.Sequence # typing.Sequence
```

### Python 3.12+ features worth using

- PEP 695 type params: `class Stack[T]:`, `def first[T](items: list[T]) -> T:`, `type UserID = int`.
- `typing.override` on methods that override a parent.
- `typing.Self` for fluent methods / class factories.
- `typing.Never` for functions that never return.

## Docstrings -- only when they add value

Type hints do the work of describing *what*. Docstrings exist for *why* and *non-obvious behavior*.

| Write docstring | Skip docstring |
|---|---|
| Public API of a library / package | Private `_method` with clear name |
| Non-obvious behavior or side effects | Types + name already explain it |
| `Raises` that callers must handle | Trivial getters / setters / predicates |
| Complex algorithms / search strategies | Simple 1-3 line function |
| Classes with multiple responsibilities | Dataclass / BaseModel with typed fields |

Format: Google style. Ruff enforces with `convention = "google"`.

```python
def resolve_user(self, identifier: str) -> User:
    """Resolve a user from an email, username, or ID.

    Search order: exact ID -> email -> username (case-insensitive).

    Raises:
        UserNotFoundError: Identifier does not match any user.
        AmbiguousIdentifierError: Multiple users match (e.g. duplicate email).
    """
```

The `Args:` section can be shortened or omitted when types + names make it obvious. Focus docstrings on behavior and *why*.

## Error handling

### Core rules

```python
# Specific exception with context
try:
    user = db.get_user(user_id)
except UserNotFoundError:
    logger.warning("User %s not found", user_id)
    return None

# NEVER: bare except or bare Exception without re-raise
try:
    ...
except:                # BAD
    pass
except Exception:      # BAD unless you re-raise / log + re-raise
    pass
```

### Exception chaining (always)

```python
# Preserve the traceback chain
try:
    data = json.loads(raw)
except json.JSONDecodeError as e:
    raise ConfigError(f"Invalid config file: {path}") from e

# Explicit suppression
try:
    value = mapping[key]
except KeyError:
    raise ValueError(f"Unknown key: {key}") from None
```

### Custom exceptions

- Inherit from `Exception`, never `BaseException`.
- Suffix `Error`, not `Exception`.
- Include context in the message.
- Create a project base class (`AppError`) and narrow children.

### NEVER use `assert` for input validation

Assertions are stripped with `python -O`. Use explicit `raise` for runtime checks.

## Data modeling

| Need | Use |
|---|---|
| Internal data container, no validation | `@dataclass(frozen=True, slots=True)` |
| External data / API / config | `pydantic.BaseModel` |
| Immutability + performance | `@dataclass(frozen=True, slots=True)` |

### Pydantic v2 patterns

```python
from pydantic import BaseModel, ConfigDict, field_validator, model_validator

class Config(BaseModel):
    model_config = ConfigDict(frozen=True, str_strip_whitespace=True)
    host: str
    port: int = Field(ge=1, le=65535)

    @field_validator("host")
    @classmethod
    def validate_host(cls, v: str) -> str:
        if not v.startswith("http"):
            raise ValueError("Host must start with http")
        return v
```

- Use `field_validator` / `model_validator` (NOT v1 `@validator` / `@root_validator`).
- Use Pydantic at trust boundaries (API input, config, external responses). Internal data -> dataclass.

## Async conventions

- Prefer `async def` throughout when any I/O is async. Do not mix sync and async freely -- pick one per layer.
- `asyncio.run(main())` ONCE per entry point. Multiple `asyncio.run` calls create distinct event loops; async resources (DB connection pools, HTTP clients, locks) bind to the loop that created them and break when touched from another. This bites hardest with `asyncpg` and similar pool-based drivers.
- Always `await` async calls -- `ruff` catches bare coroutines, but review with eyes.
- Cancel-safety: wrap cleanup in `try/finally` or `async with`, not bare `finally` in sync functions.

## Path handling

Always `pathlib.Path`, never string concat.

```python
from pathlib import Path
config_path = Path.home() / ".config" / "app" / "settings.toml"
data_dir = Path(__file__).parent / "data"
```

## Pytest idioms

```python
# File: tests/test_foo.py
import pytest
from pkg.module import process

class TestProcess:
    def test_happy_path(self) -> None:
        assert process([1, 2, 3]) == 6

    def test_empty_input_returns_zero(self) -> None:
        assert process([]) == 0

    def test_raises_on_non_numeric(self) -> None:
        with pytest.raises(TypeError, match="numeric"):
            process(["a"])

    @pytest.mark.parametrize("values,expected", [
        ([1], 1),
        ([1, 1], 2),
        ([-1, 1], 0),
    ])
    def test_parametrized(self, values: list[int], expected: int) -> None:
        assert process(values) == expected
```

### Fixtures

```python
# tests/conftest.py
import pytest

@pytest.fixture
def sample_user() -> User:
    return User(id=1, name="Test")
```

Use fixtures from `conftest.py` before inventing new ones. Fixtures cross file boundaries via pytest's scoping.

### Async tests

```python
@pytest.mark.asyncio
async def test_fetch_returns_data() -> None:
    result = await fetch("/api/x")
    assert result.status == 200
```

Requires `pytest-asyncio` or `anyio` in dev deps.

## Python-specific audit hot-spots

When auditing Python code, actively check these (via `core-code-audit`'s validation loop):

### Concurrency / async

- Multiple `asyncio.run()` calls in one entry point -> distinct event loops, resources bound to the first loop break on reuse (especially pool-based drivers like asyncpg).
- DB sessions shared across requests in a web app -> should be session-per-request with commit/rollback (applies to SQLAlchemy `AsyncSession`, Django ORM in async views, etc.).
- Un-`await`ed coroutines -> silent no-op.
- Blocking calls inside async context (`time.sleep`, sync `requests`, CPU-heavy loops) -> block the loop.
- `asyncio.gather(..., return_exceptions=True)` that silently swallows errors.

### Data modeling

- Pydantic v1 syntax (`@validator`, `@root_validator`, `Config` class) -> v2 uses `field_validator`, `model_validator`, `model_config`.
- `dataclass` mutated across threads without locks.
- `BaseModel` without `model_config = ConfigDict(frozen=True)` when immutability is intended.

### Trust boundaries

- JSON-parsing external responses without Pydantic -> typed but unvalidated.
- `settings.<field>` accessed but not declared in Pydantic `Settings` subclass.
- User-input paths passed to `Path(...)` without traversal guard.

### SQLAlchemy (if the project uses it) -- 2.0 style

- `query()` API (1.x) instead of `select()` (2.0).
- Sync `Session` in an async service.
- `session.commit()` inside a loop instead of one commit at the end.
- N+1 from lazy-loaded relationships without `selectinload` / `joinedload`.

### Error handling

- Bare `except:` or `except Exception` without re-raise.
- Exception chains without `from e`.
- `assert` used for runtime validation (stripped with `-O`).

### Modern Python

- `List`, `Dict`, `Optional`, `Union` from `typing` instead of built-in / `|`.
- Missing `from __future__ import annotations` if the project targets < 3.10 for runtime.
- `print()` in library code (should be `logger.debug`).

## Commit scope suggestions

Typical Python project scopes (pick what fits the project layout -- do not invent):
- Generic: `core`, `api`, `cli`, `config`, `db`, `models`, `services`, `utils`
- Infra / cross-cutting: `logging`, `deps`, `build`, `ci`
- Pipelines / data projects: stage names the project already uses (e.g. `ingest`, `transform`, `export`)

## Project structure typical

Common layout for a Python package (library / CLI / web app):

```
project/
├── src/
│   └── <package>/
│       ├── __init__.py       # public exports
│       ├── core/
│       └── <modules>/
├── tests/                    # pytest, test_*.py
│   └── conftest.py           # shared fixtures
├── scripts/                  # one-off automation, debug repros
├── docs/
├── pyproject.toml
└── README.md
```

Data / pipeline projects additionally tend to carry:

```
├── data/
│   ├── raw/                  # external inputs (gitignored)
│   ├── processed/            # intermediate artifacts (gitignored)
│   └── outputs/              # final outputs (gitignored)
├── temp/                     # scratch (gitignored)
```

Do not impose these folders on projects that do not need them.

## Sources

- PEP 8: https://peps.python.org/pep-0008/
- Google Python Style Guide: https://google.github.io/styleguide/pyguide.html
- Ruff: https://docs.astral.sh/ruff/
- Pydantic v2: https://docs.pydantic.dev/
- PEP 695 (type parameter syntax): https://peps.python.org/pep-0695/
- PEP 604 (union syntax): https://peps.python.org/pep-0604/
