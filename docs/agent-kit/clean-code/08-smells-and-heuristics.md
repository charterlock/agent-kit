# Chapter 17 — Smells and Heuristics (p. 285-316)

Chapter 17 is the reference catalog of *Clean Code*: **66 entries** divided into seven categories, which name what "smells" when reading code. Martin compiled it while refactoring several programs and noting, at each change, the reason that motivated it (p. 286) — it is therefore a condensation of practice, not a deduced theory. It is neither a checklist nor a set of absolute rules: each entry is a **heuristic**, a signal to investigate, and the chapter itself concludes that clean code is not written by following a list (p. 314). Its value is that of a shared vocabulary and an index: a cross-reference table (appendix C, p. 409) indicates where each entry is taken up in the rest of the book. It is meant to be read in two accepted ways, top to bottom or as a dictionary (p. 286).

## Landmarks

| Category | Entries | Codes | Pages |
|---|---|---|---|
| Comments | 5 | C1-C5 | 286-287 |
| Environment | 2 | E1-E2 | 287 |
| Functions | 4 | F1-F4 | 288 |
| General | 36 | G1-G36 | 288-307 |
| Java | 3 | J1-J3 | 307-309 |
| Names | 7 | N1-N7 | 309-313 |
| Tests | 9 | T1-T9 | 313-314 |
| **Total** | **66** | | **285-314** |

The body of the chapter ends on p. 314; p. 315 is the bibliography and p. 316 is blank. There is **no figure**. A single numbered listing, **Listing 17-1** (`HourlyReporter.java`, p. 298-299), and it is present in the source, in two fragments with the mention "continued". The other code examples are unnumbered excerpts, often abridged by the author himself. Two references leave this excerpt and cannot be verified here: Listings B-7 to B-14 (appendix B, p. 394) cited by G24, and the `SerialDate` example of p. 267 cited by T7.

Two layout artifacts, not to be read as choices: p. 287, the running head says "Environment" whereas entries C4 and C5 still belong to **Comments**; p. 307, the running head says "Java" whereas G36 starts on p. 306 and ends on that page. The printed page numbers are authoritative.

### Explicitly cited internal references

The catalog often refers elsewhere in the book. These references are few and worth noting, because they indicate where each heuristic is demonstrated:

| Reference | Context in the chapter | Page |
|---|---|---|
| "Function Arguments" | F1, argument threshold | 40 |
| "Flag Arguments" | F3, boolean argument | 41 |
| "Output Arguments" | F2, output arguments | 45 |
| "Do One Thing" | G30, splitting `pay()` | 35 |
| `SerialDate` example | T7, failure patterns | 267 |
| Listings B-7 to B-14 | G24, author conventions | 394 |
| Appendix C | index of all heuristics | 409 |
| Ward Cunningham quote | N1, power of names | 11 |

The rest of the references is bibliographic and grouped on p. 315. The catalog does not cite itself as a chapter, but uses internal brackets — `[G17]` in G22, for example — to signal that one entry illuminates another.

## How to use this catalog

**Two readings, two uses.** Reading top to bottom (p. 285-314) gives the complete taxonomy and its order: comments, environment, functions, general, Java, names, tests. Consultation, for its part, starts from a symptom observed in a diff or a review, looks up the corresponding entry, then goes back to the book chapter that treats it. It is the use planned by appendix C (p. 409): the catalog is an index, not a treatise.

**A status of heuristic, not rule.** Martin speaks of "smells" and "heuristics", never of violations. The text itself contains its own exemptions: G7 allows hierarchies with a fixed number of derivatives, G14 allows *feature envy* in a report object, G25 allows `5280`, `8` and `2` in plain text, G23 explicitly nuances the recommendation of chapter 6, G18 advises non-static "when in doubt". An entry therefore triggers a **question**, not an automatic correction.

**No ranking, except one.** The catalog is not ordered by severity. The only explicit hierarchy is for G5 (Duplication), described as one of the most important rules of the book (p. 289), with the reminder that Ron Jeffries ranks it just after "make all the tests pass". The other entries are presented flat, in an order that roughly follows the book's chapters.

**Three scales of application.** Some entries concern a **character** (`i++` commented), others a **unit** (function, class, module), others the **environment** (E1-E2). An audit that treats E1 as a code defect is at the wrong scale: the first gesture is to check whether the build and the tests fit in one command.

**What the catalog does not replace.** It says neither what to fix first, nor how to measure, nor when to stop. It provides names for arguing: "this is G30" is worth more than "this function is too long", because the name circumscribes the problem and refers to a shared definition.

---

## 1. Comments (C1-C5) — p. 286-287

Five entries, all negative: the chapter never says which comment to write, only which to delete. The common thread is that a comment must compensate neither a defect in the code nor a defect in tooling.

| # | Name | Rule | Example / nuance | p. |
|---|---|---|---|---|
| **C1** | Inappropriate Information | Do not store in a comment what belongs to another system: version control, issue tracking, any register. | Change histories, author, last modified date, SPR number. | 286 |
| **C2** | Obsolete Comment | A comment that has become old, off-topic and false must be updated or deleted without delay. | Better not to write a comment destined to age; obsolete ones "migrate" far from the code they described and become islands of disinformation. | 286 |
| **C3** | Redundant Comment | A comment that describes what already describes itself is redundant. | `i++; // increment i`; Javadoc repeating the signature (`@param sellRequest` without content). | 286 |
| **C4** | Poorly Written Comment | A comment worth writing is worth writing well. | Choose words, correct grammar and punctuation, do not ramble, do not state the obvious, be brief. | 287 |
| **C5** | Commented-Out Code | Delete commented-out code; the version system remembers it. | It rots, calls disappeared functions, uses renamed variables, follows obsolete conventions and distracts the reader. | 287 |

> "Comments should be reserved for technical notes about the code and design." (p. 286)

> "Comments should say things that the code cannot say for itself." (p. 286)

> "Commented-out code is an abomination." (p. 287)

Nuance on C5: the text provides no exception, not even "just in case". The only caveat is practical — finding the previous version in the VCS — and it settles the question of recovery, not that of presence.

**The common criterion.** A comment is justified only if it says what the code cannot say: an intention, a constraint, a reason, a warning. The five entries are the five ways of missing this criterion — C1 by moving information to another system, C2 and C5 by letting dead text survive, C3 and C4 by writing badly or to say nothing. The chapter never asks to **add** a comment; it provides no positive recipe, which distinguishes it from chapter 4 and makes the catalog asymmetrical: one looks there for what to remove, not what to write.

