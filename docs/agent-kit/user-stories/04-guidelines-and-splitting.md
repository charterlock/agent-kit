# Good stories and slicing — chapters 7-8

Digest of *User Stories Applied for Agile Software Development* (Mike Cohn, 2004), chapter 7 "Guidelines for Good Stories" (p. 75-83) and chapter 8 "Estimating User Stories" (p. 87-95). Printed pagination; page 84 is blank, pages 85-86 open part II "Estimating and Planning". The two cards reproduced in chapter 7 are described here, not facsimiled. Answers to end-of-chapter questions are not in these pages, nor are the developments referred to chapters 10 and 16.

Chapter 7 is a catalog of rules. Each has the same form: an observable symptom on a card, a rewriting rule, and a before/after example drawn from the fictional job listing site BigMoneyJobs. It is the most directly operational part of the book for an agent that must produce or critique stories, because it gives verifiable criteria card by card.

Two methodological remarks before going into detail. First, the chapter does not present the rules as a standard to apply mechanically: several are explicitly negotiable, and Cohn each time points out the trade-off they impose. Second, almost all rules concern the **form** of the card and not its content; they therefore assume that the work of identifying roles and gathering stories has already taken place. An agent applying chapter 7 to an empty backlog would obtain well-formed cards empty of meaning.

## Before entering the chapter

### Position of the chapter in the book (p. 75)

The chapter opens with a reminder of what precedes: the nature of stories, how to gather and write them, identification of key roles, and the place of acceptance testing. It is a way of saying that the rules that follow are **refinements**, not foundations. They fix cards already written; they replace neither conversation with the customer nor acceptance testing.

This position explains the tone: the chapter is prescriptive about form but always reluctant to settle definitively. At least three times, Cohn states a rule then tempers it in the next paragraph — closure against smallness (p. 77), interface outside against the inevitable return of interface (p. 79), format against freedom of format (p. 80). The catalog is therefore a set of sliders, not a set of hard constraints.

### How to read the rules (p. 75-82)

The thirteen sections of the chapter fall into four families, which helps remember them and apply them in a useful order:

- **Origin and slicing** — start from goals, slice the cake, write closed stories. These three rules determine *what goes into the backlog* and *how it is fragmented*.
- **Level of detail** — size to the horizon, keep interface out, admit that not everything is a story. These three rules determine *when* detail is written.
- **Wording** — include the role, write for a single user, write in the active voice. These three rules concern the sentence itself.
- **Card governance** — constraints, the customer writes, no numbering, the reminder purpose. These four rules concern *who* writes and *what* the card object is for.

The book's order is not exactly this order of families, and it is better to follow it as is: it progresses from the most structuring (the goal, the slice) to the most cosmetic (voice, number), through trade-offs of level of detail.

## Chapter 7 — Guidelines for Good Stories (p. 75)

Cohn opens by reminding the reader that they already have the foundations: what a story is, how to gather and write them, how to identify roles, what place acceptance testing holds. The pages that follow redefine nothing; they add quality rules (p. 75).

### Start with goal stories (p. 75)

On a large project, especially with many roles, the first problem is not writing a good story but knowing where to start. The recommendation is to proceed by role: for each user role, list the **goals** that role pursues by interacting with the software, then treat those goals as high-level stories from which to generate others.

The example is the candidate ("Job Seeker") of BigMoneyJobs. Their priority goal fits in one sentence — find a job — but the book breaks it into four finer goals: search for listings that interest them (by skill, salary, location), automate that search to avoid doing it by hand, make their resume visible so companies find them, and apply easily to listings they like. Cohn explicitly notes that these goals "really are high-level stories themselves" (p. 75).

The value of the maneuver is arithmetic: one goal per role gives an entry point, and each goal can then be unfolded into concrete stories. The counter-example is not given as a failed card; it is the situation described in the opening — a team facing a project with many roles and unable to start, because it looks for features instead of looking for intentions.

What to retain from the wording: the candidate's four goals are not screens or modules, they are **verbs in the infinitive from the user's point of view**. "Search", "automate", "make visible", "apply". None names a technology, none names a screen. That is exactly what will make possible, later in the chapter, the rule of keeping interface at a distance: if you start from goals, interface has no reason to appear in the initial sentence.

### Slice the Cake (p. 75-76)

This is the chapter's most cited rule. Faced with an oversized story, developers naturally lean toward slicing **by technical layers**. The book uses the example "a candidate can post a resume" and shows the faulty slicing:

- "A Job Seeker can fill out a resume form."
- "Information on a resume form is written to the database."

Both halves are unusable alone. The first lets you fill in a form whose data is not kept: not only is that not useful, it wastes the user's time. The second writes to the database data that no screen collects. The problem is not only delivery order, it is that each of the two stories violates the very idea of value for the user.

The right slicing, attributed to Bill Wake (2003a), is called "slicing the cake": "Each story must have a little from each layer" (p. 76). The story is cut by **slice thickness**, not by layer: first a resume reduced to essentials (name, address, education), then a full resume with everything an employer might want to see.

