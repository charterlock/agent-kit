# Where I begin: a walking skeleton, driven by one acceptance test

I start at the outside — the observable behaviour — not at the database schema and not at the domain model. The first thing I build is a **single failing end-to-end test for the thinnest possible valuable behaviour**, and then the thinnest vertical slice of code that makes it pass on a real deployment: UI → application → domain → persistence, all connected, all real, nothing faked away at the seams.

Everything else (the second field, the second use case, the validation rules, the nice-looking screen) comes after that slice is green and running in CI.

## Step 0 — pick the slice, not the layer

Before writing anything I choose **one** behaviour that:

- delivers a small but genuine piece of value to a user (not "the app boots", not "the table exists"),
- crosses every layer and integration I consider risky — auth, the DB driver, the ORM, the message broker, the framework's routing, the deploy pipeline,
- can be finished in a day or two, and
- is discussed in the users' words (e.g. *"a member can reserve a seat for a session"*), not in technical words (*"create the Reservation entity and its CRUD endpoint"*).

That choice is the real architectural decision of the first iteration: it tells me where the unknown-and-expensive parts are. If a piece of plumbing is genuinely unknown (a third-party API I've never called, a framework I've never deployed), I do a **timeboxed throwaway spike** on that one question only, delete it, and come back to the skeleton. The spike answers a question; the skeleton ships a behaviour. I never let the spike silently become the codebase.

## Step 1 — the first artefact is a failing acceptance test

I write one acceptance test, in domain language, at the outermost boundary a user actually touches:

- through the UI if the UI is real and testable (browser/component test driving the screen), or
- through the HTTP/API boundary if the UI is still a stub — with the intent that the UI test replaces it as soon as a screen exists.

The test reads like a scenario, named after the business rule, with concrete example data:

```
Scenario: a member reserves the last seat of a session
  Given session "TDD at 9am" has 1 seat left
  And Alice is a member
  When Alice reserves a seat for "TDD at 9am"
  Then Alice sees "Reservation confirmed"
  But Bob sees "No seat left" when he tries the same session
```

Two properties matter for this test:

1. **It fails for the right reason.** I run it immediately. A connection error or a 404 is not the failure I want; I want a failure that says "the behaviour is absent". If it fails for an environmental reason, I fix the environment first — otherwise I'm not doing TDD, I'm debugging infrastructure while pretending to test.
2. **It uses the real system underneath.** Real router, real database (a local/containerised instance, or the same engine in-memory if the engine is truly interchangeable), real migrations. No "mock the repository and the service and call it end-to-end". A skeleton built on mocks proves only that my mocks agree with my imagination.

## Step 2 — walk down, red to green, layer by layer

Now the double loop. The acceptance test stays red and it is the definition of done for the slice; inside it I drive the design with fast unit tests.

Roughly, top to bottom:

- **UI / transport:** the smallest route, page, or handler that can receive the input and render/return the outcome. First version may be programmed to fail (no handler wired) — that is the red. A unit test on the presenter/view-model asserts the *message* it renders, not the HTML.
- **Application layer:** one use-case function with an intention-revealing name — `reserveSeat(sessionId, memberId)` — that loads what it needs, calls the domain, and saves. Unit-tested with test doubles for the repository and clock, asserting the collaboration (who was asked what, in which order), because this layer's job is orchestration.
- **Domain:** the rule itself. Here I go proper TDD: tiny tests first, fakes or plain objects, no I/O. For a reservation this is the invariant "a seat cannot be sold twice" — and it belongs in the domain object, not in a service, not in a SQL constraint alone. This is also where I discover whether my model wants a `Reservation`, a `Seat`, or a `Session.reserve()`; I let the tests tell me, and I refactor as soon as duplication or awkwardness shows up.
- **Persistence:** a repository *interface* in the domain's terms (`findSession`, `save`), and the simplest real implementation — one table, one migration, hand-written SQL or the ORM, whichever the project already uses. I test the adapter against the real database (a few integration tests), including the concurrency-relevant path if the invariant is about contention: two reservations racing for the last seat. If that race matters, the slice is not done until a test demonstrates it is handled (unique constraint, optimistic locking, transaction — decided by evidence, not by taste).

I keep each step small: red, green, refactor, run the acceptance test again. When the acceptance test turns green, the slice is *functionally* complete.

## Step 3 — make "green" mean "shipped"

A walking skeleton that only runs on my laptop is a demo. The first iteration is not finished until the same test runs in CI against the same wiring that will run in production — migrations applied by the pipeline, configuration externalised, the app started by the real entry point. Adding that pipeline on day one is cheap; retrofitting it after ten features is not.

## What the first thing concretely looks like

A pull request touching every layer with the minimum possible content:

1. one acceptance test (the scenario above) — the spec of the slice;
2. one route/page + one handler + one view-model, unit-tested;
3. one application service function, unit-tested with doubles;
4. one domain object with the single invariant, unit-tested;
5. one repository interface, one table, one migration, one adapter, integration-tested;
6. the CI job that runs all of it.

Deliberately absent: generic base classes, an abstract `Repository<T>`, DTOs for everything, a full CRUD, pagination, styling, a domain model for concepts not yet used. Those get extracted *when the second or third slice proves they are the same thing* — not before.

## Why start here rather than bottom-up

- **The layers exist to serve a behaviour, and I don't yet know which behaviours matter.** Building the schema first freezes decisions (naming, cardinality, normalisation) made with the least information I will ever have.
- **The expensive unknowns are at the edges, not in the middle.** Integration, deployment, auth, and the framework's sharp corners are where schedules die. The skeleton forces them into week one, when they are cheap to change.
- **The acceptance test is the contract.** It survives every refactoring underneath; it is the thing the product owner can read and argue with, and the thing that tells me the feature is actually done rather than "the unit tests pass".
- **The double loop keeps the design honest.** Outside-in pressure prevents a beautiful domain model that no screen ever needs; the inner unit tests prevent a UI-shaped procedural mess with no domain in it.

So: one failing end-to-end test in business language, one real thread of code through every layer, one green pipeline. Then the second slice — and that is where the abstractions earn their place.
