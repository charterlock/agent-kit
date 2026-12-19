# Starting and maintaining the cycle — chapters 4-5

These two chapters answer the question the rest of the book presupposes: **how does a feature enter the TDD cycle?** Chapter 4 handles the very first step of a system; chapter 5, steady state. This is where the answer to "US → scenarios → tests" is found: the authors' answer is not a method for writing user stories, it is an **acceptance test per feature**, written before any code and in the domain vocabulary.

## What these chapters settle

| Question | Answer | Page |
|---|---|---|
| Where does a project start? | With a WALKING SKELETON, not a feature | 32 |
| How does a feature enter the cycle? | Through a failing acceptance test | 39 |
| Where do you start coding a feature? | At the system's inputs, not at the model | 43 |
| How do you know you are making progress? | Passing acceptance tests | 40 |
| What do you do when a test is hard to write? | Fix the design, not the test | 44 |

## Chapter 4 — Kick-Starting the Cycle

### The first-feature paradox

The TDD described in chapter 1 assumes a test infrastructure already in place: tests for new features are inserted into an existing setup. The first has none of that. As an acceptance test, it must run end-to-end, which requires having already built "a whole automated build, deploy, and test cycle" — a lot of work before even seeing a first red (p. 31).

The authors accept the counterintuitive order: start with "build, deploy, and test" on a system that does not exist yet. The justification is an observed cost, not a principle:

> "We have seen projects canceled after months of development because they could not reliably deploy their system. We have seen systems discarded because new features required months of manual regression testing and even then the error rates were too high." (p. 31)

### The WALKING SKELETON

> "A 'walking skeleton' is an implementation of the thinnest possible slice of real functionality that we can automatically build, deploy, and test end-to-end." (p. 32)

Three properties:

1. **the thinnest possible slice** of real functionality — not a mock-up, not an empty skeleton;
2. **built, deployed, and tested automatically**;
3. **end-to-end**, and "end" designates the *process* as much as the system.

This last point is the most often missed: the test must start from zero, build a deployable system, deploy it to a production environment, **then** run the tests through the deployed system. Two reasons (p. 32):

- automating an error-prone activity: "nothing forces us to understand a process better than trying to automate it";
- contact with the rest of the organization: if setting up a database takes six weeks and four signatures, better find out now.

The book's example is explicitly imperfect: the `Auction Sniper` tests run against a fake server, not the real site. The authors flag it as debt: "this is a stop-gap […] unknown risks remain until our tests really run end-to-end" (p. 32-33).

While building the skeleton, **the test's expression is not polished**. The focus is on structure. Polish will come with the test of the first real feature: "then we need to 'write the test you want to read'" (p. 33).

### The cost of late integration

The counterexample is instructive. A two-year project had never tested end-to-end; production failures were frequent. Its components used internal timers scheduling activities "days or weeks into the future": impossible to test in real time, impossible to influence scheduling from outside. The system had to be **redesigned** so that periodic activities were triggered by a replaceable remote scheduler — and that without end-to-end coverage (p. 33).

It is the book's most concrete argument against "we will look at integration tests later": some structural decisions are only reversible at a cost that can no longer be paid.

### The shape of the skeleton

Drawing the skeleton's structure is the first moment when high-level architecture is decided. The authors' rule:

> "Our rule of thumb is that we should be able to draw the design for the 'walking skeleton' in a few minutes on a whiteboard." (p. 33)

It takes an understanding of the system's purpose, functional and non-functional; project scoping work ("chartering") is explicitly outside the book's scope (p. 34). The public map of the system on the team's wall — the "Mappa Mundi" — serves to keep orientation (p. 34).

It is not BDUF, and the authors take care to say so:

> "We're making the smallest number of decisions we can to kick-start the TDD cycle, to allow us to start learning and improving from real feedback." (p. 35)

The distinction is useful: BDUF seeks to detail everything before coding; the skeleton seeks the **minimum number of decisions that makes the first feedback possible**.