Two justifications are advanced, and they are distinct. The first is a risk justification: crossing each layer of the architecture with each slice brings integration problems up early, instead of discovering them at the end. The second is a deliverability justification: even imperfect, an application can be put into service with a partial feature **provided** that feature crosses the whole system. A technical slice can never be released.

The slicing criterion thus becomes very simple to state, even if it is sometimes hard to apply: a story resulting from slicing must be able to be **shown to a user who can use it**. The form without saving does not satisfy the criterion; writing to the database without a form does not either; the resume limited to name, address and education satisfies it, even if rudimentary.

Two clarifications in the text prevent hardening the rule beyond what it says. On the one hand, the preferred slice is not necessarily the smallest: "A Job Seeker can submit a resume that includes only basic information such as name, address, education history" remains a story of some size, not a one-hour increment. On the other hand, partial delivery is presented as conceivable and not ideal — "although not ideal" (p. 76) — which leaves open the possibility of not delivering with each slice, while requiring the slice to be deliverable in principle.

The word "cake" deserves to be taken seriously: a slice of cake contains a little of each layer, but it is not a layer. Technical slicing produces layers; slicing into portions produces slices. That is the whole difference, and it is a frequent source of disagreement in workshops, where the proposal "we do the database first" returns in one form or another.

### Write closed stories (p. 76-77)

The notion of *closure* comes from Soren Lauesen (2002), a compendium of requirements techniques that Cohn transplants as is onto stories. Definition: "A closed story is one that finishes with the achievement of a meaningful goal and that allows the user to feel she has accomplished something" (p. 76).

The counter-example is clear: "A recruiter can manage the ads she has placed." Managing your listings is never finished; it is a continuous activity, not an achieved objective. The rewrite breaks the story into as many closed acts: view resumes received for a listing, change the expiration date of a listing, delete an application that does not match the position. After each of these acts, "a user is likely to feel a sense of accomplishment" (p. 77).

The book immediately pairs the rule with a tension, and this is the most useful passage in the chapter because it prevents turning the instruction into dogma. Closed stories must remain small enough to be estimatable and plannable in an iteration; but they must also remain large enough that their details are not captured earlier than necessary (p. 77). Closure is therefore not an absolute criterion, it is a slider competing with two others.

The chapter summary gives the memorable formulation of this trade-off: a size such that "the user feels justified in taking a coffee break after completing the story" (p. 82).

The closure test we can derive is reproducible without the book: take the story, ask yourself at what moment the user can get up from their chair considering it is over. "Manage their listings" never produces that moment; "change the expiration date of a listing" produces it immediately. The book's formulation — "allows the user to feel she has accomplished something" (p. 76) — is moreover subjective by construction: it concerns the user's experience, not a state of the system. That is what makes it hard to automate and easy to discuss with a customer.

A word on vocabulary: the book borrows *closure* from Lauesen, author of a compendium of requirements techniques, and transposes it without adaptation. The French word "fermeture" renders the nuance poorly; it is not about closing a functional scope but about completing an action. An open story is a story that leaves the user in the middle of a gesture.

### Put constraints on cards (p. 77-78)

The practice comes from Newkirk and Martin (2001): annotating the card with the word "Constraint" for any story that must be **obeyed** rather than directly implemented. The exact definition targets "any story that must be obeyed rather than directly implemented" (p. 77).

The examples given cover very different registers: not making internationalization difficult later, reusing the existing order database, supporting fifty simultaneous users at peak (this is the content of card 7.1), running on all versions of Windows, reaching 99.999% availability, being easy to use. The family of non-functional requirements is recognizable, but the book treats them as cards, not as a separate document.

The operational point is that these cards **are neither estimated nor planned** in iterations. They are not useless for all that: at minimum they are taped to the wall as a reminder; at best, an acceptance test verifies that the constraint is not violated. Cohn recommends writing that test as early as one of the first iterations, when the risk of violation is low, then replaying it every iteration. The formula is categorical: "Whenever possible (and it usually is), write automated tests to ensure that constraints are being met" (p. 78).

The counter-example is provided by the book itself, as an open question. "The software will be easy to use" is in the list of constraints, and question 7.4 asks how to test such a constraint (p. 83) — with no answer in these pages. It is the admission that not all constraints lend themselves equally to translation into tests, and that the card does not dispense with making the requirement verifiable. `[missing content]` for the answer, which is elsewhere in the book (see chapter 16 for non-functional requirements, p. 78).

A methodological point can be deduced from the list: the constraints cited are of very diverse nature — portability, performance, availability, ergonomics, compatibility with existing systems, preparedness for internationalization. Some are measurable (99.999%, fifty simultaneous users), others are intentions ("easy to use"). The card practice works for the former and degrades for the latter. The book offers no hierarchy between them; in practice, it is therefore the acceptance test that sorts them out, which amounts to saying that the constraint that does not translate into a test will remain a note on the wall.

