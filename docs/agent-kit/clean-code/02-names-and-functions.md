# Chapters 2 and 3 — Names and functions (p. 17-52)

Chapter 2 treats the name as the compression layer of code: it must carry the context a reader does not have before their eyes. Chapter 3 makes the function the unit where that context unfolds, one level of abstraction per function. Both chapters share the same success criterion, the cost of reading, measured by the number of questions a reader still has to ask. Their rules are almost always signals — a boolean argument, a `switch`, an error code — rather than prohibitions, and the author explicitly acknowledges this. Chapter 2 is written by Tim Ottinger, chapter 3 by Robert C. Martin; the difference in tone is noticeable, the first reasons about language, the second about refactoring a real file.

*All references `(p. N)` refer to the printed page, never to the PDF page.*

## Chapter 2 — Meaningful Names (Tim Ottinger, p. 17-30)

The opening is an observation of scale: one names variables, functions, arguments, classes, packages, files, directories, jars, wars and ears; it is everywhere, so one might as well do it well (p. 17, paraphrase). The chapter does not propose a theory of naming, but a collection of writing rules, several of which contradict each other if read out of context.

### Table of rules

| Rule | Bad example | Good example | Page |
|---|---|---|---|
| Reveal intent | `int d; // elapsed time in days` | `int elapsedTimeInDays;` | 18 |
| Do not disinform | `accountList` when it is not a `List`; `hp`, `aix`, `sco` | `accounts`, `accountGroup` | 19 |
| Avoid subtle variants | `XYZControllerForEfficientHandlingOfStrings` / `...StorageOfStrings` | a difference visible without re-reading | 20 |
| Meaningful distinctions | `a1`, `a2`; `ProductInfo` / `ProductData` | `source`, `destination` | 21 |
| Pronounceable | `genymdhms`, `DtaRcrd102`, `pszqint` | `generationTimestamp`, `recordId` | 22 |
| Searchable | `7`, `e`, `34`, `5` | `MAX_CLASSES_PER_STUDENT`, `WORK_DAYS_PER_WEEK` | 22-23 |
| No type encoding | `PhoneNumber phoneString` | no encoding: the type is in the type | 24 |
| No member prefix | `m_dsc` | `description` | 24 |
| Unencoded interfaces | `IShapeFactory` | `ShapeFactory` + `ShapeFactoryImp` | 24 |
| No mental mapping | `r` for the private URL of scheme and host | the name of the concept | 25 |
| Class names | `Manager`, `Processor`, `Data`, `Info`, a verb | `Customer`, `WikiPage`, `AddressParser` | 25 |
| Method names | a name without a verb | `postPayment`, `deletePage`, `isPosted` | 25 |
| No "cute" name | `HolyHandGrenade`, `whack`, `eatMyShorts` | `DeleteItems`, `kill`, `abort` | 26 |
| One word per concept | `fetch` / `retrieve` / `get` for the same idea | a single verb, applied everywhere | 26 |
| No pun | `add` for inserting into a collection | `insert`, `append` | 27 |
| Solution domain | a business term where the computing term exists | `AccountVisitor`, `JobQueue` | 27 |
| Problem domain | a purely computing term for a business concept | the business word | 27 |
| Useful context | isolated `state`, `number`, `verb` | `Address` class, `GuessStatisticsMessage` class | 27-29 |
| No gratuitous context | `GSD` prefix on all classes; `GSDAccountAddress` | `Address`, `PostalAddress`, `MAC`, `URI` | 29-30 |

### What "reveal intent" means

The name must answer the big questions: why the object exists, what it does, how one uses it. Hence the operational criterion: "If a name requires a comment, then the name does not reveal its intent." (p. 18). The comment is treated as a bandage on a name that failed, not as additional information.

The example `getThem()` (p. 18) is instructive because the code is *simple*: three variables, two constants, no complicated expression. The problem is not complexity but what the author calls *implicity*, "the degree to which the context is not explicit in the code itself" (p. 18). Four questions remain unanswered in the source: what `theList` contains, what index zero means, what `4` means, what the returned list is for (p. 18-19). Renaming to `getFlaggedCells()` with `gameBoard`, `STATUS_VALUE` and `FLAGGED` changes neither an operator nor a nesting level, and yet the code becomes readable (p. 19). The methodological lesson: naming means moving context from the reader's head into the text.

The next move is the most important of the chapter: replacing `int[]` with a `Cell` class equipped with `isFlagged()` (p. 19). Naming a concept strongly enough makes it become a type, and the type absorbs magic numbers. In other words, the naming rule produces a design rule; it is not a cosmetic exercise.

### Tensions in chapter 2

**Disinformation against container encoding.** The naive rule would be "call a list a list". The footnote overturns it: even if the container *is* a `List`, it is probably better not to encode the type in the name (p. 19, n. 1). The real rule is therefore not "be accurate about the type" but "name the concept, not the implementation". `accounts` beats `accountList` in both cases, for two different reasons: a lie in one case, unnecessary coupling in the other.

**Length: three rules that cross.** The chapter asserts that long names beat short names for searching (p. 22), that "The length of a name should correspond to the size of its scope" (p. 22-23, reference [N5]), and, on page 30, that short names are generally better *provided they are clear*. The three hold together if one understands that length is paid at declaration and reimbursed at every occurrence: a name used once in three lines can be short, a public name used everywhere must be searchable. The implicit corollary, never formulated as such: length is a function of frequency of use, not of the importance of the concept.

