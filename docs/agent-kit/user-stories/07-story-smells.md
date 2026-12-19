# Catalog of story smells — chapters 14-16

Source: Mike Cohn, *User Stories Applied for Agile Software Development* (2004), chapters 14 "A Catalog of Story Smells" (p. 157-163), 15 "Using Stories with Scrum" (p. 165-176), 16 "Additional Topics" (p. 177-187). Printed pagination.

---

## 1. The stance of chapter 14

Cohn borrows the vocabulary of "bad smell" from refactoring culture and applies it not to code but to **the use of stories in a project**: "indicators that something is amiss in a project's application of user stories" (p. 157). Each catalog entry follows the same form: a **name**, an observable **symptom**, a **discussion** explaining the mechanism, one or more **remedies**.

Three reading precautions, drawn from the text itself:

1. **A smell is not a fault.** It is an indicator. The same phenomenon can be healthy or unhealthy depending on frequency and context — Cohn says so explicitly for story splitting (p. 160-161).
2. **The symptom is a proxy, not the cause.** "Customer has trouble prioritizing" says nothing about the customer's competence: in two of the three cases described, the cause is in how the stories are written (p. 161-162).
3. **Responsibility is shared.** At the end of the chapter, the "Developer Responsibilities" and "Customer Responsibilities" lists are symmetrical: both sides must know these smells "as well as any others you may detect" and work to correct them (p. 163).

The catalog has **nine entries**. The first six concern the form and sizing of stories; the last three concern the relationship with the customer.

---

## 2. The nine smells

### 2.1 Stories Are Too Small — stories too small (p. 157)

**Symptom.** "A frequent need to revise estimates." Estimates must be redone regularly.

**Mechanism.** A small story has an unstable estimate because its cost depends on **implementation order**. Cohn gives two stories:

- *Search results may be saved to an XML file.*
- *Search results may be saved to an HTML file.*

The work overlaps heavily: "Time spent on one of the stories will reduce the time spent on the other" (p. 157). Estimating each separately amounts to estimating the same common base twice.

**Remedy.** Combine the stories for planning. "When the story is slotted into an iteration the story can be split; but, until it is necessary, the stories should remain combined" (p. 157). In other words: defer splitting until the moment it produces useful information, not before.

**Agent reading.** The smell is not detected from story size but from **backlog behavior**: estimates that move without scope changing. It is a signal of instability, not of granularity.

---

### 2.2 Interdependent Stories — interdependent stories (p. 157-158)

**Symptom.** "Difficulty planning iterations because of dependencies between stories."

**Mechanism.** Cohn describes a chain: a story can enter the iteration only if a second enters too, which requires a third, etc. The planner loses control over the iteration's composition; priorities no longer decide, but the transitive closure of dependencies.

**Cause.** Two possible origins, and the remedy depends on which one is observed: the stories are **too small**, or they have been **badly sliced**.

**Remedy.**

- If the stories are too small: combine them into one (p. 158).
- If they otherwise seem correctly sized: examine **how** they were separated. Chapter 7 recommended slicing into a "full slice of cake", including functionality from **all layers** of the application (p. 158).

The remedy for smell 2 therefore refers back to smell 1: both share the same root — a slicing done by technical layers rather than by value.

---

### 2.3 Goldplating — gilding (p. 158-159)

**Symptom.** "Developers are adding features that were not planned for the iteration, or are interpreting stories liberally and going beyond what is necessary" (p. 158).

**Mechanism.** Cohn identifies three motivations, all human and none malicious:

1. **The pleasure of impressing.** Some developers like "wowing" the customer; yet daily customer involvement makes surprise hard (p. 158).
2. **Pressure to produce.** In short iterations, you must always deliver something; goldplating offers "a brief chance to escape this pressure" — after all, if the feature is not finished in time, no one will know it had been started (p. 158).
3. **Personal signature.** Adding a few pet features is a way to make a mark on the project (p. 158).

**Example.** An overloaded screen was to be rewritten as a tabbed dialog box. The developer delivered the transformation, then added to the low-level code the ability to **tear off a tab** and move it around the screen. "This was not something the customer asked for" (p. 158).

**Remedies.** Three visibility mechanisms, no direct control:

- **Short daily meetings** where each person says what they are working on: "the team will self-policing against gold-plating" (p. 159). The remedy is light, not sanction.
- **End-of-iteration review** with a detailed demonstration of all new functionality. Recognized limit: "It will be too late to correct it during that iteration" — the effect is retroactive, on following iterations (p. 159).
- **QA**, if it exists, especially if it took part in developer-customer conversations (p. 159).

**Rule of conduct.** If a developer has a good idea, "she should suggest it to the customer for possible inclusion in the next iteration" (p. 158). The idea is not forbidden; it changes channel.

---

### 2.4 Too Many Details — too many details (p. 159)

**Symptom.** "Too much time is being spent gathering details well in advance of a story being implemented. Or, more time is spent writing about stories than talking about them" (p. 159).

**Mechanism.** The medium is here a measuring instrument. The notecard imposes a physical limit: "It is hard to cram lots of detail onto a small card" (p. 159). Adding detail beyond what the card allows is the sign of valuing documentation over conversation.

**Remedy.** Cohn quotes Tom Poppendieck: "If you run out of room, use a smaller card" (p. 159). The trick is not a joke: it **forces** the author to consciously choose what to keep. The remedy is a change of medium, not an effort of discipline.

**Agent reading.** The smell is measured by the **written/spoken ratio**, not by the number of words per story. A short misunderstood story is not progress; it is smell 2 or 8 announcing itself.

---

### 2.5 Including User Interface Detail Too Soon — interface detail too early (p. 159-160)

**Symptom.** Stories written early in the project — "especially a project to develop a new product" — that contain detail about the user interface.

**Mechanism.** A story that names a screen freezes a design decision before the problem is understood. Example given: *A Job Seeker can view information about the hiring company from the Job Description page.* The story assumes the existence of a "Job Description page".

**Remedy.** Reword without presupposing the screen: *When viewing details about a job, a Job Seeker may view information about the hiring company* (p. 160). Cohn specifies the nuance: at some point in the project, the team will inevitably write stories with interface assumptions, "However, for as long as possible you should avoid writing stories with this level of detail" (p. 159). The smell is therefore not the mention of interface in itself, but its **precocity**.

**Link with chapter 16.** This is exactly the argument developed further on interface: iteration is acceptable under the interface, costly above it (p. 181-182).

---

### 2.6 Thinking Too Far Ahead — thinking too far ahead (p. 160)

**Symptom.** Cohn gives a list of indicators, which makes this smell particularly operational:

- stories hardly fit on notecards;
- software is wanted instead of cards, without team size or geographic dispersion justifying it;
- someone proposes a **story template** supposed to capture all necessary details;
- finer estimates are suggested, for example in hours rather than days (p. 160).

**Mechanism.** This smell is "particularly common among teams accustomed to large upfront requirements engineering efforts" (p. 160). The inherited reflex is to specify everything before starting.

**Remedy.** Cohn does not propose a technique but a **return to fundamentals**: a "refresher course on the strengths of stories". The principle to reintegrate is that "for most problems it is impossible to identify all requirements in advance", and that good software emerges "through repeated iterations in which increasing amounts of detail are added" (p. 160). The team must remember what, in its previous process, had led it to adopt stories.

**Agent reading.** It is the most meta smell in the catalog: it concerns not a story but the **slope of the process**. The four indicators are signals of tooling and format, not content.

---

### 2.7 Splitting Too Many Stories — too much splitting (p. 160-161)

**Symptom.** "Frequently splitting stories during iteration planning so that the right amount of work fits in the iteration."

**Essential distinction.** Cohn takes care to clear splitting itself. Two legitimate reasons to slice a story during planning:

1. it is too big to fit in the iteration;
2. it contains both high- and low-priority sub-stories, and the customer wants only the high ones for the coming iteration (p. 160).

"Neither of these cases is representative of a problem" (p. 160). Slicing to respect sprint length and observed velocity is normal.

**Where the smell is.** In **frequency**: "the situation begins to smell when the team finds itself splitting stories frequently" (p. 161). The marker is subjective — "more often than feels reasonable".

**Remedy.** Review remaining stories and **spot in advance** those that should be sliced (p. 161). The remedy shifts work from planning time to backlog grooming.

