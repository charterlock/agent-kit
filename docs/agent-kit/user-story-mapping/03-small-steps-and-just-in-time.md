# Small steps and just-in-time — the slicing move

Chapter 4 (p. 51-66) and chapters 16-17 (p. 217-246). Chapter 4 explains **in what order** to slice in order to hit a date; chapter 16 gives **the recipe** of the workshop where slicing is decided; chapter 17 forbids breaking everything down in advance.

## 1. Slicing is not building in pieces

Patton opposes two strategies with a painter's metaphor (p. 59-61).

**Incremental** — the bricklayer's strategy: paint one part perfectly, then the next. It assumes the vision is right and the parts are as well defined as bricks. In software, it produces Kniberg's diagram: wheels, then chassis, then body (p. 45).

**Iterative** — da Vinci's strategy: sketch the whole composition, then add color and form while correcting along the way (p. 61).

> "Even da Vinci would probably acknowledge that his vision wasn't perfect, and that he'd learn something as he was creating the painting." (p. 61)

The conclusion is not "be iterative". It is that slicing must produce pieces **evaluable in context**, which requires crossing the system early.

### The functional walking skeleton

Three slices, three goals (p. 55):

| Slice | What it crosses | What it teaches |
|---|---|---|
| 1 | the whole feature, end to end | technical risks: performance, scale, integration |
| 2 | thickens the feature | "predictably unpredictables": what we had not planned for |
| 3 | refines and polishes | perceived quality, finishing touches |

> "I call this first slice a functional walking skeleton—a term I borrowed from Alistair Cockburn." (p. 55)

Patton notes the synonyms heard: *steel thread*, *tracer bullet*.

**Hard rule**:

> "Each of these slices isn't a release to customers and users: it's a milestone the team members will use to stop and take stock of where they are." (p. 56)

A technical slice is not a release. Confusing it with a product delivery leads to showing users something unusable — what the book explicitly calls an embarrassment (p. 56).

## 2. The budget, not the plan

> "The best estimates come from developers who really understand what they're estimating." (p. 53)

And the corollary, which justifies fine slicing:

> "The more frequently you measure, the better you get at predicting." (p. 57)

The initial estimate is treated as a **budget** that you spend and monitor piece by piece (p. 57). If the team has consumed half the budget for a third of the work, it can borrow from another feature, reduce without losing the essentials, or renegotiate expectations — but it knows (p. 57).

**Consequence for slicing**: small pieces give measurement points. Big pieces give only a late variance, when nothing can be adjusted anymore.

### Slice by risk, not by logical order

> "When slicing out a development strategy, they'll look to tackle the things that may blow their budget as early as possible. Those are the risky things." (p. 57)

Chris Shinkle's sidebar (p. 58-59) adds a concrete move: include **Risk Stories** on the map alongside activities and tasks, and track a *risk burndown* in addition to the *feature burndown*. The team gained predictability because the learning work was finally visible.

**Test**: a map that contains only features announces a date it will not meet — it ignores uncertainty-reduction work.

## 3. The story workshop: the recipe

Chapter 16 gives the most operational procedure in the book (p. 220-221, summarized in a box).

**Before**: announce which stories will be worked on, let people sign up rather than summoning them (p. 220).

**Size**: three to five people. "Dinner conversation–sized" (p. 220).

**Roles**: someone who understands users and the interface; one or two developers who know the code; a tester who asks the unpleasant questions (p. 220).

**Content of the conversation** (p. 220-221):

- who exactly the user is;
- how they would use it;
- what the interface looks like;
- how the software behaves underneath — business rules, validation;
- how it could be built, enough to predict the duration.

**Output**: acceptance criteria and how it will be demonstrated that it is done (p. 221).

### Failure signals, given by the book

> "It's not working when… No one participates—when one person describes what's required and everyone else listens." (p. 221)

Two other signals: talking only about acceptance criteria without telling who does what and why; considering no option, functional or technical (p. 221).

### Crowds don't collaborate

> "Crowds don't collaborate." (p. 225)