**Searchable: the constant against the name.** The criterion is the tool, not elegance: `MAX_CLASSES_PER_STUDENT` can be grepped, `7` cannot, because the digit appears in file names, other constants and unrelated expressions (p. 22). The case is worse for a long number, where a digit inversion creates a bug that escapes search. The letter `e` is disqualified as a variable because it is the most frequent letter in English (p. 22). The example on page 23 is the most demonstrative: `s += (t[j]*4)/5` becomes a series of named constants (`realDaysPerIdealDay`, `WORK_DAYS_PER_WEEK`, `NUMBER_OF_TASKS`) and the function grows longer — the author accepts this, recalling that `sum` itself is not a good name but is at least searchable. The printed calculation contains a typo (`realdays` instead of `realTaskDays`), flagged below.

**Single letters.** "Single-letter names can ONLY be used as local variables inside short methods" (p. 22), and `i`, `j`, `k` remain tolerated as loop counters by tradition, `l` never (p. 25). The exception is explicitly based on convention, not readability: it is an admission that the general rule is probabilistic.

**Series and noise: the false distinction.** Three processes produce different names without producing different meaning. The numeric series (`a1`, `a2`, …, `aN`) is the opposite of intentional naming: it is not disinforming, it is non-informative (p. 21); `copyChars(char a1[], char a2[])` reads better with `source` and `destination`. Noise words (`Info`, `Data`) are a disguised definite article: `ProductInfo` and `ProductData` distinguish nothing (p. 21). Container suffixes (`NameString`, `CustomerObject`) are worse, because they suggest a difference in nature that does not exist — and if `Name` could be a float, the disinformation rule would be violated (p. 21). The test is simple: if one cannot say what the alternative name brings, it brings nothing. The case `getActiveAccount` / `getActiveAccounts` / `getActiveAccountInfo` (p. 21) shows that the problem is not academic: without a convention, nobody knows which to call.

**One word per concept against the pun.** The two rules make only one if taken seriously: there must be a bijection between words and concepts. "One word per concept" forbids three verbs for one action (`fetch`/`retrieve`/`get`, p. 26); "no pun" forbids one verb for three actions (the `add` of a collection that adds nothing, p. 27). Lexical consistency is therefore not the repetition of a word, it is the stability of a correspondence. Martin adds the choice criterion: keep `add` only if parameter lists and return values are semantically equivalent (p. 27).

**Solution domain against problem domain.** The defect is the solution domain, because readers are programmers and `AccountVisitor` or `JobQueue` (p. 27) are immediately understood. The problem domain takes over when no adequate computing term exists, with a specific benefit: the maintainer can question a business expert (p. 27). The sharing criterion is therefore "who can answer the question": a developer colleague, or a domain expert.

**Context: two symmetrical failures.** Too little context (`state` alone in a method, p. 28) and too much context (`GSDAccountAddress`, p. 29) fail for the same reason, the reader has to filter. The preferred solution is structural — an `Address` class (p. 28) — the prefix being only a "last resort" (p. 27). The `GSD` case adds a tooling argument: prefixing all classes ruins autocompletion, one types `G` and gets the whole system (p. 29). On `GSDAccountAddress`, ten of the seventeen characters are redundant or off-topic (p. 29).

**Encodings: the only allowed exception is the implementation.** Hungarian notation, `m_` prefixes, `I` prefix: all condemned, with their history (Fortran, BASIC, C Windows API, p. 23). The passage on interfaces is a design argument disguised as a naming rule: the user of an interface does not need to know they are handed an interface; so if something must be encoded, encode the implementation (`ShapeFactoryImp`, or even `CShapeFactory`, p. 24). The price of this position is accepted: the implementation name becomes ugly so that the public name stays clean.

**Pronounceable and "cute".** The criterion of pronounceability is social: "If you can't pronounce it, you can't discuss it without sounding like an idiot." (p. 22). The `genymdhms` anecdote (p. 22) shows the real cost — newcomers must have the variables explained to them, then speak an invented language. "Cute" (`HolyHandGrenade`, `whack`, `eatMyShorts`, p. 26) is the same problem taken to its limit: a funny name is memorable only to those who share the joke and remember it. The instruction is clear: "Choose clarity over entertainment value." (p. 26).

**Mental mapping.** The section is short but it moves the argument from style to ethics. `r` for the private URL of scheme and host is not unreadable: it is an exercise in mental agility, and the author concedes that whoever remembers it is clearly very intelligent (p. 25). The distinction he draws is that of the intelligent programmer and the professional programmer: the second knows that clarity comes first and puts their power at the service of others (p. 25). The formula `c` because `a` and `b` are taken (p. 25) is the limiting case: the name no longer encodes anything, it encodes the alphabetical order of declaration.

### Class and method names (p. 25)

Classes and objects are nouns or noun phrases: `Customer`, `WikiPage`, `Account`, `AddressParser`. To avoid: `Manager`, `Processor`, `Data`, `Info` — words that do not say what the object is but what one would like it to do — and a verb, which would turn a class into an action (p. 25).

Methods are verbs or verb phrases: `postPayment`, `deletePage`, `save`. Accessors, mutators and predicates follow the JavaBean convention: `get`, `set`, `is` (p. 25). The most operational point is elsewhere: when a constructor is overloaded, the author wants static factories named after their arguments — `Complex.FromRealNumber(23.0)` rather than `new Complex(23.0)` — and suggests making constructors private to force their use (p. 25). It is the same idea as keyword arguments (p. 43): put in the name the information the signature does not carry.

### Listings 2-1 and 2-2 (p. 28-29)

`printGuessStatistics(char candidate, int count)` declares `number`, `verb`, `pluralModifier` as locals, fills them in an `if/else if/else`, then formats a message (Listing 2-1, p. 28). The author's diagnosis is twofold: the function is a little too long and the variables run through the whole function, so that their context must be guessed. The correction (Listing 2-2, p. 29) consists in creating `GuessStatisticsMessage`, promoting the three variables to fields, then splitting into `createPluralDependentMessageParts`, `thereAreNoLetters`, `thereIsOneLetter`, `thereAreManyLetters`.

