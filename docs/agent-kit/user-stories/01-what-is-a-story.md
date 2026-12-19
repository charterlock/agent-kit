# What a story is — chapters 1-2

**Source**: Mike Cohn, *User Stories Applied for Agile Software Development*, Addison-Wesley, 2004. Chapter 1 "An Overview" (p. 3-16) and chapter 2 "Writing Stories" (p. 17-29). References `(p. N)` denote the **printed** page of the book, derived from the PDF page by `N = PDF − 23`. Coverage of this file: PDF 24-53.

**Nature of the text**: published work, continuous text, no manuscript or reported gap. The only parasitic marks are the digitization watermark, removed here, and end-of-line hyphenations (`ana - lysts`, `under - stand`) which have been rejoined.

---

# Chapter 1 — An Overview

## The starting problem: communicating

Cohn opens with a sentence that governs everything else:

> "Software requirements is a communication problem." (p. 3)

Those who want the software — to use it or to sell it — must talk to those who will build it. The project depends on information held by very different heads: on one side customers, users, sometimes analysts and domain experts, who look at the software from a business or organizational perspective; on the other, the technical team.

The chapter's central argument is one of **domination**: "If either side dominates these communications, the project loses" (p. 3). The two failures are symmetrical and named.

- When the business dominates, it imposes features and dates without worrying whether developers can meet both, or whether they understood what was asked.
- When developers dominate, technical jargon replaces business language, and developers lose the opportunity to learn what is needed by listening.

What is targeted, therefore, is not document clarity but a **way of working where neither side dominates**, and where resource allocation — a question that is "emotionally-fraught and political" (p. 3) — becomes a shared problem.

Cohn then describes two pathologies of resource allocation. If developers alone carry the problem (variant: "I don't care how you do it but do it all by June"), they arbitrate silently: they trade quality for features, implement partially, or make alone decisions that belonged to customers and users. If customers alone carry the problem, there is a long series of meetings at the start of the project where features are progressively removed — and the delivered software contains even less than the already reduced set (p. 3).

## Decision-making spread over time

The observation that authorizes the method: "we cannot perfectly predict a software development project" (p. 3). Three reasons are given, and they are not of the same nature.

1. Users see early versions, get new ideas, change their minds: the need itself moves.
2. Software is intangible, which makes estimation notoriously difficult for most developers.
3. These factors prevent establishing a perfect PERT chart.

The answer is not to predict better, but to **change the shape of the decision**: "Rather than making one all-encompassing set of decisions at the outset of a project, we spread the decision-making across the duration of the project" (p. 4). That requires a process that brings information early and often. User stories are presented as the vehicle of that information — not as a documentation format.

## What Is a User Story?

Definition: a user story describes a feature that will have value for a user **or a purchaser** of a system or software (p. 4). The "or" is not decorative: chapter 2 turns it into a full criterion.

A story is made of **three aspects**:

- a **written description**, used for planning and as a reminder;
- **conversations** about the story, which flesh out its details;
- **tests**, which carry and document the details and make it possible to know when the story is done.

Ron Jeffries named these three aspects **CARD, CONVERSATION, CONFIRMATION** (Jeffries 2001, cited p. 4). Cohn immediately adds the hierarchy: "The Card may be the most visible manifestation of a user story, but it is not the most important" (p. 4). He supports this with a phrase from Rachel Davies (2001): cards "represent customer requirements rather than document them" (p. 4). The card contains the text; details are worked out in conversation and recorded in confirmation.

Running example: the hypothetical site **BigMoneyJobs**, a job listing and search site, used throughout the book for consistency. An initial card story (Story Card 1.1) and a few neighbors (p. 4-5):

- a user can post their resume on the site;
- a user can search for jobs;
- a company can post new job listings;
- a user can limit who sees their resume.

### What is not a story

The counter-example is as instructive as the example. For BigMoneyJobs, these are not good stories:

- "The software will be written in C++";
- "The program will connect to the database through a connection pool" (p. 5).

Reason: the users of this system care neither about the language nor about how the database connection is made. But Cohn immediately adds the nuance that prevents turning this into a mechanical rule: if the application **were** an API, then its user — a programmer — could perfectly well write "the software will be written in C++". The criterion is therefore not "does not talk about technology", it is "**can the user or purchaser value this?**".

And he anticipates the objection of the reader crying "but the connection pool is a requirement for me!": "the key is that stories should be written so that the customer can value them" (p. 5). There are ways to express these needs that remain valuable; chapter 2 will give examples.

