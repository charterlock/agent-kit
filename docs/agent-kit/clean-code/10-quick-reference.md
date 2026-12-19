# Clean Code — quick reference

Summary written by the kit from chapters 2 to 17 of the book. **This is not a chapter of the book**: the cited pages (`p. 34`) refer to the printed page, as in the other files of this folder (see `00-index.md`).

The `clean-code` skill loads this file on demand: it carries the detail (names, functions, comments, formatting, objects and errors, tests and classes, systems, smell triage, checklist, refusals and limits). The section numbering is that of the old `SKILL.md`, so that the `clean-code § 9` references (tests and classes) remain valid.

## 2. Before writing: five questions

| Question | If the answer is no |
|---|---|
| Can I name the unit by its intention, without a comment? | The name must be reviewed before writing the body. |
| Does the function do a single thing, at one level of abstraction? | Split it or change its name. |
| Are errors expressed as exceptions, with their context? | Review the error path before coding the nominal path. |
| Can I test this behavior without starting the UI, the database or the network? | The dependency is in the wrong place: boundary or injection. |
| Is the change covered by a test that fails today? | Write the test first (or load `tdd-by-example`). |

**When not to touch**: if the code works, the requested change does not require this area, and no test covers the modification, do not "clean up along the way". The Boy Scout Rule authorizes a local and safe cleanup, not a construction site.

## 4. Names

| Rule | Bad | Good | Page |
|---|---|---|---|
| Reveal intent | `d`, `elapsed` | `elapsedTimeInDays` | 18 |
| Avoid disinformation | `hp`, `accountList` (a `Map`) | `hitsPerPage`, `accounts` | 19 |
| Real distinctions | `a1`, `a2`, `data`, `data2` | `source`, `destination` | 20 |
| Pronounceable | `genymdhms` | `generationTimestamp` | 21 |
| Searchable | `7` | `MAX_CLASSES_PER_STUDENT` | 22 |
| No encoding | `m_dsc`, `strName`, `iCount` | `description`, `name`, `count` | 23-24 |
| No mental mapping | `r` for the root URL | `rootUrl` | 25 |
| Class = noun; method = verb | `Manager`, `Processor` | `Customer`, `calculatePay` | 25 |
| One word per concept | `fetch`, `retrieve`, `get` for the same idea | a single verb | 26 |
| No pun | `add` that concatenates and adds | `append` / `add` | 26 |
| Solution domain then problem domain | `AccountVisitor` | `Customer` if the business says so | 27 |
| Explicit context | `state` alone | `addressState` | 27-29 |
| No gratuitous context | `GSDAccountAddress` | `Address` in `GSDAccount` | 29 |

**Quick test**: a name is good if a reader who does not know the module can say what the unit does, without opening its body. If a comment is necessary to explain the name, the name has failed.

## 5. Functions

- **Small**: rarely more than 20 lines (p. 34); each function must fit in one screen height and tell a single story.
- **One thing**: "Do One Thing" (p. 35). Criterion: one cannot extract from it another function without describing what it does by a name that is not a restatement of the function.
- **One level of abstraction**: do not mix policy and detail in the same body (p. 36).
- **Stepdown rule**: read the file from top to bottom, each function calling the functions of the lower level, declared just after (p. 37).
- **Sections**: a function that has sections (`// setup`, `// compute`, `// cleanup`) does several things (p. 36).
- **`switch`**: acceptable in a single place, to create polymorphic objects; elsewhere, prefer polymorphism (p. 37-39, 299).
- **Arguments**: 0 ideal, 1 good, 2 acceptable, 3 to justify, beyond that refuse (p. 40-42). A boolean is a disguised selector (p. 41).
- **No side effect**: a function that changes global state, a parameter or system time must say so (p. 44).
- **CQS**: `boolean set(...)` is a trap; separate command and query (p. 45).
- **Errors**: exceptions, `try/catch` extracted into a function, one single thing per error-handling function (p. 46-48).
- **DRY**: all duplication is a missed abstraction (p. 48).
- **No `goto`/fragile structured exit**: one entry, one exit if possible (p. 48-49).

## 6. Comments

**Decision**: before writing, try to replace with a name, a variable or a function. If the replacement succeeds, no comment.