The link with slicing deserves noting: a constraint is not a story, so it is not sliced and not estimated. But it can constrain slicing — "the system must use our existing order database" forbids some technical slices and favors others. The constraint card is therefore also a parameter of slicing, not only an operational reminder.

### Size the story to the horizon (p. 78-79)

The principle is one of attention: you care for what is close, you leave what is far coarse. Concretely, the level of detail of a story follows its **implementation horizon**: stories for the next iterations are written at a plannable size, distant stories remain "much larger and less precise" (p. 78).

The example shows the mechanics in two steps. Four high-level stories are identified for BigMoneyJobs: post a resume, search listings, publish a listing, search resumes. The customer decides that the first iterations concern posting a resume. Only that story is therefore unfolded — add a resume, edit an existing resume, remove it from the site, mark it inactive, hide it from certain employers, see how many times it has been viewed — while the other three remain intact, at their epic level.

What makes the rule tenable is that the resulting list is not homogeneous: six fine stories, then three big blocks. Cohn accepts this heterogeneity and presents it as a normal use of story flexibility (p. 79).

The counter-example is not exhibited, but it is the exact symmetrical of the rule: slicing the whole backlog at the same grain at startup means paying for detailed conversations about features that will be rewritten before being reached. The book does not say this in those terms; it says attention must go "to the areas that most need it" (p. 78), which amounts to the same.

The rule's concrete mechanism is as follows: the level of detail is not a property of the story, it is a property of the **distance** between the story and the current iteration. The same story "post a resume" is a four-line epic at the start of the project and a family of six fine stories at the moment of implementing it. There is therefore no "right" version of the story in the abstract, only a version adapted to its horizon. This has a direct consequence on how to keep a backlog: the backlog contains objects of different ages, and that is normal.

Cohn specifies that enlarging distant stories is not a temporary negligence to be fixed: "the other three high-level stories will be left alone" (p. 79). The passive formulation is not accidental: leaving an epic alone is a management act, not an oversight.

### Keep the user interface out as long as possible (p. 79-80)

The diagnosis is general and targets all requirements approaches, not just stories: requirement and solution specification are mixed. The story states a need and, in the same sentence, already fixes how to satisfy it — most often through interface details. The instruction is therefore: "Keep the user interface out of your stories as long as possible" (p. 79).

The counter-example is a real card, reproduced in 7.2 and described plainly in the text: a story about the print dialog that talks about the printer list, adding and removing printers, automatic search, manual entry of a DNS name or IP address, and an advanced search restricted to an address range or subnet. At least four ways to search for a printer are specified before the problem has even been discussed. Cohn specifies that the card is faulty **because it arrives early** in the project's life (p. 79) — the criticism concerns timing, not only content.

For interface always ends up coming back in. As the software fills out, stories stop being new functionality and become modifications or extensions. The example given — "A user can select dates from a date widget on the search screen" — will cost three days of work whether the story is done at the beginning or the end of the project; but nobody would write that story at startup, before interface has even been considered (p. 79-80). The rule is therefore not a prohibition, it is a rule of timing.

The underlying criticism is that of mixing requirement and solution: "in stating a requirement, a solution is also either explicitly stated or implied" (p. 79). It is not a matter of taste, it is a matter of cost. A solution written into the requirement freezes a decision before the information needed to make it is available, and makes negotiation impossible: you can no longer discuss the need, only the mockup.

The test we can derive is easy to apply: read the story and ask whether screen names, controls, dialog boxes or interaction mechanisms appear in it. If so, only two cases justify their presence — the project is already advanced and the story is an extension, or the interface detail *is* the requirement (an accessibility story, for example). Outside these cases, the detail is a misplaced conversation residue.

The book does not say card 7.2 is wrong in itself. It says it includes "too many user interface details" **for development at the start of a project** (p. 79). The same card, arriving after the print dialog has been designed and discussed, would probably be acceptable. It is one more example of a time-dependent rule, like the horizon rule.

### Not everything is a story (p. 80)

Cohn concedes upfront that stories are flexible but not universal: "they are not appropriate for everything" (p. 80). Two examples of recourse to other formats: user interface guides, often better served by documents with screenshots; and interfaces between major systems, especially when one of the two is developed by an external provider, which benefit from being documented and validated independently of stories.

The decision rule is simple and worth quoting as is: "If you find that some aspect of a system could benefit from expression in a different format, then use that format" (p. 80). There is no hierarchy of formats, only a criterion of fitness.

The counter-example is implicit: wanting to express everything as stories, including what belongs to the technical contract between systems or to the visual charter. The book describes no team that did so; it only warns that the format must not become an obligation.

The practical scope of this section is larger than it seems, because it legitimizes a frequent answer in workshops: "this point is not a story". An interface guide, an interface contract between systems, an imposed data schema, a migration plan cannot be formulated as "a role can… so that…". Forcing them into the template produces artificial cards that will never be estimated correctly. The book allows removing them from the backlog, provided they are documented elsewhere and it is not pretended they do not exist.

