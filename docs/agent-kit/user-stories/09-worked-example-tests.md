# Worked example — estimation and acceptance tests (chapters 19-21)

Third and final act of the worked example. The first produced roles (ch. 17), the second stories (ch. 18); this one puts numbers on them, orders them within a deadline, then writes what will make it possible to say they are done. The sequence is continuous and each step consumes the previous one's output: **27 stories → 31 estimated cards → 15½ points planned over two iterations → 45 acceptance tests**.

This last figure is the most interesting of the lot, and also the one the book highlights least: it does not comment on its own total. It merely unfolds the tests, story by story. It is precisely this unfolding that makes chapter 21 useful — there you see what an acceptance test written by a customer looks like, with its strengths and blind spots.

Pagination markers: printed pages 209-230.

---

## Where things stand

Lori is customer and decision-maker; Rafe, Jay and Maria program; 27 stories come out of the workshop; the boss wants a site in thirty days; the story point is worth one ideal programming day.

The book opens with a capacity statement, not a content statement: "there is probably more work than can be completed in those thirty days" (p. 209). Everything that follows — estimation, prioritization, plan — flows from this sentence. Estimation is not there to be right, it is there to make the trade-off possible.

---

## Chapter 19 — Estimating the stories

### Starting point: 27 stories, a deadline

The workshop left 27 stories, listed in table 19.1 (p. 209-210). Their level is deliberately heterogeneous: some fit in one sentence and will be tested in an hour ("A user can remove books from her cart before completing an order"), others mix several features ("A user can rate and review books"), still others are constraints disguised as stories ("The system must support peak usage of up to 50 concurrent users").

Two details announce what follows. First, one story keeps an unresolved question mark: "The site always tells a shopper what the last 3 (?) items she viewed are" (p. 210). The "(?)" is in the card, nobody lifts it, and the story is estimated as is at one point. A card does not need to be complete to be estimatable; it needs to be understood by those estimating it. Second, three stories are written as system quality criteria and not as user actions: the 90-second deadline, the order database shared with the phone, the load of 50 users. The book will treat them separately.

### The first story: one question, two cards

The team does not start with the simplest story but with the first on the list — search by author, title or ISBN. This choice is explicitly contingent: "It isn't necessary to start with the first story in this list" (p. 210). There is therefore no canonical estimation order.

The question put to Lori is concrete: do we search all three fields at once, or one field at a time? The answer has a direct impact on the figure, so it is asked before voting. Lori answers "both": a simple mode where the entered value searches author and title, and an advanced screen where fields combine.

The team concludes the story is not big for all that, but the cut is so clean it is worth it. The original story is destroyed and replaced by two cards (p. 211):

- **Story Card 19.1** — simple search, one word or phrase, in author and title.
- **Story Card 19.2** — search by any combination of author, title and ISBN.

The slicing motive here is neither size nor risk: it is **separability**. Two behaviors the customer may want in either order become two cards they can order. It is the same logic as "slice the cake", applied at estimation time rather than writing time.

### The estimation session: who talks, who votes

The mechanics (p. 211) explain the quality of the figures. Three programmers isolate themselves with Lori, the cards and "a few dozen blank cards". They discuss the card, ask Lori questions, then each writes their estimate on a slip. All slips are turned over **at the same time**. First round on simple search: Rafe 1, Jay ½, Maria 2.

Then discussion. Maria justifies her 2: a search engine must be chosen, integrated, and only then the screens written. Jay replies he already knows the options and the direction, hence his ½. New round: 1, 1, 1. Jay went up, Maria went down; nobody was averaged.

The book draws from the scene two rules on the customer's place, harsher than the rest of the chapter.

1. **Lori does not vote.** "Since Lori isn't a programmer on the project, she isn't allowed to estimate" (p. 212). Her presence serves to answer, not to score.
2. **Lori does not react.** "She's not allowed to gasp or otherwise express shock at an estimate" (p. 212). A reaction crushes the next estimate.

