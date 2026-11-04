# Slow, flaky, five-assertion test: diagnose, then fix test-first

## The three symptoms are one problem

A test that is slow, intermittently red, and asserts five unrelated things is usually a **mega-test that wires five subsystems together**: it boots the app, hits a real database and a real queue, waits on a background worker, and checks the result of every collaborator at once. The slowness, the flakiness, and the incoherent assertions share a cause — the test's scope is the whole system instead of one behavior.

That matters for the fix: adding a retry, bumping a timeout, or wrapping it in `sleep(2000)` will make it green more often and make it *worse*. You would be hiding a race instead of naming it, and the five assertions would still fail together with no clue which one broke. The correct target is: one behavior per test, no real time, no real network, no shared state.

## Step 0 — Get evidence before rewriting anything

A rewrite you cannot explain is a rewrite you cannot trust. Do this first, in this order:

1. **Measure.** `pytest --durations=10`, or Jest `--verbose` with timing. Note the wall time and which phase dominates (setup, the act, the assertion).
2. **Reproduce.** Run the single test 50–100 times in isolation. Then run the whole file 50 times. Then the whole suite.
   - Fails alone, at random → time, randomness, network, or unawaited async.
   - Passes alone, fails in the suite → **shared mutable state or ordering**, not a mystery.
   - Fails more under parallel workers (`-n auto`, `--shard`) → port, temp path, or database collision.
3. **Instrument the failure.** Log the seed, the clock, the temp directory, the DB name, the worker id, and the order of calls at the point of failure. Capture 3–5 real failure traces; the pattern usually names the cause immediately.
4. **Bound it.** Use `--detectOpenHandles`, a per-test timeout, and check whether the process exits late (leaked timer/pool → also explains slowness).

Only after this do you know which of the following you are dealing with.

## Diagnosis: map each symptom to a mechanism

**Slow**

- `sleep`/`setTimeout` used to "wait for the worker" — adds constant wall time and still races.
- Real I/O in a unit test: Postgres, Redis, S3, an HTTP call to a sandbox.
- Full application bootstrap (DI container, migrations, fixture seeding) for a test that only checks pricing.
- Unbounded polling loops with a long deadline, retried network calls with backoff.
- Deliberately slow crypto (bcrypt cost, key derivation) run per test.

**Flaky ("no clear reason" — there is always a reason)**

- **Time**: `Date.now()`, `new Date()`, timezone/locale, "today", token expiry, DST.
- **Randomness**: unseeded `random`, UUIDs, generated invoice/order numbers, jitter.
- **Ordering**: a previous test left rows in the DB, a singleton keeps a cached value, `Map` iteration order assumed.
- **Async**: fire-and-forget promise, event emitted before the listener subscribed, assertion running before the write is committed.
- **Environment**: fixed port, shared temp path, parallel processes, host clock drift, container reuse.

**Five unrelated assertions**

- One failure message cannot tell you which contract broke; you get "expected 20, received 19" with no idea whether it is pricing, tax, or shipping.
- Five collaborators are pinned into one lifecycle: you cannot run only the pricing check without the mailer.
- The test cannot be parallelized, because it owns a database, a worker, and an email queue.
- It fails for five different reasons, so the "flake rate" is the union of five independent flake rates — that alone explains "sometimes".

## The fix, in order, test-first

The rule: **every change to production code is preceded by one small failing test; every change to the test structure is proven by making it fail on purpose.** No behavior is written before a test demands it.

### 1. Characterize before you cut

If the current behavior is not fully specified anywhere, write characterization tests that lock in what the system does *today* (including the weird bits). Run them green. This is your safety net; without it, "splitting the test" is an unverified rewrite.

### 2. Introduce seams for the sources of nondeterminism — one at a time, red first

Start with the clock, because it is usually the culprit and the easiest to verify. Write the test that demands the seam:

```ts
it('expires a hold 15 minutes after it is created', () => {
  const clock = new FakeClock('2026-01-01T00:00:00Z');
  const holds = new HoldService(clock);

  const hold = holds.create({ sku: 'X', qty: 1 });
  clock.advance(minutes(15));           // no real sleeping
  expect(holds.isExpired(hold)).toBe(true);
});
```

Run it: **red**, because `HoldService` currently reads `Date.now()` internally. Now make the minimal change — inject a `Clock` and default it to the system clock in production wiring. Run again: **green**, in microseconds. Repeat the same red→green cycle for the other seams, only where they actually leak:

- `IdGenerator` (invoice numbers) → `SequentialIdGenerator` in tests.
- `Mailer` / `Queue` → `RecordingMailer` / in-memory queue.
- `Repository` → in-memory implementation, or a transaction rolled back per test.
- `HttpClient` → stub at the boundary, never in the middle of the domain.