The case of the interface between systems developed by different providers is the most interesting, because it mixes technical and political contract: the interface document must be validated by both parties, which a story card does not allow. Cohn does not develop this, but the choice of this example signals that the story is a dialogue tool **internal to a team and its customer**, not a contractual instrument between organizations.

### Include user roles in stories (p. 80-81)

If roles have been identified, they must be used in the wording. "A user can post her resume" becomes "A Job Seeker can post her resume". The difference seems small; the argument is psychological: "writing stories in this way keeps the user in the forefront of the developer's mind" (p. 80-81). Instead of interchangeable faceless users, the developer thinks about tangible people they must satisfy.

The book then reports the practice of Connextra, one of the first XP adopters, which imposes a short template on each story: "I as a (role) want (function) so that (business value)" (p. 81). Cohn acknowledges a sorting function in it, without making it an obligation.

The counter-example is the generic formulation based on "user", which leaves the role undetermined and therefore the needs undetermined. It is the only case in the chapter where the counter-example is a simple sentence rather than a card.

The Connextra example deserves careful reading, because it contains a clause that many later adaptations lost: "so that (business value)" (p. 81). The template asks not only who and what, it asks **why**. It is this third part that lets Cohn assert that such a template helps distinguish important stories from futile ones: a story whose value clause is empty or tautological ("so that I can click on the button") reveals its lack of stakes.

The author's reservation remains: "or with one of your own" (p. 81). The template is attributed to a team, proposed as an experiment, and never presented as a standard. An agent citing it must keep this reservation: it is a documented practice, not a prescription.

### Write for a single user (p. 81)

"Stories are generally most readable when written for a single user" (p. 81). For many stories, singular or plural changes nothing. For some, it changes everything, because the plural allows an ambiguity that the singular dissolves.

The example is a two-step slippage. "Job Seekers can remove resumes from the site" can mean that a candidate deletes their own resume — or others'. By moving to the singular ("A Job Seeker can remove resumes"), the problem becomes visible; it remains to close it with "her own resumes". The plural was not only a stylistic negligence, it masked an authorization question.

The counter-example is therefore the collective plural, and the benefit of the rule is explicitly cognitive: writing in the singular forces you to ask *who* acts and *on what*, which brings out access-right rules.

The progression of the example is instructive because it shows that the rule does not fix everything at once. Moving to the singular brings out the problem without resolving it: "A Job Seeker can remove resumes" is still ambiguous, and only the precision "her own" closes the question. Three successive formulations, three degrees of precision, and only one that is correct. An agent stopping at the second will believe it has applied the rule while it has only made the flaw visible.

Note that the rule does not say "a single person uses the software". It says the **sentence** is written from the point of view of a single user, even if the feature serves thousands. The distinction is between the generality of the need and the singularity of the statement.

### Write in the active voice (p. 81)

Shortest rule in the chapter, with its justification in the same sentence: "User stories are easier to read and understand when written in active voice" (p. 81). The rewrite example is given: "A resume can be posted by a Job Seeker" becomes "A Job Seeker can post a resume".

The passive has a precise cost here: it places the verb and object before the actor, so that the role — the information the previous rule seeks to highlight — recedes to the end of the sentence, or even disappears. The counter-example is the passive form itself, which is also what a technical specification spontaneously produces.

The rule seems cosmetic; it is not entirely. A story written in the passive can survive without an identifiable actor, which makes it compatible with the anonymity that the two previous rules fight. The active voice is therefore the grammatical foundation of the role and singular rules: without it, you can name a role and lose it immediately in syntax.

It is also the least costly rule in the chapter. It requires no additional information, no trade-off, no conversation: it is a mechanical rewrite, which can be applied to an entire backlog without risk. An agent can apply it without asking anyone's opinion, unlike slicing or closure.

### The customer writes (p. 81-82)

"Ideally the customer writes the stories." On many projects, developers help — by facilitating an initial writing workshop, or suggesting new stories to the customer. But responsibility is not delegated: "responsibility for writing stories resides with the customer and cannot be passed to the developers" (p. 81).

The argument is in two steps. The customer is responsible for prioritizing each iteration; yet you cannot prioritize what you do not understand, and the best way to understand a story is to write it. Writing is therefore not a documentation task, it is the appropriation mechanism that makes prioritization possible.

The counter-example is the developer who drafts the customer's cards, even with good intentions. The book does not forbid it as participation — help is allowed — but as transfer of responsibility.

The nuance is one of ownership: it is not that the customer would own the stories, it is that prioritization requires an understanding that only writing provides. A customer who validates cards written by others can perfectly understand them superficially and be wrong about their cost or dependency. Writing forces them to confront slicing.

The concession on initial workshops is important in practice. Cohn admits that developers participate in writing "during an initial story writing workshop" or by suggesting stories. The real model is therefore not a customer alone in front of cards, it is a customer writing in a facilitated setting, with developers asking questions. What the rule protects is the moment when it is decided what enters the iteration.

### Do not number the cards (p. 82)

The temptation is described precisely, because Cohn experienced it: numbering to track cards individually or add traceability. The typical scenario is card 13 being too big, torn up and replaced by 13.1, 13.2 and 13.3.

