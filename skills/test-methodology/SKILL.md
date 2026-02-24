---
name: test-methodology
description: Methodology for writing tests that challenge code rather than confirm it. Focuses on adversarial thinking, production scenarios, and critical path coverage.
user-invocable: false
---

## What I do

Guide the creation of tests that expose real weaknesses in the code, not just confirm current behavior. Tests should represent what the code MUST handle in production.

## Core Philosophy

### Tests must not bend to the code

When a test fails, the first question is: **is the code wrong, or is the test wrong?**

- Read the code AFTER defining what the expected behavior should be
- If a test fails and you instinctively want to change the assertion: STOP
- Investigate whether the code has a bug before adjusting the test
- Document your verdict: "test was wrong because X" or "code has a weakness: Y"

### Think like a hostile user, not the author

The author knows the happy path. Tests must cover what the author didn't think about:

- What inputs will production actually send? (messy data, edge cases, format variations)
- What happens when external dependencies misbehave? (timeouts, malformed responses, partial data)
- What assumptions does the code make that aren't enforced?

### Quality over quantity

One test that catches a real bug is worth more than twenty that confirm obvious behavior.

## Test Selection: What to Test

### Priority 1: Pure logic with complexity (HIGH value, LOW effort)

Functions that transform data, parse input, validate schemas, or implement business rules. No mocking needed, fast execution, high bug density.

Examples: JSON parsers, data validators, normalization functions, state machines, formatters.

### Priority 2: Database operations with business rules (MEDIUM value, MEDIUM effort)

CRUD operations that enforce constraints, state transitions, deduplication, or cascading effects. Use in-memory/temp database -- no mocking.

Examples: Status transitions, unique constraints, cascading deletes, query filters.

### Priority 3: Integration points at boundaries (MEDIUM value, HIGHER effort)

Where your code meets external systems. Only test if the boundary logic is non-trivial.

Examples: API response parsing, config validation, serialization/deserialization.

### What NOT to test

- **Simple orchestrators**: Functions that just call other functions in sequence. Test the parts, not the glue.
- **Thin wrappers**: Code that delegates to a library with no added logic.
- **CLI commands**: Unless they have complex argument parsing logic. The underlying service layer is what matters.
- **Anything requiring heavy mocking**: If you need more than 2 mocks, you're testing glue code, not logic.

## Test Design Process

### Step 1: Define expected behavior BEFORE reading the code

For each function/class to test, write down:
- What is this supposed to do? (from docs, docstrings, commit messages, usage context)
- What inputs will it receive in production?
- What edge cases exist in the real world?

### Step 2: Write the "adversarial" test cases first

Before writing any happy-path tests, list scenarios that could break the code:

| Category | Question to Ask |
|----------|----------------|
| **Malformed input** | What if the input is almost-correct but not quite? |
| **Boundary values** | What about empty strings, zero, None, max int? |
| **Production reality** | What data will real external systems actually send? |
| **Implicit contracts** | What does the code assume that isn't checked? |
| **Concurrency** | Is shared state accessed from multiple threads? |
| **Error propagation** | Does a failure in step 3 leave step 1-2 in a dirty state? |

### Step 3: Write happy-path tests

Now add the straightforward cases that confirm the basic contract works.

### Step 4: Run tests and analyze failures

For each failure:

```
1. Is the TEST wrong?
   -> Fix the test, document why (e.g., "misunderstood the normalization rules")

2. Is the CODE wrong?
   -> Flag the weakness, propose a fix
   -> Keep the test as-is (it correctly catches the bug)

3. Is the behavior UNDEFINED?
   -> This is a design decision. Flag it for the user.
   -> Write the test for the behavior you think is correct
```

## Test Structure Conventions

### File naming

- Test file mirrors source: `src/pkg/module.py` -> `tests/test_module.py`
- Exception: if testing a specific function with many cases, name after the function: `tests/test_parse_json.py`

### Class organization

Group tests by function/method under test:

```python
class TestFunctionName:
    def test_happy_path(self) -> None: ...
    def test_edge_case_x(self) -> None: ...
    def test_error_condition_y(self) -> None: ...
```

### Test naming

Names should describe the scenario, not the assertion:

```python
# Good: describes the scenario
def test_trailing_comma_in_json_object(self) -> None: ...
def test_nonexistent_document_returns_none(self) -> None: ...

# Bad: describes the assertion
def test_returns_true(self) -> None: ...
def test_raises_error(self) -> None: ...
```

### Assertions

- One logical assertion per test (multiple `assert` is fine if they verify the same thing)
- Use `pytest.raises(ExceptionType, match="pattern")` for error cases
- Prefer exact values over `is not None` when possible

### Fixtures and helpers

- Use existing `conftest.py` fixtures
- Helper functions for repetitive setup: `_make_doc()`, `_minimal_extraction()`
- Prefix helpers with `_` to signal they're not tests

## Anti-Patterns

**Don't:**
- Write a test, see it fail, immediately change the assertion to match the code
- Test only happy paths
- Add mocks for everything (if you need 3+ mocks, reconsider what you're testing)
- Write tests that pass by coincidence (e.g., checking `len(result) > 0` when you know the exact count)
- Create test data that's too perfect (real data is messy)
- Test implementation details (private method internals, call counts, exact log messages)

**Do:**
- Think about production inputs before writing tests
- Let failing tests teach you about the code
- Test the public contract, not internal wiring
- Use realistic data that mirrors what the system actually processes
- Keep tests independent (no shared state between tests)
