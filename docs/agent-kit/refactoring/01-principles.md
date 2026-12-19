# Refactoring — principles, tests, limits

Source: chapters 2, 4, and 5 (p. 46-88), plus the scattered warnings from the rest of the book. Pagination of the source file.

---

## 1. Two definitions, a single behavior

Fowler assumes two definitions, borrowed from Ralph Johnson's group, and finds the situation "annoying" but inherent in natural language (p. 46):

- **Noun**: "Refactoring (noun): a change made to the internal structure of software to make it easier to understand and cheaper to modify without changing its observable behavior" (p. 46).
- **Verb**: "Refactor (verb): to restructure software by applying a series of refactorings without changing its observable behavior" (p. 46).

A refactoring is "usually a small change", but can call for others: `Extract Class` typically involves `Move Method` and `Move Field` (p. 46). Hence "a couple of dozen individual refactorings" in a few hours.

**Is this cleanup?** Yes "in a way", but refactoring goes further: it provides a **technique** for cleanup "in a more efficient and controlled manner", because you know which refactorings to apply, how to limit bugs, and you test at every opportunity (p. 46).

### The two qualifications that lock down the definition (p. 47)

1. **The purpose** is to make the software easier to understand and to modify. Many changes do not modify observable behavior; only those aimed at understanding are refactorings.
2. **Observable behavior does not change**: "Any user, whether an end user or another programmer, cannot tell that things have changed."

### Refactoring ≠ optimization

Optimization also changes the internal structure, but "the purpose is different": it often makes the code harder to understand, and it is accepted in order to get the desired performance (p. 47). A refactoring that degrades readability to save cycles is not a refactoring.

### Refactoring ≠ rewriting

Rewriting starts from scratch. Opdyke presents it as an extreme, with two questions it leaves unanswered: "Who will foot the bill? How can you be sure that the new system does everything the old system used to do?" (p. 313). Refactoring is "a middle ground between the two extremes" — the other extreme being copy-modify, which propagates errors and corrupts the design (p. 313).

---

## 2. The Two Hats (p. 47)

Kent Beck's metaphor. Time is split between two **distinct** activities, which are sometimes alternated within minutes, but you must always know which one you are wearing.

| Hat | Rule |
|---|---|
| **Adding a feature** | Do not modify existing code; add capabilities; measure progress by tests added and then turned green. |
| **Refactoring** | Do not add features; only restructure. Do not add tests ("unless you find a case you missed earlier"); change tests only if an interface changes. |

"You should always be aware of which hat you're wearing" (p. 47).

**Consequence for an agent**: a diff that mixes a rename, a move, and new behavior cannot be reviewed. The book is explicit in chapter 15: during a refactoring, "your goal is to leave the code computing exactly the same answers it was when you found it. Nothing more, nothing less" (p. 335).

---

## 3. Why refactor (p. 47-49)

Fowler rejects the status of cure: "It is no "silver bullet." Yet it is a valuable tool, a pair of silver pliers that helps you keep a good grip on your code" (p. 47).

**1. Improve the design.** Without refactoring, the design rots: short-term changes or changes made without understanding the structure cause the structure to be lost, and "The harder it is to see the design in the code, the harder it is to preserve it, and the more rapidly it decays." Poorly designed code repeats the same thing in several places; eliminating duplication is therefore central. Nuance: reducing code volume **does not speed up** execution; it speeds up and secures **modification**. "By eliminating the duplicates, you ensure that the code says everything once and only once, which is the essence of good design" (p. 48).

**2. Make the software comprehensible.** The programmer is a reader of the code, and "that user is actually the most important": a few extra compilation cycles do not matter; what matters is that a one-hour change does not take a week. Moving from "saying exactly what you want" (speaking to the machine) to "saying exactly what you mean" (speaking to the future reader). Refactoring also serves to **understand unfamiliar code**: instead of taking a mental note, you modify the code to reflect your understanding, then test that understanding by re-running. Ralph Johnson: these early refactorings are like "wiping the dirt off a window so you can see beyond" (p. 48).