The verdict is unqualified: "numbering story cards adds pointless overhead to the process and leads us into abstract discussions about features that need to be tangible" (p. 82). The number creates a conversation object with no content left. Cohn prefers talking about "the story to add user groups" rather than "story 13", and especially not "story 13.1".

The alternative proposed is a short title on the card, then used as a shortcut to designate the story. The counter-example is therefore numbering and its decimal offspring — the remarkable point being that slicing mechanically produces numbering, which links this rule to the slicing rule.

The underlying reasoning is about the **materiality of the object**. A card is tangible, you pick it up, move it, tear it; a number is not, and it invites reasoning about the identifier instead of reasoning about the content. Cohn explicitly opposes the two formulations: "I'd rather talk about 'the story to add user groups' than 'story 13.' I especially don't want to talk about 'story 13.1.'" (p. 82). The title does the same designation work without creating an abstract hierarchy.

Note the form of the counter-example: the fault does not appear when numbering, but when slicing, when numbering forces inventing a lineage. It is a flaw that reveals itself only in use, which explains why it is so widespread.

The need motivating numbering — finding a card again, tracking a story over time — is not denied by the book; it is simply judged less costly than the chatter it induces. The book does not discuss contexts where traceability is an external obligation (audit, compliance), and that is a limit of the rule, not a refutation.

### Do not forget the purpose (p. 82)

Final reminder, closing the loop opened at the start of the book: "the main purpose of a story card is to act as a reminder to discuss the feature" (p. 82). The card must remain brief. You put just enough detail to know where to resume the conversation, never enough to replace the conversation.

The counter-example is the card that substitutes for the exchange: the more filled it is, the more it gives the illusion that the subject is handled, and the more the conversation that should have taken place is short-circuited. It is also the underlying justification for the previous rules — keep interface out, do not write everything at the same level, do not number: all protect the card as a reminder.

### Chapter summary (p. 82-83)

The closing list takes up, in the chapter's order, the instructions already seen: start from each role's goals; slice across all layers; aim for the coffee-break size; supplement stories with other techniques when the domain requires it; create constraint cards and display or test them; write fine for the near and broad for the far; keep interface out as long as possible; include the role; write in the active voice; write for a single user; have the customer write; keep stories short; do not number.

Four end-of-chapter questions are worth retaining as comprehension tests, because they reproduce the expected moves: slice "A Job Seeker can search for open jobs" (7.1); determine which of three stories is correctly sized and closed — save preferences, change the default credit card, log in (7.2); improve "Users can post their resumes" (7.3), an exercise combining role, singular and active voice; and test the constraint "the software will be easy to use" (7.4). The book does not provide the answers in these pages.

### Tensions between rules (p. 75-82)

Taken in isolation, the rules are easy to apply; taken together, they sometimes contradict each other, and the chapter proposes no arbitration mechanism. Four tensions deserve to be made explicit, because an agent applying chapter 7 mechanically will fall into one or the other.

**Closure against smallness.** This is the tension Cohn himself names (p. 77). A closed and small story does not always exist: some user goals require several screens and several sessions. The coffee rule (p. 82) decides in favor of closure, but it is metaphorical. In practice, the solution the book implements consists in seeking a **finer** closure rather than giving up closure — this is exactly what the recruiter example does, where "manage their listings" resolves into three smaller closed acts.

**Horizon against closure.** A distant story is broad and imprecise (p. 78); a closed story is precise about its end. The two rules therefore do not apply at the same time: horizon governs the level of **detail**, closure governs the **shape of the ending**. An epic can be closed in its statement ("a candidate can post a resume") while remaining vague in its content. Confusing the two produces either infinite epics or overly fine slices.

**Customer writes against developer knows.** The customer writes (p. 81), but it is the developer who knows what is technically consistent and what can be sliced. The book partially resolves this through the workshop, but leaves open the question of a backlog written by a customer who does not master technical constraints. It is the most frequent tension in practice and the least addressed.

**Interface out against useful story.** Prohibiting interface (p. 79) can produce stories that are unverifiable for a user — "a candidate can post a resume" without saying by what means. The book does not address this case; it bets that conversation with the customer fills the void, which assumes an available customer and a team that asks the right questions. The bet is consistent with the book's thesis, but it is not demonstrated.

## Chapter 8 — Estimating User Stories (p. 87)

The chapter opens with the question every project runs into: "When will you be done?" (p. 87). Cohn is not seeking precision, he is seeking a method that supports change. Six criteria are set: being able to change one's mind when new information arrives; working as well for epics as for small stories; not consuming much time; informing about progress and remaining work; tolerating imprecision; and serving to plan releases. The rest of the chapter is the demonstration that story points satisfy these six points at once.

### Story points (p. 87-88)

A story point has no universal definition: each team defines it as it sees fit. The book gives three examples — an ideal workday, without meetings, email, or phone; an ideal week; or a measure of the story's complexity. This variety led Joshua Kerievsky to propose the phrase "Nebulous Units of Time", or NUTs (p. 87).