## Where Are the Details?

Going from "A user can search for jobs" to code and tests requires details the story does not contain. Cohn lists the questions left open (p. 5): which fields does the search cover (state, city, title, keywords)? must one be a member? can parameters be saved? what is displayed for each listing?

The method's answer is twofold.

**First move: details can become other stories.** "In fact, it is better to have more stories than to have stories that are too large" (p. 5). The example is striking: the entire BigMoneyJobs site would fit, liberally interpreted, into two stories ("A user can search for a job", "A company can post job openings"). That is too big to be useful for anything.

**Size yardstick**: a story must be codeable and testable **between half a day and about two weeks** by one programmer or a pair (p. 6).

A story that is too big is called an **EPIC**. An epic is split into two or more stories. The epic "A user can search for a job" thus becomes (p. 6): search by attributes (location, salary range, title, company name, posting date); display information for each listing found; display the detail of a company that posted a listing.

**Second move, and this is the methodological point**: you do not slice down to the last detail. "A user can view information about each job that is matched by a search" is a reasonable and realistic story; there is no point subdividing it into "view the description", "view the salary range", "view the location". And there is no point inflating it in the manner of a numbered specification:

> 4.6) A user can view information about each job that is matched by a search.
> 4.6.1) A user can view the job description.
> 4.6.2) A user can view a job's salary range.
> 4.6.3) A user can view the location of a job. (p. 6)

The right approach is for the team and the customer to **discuss** these details, at the moment they become important: "have a conversation about the details at the point when the details become important" (p. 6).

A few annotations on the card are legitimate (Story Card 1.2: "Marco says show description, salary, and location"). But the conversation is the essence, not the note. Hence the contractual consequence, stated unambiguously: neither developers nor the customer can, three months later, point at the card and say "But, see I said so right there". "Stories are not contractual obligations" (p. 7). Agreements are documented by the tests that demonstrate the story was correctly developed.

## "How Long Does It Have to Be?"

Cohn offers a personal anecdote here: the student who always asked how long an essay had to be. The question was right, because it revealed the teacher's expectations. For a project, users' expectations are better captured as **acceptance tests** (p. 7).

Concretely, on a paper card: turn the card over and write test reminders on it (Story Card 1.3). On an electronic system, there is usually a place for these reminders.

Examples for the story "view information for a listing": try with an empty description; with a very long description; with a missing salary; with a six-figure salary (p. 7).

Two properties of these test descriptions: they are **short and incomplete**, and they **can be added or removed at any time** (p. 8). The goal is not coverage, it is to convey enough information for developers to know when they are done — exactly what the teacher's required length gave the student.

## The Customer Team

The ideal project would have a single person who prioritizes work, answers questions omnisciently, will use the finished software and writes all the stories. "This is almost always too much to hope for" (p. 8). Hence a **customer team**, defined by its function: it brings together those who guarantee that the software will meet the needs of its intended users. Its possible composition: testers, product manager, real users, interaction designers.

## What Will the Process Be Like?

The contrast is drawn with waterfall: write all requirements, analyze them, design, code, test. In that cycle, customers and users are present at the beginning (to write) and at the end (to accept), and "may almost entirely disappear" in between (p. 8). Cohn settles it: "By now, we've learned that this doesn't work" (p. 8).

In a story-driven project, the first observation is the opposite: customers and users **stay involved throughout the project**. They are neither expected nor allowed to disappear midway (p. 8). This holds whatever the framework: Extreme Programming (XP), the agile version of the Unified Process, Scrum, or a homegrown agile process.

Writing stories begins with a consideration of the **types of users** of the target system. On a travel booking site: frequent travelers, vacation planners, etc. The customer team must include representatives of as many of these types as possible; when that is not feasible, **USER ROLE MODELING** takes over (see chapter 3) (p. 9).

### Why Does the Customer Write the Stories?

Two reasons, and they are of a different nature (p. 9):

1. each story must be written in **business language**, not technical jargon, so the customer team can prioritize it across iterations and releases;
2. the customer team, which carries the product vision, is best placed to describe the product's behavior.

Startup often happens in a **STORY WRITING WORKSHOP**: everyone brainstorms as many stories as possible. Armed with a first set of stories, developers estimate the size of each. Then customer and developers jointly choose an **iteration length, one to four weeks**, which will remain the same throughout the project. At the end of each iteration, developers are responsible for fully usable code for a subset of the application (p. 9).