An exception is provided, and it is instructive: if a figure reveals a misunderstanding — too high or too low — Lori can reframe. The example given is a disagreement on the **what**, not the **how much**: "I can see how that might be ten story points as you're describing it but I think I'm asking for something much, much simpler. All I really want is …" (p. 212). The customer contests understanding, never competence.

### Advanced search: independence is not free

On Story Card 19.2, first round: Rafe 2, Jay 1, Maria 2. Rafe finds advanced search longer because there are more fields to cover. Jay objects that if simple search is already coded, the addition will be marginal. Maria then raises the point that matters: **the stories are independent and the order is unknown** (p. 212). You therefore cannot count on work already done in another story.

Lori decides in her own way: she leans toward doing simple search first, but will decide only once both costs are known. That is exactly the purpose of the previous slicing — the card exists only to be ordered.

After one or two more rounds, everyone agrees on **1 point** for advanced search, acknowledging it requires a little more work than simple search. The figure therefore measures not a quantity of work but a shared order of magnitude. Two cards of unequal work are each worth 1 point; that is accepted.

### Rating and reviewing: slicing for risk reasons

The following stories are estimated without difficulty and without slicing: viewing book details (1), cart and purchase (1), removing a book from the cart (½), entering addresses and card (2). Table 19.3 (p. 213) records the list building up.

Then comes "A user can rate and review books", and the regime changes. Before voting, programmers discuss: rating does not seem hard, reviewing does. You need an input screen, perhaps a preview, and above all unanswered questions — plain text or HTML? can you rate a book you did not buy?

The book does not say these questions are settled on the spot. It says the story is **cut** because reviewing is much heavier than rating. Two cards (p. 213):

- **Story Card 19.3** — rate a book from 1 to 5, without having to buy it. **2 points.**
- **Story Card 19.4** — write a review, with preview before sending, without obligation to buy. **4 points.**

Both open questions are closed along the way, not by an architecture decision but by a product decision written into the card: no need to have bought the book, and preview is included. It is the chapter's typical move: **conversation closes the gaps, the card records the closure, the figure follows**.

Immediately afterward, the team thinks about the review moderation story. They hesitate between two implementations — simple accept/reject, or rejection with reason and notification to the author — and bet that Lori will want nothing complicated. **2 points** (p. 214), without Lori being cited as having decided. It is the only place in the chapter where an estimate rests on a supposition about the customer's intent rather than their answer.

### Accounts: slicing to prioritize more finely

Account creation is estimated at **2 points** without notable discussion (p. 214).

Account editing, on the other hand, is sliced — and the stated motive is not technical. "Splitting a story like this one is frequently a good idea because it allows more flexibility during release planning and it allows the customer to prioritize work at a much finer level" (p. 214). The example is given right after: Lori may judge changing her credit card critical but accept waiting a few iterations to change her addresses.

Hence (p. 214):

- **Story Card 19.5** — edit saved credit card. **½ point.**
- **Story Card 19.6** — edit shipping and billing addresses. **1 point.**

This is the third slicing justification encountered in three pages, and each is different: separability (search), size and risk (reviews), **prioritization granularity** (account). The book does not name them as a catalog; they can be read in the examples.

### The last cards: reword, slice, score zero

Three special cases close the chapter (p. 215).

**The vague story is reworded, not sliced.** "A user, especially a Non-Sailing Gift Buyer, can easily find the wish lists of other users" does not say how to search. Questioned, Lori specifies enough to rewrite the card: search for a wish list **by owner name and by state** (Story Card 19.7, 1 point). The vagueness was not in the need, but in the wording.

**The double story is sliced in two.** "A user can check the status of her recent orders. If an order hasn't shipped, she can add or remove books, change the shipping method, the delivery address and the credit card" contains two things: viewing, and editing. Hence viewing (Story Card 19.8, ½ point) and editing an unshipped order (Story Card 19.9, 1 point).

**Constraints are scored zero.** "As constraints they influence other stories but do not require any specific coding themselves" (p. 216). The three concerned — 90 seconds, shared order database, 50 users — receive **0 points**. The book does not discuss this convention further. It will have a visible consequence in chapter 21, which I come back to below.

