# Worked example — roles and stories (chapters 17-18)

Part IV of the book is a continuous example, announced p. 189: a fictional company, its employees, a website, and the full unfolding of an agile project — identifying roles, writing stories, estimating, release plan, acceptance tests. Chapters 17 and 18 (p. 191-208) cover the first two steps. This file follows the sequence of decisions and notes what each step produces concretely, because that is where the level of detail Cohn considers sufficient becomes visible — and the level he considers premature.

A methodological remark before starting: throughout the example, artifacts are **cards**. Role cards, then numbered story cards. Nothing is entered in a tool, nothing is prioritized, nothing is estimated in these two chapters. Estimation arrives in chapter 19, the release plan in chapter 20, acceptance tests in chapter 21.

## The setting: a project under constraint (p. 191)

South Coast Nautical Supplies has sold sailing supplies by paper catalog for thirty years: GPS, clocks, weather instruments, navigation and route-tracking gear, life rafts, inflatable vests, nautical charts, land maps and books. The existing site fits on one page giving a toll-free number to request the catalog.

The boss decides to sell online, but with two restrictions that structure everything else:

- **We start with books only.** Some catalog items cost more than $10,000; until the site has proven it works and does not lose orders, no risk is taken on expensive items. Extension to the rest of the catalog is conditional: "if we do a good job on the site" (p. 191).
- **Thirty days.** The site must be online to capture sales from the summer sailing peak.

These two constraints are not stories; they will not be written anywhere as cards in these chapters. They nevertheless guide the scope choices that follow, and this is the example's first lesson: the project's economic frame precedes gathering and does not need to be converted into a story to act.

## Step 1 — Finding a customer (p. 191-192)

The project needs a customer to identify and write stories. Problem: this product's customers are the sailors who buy the books, and they are all outside the company. So you need an **internal customer playing the proxy role** for real customers.

The boss designates Lori, vice president of sales and marketing. Cohn does not discuss this choice, does not compare it to other candidates, and raises no objection. The customer proxy role — its legitimacy, its limits, what to do when it is wrong — was handled in chapter 5; here, it is posed as an operational obviousness.

First meeting with Lori. She asks for "a typical bookstore/eCommerce site" (p. 192) and cites four needs:

1. search for books in several ways;
2. keep lists of books to buy later;
3. rate and review purchased books;
4. check the status of an order.

Two details count more than the list. First, on search "we don't push for clarification at this point" (p. 192): the team does not ask what "several ways" means. Second, the team reassures itself by analogy — "We've seen plenty of sites like this" — and declares itself ready to start.

**What the step produces**: a named customer, four vague intentions, and an explicit decision not to clarify. No story has yet been written.

## Step 2 — Throwing roles on the table (p. 192)

Developers and Lori meet around a large table. Lori has already done market research and knows the customer demographics. Together, they write role cards and lay them on the table.

Twelve roles come out, in this order: Hardcore Sailor, Novice Sailor, New Sailor, Gift-Buyer, Non-Sailing Spouse, Administrator, Sales Vice President, Charter Captain, Experienced Sailor, Sailing School, Library, Instructor.

The mix is heterogeneous, and that is the point: expertise levels (Hardcore, Experienced, Novice, New), purchasing modes (Gift-Buyer, Non-Sailing Spouse), institutions (Sailing School, Library), a profession (Instructor, Charter Captain), and two internal roles that buy nothing (Administrator, Sales Vice President). Nobody filters at this stage.

Figure 17.1 shows the arrangement of cards on the table; it is an image and does not appear in extracted text. Its exact geometry is `[missing content]`, but the prose describes the significant overlaps, which suffice to reconstruct the reasoning.

**What the step produces**: twelve cards, without hierarchy, without definition, without stories.

## Step 3 — Merging and deciding (p. 193-195)

The starting rule is mechanical: a card placed entirely over another signals that its author believed it redundant. You start there, then discuss. Cohn describes six arbitrations, and how each concludes is more instructive than the result.

**New Sailor / Novice Sailor.** The New Sailor card is placed on Novice Sailor. The authors explain: New Sailor means someone starting in sailing — taking lessons, having sailed a few times. Novice Sailor meant someone sailing for years but not often enough to progress. The two are different, but "not sufficiently different that it is worth having two roles" (p. 193). Merged into Novice Sailor; the New Sailor card is torn up.

**Sailing School / Instructor.** Instructor means the instructors who buy books for their students or build reading lists. The author of Sailing School was thinking of the school administrator, not the instructor. Lori decides: even in that case, the administrator shares most characteristics of Instructor, and Instructor is more clearly a single person. Sailing School is torn up.

