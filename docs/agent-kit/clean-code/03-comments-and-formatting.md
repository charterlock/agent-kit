# Chapters 4 and 5 — Comments and formatting (p. 53-92)

Chapter 4 overturns an intuition: a comment is not an ornament but the admission of a failure of expression, and it lies as soon as it ages. Martin draws not a prohibition but a discipline: first try to say the same thing in code (renaming, function or variable extraction), then, if that really fails, write the best possible comment. Chapter 5 moves the same requirement to the geometry of the file: layout is an act of communication, not an aesthetic preference, and it is settled at the team level rather than at the individual level. Both chapters share a thesis: what survives of a program is not its functionality but the readability of its structure. Chapter 5 is also one of the most prescriptive in the book, while poorly distinguishing what belongs to rule and what belongs to convention.

Pagination landmarks: chapter 4, p. 53-74 (good practices p. 55-59, bad ones p. 59-71, refactored example p. 71-74, bibliography p. 74); chapter 5, p. 75-92 (vertical formatting p. 76-85, horizontal p. 85-90, team rules p. 90, final listing p. 90-92).

---

## Chapter 4 — Comments

### 1. The thesis: the comment is an admission

The chapter's epigraph, borrowed from Kernighan and Plaugher, sets the tone: "Don't comment bad code—rewrite it." (p. 53). Martin refuses the status of moral good: comments are not *pure good*, they are at best a necessary evil. A well-placed comment helps; a dogmatic comment clutters; an outdated comment propagates lies.

The reasoning has three steps:

1. **The comment compensates for a failure.** The right use of comments is to compensate for our failure to express ourselves in code, and Martin insists on the word *failure*. It is not about shame, but about diagnosis: if one must explain, the code failed to say it. Hence the formula, which the author accepts as an overall judgment: "Comments are always failures." (p. 54)
2. **Comments do not survive maintenance.** Code moves, splits, recomposes; comments do not follow. Martin gives a clinical illustration (p. 54): in a class, several fields (`response`, `context`, `responder`, `saveLocale`) were inserted between the constant `HTTP_DATE_REGEXP` and the comment explaining it, `// Example: "Tue, 02 Apr 2003 22:18:49 GMT"`. The comment became orphaned, dozens of lines from its target.
3. **Code is the only truth.** "Truth can only be found in one place: the code." (p. 54). Practical consequence: "Inaccurate comments are far worse than no comments at all." (p. 54) — a false comment creates an expectation that will never be met and imposes rules that should no longer be followed.

The program of effort that follows is explicit: programmers are not asked to maintain their comments with discipline (Martin concedes they should), one prefers to spend that energy making code expressive enough to do without them (p. 54).

### 2. Comments Do Not Make Up for Bad Code

The most frequent motivation for a comment is bad code. The reflex of saying *I'd better comment this* receives a curt answer: clean up the code, do not comment it (p. 55). The comparative criterion is clear: clear code with few comments is worth more than confusing code abundantly commented.

### 3. Explain Yourself in Code

Martin corrects an abusive reading of his own chapter: if code is sometimes a poor vehicle for explanation, it is far less so than is claimed. The demonstration comes in two versions (p. 55):

```java
// Check to see if the employee is eligible for full benefits
if ((employee.flags & HOURLY_FLAG) &&
(employee.age > 65))
```

then:

```java
if (employee.isEligibleForFullBenefits())
```

"It takes only a few seconds of thought to explain most of your intent in code" (p. 55). The movement is always the same: create a function that says exactly what the comment meant. It is the central gesture of the chapter, and it returns four times in different forms (p. 55, p. 56, p. 67, p. 71-74).

### 4. Comment triage table

The chapter classifies comments into two families, but the boundary is not syntactic: it is that of **possible replacement by code** and the **reliability of the information**. The table below takes up each type treated, with the verdict Martin applies to it.