### What chapter 19 produces

At the exit, 31 cards, for a total of **42 points** (table 19.4, p. 216-217). The move from 27 to 31 comes from four slicings: search (+1), rating/reviews (+1), account editing (+1), order tracking/editing (+1). One story was reworded without being sliced.

The distribution of figures is very uneven, and that is a result in itself:

| Estimate | Number of cards | Examples |
|---|---|---|
| ½ point | 8 | remove from cart, edit card, delete a book |
| 1 point | 11 | simple search, book detail, order history |
| 2 points | 6 | purchase, account creation, rating, review moderation |
| 4 points | 2 | writing a review, recommendations |
| 8 points | 1 | sales reports |
| 0 points | 3 | the three constraints |

Three things the step produces, beyond the figures:

1. **A shared vocabulary.** The point is worth one ideal day, but the team already knows an ideal day costs two to three real days (observed in chapter 20). The figure is therefore a unit of comparison, not a duration.
2. **Orderable cards.** Each slicing produced cards Lori can rank independently of one another.
3. **An enforceable total.** 42 points against an estimated capacity of 16: the prioritization discussion can begin, and it will be a discussion of sacrifice, not goodwill.

The book nowhere says these 42 points are right. It says they are the input to the plan.

---

## Chapter 20 — The release plan

### The four steps

The chapter fits in one page of method and two pages of application. Four steps (p. 219): choose an iteration length; estimate velocity; prioritize stories; distribute them over one or more iterations. Nothing more — the release plan is not a Gantt diagram, it is a distribution of a subset of cards over two columns.

### Velocity: a reasoned bet

Two weeks per iteration, because the site must be delivered in four weeks, which leaves exactly two iterations (p. 219). Note in passing that chapter 19 spoke of thirty days and this one of four weeks; the book does not note the discrepancy, and I have nothing to settle it.

The velocity calculation is the chapter's most fragile and most honest passage. The project resembles no previous site: impossible to start from a historical velocity. One point was worth one ideal day; the team finds that an ideal day costs **two to three real days**. Ten days per iteration, two programmers, hence twenty programmer-days: therefore a range of **7 to 10 points** per iteration, and **8** retained for the first, cautiously (p. 219).

The calculation is consistent: twenty real days divided by two and a half give eight. But the team has no measurement — it turns an intuition into a range, then a range into a single number. The book accepts it: "they'll need to take an educated guess" (p. 219).

A detail the chapter lets pass: Jay took part in estimation but will not develop the site (p. 219). The figures therefore come partly from someone who will not do the work. The book does not comment on this effect, although it has just insisted that only programmers estimate.

### Prioritizing: four stacks

Lori ranks the cards into four stacks — Must Have, Should Have, Could Have, Won't Have (p. 220). The main criterion is business value; cost comes in as a corrector: "Occasionally, highly desired stories become less desirable when their cost (the estimates) are considered" (p. 220).

The retained must-haves (table 20.1, p. 220) total **9 points**. They sketch a minimal but consistent site: search, add to cart, remove, buy, create an account, share the phone order database, administer the catalog (add, delete, edit), hold 50 users.

The added should-haves (table 20.2, p. 221) total **6½ points**: advanced search (1), card editing (½), address editing (1), recommendations (4). Total 15½, "close enough" to the 16 points of capacity over two iterations (p. 221).

What does not get in deserves listing, because it is half of the prioritization work: rating and reviews, wish lists, order history, reorder, recently viewed items, gift wrapping, gift card, sales reports and report authentication, the 90-second constraint. That is 26½ points left aside. The delivered site will allow neither rating a book nor putting it on a wish list.

### The final plan

Table 20.3 (p. 221-222) distributes the cards over two columns. PDF extraction flattened the columns and row-by-row pairings are not reliable; however the totals reconstruct unambiguously from the estimates in table 19.4:

| Iteration | Content | Points |
|---|---|---|
| 1 | simple search, cart, removal, purchase, shared database, account, delete a book, 50 users | **7** |
| 2 | edit a book, advanced search, edit card, edit addresses, recommendations, add a book | **8½** |