The reasoning is worth isolating: context is not added by a prefix, it is added by a *boundary*. Once the variables are attached to an object, the long function can be cut because each piece shares a named state. Context and function size are therefore not two subjects: the first makes the second possible.

Two caveats the book does not formulate: the three `thereAre...` methods are almost identical (they assign the same three fields with different values), which borders on the duplication condemned in chapter 3; and moving from one object to three mutable fields introduces shared state that nothing protects. The text does not discuss them.

### Final Words (p. 30)

The chapter ends with a useful admission: the difficulty of naming is a difficulty of description and shared culture, hence a problem of teaching, not of technique, commerce or management — which explains why many do not learn it. Second admission: the fear of renaming. The author rejects it, relying on the fact that one does not memorize names, that tools handle it, and that the final criterion is that code reads like paragraphs and sentences (p. 30, paraphrase).

## Chapter 3 — Functions (p. 31-52)

The introduction is historical: routines and subroutines, then programs, subprograms and functions of the Fortran/PL-1 era; only the function survives, and it is the first line of organization of every program (p. 31, paraphrase). The chapter is therefore founded on a thesis of structure, not style.

### The path Listing 3-1 → 3-2 → 3-3

The material is `HtmlUtil.testableHtml` in FitNesse (Listing 3-1, p. 32-33), chosen because it is long, duplicated, full of opaque strings and obscure types. The test proposed to the reader is a reading test: three minutes to understand (p. 32). The diagnosis fits in one sentence: too many things at too many levels of abstraction, strange strings and calls mixed with nested `if`s driven by flags (p. 33).

Listing 3-2 (p. 33) achieves the same intention in nine lines, by extracting methods and renaming. Listing 3-3 (p. 35) reduces it to three useful lines: a test, a call, a return. The progression is not cosmetic: each step removes a mixed level of abstraction. Note that 3-2 is already short and yet condemned — this is the measure of the chapter's requirement.

### Anatomy of Listing 3-1 (p. 32-33)

The structure of the original code deserves to be unfolded, because it is what makes the duplication invisible. The body of `testableHtml` contains two symmetrical `if (pageData.hasAttribute("Test"))` blocks. In the first:

1. if `includeSuiteSetup`, look up the inherited page `SUITE_SETUP_NAME` via `PageCrawlerImpl.getInheritedPage`, get its full path, render it via `PathParser.render`, then add `"!include -setup ."` + path + newline;
2. look up the inherited page `"SetUp"`, same processing chain, same suffix.

In the second, interspersed with `buffer.append(pageData.getContent())`:

3. look up `"TearDown"`, same chain, with `"!include -teardown ."`;
4. if `includeSuiteSetup`, look up `SUITE_TEARDOWN_NAME`, same chain, same directive.

The pattern repeated four times is therefore: *look up an inherited page, render its path, build an include directive, add it to the buffer*. What varies: the page name and the directive type. What does not vary: the same steps. That is why Listing 3-1 "does more than one thing" in the chapter's sense: it does the same thing four times at a low level, plus assembly at a high level. And that is why the duplication is hard to spot by eye: the four occurrences are not contiguous and one of the conditions (`includeSuiteSetup`) is a flag.

Two details the text does not point out and which weigh: the variable `includeSuiteSetup` carries the name of a condition although it is a parameter, and the second block tests the same condition as the first without anything guaranteeing consistency between the two tests.

### Small! (p. 34-35)

"The first rule of functions is that they should be small. The second rule of functions is that they should be smaller than that." (p. 34). The author immediately specifies that he cannot justify this rule with references: it is forty years of trial and error, functions of 3,000 lines, series of 100 to 300 lines, and functions of 20 to 30 lines. The justification is biographical, and the text acknowledges it.

The historical argument is more interesting than the rule: in the 1980s one said "one screen", which was worth 24 × 80 on a VT100; today a large screen fits 150 characters and 100 lines, but lines must not be 150 characters and functions must not be 100 lines (p. 34). The hardware constraint has disappeared, the reading constraint has remained. The field formula: functions should "almost never" be 20 lines long (p. 34).

The concrete reference is Kent Beck's Sparkle program: functions of two, three or four lines, each "transparent", each telling a story and leading to the next (p. 34). It is the model, not the limit case.

### Blocks and Indenting (p. 35)

Mechanical corollary: the body of an `if`, `else`, `while` must fit on one line, and that line should be a function call — which keeps the function short and gives a name to the block. Second corollary: no deep nesting, one level of indentation, two at most. It is the first rule in the book that is automatically verifiable.

### The chapter's thresholds

| Dimension | Asserted threshold | Page |
|---|---|---|
| Length | "almost never" 20 lines; the observed ideal is 2 to 4 | 34 |
| Indentation | 1 level, 2 at most | 35 |
| Block body | one line, if possible a function call | 35 |
| Arguments | 0 ideal, 1 good, 2 acceptable, 3 to avoid, >3 exceptional | 40 |
| `switch` | a single occurrence, polymorphic creation, hidden | 39 |
| `return` | multiple tolerated if the function is short | 49 |
| `try` | first word of the function, nothing after `catch`/`finally` | 47 |

This table is the most quotable part of the chapter, and also the most fragile: none of these thresholds is derived from a measurement, and several are explicitly preferences, not measurements. It must be read as a set of defaults for review, not as a standard.

### Do One Thing (p. 35-36)

The chapter quotes the adage: "FUNCTIONS SHOULD DO ONE THING. THEY SHOULD DO IT WELL. THEY SHOULD DO IT ONLY." (p. 35). It immediately shows its weakness: one can argue that Listing 3-3 does three things — test whether the page is a test page, include setups and teardowns, render the HTML.