**Hardcore Sailor / Charter Captain / Experienced Sailor.** Hardcore Sailor partially overlaps three cards. Its definition: the sailor who knows exactly which book they want — they know the name of the best navigation work. Their searches will therefore be very different from those of a less informed sailor, even an experienced one. Experienced Sailor knows products well but does not necessarily remember titles. Charter Captain turns out identical to Hardcore Sailor and disappears.

After these arbitrations, four roles are retained: Novice Sailor, Instructor, Hardcore Sailor, Experienced Sailor.

**Gift-Buyer / Non-Sailing Spouse.** Both cards describe the same thing: a non-sailor buying a gift for a sailor. Both are torn up and replaced by a consolidated card, Non-Sailing Gift Buyer.

**Administrator.** First role that buys nothing: one or more people load data and maintain the system. The role is judged important, and Lori announces she will have stories on maintenance and adding items to inventory. The role is kept.

**Sales Vice President.** Another non-buyer role. The CEO has demanded close monitoring of the site's effect on sales. The team considers dropping it, for lack of likely specific stories, then keeps it while renaming it **Report Viewer** — more generic, hence more likely to cover anyone consulting reports.

**Library.** Briefly compared to Sailing School or Non-Sailing Spouse, the idea is rejected. The role is kept, but the card is torn up and replaced by **Librarian**, to respect the rule of roles representing discrete users — a person, not an institution.

Eight roles remain (figure 17.2, p. 195): Administrator, Novice Sailor, Report Viewer, Non-Sailing Gift Buyer, Instructor, Hardcore Sailor, Experienced Sailor, Librarian.

Two moves deserve isolating, because they return throughout the book:

- **The merge criterion is not model truth, it is cost.** New Sailor and Novice Sailor are truly distinct; they are not distinct enough to justify two roles. The difference is recognized then abandoned.
- **A role can be kept without stories.** Sales Vice President is kept even though the team thinks it will produce few cards. The role is an axis of research, not a promise of content.

**What the step produces**: eight cards, two of them renamed to be more generic or more personal, and six cards destroyed.

## Step 4 — Fleshing out roles (p. 195-197)

Then comes modeling proper. Cohn gives five general axes, presented as valid whatever the domain:

- frequency of software use;
- level of expertise in the business domain;
- general computer comfort;
- mastery of the software being built;
- the user's general goal — comfort, or rich experience, for example.

The team discusses each card and enriches it. What is written on the cards is very concrete, and often unflattering to the user:

- **Novice Sailor**: used to online shopping, six purchases planned in the first three months; sometimes asks for a specific title, sometimes for help choosing; expects more help than in a physical bookstore.
- **Instructor**: weekly use, repetitive orders such as twenty copies of the same book, comfortable on the web but a little nervous with computers, price-sensitive, indifferent to extra options.
- **Hardcore Sailor**: not very comfortable with computers, heavy buyer of equipment but not books, knows exactly what they are looking for, and above all "Doesn't want to feel stupid while trying to use the site" (p. 196).
- **Experienced Sailor**: comfortable, one to two orders per quarter, knows sailing well but only their region, very interested in other sailors' opinions.
- **Non-Sailing Gift Buyer**: comfortable, non-sailor, passing familiarity with vocabulary, looking for a specific book or a book on a theme.
- **Librarian**: comfortable, knows exactly what she wants, orders by ISBN rather than author or title, indifferent to options, few but large orders.
- **Administrator**: very comfortable, passing familiarity with sailing, accesses the back office daily, wants to learn fast then advanced shortcuts.
- **Report Viewer**: average comfort, mostly office software, wants highly detailed data on traffic and sales, willing to trade speed for depth.

Two things can be read in these descriptions. First, they contain **figures** (six purchases, one to two orders per quarter, twenty copies): these are not measurements, they are orders of magnitude meant to guide design. Second, several contain **negative constraints** — what the user cannot stand, what they do not want to see. "Doesn't want to feel stupid" is a design requirement just like a feature, but it is not meant to become a story.

**What the step produces**: eight cards enriched with five to six lines each, still without stories.

## Step 5 — Two personas, and a warning (p. 197-198)

The team asks Lori which roles must absolutely be satisfied for the site to succeed. Answer in three parts:

- Hardcore Sailors count for their loyalty, but buy few books;
- Experienced Sailors are numerous and buy a lot;
- the most important role is **Instructor**: an instructor can be behind hundreds of sales in the year, and Lori wants to study financial incentives for instructors who steer their students to the site.

Two personas are then written.

**Teresa** has been sailing for four years. She runs a publicly traded biotechnology company, shops online without difficulty, sails mostly in summer and will therefore use the site only in spring and summer, preparing a cruise. Very busy, she wants to save time and discover books she does not know. She is married to Tom, who does not sail but accompanied her on two Mediterranean cruises.

**Captain Ron** has been sailing for forty years and runs a sailing school in San Diego. A former high-school teacher retired for five years, a catalog customer for ten years, he is still a little intimidated by his office computer, but curious enough to try.

Then Cohn half retracts, in a sidebar that is the most useful part of the passage: "It's debatable whether it is worth adding personas to this system" (p. 198). The rule he sets is narrow — add a persona only if it helps the team reason about the stories of a critical user to satisfy — and his verdict for this project is negative: "it's probably not worth the extra effort". Teresa and Captain Ron appear in the book for the completeness of the example, not as a recommendation.

**What the step produces**: two personas explicitly presented as a debatable extra, and prioritization information — Instructor first — not yet converted into processing order.

## Step 6 — The writing workshop (p. 199)

To produce the initial list, the team holds a one- to two-hour writing workshop devoted to writing as many stories as possible. Cohn presents two possible orders of passage:

- write in any order, without worrying about the role or persona concerned;
- take a role or persona and exhaust the stories concerning them before moving to the next.

"The results should be the same with either approach" (p. 199). The team chooses the second, and starts with Teresa, because Lori said satisfying her was critical.

This choice to start with a persona does not mean Teresa is the site's main character. It is an entry point for writing, not a delivery prioritization.

**What the step produces**: a workshop method and a first working role.

## Step 7 — Teresa's stories (p. 199-202)

Twelve cards come out of this first pass. The sequence is not a functional plan; it is a conversation advancing by associations.

1. **Search** — "A user can search for books by author, title or ISBN number" (card 18.1, p. 199). Developers immediately ask whether the three criteria can be combined or whether only one can be used at a time. They leave the question open and keep writing.
2. **Book page** — view a book's detail, with examples: page count, publication date, short description (18.2, p. 200). Cohn notes there will probably be other fields, and developers will ask later, "when they're ready to code this story".
3. **Cart** — put books in a cart and buy them (18.3), remove books from the cart before finalizing (18.4), enter billing and shipping addresses plus credit card information (18.5).
4. **Reviews** — rate and review books (18.6, p. 201), justified by the fact that Teresa, with four years of sailing, does not always know which book she wants.
5. **Account** — create an account that remembers shipping and billing information (18.7), edit that information (18.8). The justification is twofold and comes from two other roles: the Non-Sailing Gift Buyer buys rarely and may not want a reusable account; additional steps at first order risk discouraging Captain Ron. Hence the explicit decision that purchase must be possible with or without an account.
6. **Wish list** — a list visible to other visitors (18.9), and the ability to put an item from a wish list into one's cart, "even someone else's" (18.10). Cohn specifies that a note is added on the card, in parentheses, so the developer knows it is their own list or someone else's.
7. **Performance** — constraint: a returning customer must find a book and complete an order in under ninety seconds (18.11, p. 202).

Card 18.11 is the chapter's most commented card, and its commentary is a methodological argument. Cohn explains that Lori chose to measure the full journey rather than a technical operation, because "Blazing fast database queries and middleware don't count for much if the user interface is so confusing to navigate that it takes a user three minutes to get to the search screen" (p. 202). He adds that this wording is better than a constraint like "Searches must complete in two seconds", and that it is generally enough to retain a few broad constraints of this kind.

**What the step produces**: eleven stories and one constraint, written from the user's point of view, with open questions left open.

## Step 8 — Captain Ron (p. 202-203)

"It becomes clear that the team is running out of stories for Teresa". Change of persona. Captain Ron knows exactly what he is looking for:

- view the history of all his past orders (18.12);
- easily reorder an item from that history (18.13);
- see the last three items viewed, with links to return to them, "even between sessions" (18.14).

Card 18.14 carries a question mark in the text itself: "the last 3 (?) items". It is a tiny detail and perhaps the most telling in the chapter: a story can be written with a number its author is not sure of, as long as that number will be settled before development.

**What the step produces**: three additional stories, and the demonstration that a change of persona restarts production.

## Step 9 — Novice Sailor (p. 203)

