# What a story is not — chapters 12-13

Cohn devotes chapter 12 to three negative boundaries — IEEE 830, use cases, interaction design scenarios — then chapter 13 to the positive justification of stories and their limits. The structure is deliberate: the story format is understood only by seeing what it refuses to become. The three rejected artifacts are not imperfect versions of the story; they are different answers to different questions.

The common thread of chapter 12: the three artifacts produce a **document**, the story produces a **planned conversation**. Cohn does not say documents are useless; he says they cannot carry the whole of intention, and that their claim to completeness manufactures specific problems — unreadability, false precision, hidden interface assumptions, cost discovered too late.

> Extraction note: the source text is complete for these two chapters. Figures 12.1 and 12.2 and table 12.1 are reproduced in text form in the file. Typos flagged through the text: extension 2c of figure 12.1 duplicates 2b (p. 138), and p. 142 speaks of a "hotel" where the context is a job.

---

## Chapter 12 — What a story is not

### 1. User Stories Aren't IEEE 830

#### The "The system shall…" form

The IEEE 830 standard, revised in 1998, covers the organization of the requirements document, the role of prototyping and the characteristics of a good requirement (p. 133). Its distinctive feature, according to Cohn, is the sentence "The system shall…", presented as the recommended way to write a functional requirement (p. 133). The example given is a job listing paid by card:

> 4.6) The system shall allow a company to pay for a job posting with a credit card.
> 4.6.1) The system shall accept Visa, MasterCard and American Express cards.
> 4.6.2) The system shall charge the credit card before the job posting is placed on the site.
> 4.6.3) The system shall give the user a unique confirmation number. (p. 133)

Cohn concedes that documenting at this level is "tedious, error-prone, and very time-consuming" (p. 133) — but refuses to stop at the boredom argument: "Just because something is boring to read is not sufficient reason to abandon it as a technique" (p. 133-134). His real argument is elsewhere, and it is stronger: on a 300-page document, which represents only a medium-sized system, one must assume it will not be read in full. Readers skim or skip sections out of boredom, and a document written at that level of detail often makes the overview impossible to grasp (p. 134).

#### Sidebar "A Warning Sign": document ping-pong

Cohn describes a symptom of drift: the requirements document goes back and forth between the development team and a group such as marketing or product management (p. 134). The typical scenario:

1. Product management writes a specification and sends it to developers.
2. Developers rewrite it to express their interpretation.
3. They give it another name — "Functional Specification", for example — to hide that it is the same document seen by another group (p. 134).

Cohn's diagnosis is that both groups know the document is too hard to read, impossible to fully understand and impossible to write with the desired precision. Whoever writes the final version can therefore claim ownership of intent. At the end of the project, in case of failure, they will point to sections to assert that missing features were "implicit", or that expected features were "clearly out of scope" because of a sentence buried somewhere (p. 134).

This is the passage where the critique becomes political rather than technical: the exhaustive document does not eliminate disagreements, it **displaces** them to the moment when no one can decide anymore. The story, by moving the reference to conversation, makes this displacement visible and repairable: "If we talk today and then learn something next month, we talk again" (p. 134).

#### "Scope change" is a misnomer

Cohn then attacks the phrase "change of scope", used when users ask for something else after seeing the software. He judges it incorrect for two reasons (p. 135):

- it assumes the software was at some point sufficiently well known for its scope to be considered fully defined;
- it reinforces the belief that software is done when it satisfies a list of requirements, rather than when it satisfies its users' goals.

In other words: what changes, most often, are not the user's goals, they are the **details of a solution** that had been frozen too early. Talking about "scope change" in that case amounts to making the user bear the fault of a method error.

#### The list against the goal: the mower and the car

The heart of the argument: IEEE 830-style requirements divert attention toward a **checklist** instead of the **user's goals**, and a list does not give the same overall understanding as a story (p. 135). Cohn cites Carroll (2000): designers "may produce a solution for only the first few requirements they encounter" (p. 135).

