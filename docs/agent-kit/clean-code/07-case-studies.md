# Chapters 14 to 16 — Three case studies (p. 193-284)

These three chapters abandon the catalog of principles to show work in progress. Martin refactors three codes of very different nature: a module he has just written and which has rotted (`Args`), a module of a famous framework already clean (`ComparisonCompactor` from JUnit), and a class from an open-source library judged "good" but poorly tested (`SerialDate`). The common thread is not a technique but a work regime: having tests, advancing by micro-changes that keep the system green, and accepting to pass through ugly intermediate states. The three studies also show three different failures of this regime: the temptation to pile up features, the temptation to be too clever, and the temptation to rewrite a public API. Finally, they document an asymmetry that the previous chapters left implicit: what authorizes refactoring is not talent, it is test coverage — and when it is missing, one must start by writing it.

## Landmarks

| Section | Pages |
|---|---|
| Ch. 14: opening, usage example (Listing 14-1) | 193-194 |
| Args Implementation (Listings 14-2 to 14-7) | 194-200 |
| How Did I Do This? | 200-201 |
| Args: The Rough Draft (Listings 14-8 to 14-10) | 201-212 |
| So I Stopped; On Incrementalism (Listing 14-11) | 212-214 |
| String Arguments: migration to `ArgumentMarshaler` | 214-225 |
| Args.java (After first refactoring) (Listing 14-12) | 226-231 |
| Iterator, abstract `set`, removal of the type-case | 231-237 |
| Adding the `double` type, then `ArgsException` | 237-242 |
| Tests and final version (Listings 14-13 to 14-16) | 242-249 |
| Partitioning, SRP, conclusion | 250 |
| Ch. 15: JUnit, `ComparisonCompactor`, tests (Listing 15-1) | 251-254 |
| Original code (Listing 15-2) and "defactored" counterexample (15-3) | 254-257 |
| Successive refactorings (15-4 intermediate, 15-5 final) | 257-265 |
| Ch. 16: First, Make It Work | 267-270 |
| Then Make It Right: comments, name, enums, factory | 270-275 |
| Then Make It Right: tables, enums, methods, date algebra | 275-282 |
| Final pass, coverage, conclusion | 283-284 |

Page 266 is blank. **No figure** in these three chapters: only listings. Chapter 14 contains sixteen, chapter 15 five, chapter 16 no numbered listing — it constantly refers to appendix B (`Listing B-1` to `B-16`, p. 349-405), **absent from this volume of pages**. One therefore sees of `SerialDate` only fragments quoted in the course of the text, located by line numbers.

#### Caveats on the listings

Several listings are materially damaged in the source, and this must be said before commenting on them:

- **Listing 14-2** (p. 194-196): braces are shifted. An isolated opening brace precedes `parseArgumentStrings`, and the closings of `parseArgumentCharacter`, `has`, `nextArgument` and the `getXXX` have disappeared. The code as printed does not compile.
- **Listings 14-8 to 14-12**: same symptom, with series of orphan braces at the end of the listing (p. 205, 212, 231). The method bodies are nevertheless readable.
- **Listing 14-16** (p. 247-249): truncated, and deliberately imperfect — Martin specifies on p. 250 that it remains "within reach" of the final solution and leaves the last transformations to the reader.
- **Listing 14-13** (p. 243): `testInvalidArgumentFormat` expects `ErrorCode.INVALID_FORMAT`, whereas Listing 14-7 (p. 200) named the constant `INVALID_ARGUMENT_FORMAT` and Listing 14-15 (p. 247) indeed uses `INVALID_FORMAT`. It is a version drift between listings, not a subtlety.
- **p. 238**: `testInvalidDouble` checks `args.getInt('x')` on an argument declared `##` — probably a copy-paste from `testInvalidInteger`.
- **Listing 15-3**: the printed title is "ComparisonCompator" instead of `ComparisonCompactor` (typo).
- **p. 261**: `suffixOverlapsPrefix` uses `prefixLength` whereas the variable is still called `prefixIndex` at this stage; **p. 277**: `WEDNESDAY(Calendar.WEDNESDAY),s`. Printing/OCR artifacts, without conceptual scope.

---

## Chapter 14 — Successive Refinement (p. 193-250)

### 14.1 The context: an argument parser in Java

`Args` is built with a schema and the `String[]` array of `main`, then queried by type (Listing 14-1, p. 194). The schema `"l,p#,d*"` declares a boolean `-l`, an integer `-p`, a string `-d`. The suffixes are the real language of the module: nothing = boolean, `*` = string, `#` = integer, `##` = double, `[*]` = string array. If the schema or the command line are invalid, the constructor throws `ArgsException`, whose `errorMessage()` provides a ready-to-display text.

The contract is deliberately narrow: one exception at construction, accessors afterwards. It is this contract that the refactoring must preserve, and it is what makes the exercise measurable.

### 14.2 The endpoint presented as a starting point (p. 194-200)

The chapter first presents the **final** code (Listing 14-2), with this instruction: "Please read it very carefully. I worked hard on the style and structure" (p. 194). The structure comes down to three fields:

| Field | Role |
|---|---|
| `Map<Character, ArgumentMarshaler> marshalers` | associates each schema letter with an object that knows how to store and return a value |
| `Set<Character> argsFound` | remembers the letters actually encountered, for `has()` |
| `ListIterator<String> currentArgument` | shared cursor over the arguments, consumed by the marshalers that expect a value |

