# Appendices — XP and answers (pages 231-262)

Last block of the book: a presentation of Extreme Programming (appendix A, p. 233-243), then the answers to questions asked at the end of each chapter (appendix B, p. 245-257). Neither adds new method. Appendix A gives the original context of stories; appendix B replays, in question-and-answer format, the criteria already exposed in chapters 1 to 16.

**Provenance**: PDF pages 254-285, that is printed pages 231-262. Pagination: printed page = PDF page − 23. The export watermark (`ptg`, "From the Library of www.wowebook.com") is removed from quotations. Pages 232, 244 and 258 are blank and carry no useful mention. The end of the source file (p. 259-262) is the bibliography, outside the scope of this digest.

**Reading angle**: what, in these two appendices, serves an agent that must **write, size, slice or test** a story. Answers concerning velocity, burndown charts, release planning or Scrum rituals are deliberately left aside: they belong to project organization, not story writing.

---

## Appendix A — XP in brief (p. 233-243)

Cohn opens with a dosage warning: "You do not need to know much about Extreme Programming to read and benefit from this book" (p. 231). Stories come from XP, but the book can be read without XP. The appendix is therefore context, not a prerequisite.

The appendix follows an explicitly announced plan (p. 233): roles, the twelve practices, values.

### Roles (p. 233-234)

**The XP customer** (`XP customer`). They are responsible for three things, listed in one block: write the stories, prioritize them, and write then run the tests showing that stories were developed as expected (p. 233). It is not necessarily a user: failing that, it is often a product manager, project manager or business analyst.

The role can be held by a **customer team**, made of several strongly interested people, often with testers to help create acceptance tests. Rule as soon as there are several customers: "it is important that they speak with one voice", most often by designating one individual as *first among equals* (p. 233).

**The XP programmer**. The role covers a broad technical spectrum: XP does not distinguish programmers, designers, database administrators. All work as a team and share responsibilities that elsewhere would be assigned to individuals. On tests, the wording is clear: almost all processes expect unit tests, "XP takes this expectation seriously and programmers are expected to develop automated unit tests for everything they write" (p. 234).

**The coach and project manager**. Optional roles, sometimes merged. The coach watches practice usage and "gently nudging them back on track when they stray" (p. 234). The project manager is "more leader than manager": protecting the team from bureaucracy and removing obstacles.

What this implies for a story: writing responsibility is not the developer's. It is on the customer side, with testers reinforcing the verification part.

### The twelve practices (p. 234-240)

Cohn warns before listing them: practices are "highly synergistic and interdependent" (p. 234). They support one another — refactoring is facilitated by pairing, simple design, collective ownership, continuous integration and tests. Hence the practical consequence: it is not a buffet where you take your favorites. "After becoming experienced with XP, you may choose to drop or alter a practice but you really should delay customizing XP until becoming experienced with standard XP" (p. 234).

The list on p. 234-235 contains a composition typo: "team code ownership" appears there, whereas the body (p. 238) and summary (p. 242) say "collective code ownership". Same practice, two labels.

**1. Small releases** (p. 235). The project advances by iterations of one to three weeks. A feature described by a story is delivered **entirely** in one iteration: "A team is not allowed to deliver half of a feature. Similarly, a team is not allowed to deliver the full feature but at half the quality." At the end of each iteration, working tested code, immediately usable.

Iteration length is chosen at the start and kept; typically one to two weeks, never more than four. Selection criterion: the shortest possible that still delivers tangible value. In case of hesitation between two lengths, take the shorter (p. 235).

The iteration is a **firm timebox**: you do not delay the end because two days are missing. "The amount of work the team does (but not the quality of that work) is adjusted to accommodate the iteration" (p. 235). It is the founding trade-off: scope yields, never quality.

**2. The planning game** (p. 235-236). XP's name for release and iteration planning. Prerequisite: the customer has written stories on cards, developers have put estimates on each card. Developers estimate their capacity for the iteration; the customer chooses stories in decreasing priority, up to that capacity, without exceeding it.

The release plan that emerges "almost certainly does not accurately reflect what will be developed and in what order". It is a hypothesis, revised at the start of each iteration according to priorities, observed speed and the true value of estimates (p. 236). Iteration planning selects priority stories then identifies necessary tasks.

