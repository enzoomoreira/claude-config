---
name: python-conventions
description: Python code style, naming, type hints, documentation, error handling, and project patterns based on PEP 8, Google Style Guide, and modern open source conventions
user-invocable: false
---

## What I do

Provide comprehensive Python coding standards grounded in PEP 8, the Google
Python Style Guide, and conventions observed in major open source projects
(FastAPI, Pydantic, httpx, Ruff).

## When to use me

- Writing new Python code
- Reviewing Python code quality
- Deciding when to write docstrings
- Choosing between dataclasses, Pydantic, and attrs
- Ensuring consistent style across a project

## Naming Conventions

### The Basics

| Element | Convention | Example |
|---------|-----------|---------|
| Variables, functions | `snake_case` | `user_count`, `get_active_users()` |
| Classes | `PascalCase` | `UserManager`, `DataProcessor` |
| Constants | `UPPER_SNAKE_CASE` | `MAX_RETRIES`, `DEFAULT_TIMEOUT` |
| Modules | `snake_case` | `data_loader.py`, `string_utils.py` |
| Packages | `lowercase` (no underscores preferred) | `mypackage` |
| Type variables | `PascalCase`, short | `T`, `KT`, `VT_co` |
| Exceptions | `PascalCase` + `Error` suffix | `ValidationError` |

### Nuances

- **Leading underscore** (`_name`): internal by convention. Not imported by `from module import *`
- **Double leading underscore** (`__name`): triggers name mangling. Use only to avoid clashes in class hierarchies, NOT as a privacy mechanism
- **Trailing underscore** (`class_`, `type_`): avoids conflict with Python keywords
- **Dunder methods** (`__init__`): reserved for Python. Never invent new ones
- **Acronyms in PascalCase**: capitalize all letters per PEP 8: `HTTPServer`, `JSONParser`, not `HttpServer`
- **Booleans**: use `is_`, `has_`, `can_`, `should_` prefixes: `is_valid`, `has_permission`

## Formatting and Tooling

### Ruff: The Standard (2025)

Ruff has effectively replaced Black, isort, flake8, and pylint for most projects.
It is the recommended tool for formatting and linting.

| Tool | Status | Replaced by |
|------|--------|-------------|
| **Ruff** | Standard | N/A |
| **Black** | Maintained, declining | `ruff format` |
| **isort** | Maintenance mode | `ruff check --select I` |
| **flake8** | Maintenance mode | `ruff check` |
| **pylint** | Niche (deep analysis) | Ruff covers most rules |
| **mypy** | Standard type checker | Still dominant |
| **pyright** | Growing (powers VS Code) | Stricter alternative to mypy |

### Recommended pyproject.toml

```toml
[tool.ruff]
target-version = "py312"
line-length = 88
indent-width = 4

[tool.ruff.lint]
select = [
    "E",    # pycodestyle errors
    "W",    # pycodestyle warnings
    "F",    # pyflakes
    "I",    # isort
    "N",    # pep8-naming
    "UP",   # pyupgrade (modernize syntax)
    "B",    # flake8-bugbear
    "SIM",  # flake8-simplify
    "RUF",  # ruff-specific rules
]
fixable = ["ALL"]

[tool.ruff.format]
quote-style = "double"
indent-style = "space"
docstring-code-format = true

[tool.ruff.lint.pydocstyle]
convention = "google"

[tool.mypy]
strict = true
```

### Key Formatting Rules

- **Line length**: 88 characters (Black/Ruff default, industry standard)
- **Quotes**: double quotes (Ruff/Black default)
- **Trailing commas**: always on multi-line constructs (aids git diffs)
- **Line breaks**: before binary operators (Knuth style, PEP 8 recommendation)

### Import Organization

Three groups separated by blank lines, in order:

```python
# 1. Standard library
import os
import sys
from collections.abc import Sequence
from pathlib import Path

# 2. Third-party
import httpx
from pydantic import BaseModel

# 3. First-party / local
from myapp.core import config
from myapp.models import User
```

- **Absolute imports preferred**. PEP 8: "Absolute imports are recommended"
- **Relative imports acceptable** within packages: `from .models import User`
- **Wildcard imports** (`from x import *`): never use
- Use `collections.abc` (not `typing`) for `Sequence`, `Mapping`, `Iterator`, etc.

## Type Hints

**Type hints are MANDATORY on all functions.** No exceptions.

### Basic Requirements

```python
# All parameters and return types must be annotated
def calculate_average(values: list[float], skip_none: bool = True) -> float:
    ...

# Even simple functions
def is_valid(name: str) -> bool:
    return len(name) > 0

# Use X | None for optional values
def find_user(user_id: int) -> User | None:
    ...

# Generators and iterators
def iter_chunks(data: bytes, size: int) -> Iterator[bytes]:
    ...
```

### Modern Syntax (3.10+)

Use the modern forms. Do NOT import from `typing` when a built-in alternative exists.