The problem with painful *sprint planning* is not the difficulty of the conversation, but the number of participants (p. 225). Two remedies: opt-in, and the *fishbowl* — three to five people at the board, the others observe, and whoever enters asks someone to leave (p. 226).

## 4. Split and thin

Two verbs, two distinct operations (p. 221, 227).

- **Split**: cut a story into several smaller stories.
- **Thin**: remove from a story what is not necessary, without cutting it.

Confusing the two produces tiny stories with no value. The book names them together because the workshop does both in the same conversation.

### The central discovery: acceptance criteria reveal the slicing

Patton uses his own chapter as an example (p. 227-228). The final acceptance criteria — reviewed by the author, reviewed by the editor, illustrated, indexed, glossaried — are exactly the deliverable pieces:

> "The list of smaller, cupcake-sized stories looks a lot like the acceptance criteria for the chapter." (p. 228)

> "It's the discussion of the acceptance criteria that reveals how we could break down the work into smaller parts we could create and inspect along the way." (p. 228)

**Reproducible move**: write the acceptance criteria, then check whether each of them can be a standalone story. If so, the slicing is already done — and it is aligned with what matters.

### Good-Better-Best

A three-pass *thinning* technique (p. 229-230):

| Pass | Question | Example (movie database) |
|---|---|---|
| Good enough for now | what is barely enough? | title, rating, director, genre; poster; trailer |
| Better | what improves it? | synopsis; member ratings; critic ratings; cast list |
| Best | what would make it fabulous? | alternate videos; trivia |

Two precautions: "Best" items are not requirements, they are options (p. 230); and some are sometimes **cheaper** than they look — hence the value of naming them without scheduling them.

**Use**: when a story does not fit the cycle, go back down from *better* to *good enough* rather than negotiating time (p. 232).

## 5. Asteroids: do not break everything down in advance

Chapter 17 is the anti-over-slicing rule.

> "A really bad product backlog management strategy is to break down all the big stories so they're small enough to fit into the next development cycle." (p. 240)

Result: a backlog filled with small rocks flying in all directions, and loss of the big picture (p. 240).

> "Break stories down progressively, and just in time." (p. 240)

Four moments, four goals (p. 240-241):

| Moment | Question | What gets sliced |
|---|---|---|
| Opportunity | for whom, what problem, strategic alignment | opportunities that are too big |
| Discovery | who, why, how; valuable-usable-feasible | anything that can be thrown away or postponed |
| Development strategy | where the risks are (usage and feasibility) | what teaches the most, as early as possible |
| Next cycle | what exactly are we building, how do we verify it | each story down to a single acceptance criterion |

This is the answer to the over-slicing suspicion: you only slice finely what enters the cycle, and you slice **at the moment** the conversation happens.

## 6. The map as a dashboard

Two uses during delivery (p. 233): remove finished cards to see only what remains, or mark them to see progress. And a workshop use: draw a **mini-map** of the user's three or four steps, then stick acceptance criteria on it as the discussion unfolds (p. 234).

The Obama 2012 campaign example (p. 234-237) shows why: two cultures in the same room, tools decision-makers will never open, and a wall of post-its serving as a bridge. The map is not a documentation artifact; it is a conversation aid.

## 7. What these chapters forbid

| Move | Why | Page |
|---|---|---|
| Slice the whole backlog into 3-day stories | Loss of the big picture, unnecessary complexity | p. 240 |
| Release the walking skeleton to users | It is an internal milestone, not a release | p. 56 |
| Treat an estimate as a commitment | It is a budget to spend and measure | p. 57 |
| Slice without a developer or a tester | Slicing is decided on the real code | p. 220 |
| Slice in a plenary meeting | Crowds don't collaborate | p. 225 |
| Cut a story without writing its acceptance criteria | Criteria are the raw material of slicing | p. 228 |
| Use "Best" as a requirement | They are options, not scope | p. 230 |

## 8. What these chapters leave open

- **Which criterion to choose between two valid slicings?** The book proposes risk, evaluability and value; it gives no order of priority among the three.
- **How many vertical slices before the first release?** No number.
- **How to slice a story that has only one acceptance criterion?** Case not covered: it may be a sign that it is already the right size.