| Comment | Verdict | Page |
|---|---|---|
| Legal, informative, intention, clarification, warning, actionable TODO, amplification, public Javadoc | Allowed, sparingly | 55-59 |
| Redundant, rambling, misleading, mandated, journal, noise, commented-out code, position marker, closing brace, byline, HTML, nonlocal information, too much information, function header, nonpublic Javadoc | To delete or rewrite | 59-71 |
| Explanation of a code block | Replace with a named function/variable | 54-55, 67 |
| TODO | Must carry a disappearance condition and an owner | 58 |

A useful comment says **why**, not **what**. The model is the comment on the square root (p. 73): a decision, its justification, its cost.

## 7. Formatting

- **Conform, do not impose**: detect `.editorconfig`, the formatter and the repository style (p. 90). A global formatting diff hides the real change.
- **Vertical**: concepts separated by blanks, related code densified, short distance between declaration and use, high-level to low-level order (p. 76-85).
- **Horizontal**: reasonable width (not 150 columns, p. 85), no alignment of declarations (p. 87), systematic indentation, no dummy scope (p. 88-90).
- **File**: small files are easier to understand; a 500-line file is a signal, not an automatic fault (p. 76-77).
- **Agent rule**: do not reformat out of scope; do not introduce one's style into an existing repository.

## 8. Objects, errors, boundaries

**Here, "boundaries" means boundaries with third-party code** (API, library, code not yet written). Boundaries between components and dependency direction are in `clean-architecture`.

**Objects vs data structures** (p. 93-101):
- A structure exposes its data and has no behavior; an object hides its data and exposes behavior.
- Do not produce a hybrid (public data + business methods): it combines the drawbacks.
- **Law of Demeter**: a module knows only its immediate collaborators (p. 97-99). `a.getB().getC().doSomething()` is a train wreck; ask `a` to do the action.
- DTO: structure without logic, for transport; Active Record: DTO + database access, not to be allowed to become the business model (p. 100-101). For Fowler's reading — domain object with database access — and its conditions of use, see `enterprise-persistence`.

**Errors** (p. 103-112):
- Exception rather than return code (p. 104).
- Write `try/catch/finally` first: the error path is part of the contract (p. 105).
- Unchecked by default; checked only if the caller can really react (p. 106).
- Provide context: the operation, the values, the identifier (p. 107).
- Exception classes defined by the caller's need, not by the technical source (p. 107-109).
- Separate normal flow: Special Case pattern rather than `if (x == null)` everywhere (p. 109-110).
- Do not return `null`, do not pass `null` (p. 110-111).

**Boundaries** (p. 113-120):
- Wrap the third-party API in an interface with the project's vocabulary (p. 114-115).
- Write **learning tests**: they document the real behavior of the dependency and serve as regression tests on version change (p. 116-118).
- For code that does not exist yet, define the interface one needs and a test adapter (p. 118-119).
- A clean boundary isolates the detail; it does not leak into the domain (p. 120).

## 9. Tests and classes

**Here, the test is judged as a unit of code**: name, size, one concept, duplication, F.I.R.S.T., DSL. Three neighboring questions belong elsewhere: the **test-first cycle** and step size are in `tdd-by-example`; the entry of a feature (acceptance test, WALKING SKELETON) and the completion criterion are in `outside-in-tdd`; the mechanics of a refactoring are in `refactoring`. Do not apply two grids in the same pass: say which one serves as the grid, keep the other as a signal.

**Tests** (p. 121-133):
- **Three laws**: no production code without a red test; no more test than needed to fail; no more code than needed to pass (p. 122).
- **Clean tests**: same level of requirement as production code; otherwise they rot and are abandoned (p. 123-124).
- **One concept per test** (p. 131-132), not necessarily one assertion: "one assert per test" is a heuristic, not a dogma (p. 130-131).
- **F.I.R.S.T.**: Fast, Independent, Repeatable, Self-Validating, Timely (p. 132-133).
- **Test DSL**: build a business vocabulary for tests, rather than repeating the mechanics (p. 127).

