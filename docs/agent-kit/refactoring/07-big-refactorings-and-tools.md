# Big refactorings, industrial reality, tools, rhythm

Source: chapters 12 to 15 and bibliography (p. 293-337). The last four chapters are not a catalog: they deal with **conducting** a project, the **resistance** of organizations, **tooling**, and **know-how**.

---

## 1. Big Refactorings (Kent Beck and Martin Fowler, p. 293-310)

### The nature of the game (p. 293)

Chapters 6 to 11 gave "the individual "moves" of refactoring"; what is missing is "a sense of the whole "game"". Three essential differences:

1. **The steps are much less detailed.** "the steps aren't nearly as carefully spelled out as in the previous refactorings" — because situations vary too much: "When you are adding a parameter to a method, the mechanics are clear because the scope is clear. When you are untangling an inheritance mess, every mess is different."
2. **Duration.** Small refactorings take minutes or an hour; "We have worked at some of the big refactorings for months or years on running systems." Consequence: it is impossible to stop production to tidy up; you must "make like Hansel and Gretel and nibble around the edges, a little today, a little more tomorrow".
3. **Conduct.** "you should be guided by your need to do something else"; "Do the refactorings as you need to add function and fix bugs. You don't have to complete the refactoring when you begin." You stop as soon as the real task is reached.

Three acknowledged properties, which small refactorings lack:

- **No immediate gratification**: "You will have to have a little faith that you are making the world a little safer for your program each day" (p. 293).
- **Team coordination**: "The big refactorings require a degree of agreement among the entire programming team that isn't needed with the smaller refactorings" — the whole team must know that a big refactoring is "in play". Illustration with the joke of two guys pushing a car in opposite directions at the top of a hill (p. 293).
- **No complete example**: showing each big refactoring in full would require "easily … a hundred pages each. We know this, because Martin tried it"; the examples are reduced to "a few sketchy diagrams".

**Underlying justification**: "Accumulation of half-understood design decisions eventually chokes a program as a water weed chokes a canal" (p. 294). The metaphor is extended: half-understood decisions spread their effects like a weed its tendrils, and "No one or two or even ten individual actions will be enough to eradicate the problem".

**Methodological caveat**: "These are examples of the kind of thing, rather than any attempt to cover the whole ground" (p. 294). Refactoring research has focused on the small ones; talking about the big ones is "very new" and comes mostly from Kent Beck's experience, "which is greater than anyone's with doing this on a large scale".

---

### 1.1 Tease Apart Inheritance — p. 294-300

**Situation.** "You have an inheritance hierarchy that is doing two jobs at once." → "Create two hierarchies and use delegation to invoke one from the other."

**Motivation.** "Inheritance is great. It helps you write dramatically "compressed" code in subclasses" (p. 295): a single method can weigh more than its size depending on its position in the hierarchy. But usage degrades imperceptibly: a small subclass, then another, and a week later "you are swimming in spaghetti. Without a paddle".

Three evils of the mess: code duplication, "the bane of the programmer's existence"; harder changes, because resolution strategies are scattered; incomprehensible code — you can no longer say "This hierarchy here, it computes results" but only describe the tabular subclasses and, under each, the subclasses by country.

**Detection heuristic (p. 296).** "If every class at a certain level in the hierarchy has subclasses that begin with the same adjective, you probably are doing two jobs with one hierarchy."

**Mechanics.**
1. Identify the distinct tasks; draw a two-dimensional grid (or three, four, "if your hierarchy is a real mess and you have some really cool graph paper"), axes labeled by the tasks. More than two dimensions ⇒ repeated applications, one at a time.
2. Decide which task stays in the current hierarchy and which migrates.
3. `Extract Class` on the common superclass to create the secondary-task object + instance variable.
4. Create subclasses of the extracted object for each original subclass; initialize the variable.
5. `Move Method` in each subclass to transfer the behavior.
6. Delete the emptied subclasses.
7. Continue until all have disappeared; then consider `Pull Up Method` / `Pull Up Field`.

**Example.** `Deal` → `Active Deal`, `Passive Deal` → `Tabular Deal`. Origin story: `Deal` displayed a single transaction; someone wanted a table, hence the experimental subclass; then "Oh, you want tables of passive deals, too? No problem, another little subclass". Two months later, "the deal logic is tangled with the presentation logic" (p. 297).

Grid: deal type (active/passive) × presentation style (single/tabular). Choice of axis: "The dealness of the object is far more important than the presentation style" (p. 298), so `Deal` stays. Then, immediately, a more prosaic criterion: "Practically speaking, we should probably leave alone the job that has the most code associated with it, so there is less code to move." **Two criteria coexist without being ranked.**

Anticipated objection: "Don't we have more classes now than we did before? How is this supposed to make my life better?" Answer: "It is true that sometimes you have to take a step backward before you can take two steps forward"; the extracted hierarchy can almost always be simplified afterwards, but "it is safer to take the refactoring one step at a time than to jump ten steps ahead to the already simplified design" (p. 299).