**Agent reading.** It is the only smell in the catalog whose threshold is explicitly felt and not measured. An agent therefore cannot automate it; it can only flag repetition.

---

### 2.8 Customer Has Trouble Prioritizing — the customer prioritizes poorly (p. 161-162)

**Symptom.** Choosing and ordering stories is often difficult; sometimes "so difficult that it can be considered a smell" (p. 161).

**Cause 1 — stories too big.** Extreme example, the BigMoneyJobs site reduced to three stories:

- *A Job Seeker can search for jobs.*
- *A Company can post a job opening.*
- *A Recruiter can search for candidates.*

"Pity the poor customer who has to prioritize only among these stories!" (p. 161). The expected customer reaction is "But can't I have a little of this and some of that?" — that is, a request to slice. **Remedy.** Replace these stories with smaller ones, so the customer can choose **pieces** of each (p. 161).

**Cause 2 — absence of business value.** Two counter-examples:

- *A user connects to the database via a connection pool.*
- *A user can view detailed error information in a log file.*

These stories cannot be prioritized "because the business value of each is not clear" (p. 161). **Remedy.** Rewrite them to make value visible:

- *A user can start the application without a noticeable lag while connecting to the database.*
- *Whenever an error occurs, users are given enough information to know how to correct the error* (p. 162).

Cohn adds a more radical recommendation: the form of the rewrite depends on the customer's technical knowledge, "which is why the best recommendation is to have the customer write the stories herself" (p. 161).

**Agent reading.** The smell is diagnosed through the **customer's question**, not their silence. A customer who answers "a little of everything" asks for slicing; a customer who answers nothing has a value or relationship problem (smell 2.9).

---

### 2.9 Customer Won't Write and Prioritize the Stories — the customer refuses (p. 162)

**Symptom.** The customer does not accept responsibility for writing or prioritizing stories.

**Mechanism.** Cohn explains it by organizational culture, not by the person: "In a blame-filled organization there are always some individuals who have learned that their best decision is to avoid all responsibility" (p. 162). Not being responsible means not being blamed on failure, while keeping a chance to claim success. These people refuse difficult trade-offs and hide behind phrases like "It's not my problem that you can't complete everything by the deadline, figure out a way to do it" (p. 162).

**Remedy.** Do not insist on responsibility, but **remove the emotional charge**: "The best solution I've found in these situations is to find a way to let the customer off the hook" (p. 162).

- Find a **non-threatening** way to gather their opinion; depending on the person, this may require a private conversation.
- With several customers: announce that you collect everyone's opinions, but that **you yourself** will assume the final decision, "especially if they turn out to be wrong" (p. 162).

**Agent reading.** Cohn gives no technique for changing culture. The remedy is a **local workaround**: preserve information without demanding the signature. It is also the smell hardest for an agent to address, since it depends on a power relationship.

---

## 3. Diagnostic table

| Smell | Observable symptom | Main remedy | Page |
|---|---|---|---|
| Stories too small | frequent re-estimations | combine until slicing time | 157 |
| Interdependent stories | iteration planning blocked by chains | combine, or re-slice into vertical slices | 157-158 |
| Goldplating | unplanned features, broadly interpreted stories | visibility: daily scrum, detailed review, QA | 158-159 |
| Too many details | time spent documenting in advance; writing rather than talking | smaller card (Poppendieck) | 159 |
| Interface detail too soon | early stories naming screens | reword without presupposing the screen | 159-160 |
| Thinking too far ahead | templates, unjustified tool, estimates in hours | refresher on story fundamentals | 160 |
| Too much splitting | frequent slicing during planning | spot and slice in advance in the backlog | 160-161 |
| Customer prioritizes poorly | impossible trade-off, "a little of everything" | smaller, value-bearing stories | 161-162 |
| Customer refuses to write/prioritize | avoidance of responsibility | remove the charge, assume final decision | 162 |

---

## 4. Chapter 15 — stories in Scrum

### 4.1 Iterative and incremental (p. 165-166)

Cohn defines two words often used without definition.

**Iterative**: progressing by successive refinements. The team produces a first incomplete version, then refines. Example: a search screen first handles only the simple case, then additional criteria, then error handling. Sculptor analogy: they rough out the general form, then add detail, and "is unlikely to look on any one area as complete until the entire work is complete" (p. 165).

