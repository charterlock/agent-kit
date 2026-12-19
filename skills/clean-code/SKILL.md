---
name: clean-code
description: Code quality at the unit scale — names, functions, comments, errors, tests, classes, smells. When writing or reviewing a function, a name or an error path.
---

# Clean Code — unit-level discipline

Full reference: `docs/agent-kit/clean-code/` (`02`-`06` rules per unit, `08` the 66 smells, `09` advanced concurrency). **Detail on demand**: `docs/agent-kit/clean-code/10-quick-reference.md` (name, comment, test and class tables § 9, checklist § 12, refusals § 13, limits § 15).

**Scope**: unit quality (name, function, class, comment, test as code). Out of scope: the test-first cycle (`tdd-by-example`), the mechanics of transformations (`refactoring`), boundaries between components (`clean-architecture`), the business model (`ddd`). A rule is justified by a reader who understands faster or a change that breaks less; otherwise it is a preference.

## 1. Hard rules

1. **Leave the code cleaner than you found it** (p. 14): local cleanup, not rewrite.
2. **A comment never compensates for bad code** (p. 54-55). Rename, extract, simplify first.
3. **Commented-out code is deleted** (p. 68). Git will find it again.
4. **A function does one thing, at one level of abstraction** (p. 35-37), and stays small (p. 34): indicative threshold.
5. **No boolean argument** (p. 41); 0 to 2 arguments, avoid 3 (p. 40-42).
6. **No hidden side effect** (p. 44); command or query, not both (p. 45).
7. **Exceptions, not error codes** (p. 46, 104); neither return nor pass `null` (p. 110-111).
8. **Tests are first-class code** (p. 123-124): one concept per test, a behavior name, F.I.R.S.T. (Fast, Independent, Repeatable, Self-Validating, Timely, p. 131-133).
9. **Duplication is the main enemy** (p. 48, 173).
10. **A class changes for a single actor** (SRP, p. 138-140).
11. **Follow the team's convention**, not your taste (p. 90); do not reformat out of scope.
12. **Concurrency is a separate topic** (p. 178-190).
13. **The 66 heuristics are signals, not a checklist** (p. 285-286): address what blocks change.

## 2. Decision tree

```
Is the code getting in the way of a change or a specific review?
├─ No → do not intervene.
└─ Yes → dominant symptom:
   ├─ a name that lies or lacks intent → rename (02, p. 18-27)
   ├─ a long function, mixed levels → extract by intent (02, p. 34-39)
   ├─ boolean, too many arguments → split, parameter object (02, p. 40-43)
   ├─ a comment explaining a block → function or named variable (03, p. 54-55, 67)
   ├─ obsolete comment or commented-out code → delete (03, p. 59-71)
   ├─ exposed data, `a.getB().getC()`, `null` → Demeter, Special Case (04, p. 97-111)
   ├─ error codes → exceptions with context (04, p. 104-109)
   ├─ third-party API everywhere → adapter + learning tests (04, p. 114-120)
   ├─ missing, slow, unreadable tests → F.I.R.S.T. (05, p. 121-133)
   ├─ oversized class, several actors → SRP (05, p. 136-149)
   ├─ construction mixed with use → `main`, DI (06, p. 154-157)
   ├─ timing or shared-state bug → concurrency (06, p. 180-190; 09)
   └─ boundary between components → `clean-architecture`
```

Address the symptom that **blocks the requested change**, not the most visible one.

## 3. What the agent refuses

- “I'll clean it up later” (p. 4): now, or an explicit ticket.
- “The comment explains the code, that's enough”: it is the code that must change (p. 54-55).
- “The tests pass, their quality doesn't matter” (p. 123-124).
- “I'll add tests after the refactoring”: safety net first (`refactoring`).
- “I'll reformat the whole file”: noise in the diff (p. 90).

Full list: `10-quick-reference.md` § 13.

## 4. Response format

1. **The symptom**: file, lines, what gets in the way.
2. **The rule or smell**: rule from the book with the page, or catalog code (`G30`).
3. **The minimal change**, and why that one.
4. **The evidence**: tests run, behavior unchanged. A changed behavior is no longer clean code: say so.
5. **What was not touched**: out-of-scope smells, debt, limits.
6. **The handoff**: `clean-architecture` or `refactoring` rather than improvising.

A rule that cannot be applied (no test, contrary convention, generated code) is written down explicitly. Limits: indicative thresholds, dated examples (§ 15 of the quick reference).