| Type | Useful or harmful | Stated rule | Page |
|---|---|---|---|
| **Legal** (copyright, license) | Useful, required | Stay brief; refer to a license or external document rather than copying clauses | p. 55-56 |
| **Informative** | Useful but often avoidable | Prefer a function name that carries the information (`responderBeingTested`) | p. 56 |
| **Explanation of Intent** | Useful | Document a decision and its why, not the operation | p. 56-57 |
| **Clarification** | Useful under strict conditions | Only when the argument or return cannot be made clear (standard library, code that cannot be modified); check accuracy | p. 57 |
| **Warning of Consequences** | Useful | Warn of a cost or danger; today, prefer `@Ignore("...")` to a test disabled by a comment | p. 58 |
| **TODO** | Tolerated, with limited duration | "it is not an excuse to leave bad code in the system"; sweep and eliminate regularly | p. 58-59 |
| **Amplification** | Useful | Signal the importance of a detail that looks harmless (the `trim()` that avoids creating another list element) | p. 59 |
| **Javadoc in Public APIs** | Expected | To be written for every public API, with the same truthfulness requirements as the rest | p. 59 |
| **Mumbling** | Harmful | If writing, write the best possible comment; an obscure comment sends one to another module | p. 59-60 |
| **Redundant** | Harmful | Do not repeat the code; a comment less precise than the code makes one accept that imprecision | p. 60-61 |
| **Misleading** | Harmful, worse than nothing | Every statement must be exact; approximating a temporal behavior costs hours of debugging | p. 63 |
| **Mandated** | Harmful | Refuse the rule of javadoc on every function and comment on every variable | p. 63 |
| **Journal** | Harmful | Change history belongs to the version control system; remove entirely | p. 63-64 |
| **Noise** | Harmful | Do not repeat the name (`/** The day of the month. */ private int dayOfMonth;`) | p. 64-65 |
| **Scary Noise** | Harmful | Re-read what one pastes; copy-paste produces a comment *The version.* on an `info` field | p. 66 |
| **Comment instead of a function/variable** | Harmful | Extract a variable (`moduleDependees`, `ourSubSystem`) or a function | p. 67 |
| **Position Markers** | Tolerated, rarely | A useful banner if rare; trains of slashes become noise | p. 67 |
| **Closing Brace Comments** | Harmful | `} //while`, `} //try`: shorten the function rather than mark braces | p. 67-68 |
| **Attributions / Bylines** | Harmful | `/* Added by Rick */`: the version system knows who added what and when | p. 68 |
| **Commented-Out Code** | Harmful | Delete; the code is in history, nobody will dare erase it later | p. 68-69 |
| **HTML Comments** | Harmful | HTML decoration is the tool's responsibility (Javadoc), not the programmer's | p. 69 |
| **Nonlocal Information** | Harmful | Describe nearby code; a comment on the default port does not depend on `setFitnessePort` | p. 69-70 |
| **Too Much Information** | Harmful | No history or copied RFC; the RFC number is enough | p. 70 |
| **Inobvious Connection** | Harmful | The link between comment and code must be obvious; a comment that requires its own comment is a failure | p. 70 |
| **Function Headers** | Harmful | A good name on a small function that does one thing is better than a header | p. 70 |
| **Javadoc in Nonpublic Code** | Harmful | Internal javadoc is *anathema*: useless formalism, cruft and distraction | p. 71 |

The overall observation is harsh: most comments fall into the category of bad ones, crutches or excuses for insufficient code (p. 59).

### 5. The ambiguous cases

The chapter is more useful where it hesitates than where it decides. Four cases deserve to be unfolded.

#### 5.1 The clarification comment (p. 57)

It is the only type that Martin explicitly allows to exist despite the existence of a better solution. The typical case is a test of `compareTo` where each assertion is annotated with its meaning (`// a == a`, `// a < b`, `// ba < bb`). The clarification is useful because the semantics of `compareTo` are encoded in integers and the reader must translate mentally.

But Martin immediately turns the argument around: these comments are as **hard to verify** as the code is hard to read. He draws a double conclusion (p. 57): this is both what makes clarification necessary and what makes it risky. The operational rule is therefore double: first look for a better way, then — and only then — guarantee accuracy. A clarification comment is a localized admission, not a blank check.

#### 5.2 The TODO (p. 58-59)

A TODO is treated as an explicit debt, not as a clean practice. The model given is `//TODO-MdM these are not needed` followed by `// We expect this to go away when we do the checkout model`, on a method that returns `null`: the comment explains why the implementation is degenerate and under what condition it will disappear. Three legitimate uses are cited: reminding to remove a deprecated feature, asking someone to study a problem, or marking a change dependent on a scheduled event.

Two limits: a TODO never justifies leaving bad code in place; and one must not pepper the code with them. IDEs can find them, so they are not lost — which is not a reason to accumulate them. The implicit quality criterion of a TODO is that it be **actionable and bounded by a condition**, not a complaint.

#### 5.3 Javadoc (p. 59, p. 63, p. 71)

Martin distinguishes three situations, and this is the finest distinction of the chapter:

- **Public API**: javadoc is expected, and standard Java javadoc is cited as a model. But it is not exempt from the defects of other comments: it can be misleading, nonlocal and dishonest (p. 59).
- **Javadoc mandated everywhere**: that is the abomination. Listing 4-3 (`addCD(String title, String author, int tracks, int durationInMinutes)`) repeats each parameter in a `@param` that teaches nothing. The rule of mandatory javadoc on every function is judged "just plain silly" (p. 63).
- **Nonpublic code**: javadoc there is *anathema* (p. 71). Generating documentation pages for the inside of a system brings nothing; the additional formality becomes noise.

In other words, the criterion is not *documented / undocumented* but **who reads**. Public javadoc is a contract for a stranger; internal javadoc is a ritual for a reader who already has the code before their eyes.

#### 5.4 The substitute comment

One can name thus the comment that stands in for what the code should carry: a name, a function, a variable. It is the main target of the chapter, and it appears in three forms:

1. **Substitutes for the name** (p. 55): `isEligibleForFullBenefits()` replaces the comment and the compound condition.
2. **Substitutes for the variable** (p. 67): `moduleDependees` and `ourSubSystem` replace the comment that preceded an `if` with two chained calls.
3. **Substitutes for the structure** (p. 65-66): the `//Give me a break!` of `startSending` describes nothing; it expresses frustration. The answer is to extract the nested `try/catch` into `addExceptionAndCloseResponse`, which removes the need to comment.

The substitute comment is not always harmful at the moment it is written; it becomes so because it **absorbs** information that the code could have carried and keeps it out of reach of tools (renaming, search, refactoring). It is the most solid argument of the chapter, and the most operational.

Two comments escape this criticism and are, in fact, accepted substitutes: **amplification** (p. 59), when a detail that looks harmless carries a strong constraint — the `trim()` that prevents an item from being interpreted as a new list element — and **warning of consequences** (p. 58), when correct code is tricky — `SimpleDateFormat` is not thread-safe, hence no static instance.

### 6. The refactoring example (p. 71-74)

The module `GeneratePrimes.java` (Listing 4-7) has a history: written for the first XP Immersion as an example of bad style, refactored by Kent Beck in front of several dozen students, then reused in *Agile Software Development* and in the early *Craftsman* articles (p. 71). Martin draws a remark of historical relativity from it: "there was a time when many of us would have considered it "well documented." Now we see it as a small mess" (p. 71).

The transformations, described without copying the listing:

1. **Renaming the type and the file.** `GeneratePrimes` becomes `PrimeGenerator`, which shifts the emphasis from the process (generating) to the object (the generator).
2. **Purging the documentary apparatus.** The class javadoc loses the biography of Eratosthenes (dates, birthplace, library of Alexandria), the `<p>` tags, the `@author Alphonse` and the `@version 13 Feb 2002 atp`. There remains a description of the algorithm in four sentences, which serves as an introduction and not as a contract.
3. **Splitting the monolithic function.** The single method `generatePrimes`, about forty lines long and peppered with section comments, becomes seven named private methods: `uncrossIntegersUpTo`, `crossOutMultiples`, `determineIterationLimit`, `crossOutMultiplesOf`, `notCrossed`, `putUncrossedIntegersIntoResult`, `numberOfUncrossedIntegers`. Each former section comment becomes a function name.
4. **Inverting the entry condition.** The initial test `if (maxValue >= 2) { ... } else return new int[0];` becomes a guard `if (maxValue < 2) return new int[0];` followed by the nominal path. The degenerate case is handled first, the main body is no longer wrapped in an `if`.
5. **Replacing parallel arrays with named state.** The local array `f`, the counters `i`, `j`, `count` and the variable `s` become two static fields `crossedOut` and `result`, plus short-lived local variables. The name `crossedOut` carries the semantics: `true` means *crossed out*, whereas `f[i] = true` meant *prime* in the original version. The meaning is inverted and the name says so.
6. **Removing redundant special cases.** `f[0] = f[1] = false;` and the comment `// get rid of known non-primes` disappear: the loops start at index 2.
7. **Extracting predicates.** `if (f[i])` becomes `if (notCrossed(i))`; the test acquires a name, and the negation of the field (`crossedOut[i] == false`) is isolated behind a positively named predicate.
8. **Reducing the number of comments to two.** The refactored version contains only two, both explanatory (p. 72): the class javadoc, and the comment on the square root as iteration limit.

The result is a module where the remaining comments no longer describe *what the code does* but *why it does so*. This is exactly the division the chapter recommends: the what to the code, the why to the comment — and only when the why resists naming.

Martin then discusses his two surviving comments (p. 74), with an honesty that contrasts with the prescriptive tone of the rest:

- The first (the class javadoc) is **probably redundant**, since it repeats `generatePrimes`. He keeps it because it helps the reader enter the algorithm.
- The second (the square root) is **almost certainly necessary**: no variable name or simple code structure says why the loop stops at √n. Martin admits he found no alternative.
- But he immediately questions the optimization itself: does computing the square root cost less than the saved iterations? He acknowledges that this limit satisfies the old C and assembly programmer he remained, without being convinced that the gain is worth the explanatory effort asked of all other readers (p. 74). The comment is therefore justified *conditionally*: it documents a decision whose value is itself debatable.

It is the best page of the chapter: it shows that a good comment can be the symptom of a doubtful technical choice, and that the question *should this be commented?* is sometimes the wrong question — one must first ask *should this code be kept?*

### 7. Bibliography (p. 74)

A single entry: `[KP78]` Kernighan and Plaugher, *The Elements of Programming Style*, 2nd ed., McGraw-Hill, 1978. It is the source of the epigraph (cited p. 144 of the work). The book spells it *Plaugher*; the author is better known as Plauger.

---

## Chapter 5 — Formatting

### 8. The Purpose of Formatting (p. 76)

The opening of the chapter is a visit scene: if someone looks under the hood, they must see order, consistency, care; otherwise they will conclude that the same sloppiness permeates the whole project (p. 75). The argument is reputational before being technical.

The thesis is then stated bluntly: "Code formatting is about communication, and communication is the professional developer's first order of business" (p. 76). Martin anticipates the objection (*making it work* would be the priority) and answers it with an argument of duration: today's functionality is likely to change at the next version, whereas readability affects *all* future changes. "Your style and discipline survives, even though your code does not" (p. 76).

The methodological consequence is set from p. 76: choose a small set of simple rules, apply them consistently, and — as a team — agree on a single set of rules, with an automatic tool if possible.

### 9. Vertical vs horizontal: what each axis controls

| Axis | Question asked | Unit | What a violation reveals | Pages |
|---|---|---|---|---|
| **Vertical** | Where are things placed relative to each other? | the file, the class, declaration order | the distance between related concepts; high level → low level order | p. 76-85 |
| **Horizontal** | How far does the line extend and how is space distributed on it? | the line, indentation, spacing | width, alignment, visibility of the scope hierarchy | p. 85-90 |

The two axes are not symmetrical. The vertical is mainly a question of **distance** (what is close must be related); the horizontal is mainly a question of **density** (what is related must be close) and **visible hierarchy**.

### 10. Vertical Formatting

#### 10.1 File size (p. 76-77)

In Java, file size is tied to class size; Martin refers the question of class size to later and treats only the file here. Figure 5-1 compares seven projects: JUnit, FitNesse, TestNG, Time and Money, JDepend, Ant, Tomcat. The boxes are on a logarithmic scale, the height represents about one standard deviation (± sigma/2), the median line the mean. FitNesse: mean of about 65 lines, a third of the files between 40 and 100+, the largest at about 400 lines, the smallest at 6.

Reading: JUnit, FitNesse and Time and Money fit under 500 lines, most under 200. Tomcat and Ant have files of several thousand lines, and nearly half exceed 200. Cautious conclusion: it is possible to build a significant system (FitNesse, nearly 50,000 lines) with files typically of 200 lines and a ceiling of 500. Martin adds the nuance that matters: "Although this should not be a hard and fast rule, it should be considered very desirable" (p. 77). And the real criterion: small files are generally easier to understand than large ones.

#### 10.2 The Newspaper Metaphor (p. 77-78)

A newspaper article is read vertically: headline, then lead summarizing, then increasing detail. A source file must do the same. The name must be simple but explanatory, and sufficient to know whether one is in the right module. The top of the file carries high-level concepts and algorithms; detail increases as one goes down; the lowest-level functions are at the bottom. A newspaper is also made of many short articles: a single long aggregated narrative would be unreadable — a direct argument for splitting into small files.

#### 10.3 Vertical Openness Between Concepts (p. 78-79)

Rule: each group of lines expresses a complete thought; thoughts are separated by a blank line. Listing 5-1 (`BoldWidget.java`) separates the `package`, the `import`s, and each function with blanks. Listing 5-2 is the same code without the blanks, and the effect is called *obscuring*. Martin proposes a perceptual test: squint; in the first case the groups stand out, in the second it is mush. Each blank line is a visual landmark; the eye is drawn to the first line after a blank.

#### 10.4 Vertical Density (p. 79-80)