**3. Refactoring** (p. 236). Restructuring or rewriting code to improve its structure without changing external behavior. The drift described is concrete: a method designed for one use, tweaked for a special case, then another, until becoming "too fragile for further modification".

The wording on the obligation is deliberately emphatic: "She's not encouraged to refactor it; she's required to refactor it" (p. 236). Refactoring is presented as XP's substitute for initial design: rather than guessing behavior in advance, the system is kept in a state that "perfectly meets known, implemented requirements".

**4. Tests** (p. 236-237). Two tiers: automated unit tests on the developer side, acceptance tests on the customer side, often automated by the customers themselves or with help. The reversal compared to traditional practice is explicit: tests come first, in a practice called *test-driven development*. Short cycle, "minutes, not hours", and one rule: no production code written except in response to a failing test. You write the test, check it fails, then only write the code that makes it pass.

Cohn draws two strong promises from it: TDD "guarantees that code will remain well factored and testable", and makes code maintainable because it is "effectively in a maintenance mode right from the start" (p. 237). See below what to make of this.

Customer side: for each story, the customer defines a series of tests determining whether the story matches their expectations and assumptions. "In many ways, these customer-written acceptance tests replace the requirements documents of a waterfall process" (p. 237).

**5. Pair programming** (p. 237-238). Two programmers, one keyboard, one screen, two brains. One types while thinking a few lines ahead, the other watches the code take shape and thinks broader: where it leads, what problems arise. Roles and partners often rotate.

Cohn cites Cockburn and Williams (2001): for 15% more programming time, fewer defects, less code for the same problem, problems solved faster, more people understanding each piece, and higher job satisfaction (p. 237). The specific XP argument is disciplinary: refactoring every time and always writing the test first demands "a tremendous amount of discipline"; without pairing, the temptation to skip "Just this once…" is too strong (p. 238).

**6. Sustainable pace** (p. 238). The idea: a regular but sustained pace produces more over time than an unsustainable pace. It is not a forty-hour prescription: each team determines its pace, and it probably varies across individuals. Order of magnitude given: about six hours per day of pairing, the rest in other activities, because few people sustain that intensity long. The coach watches for burnout.

**7. Collective code ownership** (p. 238-239). Any pair may modify any code; with refactoring, pairs are even *expected* to modify code they did not write. Individual ownership aimed to guarantee design consistency; in XP, "this burden is borne by test-driven development": a good unit test suite prevents unexpected side effects.

**8. Coding standard** (p. 239). Since code is collective, conventions are needed: naming variables and methods, line formatting. A small tight team can do without and let them live by folklore; beyond a few developers, better to write them, staying brief and essential.

**9. Simple design** (p. 239). The simplest design that delivers the requested features. Four constraints, attributed to Beck (2000): production and test code fully express the programmer's intent; no duplication; as few classes as possible; as few methods as possible.

**10. Metaphor** (p. 239). An image serving as a reference frame for the whole system. Example experienced by Cohn: the system as a blackboard, where various parts write; at the end, the user saves the content or erases it. The metaphor simplifies how behavior is thought about.

**11. Continuous integration** (p. 240). XP teams integrate at least daily — Cohn answers a manager who integrates once a month. Mechanism described: a developer finishes a small change, commits it, a process triggers a full build then a suite of automated tests; on failure, the developer is notified by email. Integration problems are handled one by one, in very small batches, as they appear.

**12. On-site customer** (p. 240). The customer sits with the team, writes stories and acceptance tests, and answers questions as they arise. The wall between requirements, development and testing disappears. Cohn explicitly links this practice to the story method: it is "essential to successful use of the user story approach because of the many conversations that must occur between the customer and the developers"; without an on-site customer, delays "will disrupt the predictable progress" (p. 240).

### The four values (p. 240-241)

**Communication.** Not all modes are equal: the most desirable is face-to-face, where you speak, answer, gesture and draw on the board; written documents come afterward. Pairing is a communication practice.

**Simplicity.** Stay focused on today's problem, not tomorrow's anticipated one. No architecture planned for features beyond the current iteration: "doing the simplest thing that could possibly work" (p. 241).