Fidelity detail: the acronym `SPR` of C1 is not expanded in the text. It belongs to the vocabulary of defect tracking systems and illustrates precisely the thesis of the entry — a reference that only makes sense in the tool that manages it has nothing to do in the source.

## 2. Environment (E1-E2) — p. 287

Only two entries, and they are the only ones in the catalog that do not speak of code. They set a condition of possibility: if the build or the tests cost more than one command, none of the other heuristics will be applied often enough to produce an effect.

| # | Name | Rule | Example / nuance | p. |
|---|---|---|---|---|
| **E1** | Build Requires More Than One Step | The build must be a trivial and single operation: a checkout, then one command. | `svn get mySystem` / `cd mySystem` / `ant all`. No sequence of obscure commands, no context-dependent scripts, nor hunting for scattered JARs and XML. | 287 |
| **E2** | Tests Require More Than One Step | The whole test suite must run in one command, ideally an IDE button. | The text demands that it be fast, easy and obvious: the fundamental nature of running tests justifies the requirement of immediacy. | 287 |

The vocabulary is dated (`svn`, `ant`), the requirement is not. Note that E1 describes the *checkout* and the build, not deployment or continuous integration, which the chapter does not mention.

**Why the requirement is so categorical.** E1 and E2 are not ergonomics: they condition the frequency of the other practices. A five-step build discourages frequent runs; a test suite in several commands discourages verification before each commit. Martin describes the symptoms of E1 cumulatively — several checkouts, obscure command sequences, context-dependent scripts, searching for scattered JARs and XML — and sets the minimal criterion: one checkout, then one command. E2 adds a hierarchy of acceptability: the IDE button is the best case, the single shell command the worst acceptable case. Nothing below is supposed to exist.

Transposition outside Java is direct: a `make`, an `npm test`, a single script. The chapter treats neither environment reproducibility, nor network dependencies, nor build times — only the **number of steps**.

## 3. Functions (F1-F4) — p. 288

Four entries, all referred to chapter 3 for development: the catalog here only recalls thresholds and symptoms.

| # | Name | Rule | Example / nuance | p. |
|---|---|---|---|---|
| **F1** | Too Many Arguments | Few arguments: zero is best, then one, two, three. | More than three is very doubtful and to be avoided resolutely. Reference to "Function Arguments", p. 40. | 288 |
| **F2** | Output Arguments | Output arguments are counter-intuitive: the reader expects inputs. | If the function must change a state, let it change that of the object on which it is called. Reference p. 45. | 288 |
| **F3** | Flag Arguments | A boolean argument announces that the function does more than one thing. | To eliminate; reference to "Flag Arguments", p. 41. This is the direct link with G15 (Selector Arguments). | 288 |
| **F4** | Dead Function | Any method never called must be deleted. | Keeping it is waste; the VCS will find it again. Same logic as G9 (Dead Code), at function scale. | 288 |

**An explicit scale, no hard bound.** F1 is the only entry of the catalog that gives a numerical order of preference: zero, then one, two, three; beyond that, caution becomes suspicion. It is not an arithmetic bound but a slope: each additional argument adds a combination to test and a position to memorize. F2 and F3 name the two bad arguments: the one that goes out (the reader expects an input) and the one that selects (the boolean announces several functions). F4 closes the list: a function nobody calls is a cost without counterpart.

The chapter refers to chapter 3 instead of demonstrating again. It is a catalog choice: F entries are not definitions, they are **reminders** for review, and their brevity assumes the reader already knows the argument.

## 4. General (G1-G36) — p. 288-307

The bulk of the catalog: 36 entries going from the source file to navigation between objects. The table gives the rule and the example; the richest entries are then developed in zooms, because they contain exceptions that the table line cannot carry.