The resolution is the theoretical point of the chapter: these three steps are *one level of abstraction below the name*. The function can therefore be described as a `TO` paragraph: to render the page with setups and teardowns, one checks that it is a test page, and if so one includes the setups and teardowns; in all cases one renders the HTML (p. 36, paraphrase of the `TO` paragraph). If a function contains only the steps located one level below its name, it does one thing. The raison d'être of the function is exactly that: decomposing a named concept into steps of the next level.

Hence an extraction test, more operational than the adage: a function does more than one thing if one can extract from it another function whose name is not a simple restatement of the implementation (p. 36, reference [G34]). Extracting `includeSetupsAndTeardownsIfTestPage` does not change the level of abstraction: it is a restatement, hence a false split. The criterion is therefore *semantic and relative to the name*, not syntactic — which makes it powerful and impossible to automate.

### Sections within Functions (p. 36)

A symptom: if a function visibly divides into sections — declarations, initializations, sieve — it does several things. The example refers to `generatePrimes` in Listing 4-7, page 71, outside this excerpt. The reasoning is negative: the absence of sections is a necessary condition, not a sufficient one.

### Three definitions of "one thing"

The chapter actually gives three criteria, which it does not rank:

1. **The name criterion.** The function contains only steps located one level below its name (p. 36). This is the underlying criterion, and the only one that produces a stable judgment.
2. **The extraction criterion.** If one can extract a function whose name is not a restatement of the implementation, then there was more than one thing (p. 36, [G34]). It is an operational test, but it depends on the available vocabulary: a creative person will always find a name.
3. **The symptom criterion.** Visible sections, a `switch`, a flag, internal duplication signal a missed split (p. 36, 39, 41). These are clues, not proofs.

The three coincide in the book's examples, which gives the illusion of a single criterion. In practice, criterion 1 decides and the other two alert. An agent that applies only criteria 2 and 3 produces fragmented code with plausible names, without any guarantee of coherence.

### One Level of Abstraction per Function (p. 36-37)

Listing 3-1 violates the rule demonstratively: `getHtml()` is very high, `String pagePathName = PathParser.render(pagePath);` is intermediate, `.append("\n")` is very low (p. 36). The mixture has two effects: the reader no longer knows whether an expression is an essential concept or a detail, and, like broken windows, details attract other details (p. 36-37). It is the first occurrence of a quasi-aesthetic argument — proliferation — in a chapter that claims to be mechanical.

### Reading Code from Top to Bottom: The Stepdown Rule (p. 37)

"We want the code to read like a top-down narrative." (p. 37). Each function is followed by those of the immediately lower level of abstraction, so that one reads the program by descending one level at a time. The canonical form is the `TO` paragraph:

- *To include the setups and teardowns*, include the setups, then the content of the test page, then the teardowns.
- *To include the setups*, include the suite setup if it is a suite, then the ordinary setup.
- *To include the suite setup*, look up "SuiteSetUp" in the parent hierarchy and add an inclusion statement with its path.
- *To search the parent*… (p. 37)

The author recognizes that the rule is very hard to learn and yet is the key: it keeps functions short and guarantees "one thing" (p. 37). The logical link is important — the STEPDOWN RULE is not a layout preference, it is the mechanism that makes the definition of "one thing" applicable. It is also a *declaration order* rule: the reader descends, so the file must descend.

### Switch Statements (p. 37-39)

Observation: a `switch` is hard to make small, even with two cases, and by nature it does N things (p. 37). The example is `Payroll.calculatePay` (Listing 3-4, p. 38), which dispatches on `e.type`. Four defects are listed: it grows with each new type, it does more than one thing, it violates SRP (more than one reason to change) and OCP (it changes with each added type). The worst is elsewhere: `isPayday`, `deliverPay` and a host of others will have the same structure (p. 38). The problem is not the function, it is the pattern that replicates.

The solution (Listing 3-5, p. 39) is the ABSTRACT FACTORY: the `switch` is buried in the factory, which creates the `Employee` derivatives; the rest of the system goes through the interface and polymorphic dispatch. The general rule is triply conditional: a `switch` is tolerated if it appears a single time, if it serves to create polymorphic objects, and if it is hidden behind an inheritance relation the rest of the system does not see (p. 39, reference [G23]). The author adds that each circumstance is unique and that he sometimes violates the rule — the only explicitly fallible formulation of the chapter.

### Use Descriptive Names (p. 39-40)

`testableHtml` becomes `SetupTeardownIncluder.render` (p. 39). The name says what the function does, and the private methods receive names of the same register, `isTestable`, `includeSetupAndTeardownPages`. The principle invoked is Ward's: "You know you are working on clean code when each routine turns out to be pretty much what you expected." (p. 39). Half the work consists in finding these names, and it is easier when the function is small and focused — causality goes both ways.

The chapter explicitly allows long names: better a long descriptive name than a short enigmatic one, and better a long name than a long comment (p. 39). It recommends trying several names and re-reading the code with each, IDEs making renaming trivial, and notes that a good name hunt often causes restructuring (p. 40). Finally, phrasing consistency: `includeSetupPages`, `includeSuiteSetupPage`, `includeSetupPage` form a series; the absence of `includeTeardownPages` in the list is immediately noticeable (p. 40) — consistency produces an expectation, and the expectation disappoints usefully.

### Function Arguments (p. 40-43)

"The ideal number of arguments for a function is zero (niladic)." (p. 40). Then one, then two, three to avoid, more than three with exceptional justification — and then it should not be used anyway (p. 40). The reason is conceptual cost: each argument is a detail the reader must interpret. The example is the `StringBuffer` in Listing 3-7: it could have been passed as an argument, but `includeSetupPage()` reads better than `includeSetupPageInto(newPageContent)`, because the argument is at a different level of abstraction from the name (p. 40).