**3. Find bugs.** By refactoring, you deepen your understanding, feed it back into the code, and assumptions that become explicit make bugs hard to ignore. Kent Beck: "I'm not a great programmer; I'm just a good programmer with great habits" (p. 49).

**4. Program faster.** Apparently counterintuitive. Answer: "a good design is essential for rapid software development". Without good design, you move forward for a while and then slow down (searching for bugs, understanding, workarounds, patches). Refactoring prevents the design from deteriorating and can improve it (p. 49).

### Beck's argument: two values of a program (p. 51)

"Programs have two kinds of value: what they can do for you today and what they can do for you tomorrow." You know what needs to be done today, not tomorrow: "I know enough to do today's work. I don't know enough to do tomorrow's. But if I only work for today, I won't be able to work tomorrow at all."

Four things make a program hard to modify (p. 51):

- it is hard to read;
- its logic is duplicated;
- it requires modifying running code to add behavior;
- its conditional logic is complex.

So you want: readable, logic in a single place, changes that are safe for existing code, simple conditionals. Beck's definition: "Refactoring is the process of taking a running program and adding to its value, not by changing its behavior but by giving it more of these qualities that enable us to continue developing at speed" (p. 51).

---

## 4. When to refactor (p. 49-51)

### No dedicated slot

To the question "should we set aside two weeks every two months?": "In almost all cases, I'm opposed to setting aside time for refactoring. [...] Refactoring is something you do all the time in little bursts. You don't decide to refactor, you refactor because you want to do something else, and refactoring helps you do that other thing" (p. 49).

### The Rule of Three (Don Roberts, p. 49)

The first time, you just do it. The second time, you wince at the duplication but duplicate anyway. The third time, you refactor. "Three strikes and you refactor."

### The four legitimate triggers

**When adding a feature** (p. 49-50) — the most frequent. Two signals: (a) you have to understand code you are about to modify: "Whenever I have to think to understand what the code is doing, I ask myself if I can refactor the code to make that understanding more immediately apparent"; (b) the design gets in the way of the addition: "If only I'd designed the code this way, adding this feature would be easy." You do not lament the past, you fix it — "mostly I do it because I've found it's the fastest way".

**When fixing a bug** (p. 50). Refactoring makes the code comprehensible, and the active process helps locate the bug. "If you do get a bug report, it's a sign you need refactoring, because the code was not clear enough for you to see there was a bug."

**During a code review** (p. 50). Reviews spread knowledge and multiply ideas. Refactoring turns a suggestion into an immediate implementation: you see the code "with the suggestions in place" instead of imagining it, which allows a **second level** of ideas. Condition: small groups — "one reviewer and the original author work on the code together". For **design** reviews, prefer a larger group, UML diagrams, and scenarios with CRC cards: "So I do design reviews with groups and code reviews with individual reviewers" (p. 50). Culmination: XP pair programming, continuous review integrated into development, refactoring included (p. 51).

**When reading code** (p. 22). "I often refactor just when I'm reading some code. That way as I gain understanding about the program, I embed that understanding into the code for later so I don't forget what I learned."

### What to tell your manager (p. 52)

- Technically savvy manager: talk about **quality**, rely on studies showing that technical reviews reduce bugs and speed up development, present refactoring as the way to **apply review comments in the code**.
- Schedule-driven manager: advice acknowledged as controversial — "**Don't tell!**" The argument: professionals must deliver fast; if the design is unsuitable, refactoring first is faster; if a bug must be fixed, understanding is necessary. "A schedule-driven manager wants me to do things the fastest way I can; how I do it is my business" (p. 52).

**Agent reading**: this "Don't tell!" is advice for the circumstances, not a transparency standard. Do not turn it into a communication rule.

---

## 5. Indirection and refactoring (Beck sidebar, p. 52-54)

Epigraph by Dennis DeBruler: "Computer Science is the discipline that believes all problems can be solved with one more layer of indirection."