"The needs of a Novice Sailor largely overlap those of Teresa and Captain Ron." A single addition: see the company's recommendations by theme (18.15). The workshop does not seek to produce original stories per role; it notes the gap, not the difference.

## Step 10 — Non-Sailing Gift Buyer (p. 204)

The team discusses the difficulty, for a gift buyer, of finding another person's wish list. The discussion drifts toward design solutions and toward fields to use for search — until the reminder that "design discussions should be saved for later" (p. 204). Design is abandoned, the story is written: easily find other users' wish lists (18.16).

Then gift wrapping (18.17) and a personalized message on a gift card (18.18).

**What the step produces**: three stories, and a clear example of drift stopped along the way. The trigger for stopping is not an abstract principle, it is the memory of an already stated rule.

## Step 11 — Report Viewer (p. 204-205)

Lori wants reports on purchases and traffic. She has not yet thought about their content. The team therefore writes a **placeholding story** (placeholder), intended only not to forget that there are reports to develop: view reports on daily purchases by category, traffic, best and worst sales (18.19). Content will be decided later.

The text attributes this card to developers, then, two sentences later, to Lori — "For now she writes Story Card 18.19". It is an editorial inconsistency, not information about everyone's role; note it as such.

Then security: reports are sensitive, they will not be accessible from the public site, and only certain people in the company should access them. Two possible readings — single access to all reports, or partial access depending on the report. Developers do not ask the question now; Lori writes an authentication constraint (18.20).

Then a second constraint, of a different nature: orders placed on the site must land in the **same database** as phone orders (18.21). It is an architecture constraint, written on a story card by the customer.

**What the step produces**: a deliberately empty story, an ambiguous security constraint and an integration constraint.

## Step 12 — Administrator (p. 205-206)

The administration role produces five cards: add a book (18.22), approve or reject reviews before publication (18.23), delete a book (18.24), edit the information for an existing book (18.25).

The sequence is mechanical and Cohn says so: it is the add story that recalls deletion and editing — because erroneous information may have been entered at creation. None of these cards is derived from a data model; they come from an association of ideas controlled by the customer.

## Step 13 — Closing the list (p. 206-207)

"By now Lori is starting to run out of stories." The pace changes: the first cards came instantly, now you have to search. Cohn draws the passage's central argument:

- the project being incremental and iterative, "it's not important that she think of every story right up front";
- but Lori wants a preliminary estimate of total duration, so the team wants to go as far as possible without spending unreasonable time on it;
- a story discovered later can enter the release if approximately the same amount of work leaves it.

Developers explicitly ask Lori whether stories were forgotten. One comes out, bigger than the others: view the status of recent orders and, if the order has not shipped, add or remove books, change delivery method, delivery address and credit card (18.26). This is the story that answers the fourth need Lori expressed at the first meeting, and it arrives only at the end.

Last constraint: the system must support up to fifty simultaneous users at peak (18.27), with the precision that scaling needs are not huge.

**What the step produces**: twenty-seven numbered cards, including three constraints (18.11, 18.21, 18.27) and one placeholding story (18.19).

## What the example shows about story size

Each card fits in one or two sentences. None exceeds three lines in the book's layout. The biggest — cart, order, account, editing an unshipped order — remain at a single main verb and a single object.

This size is not an accident of writing, it follows from the schedule constraint: thirty days, scope limited to books, an estimate to produce. But Cohn nowhere presents these cards as needing further slicing, nor does he measure them. Chapter 19 does that.

Two cards are visibly bigger than the others and are not sliced in this chapter: 18.5 (addresses and credit card, with everything that implies for validation) and 18.26 (view, then edit an unshipped order, across four different attributes). The example leaves them whole. Nothing in the text justifies this choice — except that slicing is not the chapter's subject.

## What the example shows about the level of detail

What appears on a card, at this stage:

- an actor, often generic ("a user", "an administrator");
- an action in the active voice;
- sometimes a data example (page count, publication date);
- sometimes a one-clause justification;
- a note in parentheses when a detail risks being misread by the developer;
- a number.

What does not appear:

- no acceptance criteria — they arrive in chapter 21;
- no estimates — chapter 19;
- no priority, no delivery order;
- no screen, no form field, no data model;
- no definition of "ready";
- no standardized format: cards start with "A user can…", "An administrator can…", "The system must…", "Orders made on the website have to…". Cohn does not impose the "As a… I want… so that…" formula here.