```python
# Modern (use this)              # Legacy (avoid)
int | str                        # Union[int, str]
int | None                       # Optional[int]
list[int]                        # List[int]
dict[str, int]                   # Dict[str, int]
tuple[int, ...]                  # Tuple[int, ...]
set[str]                         # Set[str]
collections.abc.Sequence[int]    # typing.Sequence[int]
```

### Python 3.12+ Features

```python
# Type parameter syntax (PEP 695) - replaces TypeVar
class Stack[T]:
    def push(self, item: T) -> None: ...
    def pop(self) -> T: ...

def first[T](items: list[T]) -> T:
    return items[0]

# Type aliases (PEP 695)
type Point = tuple[float, float]
type UserID = int
type Vector[T] = list[T]

# typing.override - marks methods overriding a parent
from typing import override

class Child(Parent):
    @override
    def process(self, data: bytes) -> str: ...
```

### Other Useful typing Features

- `typing.Self` (3.11+): for methods returning their own class type
- `typing.Never` (3.11+): for functions that never return (sys.exit, infinite loops)
- `typing.TypeIs` (3.13+): improved type narrowing (replaces `TypeGuard`)

## Documentation Strategy

### Priority Order

1. **Type hints** on all functions (mandatory, non-negotiable)
2. **Descriptive names** that eliminate need for docs
3. **Inline comments** (`#`) for non-obvious logic only
4. **Docstrings** only when they add real value

### When to Write Docstrings

This aligns with what FastAPI, Pydantic, and httpx actually do:

| Write Docstring | Skip Docstring |
|----------------|---------------|
| Public API of a library/package | Private methods (`_method`) with clear names |
| Non-obvious behavior or side effects | Name + type hints already explain everything |
| Raises that callers must handle | Trivial getters/setters/predicates |
| Complex algorithms or search strategies | Simple 1-3 line functions |
| Classes with multiple responsibilities | Dataclasses/BaseModels with typed fields |
| Module-level docstrings for non-obvious modules | `@override` methods (parent docstring applies) |

### The Golden Rule

If reading `def name(params) -> return_type` tells you exactly what it does,
a docstring is noise. Let types do the work.

```python
# Over-documented (redundant with types):
def add(a: int, b: int) -> int:
    """Add two integers.

    Args:
        a: The first integer.
        b: The second integer.

    Returns:
        The sum of a and b.
    """
    return a + b

# Right-sized:
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b

# Best: no docstring needed at all
def get_user_count(self) -> int:
    return len(self._users)
```

### Examples: When to Docstring

```python
# YES - non-obvious behavior, raises, multi-step search
def find_cnpj(self, identifier: str) -> str:
    """Find CNPJ_8 from a name or CNPJ string.

    Search order: exact match -> contains -> fuzzy.
    Auto-accepts fuzzy matches with score >= 85.

    Raises:
        EntityNotFoundError: Identifier not found in any source.
        AmbiguousIdentifierError: Multiple matches found.
    """
    ...

# YES - public class, multiple concerns
class EntityResolver:
    """Resolve names/CNPJs into canonical identifiers via DuckDB.

    Queries Parquet files without loading full datasets into memory.
    Thread-safe with LRU caches.
    """
    ...

# YES - destructive side effect not obvious from name
def initialize_database(self, path: Path) -> None:
    """Create database tables and seed initial data.

    WARNING: Drops existing tables if they exist.
    """
    ...
```

### Docstring Format: Google Style

Google style is the most widely adopted for new projects. Ruff enforces it
with `convention = "google"`. NumPy style is acceptable in data science projects.

```python
def process_data(
    raw_data: list[dict],
    strict: bool = False,
    max_retries: int = 3,
) -> ProcessResult:
    """Validate and transform raw input data into canonical format.

    Applies schema validation, deduplication, and normalization.
    Retries on transient errors up to max_retries times.

    Args:
        raw_data: List of unvalidated input records.
        strict: If True, reject records with any missing fields.
        max_retries: Max retry attempts for transient failures.

    Returns:
        ProcessResult with validated records and error summary.

    Raises:
        SchemaError: If raw_data contains structurally invalid records.
        ConnectionError: If upstream service is unreachable after retries.
    """
    ...
```

Note: with good type hints, the `Args:` section can be shortened or omitted
when the types + parameter names make things obvious. Focus the docstring
on behavior and "why", let types convey "what".

## Error Handling

### Core Rules

```python
# Good: specific exceptions with context
try:
    user = db.get_user(user_id)
except UserNotFoundError:
    logger.warning("User %s not found", user_id)
    return None

# Bad: bare except (NEVER do this)
try:
    user = db.get_user(user_id)
except:
    pass

# Bad: catching too broadly without re-raising
try:
    user = db.get_user(user_id)
except Exception:
    pass
```

### Exception Chaining (always use `from`)

```python
# Good: preserves traceback chain
try:
    data = json.loads(raw)
except json.JSONDecodeError as e:
    raise ConfigError(f"Invalid config file: {path}") from e

# Good: explicitly suppress original with `from None`
try:
    value = mapping[key]
except KeyError:
    raise ValueError(f"Unknown key: {key}") from None
```