The first iteration is deliberately below estimated velocity (7 against 8), leaving margin to absorb calibration error. The second goes to 8½, above it. The book comments on neither.

The execution regime is specified in one sentence that counts more than the table: "Maria and Rafe will do their best to complete the work planned for the first iteration. If they do well, they'll work with Lori to move a new story or two up into the first iteration. If they get behind, they'll work with Lori to move a story or two from the first iteration to the second" (p. 221).

In other words: **the plan is a forecast, not a commitment**, and any adjustment goes back through the customer. The plan is published as is in the organization ("communicated to the rest of the organization that way", p. 221) — the organization therefore knows it is reading a forecast.

---

## Chapter 21 — Acceptance tests

This is the book's most concrete chapter, and the only one where real acceptance tests are seen, written by a customer, on a dated project.

### Who writes the tests

Three sentences open the chapter and set the whole frame (p. 223):

> "The acceptance tests for a story are used to determine whether the story is completed to the point where the customer can accept that part of the software as complete. This means that the customer is responsible for specifying the tests."

Then two nuances that, in practice, decide everything. The customer is often helped by a tester assigned to the project; here, no dedicated tester, "Lori enlists the help of Maria and Rafe" (p. 223) — the tests are written by three. And the benefit is not only the list: "beyond generating a list of acceptance tests, it leads to further conversations between Lori and the programmers" (p. 223). The session is a conversation device, not a documentation step.

On the physical medium, the book stays faithful to the card: Lori writes the tests **on the back of the story card**. The gesture is visible once, on the load constraint (p. 229).

### Scope: tests follow the plan, not the backlog

A structural point that is never stated but jumps out when comparing the two chapters: chapter 21 tests **only** the cards in the release plan. The 31 estimated cards are not covered; all 14 planned cards are, without exception, including the two zero-point constraints.

Direct consequence: no tests for rating, reviews, wish list, order history, reorder, gift wrapping, sales reports. These stories exist, are numbered, and have no test. It is not an oversight: they are not in the release.

Another consequence, subtler: the 90-second constraint is at 0 points, is neither must nor should, and **therefore has no test**. The other two 0-point constraints are in the release and each receive a test. Zero in estimation does not exempt from testing; prioritization decides.

Card numbering bears the trace of an incident: we go from Story Card 21.4 to 21.5 without a 21.4-bis. 21.4 was torn up during the session (see below).

### Search tests (21.1, 21.2)

**Story Card 21.1** — simple search, one word or phrase in author and title. Three tests (p. 223):

- search for a word that is surely in a title and probably not an author name — example: "navigation";
- search for a word that is surely an author name and probably not a title — example: "John";
- search for a word unlikely in both — example: "wookie".

This is the book's exact level of detail: three sentences, real data examples, no conditional wording. The principle is clear — **they test free text against two indexed fields, so they take one case per camp and one empty case**. The gaps are just as visible: none of the three statements says what is expected in return. Neither the number of results, nor the order, nor the message when there is no match. The test says what to do, not what to verify.

**Story Card 21.2** — advanced search, any combination of author, title and ISBN. Three tests (p. 224):

- author and title values that match at least one book;
- values that match no book;
- a search by ISBN.

Same economy. The third test is the only one covering the ISBN field, and it is written in six words — without specifying whether the ISBN is entered with or without dashes, nor whether it must be exact. An agent wanting to turn it into an executable scenario must invent those precisions; the book does not provide them.

### Cart tests (21.3, 21.4 → 21.5)

This is where the session produces something other than tests: a **product simplification**.

While discussing cards 21.3 (add to cart) and 21.4 (remove from cart), the team runs into two open questions: can you add an out-of-stock book to the cart? a book not yet published? No story says. The conversation handles them and the answers become tests.

Second finding: card 21.4 covers quantity brought back to zero, but **no story allows increasing quantity**. Rather than writing an additional story, the team tears up 21.4 and replaces it with 21.5, which absorbs both cases (p. 224-225).