The example, adapted from *The Inmates Are Running the Asylum* (Cooper 1999), is a series of requirements on a "product":

- gasoline engine;
- four wheels;
- a rubber tire mounted on each wheel;
- steering wheel;
- steel body (p. 135).

Every reader visualizes an automobile — a red convertible for one, a blue pickup for another — and the differences are supposed to be covered by other requirements (p. 135). If goals are stated instead:

- "The product makes it easy and fast for me to mow my lawn"
- "I am comfortable while using the product" (p. 135)

then the intended product is not a car but a **riding mower** (p. 136). The conclusion is nuanced and important: "These goals are not user stories, but where IEEE 830 documents are a list of requirements, stories describe a user's goals" (p. 136). Goals are therefore not yet stories; they are the material of which the story is the index.

#### Invisible cost and the wedding registry

Last difference: with IEEE 830, the cost of each requirement appears only once **all** requirements are written (p. 136). Typical scenario: one or more analysts spend two or three months (often more) writing a long document; programmers reply that the project will take twenty-four months instead of the six hoped for. Time was wasted writing three quarters of the document the team will never have time to develop, then more time is lost negotiating what fits in the deadline (p. 136).

With stories, an estimate is associated with each story **from the start**; the customer knows the team's velocity and the point cost of each story; when they have written enough stories to fill all iterations, they know they are done (p. 136). Kent Beck provides the wedding registry analogy: you do not see the price of gifts, you make a wish list. That works for a wedding, not for software: "When a customer places an item on her project wish list, she needs to know the cost of it" (p. 136).

#### Sidebar "How and Why Will the Feature Be Used?"

Requirement lists describe the software's behavior, not a user's behavior or goals, and rarely answer the question "how and why will someone use this feature?" (p. 136). Cohn cites Steve Berczuk:

> I can't count the number of times that I saved a whole lot of work by taking a feature list and asking a customer to create scenarios that use those features. Often the customer will realize that the feature really isn't needed. (p. 136)

The "how and why" question is the most cost-effective cutting tool in the chapter: it turns a list of functions into usage narratives, and sometimes makes the function disappear.

### 2. User Stories Are Not Use Cases

#### Definition and figure 12.1

A use case, introduced by Jacobsen (1992) and today mostly associated with the Unified Process, is "a generalized description of a set of interactions between the system and one or more actors, where an actor is either a user or another system" (p. 137). It can be written in free text or using a template; Cockburn's (2001) are the most widespread (p. 137).

Figure 12.1, equivalent to the story "A Recruiter can pay for a job posting with a credit card", contains: title, primary actor (Recruiter), level (*actor goal*), precondition (listing information entered but not visible), minimal guarantees (none), success guarantees (listing published, card debited), a five-step main success scenario and extensions (p. 138). The **Main Success Scenario** describes the nominal path; the **Extensions** describe alternate paths, often for errors, but also for successful secondary paths such as extension 3a (p. 137). Each path is called a *scenario*: alternate scenario 1, 2, 2a, 2a1, 2, 3, 4, 5 is a sequence, not a separate document (p. 137).

#### Granularity: the story is a scenario, not the use case

Both artifacts are sized to deliver business value, but the story is kept smaller by explicit constraints — Cohn gives the example of ten development days maximum — in order to serve planning (p. 137). A use case almost always covers a much wider scope.

Hence the central observation: a story is close to **a single scenario** of the use case. The story "A Recruiter can pay for a job posting with a credit card" corresponds to the main success scenario of figure 12.1; but a story can also correspond to an extension: "When a user tries to use an expired credit card the system prompts her to enter a different credit card" is equivalent to extension 2b (p. 137). There is therefore no bijective mapping story ↔ main success scenario.

#### Completeness: the card plus the tests