Symmetrical: if openness separates, density associates. Strongly related lines must be vertically dense. The counterexample is Listing 5-3 (`ReporterConfig`): two instance fields, each preceded by useless javadoc (*The class name of the reporter listener*, *The properties of the reporter listener*) which breaks the association and artificially lengthens the class. Listing 5-4, without these comments, fits in an *eye-full*. The argument is ergonomic: less eye and head movement for the same understanding.

This is where chapters 4 and 5 meet most concretely: a useless comment is not only semantic noise, it is a layout cost.

#### 10.5 Vertical Distance (p. 79-84)

The opening diagnosis is physical: running through the class, scrolling, looking for where a variable comes from, going back up the inheritance chain. The principle: closely related concepts must be vertically close (rule `[G10]`, cited without being reproduced). Structural corollary: if two related concepts cannot be in the same file, it is often a sign of a poor split; it is also one of the reasons to avoid `protected` variables (p. 80).

**Variable declarations (p. 80-82).**

- Local variables are declared as close as possible to their use; as functions are short, they appear at the top of each function. Example: `readPreferences()` in JUnit 4.3.1.
- Loop control variables are declared in the loop statement (`for (Test each : tests)`).
- Rarely, a variable can be declared at the top of a block or just before a loop in a long function (TestNG example with `TestRunner tr` and `invoker`).
- Instance variables are declared at the top of the class, because they are used by most methods and their distance therefore does not increase. Martin mentions C++'s *scissors rule* (at the very bottom) and the Java convention (at the very top) without deciding on the substance: "The important thing is for the instance variables to be declared in one well-known place" (p. 81). The counterexample is `TestSuite` of JUnit 4.3.1, where `fName` and `fTests` are declared mid-file, in a place one can only stumble upon by accident (p. 81-82).

**Dependent functions (p. 82-83).** If a function calls another, they must be close, and the caller above the callee if possible. The program acquires a natural flow: the reader can trust that the definition follows soon after the use. Listing 5-5 (`WikiPageResponder`) is the canonical example: `makeResponse` calls `getPageNameOrDefault`, `loadPage`, `notFoundResponse`, `makePageResponse`, which are defined just below, in call order.

Martin takes the opportunity for an aside on constants (`[G35]`): `"FrontPage"` is passed from `makeResponse` rather than hidden in `getPageNameOrDefault`, because a well-known constant must not be buried in a low-level function (p. 83).

**Conceptual affinity (p. 84).** Proximity does not come only from calls: functions that do variants of the same task want to be together. Example: `assertTrue` / `assertFalse` in versions with and without message, in `Assert` of JUnit 4.3.1. They call each other, but mutual calling is only secondary: even without it, the affinity of name and task would suffice.

#### 10.6 Vertical Ordering (p. 84-85)

Call dependencies must point downward: the callee below the caller. This produces a flow from high level to low level, consistent with the newspaper metaphor: important concepts first, with as little polluting detail, technical details at the end. The practical interest is explicitly skimming: one can read the first functions to grasp the essentials without immersing oneself.

An important footnote (p. 84): it is the exact opposite of Pascal, C and C++, which require defining or declaring before use. The rule is therefore partly made possible by Java, and Martin does not claim it is transposable as is.

### 11. Horizontal Formatting

#### 11.1 Line width (p. 85-86)

Figure 5-2 gives the line length distribution on the same seven projects. Observations: striking regularity around 45 characters; each size from 20 to 60 represents about 1% of lines, i.e. 40% of the total; about 30% of lines are under 10 characters; the drop beyond 80 is linear on a log scale, hence very strong in absolute terms. Conclusion: programmers clearly prefer short lines.

The 80-column limit (Hollerith legacy) is judged arbitrary; 100 or even 120 are acceptable; beyond that, it is probably negligence. Martin rejects the rule of *never horizontal scroll* (screens too wide, fonts shrunk to 200 columns) and sets his own limit: "I personally set my limit at 120" (p. 86). Note the status: it is an accepted personal preference, not a universal rule.

#### 11.2 Horizontal Openness and Density (p. 86)

Horizontal space associates and dissociates, exactly like the vertical blank line. On `measureLine`:

- spaces around assignment operators, because an assignment has two distinct parts (left, right);
- no space between the function name and the opening parenthesis, because the function and its arguments are related;
- spaces after commas in arguments, to mark separation.

Then spacing as a marker of **precedence**, in `Quadratic`: `(-b + Math.sqrt(determinant)) / (2*a)`. Factors (`2*a`) are glued because multiplication has high precedence; terms are separated because addition and subtraction have low precedence. Martin points out the fragility: most reformatters are blind to precedence and impose uniform spacing, which destroys these nuances (p. 86). It is an argument against full automation, in tension with the recommendation of an automatic tool on p. 76.