**Incremental**: building and delivering in pieces, each piece being a complete subset of functionality, fully coded and tested, expected not to need revisiting (p. 166). The incremental sculptor completely finishes one part before moving to the next.

Scrum and XP are **both**: iterative because they plan to improve an iteration's work in following ones; incremental because finished work is delivered throughout the project (p. 166).

### 4.2 Artifacts and roles (p. 166-168)

- **Sprints** of thirty days.
- **Product backlog**: "the master list of all functionality desired in the product" (p. 167). No exhaustive effort at startup: you note the obvious, enough for a first sprint; the list grows and changes afterward.
- **Sprint backlog**: the work the team commits to doing in the sprint.
- **Daily scrum**: brief daily inspection and adaptation meeting.
- **Team** of four to seven developers, self-organized, collective ownership of the work; role titles (programmer, architect, tester) are generally not used (p. 166-167).
- **Product owner**: essentially XP's customer; responsible for adding and prioritizing backlog items (p. 167).
- **ScrumMaster**: close to project manager, but "much more one of leadership than of managing"; they **serve** the team — removing obstacles and helping follow the rules — rather than directing it (p. 167).

Cohn notes that the actual backlog contains a mix: technical tasks ("Refactor the Login class to throw an exception") and user-oriented items ("Allow undo on the setup screen") (p. 168, Table 15.1). It is precisely this mix that stories will fix.

### 4.3 Planning, review, scrum (p. 168-172)

**Sprint planning** (up to one day). First half: the product owner describes remaining highest-priority features; the team asks enough questions to decide, in the second half, what it moves from the product backlog to the sprint backlog. The product owner does not have to describe the whole backlog: low-priority items can wait for the next planning. Together, team and product owner define a **sprint goal**, a short description of what the sprint must accomplish (p. 168).

Important point for the review: "the team will assess their success against the sprint goal, rather than against each specific item" (p. 169). The objective takes precedence over the list.

**Main rules** (p. 169-170), among which:

- each sprint must deliver working, fully tested code demonstrating something of value;
- the product owner prioritizes the product backlog;
- the team collectively chooses the amount of work pulled into the sprint;
- once the sprint has started, **only the team** can add to the sprint backlog — neither the CEO, nor a salesperson, nor the product owner;
- the product backlog, however, can be completed or reprioritized at any time;
- the daily scrum fits in three questions: yesterday, today, obstacles;
- only active sprint participants speak;
- the review demonstrates software, without slideshow, with at most two hours of preparation.

The counterpart is explicit: in exchange for the team's commitment, the organization commits not to change the sprint content. If a major event requires it, "the current sprint is aborted and a new sprint is started" (p. 170).

**Sprint review.** Each sprint produces a **potentially shippable product increment**: coded, tested, usable, that the organization could decide to deliver if the new functionality justifies deployment (p. 170). The review is deliberately informal: no PowerPoint, two hours of preparation maximum, so it remains "a natural result of the sprint" and not a diversion (p. 170).

**Daily scrum.** Standing if necessary, fifteen minutes, thirty at most, at 9:00 or 9:30. The three questions. Two substantive prohibitions:

- it is not an interrogation by the ScrumMaster: commitments are made "to each other", not to the manager or the company (p. 171);
- you do not solve problems there and do not design the system: you note them, you handle them afterward (p. 171).

Cohn adds a question never to ask: "How much time do you have left on the 'Order a book' story?" (p. 172). The information is important, but asking it in the scrum would turn it into a numbers session; estimates are updated elsewhere, on a whiteboard or tool.

### 4.4 What stories bring to Scrum (p. 173-174)

Cohn reports having had "great success" expressing backlog items as stories (p. 173). The move is a **constraint**: the product backlog contains **only** stories, each required to describe an item of value for a user or for the product owner.

Four benefits, one per ceremony:

1. **Product backlog.** With all items in a language the product owner understands, it becomes easy for them to trade one feature against another (p. 173). To seed the backlog, Cohn recommends first identifying **user roles** then handling stories role by role — which combines Scrum with a requirements identification technique (p. 173).
2. **Sprint planning.** Stories force each item to deliver value the customer can assess; meetings are "easier to conduct and go faster" than when the benefit of technical items like refactoring the Login class must be explained (p. 173). They also break down easily into tasks (p. 174).
3. **Sprint review.** It is simpler to demonstrate what was done when the backlog is made of customer value than when it mixes technical tasks, requirements, incidents and fixes (p. 174).
4. **Daily scrum.** The story recalls the **intention** behind development. The sprint starts with partial understanding: you know you are adding a search screen, not which fields will be searchable or how criteria combine. The story, plus ongoing conversations with the product owner, helps the team know whether it has gone far enough — "or perhaps too far" (p. 174).

### 4.5 The Cosmodemonic Biotech case study (p. 174-175)

A life sciences software company had just delivered, after nine months of waterfall, a product for geneticists. Shortly after deployment at the first beta site, it was acquired. The buyer wanted the customer base but judged the software needed rewriting: client technology (HTML) incompatible with its vision, target market moving from large pharmaceutical labs to academic labs and small biotechs, and "a relatively poor implementation throughout much of the original code" (p. 175).

The rewrite had to deliver essentially the same functionality with a team of at most seven people, in Scrum augmented with stories.

| | Waterfall | Scrum + stories |
|---|---|---|
| Use case pages | 3,000 | 0 |
| Stories | 0 | 1,400 |
| Calendar months | 9 | 12 |
| Person-months | 540 | 54 |
| Lines of Java | 58,000 | 51,000 |
| Java lines / person-month | 120 | 840 |

(p. 175, Table 15.2)

Cohn concludes: "By all measures the project was a success" (p. 175). The project took twelve months instead of nine, but with 54 person-months instead of 540, for a comparable volume of code. He draws from it a productivity argument, not a calendar-speed one.

**Critical reading.** The table compares two projects, not two methods: rewritten product, different team, different technology scope, original code judged mediocre, changed target market. Cohn honestly presents it as a case study, but the "lines of code per person-month" column invites a causal reading that the setup does not allow.

---

## 5. Chapter 16 — additional topics

### 5.1 Non-functional requirements (p. 177-179)

A frequent blockage for beginner teams: believing that **everything** must go through a story. Yet "most projects will encounter at least a few requirements that cannot be adequately reflected as stories" (p. 177), most often non-functional requirements. Cohn lists: performance, accuracy, portability, reusability, maintainability, interoperability, availability, usability, security, capacity (p. 177-178).

Many are handled as **constraints**. The remedy is chapter 7's: write the constraint on a card and annotate it "Constraint" (p. 178). Most of the time, an automated test — run at least daily — verifies compliance with the constraint. A few are neither testable nor worth testing: "The system shall be written in Java" is the example given, since there are simple ways to verify the thing (p. 178).

Beyond that, Cohn does not prescribe: if the system has more complex requirements, the story approach must be supplemented with "whatever additional format or technique best expresses those requirements" (p. 186). Example: a data dictionary giving the size and type of each variable, if the project benefits (p. 178).

Examples of constraints from table 16.1:

| Domain | Constraint |
|---|---|
| Performance | 80% of database searches return their results to the screen in under two seconds |
| Accuracy | The software correctly predicts the winner of a football match in at least 55% of cases |
| Portability | The system will use no technology making a port to Linux difficult |
| Reusability | The database and database access code will be reusable in future applications |
| Maintainability | Automated unit tests must exist for all components and be run in full at least every 24 hours |
| Interoperability | The system will be written in Java; configuration data in XML; data stored in MySQL |
| Capacity | The database will be able to store 20 million members on the specified hardware while meeting performance objectives |

(p. 178-179)

**Agent reading.** The constraint is a **separate channel**, not a disguised story. It has an owner (the team), a form (annotated card) and often automatic verification. A story containing "and the system must respond in under two seconds" mixes two natures of requirement.

### 5.2 Paper or software? (p. 179-181)

The question is posed as a false dilemma. Cohn presents both camps then refuses to decide absolutely.

**For cards.** Simplicity — XP's primary value; they encourage interaction and discussion; they can be laid out, stacked, sorted, taken to meetings (p. 179). Their decisive advantage: "their low-tech nature is a constant reminder that stories are imprecise" (p. 179). Displayed in software, stories "may take on the appearance of IEEE 830-style requirements", which pushes toward adding unnecessary detail (p. 179). Their physical limit is also a protection.