Parsing happens in two steps. `parseSchema` splits on the comma and delegates to `parseSchemaElement`, which reads the first character, validates that it is a letter, then chooses the implementation from the suffix. `parseArgumentStrings` advances over the list; as soon as an argument does not start with `-`, it calls `previous()` then **stops**. This detail is an uncommented design decision: everything after the first positional argument is ignored.

`ArgumentMarshaler` (Listing 14-3, p. 197) is a one-method interface, `void set(Iterator<String> currentArgument)`. Each implementation (boolean, string, integer) carries its value in a private field and exposes a `static getValue(ArgumentMarshaler am)` that tests `instanceof` and returns a default value (`false`, `""`, `0`) if the marshaler is null or of the wrong type. The `double` and `String[]` types are announced as left as an exercise to the reader (p. 198).

`ArgsException` (Listing 14-7, p. 198-200) carries three fields — `errorArgumentId`, `errorParameter`, `errorCode` — an `ErrorCode` enum with nine values, and above all the `switch` of `errorMessage()` that centralizes all the texts. This is where the compromise Martin will discuss on p. 250 resides.

Martin's commentary on this listing is twofold. First a remark on the language: he is surprised by the amount of code needed to flesh out such a simple concept (p. 200), with a footnote admitting a Ruby rewrite seven times shorter and of slightly better structure. Then an extensibility criterion: adding a date or complex number type would require only a new derivative, a `getXXX`, a `case` in `parseSchemaElement`, an error code and a message.

### 14.3 The method: "dirty code first" (p. 200-201)

The section *How Did I Do This?* is the methodological key to the chapter. Martin rejects the myth of one-pass writing:

> "To write clean code, you must first write dirty code and then clean it." (p. 200)

He extends the metaphor of the schoolchild's draft — first draft, second draft, successive drafts — and adds that programming is closer to craft than to science. The diagnosis of beginners is severe: they believe the primary objective is that the program works, then move on leaving the code in the state where it finished working. Verdict: "Most seasoned programmers know that this is professional suicide" (p. 201).

What the chapter **shows** next is more interesting than what it asserts: it exhibits the draft itself, and exhibits it in its most advanced state — hence the ugliest.

### 14.4 The rough draft (p. 201-212)

Listing 14-8 is a monolithic `Args` class. Inventory of the damage:

| Symptom | Manifestation |
|---|---|
| Plethoric instance variables | schema, `args`, `valid`, `unexpectedArguments` (`TreeSet`), three `Map`s by type, `argsFound`, `currentArgument` (integer index), `errorArgumentId`, `errorParameter = "TILT"`, `errorCode` |
| Duplication by type | `booleanArgs`, `stringArgs`, `intArgs` + `isBooleanArg`/`isStringArg`/`isIntArg` + `setBooleanArg`/`setStringArg`/`setIntArg` |
| Empty private exception | `private class ArgsException extends Exception {}` — a signal, not information |
| Swallowed exception | `parse()` surrounds `parseArguments()` with `catch (ArgsException e) {}` and returns `valid` |
| Errors in global state | `valid = false`, `errorArgumentId`, `errorCode` written from the setters |
| Textual sentinel | `"TILT"` as default error parameter; `throw new Exception("TILT: Should not get here.")` |
| Manual indexing | `currentArgument++` then `args[currentArgument]`, with `ArrayIndexOutOfBoundsException` as safeguard |
| Defensive accessors | `falseIfNull`, `zeroIfNull`, `blankIfNull` |

Martin himself describes the thing as "a festering pile" (p. 206) and accepts responsibility: he *wanted* to keep order, the names and a rough structure prove it, but he acknowledges having let the problem escape him.

Two earlier listings serve as genealogical proof. Listing 14-9 (booleans only version) is compact and readable: a `Map<Character, Boolean>`, a counter, a `TreeSet` of unknowns. Listing 14-10 (booleans + strings) adds a `Map`, a cursor, an `ErrorCode` with two values, and already the error `switch`. Martin's conclusion: it is the addition of the integer type that made the pile ferment (p. 212). The point is not anecdotal, it is a law of evolution: the marginal cost of a type is not linear, it grows with the number of insertion points.

### 14.5 Stopping (p. 212)

This is the most instructive moment of the chapter. Martin still has two types to add. He could continue: it would work. He stops anyway, because he foresees that the result would be a mess too large to catch up.

The diagnosis is formulated as a rule of three: each argument type requires code in **three places** — (1) parsing the schema element to choose the `HashMap`, (2) parsing the command line and converting to the real type, (3) a `getXXX` to return the typed value. The conclusion is a reasoning by pattern:

> "Many different types, all with similar methods—that sounds like a class to me." (p. 212)

Hence `ArgumentMarshaler`. Note the chronology: the abstraction is born from an observation on the *repetition of insertion points*, not from an abstract intuition about polymorphism. It is a reusable criterion: when a new special case forces N scattered modifications, the seam is there.

### 14.6 On Incrementalism (p. 212-214)

The section begins with a warning contrary to the spirit of the times:

> "One of the best ways to ruin a program is to make massive changes to its structure in the name of improvement." (p. 212)

The remedy is TDD, not as a testing dogma but as a **discipline of continuity**: it forbids any modification that breaks the system (p. 213). Martin had, he says, a JUnit unit test suite *and* a FitNesse acceptance suite, written while he was building the pile. It is this double suite that makes the rest of the chapter possible.

The first step is deliberately inert: add at the end of the file the `ArgumentMarshaler` skeleton with three empty subclasses (Listing 14-11, p. 213). No test can break. Then change the type of the boolean `Map` from `Boolean` to `ArgumentMarshaler` — the simplest possible modification, the one that breaks the least.

### 14.7 The failure and its repair (p. 214)