**Result.** "When we've done this refactoring, we've always been able to dramatically simplify the extracted class and often further simplify the original object" (p. 300). Active/passive and single/tabular end up carried by "a couple of variables"; "You don't need subclasses at all".

**Cost.** Temporary passage through more classes; one step at a time; duration of the category: "months or years". The example explicitly asks the reader to "imagine it happening": it is not walked through.

---

### 1.2 Convert Procedural Design to Objects — p. 300-302

**Situation.** "You have code written in a procedural style." → "Turn the data records into objects, break up the behavior, and move the behavior to the objects."

**Motivation.** Anecdote: a client imposes two absolute principles on its developers — "(1) you must use Java, (2) you must not use objects" (p. 301). "although Java is an object-oriented language, there is more to using objects than calling a constructor. Using objects well takes time to learn."

Target situation: "long procedural methods on a class with little data and dumb data objects with nothing more than accessors". Often-forgotten nuance: "We are not saying that you should never have objects with behavior and little or no data" — small strategy objects are legitimate when you want behavior to vary, but they remain small and answer a precise need.

**Mechanics.**
1. Each record type becomes a "dumb data object" with accessors; in a relational database, one table → one object.
2. Gather all the procedural code into a single class — singleton "for ease of reinitialization" or static methods.
3. Split each long procedure with `Extract Method` and friends; `Move Method` puts each piece into the appropriate dumb data class.
4. Continue until the original class has no behavior left. "If the original class was a purely procedural class, it's very gratifying to delete it."

**Example.** No example of its own: reference to the chapter 1 example, "particularly the first stage, in which the statement method is broken up and distributed".

**Limit.** The refactoring says nothing about choosing responsibilities; it does not guarantee a good split, only a move of behavior toward the data.

---

### 1.3 Separate Domain from Presentation — p. 302-306

**Situation.** "You have GUI classes that contain domain logic." → "Separate the domain logic into separate domain classes."

**Motivation.** MVC (Smalltalk-80) as reference: "The gold at the heart of MVC is the separation between the user interface code (the view, these days often called the presentation) and the domain logic (the model)" (p. 303). Benefits: two complex parts made more modifiable; multiple presentations of the same logic.

Field observation: "this is not how most people who work with GUIs do their design". Most client-server environments impose a "logical two-tier design: the data sits in the database and the logic sits in the presentation classes", and "The environment often forces you toward this style of design, making it hard for you to put the logic anywhere else".

**Mechanics.**
1. One domain class per window.
2. For a grid, a class representing the rows, held in a collection on the domain class.
3. Examine the window's data: purely UI use → stays; domain use without display → `Move Method`; mixed use → `Duplicate Observed Data`.
4. Examine the logic: `Extract Method` to separate display and business logic, then `Move Method`.
5. Result: "presentation classes that handle the GUI and domain objects that contain all the business logic. The domain objects will not be well factored, but further refactorings will deal with that" (p. 303). **The refactoring delivers a separation, not a clean model.**

**Example.** An order entry and pricing program, relational database, all behavior in `Order Window`. Creation of `Order` and `OrderLine`. Guiding choice: "We work from the window rather than the database" (p. 305) — starting from the database is "a reasonable strategy, but our biggest risk is mixing presentation and domain logic". Reading trick: examine the embedded SQL statements, "Data pulled back from SQL statements is domain data" (p. 305).

Simple case: the `codes` field is not displayed directly and is not an AWT component → direct `Move Field`. Hard cases: AWT components both displayed and used by the domain → `Duplicate Observed Data` mandatory. "This is a slow process." Concrete, verifiable completion indicator: "You can get a nice sense of completion by removing the import of java.sql from the order window."

**Risk-based arbitration rule (p. 305-306), decisive formulation**: "you have to pay attention to where your risk is". If the presentation/domain mix is the main risk, separate everything before the rest; if something else takes priority (e.g., pricing strategies), first extract the logic from the high-risk area. "If you can refactor and leave some logic in the window, do so to address your biggest risk first."

**Limit.** The resulting model is "a long way from being well factored" (p. 306); no cost measurement.

---

### 1.4 Extract Hierarchy — p. 306-310

**Situation.** "You have a class that is doing too much work, at least in part through many conditional statements." → "Create a hierarchy of classes in which each subclass represents a special case."

**Motivation.** Typical story: you believe a class implements one idea, then discover "that it is really implementing two or three or ten". You add "a flag and a couple of tests", then another month later, and "A year later you have a real mess: flags and conditional expressions all over the place" (p. 307). The Swiss Army knife metaphor, which ends up opening cans, cutting small trees, "shine a laser point at reluctant presentation bullet items, and, oh yes, I suppose cut things".

**Restrictive condition of applicability.** "The strategy here works only if your conditional logic remains static during the life of the object. If not, you may have to use Extract Class before you can begin separating the cases from each other" (p. 307). A state that varies during the object's lifetime invalidates the subclass approach.