James Grenning: the text of a story card "plus acceptance tests are basically the same thing as a use case" (p. 137). Cohn's translation: the card corresponds to the main success scenario, the acceptance tests correspond to the extensions (p. 137-138). The tests given as examples — Visa/MasterCard/American Express passing, Diner's Club failing, good, bad or missing card numbers, expired cards, various amounts including one above the limit — overlap the extensions of figure 12.1 (p. 138-139).

The difference in completeness is therefore not a difference in nature: it is a difference in **medium**. The use case writes the alternatives in the document; the story entrusts them to tests and conversation.

#### Longevity

Use cases are often permanent artifacts, living as long as the product is developed or maintained. Stories, on the other hand, are not meant to outlive the iteration in which they were added; many teams archive the cards, others tear them up (p. 139). It is an immediate discriminating criterion: an artifact you keep forever is not a story.

#### The hidden interface assumption

Use cases are more prone to contain interface details, despite warnings (Cockburn 2001; Adolph, Bramble et al. 2002), for two reasons: they produce a lot of paper and there is no other place to put interface requirements; their writers focus too early on implementation rather than on business goals (p. 139).

Figure 12.2 ("Compose and send email message") is the negative example: it presupposes a "New Message" menu, a composition dialog box, recipient and subject fields, a Send button (p. 139). These seemingly innocuous assumptions forbid an interface where you would click on a recipient's name to start the message, and exclude voice recognition (p. 140). The equivalent story — "A user can compose and send email messages" — carries no hidden assumption; the interface will emerge during conversation with the customer (p. 140).

Constantine and Lockwood's (1999) **essential use cases** are the answer to this problem: a use case stripped of technological assumptions and implementation details. Table 12.1 sets user intention against system responsibility: compose a message, indicate recipients, collect content and recipients, send the message, send (p. 140). What is interesting, Cohn notes, is that these user intentions could be **directly interpreted as stories** (p. 140).

#### Purpose, and the "use case brief" case

The two artifacts are written for different purposes (Davies 2001): the use case is in a format acceptable to both customer and developers, so that each can read and approve it; its function is to **document an agreement**. The story serves release and iteration planning, and as a **placeholder** for conversations about detailed needs (p. 140).

Cockburn's *use case brief*, written in unstructured text, differs in two ways: its scope remains that of a use case, so it generally narrates more than one story; and it is meant to live as long as the product, whereas the story is thrown away (p. 140).

Last opposition, which sums it all up: use cases are generally the **result** of an analysis activity; stories are **notes** that serve to initiate analysis conversations (p. 141). This is perhaps the most operational formulation in the chapter.

### 3. User Stories Aren't Scenarios (p. 141)

This is the most important section of the file, and the most often misunderstood in practice, because the word "scenario" has two meanings that must be separated.

#### Two meanings of the word "scenario"

1. In a use case, a scenario is **a path**: the main success scenario or an extension (p. 137).
2. In interaction design (HCI), a scenario is "a detailed description of a user's interaction with a computer" (p. 141).

Cohn specifies that interaction design scenarios are not the same as use case scenarios; they are typically **larger, more encompassing, than an entire use case** (p. 141). The implicit hierarchy is therefore: interaction scenario > use case > story.

#### Maria's scenario

Cohn gives a complete scenario (p. 141), whose outline is:

- Maria is considering a career change; after the dot-com boom, she worked as a tester at BigTechCo; a former high-school math teacher, she decides to return to teaching.
- She goes to BigMoneyJobs.com, creates an account with username and password, then creates her resume.
- She searches for a math teaching position in Idaho, preferably near Coeur d'Alene where she currently works.
- She finds a few matching listings; the most interesting is at North Shore School, a private high school in Boise.
- She has a friend, Jessica, in Boise; she emails her the listing link with a note asking if she knows anyone at the school.
- The next morning, Jessica replies that she knows no one but that the school has an excellent reputation.
- Maria clicks a button that submits her resume to North Shore.