During the iteration, the customer team remains heavily involved: it talks with developers about current stories, specifies tests, takes part in automating and running them, and ensures the project moves toward the intended product (p. 9).

### Velocity and stacks

Once the iteration length is fixed, developers estimate the amount of work they will get through per iteration: this is **VELOCITY**. The first estimate will be wrong — "there's no way to know velocity in advance" — but it is enough to sketch a **RELEASE PLAN**: what will be done in each iteration, and how many iterations will be needed (p. 9).

The planning mechanics are deliberately physical: **stories are sorted into stacks**, each stack representing an iteration. A stack contains stories whose summed estimates do not exceed estimated velocity. The highest priorities go into the first stack; when it is full, you move to the second, and so on — until you run out of time or until the stacks represent a desirable release (p. 9-10).

Before each iteration, the customer team can adjust the plan along the way. Over iterations, estimated velocity is replaced by actual velocity, which requires adding or removing stories from stacks. Some turn out easier than expected (the team then asks for one more story); others harder (work slips to later iterations, or out of the release) (p. 10).

## Planning Releases and Iterations

Definitions (p. 10), both activities involving customer and developers:

- a **RELEASE** is made of one or more iterations;
- **RELEASE PLANNING** consists in finding a balance between a projected schedule and a desired set of features;
- **ITERATION PLANNING** consists in selecting the stories for the current iteration.

### Prioritizing

The customer team prioritizes considering (p. 10):

- the feature's appeal to a **broad base** of users or customers;
- its appeal to a **small number** of important users or customers;
- **cohesion** with other stories — a "zoom out" story may have no interest alone but become a priority because it completes a "zoom in" story.

Developers often have other priorities. They may propose changing a priority for **technical risk** or complementarity reasons. The customer team listens, then "prioritizes stories in the manner that maximizes the value delivered to the organization" (p. 10). The decision remains with the customer; technical advice is an input, not a vote.

### Cost, without which priority does not exist

Cohn illustrates with a vacation anecdote: his top destination was Tahiti, until he considered the cost — after which other destinations moved up (p. 10-11). The cost of a story is **the estimate given by developers**. That estimate is expressed in **STORY POINTS**, which indicate size and complexity **relative** to other stories: a four-point story is supposed to take twice as long as a two-point story (p. 11). It is a relative scale, not a duration.

### Building the plan

The release plan is obtained by assigning stories to iterations. Developers announce their expected velocity (number of points per iteration); the customer distributes stories taking care never to exceed that velocity (p. 11).

Cohn walks through a numerical example (Tables 1.1 to 1.3, p. 11-12) with a velocity of thirteen points. Three lessons are worth retaining more than the numbers:

1. **Iterations can be under-filled.** With stories of 3, 5, 5, 3, 1, 8, 5, 5, 5 and 2 points, the second and third iterations fall to twelve points. That is not a problem: "estimation is rarely precise enough for this difference to matter", and if developers go faster, they will ask for one or two small stories more (p. 11-12).
2. **A big story can be temporarily skipped.** In the example, the customer chooses a 2-point story rather than a higher-priority 5-point story, because the latter does not fit in the iteration (p. 12).
3. **Better: slice the big story.** If the 5-point story splits into a 3-point story (the most important parts) and a 2-point story, the important part enters the iteration and the second slips (p. 12). Slicing is a planning tool, not only a writing tool.

## What Are Acceptance Tests?

> "Acceptance testing is the process of verifying that stories were developed such that each works exactly the way the customer team expected it to work." (p. 12)

The trigger is simultaneous: the iteration starts, developers code, the customer team **specifies tests**. Depending on its members' technical skill, this ranges from writing on the back of the card to entering them in an automation tool. A dedicated, skilled tester should be part of the customer team for the most technical tasks (p. 12).

Tests must be written **as early as possible in the iteration**, or even just before if you accept a little guessing about what is coming. Reason: more of the customer's assumptions and expectations are communicated earlier to developers (p. 12-13).

The example is credit card payment. Story: "A user can pay for the items in her shopping cart with a credit card." On the back of the card (p. 13):

- test Visa, MasterCard and American Express (success);
- test Diner's Club (failure);
- test a Visa debit card (success);
- test good, bad and missing check digits;
- test expired cards;
- test different amounts, including one above the card's limit.