**Classes** (p. 135-152):
- SRP here is that of the **class**; its component/architecture version is in `clean-architecture` § 5 (`docs/agent-kit/clean-architecture/09-quick-reference.md`).
- A DDD AGGREGATE is not a "big class": it is a transactional consistency boundary, which can contain several entities. Do not split it to satisfy "small class"; see `ddd-tactical` § 2.
- Small by **responsibilities**, not by number of lines (p. 136-138).
- **SRP**: a single reason to change, that is, a single actor (p. 138-140).
- **Cohesion**: if a method uses almost no field, the class has several centers; extract (p. 140-141).
- Split according to likely **axes of change**, not aesthetic symmetry (p. 147-149).
- **Isolate from change**: depend on stable interfaces, not volatile concrete classes (p. 149-150).

## 10. Systems, emergence, concurrency

**Here, "systems" means composition at the code level**: `main`, factories, injection, AOP. Dependency direction, components and architectural details are in `clean-architecture`.

**Systems** (p. 153-170):
- Separate **construction** and **use**: `main` composes, the rest knows only abstractions (p. 154-155).
- Factories and dependency injection to defer the choice of implementations (p. 155-157).
- Do not let cross-cutting concerns (logs, security, transactions) invade the domain: proxies, AOP, AspectJ, with the cost of each option (p. 160-166).
- Test the architecture through scenarios, not only units (p. 166-167).
- Standards and DSLs only if they bring demonstrable value (p. 168-169).

**Emergent design** (p. 171-176) — in this order:
1. **All tests pass** (p. 172).
2. **No duplication** (p. 173).
3. **Expressive**: names, small functions, tests as documentation (p. 175).
4. **Minimal**: fewer classes and methods, without sacrificing the first three (p. 176).

**Concurrency** (p. 177-192):
- Concurrency adds execution paths, deadlocks and non-reproducible failures (p. 178-180).
- **SRP**: isolate concurrent code from the rest (p. 181).
- **Limit the scope** of shared data; **copy** rather than share; make threads as independent as possible (p. 181-182).
- Know one's library (thread-safe collections) and models: producer-consumer, readers-writers, philosophers (p. 182-184).
- Beware dependencies between synchronized methods; keep synchronized sections short (p. 185).
- Correct shutdown is difficult: handle interruption, flags, resources (p. 186).
- **Test threaded code**: non-threaded code first, make threading pluggable and tunable, run more threads than processors, on several platforms, instrument to provoke failures (p. 186-190).
- For execution paths, locking and deadlock: appendix A (p. 317-348).

## 11. Quick smell triage

**Two distinct catalogs.** Here: Martin's 66 heuristics (ch. 17), useful for **naming** a review symptom. Fowler's 22 smells and the associated mechanics are in `refactoring`, useful for **choosing a transformation**. Do not merge the numbering; say which one serves as the grid.

| Signal | First question | First gesture | Doc / page |
|---|---|---|---|
| Obscure or misleading name | What does this name mean to a new reader? | Rename | 02 / 18-27 |
| Long function | How many abstractions in the body? | Extract by intention | 02 / 34-39 |
| Boolean argument | How many behaviors in the function? | Split | 02 / 41 |
| Explanatory comment | Can it be expressed by a name? | Rename or extract | 03 / 54-55, 67 |
| Commented-out code | Who is asking for it? | Delete | 03 / 68 |
| Duplication | Which abstraction is missing? | Extract, then DRY | 06 / 173; 08 / 289 |
| `switch` on a type | Does the type change often? | Polymorphism | 02 / 37-39; 08 / 299 |
| `null` tested everywhere | What is the neutral object? | Special Case / Null Object | 04 / 109-111 |
| Error code | Does the caller know what to do? | Exception with context | 04 / 104-109 |
| Third-party API everywhere | Can it be replaced? | Adapter + learning tests | 04 / 114-120 |
| Class that changes for several actors | Who requests the changes? | SRP, extract | 05 / 138-141 |
| Slow/fragile tests | What is really being tested? | Isolate, F.I.R.S.T. | 05 / 121-133 |
| Construction mixed with use | Where is `main`? | Factory / DI | 06 / 154-157 |
| Timing bug | Which data is shared? | Reduce sharing, lock | 06 / 181-190; 09 / 317-348 |
| Class/module leaking a boundary | Is this an architecture question? | Load `clean-architecture` | — |

The complete catalog (66 entries C/E/F/G/J/N/T) is in `docs/agent-kit/clean-code/08-smells-and-heuristics.md`. Citing the code of an entry (`G30`) in a review is more useful than an opinion: it circumscribes the problem and refers to a shared definition.