#### 11.3 Horizontal Alignment (p. 87-88)

Personal account: alignment of variable names and values comes from assembly. Martin practiced it in C, C++ and Java, then abandoned it. Three reasons:

1. Alignment highlights what should not be: one reads the column of names without seeing the types, or the column of values without seeing the assignment operator.
2. Reformatting tools eliminate it anyway.
3. Alignment masks a size problem: "the problem is the length of the lists, not the lack of alignment" (p. 87). A list of ten fields in `FitNesseExpediter` signals that the class should be split, not that one must align.

The final preference is therefore for unaligned declarations and assignments (p. 87-88), irregularity serving as a signal.

#### 11.4 Indentation (p. 88-89)

Indentation makes the hierarchy of scopes visible, compared to a document outline: file, classes, methods, blocks, nested blocks. Each level is a scope where names can be declared. The rule is mechanical: class declarations at file level are not indented; methods one step; method bodies one step more than the declaration; blocks one step more than the containing block.

The stake is high: programmers rely on left alignment to spot scopes and skip what does not concern them. "Without indentation, programs would be virtually unreadable by humans" (p. 88). The demonstration is a `FitNesseServer` compacted into one paragraph, syntactically and semantically identical to the indented version, but practically impenetrable without careful study (p. 89).

**Breaking Indentation (p. 89).** The temptation to compact `if`, `while` or short functions onto one line is condemned by experience: "Whenever I have succumbed to this temptation, I have almost always gone back and put the indentation back in." The example is `CommentWidget`, with `public CommentWidget(ParentWidget parent, String text){super(parent, text);}` and `public String render() throws Exception {return ""; }`, rewritten as expanded scopes.

#### 11.5 Dummy Scopes (p. 90)

Special case: an empty loop body. Martin does not like these structures and avoids them; when he cannot, he makes the semicolon visible by indenting it on its own line (the text also mentions enclosing braces, absent from the reproduced fragment):

```java
while (dis.read(buf, 0, readBufferSize) != -1)
;
```

The justification is concrete: a semicolon at the end of a `while` line is invisible, and he has been trapped by it several times. It is a case where the formatting rule corrects a risk of reading bugs, not only aesthetics.

### 12. Absolute rules or team conventions?

Chapter 5 mixes two registers, and they must be separated to use it.

| Statement | Explicit status in the text | Scope |
|---|---|---|
| Formatting is important, but not a religion | asserted (p. 76) | principle |
| Formatting is about communication | asserted (p. 76) | principle |
| Files ~200 lines, ceiling 500 | nuanced as a strong preference, not a strict rule (p. 77) | heuristic |
| Blank lines between concepts | presented as a simple rule with deep effect (p. 78) | reading rule |
| Vertical density of related lines | presented as a rule (p. 79) | reading rule |
| Vertical proximity of related concepts (`[G10]`) | presented as a rule (p. 80) | rule |
| Local variables at top of function, loops in the statement | presented as a rule (p. 80-81) | rule, backed by brevity of functions |
| Instance variables at top of class | asserted as a convention with no serious alternative (p. 81); the essential point is a single known place | convention, with an invariant |
| Caller above callee | posited as preferable *if possible* (p. 82) | strong convention, language-dependent |
| 80 columns | called arbitrary (p. 85) | historical landmark |
| 100-120 columns | acceptable; beyond that, judged negligent (p. 85-86) | argued preference |
| 120 columns | claimed personal limit (p. 86) | personal preference |
| Indentation proportional to scopes | presented as a condition of readability (p. 88) | near-absolute rule |
| Do not compact scopes | backed experiential feedback (p. 89) | strong rule |
| Semicolon of empty body on its own line | accepted preference, justified by risk (p. 90) | local rule |
| Brace placement, indentation size, naming scheme | decided by the team, encoded in the formatter (p. 90) | team convention |

What is truly **non-negotiable** in the chapter comes down to three points: consistency (a single style per team), visibility of hierarchy (indentation), and separation of concepts (vertical and horizontal blanks). The rest — 120 columns, braces, order of members, alignment — is argued but revisable.

### 13. Team Rules (p. 90)

The title is an accepted pun: each programmer has their preferred rules, but as a team *the team rules* — the team governs. The rule is simple: a single standard, applied by all, so that the software does not look written by a series of disagreeing individuals.

The FitNesse anecdote (2002) gives the actual procedure: a meeting of about ten minutes to fix brace placement, indentation size, naming of classes, variables and methods; then encoding these rules in the IDE formatter, and application from then on. The political point is explicit: "These were not the rules that I prefer; they were rules decided by the team" (p. 90). Martin followed them as a member of the team, not as an author.