| # | Name | Rule | Example / nuance | p. |
|---|---|---|---|---|
| **G1** | Multiple Languages in One Source File | A source file should contain a single language. | In practice, reduce the number **and extent** of auxiliary languages: XML, HTML, YAML, JavaDoc, JS in a `.java`; Java, taglib, XML, JS in a JSP. The ideal is unrealistic, minimization is not. | 288 |
| **G2** | Obvious Behavior Is Unimplemented | Implement the behaviors another programmer can reasonably expect (*Principle of Least Surprise*). | `DayDate.StringToDay("Monday")` must return `Day.MONDAY`, accept usual abbreviations and ignore case. Otherwise, intuition about names ceases to be reliable. | 288-289 |
| **G3** | Incorrect Behavior at the Boundaries | Do not trust intuition for boundary cases: every corner, every oddity, every exception can defeat an elegant algorithm. | "There is no replacement for due diligence." Look for every boundary and write a test. | 289 |
| **G4** | Overridden Safeties | Do not disable safeguards. | Manual `serialVersionUID`, compiler warnings turned off, red tests set aside. The Chernobyl analogy is rhetorical, the warning is literal. | 289 |
| **G5** | Duplication | All duplication is a missed opportunity for abstraction. | DRY (Hunt and Thomas), "Once, and only once" (Beck), ranked by Jeffries just after "all tests pass". See the zoom below for the three forms. | 289-290 |
| **G6** | Code at Wrong Level of Abstraction | Completely separate high-level concepts from low-level ones. | `Stack.percentFull()` has no place in `Stack`: not all stacks know their fill level. See the zoom. | 290-291 |
| **G7** | Base Classes Depending on Their Derivatives | A base class must know nothing of its derivatives. | Exception: strictly fixed number of derivatives, with selection in the base (finite state machines), and deployment in the same JAR. The general case wants separate JARs. | 291 |
| **G8** | Too Much Information | Narrow and shallow interfaces: fewer methods, fewer known variables, fewer instance fields, fewer `protected`. | A well-defined module allows much with little; a poorly defined module imposes many gestures for little result. | 291-292 |
| **G9** | Dead Code | Code that does not execute must be deleted. | `if` on an impossible condition, `catch` of a `try` that never throws, utility method never called, unreachable `case`. It still compiles, but no longer follows conventions. | 292 |
| **G10** | Vertical Separation | Declare variables and define functions close to their use. | Local just above its first use, short vertical scope; private function just below its first call, so finding it is a downward read. | 292 |
| **G11** | Inconsistency | Do similar things the same way. | `response` for an `HttpServletResponse` everywhere; `processVerificationRequest` and `processDeletionRequest` for twin methods. | 292 |
| **G12** | Clutter | Remove everything that has no use: empty default constructor, unused variables, never-called functions, uninformative comments. | The default constructor without implementation is the canonical example: it brings nothing and clutters. | 293 |
| **G13** | Artificial Coupling | Do not couple what does not depend on each other. | A general enum is not nested in a specific class; neither is a static function of general use. Artificial coupling comes from a placement chosen "conveniently" then left there. | 293 |
| **G14** | Feature Envy | A method must be interested in the data of its own class, not those of another. | `HourlyPayCalculator.calculateWeeklyPay(HourlyEmployee)` is the typical case; the hours report is the legitimate exception. See the zoom. | 293-294 |
| **G15** | Selector Arguments | An argument that selects behavior is a lazy way of avoiding splitting the function. | `calculateWeeklyPay(boolean overtime)`: what does `false` mean at the call site? Split into `straightPay()`, `overTimePay()`, `overTimeBonus()`. The selector can be an enum or an integer, not only a boolean. | 294-295 |
| **G16** | Obscured Intent | Long-winded expressions, Hungarian notation and magic numbers mask intention. | `m_otCalc()` with `iThsWkd * iThsRte + ...`: compact and impenetrable. Take the time to make intention visible. | 295 |
| **G17** | Misplaced Responsibility | Place code where a reader would naturally expect it. | `PI` with the trigonometric functions, `OVERTIME_RATE` in `HourlyPayCalculator`. Function names arbitrate: `getTotalHours` implies calculation, `saveTimeCard` does not; if performance imposes a running total, the name must say so (`computeRunningTotalOfHours`). | 295-296 |
| **G18** | Inappropriate Static | Prefer non-static methods; make static only if no polymorphic behavior is conceivable. | `Math.max(double, double)` is a good static; `HourlyPayCalculator.calculatePay(...)` is not, because one may want `OvertimeHourlyPayCalculator` and `StraightTimeHourlyPayCalculator`. When in doubt: non-static. | 296 |
| **G19** | Use Explanatory Variables | Decompose calculations into intermediate values with meaningful names. | In FitNesse, `match.group(1)` and `group(2)` become `key` and `value`. The text insists: it is hard to overdo it, and more explanatory variables are better than fewer. | 296-297 |
| **G20** | Function Names Should Say What They Do | The name must say the effect and the meaning, without having to read the implementation. | `date.add(5)`: five days, weeks, hours? Does the instance change? `addDaysTo`/`increaseByDays` if mutation, `daysLater`/`daysSince` if returning a new date. | 297 |
| **G21** | Understand the Algorithm | Passing the tests is not enough: one must know that the solution is correct. | The "work" in quotes obtained by piling up `if`s and flags is not understanding. The best way to see clearly is to refactor until obvious. | 297-298 |
| **G22** | Make Logical Dependencies Physical | A dependency must be explicit, not assumed. | `HourlyReporter` assumes a page size of 55 instead of asking the formatter for `getMaxPageSize()`. See the zoom and Listing 17-1. | 298-299 |
| **G23** | Prefer Polymorphism to If/Else or Switch/Case | Consider polymorphism before a `switch`. | The "ONE SWITCH" rule: at most one `switch` per selection type, and its cases must create the polymorphic objects that replace the other `switch` statements. Accepted tension with chapter 6. | 299 |
| **G24** | Follow Standard Conventions | A team follows a coding standard based on industry usage. | Placement of fields, naming, braces; the code must be the example, without a separate document. Brace placement does not matter in itself, as long as the team agrees. Reference to Listings B-7 to B-14, p. 394. | 299-300 |
| **G25** | Replace Magic Numbers with Named Constants | Hide behind named constants the raw values that do not describe themselves. | `86400` → `SECONDS_PER_DAY`, `55` → `LINES_PER_PAGE`. Exceptions: `5280.0`, `* 8`, `* 2`, and `Math.PI` (because of faulty variants). The term also covers tokens: `7777` and `"John Doe"` in an `assertEquals`. | 300-301 |
| **G26** | Be Precise | Make each decision precisely, knowing the reason and the handling of exceptions. | First match ≠ unique match; floats for currency, judged almost criminal; locking if concurrency; `List` rather than `ArrayList`; neither all `protected` nor all public; check `null`s. Integers or `Money` class. | 301 |
| **G27** | Structure over Convention | Enforce a design decision by structure rather than by convention. | A hierarchy with abstract methods constrains more than a `switch` on a well-named enum: nobody is forced to rewrite the `switch` the same way, the base class forces the implementation. | 301 |
| **G28** | Encapsulate Conditionals | Extract a function that explains the intention of the conditional. | `if (shouldBeDeleted(timer))` rather than `if (timer.hasExpired() && !timer.isRecurrent())`. | 301 |
| **G29** | Avoid Negative Conditionals | Express conditions positively when possible. | `if (buffer.shouldCompact())` rather than `if (!buffer.shouldNotCompact())`. The negative is just a little harder to read. | 302 |
| **G30** | Functions Should Do One Thing | Split functions with several sections into functions that do one thing. | `pay()` loops, tests the payday and pays: three things. Extract `payIfNecessary` and `calculateAndDeliverPay`. Reference to "Do One Thing", p. 35. | 302 |
| **G31** | Hidden Temporal Couplings | Do not hide the mandatory order of calls; make it visible through arguments. | `MoogDiver`: saturate the gradient, reticulate the splines, dive. The corrected version passes results from one to the next. See the zoom. | 302-303 |
| **G32** | Don't Be Arbitrary | Have a reason for each structure, and let the structure communicate it. | `AliasLinkWidget.VariableExpandingWidgetRoot` nests a public class without need: public non-utility classes go at the top level of the package. An arbitrary structure invites others to change it. | 303-304 |
| **G33** | Encapsulate Boundary Conditions | Group boundary handling in a single place. | `level + 1` repeated twice in FIT; extract `int nextLevel = level + 1;`. Avoid scattering `+1`s and `-1`s. | 304 |
| **G34** | Functions Should Descend Only One Level of Abstraction | All statements of a function at the same level, one notch below the operation described by its name. | The hardest to interpret and follow. `HruleWidget.render` mixes the notion of size and HTML syntax. See the zoom. | 304-306 |
| **G35** | Keep Configurable Data at High Levels | Configuration constants known at the high level must not be buried in a low function. | `DEFAULT_PATH`, `DEFAULT_ROOT`, `DEFAULT_PORT`, `DEFAULT_VERSION_DAYS` at the top of `Arguments`, passed downward; no `if (arguments.port == 0) // use 80 by default` at the bottom of the system. | 306 |
| **G36** | Avoid Transitive Navigation | A module must know only its immediate collaborators. | `a.getB().getC().doSomething()` violates the *Law of Demeter* (the Pragmatic Programmers say "Writing Shy Code"). Prefer `myCollaborator.doSomething()`. | 306-307 |

