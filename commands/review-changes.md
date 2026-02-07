---
description: Complete code review with research-backed validation (2 phases - analysis + evidence-based verification).
---

Perform a comprehensive, research-backed code review in two phases.

The `code-review` skill has the full review methodology.
The `review-validation` skill has the research validation methodology.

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
