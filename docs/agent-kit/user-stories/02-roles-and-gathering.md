# User roles and gathering — chapters 3-4

These two chapters deal with what precedes writing a story: **who are we talking about** (ch. 3) and **how do we find them** (ch. 4). Cohn defends two simple theses here. First, writing all stories from the perspective of "a user" is a simplification that loses stories. Second, requirements are not "somewhere" waiting to be picked up: they are trawled, and the quality of the catch depends on the technique and skill of the fisher.

Chapter 3 is methodical and tooled: four steps, two optional techniques, one special case. Chapter 4 is more argumentative: it starts by correcting vocabulary, then reviews four techniques with, for each, what it misses.

## Chapter 3 — Modeling roles, not people

### The starting point: the single-user fiction

Cohn opens with a fictional project, **BigMoneyJobs**, a job listing and search site. The demonstration is concrete: who is "the user"?

- **Ashish**, an employed accountant, glances at it once a month "just to keep his options open" (p. 32);
- **Laura**, a recent graduate, is looking for her first job;
- **Allan**, a waiter, wants to be notified of any listing in Maui to go windsurfing;
- **Scott**, who dislikes his job but has decided it is time to change;
- **Kindra**, laid off six months ago, ready to take anything in the Northeast;
- on the employer side: **Mario** (HR, posts listings), **Delaney** (HR, reads resumes), **Savannah** (independent recruiter, looking for both listings and candidates).

The consequence is stated bluntly: "Clearly we cannot write stories from a single perspective and have those stories reflect the experiences, backgrounds and goals of each of these users" (p. 32). Ashish checks once a month; Kindra spends hours on it every day; Mario and Delaney, in a large company, may stay on it four hours a day.