**Rhythm warning.** "Don't be discouraged if Extract Hierarchy is a refactoring that you can't finish in a day. It can take weeks or months to untangle a design that has become snarled. Do the steps that are easy and obvious, then take a break. Do some visibly productive work for a few days. When you've learned something, come back and do a few more easy and obvious steps" (p. 307). This is the clearest statement of nibbling.

**Mechanics — variant A, variations still uncertain (p. 308).**
1. Identify a variation; if it can change during the object's lifetime, `Extract Class` to isolate it.
2. Create a subclass for that case and apply `Replace Constructor with Factory Method` on the original.
3. Copy, one by one, the methods containing the conditional logic into the subclass, then simplify them using what can be asserted about instances of the subclass; `Extract Method` in the superclass if necessary.
4. Continue until the superclass can be declared abstract.
5. Empty the overridden methods and declare them abstract.

**Mechanics — variant B, variations clear from the start.**
1. One subclass per variation.
2. `Replace Constructor with Factory Method`. If the variations are marked by a type code: `Replace Type Code with Subclasses`; if they can change during the object's lifetime: `Replace Type Code with State/Strategy`.
3. `Replace Conditional with Polymorphism` on the conditional methods; isolate the part that varies alone with `Extract Method`.

**Example.** A power billing program: `Customer` and `Billing Scheme`, the latter concentrating conditionals — summer/winter rates, residential, small business, "lifeline", disability plans. Choose a recurring aspect, the disability plan, create the subclass, make the factory depend on disability, then copy `createBill` into the subclass and simplify it: `if (disabilityScheme()) doSomething` becomes `doSomething` (p. 309-310). And "If disabilities are exclusive of the business scheme we can eliminate any code that is conditional on the business scheme".

Recommended hygiene: separate variable code from stable code via `Extract Method` and `Decompose Conditional`. Then move to a second variation (lifeline) and **compare**: look for methods with the same intention but different implementations, give them the same signature, even if it means touching up the first variation. "as we do more variations, the pattern of similar and varying methods tends to stabilize, making additional variations easier" (p. 310).

**Limit.** No complete example; the extract stops in the middle of the process, with no final consolidation and no discussion of cost. The refactoring assumes a solid test suite, never mentioned here.

---

## 2. Refactoring, Reuse, and Reality (William Opdyke, p. 311-327)

A chapter by another author, with an explicit thesis: the obstacles to refactoring are not technical but **cultural and economic**, and they apply to all software evolution.

### 2.1 Origin and misunderstanding (p. 311-312)

Historical rectification: "At first glance, it might appear that refactoring began in academic research labs. In reality, it began in the software development trenches" — among Smalltalk programmers confronted with framework development.

Bell Labs context, switching systems: "Most of the cost of developing these systems comes not in developing the initial release but in changing and adapting the systems over time" (p. 311). This is the economic justification for the subject.

Return from the thesis defense (1993): "a strange thing happened. The people around me were not nearly as excited about refactoring as I was" (p. 312). A 45-minute presentation, very few questions, a single interested participant. "People just didn't seem to get it."

Ralph Johnson's lesson, stated as a rule: "if someone (a reviewer of a paper, an attendee at a talk) comments, "I don't understand" or just doesn't get it, it's our fault. It is our responsibility to work hard to develop and communicate our ideas" (p. 312).

Two causes of the misunderstanding: the novelty of OO — "the typical researcher's dilemma — the state of the art was beyond the state of common practice"; and "another, troubling cause": common-sense reasons made developers reluctant even when convinced of the benefits.

### 2.2 The two extremes and the four reluctances (p. 312-313)

Ideal scenario set aside: a new project, no backward compatibility, a understood problem, a patient funder — "for most of us such a scenario is only a dream".

- **Rewriting** values design experience, but "Who will foot the bill? How can you be sure that the new system does everything the old system used to do?"
- **Copy-modify** seems expedient, can even pass for reuse, "you don't even have to understand what you are reusing". Consequence: "errors propagate themselves, programs become bloated, program design becomes corrupted, and the incremental cost of change escalates".

"Refactoring is a middle ground between the two extremes" (p. 313).

**The four reasons not to refactor**, all presented as "all valid concerns":

1. Not knowing how to do it.
2. Long-term benefits, and "In the long term, you might not be with the project to reap the benefits."
3. "Refactoring code is an overhead activity; you're paid to write new features."
4. "Refactoring might break the existing program."

They are technical and managerial, and all must be addressed before adoption. **Agent reading**: these are the four objections to address in a refactoring proposal, not fallacies to brush aside.

### 2.3 Low level, high level, detection (p. 313-314)

"Minimalist" approach of the Software Refactory project: a small set of refactorings derived from experience.

- **Low level**: create/delete class, variable, function; change attributes and access rights; move variables and functions between classes.
- **High level**: create an abstract superclass, simplify a class by subclassing and simplifying conditionals, detach part of a class into a reusable component (often conversion between inheritance and delegation/aggregation).
- "The more complex refactorings are defined in terms of the low-level refactorings" (p. 313) — for automation and safety.

Analysis tools: detect functions with too many arguments or too long, structural similarities (two nearly identical functions resulting from copy-modify), homonymous variables that could become an inherited variable. Caveat: "These structural abnormalities or structural similarities don't always mean that you'd want to apply a refactoring, but often they do."