This micro-change breaks tests. `getBoolean` did `falseIfNull(booleanArgs.get(arg).getBoolean())`; `booleanArgs.get('y')` now returns `null`, so the `.getBoolean()` call throws a `NullPointerException` **before** `falseIfNull` can be used. The lesson is explicitly drawn: the safeguard did not protect the right object.

The repair is told in four micro-steps, and this is where the chapter is most honest about the real mechanics:

1. remove `falseIfNull`, now useless — the tests still fail *in the same way*, which confirms that no new error has been introduced;
2. split into two lines with a local variable `argumentMarshaler`;
3. shorten to `am` because the long name is redundant and clutters [N5];
4. add the null test: `am != null && am.getBoolean()`.

The methodological point is in step 1: a test that fails **identically** after a removal is positive information. It is a use of red as an instrument of measurement, not only as an alarm signal.

### 14.8 The migration, type by type (p. 214-231)

Pages 214 to 225 unfold the same sequence three times (boolean, string, integer), then factor it. The table below gives the logic, not the exhaustive chronology — Martin speaks of a very large quantity of tiny changes.

| Step | Problem | Gesture | Page |
|---|---|---|---|
| 1 | Three typed `Map`s, three families of setters | Have `ArgumentMarshaler` carry the value; start with booleans | 213-214 |
| 2 | NPE on `getBoolean` of an absent argument | Move the null test to the marshaler, remove `falseIfNull` | 214 |
| 3 | Behavior duplicated in the base type | Accumulate `setString`/`getString` then `setInteger`/`getInteger` in `ArgumentMarshaler` | 215-216 |
| 4 | Catch-all base class | Make `set(String)` abstract, implement it in the derivatives, remove the old one | 217 |
| 5 | `get()` must return different types | Return `Object` and cast at the caller; cast = accepted ugliness | 218 |
| 6 | Three `Map`s + three `instanceof` | Add a single `marshalers` `Map`, migrate the `isXxxArg` one by one, then inline them | 221-222 |
| 7 | Error handling exploded in the setters | Group the `try/catch` in `setArgument` | 223 |
| 8 | `getBoolean` must tolerate the wrong type | Add `catch (ClassCastException)` — revealed by FitNesse, not by JUnit | 224 |
| 9 | Three `Map`s now dead | Remove them one by one, after migrating each usage | 224-225 |
| 10 | Three `parseXxxSchemaElement` emptied | Inline them in `parseSchemaElement` | 225 |
| 11 | `setIntArg` needs `args` **and** `currentArgument` | Pass a single `Iterator<String>` rather than two parameters [F1] | 231 |
| 12 | Type-case in `setArgument` [G23] | Move the setters into the derivatives, via abstract `set(Iterator)` | 232-236 |
| 13 | Stateless abstract class | Turn `ArgumentMarshaler` into an interface | 237 |

Three episodes deserve to be isolated.

**The missing test (p. 224).** The `ClassCastException` appears only because the FitNesse tests checked that a `getBoolean` on a non-boolean argument returns `false`. The unit tests did not check it — and Martin had run only the unit tests. He draws a process correction from it: add a unit test that invokes all the FitNesse tests (note 2, p. 224). It is the most useful admission of the chapter: coverage is not a property of the code, it is a property of the suite, and two suites can cover different contracts.

**The iterator passed for nothing (p. 233).** `setBooleanArg` receives an `Iterator` it has no need for. Justification: `setIntArg` and `setStringArg` will need it, and the uniqueness of the abstract signature requires aligning it. Martin notes that putting things in place in order to remove them later is common in refactoring. Hence the image:

> "Refactoring is a lot like solving a Rubik's cube." (p. 233)

**The type-case (p. 231-236).** After the first refactoring, Martin judges the result "a bit disappointing" (p. 231): the variables are still at the top, `setArgument` contains a chain of `instanceof`, the setters are ugly, error handling weighs. One must note this moment: the refactoring produced an *insufficient* improvement, and the chapter does not hide it. Removing the `if/else` is done by first moving error handling out of the `if`, then deploying the setters one by one into the derivatives, removing `setBooleanArg` as soon as it becomes useless, then unifying the three branches (`m.set(currentArgument)`) — the "coup de grâce" of the type-case (p. 236).

### 14.9 Adding a type, measuring the abstraction (p. 237-239)

The test of the abstraction is simple: add `double`. Martin proceeds in TDD order — test first (`testSimpleDoublePresent`), then detection of `##` in `parseSchemaElement`, then `DoubleArgumentMarshaler`, then `ErrorCode`, then `getDouble`, then error tests (`testInvalidDouble`, `testMissingDouble`). The cost matches the promise of p. 200: a derivative, a getter, a branch, two error codes. It is the empirical validation of the design, and the only place in the chapter where extensibility is *measured* rather than asserted.

### 14.10 Separating the exception (p. 239-249)

Diagnosis: the exception code is ugly and does not belong to the `Args` class, and the module moreover leaks `ParseException`, which is not its own (p. 239). Gesture: create `ArgsException` in its own module, move `ErrorCode` and all formatting there, and let only this type leak. Announced cost: about thirty micro-steps, tests green between each (p. 242).

The result (Listings 14-13 to 14-16) includes the test suite (`ArgsTest`, 15 cases), the message tests (`ArgsExceptionTest`, 6 cases), the exception and the slimmed-down `Args` class. `parse()` no longer returns a boolean: it throws. `parseElement` throws `UNEXPECTED_ARGUMENT` instead of accumulating in a `TreeSet`. `setArgument` attaches the argument identifier to the exception (`e.setErrorArgumentId(argChar)`) instead of dirtying the state of `Args`. The getters keep their cast `try/catch` with default value — the residual ugliness is localized and accepted.