The result is commented in a sentence that serves as a slicing criterion: "By deciding they do not need a separate story deleting an item from a shopping cart the team has both improved the usabilility of the system and avoided potential future work" (p. 225). Deleting via zero quantity is simpler to use than a "delete" button, and removes a story.

**Story Card 21.3** — four tests (p. 225):

- add an out-of-stock book to the cart; check that the user is told it will ship when available;
- add a not-yet-published book to the cart; check the same message;
- add an in-stock book to the cart;
- add a second copy of the same book; check that the counter increases.

**Story Card 21.5** — three tests (p. 225):

- change a book's quantity from 1 to 10;
- change it from 10 to 1;
- remove a book by setting quantity to 0.

Here the tests are stronger: two of the four tests of 21.3 carry an explicit expectation ("verify that the user is told…"), and the three tests of 21.5 are state transitions, hence directly verifiable. The contrast with search tests is clear and the book does not explain it — it probably comes from the conversation having already settled the expected behavior.

### Purchase tests (21.6)

Twelve tests, the chapter's largest block, for a story estimated at 2 points (p. 225-226). The prior conversation set two product rules: shipping and billing addresses can be entered separately or declared identical; the site accepts only **Visa and MasterCard**.

The tests, in the book's order:

1. enter a billing address and indicate shipping is at the same address;
2. enter two distinct addresses;
3. enter a state and a postal code from another state, check that the inconsistency is detected;
4. check that the shipping address is indeed the delivery address, not the billing address;
5. valid Visa card;
6. valid MasterCard card;
7. valid American Express card — must fail;
8. expired Visa;
9. MasterCard over its limit;
10. Visa missing digits;
11. Visa with transposed digits;
12. Visa with a totally invalid number.

This block is the chapter's most instructive, for three reasons.

**Coverage is a fan, not a path.** There is no main success scenario followed by variants; there is a list of independent cases that can be run in any order. An error case is not a branch of a journey, it is a line.

**Tests 3 and 4 encode business rules nobody had written.** State/postal code consistency and the fact that shipping follows the delivery address are decisions made during the session, not initial requirements. They now exist as tests, and only in that form.

**Test 7 is ambiguous.** "Test with a valid American Express card (fail)" (p. 226). The "(fail)" probably means the payment must be refused, but the notation is so compact that it could also be read as the test being expected to fail. It is the only place in the chapter where a one-line format leaves real uncertainty about the oracle.

What the twelve tests do not cover: authorization refusal for network reasons, timeout, double submission, taxes, shipping fees, rounding. The book does not claim to be exhaustive; it shows a level of granularity.

### Account tests (21.7, 21.8, 21.9)

**Story Card 21.7** — account creation. Only two tests (p. 226):

- you can order without creating an account;
- create an account, recall it, check that information was saved.

The first test is a **product non-regression rule** disguised as a test: it forbids turning account creation into a mandatory step. It does not test a feature, it protects a user freedom. It is the chapter's shortest test and one of the most useful.

**Story Card 21.8** — credit card editing. Four tests (p. 227):

- replace the number with an invalid number; check that the user is warned;
- enter a past expiration date; check that the change is not saved;
- change to a new valid number; check that it is saved;
- enter a future expiration date; check that it is saved.

The structure is regular: **one invalid case / one valid case, for each of the two fields**. Expectations are explicit and differentiated — warning is not the same as refusing to save, and the test distinguishes the two.

**Story Card 21.9** — address editing. Two tests (p. 227): change various parts of the shipping address, check saving; same for the billing address. It is the chapter's weakest block, and the book does not hide it: "various parts" is not a data set.

### Administration tests (21.10, 21.11, 21.12)

Three cards, three almost identical structures, and one significant difference on the third.

**Story Card 21.10** — add a book. Three tests (p. 227): an administrator can add a book; a non-administrator cannot; a book can only be added if mandatory data is present.

**Story Card 21.11** — delete a book. Three tests (p. 228): an administrator can delete; a non-administrator cannot; **delete a book then check that ongoing orders for that book will still be shipped**.