Cohn's preference goes to the ideal day, for two reasons that must be distinguished. The first is practical: estimating in ideal time avoids recalculating all the obstacles of real life — Tuesday's meeting, Wednesday's dentist, email hours. The second is methodological: since points will eventually have to be converted into time to answer the initial question, starting from a unit that has a distant but real relationship with time makes conversion simpler than starting from an entirely nebulous unit.

### Estimating as a team (p. 88)

"Story estimates need to be owned collectively by the team" (p. 88). The distinction with the rest of the book is explicit: a story breaks down into tasks, and estimating a task belongs to whoever will execute it; estimating a story belongs to the team. Two reasons: we do not yet know who will work on it, so attribution cannot be finer than "the team"; and an estimate produced by several people is probably more useful than an individual's.

Practical consequence: a reasonable part of the team must participate. Beyond seven people, not everyone is necessary, but "generally the more developers involved the better" (p. 88). The customer participates while programmers estimate; they answer questions, but are not allowed to give their personal estimate or comment on an estimate they dislike.

### The estimation procedure (p. 88-90)

The method derives from Boehm's Wideband Delphi (1981): an iterative estimate, like iterative development. The sequence, as described by the book:

1. Bring together the customer and the developers who will participate, with the story cards and a stack of blank cards — even if descriptions are kept electronically.
2. Hand out a handful of blank cards to each person.
3. The customer draws a story at random and reads it to the developers. Developers ask all necessary questions; the customer answers as best they can, guesses if they do not know, or asks to defer estimating that story.
4. Each developer writes their estimate on a card **without showing it**.
5. All cards are turned over at the same time.

A sidebar, "Everything Takes Four Hours" (p. 89), sets what the estimate must contain. Borrowed from a TV series where a character claims everything in life takes four hours — the trip, the activity, the meal, the discussion about where they should have eaten, the return — it recalls that programmers must include everything needed to finish the story: testing the code, talking to the customer, possibly helping them plan or automate acceptance tests. Omitting these activities is believing that buying a couch takes an hour.

This is where divergence becomes useful: "It is very likely at this point that the estimates will differ significantly. This is actually good news" (p. 89). High and low estimates must explain their reasoning — and the book insists on tone: it must not be an attack on people, but an investigation of what they had in mind. The example is concrete: the high estimator thinks a database mock object will be needed and fears the standard compression algorithm will not be enough; the low estimator was thinking of storing in XML and had not seen the volume problem.

A discussion of a few minutes at most follows, during which the customer clarifies points, one or two things are noted on the card, and a new story may appear. Then a second round of cards. Generally estimates converge from the second round; if not, you start again. The book notes a counter-intuitive observation: the extreme estimators in the second round are often not those of the first, and positions sometimes reverse after discussion.

The stopping criterion is not unanimity: "The point is reasonableness not absolute precision" (p. 90). If four estimators say 4, 4, 4 and 3, Cohn asks the last one whether they agree to 4, and you stop. He concedes that you could discuss longer and agree on 3 or 4, but that the time spent would not be worth it. In practice, rarely more than three rounds are needed.

A detail of the procedure deserves noting, because it is often lost in adaptations: the customer can **ask to defer** estimating a story whose answer they do not know. The book explicitly provides for this case — "she takes a guess or asks the team to defer estimating that story" (p. 89) — and places it at the same level as the approximate answer. A story that cannot be estimated for lack of information is therefore not a failure of the meeting, it is a signal: the story lacks conversation, and it is the conversation that must be scheduled, not the estimate.

### What the meeting produces besides numbers (p. 89-90)

The description of the meeting brings out three outputs that are not estimates, and that are probably more important than they are.

First, **notes on the card**: "A note or two may be jotted on the story card" (p. 90). They are the pieces of understanding that emerged during discussion — a technical constraint, an open question, an assumption. The book has them written on the card itself, that is, where they will be found again at implementation time.

Then **new stories**: "Perhaps a new story or two is written" (p. 90). Discussion often reveals that part of the work is independent and deserves its own card. It is a slicing that happens during estimation, which confirms that the two activities are linked in practice even if they are conceptually distinct.

Finally, **clarification**: the customer's questions, the developers' answers, disagreements about scope. A quality criterion for an estimation meeting can be deduced: a story that comes out with a number but without clarification has gained only an appearance of handling, and the number gives the illusion that the subject is settled.

This section is also where the book defines the customer's exact role in estimation: they participate, answer, clarify — and "she isn't allowed to contribute her personal estimates or editorialize when she hears an estimate she disapproves of" (p. 88). The prohibition is twofold: do not estimate, and do not comment on an estimate you dislike. The second half is the hardest to uphold, because it forbids implicit negotiation by sighing.

### Triangulating (p. 90-91)

Once a few estimates are placed, it becomes possible and necessary to **triangulate**, that is, to estimate a story by its relation to others. If one story is worth 4 points and another 2, the team must agree that the first is about twice the second; and a 3-point story must seem bigger than 2 without reaching 4. None of this is exact, but triangulation serves a precise use: verifying that the team is not slowly drifting in its definition of the point.