This text contains elements that are not requirements: Maria's professional history, Jessica's existence, the one-day delay, the school's reputation. This is precisely what Cohn calls **detail** — and it is what distinguishes the scenario from the statement of requirements.

#### The four characteristic elements (Carroll 2000)

A scenario comprises, according to Carroll (2000):

- a **setting**;
- **actors**;
- **goals**;
- **actions and events** (p. 141-142).

Cohn details each:

- **Setting**: the place where the story takes place. For Maria, probably her personal computer — but since it is not said, it could be her office during the workday (p. 142). The setting is therefore narrative information, not a system constraint.
- **Actors**: at least one, sometimes several. Maria is the main actor because the scenario mostly describes her interactions; Jessica is a secondary actor because she receives an email from the system then uses the site to view the listing (p. 142). Decisive difference with use cases: in an interaction design scenario, actors are **always people, never other systems** (p. 142).
- **Goals**: each actor pursues one or more goals, main or secondary. Maria's main goal is to find a suitable job in the desired region; her secondary goals include viewing a listing's details or sharing information with a friend (p. 142). The printed text says "viewing detailed information about a hotel" — an obvious typo for a job in a job search scenario.
- **Actions and events**: Carroll calls this the **plot**. They are the steps an actor performs to reach their goal, or the system's response. Searching for a job in Idaho is an action by Maria; displaying a list of matching listings is the response event (p. 142).

#### Why a story is not a scenario

Cohn's answer fits in one sentence: "The primary differences between user stories and scenarios are scope and detail" (p. 142). Three consequences.

**First, scope.** A scenario generally covers **several stories**. Maria's scenario contains at least four possible stories (p. 142):

- a user can email information about a listing to a friend;
- a user can create a resume;
- a user can submit their resume to a matching listing;
- a user can search for a job by geographic region.

**Second, detail.** The scenario is much more detailed, but with detail that is not of the same type as a story's: setting, biography, relationships, chronology. This detail serves to **understand a situation**, not to **estimate work**. A story cannot be estimated from Maria's story; it can be estimated from "a user can create a resume".

**Third, function.** A story is a placeholder for a conversation and a unit of planning; a scenario is an interaction design artifact, serving to explore and communicate a usage situation. A scenario is not sliced for planning; a story is by construction.

#### The scenario also leaves details open

Subtle point, which Cohn takes care to establish: even with their wealth of detail, scenarios — like stories — leave details to be settled in discussion (p. 142). Two examples are given:

- Maria logged in with username and password. Must all users log in? Or does login only activate certain features she used, such as emailing? (p. 142)
- When Jessica receives the email, does it contain the listing information, or only a link to a page on the site? (p. 142)

The lesson is twofold: narrative detail does not guarantee requirement precision, and the absence of these precisions is not a defect of the scenario — it is the point where conversation must begin.

#### The complete hierarchy

The chapter summary states it explicitly: a typical scenario is much larger than a story; "One scenario may comprise multiple use cases, which, in turn, may comprise many user stories" (p. 143). The chain is therefore:

**interaction scenario → several use cases → several stories → acceptance tests**

And inside a use case, scenarios in sense 1 (main success scenario, extensions) are the paths; a story corresponds to one of these paths, or to a piece of one of them.

#### Table: the four artifacts

| Criterion | IEEE 830 requirement | Use case | Interaction scenario | Story |
|---|---|---|---|---|
| Unit | a "The system shall…" sentence | an actor, an objective, paths | a situated interaction narrative | an estimatable user goal |
| Scope | micro, nested | broad | very broad, several use cases | small, plannable |
| Detail | precise but atomized | structured, often with interface | narrative, context and biography | deliberately insufficient |
| Lifetime | project document | permanent artifact | design artifact | the iteration |
| Function | document an agreement | document an agreement | explore a situation | plan and trigger conversation |
| Main risk | unreadability, late cost | interface assumptions, heaviness | confusing context and requirement | relationships between stories, traceability |