**Story Card 21.12** — edit a book. Two tests (p. 228): fields (name, author, page count…) are editable; price is editable **but a price change does not affect orders already placed, not yet billed and not yet shipped**.

The pattern of the first two blocks is a triptych returning twice identically: **nominal capability, authorization refusal, data validation**. It is probably the most reusable pattern in the whole chapter — and it comes from a security constraint, not a story.

The third tests of cards 21.11 and 21.12 are of another nature: they do not test administration, they test **history preservation** in the face of a destructive or modifying operation. Deleting a book must not cancel orders; changing a price must not rewrite the past. These two rules appear nowhere in chapters 17 to 20: they are born during the session, when someone asks "and what happens to ongoing orders?".

This is the book's strongest argument for the customer writing tests, and it is never formulated as such.

### Constraint tests (21.13, 21.14)

**Story Card 21.13** — order database shared with the phone. A single test, remarkably direct (p. 229): place an order on the site, open the phone entry database, check that the order is there. The test deliberately crosses the system boundary: it does not check that the site sent something, but that the other system, the one not modified, contains the order. It is the only way to test an integration constraint, and the book states it in one line.

**Story Card 21.14** — 50 simultaneous users. Lori turns the card over and writes herself (p. 229):

> "Test with fifty simulated users doing a variety of searches and placing orders. Ensure that no screen takes more than four seconds to display and that no orders are lost."

Three things to note. **A threshold appears for the first time**: neither the story, nor the estimate, nor the plan mentioned four seconds — the figure is produced at test-writing time, by the customer. **Two oracles, not one**: perceived latency and integrity (no lost orders), the second being the hardest to verify. And **"variety of searches and placing orders" is not a load profile**: the test is unexecutable as is without inventing a distribution, a duration and a tool. It is the clearest case where the test plays the role of a **quantified target**, not a procedure.

### The last story (21.15)

"A user can see what books we recommend on a variety of topics", 4 points. The conversation concludes it is a **static page** listing recommendations by theme, which explains the gap between estimated cost and the simplicity of the retained solution. Two tests (p. 230):

- choose a theme (navigation, cruising) and look at recommendations; check that they make sense;
- click an item in the list and check that the browser goes to the book's information page.

The first test contains an oracle that cannot be mechanized — "make sure they make sense" — and that is accepted. An acceptance test can end with a human judgment, provided the customer carries it.

### What an acceptance test looks like, here

Aggregating the chapter's 45 tests gives a fairly precise portrait of the genre:

| Trait | Observation in the chapter |
|---|---|
| Length | one line, rarely two; 3 to 12 tests per card |
| Form | imperative: "Search for…", "Verify that…", "Test with…" |
| Structure | flat list, without precondition or numbered step |
| Data | concrete when possible: "navigation", "John", "wookie", expired Visa, 1 → 10 |
| Oracle | absent, implicit or explicit depending on the case — never systematic |
| Medium | the story card, front for the story, back for the tests |
| Author | the customer, helped by programmers, during the session |

What is **not there** is just as telling: no Given/When/Then, no BDD vocabulary, no decision table, no main scenario with variants, no test identifier, no aggregate exit criterion. The book is from 2004 and one should not ask it for the grammar that would impose itself later.

Of the 45 tests, a minority states an explicit expectation. The others describe an action. The difference is not randomly distributed: the tests carrying a "verify that" are those where the conversation had just fixed the expected behavior (out-of-stock message, address consistency, non-saving of a past date, shipping of ongoing orders). Where the conversation had settled nothing, the test remains an action — and the oracle is left to the judgment of whoever runs it.

This is the chapter's main practical lesson: **the test inherits the degree of precision of the conversation that preceded it**. Writing the test does not produce precision; it reveals it.

### What the session changes in the product

Four effects, all visible in the text and none in a tracking table. **One story deleted**: removing a book is done by zero quantity, the "remove" story disappears in favor of "adjust quantity" (p. 224-225). **A payment rule tightened**: Visa and MasterCard only, American Express explicitly tested as failing (p. 225-226). **Two preservation rules discovered**: ongoing orders survive deletion of a book, a price change does not rewrite unbilled orders (p. 228). **A performance threshold created**: four seconds per screen, decided by the customer on the back of the card (p. 229).