**Analogy with lint, with acknowledged limit**: "The tool isn't smart enough to understand the meaning of the program. Only some of the suggestions it makes on the basis of structural program analysis may be changes you really want to make. As a programmer, you make the call." Lesson: "There is no substitute for experience" (p. 314).

### 2.4 What C++ changes (p. 314-318)

**What helps**: static typing bounds references; inheritance and access control reduce the possible sites (private → class and friends; protected → plus subclasses; public → plus operations on instances); homonyms are easier to distinguish than in Smalltalk; the environment often reports introduced bugs; good practices (private/protected members, inheritance modeling generalization/specialization) make refactoring easier.

**What complicates things**:

- C compatibility: "a double-edged sword"; C++ allows styles that violate the principles of sound design;
- pointers, casts, `sizeof(object)`: aliasing making all references undeterminable, and exposure of the internal representation;
- memory layout (V-table): inherited members come before local members. Moving a variable to a superclass is "generally safe" if all references go through the interface; it no longer is with pointer arithmetic;
- conditional test on size: `if (sizeof(object)==15)`; removing an unreferenced variable changes the size and flips the test;
- compile-time resolution → recompilation and linking before testing: "the cost per iteration (in terms of recompilation and retesting) is higher for C++ programs; thus programmers tend to be less willing to make these small changes" (p. 317). Smalltalk and CLOS offer interpretation and incremental compilation;
- databases: a change to the object structure may require a schema change;
- no metaobject protocol comparable to CLOS: "Fortunately, the cases in which I wanted or needed these features were few and far between" (p. 318).

Acknowledged judgment on extreme practices: "My point is that these features … are provided in C++, and there are programmers experienced in using them. Migrating from C to C++ does not an object-oriented programmer or designer make" (p. 317).

### 2.5 Short-term benefits (p. 318-320)

Context: organizations are judged on short-term performance. "Can refactoring make a difference in the near term?" Refactoring has been practiced successfully for more than ten years in a Smalltalk culture that valued clarity, simplicity, and reuse, where people refactored "because it was the right thing to do". But those groups had different values from the industry's: "Martin and I are both aware that for refactoring to be embraced by the mainstream software development community, at least some of its benefits must be near term" (p. 318).

**Case study: the Choices file system framework.** Implements BSD Unix, then System V, MS-DOS, persistent, distributed. Initial method: clone the BSD implementation and modify the clone — "The resultant implementation worked, but there was lots of duplicate code" (p. 318-319). Then refactor: abstract superclasses for the common part, variables and functions pulled up; when two functions are nearly identical, define in each subclass functions containing the differences and replace the corresponding segments with calls; make the code progressively more similar; pull up when they become identical.

Observed benefits:

- **short term**: bug fixed in a single place, reduced code size, clean separation of the specific and the common;
- **medium term**: the abstractions serve the following formats; the "common" part is not necessarily common to the third format, but constitutes "a valuable starting point"; "the framework development team found that over time it took less effort to incrementally add support for a new file system format. Even though the newer formats were more complex, development was done by less experienced staff" (p. 319).

**Health analogy.** Refactoring is like exercise and a balanced diet: some live in cultures that encourage those habits, others do without them for a time with no visible effect, "We can always make excuses, but we are only fooling ourselves"; some are motivated only at crisis point. Precautions: consult an expert — a doctor for health, books, articles, and experienced colleagues for refactoring. Mention of positive "role models" and of "Negative models" whose "their future and the future of the software systems they produce may not be rosy".

Closing formula: "Refactoring can achieve near-term benefits and make the software easier to modify and maintain. Refactoring is a means rather than an end" (p. 320).

### 2.6 Reducing the overhead (p. 320)

Objection quoted in direct style: ""Refactoring is an overhead activity. I'm paid to write new, revenue-generating features."" Three-point answer: tools and techniques allow fast and relatively painless refactoring; reported experiences suggest that the overhead is "more than compensated by reduced efforts and intervals in other phases"; and "Although refactoring may seem a bit awkward and an overhead item at first, as it becomes part of a software development regimen, it stops feeling like overhead and starts feeling like an essential" (p. 320).

Methodological honesty about testimonies: "This statement is easy to make but difficult to substantiate. To the skeptics among you, my advice is just do it, then decide for yourself. Give it time, though."

### 2.7 Refactoring safely (p. 320-323)

Context: financial, legal, and ethical stakes of continuous, reliable services. Ironic observation: "many of us preach safety first to our children … but in our roles as programmers scream for freedom, a hybrid of the Wild West gunslinger and teenage driver".

**Author's position, explicit**: an approach "somewhat more structured and rigorous" than Fowler's, capable of eliminating many errors (p. 320). This is the book's point of disagreement.

**Four possible bets for safety** (p. 321): trusting your coding abilities; the compiler; the test suite; code review. Fowler favors the first three; medium and large organizations add review.

**Limits of each**, listed without concession:

- "Programmers are fallible, even you (I know I am)."
- subtle errors invisible to the compiler, "especially scoping errors related to inheritance";
- Perry and Kaiser (and others) have shown that the received idea that inheritance simplifies testing is false; "Unless your test designer is omniscient or pays great attention to detail, there are likely to be cases your test suite won't cover. Testing all possible execution paths in a program is a computationally undecidable problem";
- reviewers are fallible and may be too busy.

**Tool-based approach.** A program analyzer answers questions of scope, typing, and semantics. Example: deleting a variable — the tool checks references; if any exist, the operation would leave dangling references, so "this refactoring would not be safe".

**Formal definition.** Safety is expressed in terms of program properties (scope, typing) that must remain true after refactoring; these properties are comparable to the integrity constraints of a database schema change. Each refactoring has **necessary preconditions**; the tool only executes if everything is safe (p. 322).

**Safety by construction.** Low-level refactorings are trivial to verify; high-level ones are *defined* in terms of low-level ones. "By showing that each step of a more complicated refactoring is safe, we can know by construction that the refactoring is safe" (p. 322).

**Acknowledged false negatives.** "There are some (relatively rare) cases in which a refactoring might actually be safe to apply to a program but a tool can't be sure. In these cases the tool takes the safe route and disallows the refactoring" (p. 322). Example: a reference to a variable to be deleted, located in a branch never executed. "The tool makes the user aware of the implications of the reference rather than blindly applying the change."

**Practicality.** All the verification can be hidden under the hood; "Many levels of safety can be applied to refactoring. Some are easy to apply but don't guarantee a high level of safety" (p. 322).

**Side effects.** The tool does not eliminate compilation, testing, and review, "particularly in the development or evolution of real-time systems". Some refactorings speed up the program and may shift a bottleneck; "Conversely, some refactorings may slow overall performance a bit, but in general such effects on performance are minimal" (p. 323).

**Exact scope.** "These approaches don't detect or fix bugs that were in the program before it was refactored. However, refactoring may make it easier to spot such bugs and correct them" (p. 323).

### 2.8 Two additional concerns (p. 323)

- **Collective code ownership**: classic change-management mechanisms; if the software is well designed and refactored, subsystems are decoupled enough that many refactorings affect only a small part of the code.
- **Multiple versions or lines of code**: if the refactoring concerns all versions, each must be verified; if it concerns only some, verification is simpler; refactoring can help merge variants and versions.

Acknowledgment of cultural distance: "persuading software professionals of the practical value of refactoring is quite different from persuading a doctoral committee that refactoring research is worthy of a Ph.D. It took me some time after completing my graduate studies to fully appreciate these differences" (p. 323).

### 2.9 Technology transfer (p. 324-325)

The real concerns are not specific to refactoring: they apply to software evolution and reuse. Four analogous concerns for a reuse program: staff may not know what to reuse or how; they may lack motivation without a short-term benefit; overhead, learning curve, and discovery cost must be addressed; adoption must not be disruptive.

**Geoffrey Moore's model**: bell curve — innovators and *early adopters* at the head, *early* and *late majority* in the bulge, laggards at the tail. "many ideas that appeal to the innovators and early adopters ultimately fail because they never make it across the chasm to the early and late majorities" (p. 324). The divide is about motivations: the former seek novelty and disruptive visions; the majorities seek maturity, cost, support, and proof of successful use by comparable peers.

Application: "Software researchers are most often what Moore refers to as innovators. Software developers and especially software managers often are part of the early and late majorities"; therefore one must "reach software development professionals on their terms" (p. 325).

Validation by Ralph Johnson, thesis advisor: these principles apply not only to refactoring and reuse, "they are generic issues of technology transfer"; "Technology transfer is difficult, but it can be done" (p. 325).

---

## 3. Refactoring Tools (Don Roberts and John Brant, p. 328-332)

### 3.1 The observation (p. 328)

"One of the largest barriers to refactoring code has been the woeful lack of tool support for it." Even in Smalltalk, for a long time, "most of the work is still being done by hand".

The change is first economic: manual refactoring is "time consuming", and "This simple fact prevents programmers from making refactorings they know they should, simply because refactoring costs too much". Making refactoring as cheap as reformatting code allows cleanup the same way one tidies appearance.

**Kent Beck's account, decisive**:

> "[The Refactoring Browser] completely changes the way you think about programming. All those niggling little "well, I should change this name but …" thoughts go away, because you just change the name because there is always a single menu item to just change the name."

> "When I started using this tool, I spent about two hours refactoring at my old pace. I would do a refactoring, then just kind of stare off into space for the five minutes it would have taken me to do the refactoring by hand, then do another and stare into space again. After a while, I caught myself and realized that I had to learn to think bigger refactoring thoughts and think them faster. Now I use probably half refactoring and half entering new code, all at the same speed."

Consequence: refactoring stops being a separate activity. "Very rarely do we say, "Now I'm programming" and "Now I'm refactoring""; you chain them in the same sentence: extract, pull up, add the call. And: "Because I don't have to test after the automated refactorings, the activities flow into each other, and the process of switching hats becomes much less evident, although it is still occurring" (p. 328). **The two hats remain: they only become less visible.**