### 14.11 Assessment of chapter 14

What is gained: one `Map` instead of three, a type-case removed, a single named exception, an extension at constant cost, and above all a balance of changes dominated by deletions (p. 250). The generalizing formula:

> "Much of good software design is simply about partitioning" (p. 250)

What remains imperfect, and which Martin himself points out:

- `errorMessage()` in `ArgsException` violates SRP (message formatting is not error detection), and Martin decides: it is an accepted compromise (p. 250). Users who want other texts will have to rewrite it.
- The getters keep `ClassCastException` `catch`es with default values: a silent contract, never discussed.
- `nextArgument()` and `usage()` remain marginal public methods, not covered by the tests shown.
- The final listing (14-16) is incomplete: the reader must finish the work.
- The decision to stop parsing at the first argument not prefixed with `-` is neither commented nor tested.
- No time measurement is given, except indirectly by the number of steps.

The theoretical conclusion goes far beyond the case:

> "It is not enough for code to work." (p. 250)

The reasoning is economic and cumulative: a bad schedule can be redone, a bad requirement redefined, a bad team dynamic repaired, but bad code rots and ferments, becoming a permanent burden. The practical corollary is an argument of temporality: cleaning a mess from the morning in the afternoon is easy; cleaning a five-minute-old mess is trivial. Hence the final injunction: never let rot set in.

---

## Chapter 15 — JUnit Internals (p. 251-266)

### 15.1 The context and the starting point

`ComparisonCompactor` solves a narrow problem: when two strings differ, produce a message that makes the difference visible with context. `ABCDE` against `ABXDE` must give `<...B[X]D...>`: brackets around the delta, ellipses when context is cut, configurable context length.

The chapter starts with the tests (Listing 15-1, p. 252-254), and the instruction is twofold: understand the requirement, but also **criticize the test structure**. The suite covers nineteen cases: absent message, common prefix, common suffix, identical strings, zero context, overlaps (including the case where the expected is longer than the actual and vice versa), `null` expected, `null` actual, and a historical case `testBug609972` on `"S&P500"` against `"0"` with a context of 10.

Martin announces 100% coverage measured by coverage analysis — every line, every `if`, every loop executed by the tests (p. 254) — and draws explicit respect for the authors' work from it. It is not a general rule he states, but the use he makes of coverage here: it grounds confidence before any style criticism.

### 15.2 The code (p. 254-256)

Listing 15-2 fits in a class with five `f`-prefixed fields (`fContextLength`, `fExpected`, `fActual`, `fPrefix`, `fSuffix`), three constants (`ELLIPSIS`, `DELTA_END`, `DELTA_START`) and seven methods:

- `compact(String message)`: if one of the strings is null or if they are equal, format directly; otherwise compute common prefix and suffix, compact both strings, format.
- `compactString(String source)`: bracket the delta, prefix with the left context and suffix with the right context, with `...` if text is omitted.
- `findCommonPrefix`, `findCommonSuffix`: index loops, the second stopping at the prefix.
- `computeCommonPrefix`, `computeCommonSuffix`: context extracts, with long expressions and scattered `+1`s.
- `areStringsEqual`: an `equals`.

The judgment is nuanced: there are long expressions and strange `+1`s (p. 256), but the whole is good. To prove it, Martin exhibits a **hypothetical counterexample** (Listing 15-3, p. 256-257): the same logic written in degraded style — `ctxt`, `s1`, `s2`, `pfx`, `sfx`, loops inlined in `compact`, `"...":""` duplicated. This listing is not JUnit code: it is an argument by contrast, and must be read as such. The message: the original code has already made the structuring choices; what remains is polish.

### 15.3 The sequence of transformations

The pretext is the Boy Scout Rule: leave the module cleaner than you found it, even if it was already clean.

| Step | Problem | Gesture | Page |
|---|---|---|---|
| 1 | `f` prefix of fields | Remove the scope encoding, now redundant [N6] | 257 |
| 2 | Conditional not encapsulated at the top of `compact` [G28] | Extract `shouldNotCompact()` | 257-258 |
| 3 | `this.expected` / `this.actual` masking like-named locals [N4] | Rename the locals `compactExpected` / `compactActual` | 258 |
| 4 | Negative conditional [G29] | Invert to `canBeCompacted()` | 258 |
| 5 | Misleading name `compact`: the method may not compact and returns a message [N7] | Rename `formatCompactedComparison` | 258 |
| 6 | The method mixes compacting and formatting [G30] | Extract `compactExpectedAndActual()`, promote two fields | 258-259 |
| 7 | Inconsistent convention: two methods write fields, two return values [G11] | Make `findCommonPrefix` / `findCommonSuffix` return | 259 |
| 8 | Imprecise names `prefix`/`suffix` [N1] | Rename to `prefixIndex` / `suffixIndex` | 259 |
| 9 | Hidden temporal coupling: the suffix depends on the prefix [G31] | Pass `prefixIndex` as argument | 259-260 |
| 10 | The passed argument is arbitrary, nothing explains the order [G32] | Go back: merge into `findCommonPrefixAndSuffix()` which calls the prefix | 260 |
| 11 | Unreadable suffix loop | Extract `charFromEnd` and `suffixOverlapsPrefix` | 260-261 |
| 12 | `suffixIndex` is 1-based, hence the `+1`s [G33] | Become 0-based, rename `suffixLength`, absorb the `+1`s | 261-262 |
| 13 | Two possibly dead `if`s in `compactString` [G9] | Comment them out, run the tests, observe that they pass, remove them | 262 |
| 14 | Still obscure composition | Decompose into `startingEllipsis`, `startingContext`, `delta`, `endingContext`, `endingEllipsis` | 263-265 |