### Zooms on multi-level entries

#### G1 — Mixing languages

The Java case is simple: a file can contain XML, HTML, YAML, JavaDoc, English and JavaScript. The JSP case is the real test: HTML, Java, tag library syntax, English comments, Javadoc, XML and JavaScript in the same file. Martin does not ask for the impossible — one language per file — he asks to **minimize the number and extent** of auxiliary languages.

The judgment is graduated: the mixture is at best confusing, at worst negligent. The rule is therefore not a prohibition but a direction, and the chapter says neither how to split a JSP, nor where to place JavaScript, nor which templating tool to use. It is a diagnostic entry, not a solution.

#### G2 — Obvious behavior and trust

The *Principle of Least Surprise* is not defined in the chapter; it is only illustrated by `DayDate.StringToDay`. The reasonable expectation concerns three things: translation of the full name, that of usual abbreviations, and case insensitivity. None is explicitly specified by the signature; all follow from the name.

The cost of a missing behavior is not functional but **epistemic**: readers and users can no longer trust their intuition about function names. They lose confidence in the author and must read implementation details. It is the same mechanism as G20 (the name must say what it does) and N7 (the name must state side effects): a name is a contract, and an unfulfilled contract forces one to check everything.

The practical difficulty is that "obvious" depends on the domain and the culture of the team. An agent cannot decide alone what is obvious for users of a business API; it can however point out the gap between the name and the cases actually handled.

#### G5 — Duplication: three forms, one remedy

The text distinguishes three forms in order of increasing subtlety:

1. **Identical blocks copied and pasted** — the visible case, to be replaced by simple methods.
2. **`switch/case` or `if/else` chains repeated** in several modules, always testing the same set of conditions — to be replaced by polymorphism.
3. **Modules with similar algorithms but no common lines** — still duplication, to be handled by `TEMPLATE METHOD` or `STRATEGY`.

Martin then broadens the thesis: most design patterns of the last fifteen years are known ways of eliminating duplication; Codd's normal forms do the same for database schemas; object orientation and structured programming are also strategies of organizing and eliminating duplication. The practical consequence is that G5 does not only authorize method extraction: it authorizes, and sometimes demands, a change of structure.

> "Every time you see duplication in the code, it represents a missed opportunity for abstraction." (p. 289)

#### G6 — `Stack.percentFull()`: the misplaced abstraction

The example is a `Stack` interface with `pop`, `push` and `percentFull`. The first two are at the right level; the third is not, because many stack implementations cannot know their fill level. It should live in a derived interface, `BoundedStack`.

The counter-argument — "just return zero for an unbounded stack" — is refused: no stack is truly unbounded, and checking `percentFull() < 50.0` does not protect against an `OutOfMemoryException`. Returning zero would be lying. The lesson goes beyond classes: the same split holds for source files, components and modules, and the separation must be **complete** — no implementation constant, variable or utility in the base class.

> "The point is that you cannot lie or fake your way out of a misplaced abstraction." (p. 291)

#### G7 — Base and derivatives: the criterion is deployment

The general rule is that the base class ignores the names of its derivatives. The exception is precise: a strictly fixed number of derivatives, selection code in the base, and joint deployment in the same JAR — the typical case being the finite state machine. Martin adds that, in this case, base and derivatives are tightly coupled and change together.

The operational criterion is therefore not inheritance but **deployment**: if the derivatives can leave in another JAR, the base must know nothing of them. This is what makes it possible to redeploy a component without touching the base, and hence to reduce the impact of a change. The text's formula — the impact of a change is thereby greatly diminished — holds as a test: if modifying a derivative forces rebuilding and redeploying the base, the coupling is real, even if hidden.

#### G8 and G13 — Exposed surface and the right owner

G8 deals with the **quantity** of information exposed; G13 with the **place** where it is declared. The two meet: a well-defined module has a small interface, and its elements live with their natural owner. Martin gives three informal criteria: fewer methods, fewer known variables, fewer instance fields. He adds `protected`, often multiplied for subclasses without real need.

G13 provides the examples that make the rule concrete: a general enum is not nested in a specific class, otherwise the whole application must know that class; a static function of general use is not declared in a particular class. The faulty mechanism is always the same — a placement chosen for the convenience of the moment, then forgotten. The remedy is a single question: which module is the natural owner of this symbol?

#### G14 — Feature Envy: the typical case and the exception

`HourlyPayCalculator.calculateWeeklyPay(HourlyEmployee e)` draws from `e` its rate, its tenths worked, calculates regular and overtime hours, and returns a `Money`. The method "envies" the scope of `HourlyEmployee`: it would like to be inside to access directly the data it manipulates. As a rule, this coupling exposes the internals of one class to another and must disappear.

The exception is instructive: `HourlyEmployeeReport.reportHours()` also reads `HourlyEmployee` data, and that is legitimate. Moving the report format into `HourlyEmployee` would couple the employee to the display format and violate several principles — note 7 cites SRP, OCP and Common Closure Principle. In other words, the criterion is not "who reads the data" but "where knowledge must live". A presentation object has the right to envy; a payroll calculator does not.

#### G17 — Where to place `PI`?

The example is deliberately modest, and that is what makes it useful. `PI` could go in `Math`, in `Trigonometry` or in `Circle`; Martin's answer is the reader's: where the trigonometric functions are declared. Likewise, `OVERTIME_RATE` belongs to `HourlyPayCalculator`, not to a general constants class.

The total-hours case is subtler, because it opposes two plausible locations. The calculation can be done at report time (`getTotalHours`) or at time card acceptance (`saveTimeCard`). The name arbitrates: only `getTotalHours` implies calculation. If performance imposes a running total, the name must say so — `computeRunningTotalOfHours` — so that the reader does not look for the calculation where it is not. The criterion of G17 is therefore **surprise**, not physical proximity of the code.

#### G21 — Understanding, not only passing

The text begins with an observation of practice: much bizarre code is written because nobody took the time to understand the algorithm, and `if`s and flags were piled up until "it works". Martin does not condemn this exploration — he calls it often necessary — but refuses to leave it as is: the quotation marks around "work" must disappear.

Note 10 specifies the distinction, and it is the most useful part of the entry: knowing **how** the code works is not knowing whether the algorithm **suits** the problem. One can legitimately be uncertain about the adequacy of an algorithm; one cannot be uncertain about what one's own code does. The way out of uncertainty is refactoring toward a form expressive enough for the operation to be obvious.