The material setup proposed is simple: pin cards to the wall in order of size, draw vertical columns, label each column with a number of points, and place each new story in the right column, then compare it at a glance with its neighbors to see if it is "about the same".

The counter-example is not a card but a behavior: estimating each story in isolation, without reference to previous ones, and letting the meaning of the point drift from iteration to iteration. That is precisely the drift that triangulation detects.

### Using story points (p. 91-92)

At the end of an iteration, the team adds the points of completed stories and uses that as a forecast for following iterations of the same length. This number is called **velocity**. A team that completes 32 points in two weeks estimates it will do 32 points next time.

The book then demonstrates that the accuracy of estimates matters little, with a numerical example: 300 points total, a forecast of 30 points per iteration, hence ten iterations; in reality 50 points in the first, hence six iterations. Should you keep 50? Yes, under three conditions (p. 91-92): that nothing unusual affected productivity (overtime, extra staff, etc.); that estimates were produced consistently, which the team process precisely ensures; and that the iteration's stories are independent, which is the case if they were written as chapter 2 recommends. An iteration made solely of interface work, for example, does not generalize to following ones.

### Why this works, and pair programming (p. 92-93)

The theoretical argument invoked is the central limit theorem: the sum of a number of independent samples, whatever their distribution, is approximately normal. A team's estimates can therefore be biased downward, upward, or distributed anyhow: an iteration drawn from this set will itself be normally distributed, which allows using its measured velocity to predict following ones.

Cohn immediately pairs the remark with its limits, and this is important for serious use: the velocity of one iteration is not a perfect predictor. An iteration containing one twenty-point story rather than twenty one-point stories predicts less well. And velocity changes when the team learns a technology, a domain, or gets used to new members.

On pair programming, the position is clear: it has no effect on estimates in points. The example opposes two teams of two developers. Without pairing, in ideal days, two 3-point stories in a one-week iteration give a velocity of 6. With pairing, with points defined in ideal pair-days, the same stories are worth 2 points each and velocity is 4. "While represented by different numbers, the velocities in these two cases are the same" (p. 93). The choice of unit affects velocity, not the estimate; it is therefore free, provided it is stable.

### Precision decreases with size (p. 93)

A problem specific to points is that you cannot always justify differences. Discussing between 2 and 3 points makes sense: that is 50% more work. Discussing between 7 and 8 no longer does: the difference is too fine to perceive, and the debate assumes a precision the process does not have. The book then recommends constraining estimates to predefined values, and gives a possible sequence — one half, 1, 2, 3, 5, 8, 13, 20, 40, 80 — explaining its value: it reflects the fact that the less you know, the bigger the object. For an epic, the team chooses between 40 and 80, it does not wonder about 79 or 80.

The counter-example is therefore the precise number on a vague object — 7 against 8, which gives the illusion of measurement.

### Reminders and responsibilities (p. 93-95)

Three facts are recalled to dispel frequent confusion around points (p. 94). One team's points are not another's: a 3-point story here may be worth 5 elsewhere. When an epic is broken down, the sum of the estimates of the stories composing it need not equal the epic's estimate. Likewise, when a story is broken down into tasks, the sum of tasks need not equal the story's estimate.

Responsibilities are then explicitly divided. On the developers' side (p. 94): define points in a way that is relevant and usable for the team, and stick to it; give honest estimates without yielding to temptation or pressure to underestimate; estimate as a team; produce estimates consistent with one another, that is, all 2-point stories look alike. On the customer's side (p. 95): participate in estimation meetings, but to answer questions and clarify stories, without estimating themselves.

### Why estimation is not slicing

The chapter does not devote a section to this confusion, but it provides all the elements to dispel it, and it is the most useful point for an agent.

Slicing is a **qualitative** operation: you look for a slice that crosses all layers and ends on an achieved goal (chapter 7). Estimating is a **relative quantitative** operation: you situate an already sliced object relative to others, without changing its nature. The two operations resemble each other because they manipulate size, but they do not produce the same thing.

Three markers in the book clearly separate the two. First, slicing changes value: stories resulting from slicing must each bring something to the user, otherwise slicing is faulty — that is the whole argument against separating form/database. Second, the estimate of a whole is not the sum of its parts: Cohn says it twice, for epics and for tasks (p. 94); if estimation is not additive, it cannot serve to slice by subtraction. Finally, velocity absorbs estimation error but not faulty slicing: a team that systematically overestimates remains predictable, a team that slices by technical layers delivers unsellable increments whatever the number of points.

In other words, bad slicing is not fixed by better estimation; bad estimation is fixed by measuring velocity. The two disciplines are independent, and chapter 8 assumes the work of chapter 7 is already done.

## Vocabulary landmarks

The terms these two chapters add to the book's vocabulary, with the page where they are introduced. This list is not a glossary of the whole work, only of the notions used here.