These tests **capture a decision** (three cards accepted, the others refused). And they produce an effect Cohn highlights: they remind the programmer of cases they would have forgotten — here, expired cards. Writing the test before coding saves time (p. 13).

## Why Change?

The question is put bluntly: why cards and conversations rather than requirements documents or use cases? The reasons advanced (p. 13-14), developed in chapter 13:

- stories favor **verbal** communication rather than written;
- they are understandable by both the customer and developers;
- they have **the right size for planning**;
- they work for iterative development;
- they encourage **deferring detail** until the moment when the real need is best understood.

The shift in emphasis ("shift emphasis toward talking and away from writing", p. 14) has a precise consequence: important decisions are no longer captured in documents nobody will read; they are captured in automated acceptance tests run frequently.

The documentation ambiguity example is chosen to be indisputable:

> The system must store an address and business phone number or mobile phone number. (p. 14)

Two possible readings: (address **and** business phone) **or** mobile; or address **and** (business **or** mobile). The document does not settle it. A conversation does.

Three other arguments, which are design criteria rather than slogans:

- **No jargon**: because the customer team writes, the story is readable on both sides (p. 14).
- **Discrete feature**: each story represents "something a user would be likely to do in a single setting", which makes it suitable for planning. It is much easier to assess the effect of moving a story between releases than the effect of omitting a few sentences in "The system shall…" (p. 14).
- **Iterating on the stories themselves**: an iterative process progresses through successive refinements. Stories lend themselves to this because they can be refined: for a feature wanted later, you first write an epic; when the time comes, you "tear up" the epic and replace it with smaller, more manageable stories (p. 14).

It is this ability to iterate on **the set of stories** that authorizes deferring detail. An epic serves as a placeholder: nothing forces you to write the stories for part of the system before getting near it. Deferral avoids spending time thinking about a feature until you are sure it is needed. Chapter conclusion: stories discourage us from claiming to know and write everything in advance; they install a process where the software is refined through discussions between the customer team and developers (p. 14).

## Chapter 1 summary (p. 15)

The points Cohn himself retains:

- a card contains a **short** feature description valuable to the user or customer;
- the card is the visible part, but the essence is the **conversation**;
- the customer team brings together those who guarantee fit to needs;
- it is the customer team that writes the cards, because it is best placed to express features, work out details afterward, and prioritize;
- prioritization is based on **value to the organization**;
- releases and iterations are planned by placing stories into iterations;
- velocity is the amount of work completed per iteration;
- the sum of a iteration's estimates cannot exceed planned velocity;
- a story that does not fit can be sliced;
- acceptance tests validate that the story was developed with the feature the customer team had in mind.

End-of-chapter questions (p. 15-16) serve as a comprehension test: the three parts of a story, the composition of the customer team, sorting ten statements into good and bad stories, the trial of conversations versus documents. The sorting is the most useful exercise: it contains traps — "The user can run the system on Windows XP and Linux", "All graphing and charting will be done using a third-party library", "The user can undo up to fifty commands", "The software will be released by June 30".

---

# Chapter 2 — Writing Stories

The chapter replaces the overview with six attributes. "A good story is" (p. 17):

- **I**ndependent
- **N**egotiable
- **V**aluable to users or customers
- **E**stimatable
- **S**mall
- **T**estable

The acronym **INVEST** is from Bill Wake, author of *Extreme Programming Explored* and *Refactoring Workbook* (Wake 2003a, cited p. 17). The book writes "Estimatable" — a nonstandard form, kept here because it provides the E.

## Independent

The principle: avoid introducing dependencies between stories as much as possible (p. 17). Two practical consequences are named: dependencies create **prioritization** problems (the customer chooses as high priority a story that depends on a low-priority story) and **estimation** problems.

The example is payment on BigMoneyJobs. Three naturally written stories:

1. a company can pay for a listing with a Visa card;
2. … with a MasterCard;
3. … with an American Express.

Developers estimate three days for the **first** card type, whichever it is, then one day for each of the other two. With such dependent stories, "you don't know what estimate to give each story — which story should be given the three day estimate?" (p. 18). The estimate depends on execution order, and order is precisely what prioritization is supposed to decide.

Two outcomes are proposed (p. 18):

- **merge** the dependent stories into one larger but independent story;
- **find another way to slice**.

Merging gives here "A company can pay for a job posting with a credit card", which works because the whole costs only five days. If the total were much longer, the slicing dimension would have to change:

1. a customer can pay with **one** card type;
2. a customer can pay with **two** additional types.

