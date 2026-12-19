# User Stories Applied — reading map

Working reference for agents that **prepare a US before development**: what a story is, what it is not, how to write it, when to slice it, and what makes it ready. It is the book that was missing upstream of `tdd-pair` and `outside-in-tdd`: those know what to do with a validated scenario, not how to produce it or what must appear in the story.

**Source**: Mike Cohn, *User Stories Applied for Agile Software Development*, Addison-Wesley, 2004. PDF of **291 pages**, extractable text.

**Pagination**: printed page 1 is PDF page 24. The mapping is **printed page = PDF page − 23**. Front matter uses Roman numerals (printed Roman = PDF − 1; `vii` = PDF 8). All references (`p. 75`) point to the **printed page**, never to the PDF page. The printed book has 268 pages.

## What this kit contains

| File | Chapters | Content | Pages |
|---|---|---|---|
| `01-what-is-a-story.md` | 1-2 | Three aspects of a story, where the details are, **INVEST** | 1-30 |
| `02-roles-and-gathering.md` | 3-4 | Role modeling, gathering, workshops | 31-54 |
| `03-acceptance-testing.md` | 5-6 | Customer proxies, acceptance tests | 55-74 |
| `04-guidelines-and-splitting.md` | 7-8 | Good stories, **slice the cake**, estimating | 75-96 |
| `05-estimating-and-planning.md` | 9-11 | Release, iteration, velocity | 97-132 |
| `06-what-stories-are-not.md` | 12-13 | Neither IEEE 830, nor use cases, **nor scenarios** | 133-156 |
| `07-story-smells.md` | 14-16 | Catalog of smells, Scrum, miscellaneous topics | 157-188 |
| `08-worked-example-roles-and-stories.md` | 17-18 | Worked example: roles and stories | 189-208 |
| `09-worked-example-tests.md` | 19-21 | Estimation, release plan, acceptance tests | 209-230 |
| `10-appendices.md` | A-B | XP in brief, answers to questions | 231-262 |

## The chapters and what they settle

| Ch. | Title | Question it answers | Page |
|---|---|---|---|
| 1 | An Overview | What is a story, and why three aspects? | 3 |
| 2 | Writing Stories | What is a **good** story? | 17 |
| 3 | User Role Modeling | For whom do we write, when we do not know the users? | 31 |
| 4 | Gathering Stories | How to find them without inventing them? | 43 |
| 5 | Working with User Proxies | Who plays the customer's role when they are absent? | 55 |
| 6 | Acceptance Testing | Who writes the tests, and when? | 67 |
| 7 | Guidelines for Good Stories | How to slice, combine, size? | 75 |
| 8 | Estimating User Stories | How to estimate without splitting into tasks? | 87 |
| 9 | Planning a Release | How to choose what goes into a release? | 97 |
| 10 | Planning an Iteration | How does a story become tasks? | 109 |
| 11 | Measuring Velocity | How do we know we are making progress? | 117 |
| 12 | What Stories Are Not | How is it neither a spec, nor a use case, nor a scenario? | 133 |
| 13 | Why User Stories? | What arguments, and what objections? | 145 |
| 14 | A Catalog of Story Smells | How do we recognize a bad story? | 157 |
| 15 | Using Stories with Scrum | How does it fit into Scrum? | 165 |
| 16 | Additional Topics | Non-functional requirements, UI, bugs | 177 |
| 17 | The User Roles | How does the worked example start? | 191 |
| 18 | The Stories | What do real stories look like? | 199 |
| 19 | Estimating the Stories | How do we estimate in the worked example? | 209 |
| 20 | The Release Plan | What plan comes out of it? | 219 |
| 21 | The Acceptance Tests | What do acceptance tests look like? | 223 |
| A | An Overview of XP | What is the original framework? | 233 |
| B | Answers to Questions | What does Cohn answer to common objections? | 245 |

## Where to look for what

| Concrete question | File | Page |
|---|---|---|
| "What is a story, exactly?" | `01` | 3-16 |
| "What are the criteria for a good story?" | `01` | 17-30 |
| "How much detail should go into a story?" | `01` | 5-7 |
| "Who is the customer when the user is absent?" | `02`, `03` | 31-41, 55-66 |
| "Who writes the acceptance tests?" | `03` | 67-74 |
| "How to slice an oversized story?" | `04` | 75-79 |
| "Can a story be a scenario?" | `06` | 141-143 |
| "What are story smells?" | `07` | 157-165 |
| "What to do with non-functional requirements?" | `07` | 177-179 |
| "What do real acceptance tests look like?" | `09` | 223-230 |
| "How to estimate without getting it wrong?" | `05`, `08` | 87-96, 209-218 |
| "Why stories rather than a spec?" | `06` | 145-156 |

## Four reading paths

**Agent preparing a US** — `01` (ch. 2, INVEST), `06` (ch. 12, what it is not), `07` (ch. 14, smells). This is the foundation of `/refine-us`.

**Agent that must slice** — `04` (ch. 7) first, then `08` and `09` to see slicing in action. Do not expect a catalog: the book gives one principle and criteria.

**Agent unsure about the level of detail** — `01` p. 5-7, then `06` ch. 12, then `03` ch. 6 on tests. It is the same question seen three times.

**Agent that must connect the story to development** — `03` (acceptance tests), then `04` (criteria), then `tdd-pair` and `outside-in-tdd`.

## What the book repeats

1. **A story is not a document**: a description for planning, conversations for details, tests to know when it is done (p. 4).
2. **Details arrive just in time**, not at writing time (p. 5-7).
3. **A story must be testable**, otherwise it is not a story (p. 27).
4. **The customer writes, or at least validates**; acceptance tests are their responsibility (p. 69).
5. **Slicing is vertical**: "slice the cake", not a technical layer (p. 75).
6. **A story speaks to a single user**, in the active voice, with their goal (p. 80-82).

## What this book does not provide

- **No catalog of slicing patterns.** The principle ("slice the cake"), criteria (INVEST) and smells are there; the twenty recipes are not. An agent must not pretend otherwise.
- **Nothing on BDD in the modern sense.** The book predates standardized Given/When/Then, does not discuss the *three amigos*, and relies on FIT. Scenarios exist, the ritual does not.
- **Nothing on design or code.** Estimation and planning occupy part of the book; TDD and architecture are elsewhere in the kit.
- **A dated context**: paper cards, on-site customer, colocated teams, pre-2010 Scrum. Principles survive, rituals do not.
- **No measurement.** Claims about the cost of premature detail and the value of conversation are argued, not measured.

## Place in the kit

| Question | Skill |
|---|---|
| Is this story ready to enter development? | `user-stories` (§ readiness) |
| How to slice it? | `user-stories` (§ slicing), with the validity criterion of `outside-in-tdd` |
| Which acceptance test, and when is it done? | `outside-in-tdd` |
| How to code, test by test? | `tdd-by-example` |

Cohn provides the input; GOOS and Beck provide the rest. None of the three replaces the others.

## Provenance

PDF of 291 pages, extractable text, export watermark (`ptg`, "From the Library of www.wowebook.com") removed from quotations. Figures are images and do not appear in extraction; digests describe only what the prose says about them. Tables are sometimes degraded (flattened columns, lost bullets); each file flags the cases encountered.

No full text is reproduced. Quotations are short, attributed and paginated. The source remains outside the repository.