Note that the argument is not only demographic. Frequencies, goals and effort thresholds differ, and it is precisely those differences that produce stories (Allan's notification filter, for example, exists only if someone thought of him).

### The operational definition

> "A user role is a collection of defining attributes that characterize a population of users and their intended interactions with the system." (p. 32)

Three things to retain from this definition:

1. a role is an **aggregate** — you do not model individuals, you group populations;
2. it is defined by **attributes**, not by a name;
3. it includes the **intended interactions** with the system, not just the sociological profile.

Table 3.1 in the book (p. 32) gives a possible list:

| Role | Who |
|---|---|
| Job Seeker | Scott |
| First Timer | Laura |
| Layoff Victim | Kindra |
| Geographic Searcher | Allan |
| Monitor | Ashish |
| Job Poster | Mario, Savannah |
| Resume Reader | Delaney, Savannah |

Cohn immediately specifies that this is **one** list among others: one could have kept Part-Timer, Full-Timer, Contractor. And that roles overlap: the five job-seeker roles all use search, at different frequencies and in different ways; Job Poster and Resume Reader pursue the same goal, finding good candidates.

### The four steps

Cohn lists (p. 33) then details:

1. brainstorm an initial set of roles;
2. organize that set;
3. consolidate the roles;
4. refine the roles.

#### 1. Initial brainstorming

The physical mechanics count in the result. The *customer* and as many developers as possible meet in a room with a large table or a wall; stacks of index cards are in the center. Each person takes a stack and writes **role names**, then places or pins the card.

Three rules of conduct:

- when a card is placed, the author **says the role name and nothing more**;
- no round-robin: everyone writes when the idea comes to them;
- **no discussion, no evaluation** — it is brainstorming.

The session stops when progress stalls. Cohn adds: "Rarely does this need to last longer than fifteen minutes" (p. 33). Even if final storage is electronic, you start on cards.

Two sidebars set modeling limits:

- **"A User Role Is One User"** (p. 34). You must resist "A company can post a job opening": a company does not use the software. Better a role representing an individual.
- **"System Roles"** (p. 35). Stay on human roles as much as possible. An occasional non-human role is tolerated if it helps thinking, but the goal is to think about the users "that we absolutely, positively must satisfy", that is, those who can make or break the project's success. Other systems are rarely purchasers, hence rarely decisive.

#### 2. Spatial organization

Cards are moved so that **their position expresses the relationship**: partial overlap = partial overlapping; total overlap = stacked cards. Figure 3.1 (described p. 34, [graphical content not included in the supplied text]) shows College Grad and First Timer strongly stacked, Monitor barely overlapping, and on the right Job Poster / Recruiter / Resume Reader, with Recruiter overlapping both, plus an Administrator internal to BigMoneyJobs.

#### 3. Consolidation

You start with total overlaps: the authors explain what they meant, the group decides whether the roles are equivalent, then either you merge (sometimes keeping one of the two names) or you tear up a card.

In the example: College Grad is torn up in favor of First Timer, because the stories would likely be identical. On the other hand First Timer, Layoff Victim, Geographic Searcher and Job Seeker are **kept despite strong overlap**, because each represents an important constituency with subtly different goals. Job Poster and Resume Reader are merged into Recruiter, then split into **Internal Recruiter** and **External Recruiter**, specialized versions of the generic role.

Often forgotten point: you also tear up roles **not important** to success. Monitor, who might not change jobs for three years, is set aside: "BigMoneyJobs can probably do quite well without paying attention to that user role" (p. 36). Role modeling is a filter, not an inventory.

Figure 3.2 (p. 36) then reorganizes the cards: generic role on top, specialized versions below — Job Seeker and Recruiter at the top, Internal/External Recruiter at the bottom.

#### 4. Refinement by attributes

> "A role attribute is a fact or bit of useful information about the users who fulfill the role." (p. 36)

Standard attributes proposed (p. 37):

- frequency of software use;
- level of domain expertise;
- general computer comfort;
- mastery of the software being developed;
- general goal of use (convenience, rich experience, etc.).

Cohn invites adding product-specific ones: for BigMoneyJobs, looking for part-time or full-time work. Attributes are written **on the card**, and cards end up displayed in a shared space as a reminder. Figure 3.3 (p. 37) gives the example of Internal Recruiter: not very comfortable with computers but comfortable with the Web, infrequent but intense use, reads competitors' listings to write their own, and above all: what she learns must be **easily found again months later**.

This example is the most useful in the chapter because it turns an attribute into a verifiable design constraint. "Infrequent but intense" and "must remember six months later" are not adjectives, they are requirements on the stories to write.

### Two complementary techniques, explicitly optional

Cohn is clear on the cost: at this stage the team has spent "an hour — almost certainly no more than that" and has probably thought more about its users than "99% of all software teams" (p. 37). The default recommendation is therefore: **stop there**. The two following techniques are worth it only if a "direct, tangible" benefit is anticipated (p. 37).

#### Personas

> "A persona is an imaginary representation of a user role." (p. 38)

It is not just an added first name: the description must be enough that "everyone on the team feels like they know the persona". Mario's example (p. 38) occupies a whole paragraph: employer, seniority, flexible hours, computer comfort, family situation, company growth and hence constant search for engineers.

Two prerequisites:

- **a photo**, because "nothing speaks as loudly as a picture" (p. 38);
- **sufficient market/demographic research** for personas to really represent the target audience — an explicit warning (p. 38).

You do not write a persona for every role: one or two, on the primary roles, those whose satisfaction is vital.

The contribution is grammatical and perceptual. You move from "A user can restrict job searches to specific geographic regions" to "A Geographic Searcher can restrict his job searches to a specific geographic region" (p. 38-39). Cohn specifies the scope: writing with a role does not mean the other roles cannot do the action; it means there is a benefit to thinking about that role during discussion and coding.

#### Extreme characters

Technique borrowed from Djajadiningrat et al. (2000), on a PDA example: instead of designing for the typical suited consultant driving a BMW, design for exaggerated personalities — "a drug dealer, the Pope, and a twenty-year-old woman who is juggling multiple boyfriends" (p. 39).

The reasoning: these cases produce stories that would have been missed (the dealer and the young woman want several separate calendars, in case the PDA is seen; the Pope wants a larger font). But Cohn immediately concedes: "it is hard to know whether those stories will be ones that should be included in the product" (p. 39). Verdict: low investment, tolerated experimentation, unproven benefit — "a few minutes of fun" that can yield "an insight or two".

### What if the users are in the building?

Short answer: modeling remains useful. Working with real users greatly improves the chances of delivering the expected software, but **does not guarantee** that you have the right users or the right combination of users (p. 39). Hence the recommendation to do "some simple role modeling" even with available internal users (p. 40).

It is an important argument against a frequent shortcut: physical proximity does not replace making roles explicit, it only reduces the cost of accessing information.

### Assigned responsibilities

The book ends each chapter with a division of responsibilities (p. 40-41). For roles:

- **developers**: take part in identifying roles and personas, understand how they differ, think during development about how each role would prefer the software to behave, and ensure the exercise **does not exceed its status as a tool**;
- **customer**: sweep broadly across the space of possible users, participate, prevent the software from unduly focusing on a subset, guarantee that **each story is associated with at least one role or persona**, and hold the same tool-status limit.

The last responsibility is the most operational: it makes the role a mandatory field of the story, not a separate document.

## Chapter 4 — Gathering stories

### Vocabulary first: neither elicitation nor capture

The section title is a pun: "Elicitation and Capture Should Be Illicit" (p. 43). Cohn targets manuals that speak of *elicitation* (Kovitz 1999; Lauesen 2002; Wiegers 1999) and *capture* (Jacobson, Booch and Rumbaugh 1999).

The reproach is twofold:

- these terms assume requirements **already exist** somewhere and that it is enough for us to have them explained;
- they assume users **already know** all requirements.

> "Requirements are not out there in the project space waiting to be captured." (p. 43)

Cohn then takes up the term **trawling** proposed by Robertson and Robertson (1999). The metaphor works on four levels (p. 43-44):

1. **variable mesh**: a first pass with a coarse mesh catches the big requirements, then a finer net for medium ones, leaving small ones for later. "Size" can be understood in business value, essentiality, etc.;
2. **maturation and death**: a requirement, like a fish, grows then dies. What did not matter today can become critical over iterations, and vice versa;
3. **bycatch**: you never catch everything, and you also bring back "flotsam and jetsam" that bloats requirements;
4. **skill**: the experienced trawler knows where to look; the inexperienced one wastes time in the wrong places with the wrong techniques.

The chapter is therefore explicitly a chapter of **techniques**, not guarantees.

### "A Little Is Enough, or Is It?"

The section (p. 44) opposes prescriptive and agile processes. The former are characterized by "their heavy emphasis on getting all the requirements right and written early". The latter recognize that no net is fine enough to catch everything in one pass, and that there is a **time dimension**: the relevance of a story depends on elapsed time and stories already delivered.

But Cohn refuses to draw from this an abandonment of initial effort. You must write what you can see, even at a high level, because stories support **variable levels of detail** well. "A user can search for jobs" can be a simple placeholder.

The scope rule is precise:

> "look into the future for approximately one release (perhaps three to six months) and then write user stories that decrease in detail as the time horizon increases" (p. 44)

And the example of restraint that goes with it: if the customer says they "probably want reports in this release", you write "A user can run reports" and **stop there** — without deciding whether reports are configurable, in HTML, or savable (p. 45).

Two justifications for this initial effort, which are not quality justifications but **steering** justifications:

- give an idea of the application's size;
- make it possible to estimate cost and benefits before obtaining funding and authorization to start.

This is therefore not a recommendation to spend three months writing stories, but to make the project fundable and steerable.

### Four techniques, and what each misses

Cohn sets the selection criterion: techniques must be usable **iteratively**, hence lightweight and unobtrusive, since they will be used continuously (p. 45). He lists four — interviews, questionnaires, observation, story-writing workshops — and notes that they belong to the traditional business analyst's toolbox, which a project should benefit from if it has one.

#### User interviews

This is "the default approach many teams take" (p. 45). Two conditions for success:

- **choose interviewees well**: real users when possible (Cohn refers to ch. 5 on proxies), and users covering **different roles**;
- **do not ask "So, what do you need?"**.

The reason is a limit of lucidity: "Most users are not very adept at understanding, and especially at expressing, their true needs" (p. 46). The anecdote that follows is the chapter's most quoted sentence: "You built exactly what I asked for but it's not what I want." (p. 46)

The telephone survey software case (p. 46) goes further: users arrive with a complicated textual mini-language to formulate questions. A developer shows them that surveys can be designed visually, by drag-and-drop icons. They tear up their mini-language. The lesson: "Just because these users had the problem does not mean they were uniquely qualified to propose its solution." (p. 46)

It is an important correction to a naive reading of "involve users": the user is the source of the problem and of judgment, not necessarily of the solution.

##### Open questions and questions without context

The technical heart of the chapter. Cohn recounts a browser vs. native client debate, and the marketing survey that asked: "Would you like our new application in a browser?" (p. 46). He compares the question to a waiter asking whether you want your meal free: the answer is obvious and carries no information.

Two flaws:

- **closed** — yes/no, no room for anything else;
- **context-free** — it assumes known trade-offs (performance, experience, interactivity).

The improved version remains closed: "Would you like our new application in a browser rather than as a native Windows application even if it means reduced performance, a poorer overall user experience, and less interactivity?" (p. 47). Better, but still binary.

The right form is open: "What would you be willing to give up in order to have our next generation product run within a browser?" — the direction the answer takes, and the one it does not take, is more informative.

On context, the rule is that a **question without context** implies neither answer nor preference. Counter-examples given:

- "You wouldn't be willing to trade performance and a rich user experience just for having the software in a browser, would you?" — the answer is dictated;
- "How fast do searches need to be?" — presupposes that there is a performance requirement on search. Better: "What kind of performance is required?" or "Is performance more important in some parts of the application?" (p. 47).

Cohn accepts the sequence: you eventually ask very precise questions, but **starting** with questions without context opens a wider range of answers and brings out stories otherwise invisible.

#### Questionnaires

Clear position, in two parts.

What they work for (p. 47):

- gathering information **about existing stories**;
- prioritizing, when the user population is large;
- getting answers to precise questions from many users.

What they do not work for: as the primary trawling technique. "Questionnaires are usually inappropriate as a primary technique of trawling for new stories" (p. 47). Two structural causes:

- **no follow-up**: you cannot ask the next question;
- **no branching**: impossible to follow a user down an interesting lead that appears along the way.

The bad questionnaire example is instructive: "What new features would you like to see?" (p. 48). With a closed list, you miss the five critical features nobody thought of; in free text, you cannot tabulate. Cohn adds the latency constraint: one-way communication and inherent delay, hence usable only if you can wait one or more iterations.

#### Observation

This is the technique Cohn values most personally: "Every time I have had the chance to observe someone using my software, I have left flush with ideas" (p. 48). But he immediately notes its rarity: opportunities are rare outside development for internal customers, and too many commercial products assume you can guess what users want. The link with frequent releases is explicit: releasing early and often gives you opportunities to observe.

The call-center nurses case (p. 48-49) is the chapter's best demonstration. The nurses ask for a large text field to document the call at the end. The field is delivered. Then each developer spends a day observing, and discovers that the field is used to enter information the system could trace. The real need: the system recording the decisions made during the call. The field is replaced by a feature that logs searches and selected recommendations.

> "The real need—tracking all instructions given to a caller—had been obscured by the nurses' description of the need and only came out during observation." (p. 49)

The wording is worth retaining: it is not the user who lies, it is **their description** that acts as a screen. Observation does not replace speech, it corrects it.

#### Story-writing workshops

Definition (p. 49): a meeting bringing together developers, users, the *product customer* and anyone else able to contribute by writing stories. As many as possible are written, **without priorities** — the customer will prioritize later.

Cohn is affirmative: "a story-writing workshop is the most effective way to quickly trawl for stories" (p. 49). Minimum recommendation: one workshop before each planned release; additional workshops along the way are possible but generally unnecessary.

The mechanics are those of a **low-fidelity prototype**, on paper, cards or whiteboard, mapping high-level interactions. The prototype is built iteratively while participants brainstorm what a user would want to do at the different points of the journey.

The distinction from classic prototyping is explicit: "The idea is not to identify actual screens and fields, as in traditional prototyping or Joint Application Design (JAD) sessions. Rather, the conceptual workflows are identified." (p. 49)

Concretely (p. 49-50):

- each box = a component, underlined title, short list of what it does or contains;
- arrows = links between components;
- for a website, a component is a new page **or** a zone of the current page — the distinction does not have to be settled now;
- you start from an empty box announced as the main screen, and ask what the role or persona can do from there;
- for each action: an arrow, a new box, a title, and **a written story**.

The stories produced by figure 4.1 (p. 50) are given as examples: post a resume, publish listings, view received resumes, search for a job, see matching results, see a listing's details. None requires knowing how the screens will be drawn.

Two facilitation tips:

- **depth-first traversal**: detail the first component, move to a connected component, continue, rather than describing all branches of the first node. Breadth-first traversal "can be somewhat disorienting" (p. 51);
- **throw the prototype away**: sidebar "Throw It Away" (p. 51). Keep it a few days if the workshop seems unfinished, then get rid of it — it is not a durable artifact, and keeping it creates confusion.

Questions to ask while traversing the prototype (p. 51):

- what will the user want to do next?
- what errors can they make here?
- what could confuse them to that point?
- what additional information might they need?

And the instruction to ask them **per role or persona**, because answers change depending on the role considered.

Three facilitation practices complete the setup:

- **a parking lot**: off-topic questions (does the system also handle contractors?) are visibly noted and taken up later, not handled on the spot;
- **quantity before quality**: you write on cards even if final storage is electronic; a bad story can inspire a good story, and a redundant story is torn up;
- **watch the silent ones**: some participants do not dare speak in front of peers or superiors; talk to them at the break, and the fact that ideas are not judged frees them (p. 52).

The final limit is repeated: "This is not the time to design screens or solve problems." (p. 52)

### Chapter 4 synthesis

The points Cohn himself retains (p. 52-53):

- the idea of eliciting and capturing is false, and carries two twin errors: users would already know the requirements, and those could be put in a cage without changing;
- trawling is a better metaphor: different sizes, evolution over time, required skill;
- you must look up to the end of the target release and write what you can easily see;
- four techniques, and a **mix** rather than dependence on a single one;
- the best answers come from open questions without context: "Tell me about how you'd like to search for a job" rather than "Will you search for a job by title?".

### What each technique lets slip

| Technique | Brings | Misses |
|---|---|---|
| Interview | narrative, follow-up, differentiated roles | what the user does not know how to express; what they never thought to say; their proposed solution may be bad |
| Questionnaire | volume, prioritization, closed questions on existing features | follow-up, branching, discovery; latency of one or more iterations |
| Observation | the real need behind the description; workarounds | rare outside internal customers; does not say what is missing beyond observed use |
| Workshop | fast volume, complete workflow, group effect | depth; prioritization (deliberately absent); the silent ones if facilitation is poor |

This table is not in the book in this form: it aggregates the reservations Cohn expresses section by section.

### Chapter 4 responsibilities

For developers (p. 53): understand and practice **several** techniques, and know how to ask open questions without context.

For the customer (p. 53): the same two points, plus

- write as many stories as possible, as early as possible;
- know their communication options with users, as main representative;
- organize one or more workshops if they want help;
- ensure that **all roles are represented** during trawling.

The loop with chapter 3 closes here: the identified roles become the completeness criterion for gathering.

## What the book asserts without proving

- **"99% of all software teams"** (p. 37): rhetorical figure, no source, no measurement. Likewise "Most teams should, in fact, stop at this point" — advice, not a result.
- **Brainstorming duration**: "Rarely does this need to last longer than fifteen minutes" (p. 33). Cohn speaks from personal experience, without protocol or sample.
- **The workshop's superior effectiveness**: "the most effective way to quickly trawl for stories" (p. 49) is an author's opinion ("In my opinion"), not a controlled comparison with interviews or observation.
- **Mixing techniques**: "The best results are achieved by using a combination of methods" (p. 53) is consistent with the rest of the book but supported by no data.
- **Personas**: the requirement for sufficient market research is stated (p. 38), but no sufficiency criterion is given, and no case where a persona changed a project's outcome is presented.
- **Extreme characters**: Cohn himself acknowledges the uncertainty — it is unknown whether the stories produced should be retained (p. 39). The technique is proposed without validation.
- **Observation**: the argument rests on a personal conviction ("Every time… I have left flush with ideas") and a single anecdote, call-center nurses. No measurement of gain.
- **Questionnaires**: the claim that they are "usually inappropriate" as a primary technique (p. 47) follows from reasoning about the absence of follow-up, not experimentation.
- **"A Little Is Enough"**: the question in the title is never settled by a criterion. The practical answer — one release, three to six months, decreasing detail — is a planning convention, not a validated rule.
- **Users on site**: the claim that there is "no guarantee" of having the right users (p. 39) is logically true, but no method is proposed to measure that coverage.
- **The customer's responsibility** to guarantee that "each story can be associated with at least one user role or persona" (p. 41) is stated as a rule; the book does not say what to do with a cross-cutting story (administrator, batch, integration) that does not attach cleanly to any role.

## What an agent can conclude, and what it cannot

**What it can do, backed by the text:**

1. **Detect single-user bias** in a backlog: if all stories start with "the user can…", flag the simplification and propose a role session (p. 31-32).
2. **Facilitate the four steps**: card brainstorming, spatial organization by overlap, consolidation with removal of non-decisive roles, refinement by attributes (p. 33-37). Standard attributes can be used as a grid.
3. **Apply the "one role = one person" rule** and refuse "company" or "department" roles (p. 34).
4. **Formulate open questions without context**: this is the most directly operational part, with verifiable criteria — no yes/no, no presupposition, room for the implicit (p. 46-47).
5. **Choose a technique according to what it misses**: questionnaire to prioritize the existing, interview to discover, observation to correct a description, workshop to produce in volume (p. 45-52).
6. **Facilitate a workshop** with low-fidelity prototype, depth-first traversal, parking lot, quantity before quality, and discarded prototype (p. 49-52).
7. **Distinguish the problem from its proposed solution**: a user request is not a design, and the team's role is to go back up to the need (p. 46, 48-49).

**What it cannot do, and must say:**

1. **Decide the right number of roles.** The book gives consolidation criteria (overlap, importance to success) but no threshold. An agent can propose a list and make its merges explicit, not claim it is complete.
2. **Guarantee exhaustiveness.** That is the very thesis of chapter 4: you do not capture everything. Any claim of "complete backlog" contradicts the source.
3. **Know whether a persona is justified.** The criterion is "one or two primary roles" and an expected tangible benefit (p. 37-38); the agent cannot assess that benefit on the team's behalf.
4. **Replace access to real users.** Interviews, observation and workshops require real participants. An agent can prepare questions, structure the session, exploit minutes — not simulate the source. Inventing a user verbatim would be exactly the fault the book describes.
5. **Settle "a little is enough".** The depth "one release, three to six months" is a planning convention; the agent can apply it as a default, not present it as a result.
6. **Validate extreme characters.** A technique explicitly uncertain (p. 39): usable as a generator of hypotheses to be settled, never as a source of retained stories.
7. **Attribute a UML role or actor theory to the book.** The chapter deals with roles in Constantine and Lockwood's sense (p. 31, note 1): aggregates of attributes and intended interactions. Confusing this "user role" with a UML actor or with a persona is a misreading — the three notions are not equivalent here.
8. **Claim empirical proof.** None of the chapter's methodological claims is supported by a measurement. An agent can present them as practices recommended by a 2004 author, not as established facts.