Third recourse, presented as the simplest when the first two fail: **two estimates on the card** — one if the story is done before the other, a lower one if it is done after (p. 18). It is a useful admission: independence is an ideal, not an entry condition.

## Negotiable

> "Stories are negotiable. They are not written contracts or requirements that the software must implement." (p. 18)

A card is a short description whose details are negotiated in conversation between customer and team. Because it is a conversation reminder and not a complete requirement, it does not have to contain all relevant details. But if important details are **already known** at writing time, they must appear as annotations. "The challenge comes in learning to include just enough detail" (p. 18).

The book contrasts two cards for the same payment story.

**Story Card 2.1 — the right calibration.** The story, plus two notes: accept Visa, MasterCard and American Express; consider Discover. This works because the developer working on the code is reminded that a decision was made on the three main cards, and can ask the customer whether Discover was settled. Notes make it possible to **pick the conversation up where it stopped** — ideally, whether or not it is with the same people (p. 18-19). This is the rule to remember for dosing detail: the card must be enough to reopen the discussion, not to close it.

**Story Card 2.2 — the overflow.** Same story, overloaded with notes: check digit required above $100, deduction of card type from the first two digits, storage of the number for future use, collection of expiration month and year. Two distinct flaws are pointed out (p. 19): the level of detail is excessive ("Collect the expiration month and date of the card"), and the card **mixes** what should be a separate story ("The system can store a card number for future use").

Why is this harmful? Because most readers "will mistakenly associate the extra detail with extra precision". Yet in many cases, specifying too early **creates additional work**. Conversely, two developers discussing and estimating a deliberately abstract story cannot forget that their discussion is abstract: too many details are missing to believe the estimate is exact. With a card like 2.2, the discussion will "feel concrete and real", and people come to believe the card contains everything and there is no longer a need to talk to the customer (p. 20). Excessive detail does not produce precision: it produces false confidence.

Hence the breakdown Cohn proposes for the card (p. 20):

- one or two sentences that serve as a **reminder** to hold the conversation;
- **notes on questions to resolve** during the conversation.