Two moments deserve detail, because they contradict the image of a linear refactoring.

**Steps 9-10 are a round trip.** Passing `prefixIndex` as a parameter works but does not *document* the dependency: another programmer could remove it without understanding why it is there. Martin goes back and creates a method that explicitly calls the prefix calculation before the suffix one, making the order much more visible. The useless parameter is eliminated, the dependency becomes structural. It is a case where the first correct solution is rejected for a readability reason, not behavior.

**Steps 12-13 reveal a dead condition.** Moving from 1-based to 0-based, Martin must transform `if (suffixLength > 0)` into `>= 0` — and discovers that this change makes no sense. Conclusion: the original `if` was **non-functional**, since `suffixIndex` could never be less than 1 and the condition was therefore always true. The second `if` falls for the same reason. Martin notes that it was not quite a bug, but that the guard decided nothing. Both conditions were always satisfied, and the tests executed them without ever revealing their uselessness: 100% coverage measured execution, not necessity.

### 15.4 The result and the admission

Listing 15-5 (p. 263-265) reorganizes the class into two groups: analysis functions first (`shouldBeCompacted`, `shouldNotBeCompacted`, `findCommonPrefixAndSuffix`, `charFromEnd`, `suffixOverlapsPrefix`, `findCommonPrefix`), synthesis functions next (`compact`, `startingEllipsis`, `startingContext`, `delta`, `endingContext`, `endingEllipsis`), sorted topologically so that each definition immediately follows its use.

The most honest point of the chapter is the admission of deliberate regression: Martin re-inlined methods extracted at step 6, and inverted the meaning of `shouldNotBeCompacted` into `shouldBeCompacted` via a double negation — exactly what he had criticized earlier.

> "Often one refactoring leads to another that leads to the undoing of the first." (p. 265)

The conclusion is consistent with the pretext: the Boy Scout Rule is satisfied, the module is a little cleaner, the authors had already worked well, and no module is safe from improvement (p. 265).

### 15.5 What remains imperfect in chapter 15

- The result is not objectively simpler on every axis: the class goes from seven to thirteen methods, and `shouldBeCompacted` is only a double negation of `shouldNotBeCompacted`. Martin acknowledges the decision regressions, not this surface bloat.
- Naming remains a matter of taste: `formatCompactedComparison` is long, `delta(s)` is cryptic out of context.
- No new test is written — coverage was already 100%, and the chapter never asks whether the tests cover the *right* contract (a lesson yet drawn in chapter 14 with FitNesse).
- Listing 15-3 "defactored" is an accepted straw man, not a measurement.
- Martin claims 100% coverage (p. 254) without showing the report; one must take his word for it.

---

## Chapter 16 — Refactoring SerialDate (p. 267-284)

### 16.1 The context: reviewing good code

`SerialDate` comes from the JCommon library (`org.jfree.date`), written by David Gilbert. Martin immediately sets the framing: it is "good code", and he is going to take it apart. He then defuses two misunderstandings — it is neither malice nor arrogance, but "a professional review", an activity that doctors, pilots and lawyers practice and that programmers must learn to receive (p. 268).

The class represents a date (a day, not an instant), which justifies its existence alongside `java.util.Date` and `java.util.Calendar`. It relies on a "serial number": a day number since December 30, 1899.

### 16.2 First, Make It Work (p. 268-270)

The starting point is not dirty code, it is an **insufficient test suite**. The existing tests all pass, but:

- `MonthCodeToQuarter` is called nowhere [F4];
- Clover measures 91 statements executed out of 185, about 50% [T2];
- the coverage map looks like a quilt, with large blocks of code never executed.

Martin therefore writes his own suite (Listing B-4, p. 374, absent from this volume), part of which is **commented out because it fails**: these tests represent the behavior he judges correct. Coverage rises to 170/185 (92%). It is a technique to remember: commented-out red tests serve as a specification while refactoring.

The fixes of this first phase:

| Case | Diagnosis | Fix | Page |
|---|---|---|---|
| `testWeekdayCodeToString` case-insensitive | Obvious behavior [G2], trivial test [T3] | `equalsIgnoreCase` at lines 259 and 263 | 269 |
| Month abbreviations (`"tues"`, `"thurs"`) | Not obvious that it is desirable | Tests left commented, decision postponed | 269 |
| `stringToMonthCode` rejects short names | Tests lines 153-213 fail | Loop over `shortMonthNames` then `monthNames` (lines 457-468) | 269 |
| `getFollowingDayOfWeek` | 12/25/2004 is a Saturday; the next Saturday is 01/01/2005, yet the method returns 12/25 | Boundary condition error [T5]: `if (baseDOW >= targetWeekday)` (line 685) | 269-270 |
| `getNearestDayOfWeek` | Line 719 is never executed: `adjust` is always negative, so `>= 4` is always false [T8] | Rewrite with `delta`, `positiveDelta`, modulo 7 and correction `> 3` | 269-270 |
| `weekInMonthToString`, `relativeToString` | Return an error string | Throw `IllegalArgumentException` | 270 |

The `getFollowingDayOfWeek` case is instructive in two ways: the bug is a `>` instead of a `>=`, and the change history (line 43) shows that the function had already been "repaired" [T6]. A bug fixed without a boundary test comes back.

### 16.3 Then Make It Right (p. 270-283)

The pass is announced top-down, from line 1 to the end, with execution of **the entire** JCommon suite after each change. This is the condition of possibility, recalled once and never repeated.