Most refactorings **add** indirection (big objects → small objects, big methods → small methods). Indirection is "a two-edged sword": every split creates one more thing to manage, and a chain of delegations can make reading harder. It must therefore be **minimized**, but it pays off in four cases (p. 53):

1. **Sharing logic**: a sub-method called from two places, a shared superclass method.
2. **Separating intention from implementation**: the name states the intention, the inside states how; if the inside is expressed in smaller intentions, the code communicates its structure.
3. **Isolating change**: a subclass for the case that changes, the other case left intact.
4. **Encoding conditional logic**: polymorphic messages replace conditionals, often reducing duplication while adding clarity and flexibility.

"The refactoring game: Maintaining the current behavior of the system, how can you make your system more valuable, either by increasing its quality or by reducing its cost?" (p. 53).

**Two uses**:

- **Add missing indirection** without changing behavior. Contrast with top-down speculative design: plan everything before writing, then "hang" the code on the skeleton — drawback: "too easy to guess wrong". With refactoring, "you are never in danger of being completely wrong".
- **Remove parasitic indirection** (rarer): intermediate methods that have become useless, a component believed to be shared or polymorphic but used in only one place. "When you find parasitic indirection, take it out" (p. 53-54).

---

## 6. The problems with refactoring (p. 54-56)

Introductory warning: a technique that greatly increases productivity hides its limits. "We know the benefits of refactoring. [...] But we haven't had broad enough experience to see where the limitations apply." The section is "shorter than I would like and [...] more tentative" (p. 54).

### Databases

Tight coupling to the schema, and above all **data migration**, "which can be a long and fraught task". For non-object databases: a separate software layer between the object model and the data model, isolating changes; it adds complexity but provides flexibility, essential with several databases or a complex schema outside your control. It can be created **progressively**, as parts of the object model become volatile. Object databases: automatic migration = less effort but **time cost**; otherwise heavy manual migration.

Consequence: you can freely move **behavior**, but you must be more careful about moving **fields**. Use accessors to simulate the move, then move and migrate all at once when the target is safe (only the accessors change) (p. 54).

### Published interfaces

Objects make it possible to change the implementation without changing the interface; yet many refactorings change the interface (`Rename Method` is the minimal example). No problem if you reach **all** callers. A problem only when the interface is used by code that cannot be found or modified: it becomes a **published interface** — "a step beyond a public interface" (p. 55).

Rule: keep the old and the new interface, at least until users react; the old one **calls** the new one; never copy the body ("that leads you down the path to damnation by way of duplicated code"); mark it `@deprecated`. Cost: extra methods to maintain, a heavier interface. Alternative: **do not publish prematurely**.

"Tip — Don't publish interfaces prematurely. Modify your code ownership policies to smooth refactoring" (p. 55). Observed case: a team of three where each published interfaces to the other two, with avoidable contortions; organizations with overly strict code ownership tend toward this; pair programming helps.

**Java case** (p. 56): adding an exception to `throws` is not a signature change, so delegation does not cover it; the compiler refuses. Options: a new method name + the old one calling it + converting the checked exception to an unchecked one; or throwing an unchecked exception while warning callers that it will become checked later. The author's preference: define one **package superclass exception** (e.g., `SQLException` for `java.sql`) and declare only that one in public methods.

### Designs that are hard to refactor

Data "very incomplete" (p. 56). One project made the move from a system without security requirements to a secure system possible but difficult. Pragmatic method: **imagine the refactoring** between alternatives; if it is easy, choose the simplest design even if it does not cover all foreseeable needs; otherwise, invest more in the design. "I do find such situations are in the minority."

---

## 7. When not to refactor (p. 56-57)