And the decisive shift: "Details that have already been determined through conversations become tests" (p. 20). Cards 2.3 and 2.4 show the migration: on the front, the story and open questions ("will Discover be accepted?", interface note: no "card type" field, it is deduced from the first two digits); on the back, the list of tests (Visa/MasterCard/Amex pass, Diner's Club fails, good/bad/missing check digits, expired cards, amount above or below $100). The front carries **doubt**, the back carries what is **known** (p. 20).

## Valuable to Purchasers or Users

The temptation to discard is explicitly stated: saying "every story must be valued by users" would be false. Many projects include stories that users do not value. Hence the distinction, which structures the entire section, between **user** (the one who uses the software) and **purchaser** (the one who buys it) (p. 20).

Example: software deployed on 5,000 workstations in a company. The purchaser cares that the 5,000 machines share the same configuration; hence a story "All configuration information is read from a central location". "Users don't care where configuration information is stored but purchasers might" (p. 21). Same logic for documentation compliant with an ISO 9001 audit, or development compliant with CMM level 3 (p. 21).

What must be avoided, however, is narrower: stories **valued only by developers**. The two examples given (p. 21):

- "All connections to the database are through a connection pool";
- "All error handling and logging is done through a set of common classes".

Cohn concedes that the ideas behind these stories are often good. The problem is their **formulation**: they are centered on technology and on the benefit to programmers, so the customer cannot prioritize them intelligently. They must be rewritten to make the benefit visible (p. 21):

- "Up to fifty users should be able to use the application with a five-user database license";
- "All errors are presented to the user and logged in a consistent manner".

The principle generalizes: just as **interface** assumptions are kept out of stories, **technology** assumptions are kept out of stories — the rewrites above precisely removed the implicit connection pool and the error class factory (p. 22).

The surest way to obtain this value is for **the customer to write the stories**. Cohn notes frequent initial resistance, and gives its cause: developers have taught customers to treat everything they write as enforceable later ("Well, the requirements document didn't say that…"). Most start writing on their own once the principle is acquired that the card is a conversation reminder, not a formal commitment nor a definitive description (p. 22).

## Estimatable

Developers must be able to estimate — or at least guess — the size of a story or the time needed to turn it into working code (p. 22). Three frequent causes of non-estimatability, handled in order:

**1. Lack of domain knowledge.** If developers do not understand the story as written, they must talk to the customer who wrote it. They do not need to understand every detail, but they need a general understanding (p. 22).

The book's sidebar gives the example of a long-term care site for chronic illnesses. The customer, a highly qualified nurse, writes: "New users are given a diabetic screening." Developers do not know what that covers — it can range from a simple web questionnaire to sending a home screening kit, as was done for the product for asthma patients. The conversation reveals she was thinking of a web form with a handful of questions (p. 23).

**2. Lack of technical knowledge.** Lived example: a Java team must provide a CORBA interface, nobody has ever done it, no estimate is possible. The solution is the **SPIKE** in the Extreme Programming sense: a brief experiment to learn about an area of the application, just enough to be able to estimate. The spike always receives a defined maximum duration — a **TIMEBOX** — which makes the spike itself estimatable. "In this way an unestimatable story turns into two stories: a quick spike to gather information and then a story to do the real work" (p. 22-23).

**3. Story too big.** "A Job Seeker can find a job" is too big for BigMoneyJobs; it must be broken into constituent stories (p. 23).

Important nuance: even when too big to be estimated reliably, epics are sometimes useful **as placeholders**, so as not to forget major parts of the system to discuss. If you consciously choose to temporarily skim over large areas, you write one or two epics covering them, and give them "a large, pulled-from-thin-air estimate" — an estimate pulled out of thin air, acknowledged as such (p. 23).

## Small

The image is Goldilocks: too big, too small, or just right. "Story size does matter because if stories are too large or too small you cannot use them in planning" (p. 23).

Epics are hard to handle because they often contain several stories. In a travel booking system, "A user can plan a vacation" is an epic: booking a trip is a major feature, but it involves many tasks. The epic must be sliced. And above all: "The ultimate determination of whether a story is appropriately sized is based on the team, its capabilities, and the technologies in use" (p. 23). There is therefore no absolute size — the half-day-to-two-weeks yardstick is an order of magnitude, not a standard.

### Splitting Stories

Epics fall into two categories (p. 24): the **COMPOUND STORY** and the **COMPLEX STORY**.

**The compound story** is an epic made of several shorter stories. Example: "A user can post her resume" is fine for initial planning, but the conversation reveals it means: a resume can contain education, previous jobs, salary history, publications, presentations, community service and objective; users can mark a resume inactive; have several; edit them; delete them (p. 24).

Each of these points can become a story, but the opposite excess lurks: a series of overly small stories, for example (p. 24):

- a job seeker can enter a date for each community service entry;
- … can edit that date;
- … can enter a date range for each previous job;
- … can edit that range.

The proposed grouping is healthier: create a resume (with all its components), edit a resume, delete a resume, have several resumes, activate/deactivate a resume (p. 24-25).

Cohn stresses that there are **normally several ways** to break down a compound story, and shows two of them, which is the methodological point:

- **by operation** — create / edit / delete. This is the most common slicing, and it works if the create story stays small enough to be left whole (p. 25).
- **by data boundary** — each resume component being added and edited individually: education, employment history, salary history, publications, presentations, community service, objective (p. 25).

The choice between the two depends on the resulting size, not on an abstract preference.

**The complex story** is an intrinsically large story that does not break easily into constituent stories. The remedy depends on the cause: if the complexity comes from **uncertainty**, split into an investigation story and an implementation story. Example: "A company can pay for a job posting with a credit card", when no developer has ever done card processing. Slicing (p. 25):

- investigate credit card processing on the web;
- a user can pay by card.

The first sends one or more developers on a spike. "When complex stories are split in this way, always define a timebox around the investigative story, or spike" (p. 25) — even if the story cannot be estimated with reasonable precision, you can always bound the maximum time spent learning.

Second case of complex story: new or extended algorithms. A team at a biotechnology company had to add unprecedented extensions to a standard statistical approach, **expectation maximization**. The story was rewritten as two: research and determine the feasibility of the extension; then add the feature to the product. Cohn notes the asymmetry: in this kind of case, "it is difficult to estimate how long the research story will take" (p. 26).

A sidebar adds a sequencing tip: put the investigation story in one iteration and the others in one or more following iterations. Normally, only the investigation is estimatable; putting it in the same iteration as non-estimatable stories abnormally increases uncertainty about what will be accomplished (p. 26).

The **key benefit** of this separation is political, not technical: it lets the customer prioritize research **separately** from the feature. With a single complex story and its estimate, the customer may believe the feature will be delivered in that timeframe. With two stories, they must choose between an investigation story that brings no feature this iteration, and another story that does (p. 26). Slicing makes the trade-off visible.

### Combining Stories

Symmetrically, some stories are too small. The symptom is given from the developer's point of view: "a story that the developer says she doesn't want to write down or estimate because doing that may take longer than making the change" (p. 26). Bug reports and interface changes are typical examples.

The approach, common among XP teams: **combine** these micro-stories into a larger story representing half a day to several days of work, give it a name, then plan and treat it like any other (p. 26). On paper, you staple the cards under a cover card: five bugs and a request to change colors on the search screen become a single story, estimated as a whole (p. 26-27).

## Testable

> "Stories must be written so as to be testable. Successfully passing its tests proves that a story has been successfully developed." (p. 27)

The argument is one of completion: if the story is not testable, how do developers know they are done?

Non-testable stories typically appear on **non-functional requirements** — those that concern the software without directly concerning its functionality. Two examples (p. 27):

- "A user must find the software easy to use";
- "A user must never have to wait long for any screen to appear".

Neither is testable as it stands.

The general rule: **automate as much as possible** — "strive for 99% automation, not 10%" — and always automate more than you think you can. Justification: in incremental development, things change fast and code that worked yesterday may stop working today; you want automated tests that detect it as early as possible (p. 27-28).

A small category of tests realistically cannot be automated. Example: "A novice user is able to complete common workflows without training." The story **is** testable, but the test requires a human factors expert to design an observation of a random sample of representative novice users. That is costly and slow, but legitimate for some products (p. 28). The distinction to keep: **testable** does not equal **automatable**.

The latency counter-example is analyzed word by word. "A user never has to wait long" fails for two reasons: the word "never" and the absence of a definition of "wait long". Demonstrating that something happens **never** is impossible; demonstrating that it happens **rarely** is achievable. Proposed rewrite: "New screens appear within two seconds in 95% of all cases" — and, better still, an automated test can check it (p. 28). Moving from an intention to a criterion is moving from "never" to a percentage and a duration.

## Summary and responsibilities (p. 28)

The chapter summary:

- ideally stories are independent, developable in any order;
- details are negotiated between user and developers;
- value for the user or customer must be clear — the best way being for the customer to write;
- annotations are allowed, but too much detail obscures meaning and suggests no conversation is needed;
- one of the best types of annotation is the test case;
- compound and complex stories that are too large are sliced;
- stories that are too small are combined;
- stories must be testable.

Cohn ends with an explicit division of responsibilities, formulated in the second person. **Developers**: help the customer write stories that are **promises for a conversation** rather than detailed specifications, that have value for users or the customer, that are independent, testable and properly sized. And: if the temptation comes to ask for a story about using a technology or an infrastructure component, describe the **need** in terms of value for the user or customer (p. 28).

**Customer**: write stories that are promises for a conversation, valuable, independent, testable and properly sized (p. 28). The symmetry of the two lists is deliberate: the six INVEST criteria are a shared responsibility, not a quality check exercised by one side.

End-of-chapter questions (p. 29) ask to judge five stories — including "A user can quickly master the system" (non-testable), "A user can add, edit and delete multiple resumes" (probably too big) and "All runtime errors are logged in a consistent manner" (valuable to the purchaser, not the user) — then to slice the epic "A user can make and change automated job search agents".
---

## What the book asserts without proving

This section isolates the assertions that carry the reasoning but rest on author experience, anecdote or conviction, with no supporting data in these two chapters.

1. **The causality "conversation rather than document → better decisions".** Cohn asserts that important decisions are no longer buried in unreadable documents (p. 14), but does not measure either how often documents are read or the quality of decisions made in conversation. The ambiguous sentence example about address and phone proves that a document can be ambiguous; it does not prove that conversation produces less ambiguity.

2. **The half-day-to-two-weeks yardstick.** Advanced as "a good starting point" (p. 6), then immediately relativized by "the ultimate determination … is based on the team, its capabilities, and the technologies in use" (p. 23). No data establishes that this range optimizes anything; it is a working convention.

3. **"99% automation, not 10%"** (p. 27). A statement-of-intent figure, presented without justification or definition of the denominator. It works as a directional slogan, not as a measured target.

4. **The superiority of actual velocity over estimated velocity.** Asserted as learning ("as iterations are completed, we learn the development team's actual velocity", p. 10); the book does not address here cases where velocity itself drifts for external reasons, nor manipulation of velocity as an indicator.

5. **Absence of dependencies as an achievable ideal.** The chapter immediately concedes that it is not always possible and provides workarounds (merging, another slicing, double estimate). The wording "Ideally, stories are independent" (p. 28) is honest, but the real benefit of independent slicing is never quantified.

6. **The link between displayed value and correct prioritization.** The claim that rewriting a technical story into a visible benefit "will allow the customer to intelligently prioritize" (p. 21) assumes a customer able to arbitrate on that basis. No counter-example of a customer unable to do so is examined in these chapters.

7. **The cost of conversation.** Benefits are detailed; the cost (customer's available time, continuous availability, cost of back-and-forth) is addressed nowhere in these thirty pages. The customer team is described as an ideal ("This is almost always too much to hope for", p. 8) without analyzing what happens when it does not exist.

8. **The effect of cards on behavior.** Cohn observes that customers resist then start writing (p. 22): it is a generalization from experience, without sample or falsification condition.

9. **Planning tables.** Tables 1.1 to 1.3 illustrate consistent arithmetic, but the reader should note that the example is **constructed** to work: a velocity of thirteen, chosen sizes, a slicing that comes out even. This demonstrates the mechanics, not the frequency of favorable cases.

10. **The vocabulary of "promise for a conversation".** A nice phrase, never defined operationally: nothing says what distinguishes a kept promise from a vague promise.

## What an agent can conclude, and what it cannot

### What an agent can conclude

- **Writing a story is not writing a specification.** If the instruction asks to specify everything in advance, it contradicts the method: detail must remain deferred until the moment it becomes useful, and decisions already made migrate to tests (p. 7, p. 20).
- **A technical statement is not disqualified by its technicality, but by the absence of identifiable value.** "The software will be written in C++" is a good story if the user is a programmer consuming an API (p. 5). The operational test is: who values this, and can they prioritize it?
- **The six INVEST criteria are acceptability tests, not checkboxes.** Each admits an exception documented in the book: dependency is worked around by merging, re-slicing or double estimating (p. 18); already known detail is annotated (p. 18-19); non-estimatability is handled with a timeboxed spike (p. 22-23); size is corrected in both directions (p. 24-26); non-automatability does not prevent testability (p. 28).
- **Size is a planning instrument, not an intrinsic property.** Slicing serves to fit a story into an iteration (p. 12); combining serves to avoid writing costing more than the change (p. 26-27). An agent that slices must therefore know **why** it slices: by operation, by data boundary, or into investigation + implementation (p. 25).
- **A story without a test has no completion criterion.** The book is clear: tests are one of the three aspects, and agreements are documented by tests, not by the card (p. 4, p. 7). An agent that produces a story without acceptance tests produces one third of a story.
- **Slicing a complex story is also an act of prioritization.** Separating investigation from implementation makes visible the fact that an iteration may bring no feature (p. 26). That is information for the customer, not a loss.

### What an agent cannot conclude

- **It cannot decide value alone.** The book assigns writing and prioritization to the customer team (p. 8-9, p. 28). An agent can propose a value-oriented reformulation, not arbitrate between two competing values.
- **It cannot turn INVEST into a score.** None of the six criteria has a metric in the book: no dependency threshold, no point cap, no verifiable automation percentage. Writing "4/6 INVEST" would be an invention.
- **It cannot deduce the right size of a story from its wording alone.** "Appropriately sized" depends on the team, its skills and the technologies (p. 23) — three variables the agent generally does not know.
- **It cannot replace conversation with a richer annotation.** The book explicitly designates excessive detail as a producer of false precision and an obstacle to conversation (p. 19-20). An agent that "completes" a story to make it self-sufficient goes against the text.
- **It cannot conclude that a non-automatable story is a bad story.** The usability test by observation remains valid (p. 28); the correct conclusion is "costly", not "forbidden".
- **It cannot generalize the examples.** BigMoneyJobs, the chronic care site, the CORBA interface, expectation maximization in biotech: four contexts, no sample. These cases show that the method **applies**, not that it **succeeds**.
- **It cannot draw a complete method from these two chapters.** Chapters 3 to 7 (user role modeling, acceptance testing, estimation, guidelines) and 9-10 (planning) are announced several times and absent here; chapters 13 and 15 are also referred to. Any synthesis claiming to close the subject from these thirty pages would exceed the source.