**Feedback.** As immediate as possible: from the pair signaling a problem, from automated tests, from continuous integration, and from the present customer who interacts and writes acceptance tests.

**Courage.** Courage to refactor — backed by automated tests; courage to move forward without a master architecture — backed by metaphor, simple design, refactoring and TDD (p. 241).

### The five principles (p. 241-242)

Cohn adds a layer: rapid feedback, assuming simplicity, incremental change, embracing change, doing quality work, attributed to Beck (2000).

This is where he settles an internal community debate: is a team practicing only eleven of the twelve practices still doing XP? His answer is yes, provided it lives by the principles — rapid feedback and learning, simplicity first, small incremental changes, acceptance of change, constant demand for quality. "I think the answer is yes" (p. 241): it is an accepted opinion, not a measured criterion.

### What the summary retains (p. 242-243)

Three points on roles: the customer writes stories and acceptance tests and sits with the team; the programmer/tester boundary is blurred, programmers test their own code, testers program acceptance tests; coach and project manager guide and remove obstacles. Then the twelve practices, four values, five principles — without addition.

---

## Appendix B — selected answers (p. 245-257)

Appendix B takes up the end-of-chapter questions. It is useful less for its answers — often already in the body — than for the **concrete cases** it settles. Selection below, limited to writing, sizing, slicing and testing.

### Writing a story

**"What are the three parts of a user story?"** — Answer: "Card, Conversation, and Confirmation" (p. 245). A dry reminder of the three aspects, without development.

**"Who is on the customer team?"** — Those who guarantee the software will meet the needs of intended users: testers, product manager, real users, interaction designers (p. 245).

**Sorting ten stories** (question 1.3, p. 245-246). It is the most directly reusable exercise, because it shows reasoning on borderline cases rather than the rule:

| Story | Cohn's verdict |
|---|---|
| The user can run the system on Windows XP and Linux | Good story |
| All graphing and charting will be done using a third-party library | Not good: users do not care *how* it is done |
| The user can undo up to fifty commands | Good story |
| The software will be released by June 30 | Not good: it is a constraint, to handle in release planning |
| The software will be written in Java | Probably not good, but depends on the product: for a library sold to Java programmers, users care |
| The user chooses their country from a drop-down list | Good, but perhaps a little small |
| The system will use Log4J to log errors | Not good as written: must not impose Log4J |
| The user is prompted to save after 15 minutes without saving | Good story |
| The user can select an "Export to XML" feature | Good story |
| The user can export data as XML | Good story |

Two lessons. First, the boundary is not "functional / technical" but **"what the user cares about"**: the choice of language or library passes if and only if it is the user who experiences or seeks its effect. Second, the same intention can be written with or without the word "feature": "Export to XML" and "export data as XML" are both accepted (p. 246).

**"What advantages do requirements conversations have over requirements documents?"** — Written documents "imply a precision that they can't back". Stories, with cards as reminders to hold conversations, avoid this false appearance of precision. Writing does not guarantee the customer gets what they want: "at best customers will get what was written down". Frequent conversations, especially close to feature development, produce greater shared understanding (p. 246).

**"Why would you want to write tests on the back of a story card?"** — Because it is an excellent way for the customer to communicate their expectations and assumptions about the story (p. 246).

**Sorting five stories** (question 2.1, p. 246-247):

| Story | Verdict |
|---|---|
| "A user can quickly master the system" | To change: neither "quickly" nor "master" is defined |
| "A user can edit the address on a resume" | Probably too small, but acceptable depending on implementation time |
| "A user can add, edit and delete multiple resumes" | Compound story: to slice |
| "The system computes saddle-point approximations for quadratic-form distributions in normal variables" | If the customer wrote it, they probably know what it means; if developers do not understand, the customer must rewrite it — or at least have a good conversation — so they can estimate it |
| "All runtime errors are logged in a consistent manner" | Acceptable as is |

The fourth case is the most interesting for an agent: the criterion is not vocabulary simplicity, but **the developers' ability to estimate**. A story unreadable to the team is a defect, even if accurate for the customer.