**Against cards.** They get lost — "found weeks later in a pile under a desk" (p. 180). Writing acceptance tests on the back may run into available space (p. 179-180).

**For software.** Dedicated tools (VersionOne, XPlanner, Select Scope Manager) or general-purpose ones (spreadsheets, bug trackers, wikis); traceability required by ISO certification; non-colocated team (p. 179-180).

**ClickTactics** (Mark Mosholder). Moved from cards to VersionOne's V1:XP because the sales force and management are spread across several sites: impossible to say "go look at the board". The limited visibility given to certain customers became a sales argument — "We can get you new functionality in three weeks" — and Mosholder sees no downside to the decision (p. 180).

**Diaspar Software Services** (J. B. Rainsberger). Consultant, often far from the customer: a FitNesse wiki, one page per story, questions noted on the page with the word "todo". The customer searches for "todo" several times a week and answers; urgent matters go by phone, and there are surprisingly few. He notes however: "having everyone in the room makes it unnecessary to put stories on a wiki" (p. 181).

**Recommendation.** "Both approaches can be appropriate" (p. 180). Start with cards, observe what happens in your environment, and switch only if there is a compelling reason (p. 181). The criterion is neither fashion nor purity: it is team dispersion, traceability requirements and the need for external visibility.

### 5.3 Stories and user interface (p. 181-183)

Cohn starts by conceding the reproach: agile methods "largely ignore issues of designing the user interface" (p. 181). He explains why: agility is highly iterative, traditional interface design is "big-bang" with strong dependence on initial design.

The usual reasoning is that deferring conversations until the developer is ready costs a little rework, but pays more by avoiding discussion of abandoned features and letting the customer adjust the course in small touches (p. 181-182).

**Objection.** This reasoning holds for what happens **under** the interface. Above it, rework has a specific cost: it applies to users who have already learned the interface. Cohn quotes Larry Constantine (2002):

> For user interfaces, the architecture—the overall organization, the navigation, and the look-and-feel—must be designed to fit the full panoply of tasks to be covered. [...] Even small adjustments in the placement or form of features can be problematic for users. (p. 182)

Consequence: if the interface is important to the product's success, it must be thought about from the start. Changing the interface then becomes an implicit project constraint — "Change the user interface as little as possible once it's started" (p. 182).

**Proposed remedy.** A story-based variant of Constantine and Lockwood's *agile usage-centered design*:

1. model user roles;
2. gather high-level stories;
3. prioritize them;
4. refine high- and medium-priority stories;
5. organize them into groups;
6. create a paper prototype;
7. refine the prototype;
8. start programming (p. 182).

Detail: prioritize in three groups (high: must be in the next version; medium: desired; low: postponable), set low aside during refinement, group stories "that have a high likelihood of being performed together", draw one paper prototype per group, show it to users or their representatives, improve it (p. 183).

**Guardrail.** Stay light: some prototyped stories will be abandoned before being developed. "Avoid spending any more time than necessary" — a few days to a few weeks at most, the upper end of the range concerning commercial software with remote users (p. 183).

**Sidebar "Write Two".** Ward Cunningham, consulted on a project debating the interface (browser or native application), decided: "Write two user interfaces." Logic: neither is hard to write, and the pair keeps the business layer honest — no feature would unduly migrate to the client side, since that would require writing it twice (p. 183). The team judged it too costly and ignored the advice; customers later told them they had chosen the wrong technology, and a project was launched to add a second interface (p. 183).

### 5.4 Keeping stories? (p. 184-185)

The debate opposes the pleasure of tearing up a finished card to the caution of those who prefer not to throw away.

Cohn decides not by principle but by **cost**: with software, there is hardly any reason to delete a finished story; with cards, the pleasure really exists, and he practiced it while writing this book. On a software project, he nevertheless prefers to archive cards, "on a shelf with a rubber band" (p. 184).

Three situations where he was glad to have kept requirements:

1. **Company acquisition.** The buyer had a waterfall process with many milestones. Showing the actual process, from stories to code to tests, made it possible not to adopt the house standard — then to spread elements of it to other divisions (p. 184).
2. **Product rewrites.** A commercial product that failed for bad technology choices, rewritten with moderate success; a successful client-server product, rewritten five years later for the web. "Whenever there were even outdated stories or requirements, they were useful to have around" (p. 184).
3. **Due diligence.** A startup had to provide "a copy of the requirements" to close a decisive contract. The stories were stored electronically: extracted, pasted into a Word document, with cover page and signature page, "and everyone was happy" (p. 185).

**Recommendation.** Keep them. With software: leave it installed or print a report and file it. With cards: keep them or photocopy three per sheet (p. 185). The summary formula is clear: "Err on the safe side" (p. 186).

**Agent reading.** This is not an argument for exhaustive documentation. Kept stories serve as **decision memory** and process evidence, not as a reference specification. Their value is biographical, not normative.

### 5.5 Stories and bugs (p. 185)

Simple rule: treat each bug report as a story.

- If the fix takes about as long as an ordinary story, the bug is handled like any other story.
- If the team expects to fix it quickly, group bugs into one or more stories. With cards: staple them together behind a cover card, and treat the bundle as a single story for planning (p. 185).

**Sidebar "What About Colors?".** Color cards by type (white for stories, red for bugs, blue for engineering tasks) appeal "in theory" but are not worth the constraint: you have to carry several decks, and a story written on the wrong-colored card must be recopied. "I'll stick to what's simple—a huge pile of white cards" (p. 185).

**Agent reading.** A bug is not a category of requirement: it is a **work item** that is aggregated or not according to its cost. The question is not "is this a bug?" but "does this deserve a backlog line?".

### 5.6 Chapter 16 synthesis (p. 186)

Cohn ends with five points, exactly matching the sections above: constraints for non-functional requirements and complementary format if necessary; neither cards nor software are universally better; iterating on the interface clashes with already-trained users, hence the possible contribution of agile usage-centered design; keep stories; staple small bugs behind a cover card.

---

## 6. What the book asserts without proving

This section does not contest the catalog's practical value. It distinguishes what is **argued** from what is **asserted**.

- **Empirical status of smells.** The catalog is built on Cohn's consulting experience. No measurement, no study, no threshold: triggers are "frequently", "too much", "more often than feels reasonable" (p. 160-161). A smell is an expert judgment, not a test.
- **Absence of hierarchy.** The nine smells are presented flat. The book says neither which to handle first, nor which often coexist, nor what happens when remedies contradict each other — for example combining stories (smell 1) while wanting them small and value-bearing (smell 8).
- **Effectiveness of remedies.** Daily visibility against goldplating is a reasonable hypothesis, not a result. Cohn himself acknowledges that the end-of-iteration review arrives too late for the current iteration (p. 159).
- **Restricting the backlog to stories.** The claim that this makes prioritization "much easier" rests on personal testimony — "I have had great success" (p. 173) — without comparison with a mixed backlog.
- **Cosmodemonic case study.** The numbers are striking (54 vs 540 person-months) but the setup compares two historical projects, not two methods: rewritten code, different team, era, technology and market. The "lines of code per person-month" ratio is a derived indicator, sensitive to scope and code quality. Cohn does not claim a controlled experiment; the reader must not reconstruct one on his behalf.
- **Scrum details.** Thirty-day sprints, teams of four to seven, fifteen-minute scrums, two hours of review preparation: these are **2004 conventions**, not demonstrated optima.
- **"Potentially shippable".** The notion is defined (p. 170), not measured. Nothing says how to verify that an increment really is, nor what happens to teams that never reach it.
- **Interface.** The argument relies on Constantine, which is solid, but the eight-step sequence is evaluated nowhere. The "Write Two" anecdote is a lesson in hindsight, not proof that dual interface is economical.
- **Keeping stories.** Recommendation based on "a handful of situations" (p. 184) where it served. The cost of keeping is not quantified; the cost of not keeping is illustrated by favorable cases.
- **Bugs.** The aggregation rule is accompanied by no data on what visibility is lost when ten bugs are stapled behind a card.
- **Blind spots.** The book does not address: backlog size at scale, story debt, measuring the effect of a remedy, distributed teams beyond tool choice, security and performance as engineering disciplines (only as constraints to verify), nor the case where the customer refuses for structural rather than cultural reasons.