The final argument is that of trust: a good system is a set of documents that read well; the reader must be able to assume that a formatting gesture seen in one file means the same thing in the others (p. 90).

### 14. Uncle Bob's Formatting Rules (p. 90-92)

The section is paradoxical: it announces rules, and contains only a listing. The introductory text is short: Martin's personal rules are very simple and illustrated by the code of `CodeAnalyzer.java` (Listing 5-6). The key sentence is a methodological manifesto: "Consider this an example of how code makes the best coding standard document" (p. 90). In other words, the formatting rule is not a list of prescriptions but an authoritative example — what the code does, rather than what a document says.

What Listing 5-6 actually shows, which can be noted without being presented as a stated rule:

- instance fields at the top of the class, unaligned;
- a constructor just after the fields, then the methods;
- a public static method (`findJavaFiles`) above its recursive private overload, itself above the instance methods;
- high level → low level order: `analyzeFile` calls `measureLine`, which calls `recordWidestLine`;
- no comments, including for `getMedianLineWidth`;
- regular indentations, opening braces at end of line;
- the use of `while ((line = br.readLine()) != null)` whose single-statement body is not braced — a detail the chapter does not comment on.

No numbered list of rules is given. It is a choice consistent with the thesis, but it leaves the reader to infer the rules — and makes the section hard to cite as a standard.

---

## 15. Figures and listings: what is missing from the source

The source file contains only text: the two figures are described but **absent**. This must be pointed out to avoid any invented reconstruction.

- **Figure 5-1** (p. 77), *File length distributions LOG scale (box height = sigma)*: described by the prose (seven projects, log scale, box = ± sigma/2, median = mean). The graph itself is not present.
- **Figure 5-2** (p. 85), *Java line width distribution*: described by the prose (regularity around 45, 40% of lines between 20 and 60, etc.). No raw data, no table.
- **Listings 4-1 to 4-8** and **5-1 to 5-6**: present, but text extraction has damaged some blocks. The javadocs of 4-2, 4-7 and 5-3 have misplaced `/**` and `*/`; the braces of 4-5, 4-8 and 5-6 are sometimes unbalanced (for example `private int lineCountForWidth` seems nested inside `getMedianLineWidth`, and the class closing is missing). These artifacts come from the source, not from the printed book; they must not be read as style choices.
- **Internal references not reproduced**: `[G10]` (vertical proximity) and `[G35]` (level of constants) refer to the general rules list of chapter 17, absent from this file. Likewise, references to listing 15-5 (p. 263) and listing 3-7 (p. 50) point outside the scope.

---

## 16. What the chapters do not say

**On comments.**

- No **measurable** criterion distinguishes a necessary comment from a substitute comment. Martin says to look for a better way and check accuracy, but gives neither test, nor decision heuristic, nor review procedure. Sorting relies on judgment.
- The chapter acknowledges that comments **age badly** without proposing a mechanism to keep them synchronized: no test, no lint, no review convention. The only answer is to write fewer.
- Nothing on the **docstrings** of languages with built-in documentation (Python, Rust, Go), nor on `///` comments that tools extract and check. The Javadoc model is treated as a single case.
- Nothing on the **language** of comments, spelling, translation, nor on generated comments (generated-code markers, formatter directives, `// eslint-disable`). Those comments are often functional and escape the framework.
- Nothing on **architecture** comments (ADRs, diagrams), commit messages, nor external documentation — although chapter 4 speaks of *nonlocal information* without addressing where that information should go.
- The tension between the idea that the only good comment is the one one avoided writing (p. 55) and the list of eight good comments is never explicitly resolved. The resolution is implicit: good comments are *accepted* failures.
- The chapter does not say **who** checks the accuracy of a clarification, nor when — code review? tests? The examples given (p. 57) are precisely those where verification is difficult.

**On formatting.**

- No **quantified and justified** rule: 200 lines, 500 lines, 120 columns, 10-minute meeting. The figures come from observing seven projects, without sampling method or statistical test. Martin concedes this for figure 5-1 (non-normal distribution, no claim to precision, p. 76).
- The chapter does not decide on **spaces vs tabs**, line endings, encoding, block length, modifier order, number of parameters. These subjects are left to formatters and style guides.
- The recommendation of an **automatic tool** (p. 76) partly contradicts the argument on operator precedence (p. 86): tools uniformize and destroy the nuances Martin values. No synthesis is proposed.
- The Uncle Bob's Formatting Rules section contains **no stated rule**, only a listing. The title promises a standard, the content delivers an example.
- Nothing on the effect of formatting on **diffs and review** — an argument that is decisive in practice, and consistent with the communication thesis.
- Nothing on the **costs**: reformatting time, noise in Git history, team resistance, trade-off between local and global style.