## 12. Review checklist

**Names**
- [ ] Does each name reveal intention, without a comment?
- [ ] Does no name lie about the type, content or effect?
- [ ] One word per concept in the module?
- [ ] No type encoding, member prefix or mental mapping?

**Functions**
- [ ] Does the function do one thing, at one level of abstraction?
- [ ] Does it fit in one screen, without sections?
- [ ] Zero to two arguments; no selection boolean?
- [ ] No unannounced side effect; command and query separated?
- [ ] Is the error path an exception, with context?

**Comments**
- [ ] Does each remaining comment say *why*, and is it accurate?
- [ ] No commented-out code, no journal, no byline, no HTML?
- [ ] Do the TODOs carry a disappearance condition?

**Objects and errors**
- [ ] No data + behavior hybrid?
- [ ] No train wreck (`a.getB().getC()`)?
- [ ] No `null` returned or passed?
- [ ] Are exceptions defined by the caller's need?

**Tests and classes**
- [ ] Does the test fail before the code?
- [ ] Does the test test a concept, not a method?
- [ ] Are tests fast, independent, repeatable, self-validating?
- [ ] Does the class have a single actor and real cohesion?

**Concurrency and system**
- [ ] Is concurrent code isolated and shared data limited?
- [ ] Are synchronized sections short?
- [ ] Are shutdown and interruptions handled?
- [ ] Is construction separated from use?

**Diff**
- [ ] No reformatting out of scope?
- [ ] Does the style follow the repository configuration?
- [ ] Is the change reversible and tested?

## 13. What the agent must refuse

- **"I'll clean it up later."** — "Later equals never" (p. 4). Deferred cleanup has no date; either it is now, or it is an explicit ticket.
- **"The comment explains the code, that's enough."** — No: if the code needs an explanation, it is the code that must change (p. 54-55).
- **"I left the code commented out just in case."** — Delete; Git finds it again (p. 68).
- **"The tests work, whatever their quality."** — Dirty tests end up being abandoned (p. 123-124).
- **"I'll add the tests after the refactoring."** — That is not a safe refactoring; load `refactoring` and write the safety net first.
- **"More than three arguments, but it's simpler."** — It is not simpler for the caller (p. 40-42); parameter object or split.
- **"I return `null`, the caller just has to check."** — No (p. 110-111); empty object, `Optional`/`Maybe` or exception.
- **"I use checked exceptions everywhere to be sure."** — No: they force the caller to handle what it cannot handle (p. 106).
- **"Concurrency is just adding threads."** — No: paths, locks, deadlocks, dedicated tests (p. 178-190).
- **"I reformat the whole file while I'm at it."** — Noise in the diff, imposed style (p. 90); limit to scope.
- **"I apply the 66 heuristics to this file."** — No: they are signals to investigate, not a checklist (p. 285-286, 314). Handle what blocks change.
- **"Clean Code is a measurable standard."** — No: the thresholds are indicative, without a controlled study (p. 34, 76); the book accepts a share of conviction.

## 15. Limits to state, never to hide

| Limit | Practical consequence |
|---|---|
| Non-empirical thresholds | 20 lines, 500 lines, 150 columns are signals, not standards (p. 34, 76, 85). |
| Dated examples | Java 5, JUnit 3/4, log4j 1.x, EJB2, proxy-based AOP: the reasoning transposes, the code does not. |
| Internal contradictions | "one assert per test" vs "single concept" (p. 130-132); polymorphism vs `switch` (p. 37-39, 299). |
| No migration method | Chapter 16 cleans a library, not a monolith or a database (p. 267-284). |
| No measurement | No controlled study; the author claims experience and "code-sense" (p. 6-7, 34). |
| No architecture | Boundaries between components, the Dependency Rule and details are in `clean-architecture`. |
| No refactoring mechanics | Named transformations, mechanics and behavior preservation are in `refactoring`. |
| Partial concurrency | Chapter 13 refers to appendix A for paths, locking and deadlock (p. 190, 317-348). |
| 2008 context | Nothing on security, measured performance, distributed systems, data consistency. |
| No mutation testing | T2 (coverage) reveals unexecuted code, not weak assertions; test sensitivity is in `mutation-testing`. |