**Tool-assisted walkthrough of `Extract Method`.** Select the text, menu item; the tool judges the legality of the selection (partial selection of an identifier, assignments to a variable without all its references); computes the number of parameters; asks for the name and order; extracts, replaces with a call, creates the method. "The entire process takes about 15 seconds" — compared with the manual steps in the catalog.

### 3.2 Two methodological consequences (p. 329)

**On design**:

- "As refactoring becomes less expensive, design mistakes become less costly. Because it is less expensive to fix design mistakes, less design needs to be done up front."
- "Upfront design is a predictive activity because the requirements will be incomplete."
- Before: people lived with the initial design because change cost too much. With the tool: "we can allow the design to be more fluid"; you design for the current problem, knowing you can extend it.
- "No longer do we need to attempt to predict every possible way the system might change in the future."
- If the code becomes awkward according to the chapter 3 smells, you change the design quickly.

**On tests.** Fewer tests needed since many refactorings are automatic, but "There will always be refactorings that cannot be automated, so the testing step will never be eliminated". Counterintuitive observation: "the tests are run the same number of times per day as in environments without automatic testing tools but that more refactoring is done" (p. 329) — the gain is not seen in tests avoided, but in additional refactorings.

### 3.3 Three technical criteria (p. 329-331)

A tool's primary goal: "allow the programmer to refactor code without having to retest the program"; testing, even automated, costs time, and eliminating it "can accelerate the refactoring process by a significant factor".

**1. Program database.** Ability to search any entity at program scale: all potential calls to a method, all methods that read or write an instance variable. In an integrated environment (Smalltalk), the information is maintained continuously, thanks to dynamic compilation to bytecodes: "This is not a database as traditionally understood, but it is a searchable repository". In a static environment (Java, text files), updating requires file processing, "similar to compilation".

**Limit of the naive approach.** `grep` "breaks down quickly because it cannot differentiate between a variable named foo and a function named foo". Semantic analysis is needed to determine "the "part of speech" of every token", at class level and at method level (p. 330).

**2. Syntax trees.** Many refactorings manipulate elements below the method level (renaming an instance variable) or are entirely below the method level (extracting a portion). "Any update to a method has to be able to manipulate the structure of the method. To do this requires parse trees."

**3. Accuracy.** "The refactorings implemented by a tool must reasonably preserve the behavior of programs. Total preservation of behavior is impossible to achieve" (p. 331). Two failure cases:

- **performance**: a refactoring that makes the program a few milliseconds slower or faster is generally inconsequential, "but if the program requirements include hard real-time constraints, this could cause a program to be incorrect";
- **reflection**: if the program builds a string and invokes via Java's Reflection API the method that the string names, renaming causes an exception that was not there before.

Position: "refactorings can be made reasonably accurate for most programs", provided you **identify the cases that break**, so that the user avoids the refactoring or fixes it by hand.

### 3.4 Practical criteria (p. 331-332)

Principle: "Tools are created to support a human in a particular task. If a tool does not fit the way a person works, the person will not use it."

**Speed.** "If a refactoring takes too long, a programmer will never use the automatic refactoring but will just perform it by hand and live with the consequences." In the Refactoring Browser, some refactorings were not implemented "simply because we could not implement them safely in a reasonable amount of time".

**Critique of the academic posture, to remember**: "Computer scientists tend to focus on all of the boundary cases that a particular approach will not handle. The fact is that most programs are not boundary cases and that simpler, faster approaches work amazingly well" (p. 331).

**Fallback strategy**: **ask the programmer for information** when analysis would be too slow. This "puts the responsibility for accuracy back into the hands of the programmer", is not provably safe, but "Ironically, this makes programmers more likely to use the tool because they are not required to rely on a program's heuristic to find information".

**Undo.** The reverse of a refactoring is itself a behavior-preserving refactoring, so undo is theoretically free — but not in practice. Early versions had no undo: "This made refactoring a little more tentative because undoing some refactorings, although behavior preserving, was difficult. Quite often we would have to find an old version of the program and start again. This was annoying" (p. 331). With undo: "yet another fetter was thrown off", "we can explore with impunity, knowing that we can roll back to any prior version".

**Integration into the tooling — documented failure.** A first version of the Refactoring Browser was a tool separate from the standard Smalltalk tools: "What we found was that no one used it. We did not even use it ourselves. Once we integrated the refactorings directly into the Smalltalk Browser, we used them extensively. Simply having them at our fingertips made all the difference" (p. 332). The practical lesson is more important than the technical criteria.

**Wrap Up.** Method for evolving the tool: every general refactoring done by hand is implemented; what is too slow is sped up; what is not accurate enough is improved — "One of the reasons for its success is that we are programmers and we have tried constantly to make it fit the way we work".

Final thesis: "We believe that automatic refactoring tools are the best way to manage the complexity that arises as a software project evolves. Without tools to deal with this complexity, software becomes bloated, buggy, and brittle" (p. 332).