#### Comments, name, inheritance (p. 270-272)

| Target | Problem | Gesture | Page |
|---|---|---|---|
| Change history | Vestige of the 1960s, redundant with version control [C1] | Remove | 270 |
| Imports | Long list | Wildcards `java.text.*`, `java.util.*` [J1] | 270 |
| HTML javadoc | Four languages in one file (Java, English, Javadoc, HTML) [G1] | Consider `<pre>`; unresolved criticism | 270 |
| Class name `SerialDate` | "serial" is not descriptive [N1]; the name implies an implementation whereas the class is abstract [N2] | Rename `DayDate`, compromise after rejecting `Date` and `Day` | 271 |
| Inheriting `MonthConstants` | Java trick to avoid prefixes, bad idea [J2] | Internal `Month` enum, with `make(int)` | 271-272 |
| `serialVersionUID` | Dangerous manual control in case of oversight [G4] | Remove — contested decision, defended in note 2 | 272 |
| Redundant comments | Places where lies and false information accumulate [C2] | Remove | 272 |
| `SERIAL_LOWER_BOUND` / `SERIAL_UPPER_BOUND` | Imprecise names, values specific to `SpreadsheetDate` [G6][N1] | Rename `EARLIEST_DATE_ORDINAL` / `LATEST_DATE_ORDINAL` then move down into `SpreadsheetDate` | 272-273 |

The `serialVersionUID` case is the only one where Martin explicitly states a disagreement with his reviewers (note 2, p. 272). His argument: an `InvalidClassException` has a clear cause, whereas a forgotten ID produces a silent and indefinite failure. His moral is that one must not wait to be able to deserialize between versions. It is an engineering position, not a rule of the book — and it is flagged as such.

#### The factory (p. 273-275)

`MINIMUM_YEAR_SUPPORTED` and `MAXIMUM_YEAR_SUPPORTED` pose a dilemma: they describe the implementation, so they have nothing to do in an abstract class; but `RelativeDayOfWeekRule` needs them to validate a year, without receiving a `DayDate` instance. Martin follows the chain: `getDate` creates the instance via `getPreviousDayOfWeek`/`getNearestDayOfWeek`/`getFollowingDayOfWeek`, which call `addDays`, which calls `createInstance`, which instantiates `SpreadsheetDate` [G7].

Diagnosis: a base class must not know its derivatives. Solution: `DayDateFactory`, abstract class with `protected abstract _makeDate(...)` and `_getMinimumYear`/`_getMaximumYear` methods, with public static methods that delegate to a single instance, replaceable via `setInstance`. `SpreadsheetDateFactory` implements it and carries the two constants. Martin himself describes the setup as a combination of SINGLETON, DECORATOR and ABSTRACT FACTORY (p. 274) — the patterns vocabulary arrives *after* the need, as a consequence.

#### Constants, tables, enums (p. 275-277)

| Target | Problem | Gesture | Page |
|---|---|---|---|
| Day constants | Raw integers | `Day` enum [J3] | 275 |
| `LAST_DAY_OF_MONTH` | Redundant comment [C3]; public table whereas a function gives the same data [G8] | Remove the comment, make private | 275 |
| `AGGREGATE_DAYS_TO_END_OF_MONTH` | Unused [G9] | Remove | 275 |
| `LEAP_YEAR_AGGREGATE_DAYS_TO_END_OF_MONTH` | Same | Remove | 275 |
| `AGGREGATE_DAYS_TO_END_OF_PRECEDING_MONTH` | Used only by `SpreadsheetDate` | Move down, by cohesion and proximity [G10][G11] | 275 |
| Week-in-month constants | Integers | `WeekInMonth` enum: `FIRST(1)` … `LAST(0)` | 275 |
| `INCLUDE_NONE`/`FIRST`/`SECOND`/`BOTH` | Obscure nomenclature | `DateInterval` enum: `CLOSED`, `CLOSED_LEFT`, `CLOSED_RIGHT`, `OPEN` [N3] | 276 |
| Day search constants | Integers | `WeekdayRange` enum: `LAST`, `NEXT`, `NEAREST` | 276 |
| `description` field | Unused [G9] | Remove with accessor and mutator | 276 |
| Default constructor | Degenerate [G12] | Remove, the compiler generates it | 276 |
| `isValidWeekdayCode` | Made useless by the enum | Remove | 276 |
| Javadoc of `stringToWeekdayCode` | Adds nothing and becomes false [C2][C3] | Remove | 276 |
| `final` everywhere | Noise [G12] | Remove, against Simmons's recommendation | 276 |

On enums, Martin's argument is not aesthetic but **operational**: the values are no longer integers, so renaming and type changing are safe, without hunting for residual `-1`s and `2`s. It is exactly the same argument as in *Clean Code* ch. 3 on magic numbers, but applied to IDE tooling.

On `final`, the position is explicitly minority: Simmons recommends spreading it everywhere, Martin judges that the keyword adds little and clutters, and that the tests already catch the targeted errors. Documented disagreement, not a general rule.

#### Moving behavior to enums (p. 276-279)

`stringToWeekdayCode` becomes `Day.parse(String)`, with `trim()`, `equalsIgnoreCase` on short and long names. As the enum grows, it moves out into its own file: the concept of `Day` does not depend on `DayDate` [G13]. `weekdayCodeToString` becomes `Day.toString()`.