### Building feedback sources

The skeleton is not an end: it is the tooling that makes learning possible. The ideal is regular delivery to real production, giving stakeholders feedback on understanding of the domain, and the team feedback on implementation quality (p. 35-36). Automating build and deployment measures qualities of the system: ease of cutting a release, soundness of design, code quality (p. 36).

### Exposing uncertainty early

The skeleton "often" takes longer than expected, because it establishes infrastructure and forces uncomfortable questions (p. 36). Fred Tingey's observation cited by the authors: incremental development **front-loads the stress**. A late-integration project starts calmly and ends badly; an incremental project starts agitated and stabilizes (p. 36). Hence figure 4.4: uncertainty visible on one side, hidden then explosive on the other.

Bounding: "we limit ourselves to whiteboard-level decisions and reserve the right to change our mind when we have to" (p. 36).

### Existing code

On an existing system, no skeleton is possible: automate build and deployment, add end-to-end tests **on the areas to be modified**, then refactor and introduce unit tests as features are added (p. 37). The book refers to Feathers for legacy work, and says it plainly: starting to rework a system without regression tests is risky.

## Chapter 5 — Maintaining the Cycle

### Every feature starts with an acceptance test

> "We start work on a new feature by writing failing acceptance tests that demonstrate that the system does not yet have the feature we're about to write and track our progress towards completion of the feature." (p. 39)

The writing rule is the one most teams lack:

> "We write the acceptance test using only terminology from the application's domain, not from the underlying technologies (such as databases or web servers)." (p. 39)

Two benefits, both architectural: the test clarifies what the system must do **without tying the team to its implementation assumptions**, and it protects the suite from infrastructure changes. The example given: if a partner moves from FTP and binary files to XML web services, the application logic tests must not move (p. 39).

The authors add an underestimated effect: writing the test before coding forces clarification of the objective and **reveals implicit assumptions**; it makes you look at the system from the user's point of view rather than the implementer's (p. 39-40).

### Acceptance tests and unit tests do not play the same role

> "Unit tests […] exercise objects, or small clusters of objects, in isolation. They're important to help us design classes and give us confidence that they work, but they don't say anything about whether they work together with the rest of the system. Acceptance tests both test the integration of unit-tested objects and push the project forwards." (p. 40)

This is the book's clearest formulation of the double loop: **the acceptance test pushes the project, the unit test does the design**. Neither replaces the other.

### Separating progress measurement from regression detection

Three suites, three roles (p. 40):

| Suite | Role | Expected |
|---|---|---|
| Unit and integration tests | support the team | fast, always green |
| Acceptance tests for finished features | catch regressions | always green, slower |
| New acceptance tests | measure progress | red until the feature is finished |

The corollary is a maintenance rule: if a requirement changes, you must **remove** the relevant acceptance test from the regression suite, put it back in the "in progress" suite, rewrite it, then make the system pass again (p. 40). An acceptance test left red "for now" destroys the value of the signal.

### Starting with the simplest success case

Against a literal reading of "do the simplest thing that could possibly work": degenerate and failure cases are often easier to write, but they do not give enough feedback on the validity of the ideas, and working on error handling first is demoralizing (p. 41). Once simple success is obtained, you know the real structure better and can choose between the identified failures and the next successes.

The memory aid is the same as Beck's Test List:

> "We find it useful to keep a notepad or index cards by the keyboard to jot down failure cases, refactorings, and other technical tasks that need to be addressed. […] The feature is finished only when we've crossed off everything on the list." (p. 41)

### Writing the test you want to read

> "We want each test to be as clear as possible an expression of the behavior to be performed by the system or object." (p. 42)

The method: write the test ignoring that it does not compile, "act as if the supporting code to let us run the test already exists" (p. 42). Then build the infrastructure until the test fails **the expected way**, with a clear message. Only then write the production code.

### Watching the test fail