- **When it should be rewritten.** If the code is in such a mess that starting from scratch is simpler. "I admit that I don't really have good guidelines for it." A clear sign: the code **does not work** — often discovered while testing, when it is too buggy to be stabilized. "Remember, code has to work mostly correctly before you refactor" (p. 56).
- **Compromise**: refactor a large piece of software into strongly encapsulated components, then decide component by component. "a promising approach, but I don't have enough data to write good rules."
- **Near a deadline.** The productivity gain would arrive after the deadline. Ward Cunningham's metaphor: unfinished refactoring is **debt**; a little debt is sometimes necessary, but it carries **interest** (maintenance and extension cost), and too much interest becomes overwhelming. Debt must be managed by paying it back through refactoring (p. 56).
- **But**: outside an imminent deadline, do not postpone refactoring "because you haven't got time". "Not having enough time usually is a sign that you need to do some refactoring" (p. 57).

### The chapter 15 threshold

"You may even want to jump in and clean up every problem in sight. Don't. No manager wants to hear the team say it has to stop for three months to clean up the mess it has created. And, well, they shouldn't. A big refactoring is a recipe for disaster" (p. 335).

Instead: "discipline yourself to nibble away at the problem". Clean up for a few minutes the area where you are about to add a feature; add tests if necessary. "Refactoring first is less dangerous than adding new code. Touching the code will remind you how it works. You'll get done faster" (p. 335).

---

## 8. Refactoring and design (p. 57-58)