#### G22 — The logical dependency and Listing 17-1

The listing is present in the source (p. 298-299). `HourlyReporter` collects `LineItem`s and hands them to an `HourlyReportFormatter` every 55 lines (`PAGE_SIZE = 55`). The defect is that the page size belongs to the formatter, not to the report: `HourlyReporter` makes an **assumption** about what the formatter can handle. It is a logical dependency, doubled by a misplaced responsibility (G17).

The remedy is mechanical: add `getMaxPageSize()` to `HourlyReportFormatter` and call that method instead of the constant. The dependency becomes physical — visible in the signature and in the call — instead of being an implicit convention that only reading both classes reveals.

#### G23 — "ONE SWITCH" and the tension with chapter 6

Chapter 6 defends `switch` where adding functions is more likely than adding types. G23 does not forget it: it starts by acknowledging that the recommendation may seem strange. Its thesis is twofold: most people choose `switch` because it is the brute-force solution, not because it fits; and cases where functions are more volatile than types are relatively rare. Hence the formula: every `switch` must be suspect.

The operational rule is **ONE SWITCH**: at most one `switch` per selection type, and its cases must create the polymorphic objects that take over everywhere else. A second `switch` on the same type signals that the decision has not been converted into an object.

> "Every switch statement should be suspect." (p. 299)

#### G25 — The exceptions to magic numbers

The chapter is here more nuanced than its reputation. Three examples are explicitly exempted from a named constant: `feetWalked / 5280.0`, `hourlyRate * 8`, `radius * Math.PI * 2`. The reasoning is the reader's: `5280` is unique and universally recognized; `8` fits into a formula that reads well; `2` has no meaning to name. Adding `FEET_PER_MILE`, `WORK_HOURS_PER_DAY` and `TWO` would weigh down reading without clarifying anything.

`Math.PI` is the inverse exception, and instructive: the value is recognizable, but the risk of a typo is too great. The text cites a faulty variant, `3.1415927535890793`, which the eye corrects automatically so much does it resemble π. That is precisely why a single constant is needed: it also prevents `3.14`, `3.14159` and `3.142` from coexisting.

Finally, "magic number" covers any non-self-descriptive token. In `assertEquals(7777, Employee.find("John Doe").employeeNumber())`, both arguments are magic: the identifier and the name. The correction shows that the constant can carry business meaning (`HOURLY_EMPLOYEE_ID`, `HOURLY_EMPLOYEE_NAME`), not only a value.

#### G26 — Precision as decision

G26 is a list of concrete decisions, each with its precise alternative: first match versus verified uniqueness; float versus integer (or `Money` class) for currency; no lock versus locking; `ArrayList` versus `List`; default `protected` versus chosen visibility; `null` assumed versus `null` checked.

The text does not ask for perfection, it asks for awareness: knowing why the decision was made and how exceptions will be handled. The final formula is harsh: ambiguity and imprecision come either from disagreement or from laziness; in both cases, they must be eliminated.

> "Ambiguities and imprecision in code are either a result of disagreements or laziness." (p. 301)

The link with G3 is direct: an untested boundary is an imprecision, not only a forgotten test.

#### G30 — `pay()`: three things in a loop

The original version does three things in one body: it loops over employees, checks whether it is payday, and pays. The loop is one thing, the condition another, the payment a third. The corrected version keeps the loop in `pay()`, delegates the condition to `payIfNecessary(e)`, then the calculation and delivery to `calculateAndDeliverPay(e)`.

The interest is not length — the original code is short — but **nameability**: each step receives a name, and that name can be discussed, tested, replaced. This is the practical criterion of G30: if the sections of a function cannot be named without using "and", it does more than one thing. Note that the split produces three functions, two of them private, and does not change observable behavior.

#### G31 — The temporal "bucket brigade"

`MoogDiver.dive(reason)` calls `saturateGradient()`, `reticulateSplines()`, `diveForMoog(reason)`. The order is mandatory — reticulating unsatured splines throws `UnsaturatedGradientException` — but nothing in the code imposes it. Another programmer can call the three methods out of order, and the compiler will say nothing.

The correction passes results along: `Gradient gradient = saturateGradient()`, `List<Spline> splines = reticulateSplines(gradient)`, `diveForMoog(splines, reason)`. Each function produces what the next requires, so calling out of order becomes impossible. Martin concedes that this increases syntactic complexity, and accepts it: this complexity exposes the real temporal complexity. He leaves the instance fields in place, assumed necessary to private methods, but insists on keeping the arguments to make the coupling explicit.

#### G32 and G33 — Readable structure, named bounds

G32 does not ask for a particular structure: it asks that the structure **communicate its reason**. A public class nested in another without necessity (`AliasLinkWidget.VariableExpandingWidgetRoot`) forces unrelated classes to know `AliasLinkWidget`; the convention is to put it at the top level of the package. An arbitrary structure is not only ugly, it is unstable: others feel authorized to change it.

G33 is a special case of G10 and G19 applied to bounds. In FIT, `level + 1` appears twice — in the condition and in the call. The variable `nextLevel` does not merely shorten: it names the bound, makes it verifiable and prevents the two occurrences from diverging. The criterion: if a `+1` or a `-1` appears more than once, it deserves a name.

```java
int nextLevel = level + 1;
if (nextLevel < tags.length) {
    parts = new Parse(body, tags, nextLevel, offset + endTag);
    body = null;
}
```

#### G34 — Three versions of `HruleWidget.render`

The first version builds the tag by hand:

```java
StringBuffer html = new StringBuffer("<hr");
if (size > 0)
    html.append(" size=\"").append(size + 1).append("\"");
html.append(">");
return html.toString();
```

Two levels of abstraction mix there: the notion that a horizontal rule has a size, and the syntax of the `HR` tag. The second version introduces `HtmlTag` but leaves `""+(size+1)` in `render`: building the tag is separated, interpreting and formatting the size are not. The third extracts `hrSize(int height)` and renames the `size` field to `extraDashes`, which says its true nature.

It is this last separation that reveals a bug: the original code emitted `<hr>` without a closing slash, whereas `HtmlTag` already respected XHTML. An incidental lesson, explicitly drawn: splitting by levels of abstraction brings out cutting lines that the previous structure masked.

#### G36 — Transitive navigation and rigidity