---

## 7. What an agent can conclude, and what it cannot

### What an agent can do

1. **Use the catalog as a diagnostic grid.** Nine entries, each with an observable symptom and a remedy. It is directly operational: observe a symptom, name the smell, propose the remedy.
2. **Look for the cause before blaming the person.** Smell 8 is often resolved by slicing or rewording, not by explaining something to the customer. Smell 9, however, belongs to power relationships, not competence.
3. **Distinguish healthy splitting from pathological splitting.** Slicing because a story is too big or mixes priorities is normal; slicing **systematically** during planning signals a poorly groomed backlog (p. 160-161).
4. **Treat estimate stability as a signal.** Frequent re-estimations without scope change point to stories that are too small or coupled, not to an imprecise team.
5. **Check value before priority.** A story that cannot be prioritized is often a disguised technical story: "A user connects to the database via a connection pool" does not state its value (p. 161).
6. **Separate requirement channels.** Stories for value; constraint cards for non-functional requirements; traditional format if necessary (p. 177-178, 186).
7. **Flag stories coupled to interface early.** A story naming a screen before the problem is understood is smell 5, and chapter 16 explains its real cost for already-trained users (p. 159-160, 182).
8. **Recommend keeping stories** as low-cost insurance, with a precise purpose: decision memory and process evidence (p. 184-185).
9. **Aggregate small bugs** behind a cover card for planning, without making them a requirement category (p. 185).
10. **Choose the tool according to three criteria**: team dispersion, traceability requirements, need for external visibility. Not according to doctrine (p. 179-181).

### What an agent cannot do

1. **Decide that a project is sick on a single smell.** The book itself qualifies these as indicators, not faults (p. 157). An isolated symptom can be an epiphenomenon.
2. **Set a threshold.** No number of stories per iteration, no written/spoken ratio, no splitting frequency is given. "More often than feels reasonable" (p. 161) is not automatable.
3. **Conclude from smell 9 about the person.** The customer's refusal is explained by the organization's culture (p. 162). Without context, an agent cannot distinguish a failing customer from one caught in a blame trap.
4. **Decide paper against software absolutely.** Cohn explicitly refuses to (p. 180-181). The answer depends on the environment, not on a principle.
5. **Claim a productivity gain in the book's name.** The case study is a comparison of projects, not a controlled trial. Citing "840 vs 120 lines per person-month" as proof would be a misreading.
6. **Deduce the interface architecture from a story.** Chapter 16 recommends a separate prototyping activity, not a story prescribing a screen (p. 182-183).
7. **Replace performance or security engineering.** A constraint on a card is not a load test plan or a threat review; Cohn refers to complementary formats (p. 178, 186).
8. **Measure the effect of a remedy.** The book provides no evaluation instrument. An agent can propose a remedy and observe, not conclude on its effectiveness.
9. **Apply the framework out of its context without saying so.** Thirty-day sprints, colocated teams of four to seven, single product owner: these are the assumptions of 2004. Transposing them to a distributed organization or a regulated domain requires explicit adaptation, not a quotation.
10. **Fill the blind spots.** Neither story debt, nor backlog at scale, nor measuring smells appear in these chapters. An agent talking about them must flag it as an extrapolation, not as a reading of Cohn.

---

## 8. One-page recap

- **Nine smells, one shared logic**: an observable symptom, an explainable mechanism, a remedy that acts on the backlog or on visibility — never on the person.
- **Sizing dominates.** Four smells out of nine (too small, interdependent, hard prioritization, excessive splitting) refer to story size and slicing.
- **The remedy is often a change of medium.** Smaller card, story reworded without screen, backlog groomed in advance: you do not ask for more discipline, you change the tool.
- **Scrum does not require stories, but stories improve it** — backlog, planning, review, scrum: at each ceremony, the story brings a unit of value that the technical task does not provide (p. 173-174).
- **Not everything is a story.** Non-functional requirements go through constraint cards or a complementary format (p. 177-178, 186).
- **Interface is the limit of iteration.** Under the interface, refining costs little; above it, it costs trained users (p. 181-182).
- **Keeping stories** is cheap insurance, turned toward memory and evidence, not toward specification (p. 184-186).
