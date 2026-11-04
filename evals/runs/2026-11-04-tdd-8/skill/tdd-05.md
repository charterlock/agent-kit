# Where the feature starts — outside-in, UI to persistence

## The short answer

You do **not** start at the UI component, and you do **not** start at the domain model or the persistence layer. You start at the **outside**, with an acceptance test written in the language of the business, and you let that test pull the design down through the layers.

Two cases (decision tree, p. 43):

- **Nothing exists yet** (no deployable system, no end-to-end path) → the **WALKING SKELETON** comes first: the thinnest real slice, *built, deployed and automatically tested*, through every layer it will eventually need. Its purpose is not to deliver the feature; it is to prove the whole chain is real and to give you a place to hang the acceptance test.
- **The system already runs** → the **red acceptance test** comes first. If you cannot say what "done" means, then writing that test *is* the act of defining "done" — not a specification document.

In both cases the first artefact is a **failing test that a business person could read**, not production code.

## What the first thing looks like

### 1. The acceptance test (business vocabulary only)

One test per **feature**, not per screen and not per method. Simplest success case first — failure cases give poor feedback and demoralise (p. 41). It must not name a table, an endpoint, a CSS selector, a controller or a JSON payload: if it does, it is testing infrastructure, not the feature.

Example, feature *"a customer can order a book that is in stock"*:

```
given a customer "Ada" and a book "GOOS" with 3 copies in stock
when  Ada orders 2 copies of "GOOS"
then  Ada's order is accepted
and   the book "GOOS" has 1 copy in stock
```

Names to avoid at this level: `orders_table`, `POST /orders`, `OrderController`, `#confirm-button`. Names to keep: customer, order, copy, in stock, accepted. That vocabulary survives a change of framework, database or transport; that is exactly why it belongs in the acceptance test.

Written as the test you would like to read in six months, then **run it and read the failure message**. A red for an unexpected reason means the test does not yet express what you think it does — fix the test before moving on (p. 42).

### 2. First build: the walking skeleton

The first *runnable* thing is a single narrow path through the real system, end to end, with the real build, the real deployment and real automated execution of the test — not a mock of the stack, not "the integration later". Concretely, for the example: one screen (or one command), one entry point, one application call, one domain operation, one real write and one real read back, deployed, with the acceptance test driving it.

The skeleton is deliberately dumb. It may hard-code the answer for the single test case; that is allowed because it exists to prove the path, not to be correct. What it must prove is that UI → application → domain → persistence works **for real**, in one build, before any layer gets interesting.

Refusals at this stage, stated plainly:

- "Let's build the data model and the persistence layer first, it's simpler" → refused. Descending from inputs to outputs is the rule; the reverse produces functionality nobody asked for, validated by the wrong feedback (p. 43, 107).
- "We'll do the acceptance test once the UI exists" → refused. The test defines "done"; written afterwards it only describes what was built (p. 39-40).
- "We'll see integration at the end" → that is the cost the skeleton exists to remove (p. 33).
- "Let's mock the payment provider to get started" → you do not mock types you do not own; write a thin adapter behind an interface you own (p. 69).

### 3. Descent order (who gets written next)

Once the skeleton is deployed and the acceptance test is red **for the right reason**, descend in this order and no other:

**external events → boundary objects → intermediate layers → domain model → output objects** (p. 43).

Translated to this feature:

1. **Boundary object** — the thing that receives the external event first (the driving adapter: the screen's action handler, the HTTP handler, the CLI command). Start here, not in the domain.
2. **Its first collaborator** — discovered from the conversation the boundary object needs to have, not from an existing class diagram. If the collaborator does not exist, *bud off*: extract the interface the caller actually needs, then implement it (p. 59).
3. **Application service / intermediate layers** — orchestration, one message at a time.
4. **Domain model** — order, stock, the invariant "you cannot order more copies than are in stock". This is where the interesting logic lands, and it lands *last*, because now you know what shape it must have.
5. **Output objects / driven adapters** — the repository or gateway, behind an interface the domain owns. Persistence is a detail reached at the end of the descent, not the starting point.

### 4. The unit cycles inside

Each step down is one small `tdd-by-example` loop: a failing unit test, the smallest green, duplication removed. A unit test never replaces the acceptance test, and the acceptance test never replaces a unit test — one drives progress, the other shapes the design (p. 40).

Mocks only at the boundaries, and only on peers you own:

- a **DEPENDENCY** (indispensable, no safe default) is passed through the constructor;
- a **NOTIFICATION** (one-way, returns nothing, does not call back, does not throw) may default to an empty implementation;
- a **third-party type** gets an adapter and is never mocked;
- never mock the internals of the object under test — only its peers (p. 53, 58, 69).

### 5. Progress and the design signals

After each unit cycle, **re-run the acceptance test**. If it moves forward, keep descending. If it does not, a unit test (or a whole collaborator) is missing — go back down, do not patch the assertion.

Expected design signals on a UI-to-persistence feature, and the refactor each demands:

| Signal | Response |
|---|---|
| The boundary object starts doing domain decisions | Push the decision into the domain object; the boundary only translates |
| A unit test needs a concrete class mocked | Extract the interface from the caller's real need, not from the class's methods (p. 235-237) |
| The constructor accumulates arguments | Group the co-used / same-lifetime ones into a concept (p. 238-240) |
| One method both decides and logs/notifies | Split: notification for the side effect, domain for the decision (p. 234) |
| The test is hard to write | Treat it as a design defect and refactor *before* continuing — the workaround hides the feedback (p. 44, 229) |

### 6. When it is done

Done means two things together, not one (p. 41):

- the acceptance test is **green**;
- the **list of remaining cases** noted along the way is **empty or explicitly abandoned**.

That list is kept from the first minute: "out of stock", "unknown customer", "order quantity zero", "two customers order the last copy concurrently". A feature that "looks like it works" while the list is non-empty is not done. Then, and only then, the acceptance test moves into the regression suite (p. 40) — a new acceptance test is red and measures progress; a green one only ever goes red again by regression.

If no deployable environment exists and a genuine end-to-end acceptance test is impossible, say so explicitly as **debt**, and name the risk that nothing else covers: the skeleton is exactly what would have caught "the layers do not actually talk to each other" (p. 32-33).

## The one-line version

Start with a business-language acceptance test that goes red for the right reason; if the system is not yet real end to end, first make the thinnest real slice of it deploy and run under that test; then descend from the entry point toward persistence, one small unit cycle at a time, listening to each test as design feedback.