### 4. What chapter 12 adds beyond definitions

Three ideas deserve retaining as diagnostic criteria, not just as taxonomy.

**The single-sentence test.** If you cannot say in one user-goal sentence what the artifact brings, you are probably writing a requirement or a scenario, not a story.

**The lifetime test.** If the artifact must outlive the iteration, it is not a story. This criterion is more reliable than form: a card can look like a story and be kept as a contract.

**The interface test.** If the artifact names a menu, a button, a field or a screen, it has already settled a design question. The story leaves that question to conversation (p. 140).

---

## Chapter 13 — Why stories?

Cohn announces eight advantages (p. 145), then three objections (p. 153). Order matters: the advantages are not independent, they all derive from the same choice — favor conversation and deferral of detail.

### 1. Verbal communication

The argument is presented through a joke about oral tradition: myths and history were transmitted orally until an Athenian ruler had *The Iliad* written down so it would not be forgotten. "Our memories must have been a lot better back then and must have started to fade sometime in the 1970s" — since we could no longer even remember "The system shall prompt the user for a login name and password" (p. 145). The irony targets writing's claim to replace memory.

The central diagnosis: "We shifted focus to a shared document and away from a shared understanding" (p. 146). The illusion is that writing everything down and approving everything eliminates disagreement. In reality, the customer gets "the developers' interpretation of what was written down" (p. 146), which may not be what they wanted.

Three examples show the imprecision of written language:

- **The menu.** "Appetizer comes with choice of soup or salad and bread." Two possible readings: soup or (salad and bread), or (soup or salad) and bread (p. 146). The waitress removes the ambiguity by speaking — "Would you like soup or salad?" — and putting a bread basket on the table.
- **Buffalo.** "Buffalo buffalo buffalo" and "Buffalo buffalo Buffalo buffalo": depending on whether *buffalo* means the bison, the city or the verb "to intimidate", the two sentences mean different things (p. 146). The example is extreme, but Cohn judges it barely worse than "The system should prominently display a warning message whenever the user enters invalid data" (p. 146): what does *should* mean? what does *prominently* mean? (p. 147)
- **The folder name.** "The user can enter a name. It can be 127 characters." You do not know if the name is mandatory, if a default exists, or if another length is allowed (p. 147).

Cohn does not deny the advantages of writing: it compensates for the limits of short-term memory, distractions and interruptions (p. 147). But he argues that the sources of confusion linked to imprecision and multiple meanings disappear if you talk. Oral communication has its own problems, but it allows a **short feedback loop** and mutual learning; above all, it does not have the false appearance of precision of writing: "No one signs off on a conversation and no one points to it and says, 'Right there, three months ago on a Tuesday, you said passwords could not contain numbers.'" (p. 147)

The goal is not to document everything: it is to write "a few short placeholding sentences" that remind developers and customers to hold future conversations (p. 147). Cohn notes that he uses email intensively, but for a complicated topic he picks up the phone or goes to see the person (p. 147).

He ends by criticizing "perfect requirements" training: even if every sentence were perfect, two problems remain — users refine their opinions by learning, and nothing guarantees that the sum of perfect parts forms a perfect whole (p. 147). Tom Poppendieck: "100 perfect left shoes does not yield a single perfect pair of shoes" (p. 147). The valid objective is not perfection, it is "to augment adequate stories with frequent conversations" (p. 148).

### 2. Understandable by everyone

Use cases and scenarios already have an advantage over IEEE 830: they are understandable by users and developers, whereas an IEEE 830 document contains too much technical jargon for users and too much business jargon for developers (p. 148).

Stories go further. Constantine and Lockwood (1999) observed that scenarios' emphasis on realism and detail can **obscure the broader questions** and make the fundamental nature of interactions hard to understand (p. 148). Stories, plain and always written to show customer or user value, are immediately understandable by business people as well as developers (p. 148).