Second cost, that of testing: zero arguments is trivial to cover, one remains simple, two complicate, more than two make exploring combinations discouraging (p. 40). "Arguments are hard. They take a lot of conceptual power." (p. 40).

| Form | Book's example | Verdict | Page |
|---|---|---|---|
| Niladic (0) | `report.appendFooter()`, obtained by redesign | ideal | 40, 45 |
| Monadic (1) | `fileExists("MyFile")`, `fileOpen("MyFile")`, `passwordAttemptFailedNtimes(n)` | acceptable if one of the three canonical forms | 41 |
| Flag | `render(true)`, `render(boolean isSuite)` | to be banned, split into two functions | 41 |
| Dyadic (2) | `writeField(outputStream, name)`, `Point(0,0)`, `assertEquals(expected, actual)` | costly; acceptable if cohesion and natural order | 42 |
| Triad (3) | `assertEquals(message, expected, actual)`, `assertEquals(1.0, amount, .001)` | to avoid; sometimes pedagogically justified | 42 |
| Argument object | `makeCircle(Point center, double radius)` | recommended as soon as 2-3 arguments form a concept | 43 |
| Argument list | `format(String, Object...)`, `monad(Integer...)` | equivalent to a single argument; same rules | 43 |

**Common monadic forms.** Three legitimate uses: ask a question about the argument (`boolean fileExists("MyFile")`), transform the argument and return it (`InputStream fileOpen("MyFile")`), or signal an event (`void passwordAttemptFailedNtimes(int attempts)`) — the last form being to be handled with care, because it changes system state without a return (p. 41). Everything else is to be avoided: `void includeSetupPageInto(StringBuffer pageText)` uses an output argument for a transformation, and `StringBuffer transform(StringBuffer in)` is better than `void transform(StringBuffer out)`, even if the implementation simply returns its input (p. 41). The criterion is the *form* expected by the reader, not efficiency.

**Flag arguments.** "Flag arguments are ugly." (p. 41). A boolean in a signature announces that the function does two things, one depending on the value. The book accuses itself: in Listing 3-7, `render(true)` is incomprehensible, and hovering over the call to see `render(boolean isSuite)` helps only a little; it should have been `renderForSuite()` and `renderForSingleTest()` (p. 41). The flag is therefore treated as a symptom of a missed split, not as a naming problem.

**Dyads.** `writeField(name)` slides past the eye, `writeField(outputStream, name)` forces a pause to learn to ignore the first parameter — and the parts one ignores are where bugs hide (p. 42, paraphrase). Two arguments remain legitimate when they are the ordered components of a single value (`new Point(0,0)`), not when they are simply juxtaposed (`outputStream`, `name`). Even `assertEquals(expected, actual)` is a problem: the order is a convention, and inversion is frequent. Three remedies are given: make the method a member of the object (`outputStream.writeField(name)`), make the object a field of the class, or extract a `FieldWriter` class that takes the stream in the constructor (p. 42). Dyads are not diabolical, they cost.

**Triads.** "significantly harder" difficulty, the problems of order, pause and ignorance being more than doubled (p. 42). `assertEquals(message, expected, actual)` is the textbook bad case: one reads the message thinking one is reading the expected value. `assertEquals(1.0, amount, .001)` is an acceptable triad, because the third argument is a useful reminder — floating-point equality is relative (p. 42). The difference between the two is not the number, it is what the extra argument teaches the reader.

**Argument objects.** Beyond two or three arguments, some form a concept: `makeCircle(double x, double y, double radius)` becomes `makeCircle(Point center, double radius)` (p. 43). This is not cheating: variables that travel together deserve a name.

**Argument lists.** `String.format("%s worked %.2f hours.", name, hours)` is actually dyadic, because varargs are treated identically and are equivalent to a `List` (p. 43). The same rules apply: `monad(Integer...)`, `dyad(String, Integer...)`, `triad(String, int, Integer...)`, no further.

**Verbs and keywords.** The function name must give the order and meaning of the arguments. `write(name)` is a correct verb/noun pair, `writeField(name)` is better (p. 43). The "keyword" form encodes argument names in the function name: `assertExpectedEqualsActual(expected, actual)` removes the order problem (p. 43).

### Have No Side Effects (p. 44)

"Side effects are lies." (p. 44). The function promises one thing and does another, modifying the state of its class, its parameters or globals. The example is `UserValidator.checkPassword` (Listing 3-6, p. 44): the function checks the password, but calls `Session.initialize()` on success, which the name does not say. The cost is temporal coupling: `checkPassword` can be called only at safe times, otherwise the existing session is overwritten (p. 44).

The proposed exit is instructive for its weakness: renaming to `checkPasswordAndInitializeSession`, which certainly violates the principle of the function that does only one thing (p. 44). The author therefore prefers the honest name to the short name, while showing that the real remedy is to remove the effect, not to document it. It is one of the rare places in the chapter where two rules are explicitly in conflict and where the author only half decides.

### Output Arguments (p. 45)

`appendFooter(s)` is ambiguous: is `s` the footer or the report? The signature `public void appendFooter(StringBuffer report)` removes the doubt, but at the price of a check: anything that forces one to open the declaration produces the equivalent of a double take, a cognitive break to avoid (p. 45). The object-oriented solution is `report.appendFooter()`. The rule: if a function must change a state, let it change that of its owning object.

### Command Query Separation (p. 45-46)

"Functions should either do something or answer something, but not both." (p. 45). The counterexample is `public boolean set(String attribute, String value)`, which assigns and returns a success. Hence `if (set("username", "unclebob"))`, where `set` is a verb whose sentence reads like an adjective: if the username was already set to unclebob (p. 45). Renaming to `setAndCheckIfExists` does not help the sentence; the real solution is to separate the command from the query: `attributeExists("username")` then `setAttribute("username", "unclebob")` (p. 46).