`a.getB().getC().doSomething()` is not only a chain of calls: it is proof that the module knows the map of the system. The consequence is architectural. To interpose a `Q` object between `B` and `C`, one must find every occurrence of `a.getB().getC()` and rewrite it as `a.getB().getQ().getC()`. The more occurrences there are, the more rigid the architecture — not by choice, but because too many modules know too many things.

The remedy is for the immediate collaborator to offer the requested service: `myCollaborator.doSomething()`. Martin links the entry to the *Law of Demeter* and to the Pragmatic Programmers' expression, "Writing Shy Code". The link with G8 is clear: the less a module exposes, the less others can navigate through it.

## 5. Java (J1-J3) — p. 307-309

Three language-specific entries, two on imports and one on enums, the latter explicitly dated from Java 5. They read as coupling advice, not style.

| # | Name | Rule | Example / nuance | p. |
|---|---|---|---|---|
| **J1** | Avoid Long Import Lists by Using Wildcards | As soon as two classes from the same package are used, import the whole package. | `import package.*;` is a declared collaboration, not a hard dependency: the named class must exist, the package need not. Exceptions: name conflicts between packages (then qualify explicitly) and mock hunting in legacy code — rare case; IDEs convert wildcards to specific imports with one command. | 307 |
| **J2** | Don't Inherit Constants | Do not inherit from an interface to retrieve its constants. | `PayrollConstants` with `TENTHS_PER_WEEK` and `OVERTIME_RATE`, inherited by `Employee`: the constants are hidden at the top of the hierarchy. Replace with `import static PayrollConstants.*;`. | 307-308 |
| **J3** | Constants versus Enums | Use enums rather than `public static final int`. | The meaning of an `int` is lost, that of an enum is named. An enum can have methods and fields: `HourlyPayGrade` declares abstract `rate()` and one implementation per constant (`APPRENTICE` 1.0, `LEUTENANT_JOURNEYMAN` 1.2, `JOURNEYMAN` 1.5, `MASTER` 2.0). | 308-309 |

The typo `LEUTENANT_JOURNEYMAN` is in the source (p. 309); it is not a naming convention to reproduce.

**The thread of J1-J3 is coupling, not aesthetics.** A specific import creates a hard dependency: the class must exist at compile time. A package import only widens the name search path, so it does not create an equivalent dependency. That is why J1 prefers `import package.*;` from two classes used onward, and why the homonym exception is handled by explicit qualification rather than massive import.

J2 is a case of coupling by inheritance: `Employee implements PayrollConstants` brings constants up to the top of the hierarchy, where their origin becomes invisible from the leaves. The remedy — `import static PayrollConstants.*;` — keeps access without imposing an inheritance relation. J3 extends: a named enum carries its meaning, and can carry behavior, like `HourlyPayGrade.rate()`. The chapter does not discuss the cost of J1 on incremental builds, nor the conventions of modern IDEs, which have often reversed the preference.

## 6. Names (N1-N7) — p. 309-313

Seven entries that take up chapter 2 in short format. The guiding thread: a name is a design tool, not a label, and it must be re-evaluated when the meaning of the code drifts.

| # | Name | Rule | Example / nuance | p. |
|---|---|---|---|---|
| **N1** | Choose Descriptive Names | Take the time to choose a descriptive name, and re-evaluate its appropriateness as the software evolves. | The anonymous bowling (`x`, `q`, `z`, `kk`, `l`) becomes `score()`, `frame`, `isStrike(frame)`, `nextTwoBallsForStrike(frame)`. The named version is even less complete, and yet immediately comprehensible. | 309-310 |
| **N2** | Choose Names at the Appropriate Level of Abstraction | Do not name the implementation; name at the level of abstraction of the class or function. | `Modem.dial(String phoneNumber)` assumes a telephone modem; `connect(String connectionLocator)` covers cable, USB and the rest. | 311 |
| **N3** | Use Standard Nomenclature Where Possible | Rely on existing conventions: patterns, language, project vocabulary. | `AutoHangupModemDecorator` for a DECORATOR, `toString` in Java, and Eric Evans's *ubiquitous language* for the domain. | 311-312 |
| **N4** | Unambiguous Names | Choose names that remove ambiguity about what the function or variable does. | `doRename()` contains a call to `renamePage()`: the difference is invisible. `renamePageAndOptionallyAllReferences` is long, but called from a single place, and its explanatory value prevails. | 312 |
| **N5** | Use Long Names for Long Scopes | The length of the name follows the length of the scope. | `i` and `j` suit five lines (`for (int i=0; i<n; i++)`); replacing them with `rollCount` obscures. The longer the scope, the longer and more precise the name must be. | 312 |
| **N6** | Avoid Encodings | Do not encode the type or scope in the name. | `m_` or `f` prefixes, subsystem encodings like `vis_`: useless, distracting, redundant with modern tooling. The text speaks of "Hungarian pollution" of names. | 312-313 |
| **N7** | Names Should Describe Side-Effects | The name must describe everything the function, variable or class does or is. | `getOos()` creates the `ObjectOutputStream` if it does not exist: the name hides a side effect. `createOrReturnOos` says it. | 313 |

> "Names in software are 90 percent of what make software readable." (p. 309)

**N1 is the longest and most convincing example of the chapter.** The anonymous bowling program (`x`, `q`, `z`, `kk`, `l`) is replaced by a named version that is *less complete* and yet immediately readable. Martin draws a strong thesis from it: well-chosen names add a layer of description to the structure of the code, to the point that one can infer the implementation of the called functions (`isStrike`) before reading them. It is an argument of predictability, not elegance.

N5 corrects the opposite excess: brevity is a virtue in a small scope. `i` in a five-line loop is perfect; `rollCount` adds noise. The rule is relative to the distance between declaration and use, which makes it incompatible with any fixed minimum length. N6 targets encodings (`m_`, `f`, `vis_`) that tooling makes redundant; N7 recalls that a name must cover side effects, not only the main action.

## 7. Tests (T1-T9) — p. 313-314

Nine entries, none of which defines how to write a test: all bear on **coverage**, **detection** and **speed**. They overlap chapter 9 without citing it.