---

## 4. Putting It All Together (Kent Beck, p. 333-335)

### 4.1 The catalog is only the threshold

"Now you have all the pieces of the puzzle. … Now you may think you know how to refactor. Not yet" (p. 333). The techniques are "only the beginning", "the gate you must pass through": without them you cannot manipulate the design of a running program; with them "you still can't, but at least you can start".

Why only a beginning: "you don't yet know when to use them and when not to, when to start and when to stop, when to go and when to wait. It is the rhythm that makes for refactoring, not the individual notes."

Sign that you have understood: "You'll know when you start to calm down. When you feel absolute confidence that no matter how screwed up someone left it, you can make the code better, enough better to keep making progress."

### 4.2 Knowing when to stop

"Mostly, though, you'll know you're getting it when you can stop with confidence. Stopping is the strongest move in the refactorer's repertoire" (p. 333).

Typical scenario: clear objective — eliminate a nest of subclasses —, small safe steps, green tests, only two methods left to unify… then "You run out of gas". Possible causes: fatigue, an initial analysis error, insufficient tests. "Whatever the cause, your confidence is gone. You can't make the next step with certainty. You don't think you will screw anything up, but you're not sure."

Conduct: "That's when you stop. If the code is already better, integrate and release what you've done. If it isn't better, walk away. Flush it. Glad to have learned a lesson, pity it didn't work out."

Deferred resumption: "Tomorrow or the next day or the next month or maybe even next year (my personal record is nine years waiting for the second half of a refactoring), the insight comes."

Trail metaphor: moving along a narrow path above a thousand-foot drop as long as the light holds; "As soon as the sun sets, though, you'd better stop. You bed down for the night, sure the sun will rise again in the morning."

### 4.3 A learnable skill (p. 334)

The idea may seem "mystical and vague": it is "a new kind of relationship with your program", where design becomes "as fluid and plastic and moldable to you as the individual characters in a source code file". But: "Refactoring is a learnable skill", made of components described in the book.

**1. Set yourself a goal.** "Somewhere your code smells bad. Resolve to get rid of the problem. Then march toward that goal." You do not refactor for "truth and beauty": "You are trying to make your world easier to understand, to regain control of a program that is flapping loose."

**2. Stop when in doubt.** "As you move toward your goal, a time may come when you can't exactly prove to yourself and others that what you are doing will preserve the semantics of your program. Stop."

**3. Go back.** "The discipline of refactoring is hard to learn and easy to lose sight of, even if only for a moment. I still lose sight more often than I care to admit." Story: two, three, four refactorings without re-running the tests, "Of course I can get away with it. I'm confident. I've practiced. Boom! A test fails, and I can't see which of my changes caused the problem."

Temptation to refuse: debugging your way out of the mess. "Stop. You are out of control, and you have no idea what it will take to get back in control by going forward. Go back to your last known good configuration. Replay your changes one by one. Run the tests after each one" (p. 334).

Decision arithmetic: an hour of refactoring replays in about ten minutes; moving forward blindly can cost "five seconds or two hours" of debugging. Confession: "It is easy for me to tell you what to do now. It is brutally hard to actually do it. I think my personal record for failing to follow my own advice is four hours and three separate tries." "It is no fun. That's why you need help."

**4. In pairs ("Duets").** "For goodness'sake, refactor with someone." The benefits of pairing "work in spades for refactoring": the partner moves you forward step by step, sees distant consequences, knows what you do not know. Lucidity test: "When your partner doesn't understand what you are doing, it is a sure sign that you don't either" (p. 334). And above all: "in refactoring there is an absolute premium on quiet confidence. Your partner is there to gently encourage you when you might otherwise stop" (p. 335).

Speech as a tool: talk about what you believe is going to happen (alignment), what you believe is happening (early detection), what just happened (learning). "All that talking cements in your mind exactly where the individual refactorings fit into the rhythm of refactoring."

### 4.4 Do not clean everything (p. 335)

"You may even want to jump in and clean up every problem in sight. Don't. No manager wants to hear the team say it has to stop for three months to clean up the mess it has created. And, well, they shouldn't. A big refactoring is a recipe for disaster."

Instead: "discipline yourself to nibble away at the problem". When you are about to add a feature to an area, clean it up first for a few minutes; add tests if necessary. "Refactoring first is less dangerous than adding new code. Touching the code will remind you how it works. You'll get done faster."

**Acknowledged contradiction with chapter 12**: big refactorings exist, but are not decreed as a project. The implicit reconciliation is nibbling guided by a functional need — it is never stated as a single rule.

### 4.5 The two hats, one last time

"Never forget the two hats." During refactoring, you inevitably discover bugs; "You'll be absolutely certain of it. Resist temptation. When you are refactoring, your goal is to leave the code computing exactly the same answers it was when you found it. Nothing more, nothing less" (p. 335).

Concrete device: a list — "I always have an index card beside my computer" — of things to do later: tests to add or modify, unrelated refactorings, documents, diagrams. "That way you won't lose those thoughts, but you won't let them mess up what you are doing now."