> "We always watch the test fail before writing the code to make it pass, and check the diagnostic message." (p. 42)

Two reasons: check assumptions about the code, and treat the failure message as part of the design. A test that fails for the wrong reason is a test that teaches nothing. The book makes improving diagnostics an activity *inside* the cycle, not after it (p. 42-43).

### Developing from inputs toward outputs

This is the traversal rule that distinguishes GOOS from model-first TDD:

> "We start developing a feature by considering the events coming into the system that will trigger the new behavior." (p. 43)

You start from the objects that receive external events, traverse the intermediate layers, reach the domain model, then come out through the objects that produce a visible response. The warning explicitly targets the opposite approach:

> "It's tempting to start by unit-testing new domain model objects and then trying to hook them into the rest of the application. […] we're more likely to get bitten by integration problems later." (p. 43)

The argument is a feedback argument: starting with the domain builds useless or wrong features because the right feedback does not arrive at the right time.

### Testing behavior, not methods

> "A test called testBidAccepted() tells us what it does, but not what it's for." (p. 43)

The book tells the anecdote of a Formula 1 strategy game written test-first, which became the most popular content on a site, then impossible to evolve: the tests covered every method of every object, but none said what the object **was supposed to do** (p. 44). High coverage is not a maintainability criterion.

### Listening to the tests

> "When we find a feature that's difficult to test, we don't just ask ourselves how to test it, but also why is it difficult to test." (p. 44)

The authors' answer: in most cases, the design must be improved. The structure that makes the test difficult will make change difficult later. The prescribed move is to refactor **before** continuing, while the problem is fresh (p. 44-45). It is the GOOS version of the rule "the test reveals the boundary": here, it is the test that reveals the design, and refactoring is part of the cycle, not a later phase.

### Tuning the cycle

No single answer to "how many unit tests, how much integration": it depends on the team's context and environment (p. 45). Two symmetrical errors: too coarse-grained, the combinatorial explosion of paths blocks development; too fine-grained, you miss problems of objects that do not work together. The success criterion is not coverage:

> "The best we can get from the testing part of TDD (which is a lot) is the confidence that we can change the code without breaking it: Fear kills progress." (p. 45)

## Articulation with the kit

- These chapters answer "where do scenarios come from": they do not come from a better-written user story, they come from an **acceptance test in domain vocabulary**, one per feature, written before the code (p. 39).
- The rule "one acceptance test per feature" does not say how to split an oversized user story. GOOS presupposes the feature already bounded; splitting remains outside its scope, as does scoping (p. 34).
- The "inputs → outputs" order (p. 43) contradicts the common habit of starting with the model. For an agent, it is a traversal rule: the first test is an end-to-end test, the first object is at the boundary.
- The WALKING SKELETON (p. 32) is a done criterion for an infrastructure increment: it is finished only when it is built, deployed, and automatically tested.

## What the book asserts without proving

- That the skeleton always "pays off": the argument is a collection of anecdotes (canceled projects, discarded systems) and a whiteboard rule of thumb, with no measurement or documented counterexample.
- That uncertainty is always *front-loaded*: Tingey's observation is presented as a general rule, with no data on projects where it is not true.
- That acceptance tests in domain vocabulary remain stable when infrastructure changes: it is an architectural principle, not a measured result.
- That starting from inputs avoids integration problems: the claim is categorical ("more likely to get bitten"), but no case where the reverse order would have been better is examined.

## What an agent can conclude, and what it cannot

It can conclude: that an increment must start with a failing acceptance test in business vocabulary; that a skeleton is finished when it is built, deployed, and automatically tested; that a unit test never replaces an acceptance test, and vice versa; that a test hard to write is a design signal.

It cannot conclude: that a user-story split is correct (the book does not address splitting); that an acceptance test really covers the need (it covers what is written in it); that an architecture is good because tests pass; nor that a skeleton must be built on a legacy project (the book describes another path, with no cost guarantee).