**"What is wrong with the requirements statement, 'All multipage reports should be numbered'?"** — "should be numbered" is ambiguous: must programmers code the feature without being obliged to? must pages be numbered if there is space left? (p. 255). The flaw is not "should" in itself, but what it leaves undecidable.

### Sizing and closing a story

**"Which of these stories is appropriately sized and can be considered a closed story?"** (question 7.2, p. 250):

| Story | Verdict |
|---|---|
| "A user can save their preferences" | Closed or not depending on the system; rather on the small side, but probably acceptable depending on system and team |
| "A user can change the default credit card" | Closed and correctly sized |
| "A user can log in to the system" | Not closed and probably too small |

Three remarks. Closure is not an intrinsic property of the sentence: it depends on the system ("depending on the system"). Size is not either: the same statement can be acceptable for one team and too small for another. Finally, "log in" is the typical example of the too-small, non-closed story.

**"What simple changes could improve the story 'Users can post their resumes'?"** — The problem is that we do not know whether a user can post several resumes. The conversation would probably bring it out, but better to write: "A Job Seeker can post one or more resumes" (p. 250). Lesson: an implicit plural is an ambiguity, not a detail.

**"What should the team do if they are consistently running out of room to write on the story cards?"** — Use smaller cards, to impose the discipline of leaving details out of the description (p. 255). The material constraint is here a writing tool, not an annoyance.

**"What could cause the customer to have a difficult time prioritizing stories?"** — Stories may be the wrong size, too big or too small, or fail to clearly express value for users or customers (p. 255). Difficulty prioritizing is therefore a symptom of writing or sizing, not only of governance.

**"What should you do if the team is consistently finding it difficult to plan the next iteration?"** — Consider that too many stories are interdependent, or too small, or too big (p. 255).

**"Do you prefer to write stories on note cards or in a software system?"** — Paper cards often win through simplicity: their limited space helps keep stories brief, and they can be moved on a table or wall for planning. A non-colocated team or one subject to strict traceability requirements will prefer software (p. 256).

### Slicing

**"Break this epic up into appropriately sized component stories: 'A user can make and change automated job search agents.'"** — Minimum two stories, one to create, one to edit. But slicing can take several forms, "depending on how long the stories are likely to take to implement" (p. 246-247). Example given:

- create an automated search agent;
- edit the agent's search parameters;
- change the agent's run times;
- change how the agent's results are reported.

Slicing therefore follows **axes of functional variation**, and its grain is calibrated on implementation duration, not on a nomenclature.

**"Assume the story 'A Job Seeker can search for open jobs' is too large to fit into one iteration. How would you split it?"** — Possible slicing by search parameters (location, keywords, job title, salary), and by results presentation. Cohn proposes a first story with a very simple list of found positions, then enrichment stories: more detail per position, user-chosen sorting, displayed fields, link to a full page (p. 249-250). The first slice is deliberately minimal; following ones add value without redoing the first.

**"How do you know if you are splitting too many stories?"** — You have to rely on gut feel ("you have to rely on your gut feel"). Splitting often is legitimate when the story was written deliberately as an epic, or when it is too big for an iteration. If you split frequently for other reasons, it is probably too much (p. 255). Cohn provides no threshold.

### Testing

**"Who specifies the tests? Who helps?"** — The customer specifies the tests. They generally work with a programmer or tester to create them, but "minimally the customer needs to specify the tests that will be used to know when a story has been correctly developed" (p. 249).

**"Why specify tests before the stories are coded?"** — Because it is "a useful and effective method for communicating the customer's assumptions about the new functionality" (p. 249). The justification is communication, not bug prevention.

**"How would you test the constraint 'The software will be easy to use'?"** — First define "easy to use": an experienced user doing common tasks in a minimum of keystrokes, or a new user quickly reaching a level of mastery? Most often it is the second reading. Hence a possible test: a new user can search for a job, register and post their resume within thirty minutes of first exposure to the system (p. 250). These tests do not run in nightly builds; they are checked by occasional usability tests, observing new users.

**"How should you handle a requirement for a system to scale up to use by 1,000 concurrent users?"** — Write it as a constraint, then accompany it with adequate tests: start with a test at 100 simultaneous users in one iteration, and rise gradually to 1,000 over several iterations (p. 256). The constraint is not a story, but it is verified in stages.