### Prefer Exceptions to Returning Error Codes (p. 46-48)

Returning an error code is a sneaky violation of COMMAND QUERY SEPARATION, because the command becomes an expression in a predicate (p. 46). `if (deletePage(page) == E_OK)` does not have the verb/adjective ambiguity, but forces immediate error handling and produces deeply nested structures: three calls, three `else`s, three messages (p. 46). Exceptions separate the nominal path from error handling and flatten the code: three calls in a `try`, one `catch` that logs.

The gain is presented as cognitive above all: the happy code reads in one go, and the error is handled in a single place.

### Extract Try/Catch Blocks (p. 46-47)

`try/catch` blocks are ugly in themselves: they blur the structure and mix error handling with normal processing. The body of the `try` and the body of the `catch` must therefore be extracted into functions. The result is `delete(Page)` which only handles the error, `deletePageAndAllReferences(Page)` which only deletes, `logError(Exception)` which only logs (p. 47). The `delete` function becomes simple enough to be ignored after reading.

### Error Handling Is One Thing (p. 47)

Direct application: handling the error is one thing, so a function that handles errors does nothing else. Syntactic consequence of a rare precision: if the word `try` is present, it must be the first word of the function, and there must be nothing after the `catch`/`finally` blocks (p. 47). It is the most mechanizable rule of the chapter.

### The Error.java Dependency Magnet (p. 47-48)

The example is `public enum Error { OK, INVALID, NO_SUCH, LOCKED, OUT_OF_RESOURCES, WAITING_FOR_EVENT; }`. Such a class is a dependency magnet: many classes import it, so any change forces recompilation and redeployment (p. 47). Perverse pressure: programmers reuse old codes rather than add new ones, because adding costs a global redeployment (p. 48). Exceptions, derived from a base class, are added without recompilation — the author sees an illustration of OCP (p. 48, n. 12).

### Don't Repeat Yourself (p. 48)

Listing 3-1 contains the same algorithm four times: `SetUp`, `SuiteSetUp`, `TearDown`, `SuiteTearDown`. The duplication is hard to see because it is intertwined and non-uniform, but it quadruples the cost of any modification and quadruples the risk of omission (p. 48). It is eliminated by the `include` method of Listing 3-7.

The chapter then broadens the thesis: "Duplication may be the root of all evil in software." (p. 48), and it enlists Codd's normal forms, object-oriented inheritance, structured programming, AOP and COP as so many anti-duplication strategies. It is the most ambitious generalization of the chapter, and the least supported.

### Structured Programming (p. 48-49)

Recall of Dijkstra's rules: one entry point, one exit, a single `return`, no `break`/`continue`, never `goto` (p. 48). The author's position: these rules bring almost nothing to very short functions; they are valid for large functions (p. 49). So, if functions are small, multiple `return`s, occasional `break` and `continue` are harmless and sometimes more expressive. `goto` remains condemned, because it only makes sense in large functions (p. 49).

### The conflict the chapter does not name

Three requirements of the chapter contradict each other in practice: do one thing, do not repeat yourself, and keep descriptive names. Splitting into small functions often produces almost identical variants — this is exactly what Listing 2-2 of the previous chapter does, with its three `thereAre...` methods. Conversely, factoring out duplication produces functions with parameters (`include(String, String)`, p. 51) that carry their name less well. The book gives no arbitration: it treats DRY and "one thing" as two compatible virtues, whereas the second chapter itself provides a counterexample.

The defensible position, consistent with the whole, is that the duplication to remove is that of *knowledge* — the format of the include directive, the page search algorithm — and not that of *form*. Three methods that assign three different fields do not duplicate knowledge, they express three cases. The text does not make this distinction; it is useful nonetheless, because it avoids factoring things that have only their silhouette in common.

### How Do You Write Functions Like This? (p. 49)

A procedural answer, and one of the most honest in the book: first versions are long, nested, with endless argument lists, arbitrary names, with duplication — but covered by unit tests. Then one massages the code: extractions, renamings, removal of duplication, reduction, reordering, sometimes class extraction, tests always green. "I don't write them that way to start. I don't think anyone could." (p. 49). The chapter is therefore not a production standard, it is an *output* standard, reached by refactoring.

### The role of tests in the argument

Tests appear twice, and each time as a condition of possibility rather than as a subject. First, on the cost of arguments: the more there are, the more discouraging covering combinations becomes (p. 40). Then, on the method: the test suite covers every clumsy line and allows massaging the code without breaking (p. 49).

The explicit link is missing: it is because the tests are there that refactoring is safe, and therefore the output standard is reachable. A reader who retains the rules without the safety net of tests retains the riskiest part of the chapter.

### Conclusion (p. 49-50)

Each system is built on a domain-specific language designed by programmers; functions are its verbs, classes its nouns. "The art of programming is, and has always been, the art of language design." (p. 49). Good programmers think of the system as a story to tell, and the hierarchy of functions is the narrative of actions. The conclusion thus shifts the criterion: the cleanliness of a function is not a local property, it is the quality of its contribution to a language.

### SetupTeardownIncluder (Listing 3-7, p. 50-52)

The final listing is the refactored version of `testableHtml`, and it must be read as the demonstration of the whole chapter.

**The facade.** Two public static `render` methods: `render(PageData)` delegates to `render(pageData, false)`, and `render(PageData, boolean)` builds an instance then calls the private `render(boolean)` (p. 50). The public API therefore remains dyadic with a flag — exactly what page 41 condemns. The author accepts it: callers were already passing that flag and he wanted to limit the refactoring to the function and below (p. 41). This is the most explicit place in the chapter where a rule is sacrificed to compatibility, and it must be noted as such.