---

## 17. Agent reading

These two chapters are, for an agent that produces code, the most directly actionable in the book — and those where it is most likely to do badly, because its natural slope is exactly the one Martin denounces.

**Comments.**

1. **A comment is a refactoring ticket.** Before writing a line of comment, the agent must attempt replacement: name the condition (`isEligibleForFullBenefits`), extract the intermediate variable (`moduleDependees`), extract the function (`addExceptionAndCloseResponse`). If the replacement succeeds, the comment disappears. If the replacement fails for a nameable reason, the comment is legitimate.
2. **Never produce routine javadoc.** Agents massively generate `@param`s that repeat the parameter name, `@return`s that repeat the type, and function headers for three-line functions. It is the *mandated* case (p. 63) and *noise* (p. 64) combined. On nonpublic code, it is explicitly condemned (p. 71).
3. **Never leave commented-out code.** Deletion is safe: Git history keeps everything. An agent that comments *just in case* imposes a cleanup decision on the human and blurs the review.
4. **No journal, no byline, no decorative banner.** History and attribution are in Git. Position markers are tolerated in homeopathic doses, without trains of slashes.
5. **A TODO must be actionable.** Minimal form: disappearance condition and scope. A TODO that hides an unhandled `return null` is a hidden debt; the chapter explicitly asks not to use it as an excuse (p. 59).
6. **The comments that remain must say the why, not the what.** The model is the comment on the square root (p. 73): a decision, its justification, and the admission of its cost. A good agent comment looks like that — short, counter-intuitive, verifiable.
7. **Amplification and warning are the two most profitable forms.** Signalling that a `trim()` is functionally necessary, that a class is not thread-safe, that a test is disabled for a specific reason: these comments prevent regressions that tests do not cover.
8. **Do not copy a specification.** An RFC number, a link, a one-line constraint. The full RFC 2045 comment (p. 70) is the anti-model: it ages, it is unreadable in the editor, and it distracts attention from the tested code.
9. **No HTML in comments.** If documentation must be published, the tool handles it. An agent that writes `<p/>` and `&quot;` in a comment reproduces the abomination of p. 69.

**Formatting.**

10. **Conform, do not impose.** Style belongs to the team (p. 90). An agent must detect the existing formatter and configuration (`.editorconfig`, `prettier`, `spotless`, `gofmt`) and comply with it, even if its preferences differ. Introducing one's own style into an existing repository is a fault, not an improvement.
11. **Do not reformat out of scope.** A diff that changes 400 lines of whitespace to modify 3 lines of logic is unreadable and hides the real change. This is the direct application of the thesis: a diff is a message.
12. **Respect whitespace as units of meaning.** Separate concepts, densify what is related. Concretely: no blank between a field and its initialization, no useless comment between two related fields (Listing 5-3), a blank between methods.
13. **High level → low level order.** The caller above the callee makes the file skimmable and facilitates review. An agent that adds a method at the end of the file silently breaks this property: it must be inserted near its caller.
14. **Size signals.** A file exceeding ~500 lines, a class with ten fields, a line at 140 columns: these are not style faults, they are clues to split. The chapter says so for alignment (p. 87) and for files (p. 77).
15. **Indent, always, even short cases.** No compacted `if (x) return;` if the local style does not do it; no empty-loop semicolon at end of line. These micro-choices are reading traps, and the book treats them as communication bugs.
16. **Do not align.** Alignment of declarations and assignments is explicitly abandoned by Martin (p. 87) and destroyed by formatters. An agent that aligns produces a noisy diff for zero gain.

**Self-check grid before delivering a patch:**

- [ ] Has each added comment resisted an attempt to replace it with a name, a variable or a function?
- [ ] Do the remaining comments say *why*, and are they accurate with respect to the code as it is now?
- [ ] No commented-out code, no journal, no byline, no HTML?
- [ ] Do any TODOs carry a disappearance condition?
- [ ] Does the style follow the repository configuration, without out-of-scope reformatting?
- [ ] Does the method order respect the caller → callee flow?
- [ ] Are the sizes (file, class, line) within bounds, or do they signal a split to make?

The cross-cutting lesson is uncomfortable for an agent: its two most typical outputs — exhaustive generated documentation and global reformatting — are precisely the two anti-patterns these chapters describe. The discipline asked for is not to write more, but to move effort from comment to name, and from personal style to team convention.