| # | Name | Rule | Example / nuance | p. |
|---|---|---|---|---|
| **T1** | Insufficient Tests | Test everything that can break. | "It looks sufficient" is not a metric. A suite is insufficient as long as a condition is not explored or a calculation validated. | 313 |
| **T2** | Use a Coverage Tool! | Use a coverage tool to reveal holes. | The IDE marks covered lines in green, others in red; unexercised `if` and `catch` bodies become visible. | 313 |
| **T3** | Don't Skip Trivial Tests | Write trivial tests too. | Easy to write, and their documentary value exceeds their cost. | 313 |
| **T4** | An Ignored Test Is a Question about an Ambiguity | An ignored test is a question about an ambiguity in requirements. | Commented test or `@Ignore` depending on whether the ambiguity concerns something that would compile or not. | 313 |
| **T5** | Test Boundary Conditions | Test bounds specially. | The middle of an algorithm is often right, boundaries poorly judged. | 314 |
| **T6** | Exhaustively Test Near Bugs | Test exhaustively around a found bug. | Bugs cluster: the found bug is rarely alone. | 314 |
| **T7** | Patterns of Failure Are Revealing | Read failure patterns, not only failures. | All tests with an input longer than five characters fail? All negative second arguments fail? See the `SerialDate` example, p. 267. | 314 |
| **T8** | Test Coverage Patterns Can Be Revealing | Also read what the **passing** tests execute. | The coverage pattern of green tests illuminates the cause of red tests. | 314 |
| **T9** | Tests Should Be Fast | Keep tests fast. | Under pressure, it is the slow tests that disappear from the suite. | 314 |

> "Bugs tend to congregate." (p. 314)

> "A slow test is a test that won't get run." (p. 314)

T2 sets no threshold, and neither does T1: the chapter prescribes completeness of conditions, not a percentage. This absence is consistent with the conclusion, but it makes the two entries inoperative without human judgment.

**T4 is the only entry that treats the test as a question document.** When requirements are ambiguous, the ignored (or commented) test materializes the question; the choice between `@Ignore` and comment depends on the nature of the ambiguity — if it prevents compilation, one must comment, otherwise `@Ignore` suffices. The test is therefore not only a verifier: it is a place where uncertainty is recorded.

**T7 and T8 are read together.** T7 looks at failures and seeks a pattern (input size, sign, limit value); T8 looks at the coverage of passing tests to understand why others fail. Both assume an ordered and complete suite, which refers back to T1. The chapter mentions neither TDD, nor F.I.R.S.T., nor chapter 9: the entries are self-contained and brief, sometimes at the cost of a link with the rest of the book.

**T1 and T2: completeness, not the number.** T1 does not ask for "many tests" but that every explorable condition be explored and every calculation validated; the difficulty is that "explorable" is not defined. T2 brings the only concrete instrument of the chapter: the coverage tool, which makes visible `if` and `catch` bodies never executed. No threshold is given, and that is consistent: coverage reveals holes, it does not prove correctness. Code covered at 100% may never have been tested on its bounds (T5).

## 8. Conclusion (p. 314)

The conclusion disarms the objection the catalog itself raises: the list is not complete, and Martin doubts it ever can be. It is not a defect, because completeness is not the goal. What the list does is **imply a system of values** — and that system has been the subject of the whole book.

The final thesis is anti-prescriptive: clean code is not written by following a set of rules, and one does not become a craftsman by learning a list of heuristics. Professionalism and craftsmanship come from values that produce disciplines. In other words, the 66 entries are the **symptoms** of a system of values, not the system itself: applied without the values, they become a conformity checklist, exactly what the chapter refuses.

> "Clean code is not written by following a set of rules." (p. 314)

**The system of values is not enumerated.** Martin asserts that the list implies a system of values, that this system has been the subject of the book, and that professionalism comes from values that produce disciplines. But he does not give the list of these values in the chapter. The reader must reconstruct them from the entries: care for the reader, refusal of duplication, honesty of abstraction, preference for structure, respect for team conventions. It is an effective rhetorical conclusion, and deliberately non-operational.

**A consequence for using the catalog.** If the entries are symptoms and not rules, then mechanical conformity is not a success criterion. Code that satisfies the 66 entries can remain bad — the chapter does not claim otherwise. Conversely, code that violates several can be good if the violations are justified and understood. This is exactly the difference between a heuristic and a standard.

The bibliography (p. 315) lists seven references: `[Refactoring]`, `[PRAG]`, `[GOF]`, `[Beck97]`, `[Beck07]`, `[PPP]`, `[DDD]`. The source layout is degraded for `[PPP]` — the publisher and year are detached from the title, and the `[DDD]` entry interposes itself — but the content is reconstructed unambiguously. All are cited in footnotes in the body of the chapter, but none is developed there.

---

## What the chapter does not say

**No metric, no threshold.** No maximum number of arguments beyond "more than three is very doubtful", no function size, no coverage percentage, no duration for T9, no number of tests. The catalog is qualitative from end to end, and the few figures it contains (`55`, `400`, `1.5`, `5280`) are examples, not standards.

**No prioritization.** The entries are flat, in an order that roughly follows the chapters. The only hierarchy is local to G5. The chapter does not say whether duplication is worth more than an obsolete comment, nor whether G6 costs more than C1. A reader looking for "where to start" will find no answer.

**No false-positive criterion.** The exceptions are scattered in the text (G7, G14, G18, G23, G25, J1), never gathered into admissibility rules. Nothing indicates how to distinguish real duplication from a coincidence of form, nor a legitimate `switch` from a lazy `switch`, except the reader's judgment.

**No detection method.** The catalog names smells, it does not provide a tool, metric or query to find them. T2 refers to a coverage tool, without name or threshold. Nothing on static analysis, linters, automated review, complexity metrics.

**Nothing on cost or schedule.** The chapter never says how much time a refactoring takes, nor how to arbitrate against a deadline, nor how to sell the correction to management. G24 assumes a mature team; E1 and E2 assume an organization that invests in tooling. None of these hypotheses is discussed.

**Nothing on large-scale legacy.** C5 and F4 refer to the VCS as a safety net, which assumes a clean history and a right to delete. G1 recommends a single language per file without treating JSPs, templates or generated code as structural cases. No entry addresses progressive migration, strangler patterns, or code that cannot be deleted because an external caller depends on it.

**Nothing on languages other than Java.** The "Java" entries are explicitly local; but G18 (static), G23 (polymorphism), J3 (enums) and part of N3 (`toString`) are formulated in Java terms. The chapter does not say what transposes to a functional language, a prototype-based language or a DSL.

**Nothing on empirical observation.** The argument is the author's experience — he compiled the list while going through several programs — not a study. The Chernobyl anecdote (G4) is rhetorical. The sentence on 90% (N1) is unsourced. It is not a weakness in itself, but it forbids presenting the catalog as proof.

**Nothing on completeness, which is accepted.** The chapter says it itself: the list probably cannot be complete. It must therefore be read as an open set, not as a standard to saturate.