**The private constructor as context collection.** It fills in `pageData`, `testPage` (`pageData.getWikiPage()`), `pageCrawler` (`testPage.getPageCrawler()`) and `newPageContent` (a `StringBuffer`) (p. 50). This is the answer to the argument problem of page 40: the `StringBuffer` is no longer passed to each call, it has become a field, and `includeSetupPage()` can be read without parasitic detail. The price is a mutable, non-reentrant stateful object — the book does not mention it.

**The private `render`.** Four lines: assign `isSuite`, test `isTestPage()`, include if necessary, return the HTML (p. 50). A single level of abstraction, and the flag is consumed once to become a field, which avoids propagating it.

**The chain, level by level.** The call graph reads like the chapter plan:

```
render(PageData)                  → render(pageData, false)
render(PageData, boolean)         → new SetupTeardownIncluder(pageData).render(isSuite)
  render(boolean)                 → isTestPage ? includeSetupAndTeardownPages ; getHtml
    includeSetupAndTeardownPages  → includeSetupPages, includePageContent,
                                    includeTeardownPages, updatePageContent
      includeSetupPages           → [isSuite] includeSuiteSetupPage, includeSetupPage
      includeTeardownPages        → includeTeardownPage, [isSuite] includeSuiteTeardownPage
        include(pageName, arg)    → findInheritedPage, getPathNameForPage, buildIncludeDirective
          findInheritedPage       → PageCrawlerImpl.getInheritedPage
          getPathNameForPage      → pageCrawler.getFullPath + PathParser.render
          buildIncludeDirective   → append("\n!include " + arg + " ." + path + "\n")
```

Each line is a level; no function mixes two lines of the graph. This is the simplest verification of the STEPDOWN RULE: if one can draw this graph in layers and each body contains only calls from the next layer, the rule is respected. The graph is reconstructed from the degraded source (see below), but the nesting is unambiguous.

A naming detail the chapter does not point out: three methods are called `render`, two static and one instance, with different signatures (`PageData`, `PageData + boolean`, `boolean`). It is a coherent overload in the Java sense, but it is also three things under one word — exactly what the "one word per concept" rule of chapter 2 seeks to avoid. The author accepts it because the public name is the same contract.

**The descent.** `includeSetupAndTeardownPages()` lists four steps: `includeSetupPages()`, `includePageContent()`, `includeTeardownPages()`, `updatePageContent()` (p. 50). It is the `TO` paragraph of Listing 3-3 made executable. Then `includeSetupPages()` includes the suite setup if `isSuite`, then the setup; `includeTeardownPages()` includes the teardown, then the suite teardown if `isSuite` (p. 51). The asymmetry of the two conditions is not a detail: the suite setup comes first, the suite teardown last, which justifies keeping `isSuite` as state rather than passing it as an argument to each method.

**The end of duplication.** The four cases differ only by two strings: the page name (`SuiteResponder.SUITE_SETUP_NAME`, `"SetUp"`, `"TearDown"`, `SUITE_TEARDOWN_NAME`) and the directive type (`"-setup"`, `"-teardown"`). Hence `include(String pageName, String arg)`, which calls `findInheritedPage`, `getPathNameForPage`, then `buildIncludeDirective` (p. 51). The duplication repeated four times in Listing 3-1 is reduced to a single code path.

**What the factoring leaves behind.** `include` is a dyad of two `String`s without cohesion, and the second parameter is a magic string that encodes a directive; the chapter, so severe on flags, does not comment on this encoding. `buildIncludeDirective` reconstructs the line `"\n!include " + arg + " ." + pagePathName + "\n"` (p. 51-52), that is, the format Listing 3-1 wrote by hand. The result is shorter, more homogeneous, and the format remains a detail enclosed in a method — which is precisely the desired result.

**The assessment.** The listing illustrates the complete chain: descriptive name, static facade, constructor that captures context, single-level methods, duplication eliminated, format confined. It also illustrates the limits: a flag remains in the public API, the object is stateful, and two bare `String`s carry the variation. A listing that applies the rules is not a listing without compromises.

## Listings and figures: state of the text

| Element | Page | State |
|---|---|---|
| Listing 2-1 (`printGuessStatistics`) | 28 | Complete and readable |
| Listing 2-2 (`GuessStatisticsMessage`) | 29 | Complete and readable |
| Listing 3-1 (`HtmlUtil.testableHtml`) | 32-33 | Complete, split across two pages, long |
| Listing 3-2 (refactor) | 33 | Complete |
| Listing 3-3 (re-refactor) | 35 | Complete |
| Listing 3-4 (`Payroll.calculatePay`) | 38 | Complete |
| Listing 3-5 (`Employee` and factory) | 39 | Complete; typo `SalariedEmploye` (p. 39) |
| Listing 3-6 (`UserValidator`) | 44 | Complete |
| Listing 3-7 (`SetupTeardownIncluder`) | 50-52 | **Degraded**: most closing braces have disappeared, block order is scrambled (`render` closes before `isTestPage`), indentation alone allows reconstructing the nesting |
| Listing 4-7 (`generatePrimes`, p. 71) | 36 | **Absent** from this excerpt, only referenced |
| Search example `realDaysPerIdealDay` | 23 | **Degraded**: the calculation uses `realdays`, an undeclared identifier (typo in the text) |
| `try/catch` example of `deletePage` | 46 | **Degraded**: the `catch` appears before the closing brace of the `try` |
| Notes 2 and 3 on page 34 | 34 | Mixed numbering, both notes are printed on the same line |
| Callout "FUNCTIONS SHOULD DO ONE THING" | 35 | Present; it is not a figure but a callout |

