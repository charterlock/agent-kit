# Ready ticket template

The canonical, copy-ready shape of a **Ready** user-story ticket. A ticket written in this
shape is the single input of the standard story graph (`standard-us.md`) and of the
deterministic `/verify-us` contract (`scenarios-executables.md`).

## 1. Copy-ready block

Copy this block as-is and replace every placeholder; do not add, rename or reorder fields.

```text
US : <id> — <title>
But : <one sentence>
Exemples SBE validés (Given concret / When / Then exact, cas limites inclus) :
  S1 — Given ... When ... Then ...
  S2 — ...
Cadre d'exécution :
  test-command: <exact command for the targeted tests>
  test-path: <tests>
  src-path: <source>
Compatibilité : <promise → existing or new named test> (or "none")
Out of scope : <what this slice does not do>
Validation PO : READY par <actor>, <date>
Empreinte : sha256:<checksum of this block without this line>
```

- `US : <id> — <title>` — identifier and one-line title, stable for the whole run.
- `But : <one sentence>` — the single outcome the ticket delivers.
- `Exemples SBE validés` — concrete scenarios `S1…Sn`, each with a concrete `Given`, a
  single `When` and an exact, observable `Then`. Always cover the relevant limits:
  **empty** input, **partial / unmeasured** data, **legacy** behavior, **replay**
  (idempotent re-run) and **invalid** input.
- `Cadre d'exécution` — `test-command:` the exact targeted test command, `test-path:` the
  tests folder, `src-path:` the production source folder (or the path that must stay
  untouched for a test-only story).
- `Compatibilité` — each compatibility promise mapped to an existing or new **named test**,
  or `none`.
- `Out of scope` — what the slice explicitly excludes; the diff must not implement any of
  it (a `/verify-us` `NON-COMPLIANT` criterion, see [verify-us-contract.md](verify-us-contract.md)).
- `Validation PO` — the PO validates the ticket as **READY**, with actor and date.
- `Empreinte` — the ticket fingerprint/checksum (for example `sha256:` of the block) used
  to freeze the ticket and prove the local copy is the validated snapshot. It is distinct
  from the **acceptance-test checksum**, defined in the freeze rule (§3) and compared
  before delivery (see [verify-us-contract.md](verify-us-contract.md)).

A ticket without concrete `S1…Sn` is not ready: ask, do not invent the contract.

## 2. SBE rules

1. **Concrete values.** Every `Given`, `When` and `Then` carries real values (numbers,
   identifiers, dates, amounts), never "some data" or "a valid request".
2. **Exact `Then`.** The expected result is observable and exact: what the test asserts,
   with no subjective qualifier ("fast", "correct", "reasonable").
3. **Limits included.** The scenario list covers the limits that apply: empty, partial or
   unmeasured, legacy, replay, invalid.
4. **Named test carries `S<n>`.** Each scenario `S<n>` is linked to an executable **named
   test** whose name carries `S<n>` in `test-path` (or, optionally, a `.feature` `@S<n>`
   with its step definition); the evidence is the runner's green output, not the presence
   of the file. A scenario without an executable link is not a proof.
5. **One scenario, one behavior.** A scenario proves one behavior; a test carries its
   `S<n>` and asserts the values of the ticket's `Then`.

## 3. Freeze rule

- **READY = frozen.** Once the PO validates the ticket READY, its content and checksum
  (fingerprint) are frozen.
- **Checksum recorded in the run.** The runner records the ticket's checksum/fingerprint in
  the run, alongside the validated ticket.
- **Acceptance-test checksum recorded in the run.** At READY validation the runner also
  computes the acceptance-test checksum over the files of `test-path` carrying the
  ticket's `S<n>` links, using the canonical serialization: files sorted by their relative
  POSIX path (UTF-8), each contributing `path\0content\0` — the relative path, a NUL byte,
  the raw file content and a trailing NUL byte, with no other separator or header — hashed
  with SHA-256 and serialized as `sha256:<64 lowercase hex>`. The checksum is recorded in
  the run alongside the ticket fingerprint. Adding, removing or editing a file in that set
  changes the checksum.
- **Local copy is a snapshot.** The ticket copy in the worktree is a snapshot of the
  validated ticket, not a second source of truth.
- **Any change requires PO validation and a new run.** Editing the ticket, its scenarios or
  its `Cadre d'exécution` after READY invalidates the checksum: the PO must validate the new
  version and a new run must be started. Never edit a frozen ticket inside a running run.
- **One ticket = one run = one PR.** A run delivers exactly one Ready ticket to one
  reviewed PR; do not batch several tickets in one run or one ticket across several runs.

## 4. Related documents

- [Standard user-story graph](standard-us.md) — the graph template that consumes this
  ticket, and the pre-flight guards.
- [Executable scenarios — the kit contract](scenarios-executables.md) — the named-test link
  `S<n>`, the two artifacts, what `/verify-us` checks and what it does not prove.