**No definition of smell.** Fowler is quoted at the opening, but the chapter never defines what a smell is, nor distinguishes a design smell from a code smell. The reader must infer the definition from usage: a gap between what the code shows and what it should show.

**No example test for T1-T9.** The Tests entries, like Environment and Functions, are illustrated by no listing. T2 refers to a tool without naming it, T7 to an example located on p. 267, but no test code is reproduced. The chapter assumes reading chapter 9.

**No architecture.** G36 touches architectural rigidity, G7 deployment by JAR, but the catalog remains at the code and module level. Nothing on layers, services, context boundaries, dependencies between systems. An architecture audit cannot rely on this chapter alone.

**No case of conflict between entries.** The text acknowledges local exceptions, never global contradictions: what to do if G5 (extract) and G30 (one thing) push in opposite directions? If G8 (hide) and G36 (immediate collaborator) contradict each other on the API to expose? These trade-offs are left to the reader.

**Nothing on measuring the effect.** No entry says how to verify that a correction improved things: no before/after metric, no definition of success, no feedback. The catalog is a diagnostic language, not an evaluation protocol.

## Agent reading

**Sort before correcting.** Not all entries cost the same. A useful sort, based on the text and not on the catalog, separates three families:

| Family | Entries | Why |
|---|---|---|
| **Structural** | G5, G6, G7, G14, G22, G23, G26, G27, G30, G31, G34, G36 | The remedy changes boundaries or dependencies; high cost, durable benefit, risk of regression. |
| **Local** | C1-C5, F1-F4, G9-G13, G15, G16, G19, G20, G25, G28, G29, G33, N1-N7 | The remedy is mechanical and reversible; good candidate for a cleanup pass. |
| **Tests and environment** | E1, E2, T1-T9 | The remedy bears on the test suite or tooling: coverage, speed, execution in one command. An agent alone cannot handle it. |

This table is a reading convenience, not a hierarchy from the book. It serves to avoid the most frequent error: proposing a renaming (N1) where the problem is a misplaced abstraction (G6), or the reverse.

**The minimal gesture, then the citation.** For each observation, the agent should produce: the entry, the page, the localized symptom, the minimal remedy, and what remains to be decided. "G30, p. 302: `pay()` does three things; extract `payIfNecessary` and `calculateAndDeliverPay`" is actionable. "This code is not clean" is not. The page anchored in the book allows a human to verify the interpretation.

**Do not confuse smell and violation.** The text gives explicit counterexamples that an overzealous agent will turn into imaginary debt:

- **G14**: a report object has the right to read employee data; moving the format into the employee would be worse.
- **G23**: a single `switch` that creates polymorphic objects complies with ONE SWITCH; removing it in the name of polymorphism would be a regression.
- **G25**: `5280.0`, `* 8`, `* 2` and `Math.PI` are named exceptions; replacing them with constants adds noise.
- **G18**: `Math.max` is the right static; the heuristic does not ask to make everything non-static.
- **J1**: two homonymous classes from different packages require explicit imports.
- **G7**: a hierarchy with a fixed number of derivatives, deployed in the same JAR, is the planned exception.
- **G2**: "obvious" depends on the domain and the culture of the team; the agent cannot decide alone what is obvious for users.

**Frequent false positives, to investigate before reporting.** A three-line duplication in two tests is not necessarily G5; two similar algorithms without common lines are, but the remedy (`TEMPLATE METHOD`, `STRATEGY`) is a design decision, not an automatic extraction. A long name (N5) is not a defect in a long scope. A comment that explains a non-obvious *why* is neither C3 nor C4. A `catch` that seems impossible may be a defensive entry point (G9 applies only to actually unreachable code). A `getOos()` that creates the object may be an accepted cache — but then N7 requires naming it.

**Triage example on a diff.** Let the following fragment be typical of a rushed addition:

```java
// last modified: 2023-11-02, author: JV
public int m_otCalc(Employee e, boolean flag) {
    int i = e.getTenthsWorked();
    if (flag)
        return i * e.getTenthRate()
             + (int) Math.round(0.5 * e.getTenthRate() * Math.max(0, i - 400));
    return i * e.getTenthRate();
}
```

Five findings, in the order I would investigate them:

| Finding | Entry | Why this rank |
|---|---|---|
| The method calls `getTenthRate()` three times and manipulates `Employee` from outside | G14 | Structural: the method is in the wrong place; moving it also settles the name. |
| `flag` selects two behaviors | F3, G15 | Structural: splitting into two methods removes the boolean and the duplication of the base calculation. |
| `400` and `0.5` in plain text | G25 | Local, but linked to the split: the constants will appear in the extracted methods. |
| `m_otCalc` | N6, G16 | Local: rename after the split, not before. |
| The header comment | C1 | Local and independent: remove, the VCS and the ticket suffice. |

The important point is the order: renaming first (`m_otCalc` → `calculateOvertimePay`) would force renaming twice if the split changes the nature of the method. The practical rule is to handle **boundary** changes before **surface** changes. The comment, for its part, can leave immediately: it does not depend on any decision.

**When to report nothing.** A three-line diff that adds a defensive `if`, an additional test or a named constant does not call for an audit. The catalog is meant for code that will be reviewed and modified, not for every write. Reporting twelve entries on a ten-line function produces the same effect as no reporting: the author stops listening. Better one well-supported structural entry than six local entries.

**What an agent must refuse to do without human validation.** Deleting "dead" code (F4, G9) without checking reflective calls, entry points, tests and external consumers. Renaming a public API in the name of N4 or N1 without checking callers. Changing a `switch` into a hierarchy (G23) without behavior tests. Extracting an abstraction (G5, G6) before the change is real: the book itself warns that a premature abstraction costs more than it brings. Reorganizing a package (G13, G32) without measuring the impact on builds.

**Suggested prioritization, in the absence of hierarchy in the book.** First what blocks feedback: E1, E2, T9 (if tests do not run fast, nothing else holds). Then what propagates change: G5, G6, G7, G22, G23, G36. Then what misleads the reader: G2, G16, G20, N1-N4, C2, C3. Finally hygiene: C1, C5, G9, G12, G13, G25, G28, G29. This sequence is a reasoned extrapolation, not a prescription of the chapter — it must be announced as such in a report.

**The blind spot to point out.** An audit based on this chapter can name smells, cite a page and propose a local remedy. It cannot conclude on real coverage (T1, T2), the speed of the suite (T9), the cost of a structural refactoring, nor the legitimacy of an abstraction in a domain it does not know (G2, G6, G14). These judgments require the project context. The catalog provides the vocabulary of discussion, not the decision.