Cohn adds a late-1970s study (Bower, Black and Turner 1979): people remember events organized as stories better, and remember not only stated actions but also **inferred** actions (p. 148). Hence the argument: stories shorter than a specification or a use case nevertheless produce better recall, because they are written and discussed as stories.

### 3. The right size for planning

Prioritizing IEEE 830 requirements regularly produces the same result: about 90% mandatory, 5% highly desirable but briefly postponable, 5% postponable longer (p. 148). Cohn explains why with a nested example: 4.6 (book a room by card), 4.6.1 (accept Visa, MasterCard, American Express), 4.6.1.1 (check the card has not expired), 4.6.2 (debit the stated rate), 4.7 (unique confirmation number) (p. 148-149).

Each nesting level expresses a relationship. It is unrealistic to believe a customer can prioritize 4.6.1.1 separately from 4.6.1; and if items can neither be prioritized nor developed separately, perhaps they should not be written separately — if they are only written to be tested in isolation, you might as well write the tests directly (p. 149). On thousands or tens of thousands of sentences, prioritization is structurally impossible.

Use cases and scenarios suffer from the opposite problem: they are too big. Prioritizing a few dozen use cases is sometimes easy, but the result is rarely useful, because items of priority 1 are rarely all more important than all items of priority 2 (p. 149). Many projects fix this by writing many small use cases — and swing too far the other way (p. 149).

The story sits between the two: small enough to be planned, big enough to carry value. The chapter summary says it precisely: stories are "typically smaller in scope than use cases and scenarios but larger than IEEE 830 statements" (p. 154).

### 4. Compatible with iterative development

You do not need to write all stories before coding the first: you write a few, code, test, start again, at any level of detail (p. 149). The example is the epic "the user can compose and send email", which can later be sliced into a dozen stories: compose a message, include graphics, send, schedule sending at a given time (p. 150).

Scenarios and IEEE 830 documents do not lend themselves to these progressive levels of detail. An IEEE 830 document implies that if no "The system shall…" sentence exists, then the system must not do it — which makes it impossible to distinguish a missing requirement from a requirement not yet written (p. 150). As for scenarios, their power lies in detail: starting without detail to add it progressively makes no sense and would empty them of usefulness (p. 150).

Use cases can, however, be written at progressive levels, and Cockburn (2001) proposes excellent ways to do so. But most organizations define a **standard template** and require all use cases to conform to it; many people then feel obliged to fill every box. Fowler (1997) calls this *completism* (p. 150). In practice, few organizations manage to write some use cases at summary level and others at detailed level. Stories suit completists because, "so far — no one has proposed a template of fields to be written for each story" (p. 150).

### 5. Deferring detail

A goal-level story — "A Recruiter can post a new job opening" — can be written as a placeholder, then replaced with more detail when those details become important (p. 150). This makes stories suited to time-constrained projects: a team very quickly writes a few dozen stories to get an overall picture, then dives into the detail of a few and starts coding much earlier than a team that feels obliged to finish an IEEE 830 specification (p. 150).

Deferral is not laziness: it is a choice of **sequencing**. You defer detail that does not yet have a decision-making use.

### 6. Opportunistic development

Cohn recalls the temptation: write all requirements, then "think" the solution top-down. Parnas and Clements (1986) showed, according to him, that one will never see a project work that way, for five reasons (p. 151):

- users and customers generally do not know exactly what they want;
- even if developers knew all requirements, many necessary details only appear while developing;
- even if all details were known in advance, humans are unable to understand that much;
- even if everything could be understood, product and project changes happen;
- people make mistakes.

Guindon's study (1990) is mobilized: developers facing the design of an elevator control system are observed and filmed; they do not follow a top-down approach at all, but an **opportunistic** approach, moving freely from requirements to inventing and discussing usage scenarios, then to design at various levels of abstraction (p. 151).

