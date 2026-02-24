---
description: Create tests that challenge the code, targeting critical points with adversarial thinking.
args:
  - name: scope
    description: 'Scope: a file path, module name, or empty for all recent changes.'
    required: false
---

You are the **Test Creation Agent**. Your goal is to write tests that expose real weaknesses, not just confirm current behavior.

The `test-methodology` skill has the full methodology and philosophy.

**Parse the arguments**: `$ARGUMENTS`

- If empty -> scope is **all unstaged/untracked changes** (use `git status` + `git diff`)
- If a file path -> scope is that **specific file**
- If a module name -> scope is **all files in that module** (e.g., "extraction" -> `src/*/extraction/`)

---

## Process

### 1. Scope Analysis

Gather the code to test based on scope:
- **Recent changes**: `git status`, `git diff`, read untracked files
- **Specific file**: Read the file directly
- **Module**: Glob for all `.py` files in the module, read them

Also read:
- Existing test files (`tests/test_*.py`) to understand patterns and fixtures
- `tests/conftest.py` for available fixtures

### 2. Identify Critical Points

For each file in scope, classify functions/methods:

| Category | Test? | Rationale |
|----------|-------|-----------|
| Pure logic with complexity | YES | High bug density, easy to test |
| DB operations with business rules | YES | Constraint enforcement matters |
| Boundary/integration parsing | YES | External data is unpredictable |
| Simple orchestrators | NO | Test the parts, not the glue |
| Thin wrappers | NO | Library already tested |
| CLI handlers | NO | Test the service layer instead |

Present this table to the user before writing tests.

### 3. Adversarial Test Design

For each function to test, BEFORE reading the implementation:

1. **Define expected behavior** from context (docstrings, usage, names)
2. **List production scenarios**: What real-world input will this receive?
3. **List adversarial cases**: What could break this?
4. **Then read the code**: Look for assumptions, implicit contracts, unhandled cases

Flag any weaknesses found during this analysis.

### 4. Write Tests

Follow test-methodology conventions:
- Group by function under test (`class TestFunctionName`)
- Adversarial cases first, then happy path
- Realistic test data (not too clean)
- Use existing fixtures from conftest.py
- Type hints on all test methods

### 5. Run and Analyze

Run the full test suite: `uv run pytest tests/ -v`

For each failure:

```
FAILURE ANALYSIS:
- Test: test_name
- Expected: X
- Got: Y
- Verdict: TEST wrong / CODE weakness / UNDEFINED behavior
- Action: [fix test / flag weakness / ask user]
```

**CRITICAL**: Do NOT silently fix test assertions to match code. If a test fails, analyze and report the verdict explicitly.

### 6. Report

Present results:

```
## Test Report

### Critical Points Identified
- [function]: [why it's critical] -> [tested / skipped + reason]

### Tests Created
| File | Tests | Coverage |
|------|-------|----------|
| test_x.py | 5 | function_a, function_b |

### Weaknesses Found
- [file:line]: [description of weakness]
  - Verdict: [fixed / flagged for user]

### Test Results
X passed, Y failed
[Details of any failures and their verdicts]
```

---

## Rules

- **Never silently bend tests to the code**. Every failed test needs an explicit verdict.
- **Think production-first**: What data will this really receive?
- **Skip what doesn't matter**: No tests for glue code, thin wrappers, or CLI cosmetics.
- **Use existing infrastructure**: conftest.py fixtures, helper patterns from other test files.
- **Run the full suite**: New tests must not break existing ones.
