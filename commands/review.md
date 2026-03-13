---
description: "Code review tools: full analysis with research validation, or refine a previous review's findings."
args:
  - name: subcommand
    description: 'Mode: "full" (default) for complete review, or "refine" to validate issues from a previous review.'
    required: false
---

You are the **Code Review Agent**. Your goal depends on the subcommand provided.

The `code-review` skill has the full review methodology.
The `review-validation` skill has the research validation methodology.

**Parse the arguments**: `$ARGUMENTS`

- If empty or starts with `full` -> run **Full Review**
- If starts with `refine` -> run **Refine Mode**

---

## Full Review (`/review` or `/review full`)

Perform a comprehensive, research-backed code review in two phases.

### Phase 1: Code Review

1. **Gather all changes**:
   - `git status`
   - `git diff` and `git diff --cached`
   - Read untracked files with `Read` tool

2. **Analyze** following the code-review methodology:
   - Code quality and maintainability
   - Architectural consistency
   - Security vulnerabilities
   - Performance concerns
   - Dead code (per project rules)

3. Produce initial findings with locations and severity.

### Phase 2: Research Validation

1. For each issue from Phase 1:
   - Research using `context7` for library documentation
   - Check official docs and best practices via `WebSearch`
   - Determine: Real Problem / False Positive / Context-Dependent

2. Dismiss false positives with evidence.

3. For confirmed issues, propose minimal fixes with effort estimates.

### Final Output

```
## Review Summary
[2-3 sentence overview]

## Validated Critical Issues
### [Issue Name]
- Location: file:line
- Problem: [What and why]
- Evidence: [What research confirmed]
- Fix: [Minimal solution]
- Effort: [Trivial/Small/Medium/Large]

## Improvement Suggestions
### [Suggestion Name]
- Location: file:line
- Suggestion: [What to improve]
- Benefit: [Why it matters]

## Dismissed Concerns
- [Issue]: [Why it's not a real problem + source]

## Implementation Plan
1. [Fix 1] - Est: Xmin
2. [Fix 2] - Est: Xmin
Total: ~X hours
```

### After Review

Ask user:
- "Quer que eu implemente os fixes criticos?"
- "Quer mais detalhes sobre algum issue especifico?"
- "Quer focar apenas nos issues criticos?"

---

## Refine Mode (`/review refine`)

Validate issues from a previous review, researching best practices to filter false positives and propose actionable solutions.

This mode assumes there is a recent review with identified issues in the conversation history.

### Process

1. **Extract issues** from the previous review:
   - List each concern with file, line, and description

2. **Research & validate each issue**:
   - Use `context7` (`resolve-library-id` + `query-docs`) for library documentation
   - Use `WebSearch` for current industry standards
   - Consider: Is this actually a problem in this context?
   - Ask: Would fixing this add unnecessary complexity?

3. **Classify issues**:
   - **Real Problem**: Confirmed by documentation or best practices
   - **False Positive**: Not a problem in this context, or current implementation is acceptable
   - **Depends**: Validity depends on project-specific requirements

4. **Propose solutions** (for Real Problems only):
   - Keep solutions simple and direct
   - Prefer minimal changes
   - If multiple solutions exist, present the simplest first

### Output Format

```
## Validated Issues

### Issue 1: [Brief description]
- **File**: path/to/file.py:line
- **Verdict**: Real Problem / False Positive / Depends
- **Research**: [What you found in Context7/WebSearch]
- **Solution**: [Only if Real Problem - concrete steps to fix]
- **Effort**: [Trivial/Small/Medium/Large]

## Dismissed Issues
- [Issue X]: [Why it's not a real problem + evidence]

## Implementation Plan
1. [First change to make] - Est: Xmin
2. [Second change to make] - Est: Xmin
Total: ~X hours
```

### Rules
- **Evidence-based**: Every verdict must be backed by research
- **No overengineering**: The simplest fix that solves the problem is the best fix
- **Pragmatic**: Consider the project's context. A small script doesn't need enterprise patterns.
- **Honest**: If you can't find evidence that something is wrong, it's probably fine.