Open questions are kept as open questions, and this is explicit in three places: multi-criteria search (p. 199), book page fields (p. 200), scope of report access rights (p. 205). In each case, the decision is deferred to the moment it will be needed — at coding for the book page, never for the other two.

## The sequence, on one page

1. Frame the project: thirty days, books only (p. 191).
2. Name an internal proxy customer, Lori (p. 191-192).
3. Listen to intentions without clarifying them (p. 192).
4. Produce twelve role cards without filtering (p. 192).
5. Merge by cost, not by model truth; rename to broaden or personalize (p. 193-195).
6. Enrich the eight remaining roles on five axes (p. 195-197).
7. Add personas reluctantly, and only for a critical role (p. 197-198).
8. Hold a one- to two-hour workshop, role by role (p. 199).
9. Write cards, leave open questions open (p. 199-206).
10. Close when the customer stalls, accepting incompleteness (p. 206-207).

## What the book asserts without proving

- **That the two workshop orders give the same result.** "The results should be the same with either approach" (p. 199) is an assertion, without comparison, observation or nuance about cases where role-by-role order might impoverish the list.
- **That personas are not worth the effort here.** The judgment is posed, then immediately contradicted by including the two personas in the book. Cohn accepts the contradiction, but provides no observable criterion to decide in a project other than this one.
- **That broad constraints suffice.** "it is usually sufficient to pick a few broad ones like this story" (p. 202) — no data on what is missed when you measure only the full journey.
- **That incompleteness of the list is harmless.** The argument rests on the promise that a story added later will push out equivalent work from the release. It is a management rule, not a mechanism: nothing says what happens when the customer adds without wanting to remove.
- **That role-card figures are reliable.** Six purchases in three months, one to two orders per quarter, twenty copies: they come from Lori, who has "researched the market" (p. 192). The book discusses neither their source nor their precision, although they guide design.
- **That the choice of roles is complete.** Eight roles retained out of twelve, and two of them — Hardcore Sailor and Librarian — produce no card in chapter 18. The book does not comment on this gap and does not say whether to worry about it.

## What an agent can conclude, and what it cannot

**What it can conclude:**

1. A role list is worked by **subtraction**: produce broadly, tear up, rename. The merge criterion is the cost of an extra role, not the reality of the distinction.
2. A role without stories is not an error. It can be kept for later use, or to cover a need expressed by management.
3. Internal roles (administration, reporting) are worth cards just like customers, and are discovered at the same time.
4. A story can remain at one or two sentences at this stage, with an example, a short justification and a number. What is missing is deferred, not omitted.
5. Open questions are noted and left open; the card does not have to be complete to be useful. Three explicit examples in the chapter.
6. A story can be a simple bookmark: 18.19 exists not to forget a subject, not to describe a feature.
7. A non-functional constraint goes on a story card, marked as a constraint, and formulated from the user journey point of view when possible.
8. The workshop stops when the customer stalls, not when the list is exhausted — provided an estimate is requested behind it.
9. Personas are optional and must be justified by a critical role to satisfy.
10. Parenthetical notes on a card serve to prevent misreading by the developer, not to specify.

**What it cannot conclude:**

1. **That stories must be written as "A user can…".** The example uses this form, but nothing in these two chapters makes it a rule; the format question is handled elsewhere.
2. **That a role must always be modeled by a card.** Cohn describes what this team did, not a mandatory protocol.
3. **That twenty-seven stories suffice for an e-commerce site.** The example is deliberately small, and the book does not claim exhaustiveness.
4. **That an agent can produce this list alone.** Here, cards are written by the customer, in the presence of developers, with oral debate on each merge. An agent with no available customer cannot simulate this step: it can at best propose a list to validate.
5. **That the observed level of detail is right for all projects.** Cohn justifies it by a thirty-day schedule and a restricted scope; he does not generalize.
6. **That the cards are ready to enter development.** At the end of chapter 18, nothing is estimated, nothing is prioritized, no test exists. An agent taking these twenty-seven cards for a coding-ready backlog would confuse the middle of the example with its end.
7. **That slicing is settled.** Two visibly big stories remain whole, and the chapter does not say why. The answer is in chapter 19 — and it will not be a catalog of recipes.

## Provenance note

Chapters 17 and 18, printed pages 189-208 (PDF 212-231). Figures 17.1 and 17.2 are images absent from extraction; their named content is taken up in the prose. Story cards are boxed in the book and appear in extracted text after the prose introducing them, which makes it possible to number them unambiguously. The export watermark has been removed from quotations. Card numbering runs from 18.1 to 18.27 without interruption.