---

## What the book asserts without proving

This section isolates the assertions Cohn states as obvious and which, in these two appendices, rest on no measurement.

- **The synergy of the twelve practices.** "highly synergistic and interdependent", and the prohibition on choosing favorites (p. 234): it is a design argument, not a result. No data on what omitting a practice costs.
- **TDD guarantees well-structured, testable code** (p. 237). "Guarantees" is a strong word, without proof or condition. The book discusses neither cases where the test suite outlives the code it no longer describes, nor test maintenance cost.
- **The 15% figure for pairing** (p. 237) comes from a single cited study (Cockburn and Williams, 2001), summarized in five benefits. The study's conditions are not discussed, nor their transferability.
- **The on-site customer is essential** to the success of the story approach, otherwise delays disrupt progress (p. 240). The claim is categorical; no working remote-customer case is examined.
- **Sustainable pace produces more over time** (p. 238). It is presented as a team belief ("The belief is"), and the book goes no further.
- **Collective ownership is safe because unit tests prevent side effects** (p. 239). This assumes an exhaustive test suite, an assumption never quantified.
- **Eleven practices out of twelve suffice if you live the principles** (p. 241). Cohn says it himself as an opinion ("I think"), and the five principles are general enough to be invoked by almost any team.
- **The verdicts in appendix B.** "Probably too small", "may or may not be closed", "depends on the system": these are pedagogical judgments on chosen examples, not rules derived from a corpus. The answer on excessive slicing admits it: "you have to rely on your gut feel" (p. 255).
- **The link between difficulty prioritizing and story size** (p. 255) is a plausible inference, not an observation.

## What an agent can conclude, and what it cannot

**What it can conclude.**

1. **The writing role is on the customer side.** If the agent drafts a story, it does so holding the customer's role or preparing their decision — not silently substituting for them. The story must remain verifiable by tests the customer recognizes (p. 233, 237, 249).
2. **The criterion for a good story is the effect for the user, not technical purity.** A platform, language or library constraint can be acceptable if the intended users care about it (p. 245-246); otherwise it leaves the story and goes into a constraint or a technical decision.
3. **A story must be estimatable by the team.** If developers do not understand the statement, the right action is to rewrite or converse, not to force the estimate (p. 246). It is an operational criterion usable before any estimation.
4. **Closure and size are contextual.** "Log in" is the canonical example of the too-small, non-closed story (p. 250); "change the default credit card" is the example of the correctly sized story. But Cohn repeats "depending on the system": no universal threshold is given.
5. **Slicing follows functional axes and is calibrated on duration.** The examples given slice by parameter, by operation (create / edit), by presentation mode, and deliver the simplest version first (p. 246-247, 249-250). Horizontal slicing by technical layer appears nowhere.
6. **Writing tests before code is first an act of communication.** The reason invoked is to make the customer's assumptions explicit (p. 249), not to improve coverage.
7. **A non-functional constraint is handled in testable stages**, not as a single story: start low and progress by iterations (p. 256).
8. **The material constraint is a tool.** Small cards force brevity (p. 255); the medium is not neutral on the level of detail.

**What it cannot conclude.**

- **No size threshold.** The book never says "a story must fit in X days" or "beyond Y points, slice". The examples are judged case by case, with "probably".
- **No exhaustive slicing recipe.** Four examples in appendix B, not a catalog. An agent claiming to apply "Cohn's method" of slicing extrapolates.
- **No proof that these practices produce the announced results.** Neither the 15%, nor the TDD guarantee, nor the on-site customer effect are supported in these pages.
- **No obligation to adopt XP entirely.** Cohn himself opens the door to eleven practices out of twelve (p. 241); appendix A is context, not a specification for an agent.
- **Nothing on the contemporary format of stories.** No "As a… I want… so that…", no Given/When/Then, no definition of ready. The appendix speaks of cards, conversations and acceptance tests.
- **Nothing on the use of AI or a drafting agent.** The book assumes a present human customer, a colocated team and synchronous conversations; the case of an agent writing a story alone is not addressed and cannot be covered by analogy without saying so.