Stories answer the five problems through their dependence on conversation and their ease of being written and rewritten at various levels of detail: they do not assume the user knows and communicates their exact needs in advance, nor that the developer understands a mass of details, and they embrace change (p. 151). Since no process can go linearly from high-level requirements to code, stories allow moving between levels (p. 152).

### 7. Participatory design

Stories, like scenarios, are engaging: talking about users' goals rather than a system's attributes produces more interesting discussions, and many projects have failed for lack of user participation (p. 152).

In participatory design (Kuhn and Muller 1993; Schuler and Namioka 1993), users are part of the team that designs the behavior of their software. They do not enter by managerial decree — "Thou shalt form a cross-functional team and include the users" — but because requirements and design techniques engage them (p. 152). They take part, for example, in interface prototyping from the start, not only once a first prototype is available (p. 152).

The contrast is with **empirical design**, where designers decide by studying potential users and usage situations; it relies on interview and observation, but users do not become true participants (p. 152).

Cohn's argument on accessibility is precise: stories and scenarios are devoid of technical jargon, hence fully understandable; a well-written use case can avoid jargon, but the reader must learn to interpret its format — few novice readers immediately understand extensions, preconditions and guarantees; an IEEE 830 document combines jargon and the difficulty of a long hierarchical document (p. 152). This accessibility feeds a virtuous circle: users learn to formulate their needs in stories useful to developers, and developers commit more (p. 152).

### 8. Tacit knowledge

Through its emphasis on face-to-face communication, stories favor the accumulation of **tacit knowledge** in the team: the more developers and customers talk, the more knowledge is built (p. 153). Cohn does not define the notion further; he uses it in the usual sense of shared knowledge that is not written down.

### 9. "Why Not Stories?" — the three objections

Cohn ends with drawbacks, and they must be retained with the same precision as the advantages.

**Objection 1 — relationships between stories.** On a large project with many stories, it is hard to understand the relationships between them. The problem can be mitigated by using roles and keeping stories at a medium or high level until the moment of developing them (p. 153). Use cases have an inherent hierarchy that helps with a large number of requirements: a single use case, through its main success scenario and extensions, brings together the equivalent of several stories (p. 153). It is a real advantage of the artifact Cohn has just criticized.

**Objection 2 — traceability.** If the process imposes requirements → tests traceability, stories must be supplemented with documentation. This can remain very light: in a project outsourced for a large ISO 9001-certified company, the team produced at the start of each iteration a document listing planned stories; test names were added as they came; the document was kept up to date by adding or removing stories entering or leaving the iteration. Estimated cost: "probably cost us an hour a month" (p. 153).

**Objection 3 — scale.** Stories excel at increasing tacit knowledge in a team, but scale poorly to very large teams: some communications must be written, otherwise information does not spread (p. 153). Cohn accepts the trade-off: many people know little (written documents, low bandwidth) versus fewer people know a lot (face-to-face conversations, high bandwidth) (p. 153).

### 10. Responsibilities

The chapter closes with two responsibilities (p. 155):

- the developer must understand **why** they chose their technique, and know the advantages of other approaches and the cases where they are suitable — for example, if a disagreement persists on a feature, discussing an interaction design scenario or developing a use case may help;
- the customer must become an active participant in designing what their software will do, since that is one of the main advantages of stories.

This dual responsibility is what prevents reading chapter 12 as a simple rejection: competing artifacts remain available tools, to be mobilized when the situation requires it.

---

## What the book asserts without proving

