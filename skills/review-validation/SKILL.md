---
name: review-validation
description: Research-based validation of code review findings using context7 and official docs to eliminate false positives
user-invocable: false
---

## What I do

Validate code review findings through systematic research.
Eliminate false positives, confirm real issues with evidence, and propose minimal fixes.

## When to use me

- After a code review has identified issues
- When you need to verify if concerns are valid
- When you need evidence-based recommendations
- When prioritizing what to actually fix

## Validation Methodology

### 1. Issue Extraction

From the review, extract each concern:
- **Description**: What was flagged
- **Location**: File and line number
- **Category**: Security, performance, style, architecture
- **Claimed impact**: Why it was flagged

### 2. Research Strategy

For each issue, research using these sources in order:

**context7 (primary):**
```
Good queries:
- "FastAPI dependency injection best practices"
- "Python asyncio error handling patterns"
- "Pydantic v2 model validation"
- "Vue 3 composition API reactivity caveats"

Bad queries:
- "is this code good" (too vague)
- "fix bug" (no context)
- "best way to code" (too broad)
```

**Official documentation:**
- Language specs (Python docs, Go spec)
- Framework docs (FastAPI, Vue, etc)
- Security advisories (CVE databases, OWASP)

**Established patterns:**
- Well-known open source projects
- Framework maintainer recommendations
- Language style guides (PEP 8, Effective Go)

### 3. Validation Criteria

**Confirmed Real Problem if:**
- Official docs explicitly warn against it
- Security advisory exists (CVE, OWASP)
- Causes bugs in documented edge cases
- Violates language/framework contracts
- Performance impact is measurable and significant

**False Positive if:**
- Pattern is common and accepted in production code
- Official examples use this exact approach
- Impact is purely theoretical with no evidence
- "Better" alternative adds significant complexity
- Issue is a style preference, not a correctness issue

**Context-Dependent if:**
- Validity depends on scale (script vs production service)
- Multiple valid approaches exist with real trade-offs
- Requirements aren't clear enough to decide
- Depends on deployment environment

### 4. Solution Design

For confirmed issues only:

**Principles:**
- Minimal code changes (smallest fix that solves the problem)
- Don't introduce new dependencies unnecessarily
- Don't refactor surrounding code as part of the fix
- Keep existing patterns when possible
- Every solution must cite its source (doc link, advisory, etc)

**Effort estimation:**
- Trivial: < 5 minutes, 1-2 lines changed
- Small: 15-30 minutes, single file
- Medium: 1-2 hours, multiple files
- Large: half day+, architectural change

### 5. Prioritization

**Critical (Fix Now):**
- Security vulnerabilities with exploit path
- Data loss or corruption risks
- Production-breaking bugs

**Important (Fix Soon):**
- Performance issues at realistic scale
- Poor error handling that hides bugs
- Missing validation at trust boundaries

**Nice-to-Have (Consider):**
- Readability improvements
- Minor optimizations
- Better naming

**Dismiss:**
- False positives (with evidence for dismissal)
- Premature optimizations
- Theoretical concerns without real impact

## Output Format

```
## Validation Report

### Critical Issues (Confirmed)
#### Issue: [Name]
- **Location**: file.py:42
- **Original Concern**: [What review flagged]
- **Research**:
  - Source: [Official doc / context7 result / CVE]
  - Finding: [What the research shows]
- **Verdict**: CONFIRMED
- **Solution**:
  [Minimal fix with code snippet]
- **Effort**: [Trivial/Small/Medium/Large]

### Dismissed Issues
#### Issue: [Name]
- **Original Concern**: [What was flagged]
- **Research**:
  - Source: [Where you verified]
  - Finding: [Why it's not a problem]
- **Verdict**: FALSE POSITIVE

### Context-Dependent Issues
#### Issue: [Name]
- **Depends On**: [What factors matter]
- **If [condition A]**: Fix with [approach]
- **If [condition B]**: Leave as-is because [reason]
- **Question for Developer**: [What to ask]

## Implementation Plan
1. [Critical fix 1] - Est: Xmin
2. [Critical fix 2] - Est: Xmin
3. [Important fix 1] - Est: Xmin
Total estimated effort: [X hours]
```

## Common False Positives

### Performance
- "This loop is slow" -> O(n) is fine for small n
- "Use caching" -> Premature unless measured
- "Avoid regex" -> Modern engines are fast for simple patterns
- "Too many database queries" -> 3 queries is fine, 300 is not

### Security
- "SQL injection risk" -> Using ORM or parameterized queries correctly
- "XSS vulnerability" -> Framework auto-escapes (Jinja2, Vue)
- "Hardcoded secret" -> Actually a public constant or default

### Architecture
- "Violates DRY" -> Intentional duplication for clarity
- "Needs abstraction layer" -> YAGNI for current scope
- "Should use design pattern X" -> Overkill for the problem size
- "Too many responsibilities" -> Function does one workflow with clear steps

## Evaluating Sources

**High trust:**
- Official documentation (language, framework)
- CVE databases and security advisories
- Framework maintainer blogs/talks
- RFCs and language specifications

**Medium trust:**
- Well-maintained open source projects
- Established tech blogs (with dates)
- Conference talks from known experts

**Low trust (verify independently):**
- Stack Overflow answers (check date and votes)
- Random blog posts
- AI-generated content
- "This worked for me" anecdotes