Do not inject everything reflexively. Inject the things that make the test nondeterministic or slow. Each seam is justified by a failing test that needed it.

### 3. Split the five assertions into five tests

Fix one behavior per test, and name the test for the behavior, not for the method:

```ts
describe('PlaceOrder', () => {
  it('confirms the order when stock is available', ...);
  it('prices the order from the catalog, ignoring stale cache', ...);
  it('awards loyalty points equal to 10% of the total', ...);
  it('enqueues exactly one confirmation email', ...);
  it('assigns an invoice number with the INV- prefix', ...);
});
```

Do it incrementally, keeping the suite green at every step: add the new focused test, run it, then delete the corresponding assertion from the mega-test. When the last assertion is gone, delete the mega-test.

Splitting this way is not cosmetic — it **is** most of the performance and flake fix. The pricing test now needs no database, no worker, and no mailer. The email test asserts on `RecordingMailer`'s list. The invoice test asserts on the generator.

### 4. Replace every sleep with a synchronized signal

The 1.5 s wait is not a delay, it is a race with a fixed loser sometimes. Replace:

```ts
await placeOrder(...);
await sleep(1500);                    // hope
expect(await countEmails(...)).toBe(1);
```

with an awaitable condition or event:

```ts
const order = await placeOrder(...);
await waitFor(() => mailer.sent.length === 1, { timeoutMs: 2000 });
expect(mailer.sent).toHaveLength(1);
```

`waitFor` polls a condition and fails with a clear message at the deadline; it returns as soon as the condition holds, so the happy path costs microseconds. For deterministic code, use the fake clock plus an explicit `flush()`/`drain()` on the queue. The rule: **wait on state, never on duration.** If you cannot express the condition, the production code lacks an observable completion point — add one (return the promise, expose a "processed" event), test-first.

### 5. Reclaim the speed

With the seam and split in place, most of the time is gone. The rest:

- In-memory repository or per-test transaction rollback instead of shared DB state and migrations.
- Seed only the rows the test uses; no global fixture dump.
- Boot only the slice under test, not the whole container.
- One shared, read-only expensive resource (a reused container) only if it is genuinely immutable; otherwise isolate.
- Compare before/after wall time and write both numbers down.

### 6. Prove the split is real (mutation check)

Splitting assertions is worthless if the new tests are not sensitive. For each new test, temporarily break the behavior it claims to cover — change the 10% to 9%, drop the enqueue call, remove the `INV-` prefix — and confirm **exactly that one test goes red** and the other four stay green. Restore. Any test that does not fail was decoration; delete it or fix it.

This is the test-first discipline applied to the test suite itself: a test only earns its place by failing on the defect it names.

## Before and after

```ts
// BEFORE — 1 test, real DB, real worker, real mailer, real clock, 1.5 s sleep
test('order processing works', async () => {
  const db = await connect('postgres://localhost:5432/app');
  const user = await createUser(db, { email: 'a@b.c' });
  await placeOrder(user.id, { sku: 'X', qty: 2 });
  await sleep(1500);                            // race + fixed cost
  const order = await findOrder(db, user.id);
  expect(order.status).toBe('confirmed');       // 1. lifecycle
  expect(order.total).toBe(20);                 // 2. pricing
  expect(user.loyaltyPoints).toBe(10);          // 3. loyalty
  expect(await countEmails(user.email)).toBe(1);// 4. notification
  expect(order.invoice).toMatch(/^INV-/);       // 5. numbering
});
```

After the steps above: five tests, each with a fake clock, a sequential id generator, a recording mailer, and an in-memory repository; zero sleeps; each failing for exactly one reason, in milliseconds, in any order, in parallel.

## Guardrails so it does not come back

- **Fail the suite on real time / real network in unit tests**: a lint rule or a test-time guard that throws if `sleep` or an outbound socket is used in the fast suite.
- **Randomized order and repetition in CI**: `pytest-randomly` / Jest `--randomize`, plus a nightly job that runs the suite N times to surface flakes before users do.
- **Per-test timeout**, short enough that a hang is a failure, not a slow morning.
- **One reason to fail per test** in review: if a test needs the word "and" to describe what it checks, it is two tests.
- **No retries in the fast suite.** A retry is a bug report you chose to ignore.

The diagnosis in one line: the test asserts the whole system because it runs the whole system, so it is slow by construction, flaky because it races on real time and shared state, and unreadable because it verifies five contracts at once. The fix is to name each contract in its own test, inject the clock/id/mailer/repository that made it nondeterministic, and wait on state instead of duration — each step introduced by a test that failed first.