None of these four points was in the estimate. Three will not change the figure; the fourth (four seconds) could change the architecture, and nobody puts a number on it.

---

## What the book asserts without proving

1. **That estimation with simultaneous cards converges on a right figure.** Three rounds suffice on simple search; the book does not say what happens when two estimates remain threefold apart. No data, no failure case.
2. **That the customer must neither vote nor react.** It is posed as a rule (p. 212) with a plausible argument — reaction contaminates the figure — but nothing shows what happens when the rule is broken.
3. **That velocity can be guessed.** "Educated guess", accepted, but presented as sufficient to publish a plan in the organization. No error range, no correction mechanism planned before the end of the first iteration.
4. **That the total of 42 points is a sound basis.** No feedback on this example: we do not know what the project actually cost, nor whether the 15½ points held.
5. **That tests written this way suffice to accept a story.** The book asserts the customer is responsible for specification (p. 223) and shows 45 lines; it shows neither execution, nor disagreement on a result, nor a test that had to be rewritten afterward.
6. **That conversation usefully precedes the test.** The chapter's strongest claim, supported by cases (stock, price, addresses), but still without measurement: how many tests changed the product, how many were discarded.
7. **That zero-point constraints cost nothing.** "Do not require any specific coding themselves" (p. 216). The test of 21.14 — 50 simulated users, no screen beyond four seconds — is manifestly not free to run, nor perhaps to satisfy.
8. **The consistency of the calendar.** Thirty days in chapter 19, four weeks in chapter 20, without comment.

---

## What an agent can conclude, and what it cannot

**What an agent can take as is:**

- **Estimate after slicing, never before.** The example's four slicings (search, reviews, account, order tracking) happen at estimation time, because that is when the need to order appears. An agent preparing a US must look for slicing when a card mixes two things the customer would want to be able to order separately.
- **The customer answers, the team puts numbers.** A question to the customer concerns expected behavior; it never concerns cost.
- **An acceptance test fits in one actionable line, with concrete data.** "Search for 'wookie' and check that no book comes up" is a better test than "check search". The book shows the level, not the grammar.
- **The administration triptych** — nominal capability, authorization refusal, data validation — transposes to any privileged feature.
- **Look for preservation rules.** Deleting a book, changing a price: the chapter's most useful tests were born from the question "and ongoing orders?". An agent must ask that question systematically.
- **Test scope follows the release, not the backlog.** Not writing tests for an unplanned story is not a fault.

**What an agent cannot conclude from it:**

- **That 45 tests are needed for 15½ points.** That is this example's count, on a known domain (book retail) and a team of three. No ratio is given, and the book does not claim to provide one.
- **That a test without an explicit oracle is acceptable.** The book contains many, but it does not defend them; it is an observation on the text, not a prescription. An agent producing a list of actions without a verifiable expectation takes a risk Cohn does not cover.
- **That tests must be written on the back of a card.** The medium is dated. What matters is that the test lives with the story and is written by the customer.
- **That four seconds is a reasonable threshold.** The figure is invented during the session by Lori, and the book does not justify it. Transposing it would be an invention.
- **That a zero-point constraint is free.** The example half refutes it: the load test requires a fifty-user simulation.
- **That this process produces coding-ready stories.** At the end of chapter 21, we have estimated cards, a two-iteration plan and listed tests. We have no implementation order, no interface, no data model. The book stops there, and that is consistent with its thesis: details arrive through conversation, not through the document.

**The tipping point for an agent.** Chapter 21 is usable as a **level-of-detail template**, not as a format template. What to imitate: one line per case, real data, an oracle when the rule is known, one test per input class rather than a full journey. What not to imitate: the absence of oracle on nominal cases, the "various parts" of Story Card 21.9, and the one-sentence load profile of Story Card 21.14. An agent producing executable scenarios must close these three holes — flagging it as an addition, not as fidelity to Cohn.
