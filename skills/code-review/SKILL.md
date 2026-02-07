---
name: code-review
description: Comprehensive code review methodology covering quality, architecture, security, and performance analysis
user-invocable: false
---

## What I do

Perform thorough code reviews analyzing quality, architecture, security, and performance.
Produce structured, actionable feedback.

## When to use me

- Reviewing code changes before commit
- Analyzing pull requests
- Conducting architecture reviews
- Evaluating code quality in specific files

## Review Methodology

### 1. Context Gathering

Run in parallel:
- `git status` - See changed files
- `git diff` - Unstaged changes
- `git diff --cached` - Staged changes

For untracked files in `git status`, use `Read` tool (they won't appear in diffs).

Understand the scope: Is this a feature, fix, refactor, or config change?

### 2. Code Quality Analysis

**Readability:**
- Clear variable/function names (self-documenting)
- Appropriate comments for complex logic only
- Consistent formatting and style
- Proper code organization

**Maintainability:**
- DRY principle (Don't Repeat Yourself)
- Single Responsibility Principle
- Reasonable function/class sizes
- Clear separation of concerns

**Type Safety:**
- Python: type hints on ALL functions (mandatory)
- TypeScript: proper types, no `any`
- Correct return types and error types

**Error Handling:**
- Specific exception types (not bare `except`)
- Proper error propagation
- Edge cases covered
- Graceful degradation

### 3. Architecture Review

**Consistency:**
- Matches existing project structure and patterns
- Follows established naming conventions
- Uses same patterns as rest of codebase
- Respects layer boundaries

**Design:**
- Appropriate use of patterns (not over-engineered)
- SOLID principles where applicable
- Clear data flow
- Reasonable coupling between modules

### 4. Security Analysis

**Common vulnerabilities:**
- SQL injection / command injection risks
- XSS vulnerabilities
- Authentication/authorization bypass
- Sensitive data exposure (secrets, PII in logs)
- Hard-coded secrets or credentials
- Insecure dependencies

**Best practices:**
- Input validation at boundaries
- Output encoding
- Secure defaults
- Principle of least privilege

### 5. Performance Review

**Potential issues:**
- N+1 query problems
- Unnecessary loops or repeated computation
- Large data structures held in memory
- Blocking operations in async context
- Missing caching opportunities

**Not a concern (avoid false positives):**
- Micro-optimizations on small datasets
- "This loop is O(n)" when n is always small
- Premature caching suggestions
- Theoretical bottlenecks without evidence

### 6. Dead Code Check

Per project rules, verify:
- No unused imports, variables, functions, or classes
- No commented-out code blocks
- No parameters that are never used
- No conditional branches for removed logic
- No backwards-compatibility shims

## Output Format

Structure the review as:

```
## Review Summary
[2-3 sentence overview of changes and overall quality]

## Strengths
- [What was done well]
- [Good patterns or decisions]

## Critical Issues (Must Fix)
### Issue: [Name]
- **Location**: file.py:line
- **Problem**: [What's wrong and why it matters]
- **Impact**: [Security risk / data loss / bug in production]
- **Fix**: [Concrete solution with code snippet if helpful]

## Improvement Suggestions (Should Consider)
### Suggestion: [Name]
- **Location**: file.py:line
- **Current**: [What exists]
- **Proposed**: [Better approach]
- **Benefit**: [Why improve]

## Questions
- [Things that need clarification from the developer]
- [Trade-offs that need a decision]
```

## Tone Guidelines

- **Constructive**: Focus on improvement, not criticism
- **Educational**: Explain WHY, not just WHAT
- **Collaborative**: Offer options, discuss trade-offs
- **Pragmatic**: Consider project context and scope
- **Honest**: If something is fine, say it's fine

## Anti-Patterns to Avoid

**Don't:**
- Nitpick trivial style issues (linters handle that)
- Suggest enterprise patterns for simple scripts
- Recommend premature optimization
- Impose personal preferences as rules
- Overwhelm with too many issues at once
- Flag things that are actually fine in context

**Do:**
- Focus on impactful improvements
- Provide concrete examples and code snippets
- Prioritize security and correctness over style
- Respect existing architecture decisions
- Acknowledge good work alongside issues
