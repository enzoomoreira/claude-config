---
name: core-test-methodology
description: Stack-agnostic testing methodology -- adversarial thinking, critical point selection, existing-suite triage, plan-before-write, failure verdicts
user-invocable: false
---

## What I do

Guide the creation and adjustment of tests that expose real weaknesses in code, not just confirm current behavior. I own the *methodology*. I do NOT own stack-specific tooling (runner, file layout, assertion idioms) -- that lives in the `stack-*` skills (e.g. `stack-python`, `stack-typescript-vue`). Any command that uses me must detect the stack first and then load the matching `stack-*` skill alongside.

## Core philosophy

### Tests must not bend to the code

When a test fails, the first question is: **is the code wrong, or is the test wrong?**

- Define the expected behavior BEFORE reading the implementation
- If a test fails and your first instinct is to change the assertion: STOP
- Investigate whether the code has a bug before adjusting the test
- Document the verdict explicitly (see "Failure verdicts" below)

### Think like a hostile user, not the author

The author knows the happy path. Tests must cover what the author did not think about:
- What messy inputs will production actually send?
- What happens when external dependencies misbehave (timeouts, malformed responses, partial data)?
- What assumptions does the code make that are not enforced?

### Quality over quantity

One test that catches a real bug is worth more than twenty that confirm obvious behavior. A suite full of happy-path assertions is a false sense of safety.

## Phase 1 -- Triage existing suite

**This phase is MANDATORY. It runs before any new test is written or any test plan is presented.**

The goal: understand what the suite already covers, what is already broken, and what the diff genuinely changes.

### Step 1: Establish baseline

Run the existing suite as-is (command comes from the `stack-*` skill). Record the result verbatim:
- Total passing / failing / skipped
- Names of any failing tests + their error messages
- Any tests that error on collection (import failures, missing fixtures)

**Do NOT fix anything yet.** The baseline is the reference for classifying later failures.

### Step 2: Diff <-> suite mapping

For each file in scope (from the diff or explicit path), determine:

| Column | Meaning |
|---|---|
| File | Source file in scope |
| Has test? | Yes / No (with path if yes) |
| Baseline status | Passing / Failing / N/A (no test) |
| Touched by diff | Which functions/exports the diff changes |
| Assertions affected | Which existing assertions could be invalidated by the diff |

Use `Glob` / `Grep` to locate tests. Do NOT assume a 1:1 file mapping -- tests may be grouped, split, or named after a concept rather than a file.

### Step 3: Classify every item into one of four buckets

| Bucket | When |
|---|---|
| **Adjust** | Test exists and was passing; diff legitimately changes behavior, so assertion must move. |
| **Investigate** | Test exists and is now failing; suspect REAL regression -- could be a bug introduced by the diff. |
| **Create** | Code in scope is new or previously untested, and the function meets the criteria in "What to test". |
| **Skip** | Glue/thin wrapper/trivial getter/CLI cosmetic -- no test warranted. |

If a test was already failing BEFORE the diff (in baseline), classify it separately: "Pre-existing failure" -- do not attribute it to the current change, and flag it so the user decides whether to tackle it.

## Phase 2 -- Present the plan, wait for approval

Before writing or editing any test, present a plan to the user:

```
## Test plan

### Baseline
X passed, Y failed, Z skipped

### Pre-existing failures (not caused by current diff)
- tests/test_foo.py::TestA::test_bar -- [one-line reason]

### Adjust
- tests/test_x.py:<function> -- [which assertion moves and why]

### Investigate (suspected regression)
- tests/test_y.py:<function> -- [error] -- [hypothesis]

### Create
- New: tests for <function/module> covering [adversarial case], [production case]

### Skip (justified)
- <function> -- [why not worth testing]
```

Ask the user whether to proceed as planned, adjust scope, or drop/add items. DO NOT start writing tests until the user has responded.

## Phase 3 -- What to test (and what to skip)

Apply these criteria per function / public symbol in scope:

### Priority 1: Pure logic with complexity (HIGH value, LOW effort)

Functions that transform data, parse input, validate schemas, or implement business rules. No mocking needed, fast execution, high bug density.

Examples: JSON parsers, data validators, normalization functions, state machines, formatters, reducers.

### Priority 2: Storage/state operations with business rules (MEDIUM/MEDIUM)

CRUD with constraints, state transitions, deduplication, cascading effects. Use in-memory or temp backends -- avoid mocks.

Examples: status transitions, unique constraints, cascading deletes, query filters, store mutations.

### Priority 3: Integration points at boundaries (MEDIUM/HIGHER)

Where code meets external systems and the boundary logic is non-trivial.

Examples: API response parsing, config validation, serialization/deserialization, SSE/stream handling.

### What NOT to test