Same trajectory for months: `getMonths` (two methods of which only one serves) is merged and renamed `getMonthNames`, reduced to `dateFormatSymbols.getMonths()`. `isValidMonthCode` disappears with the enum. `monthCodeToQuarter` smells of FEATURE ENVY [G14] and becomes `Month.quarter()`: `1 + (index - 1) / 3`. `monthCodeToString` and its flag twin become `toString()` and `toShortString()` — Martin recalls that a boolean that chooses only the output format is a bad argument [G15]. `stringToMonthCode` becomes `Month.parse`, with a private `matches` and a numeric fallback.

`isLeapYear` is rewritten for expressiveness [G16]: three named booleans (`fourth`, `hundredth`, `fourHundredth`) and an expression `fourth && (!hundredth || fourHundredth)`. `leapYearCount` moves down into `SpreadsheetDate` [G6]. `lastDayOfMonth` relies on `Month.lastDay()` and `isLeapYear`, the `LAST_DAY_OF_MONTH` table having migrated into the enum [G17].

#### Date arithmetic and naming (p. 279-281)

`addDays` becomes an instance method [G18] and `toSerial` is renamed `toOrdinal`:

```java
public DayDate addDays(int days) {
    return DayDateFactory.makeDate(toOrdinal() + days);
}
```

`addMonths` introduces explanatory temporary variables [G19] and renames `getYYY` to `getYear`. `addYears` becomes `plusYears`.

Then comes the most interesting naming moment of the chapter. Martin asks himself: `date.addDays(5)` suggests that the object is modified, whereas a new `DayDate` is returned. The misleading code is quoted:

```java
DayDate date = DateFactory.makeDate(5, Month.DECEMBER, 1952);
date.addDays(7); // bump date by one week.
```

Hence `plusDays`, `plusMonths` and `plusYears` [N4][G20], because `DayDate date = oldDate.plusDays(5);` makes immutability readable. Note the method: the name is not chosen to describe the implementation, but to prevent a **false reading** at the call site.

`getPreviousDayOfWeek`, `getFollowingDayOfWeek` and `getNearestDayOfWeek` are rewritten with a calculated offset, explanatory temporaries [G19], as instance methods [G18], and without the instance duplication [G5]. `getEndOfCurrentMonth`, which "envies" its own class by taking a `DayDate` as argument [G14], becomes `getEndOfMonth()`.

#### The "too clever" episode (p. 281)

This is the most useful admission of the chapter. `weekInMonthToString` is moved into `WeekInMonth`, renamed `toString`, converted to an instance method — tests green at each step. Then Martin removes the method: five assertions fail, he rewrites them with the enumerator names, everything passes. The chain is elegant and educational: enums already implement `toString`, so callers were already served.

Then the fall: the only users of the function were the tests he had just modified. He removes the tests. Same diagnosis for `relativeToString`, and he quotes the adage:

> "Fool me once, shame on you. Fool me twice, shame on me!" (p. 281)

Two possible readings, and the text does not decide: either it is a lesson on tests that become dead code disguised as a contract, or it is a rationalization of a removal of tests. Martin presents the episode as a lesson in humility — the "elegant" refactoring can bear on emptiness.

#### End of class, logical dependencies, intervals (p. 282-283)

`toSerial` becomes `getOrdinalDay` (third name in three passes). `toDate` is moved up into `DayDate` because its implementation depends on nothing specific [G6]. `getDayOfWeek` resists: it has no *physical* dependency on the implementation, but a *logical* dependency on the origin of ordinals (the weekday of day 0) [G22]. Solution: an abstract method `getDayOfWeekForOrdinalZero()` implemented in `SpreadsheetDate` to return `Day.SATURDAY`, and a generic calculation in the base class — if something depends logically on the implementation, something must depend physically on it.

`compare` is moved up, renamed `daysSince` (it returns a day difference, not an order), and **given tests that did not exist**. Six abstract methods move up. `isInRange` replaces its `switch` [G23] with polymorphism carried by `DateInterval`, each constant implementing `isIn(int d, int left, int right)`, and the method reduces to `interval.isIn(...)` after normalizing bounds with `min`/`max`.

#### Final pass (p. 283-284)

Last sweep: obsolete opening comment shortened [C2], enums moved out into their files [G12], `dateFormatSymbols` and three static methods (`getMonthNames`, `isLeapYear`, `lastDayOfMonth`) moved into a new `DateUtil` [G6], abstract methods moved up to the top [G24], `Month.make` renamed `fromInt` with a `toInt()` and a private `index` field [N1], duplication between `plusYears` and `plusMonths` extracted into `correctLastDayOfMonth`, magic number `1` replaced by `Month.JANUARY.toInt()` or `Day.SUNDAY.toInt()` [G25].

The most counter-intuitive result: **coverage drops to 84.9%** (45 statements out of 53), against 92% at the start of his own suite. Martin's explanation: the class has shrunk so much that the few uncovered lines weigh more, and these lines are trivial. It is a methodological reminder: coverage is a ratio, not an absolute measure of quality; it is not compared before/after a reduction in surface.

### 16.4 Assessment of chapter 16

Gains: bugs fixed, coverage increased, class reduced, coherent API (enums, factory, names). Costs and blind spots:

- The public API is broken: `Month` replaces `int`, `addDays` becomes `plusDays`, `createInstance` becomes `makeDate`, `toSerial` becomes `getOrdinalDay`. Martin gives a figure only once: one hour for the `Month` enum (p. 272). No analysis of external users of JCommon.
- Naming decisions are personal and claimed as such: `DayDate` is presented as the best compromise, `WeekdayRange` as a stopgap (choosing a name there is judged awkward), and he concedes that the reader may disagree.
- Three successive names for the same method (`toSerial` → `toOrdinal` → `getOrdinalDay`): the chapter shows groping, not a controlled trajectory.
- The removal of tests (`weekInMonthToString` episode) is justified a posteriori, not methodically.
- Coverage drops and Martin explains it, but provides no replacement metric.
- The chapter refers to appendix listings that are absent: one judges only on fragments.