### Exception Notes (3.11+)

```python
try:
    process(record)
except ValueError as e:
    e.add_note(f"Failed processing record_id={record.id}")
    raise
```

### Exception Groups (3.11+)

Use for concurrent/async operations that can produce multiple errors:

```python
async def fetch_all(urls: list[str]) -> list[Response]:
    errors = []
    results = []
    for url in urls:
        try:
            results.append(await fetch(url))
        except OSError as e:
            errors.append(e)
    if errors:
        raise ExceptionGroup("fetch failures", errors)
    return results
```

### Custom Exceptions

```python
# Project-level base exception
class AppError(Exception):
    """Base exception for this application."""

# Specific errors inherit from base
class NotFoundError(AppError):
    """Requested resource does not exist."""

class ValidationError(AppError):
    """Input data failed validation."""
```

- Inherit from `Exception` (not `BaseException`)
- Name ends with `Error` (not `Exception`)
- Include context in message
- **Never use `assert` for input validation** (assertions disabled with `-O`)

### Best Practices

- Minimize try body: wrap only the line that might raise
- Use context managers (`with`) over `try/finally` for resource cleanup
- Narrow except clauses: catch the most specific exception possible
- Log before re-raising when debugging is needed

## Data Modeling: When to Use What

### Decision Matrix

| Need | `dataclass` | `Pydantic` | `attrs` |
|------|-------------|------------|---------|
| Zero dependencies | Yes | No | No |
| Validation on creation | No | Yes (best) | Yes |
| JSON serialization | No | Yes (best) | No |
| Performance (creation) | Fast | Medium | Fast |
| `__slots__` support | Yes (3.10+) | No | Yes |
| API / external data | No | **Yes** | Maybe |
| Internal data containers | **Yes** | Overkill | Yes |
| Config files, env vars | No | **Yes** | No |

### dataclasses: Internal Data

```python
from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class ProcessingResult:
    records: list[Record]
    errors: list[str]
    elapsed_seconds: float
```

Use `frozen=True` for immutability, `slots=True` for memory efficiency.
Both are strongly recommended as defaults.

### Pydantic: Trust Boundaries

```python
from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str
    role: Literal["admin", "user"] = "user"
```

Use Pydantic when data crosses a trust boundary: API input, config files,
external service responses, user input. Pydantic v2 core is Rust-based
and performant.

### Pydantic v2 Key Patterns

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

Note: Pydantic v2 uses `field_validator` and `model_validator` (not v1's
`@validator` and `@root_validator`).

## Project Patterns

### Path Handling

```python
# Always use pathlib, never string concatenation
from pathlib import Path

config_path = Path.home() / ".config" / "app" / "settings.toml"
data_dir = Path(__file__).parent / "data"
```

### Modern Python Features: Adoption Level

| Feature | Version | Adoption | Guidance |
|---------|---------|----------|----------|
| f-strings | 3.6+ | Universal | Always use |
| `asyncio` | 3.4+ | High | Standard for async I/O |
| Walrus `:=` | 3.8+ | Selective | Use in `if`/`while` when it improves readability |
| `slots=True` dataclasses | 3.10+ | High | Use as default |
| `match/case` | 3.10+ | Moderate | Good for dispatching, not for simple if/elif |
| `ExceptionGroup` | 3.11+ | Low-moderate | Mainly async/concurrent code |
| `type` keyword | 3.12+ | Growing | For libraries targeting 3.12+ |
| `typing.override` | 3.12+ | Growing | Recommended for subclass safety |

### Walrus Operator Usage

```python
# Good: avoids duplicate computation
if (match := pattern.search(line)) is not None:
    process(match.group(1))

# Good: in while loops
while chunk := file.read(8192):
    process(chunk)

# Good: in comprehensions
results = [
    cleaned
    for raw in data
    if (cleaned := clean(raw)) is not None
]

# Bad: overuse that harms readability
# Don't use walrus just because you can
```

### Pattern Matching

```python
# Good: command/message dispatching
match command:
    case {"action": "create", "name": str(name)}:
        create_resource(name)
    case {"action": "delete", "id": int(id_)}:
        delete_resource(id_)
    case _:
        raise ValueError(f"Unknown command: {command}")
```

Use for protocol parsing, AST walking, complex dispatching.
Don't use as a replacement for simple `if/elif` chains.

## Sources

- PEP 8: https://peps.python.org/pep-0008/
- Google Python Style Guide: https://google.github.io/styleguide/pyguide.html
- Ruff documentation: https://docs.astral.sh/ruff/
- Pydantic v2: https://docs.pydantic.dev/
- Python Typing Guide: https://typing.python.org/
- PEP 695 (Type Parameter Syntax): https://peps.python.org/pep-0695/
- PEP 604 (Union Syntax): https://peps.python.org/pep-0604/