| Category | Reason |
|---|---|
| **Simple orchestrators** | Test the parts, not the glue. |
| **Thin wrappers** | Library already tested. |
| **CLI / UI entry points without logic** | Test the service / composable beneath. |
| **Anything requiring 3+ mocks** | You are testing wiring, not logic. Re-scope. |
| **Trivial getters / predicates** | Name + types already convey behavior. |

## Phase 4 -- Adversarial design

For each item in the **Create** bucket, BEFORE reading the implementation in depth:

1. **Define expected behavior** from the name, signature, docstrings, usage.
2. **List production scenarios** -- real-world inputs the code will see.
3. **List adversarial cases** -- what could break this?
4. **Then read the code** -- look for assumptions, implicit contracts, unhandled cases. Flag any weaknesses found here.

### Adversarial checklist

| Category | Question |
|---|---|
| Malformed input | What if the input is almost-correct but not quite? |
| Boundary values | Empty / zero / null / undefined / max int / empty collection? |
| Production reality | What data will real external systems actually send? |
| Implicit contracts | What does the code assume that is not checked? |
| Concurrency | Is shared state accessed from multiple tasks / threads? |
| Error propagation | Does a failure in step 3 leave step 1-2 in a dirty state? |
| Time/ordering | Does the code assume events arrive in order, quickly, never late? |

## Phase 5 -- Write tests (stack-specific conventions apply)

Convention details (file naming, runner, assertion idioms, fixture pattern) come from the `stack-*` skill. The methodology applies uniformly:

- Group by function / symbol under test.
- Adversarial cases first, happy path second.
- Realistic test data (not unrealistically clean).
- Reuse existing fixtures / helpers from the suite.
- Name tests after the *scenario*, not the assertion.

### Test naming -- scenario, not assertion

```
# Good -- describes the scenario
test_trailing_comma_in_json_object
test_nonexistent_document_returns_none
test_sse_event_with_embedded_newline_parses_correctly

# Bad -- describes the assertion
test_returns_true
test_raises_error
test_works
```

## Phase 6 -- Run and analyze failures (failure verdicts)

After writing or adjusting tests, run the full suite (stack skill has the command). For each new failure, issue an explicit verdict:

```
FAILURE ANALYSIS
- Test: <name>
- Expected: <what the test asserts>
- Got: <actual result>
- Verdict: TEST_WRONG | CODE_WEAKNESS | UNDEFINED_BEHAVIOR | PRE_EXISTING
- Action: <fix test with justification | flag weakness | ask user | ignore, pre-existing>
```

**CRITICAL**: do NOT silently rewrite assertions to match the code. Every failing test gets a verdict in writing.

- `TEST_WRONG` -- the test was based on a misread of the contract. Fix it and note *why*.
- `CODE_WEAKNESS` -- the code has a bug. Keep the test as-is; flag the bug for the user.
- `UNDEFINED_BEHAVIOR` -- no one wrote down what should happen here. Propose a behavior and ask the user to confirm before committing.
- `PRE_EXISTING` -- the test was already red at baseline. Not in scope unless the user asks.

## Phase 7 -- Report

```
## Test report

### Plan recap
Adjusted: N. Investigated: M. Created: K. Skipped: S.

### Suite state
Before: X passed / Y failed. After: A passed / B failed.

### Verdict on each failing test
- <test>: <verdict> -- <action taken>

### Weaknesses flagged
- <file:line>: <description> -- verdict: <fixed / flagged for user>

### Open questions for the user
- <any UNDEFINED_BEHAVIOR items>
```

## Rules

- **Never silently bend tests to the code.** Every failed test needs a verdict in writing.
- **Baseline first.** No test gets written or edited before the existing suite is run and its state is recorded.
- **Plan before write.** The four-bucket plan must be presented and approved before Phase 5.
- **Production-first adversarial thinking.** Ask "what data will this really receive" before "what would be clever to test".
- **Skip what does not matter.** No tests for glue, thin wrappers, or trivial predicates.
- **Reuse existing infrastructure.** Fixtures, helpers, test utilities from the current suite.
- **New tests must not break existing green tests.** If they do, that is either a regression discovered by the new test, or a flaky test revealed -- both need a verdict.

## Anti-patterns

**Do NOT:**
- Write a test, see it fail, immediately change the assertion to match the code
- Test only happy paths
- Add 3+ mocks and claim the test is meaningful
- Write tests that pass by coincidence (`len(result) > 0` when the exact count is knowable)
- Create test data that is too clean
- Test implementation details (private state, call counts, exact log messages)
- Skip the baseline step because "the suite is probably fine"

**Do:**
- Think about production inputs before writing tests
- Let failing tests teach you about the code
- Test the public contract, not internal wiring
- Use realistic data that mirrors what the system actually processes
- Keep tests independent (no shared state between tests)