Refactoring is "a complement to design", not a substitute. Many consider *upfront* design as the essential part and programming as mechanics (the analogy of the engineer's blueprint and the building site), but software is "much more malleable, and it is all about thinking". Alistair Cockburn: "With design I can think very fast, but my thinking is full of little holes" (p. 57).

Refactoring **alone** (code the first idea, make it work, then shape it up) can produce good design; that is the image often attributed to XP, but "Although doing only refactoring does work, it is not the most efficient way to work" (p. 57). Even the extremists do a first design (CRC cards) before coding and refactoring.

What changes: the initial design must be **reasonable**, not **the** right one. You know that the best solution will emerge as the problem is understood, and that change no longer costs more. Consequence: increased **simplicity**. Previously, people looked for flexible solutions to absorb anticipated changes; flexibility costs, and "it's impossible to predict which pieces" will need it, so people add much more than necessary. With refactoring: "How difficult is it going to be to refactor a simple solution into the flexible solution?" If the answer is "pretty easy" — the usual case — implement the simple one. "You build the simplest thing that can possibly work" (p. 58).

**Agent reading**: this passage allows you not to anticipate every variation, **not** to ignore domain invariants. The book talks about design flexibility, not functional correctness.

---

## 9. Refactoring and performance (p. 59-60)

Explicit position: there is no school that ignores performance in the name of design purity or faster machines; software has been rejected for slowness, and "faster machines merely move the goalposts". Refactoring slows things down, but makes the software **tunable**. "The secret to fast software, in all but hard real-time contexts, is to write tunable software first and then to tune it for sufficient speed" (p. 59).

Three approaches:

1. **Time budgeting** (hard real-time): time/footprint budget per component, authorized trade-offs; essential for a pacemaker ("late data is always bad data"); overkill elsewhere.
2. **Constant attention**: every programmer optimizes continuously. Common and intuitive but "it does not work very well": changes that speed things up complicate the work, slow development, and the gain is often zero because improvements are scattered and made with a narrow perspective.
3. **Late profiling**: most programs spend most of their time in a small fraction of the code; optimizing uniformly wastes about "90 percent of the optimizations". So you build well-factored code, then open an optimization phase: profile, target hot spots, optimize in **small steps**, compiling, testing, and profiling again after each step; if there is no improvement, back out. Repeat.

Well-factored code helps twice: it frees up time that profiling concentrates in the right place; and it gives **finer granularity** for analysis (the profiler points to smaller units, easier to tune). "It slows the software in the short term while I'm refactoring, but it makes the software easier to tune during optimization. I end up well ahead" (p. 60).

### The two measurement anecdotes

**Ron Jeffries — "It Takes Awhile to Create Nothing" (p. 58-59).** The Chrysler payroll system slows down. Beck, Fowler, and Jeffries come up with good ideas; the profiler shows they are all off target: half the time is spent creating `date` objects with the same two values, through a string conversion done "for convenience of typing". Most were used to create `date range` objects, and most of those ranges were empty. The behavior had been extracted into a **factory method** for clarity: hence the possibility of returning an empty-range constant instead of creating one each time. "That change doubled the speed of the system", in five minutes. Moral: "Even if you know exactly what is going on in your system, measure performance, don't speculate. You'll learn something, and nine times out of ten, it won't be that you were right!" (p. 59).

**Rich Garzaniti — Optimizing a Payroll System (p. 61-62).** Migration to GemStone. The `ProfMonitor` profiler reveals the creation of 12,000-byte strings, too large for the garbage collector, thus **paged to disk** on every creation, built three at a time per output record. Fixed with a cache, then by writing directly to a stream. Results: forecast of more than 1,000 hours, 40 hours at the start, ~18 after a month, 12 at launch, 9 after a year. Finally: "The system wasn't designed with threads in mind, but because it was so well factored, it took us only three days to run in multiple threads" (p. 61-62).

---

## 10. Historical origin (p. 60-62)

It is impossible to date the birth of the term; good programmers have always cleaned up their code. This book promotes refactoring as a **key element of the process**.

- **Ward Cunningham and Kent Beck**, Smalltalk since the 1980s. Smalltalk is "particularly hospitable to refactoring": dynamic environment, short cycle, well-defined interfaces limiting the impact of change. They made it part of their process (today XP).
- **Ralph Johnson** (Univ. of Illinois, Gang of Four): frameworks, the role of refactoring in an effective and flexible framework.
- **Bill Opdyke**, Johnson's doctoral student, came from telephone switches (accumulated complexity, difficult changes). Research from the viewpoint of a **tool builder**: refactorings useful for C++, preserved semantics, proof, tooling. "Bill's doctoral thesis [Opdyke] is the most substantial work on refactoring to date" (p. 61).
- **John Brant and Don Roberts**: the **Refactoring Browser** for Smalltalk (chapter 14).
- **Fowler**: a project with Kent shows him the gap in productivity and quality; frustration at the lack of a book aimed at working programmers — "So, with their help, I did" (p. 61).

OOPSLA 1992 anecdote: Opdyke presents his work, Fowler thinks "Interesting, but not really that important. Boy was I wrong!" (p. 61).

---

## 11. Building the test safety net (ch. 4, p. 73-84)

### The precondition

"If you want to refactor, the essential precondition is having solid tests" (p. 73). Even with an automation tool, tests remain necessary: "It will be a long time before all possible refactorings can be automated".

### Self-testing code

Observation: writing code is a small fraction of the time; most of it goes to **debugging**. Trigger: OOPSLA '92, "Classes should contain their own tests". Interpretation: each class has its `test` method, added with each increment. Problem: tests produce console output that must be checked — "boring". Solution: put the expected output in the code and compare; the method then only prints "OK". The class is **self-testing**.

> "Make sure all tests are fully automatic and that they check their own results" (p. 73).

Tests become as easy to run as a compilation. Run on every compilation, they boost productivity: an introduced bug is caught immediately, hence localized in the work of the last few minutes. "Bugs that once had taken an hour or more to find now took a couple of minutes at most" (p. 74). Then tests are written immediately after each bit of functionality, not at the end of the increment: "These days I hardly ever spend more than a few minutes debugging."

> "A suite of tests is a powerful bug detector that decapitates the time it takes to find bugs" (p. 74).

**The best time to write a test is before programming**: it forces you to ask what needs to be done, focuses on the **interface** rather than the implementation, and gives a clear stopping criterion — "when the test works" (p. 74).

Framing: the book is about refactoring, not testing; the chapter only gives a starting point for Java. "Refactoring requires tests. If you want to refactor, you have to write tests" (p. 74).

### JUnit, minimally (p. 74-79)

- **Test class**: `FileReaderTester extends TestCase`, constructor taking the method name. The framework uses **COMPOSITE**: suites contain raw cases or other suites.
- **Fixture**: sample objects. `setUp()` creates, `tearDown()` tears down; methods are empty in `TestCase`. Each case runs `setUp`, the body, then `tearDown`: "It is important to run setUp and tearDown each time so that the tests are isolated from each other" (p. 82).
- **Suite**: `suite()` builds a `TestSuite` and adds cases to it; the method name is bound by **reflection** — "I just treat it as magic" (p. 76).
- **Output**: one dot per test, the duration, "OK", and the number of tests. "This simple feedback is essential to self-testing code. Without it you'll never run the tests often enough" (p. 77).
- **Failure**: `.F` / `!!!FAILURES!!!` / `Run: 1 Failures: 1 Errors: 0`. `assertEquals` provides `expected:"m" but was:"d"`.
- **Deliberately cause failure**: Fowler often starts by making the test fail, either by modifying the code under test or with a wrong expected value, to prove that the test runs and really tests what he thinks it tests. "This may be paranoia, but you can really confuse yourself when tests are testing something other than what you think they are testing" (p. 78).
- **Failures vs errors**: an assertion failure is not an exception. "they tend to turn up differently and the debugging process is different" (p. 78).

### Unit vs functional tests (p. 79-80)

| | Unit | Functional |
|---|---|---|
| For whom | the programmer's productivity; "Making the quality assurance department happy is just a side effect" | the customer; they check the whole software |
| Scope | a class, a package; assumes the rest is correct | end to end, black box as much as possible |
| Team | the developer | another team, which enjoys finding bugs |
| Tools | JUnit | GUI tools, homegrown tools |

**Fix loop**: change the production code **and** add a unit test that exposes the bug. "When you get a bug report, start by writing a unit test that exposes the bug" (p. 80).

### Adding tests (p. 80-84)

- **Risk driven**, not "test every public method": you look for today's or tomorrow's bugs. Do not test trivial accessors.
- **Paradox**: trying to test too much leads to not testing enough. "You get many benefits from testing even if you do only a little testing." Target the most worrying areas.
  > "It is better to write and run incomplete tests than not to run complete tests" (p. 80).
- **Boundary conditions**: first character, last, end of file, reading past the end.
  > "Think of the boundary conditions under which things might go wrong and concentrate your tests there" (p. 82).
- **Mindset**: "I'm playing the part of an enemy to code. I'm actively thinking about how I can break it" (p. 83).
- **Expected errors**: "Don't forget to test that exceptions are raised when things are expected to go wrong" (p. 83).
- **When to stop**: you cannot prove the absence of bugs; exhaustive coverage rules exist, "but don't let them get to you": diminishing returns, risk of discouragement.
  > "Don't let the fear that testing can't catch all bugs stop you from writing the tests that will catch most bugs" (p. 84).
- **Inheritance**: three abstract classes with three subclasses each give nine alternatives but **twenty-seven combinations**. Fowler does not test all combinations but each alternative, according to risk and independence.
- **Difference from production code**: "it is okay to copy and edit test code". You start from a base case and decline variants, then factor out what is genuinely common.

> "Build a good bug detector and run it frequently. It is a wonderful tool for any development and is a precondition for refactoring" (p. 84).

### Frequency

"Run your tests frequently. Localize tests whenever you compile—every test at least every day" (p. 77). While refactoring, you run only a subset for the area being worked on, because they must be **fast**; otherwise you are tempted not to run them — "Don't give in to that temptation—retribution will follow".

---

## 12. Reading a catalog entry (ch. 5, p. 85-88)

Five parts:

1. **Name** — "The name is important to building a vocabulary of refactorings."
2. **Summary** — situation + action, with a before/after sketch in code or UML.
3. **Motivation** — why, and **when not** to do it.
4. **Mechanics** — a concise procedure, "somewhat terse, usually without explanations of why the steps are done that way". Each step "as small as possible"; Fowler often takes larger steps, but "if I run into a bug, I back out the step and take the smaller steps" (p. 85). The steps also serve as a **checklist**.
5. **Examples** — "of the laughably simple textbook kind", deliberately minimal, "certainly not examples of good business object design" (p. 85).

**Reading warnings**: the catalog is "by no means comprehensive or watertight" (p. 85); the examples often leave the code imperfect, so that each entry is self-contained; `double` for money is there for simplicity and "I strongly advise against using doubles for money in commercial software" (p. 85). The examples are in Java 1.1, with Java 2 made explicit when the refactoring differs.

### Finding references (p. 86-87)

"Enlist the computer to help you."

- **Text search**: most languages see programs as text files. The access level indicates the scope to cover.
- **Do not replace blindly**: inspect every reference; homonyms and different signatures are the traps.
- **Compiler help**: remove the old element and let the compiler report dangling references. Three limits: (a) it is wrong when an element is declared several times in a hierarchy; (b) it can be too slow; (c) it does not see **reflection** — "If you use reflection, all such bets are off" (p. 87).
- **Memory-based environments**: reference lookup through menus, often superior to text search.

### Maturity (p. 87-88)

The **basic technique** — small steps, frequent tests — has been proven for years: "I'm confident that the basic idea of refactoring is very stable". The refactorings in the book are his personal notes; "I have used them all". But personal use ≠ reduction into mechanical steps: "be aware of what you are doing", adapt like a recipe.

Declared limits: refactorings described for **single-process** systems; patterns not exhaustive — "not even for all the Gang of Four patterns"; catalog "a starting point", not an end point: "You will doubtless find gaps in them" (p. 88).

---

## 13. Errata and artifacts noted in the file

Never to **copy as is**:

| Page | Problem |
|---|---|
| p. 20 | Return type `int` instead of `double` in `amountFor`; Java silently rounds, tests fail. **Genuine** error by the author, fixed afterwards. |
| p. 94 | `result = each.getAmount();` instead of `+=` in the second version of `getOutstanding()`. |
| p. 99 | Tautological step: "Use Replace Temp with Query on the temp". |
| p. 101 | `Introduce Explaining Variable` example mangled by OCR. |
| p. 118 | "pass the 0source object as a parameter" — stray character. |
| p. 125 | List of exposure options for `Extract Class` truncated (`[unreadable text]`). |
| p. 128 | Figure 7.1 "Simple delegation" missing. |
| p. 143 | `setCustomer(String arg) { _customer = new Customer(customer); }` uses the field instead of the parameter. Genuine bug. |
| p. 150 | "biwise xor" for *bitwise*. |
| p. 171 | Altered sentence: "If the client [were to] modify the set after passing it in". |
| p. 176 | `Replace Record with Data Class` has **no** *Example* section. |
| p. 180-181 | List presented as "code to delete" printed without strikethrough. |
| p. 195 | `isNotEligableForDisability()` in the sketch vs `isNotEligible...` in the code. |
| p. 205 | "polymorphsim" for *polymorphism*. |
| p. 235 | `Preserve Whole Object` example with a duplicated before/after block: the temporaries supposedly removed are still there. |
| p. 262 | `Pull Up Method` stops after the deletions, with no final state. |
| p. 266 | "Pull Down Method" used for `Push Down Method`. |
| p. 281-286 | Extraction artifacts in `Form Template Method`: orphan `+ "\n";`, broken strings. |
| p. 289 | `class MyStack extends Vector` is still shown at the step where the declaration must be removed. |
| p. 290 | "flip side of Replace Delegation with Inheritance": read *Replace Inheritance with Delegation*. |
| p. 300 | Figures 12.5 and 12.6 are swapped. |
| p. 313 | Broken numbering of the four reasons not to refactor. |
| p. 320 | URL `st-www.cs.vivc.edu` (read `uiuc.edu`). |
| p. 326-336 | *Design Patterns* dated 1985 in the endnotes, 1995 in the bibliography. |

**Working rule**: a code quotation taken from this file must be reconstructed from the mechanics and the tests, never copied from the OCR listing.