No identifiable graphical figure in these pages. Some passages are set in very short lines (p. 20, 26, 35, 48), which suggests a sidebar or float whose layout is lost in extraction: the text is continuous, the graphical object is not. To be treated as a conversion artifact, not as missing book content.

## What the chapters do not say

- **No proof.** The author admits it for function size (p. 34). There is neither measurement, nor defect study, nor correlation between length and maintenance cost. The cited figures (3,000, 100-300, 20-30 lines) are an autobiography, not data.
- **No stable exit criterion for "one thing".** The criterion depends on the name and the level of abstraction, hence on judgment. Two developers can extract different sets without violating the text.
- **Nothing on over-splitting.** The chapter pushes to extract, but never says when a function is too small, nor how to avoid the cascade of one-call methods. Listing 3-3 is presented as an ideal, which suggests that the limit is very low, without being defined.
- **Nothing on execution cost.** The claim that small functions are preferable discusses neither inlining, nor the call stack, nor languages without optimization: the question is never asked.
- **Nothing on public APIs.** Renaming is presented as inexpensive (p. 30, p. 40), which holds for private code or an IDE that refactors the whole repository. The cost of renaming a public contract, a serialization format or a URL is not addressed.
- **Nothing on exceptions themselves.** The chapter recommends exceptions rather than error codes, but addresses neither their hierarchy, nor Java's checked exceptions (context of the time), nor the cost of an overly broad `catch` — although the example on page 47 catches `Exception`.
- **Nothing on concurrency or state.** `SetupTeardownIncluder` is an object with mutable fields; `Session.initialize()` is a global effect. The chapter reasons on a single thread of execution.
- **Nothing on internationalization or culture.** Naming is assumed to be English-speaking and humor assumed to be shared, which is precisely the point of "cute" — but no rule is given for non-English-speaking teams.
- **Nothing on testability beyond arguments.** The link between arguments and tests is quantitative (combinations), not qualitative.

## Agent reading

What these two chapters give an agent is a **cost model of reading**, not a checklist.

1. **A name is a context cache.** `getThem()` forces the reader to load four external facts; `getFlaggedCells()` inlines them. An agent that writes code for a human must consider each identifier as an opportunity to remove a question, and each explanatory comment as the admission of a failed name (p. 18). Practical corollary: if an agent must comment a variable, it must first try to rename it.

2. **The extraction test [G34] is half mechanizable.** An agent can detect that a function contains several levels of abstraction (high-level calls mixed with `append`s, arithmetic, literals), but it cannot decide alone whether the extracted name is a restatement or a real concept. This is the point where the agent must propose, not apply.

3. **Signals are more reliable than rules.** A boolean in a parameter, a `switch` on a type, a returned error code, a function that assigns and returns: these are syntactically detectable patterns, and each points to a splitting defect. An agent can flag them with a low false-positive rate, which is more useful than announcing "this function does more than one thing".

4. **The STEPDOWN RULE is a file-order rule.** It translates directly into a generation convention: public function first, then the following levels in call order. An agent that generates a module can apply it without understanding the domain, and the result is readable even if the split is imperfect.

5. **The writing sequence matters more than the result.** Chapter 3 explicitly says that nobody writes clean code on the first try (p. 49). For an agent, this legitimizes a two-step flow: produce a version that works and is tested, then refactor under tests. An agent that tries to write the final version directly often produces elegant and wrong code; an agent that refactors without tests produces broken and elegant code.

6. **Limits not to cross without asking.** Renaming a public API, changing the signature of an exported method, replacing error codes with exceptions: these are contract changes, not refactorings. The book presents them as local improvements; in a real repository, they have a coordination cost that the text ignores.

7. **The final criterion is not conformity.** The conclusion of chapter 3 (p. 49) shifts the goal: functions must form a language. A codebase that respects all the rules and whose names tell nothing has failed Ward's test (p. 39). Conversely, `SetupTeardownIncluder` violates its own rule on flags and remains a good example — which is perhaps the most useful lesson of the chapter: rules serve to see compromises, not to deny them.

### Diagnostic table

| Observable signal | Reading | Proposed action | Page |
|---|---|---|---|
| A comment describes what a name does | the name failed | rename before commenting | 18 |
| A container name (`List`, `Map`, `[]`) | implementation encoding | name the concept | 19, 24 |
| A suffix `Info`, `Data`, `Object`, `String` | noise | remove the suffix or change the concept | 21 |
| A series `a1`, `a2` or a one-letter name outside a short loop | non-information | name by role | 21-22, 25 |
| A boolean in the signature | function with two behaviors | split into two functions | 41 |
| A `switch` on a type | missing polymorphism | ABSTRACT FACTORY + interface | 39 |
| A function that modifies a parameter | output argument | method on the object, or return | 45 |
| A function that acts and returns a status | CQS violated | separate command and query | 45-46 |
| A returned error code tested in an `if` | coupling and nesting | exceptions | 46 |
| A `try` that is not the first word | mixed error handling | extract the body, isolate the `catch` | 47 |
| A shared `Error` enumeration | dependency magnet | exception hierarchy | 47-48 |
| The same block copied | duplication | extract, name the common concept | 48 |
| Three `return`s in a 5-line function | false problem | leave as is | 49 |

### What an agent cannot decide alone

Three judgments remain beyond syntactic analysis: the level of abstraction of an expression (depends on the domain), whether an extracted name is a "restatement" (depends on vocabulary), and the degree of detail useful to the reader (depends on the audience). An agent can produce candidates and measurements — number of arguments, indentation depth, presence of flags, textual duplication — but the decision to split remains a design decision. The chapter itself provides no algorithm: it provides examples and an aesthetic criterion, which is probably all that can be provided.