The chapter stops there: no final synthesis, no recap checklist.

---

## 5. Annotated bibliography (p. 336-337)

| Reference | Interest for an agent |
|---|---|
| **[Opdyke]** thesis, "Refactoring Object-Oriented Frameworks" (1992) | "The first decent-length writing on refactoring"; academic and tool-oriented angle, for theory. |
| **[Beck, hanoi]** "Make it Run, Make it Right: Design Through Refactoring" (1997) | "The first published writing that really gets the sense of how the process of refactoring works"; source of chapter 1. |
| **[Beck]** *Smalltalk Best Practice Patterns* (1997) | Self-encapsulation, method object, constant method, collecting temporary. |
| **[Fowler, AP]** *Analysis Patterns* (1997) | *range* pattern, cited for `Introduce Parameter Object`. |
| **[Gang of Four]** *Design Patterns* (1995) | "Probably the single most valuable book on object-oriented design"; STATE, STRATEGY, VISITOR, COMPOSITE, TEMPLATE METHOD. |
| **[Meyer]** *Object Oriented Software Construction* (1997) | Design by contract; source of the rule "a query does not change state". |
| **[Lea]** *Concurrent Programming in Java* (1997) | Warning on parameter lists under concurrency (p. 220). |
| **[JUnit]** Beck and Gamma | "Essential tool for working in Java." |
| **[McConnell]** *Code Complete* (1993) | Style and construction. |
| **[Woolf]** "Null Object" (PLoP 3, 1998) | Source of the `Introduce Null Object` pattern. |
| **[Bäumer and Riehle]** "Product Trader" (1998) | Creating objects without knowing the class; alternative to the factory `switch`. |
| **[Refactoring Browser]** Brant and Roberts | "The future of software development tools." |
| **[Jackson, 1993]** *Michael Jackson's Beer Guide* | Acknowledged private joke. |

---

## 6. Errors, dead ends, and disagreements

### Compression and blind spots

- The four big refactorings are **not demonstrated end to end**. `Tease Apart Inheritance` asks the reader to "imagine" the method moves (p. 299); `Separate Domain from Presentation` ends on a model "a long way from being well factored" (p. 306); `Extract Hierarchy` stops in the middle of the second variation (p. 310). **None gives a cost measurement.**
- `Convert Procedural Design to Objects` provides no criterion for deciding *what* goes in which object: the refactoring moves, it does not design.
- `Extract Hierarchy` is valid only if "your conditional logic remains static during the life of the object" (p. 307) — a strong restriction, often ignored.
- Two competing selection criteria in `Tease Apart Inheritance`: conceptual importance vs code volume (p. 298), with no arbitration.

### The central disagreement on safety

This is the book's most usable tension.

| | Opdyke (ch. 13) | Roberts & Brant (ch. 14) |
|---|---|---|
| Position | approach "somewhat more structured and rigorous" than Fowler's (p. 320) | speed and real use take precedence |
| Trust in tests | limited: "Testing all possible execution paths in a program is a computationally undecidable problem" (p. 321) | sufficient for the majority of cases |
| Trust in analysis | formal preconditions, safety by construction (p. 322) | "most programs are not boundary cases and that simpler, faster approaches work amazingly well" (p. 331) |
| Fallback | refuse the refactoring if any doubt remains | ask the programmer for information (p. 331) |

Neither settles the question. **For an agent, the workable rule is chapter 15's**: move forward as long as you can prove behavior preservation, stop otherwise. That is closer to Opdyke than to Roberts & Brant, but without a tool or formal proof.

### Other explicit limits

- "Total preservation of behavior is impossible to achieve" (p. 331); tools sometimes take the safe route and refuse a valid refactoring (p. 322); they do not detect pre-existing bugs (p. 323).
- The first Refactoring Browser, separate from the IDE, was used by nobody, "We did not even use it ourselves" (p. 332).
- Opdyke acknowledges that his 1993 talk did not convince and that the fault was on his side (p. 312); he acknowledges that demonstrating short-term benefits is "easy to make but difficult to substantiate" (p. 320).
- The contradiction in tone between chapters 12 and 15: chapter 12 legitimizes projects lasting several months, chapter 15 states "A big refactoring is a recipe for disaster".

### Typos and artifacts in the file

| Page | Problem |
|---|---|
| p. 300 | Figures 12.5 and 12.6 swapped; inconsistent cross-references |
| p. 313 | Broken numbering of the four reasons not to refactor |
| p. 320 | URL `st-www.cs.vivc.edu` (read `uiuc.edu`, correct on p. 324 and 337) |
| p. 325 | "Luaren Wiener" for Lauren Wiener |
| p. 326 | *Design Patterns* dated 1985, versus 1995 in the bibliography p. 336 |
| p. 327 | "Cross the Chasm" for *Crossing the Chasm* |

**Working rule**: these chapters are not copied as procedures. They are read as **accounts of conduct** — what to do when the catalog is no longer enough, how to recognize that you have lost control, and why a tool replaces neither judgment nor tests.