- **Goal story** — high-level story formulated as a role's intention, used as a starting point to generate finer stories (p. 75).
- **Slice the cake** — slicing a big story into slices that contain a little of each technical layer; phrase from Bill Wake (p. 76).
- **Closed story** — story that ends on the achievement of a meaningful goal, leaving the user with the feeling of having accomplished something; notion borrowed from Lauesen (p. 76).
- **Constraint card** — card marked "Constraint" carrying a requirement to obey rather than to implement; neither estimated nor planned (p. 77-78).
- **Implementation horizon** — distance between a story and the iteration where it will be done, which determines its level of detail (p. 78).
- **Story point** — estimation unit specific to each team; the book favors the ideal workday (p. 87).
- **NUT (Nebulous Unit of Time)** — humorous name proposed by Joshua Kerievsky for story points, because of the variety of their definitions (p. 87).
- **Wideband Delphi** — iterative estimation procedure by Boehm (1981) from which the chapter's method derives (p. 88).
- **Triangulation** — estimating a story by comparison with already estimated stories (p. 90).
- **Velocity** — number of story points a team completes, or plans to complete, in an iteration (p. 91).
- **Deferred estimate** — postponing the estimate of a story the customer cannot clarify on the spot (p. 89).

Two false friends to flag for a French-speaking reader. "Slice the cake" does not mean "cut into small pieces" but "cut into portions": the metaphor is that of the portion containing all layers, not that of an isolated piece. And "closed story" does not mean "story closed in the sense of a frozen scope": it is a story whose action ends, not a story whose content is locked.

## What the book asserts without proving

- **The link between slicing into portions and risk reduction.** Cohn advances two reasons — exercising each layer brings problems up early, and a partial but cross-cutting feature is deliverable — without project data. It is reasoning, not measurement. The case where the fine slice costs more than the technical slice (repeated migrations, screen rework with each slice) is not discussed.
- **The cognitive benefit of form rules.** Including the role "keeps the user in the forefront of the developer's mind" (p. 80-81), writing in the singular makes ambiguities visible, the active voice is "easier to read" (p. 81). None of these claims is supported; they are plausible and consistent with one another, but they are author intuitions.
- **The superiority of customer writing.** The argument is logical — you do not prioritize what you do not understand — but the book does not address cases where the customer has neither the time nor the skill to write, frequent in practice. The concession on developer help moreover weakens the rule without replacing it with a criterion.
- **The superiority of team estimation.** "estimates derived by the team, rather than a single individual, are probably more useful" (p. 88) — the word *probably* carries all the weight. No comparison is provided.
- **The effectiveness of triangulation.** The claim that it prevents drift in the meaning of the point is convincing but not measured; the book does not say what drift would be detectable or from when.
- **Recourse to the central limit theorem.** The argument (p. 92) assumes independent samples of comparable variance; Cohn partially acknowledges this by admitting that a big isolated story degrades prediction, but he does not discuss heavy-tailed distributions or dependencies between stories in the same iteration.
- **The optional nature of numbering.** The claim that numbering adds pointless overhead is an experience judgment; traceability, a real need in some regulated contexts, is dismissed in one sentence without examination.
- **The universality of testable constraints.** "Whenever possible (and it usually is)" (p. 78) is optimistic, and question 7.4 on "easy to use" remains unanswered in these pages.

## What an agent can conclude, and what it cannot

**What it can conclude.** Chapter 7 provides a review grid usable as is on an existing card, in a reasonable verification order: does the story start from an identifiable role goal; is it closed, that is, does it end on an act the user can consider finished; does its slicing, if too big, cross layers instead of separating them; is the role named, in the singular, in the active voice; is interface absent or justified by the project's age; does the card remain a reminder rather than a document. An agent can also apply the horizon rule to refuse to detail a distant story, and the constraints rule to move out of the backlog what must be obeyed rather than delivered.

On estimation, the agent can conclude that points are relative and not convertible between teams, that estimation belongs to the team and not to the story's writer, that consistency between stories matters more than the accuracy of an isolated story, and that uncertainty must be encoded in the scale rather than in decimals.

**What it cannot conclude.** The book does not say how to decide *which* slice to take when several slicings all cross layers — for example by role, by data type, or by frequency of use. It gives no criterion to arbitrate between closure and fineness when the two contradict each other, except the coffee image (p. 82), which is not a criterion. It says nothing about stories with no identifiable user — technical tasks, migrations, legal obligations — except through constraint cards, which are neither estimated nor planned and therefore leave the question of the corresponding work entirely open. It provides no slicing method for an epic that cannot be decided by value, and does not address the case where the fine slice imposes architectural debt.

Finally, an agent cannot deduce from these pages an automatic formatting rule: Cohn offers the Connextra template as an experiment ("You may want to experiment", p. 81), not as a standard. Presenting that template as mandatory would be an addition, not a reading.

One last limit, which applies to the whole digest: the examples all come from a job listing site, a domain where roles are clear and goals stable. Nothing in the chapter indicates that the grid transposes without loss to domains where the user is an organization, another system, or a purely regulatory role.