The conclusion takes up the Boy Scout Rule and adds a remark of modesty: the next reader will probably know how to clean further. It is consistent with chapter 15 — refactoring has no endpoint, only stopping points.

---

## What the chapters do not say

**No economics of refactoring.** Apart from one hour (p. 272) and "a little time" (p. 283), no duration, no cost, no quantified benefit. The thirty steps of separating `ArgsException` and the ten steps of converting to an iterator are announced, never measured.

**The stopping criterion is never defined.** Each chapter stops because Martin decides to stop: he leaves the last transformations to the reader (p. 250), does not want to inflict the rest of the changes (p. 263), bets that the next reader will do better. No threshold, no definition of "clean enough".

**Tests are invisible or summarized.** Chapter 14 publishes its tests at the end, not along the steps; chapter 15 claims 100% coverage without showing a report; chapter 16 refers to appendix listings. The reader therefore cannot verify the central claim — "the tests stayed green" — they must believe it.

**Versioning and continuous integration are absent.** One sees neither branch, nor commit, nor review, nor build. Yet the three studies rest on the ability to go back at any moment.

**Compatibility costs are underestimated.** Chapter 16 modifies an open-source library API; the only cost mentioned is Martin's time. The question of users, deprecations and versions is not addressed.

**Performance and concurrency do not exist.** No profile, no measurement. `ComparisonCompactor` gains a `StringBuilder` per call, and `SerialDate` a mutable static factory (`setInstance`): neither is discussed.

**Taste takes the place of proof.** The book's best arguments are operational (a new type costs N insertion points; an enum makes renaming safe; a factory removes a reverse dependency), but many decisions are justified by "I don't like" or "it bothers me". Martin sometimes accepts this, forgets it elsewhere.

**Failures are sugar-coated.** The only real failure told is the "too clever" episode of chapter 16, and it is immediately converted into a lesson. One sees no abandoned refactoring, no test wrongly deleted, no bug introduced and discovered in production.

**The Boy Scout / rewrite tension is not resolved.** The Boy Scout Rule assumes local and low-risk cleanup; chapter 16 is an invasive rewrite of several hours on a public API. Martin uses the same maxim for both, without distinguishing the regimes.

---

## Agent reading

### The method, reduced to a protocol

1. **Measure before touching.** Coverage, existing tests, dead zones. If coverage is low, write tests first — including commented-out tests that describe the desired behavior (ch. 16).
2. **Name the axis of variation.** Look for what a new special case would force to modify. Three scattered insertion points = a seam (ch. 14). It is the best abstraction trigger in the book, because it is verifiable.
3. **Introduce the abstraction empty.** Add the class, interface or enum without changing any behavior (Listing 14-11, p. 213). The first step must be inert.
4. **Migrate one caller at a time.** One type, one method, one `Map`. After each step, the system must run — not only compile.
5. **Accept the ugly intermediate.** Add code in order to be able to remove it (the iterator passed to `setBooleanArg`), duplicate temporarily, let two structures coexist. Chapter 14 shows an intermediate state that Martin himself judges "disappointing" (p. 231).
6. **Remove only after the last caller.** The three `Map`s die one by one, not as a block. Removal is the reward, not the starting point.
7. **Rename last.** Chapter 16 renames the same method three times; chapter 15 renames `compact` when the structure is stable. Renaming too early freezes a provisional understanding.
8. **Stop explicitly.** Say where one stops and why. A refactoring without a named stopping point becomes a rewrite.

### What an agent must remember, and what it must fear

**Remember.** The order of operations counts: measure, isolate, move, remove, rename. The three chapters follow this order and fail each time they invert it — the `weekInMonthToString` episode is a successful renaming followed by a removal of tests, and the lesson is that elegance is not proof of utility.

**Fear.** An agent that refactors has three natural defects that these chapters explicitly correct:

- **the big bang**: rewrite the whole class in one pass, then find that the tests no longer pass and look for the cause. Martin replies that massive changes ruin a program (p. 212) and imposes steps each leaving the system green.
- **trust in a single suite**: the cast bug of chapter 14 is revealed only by FitNesse. An agent that runs only the unit tests will reproduce exactly this blindness.
- **dead code kept**: keep the old and new path "just in case". Chapters 14 and 16 remove aggressively (`AGGREGATE_DAYS_TO_END_OF_MONTH`, `description`, `isValidMonthCode`, `isValidWeekdayCode`, `final`, `serialVersionUID`), and that is where the code shrinks.

**Limits of transposition.** These studies are pre-generics Java, on modules of a few hundred lines, written by an author who knows his code by heart and has an IDE with automatic refactorings and two test suites. Nothing is said on codebases of several million lines, distributed teams, binary dependencies, nor on the case where tests do not exist and observed behavior is the only specification. Chapter 16 comes close — it is the most transposable of the three — but it starts by writing a suite, which is precisely the gesture that most legacy projects cannot afford in one go.

**Documentary use.** This file describes what Martin does and says on pages 193-284. The listings of chapter 14 are partially unreadable (shifted braces) and that of chapter 16 is absent (appendix B): any code reconstruction from this digest would be an invention. The references `[C1]`, `[G23]`, `[N5]`, `[T5]`, `[F4]`, `[J3]` are the book's smell and heuristic labels, recalled in the margin by the author; they indicate the principle invoked, not an external reference.