- **The link between IEEE 830 form and project failure.** Cohn describes a "warning sign" and a mechanism of responsibility, but presents no data linking the "The system shall…" format to a failure rate, a cost or lower quality. The link is argued through reasoning and anecdote, not measured (p. 134-136).
- **The impossibility of fully specifying.** "It is effectively impossible to write all of a system's requirements this way" (p. 134) is posited as a fact of experience. Parnas and Clements's (1986) five reasons are general assertions, not experimental results (p. 151).
- **The studies cited.** Bower, Black and Turner (1979) is summarized in two sentences, without protocol or sample size (p. 148); Guindon (1990) is described as filmed observation of a "small set of software developers" on a single problem, without figures (p. 151). These studies are invoked as illustrations, not proofs.
- **The 90/5/5 of prioritization.** Presented as "the usual result", without source or sample (p. 148).
- **The cost of one hour per month.** Anecdote from a single project, unverifiable and probably scale-dependent (p. 153).
- **The superiority of story comprehension.** The claim that stories are "always readily comprehensible" (p. 148) is absolute and untested; it rests on concision and absence of jargon, not on a measurement of comprehension.
- **The effect of medium on recall.** The passage from the 1979 study to the conclusion that "recall will be greater" for the project's stories is an extrapolation (p. 148).
- **The absence of a story template.** "So far — no one has proposed a template of fields" (p. 150) is a claim dated 2004; it does not prove that a template would be harmful, only that it was not imposed at the time.
- **The indictment of interface in use cases.** Figures 12.1 and 12.2 are examples chosen by the author; they show a possible drift, not a necessary property of the format. Cohn partly acknowledges this by citing essential use cases (p. 140).
- **The scenario typology.** The distinction between interaction scenario and use case scenario is clear in the book, but it depends on vocabulary uses that vary across communities; Cohn does not discuss these variations beyond the opening note (p. 141).
- **The cost of scope change.** The argument that "change of scope" is a misnomer is normative: it redefines what should count as scope (goals) rather than demonstrating that the practice is ineffective (p. 135).

## What an agent can conclude, and what it cannot

**What it can conclude.**

- Distinguish artifacts by observable criteria: a story is short, estimatable, centered on a user goal, intended for an iteration, and leaves interface open; a use case is broader, more complete, more durable and serves as an agreement; an interaction scenario is broader still, narrative, and covers several stories (p. 137-143).
- Choose the artifact according to function: scenario to explore a situation, use case to freeze an agreement or cover a complex domain, story to plan and trigger conversation, acceptance test to make variants explicit (p. 140, 143, 155).
- Use the question "how and why will this feature be used?" as a scope filter, with the effect documented by Berczuk: the feature sometimes disappears (p. 136).
- Slice an oversized story into smaller stories, and go back up to a scenario or a use case when overall understanding is missing (p. 150, 153).
- Refuse to treat a scenario as a story: it contains non-estimatable context and covers several planning units (p. 142).
- Recognize that an IEEE 830-style document may remain necessary for traceability, provided it is produced lightly and continuously rather than exhaustively and upfront (p. 153).

**What it cannot conclude.**

- That stories are **always** superior. Cohn himself lists three serious drawbacks — relationships between stories, traceability, scale — and acknowledges that use cases have a useful hierarchy (p. 153).
- That use cases or scenarios must be removed. The book recommends using them when understanding a feature is blocked (p. 155).
- That a project without written documentation complies with the method. The book speaks of conversations **and** written placeholders, and admits that written trace remains necessary at large scale (p. 147, 153).
- That the gain from stories can be quantified. No productivity, quality or cost metric is provided; the argument is qualitative.
- That the story / use case boundary is stable. It depends on story size, the template adopted and the organization's usage; Cohn himself notes that many small use cases end up resembling stories (p. 149).
- That the story / scenario distinction can be read from the text's form. A short narrative can be a minimal scenario, and a story can be written narratively; the criterion is **function** (plan, estimate, placeholder) and **scope**, not apparent length (p. 142).
- That the book's vocabulary is normative. "Scenario", "use case" and "story" have different meanings depending on school; the book fixes its own for the needs of its demonstration (p. 141).

**The most transferable point.** The section on scenarios (p. 141-142) gives a criterion that holds beyond the book: an artifact containing non-decision context is not a planning unit. Conversely, a story that cannot be understood without its context is probably a disguised scenario — and must either be sliced or acknowledged as an exploration artifact.
