# Glossary — *Growing Object-Oriented Software, Guided by Tests*

The terms are the book's. The page refers to the **printed page**. When the book uses an expression without defining it formally, this is flagged.

## Starting and driving

| Term | Definition | Page |
|---|---|---|
| **WALKING SKELETON** | "an implementation of the thinnest possible slice of real functionality that we can automatically build, deploy, and test end-to-end" | 32 |
| **First-feature paradox** | You cannot build the tooling and the first feature at the same time: changes to one disturb the other, and nothing indicates where to look for the failure | 32 |
| **End-to-end** | The "end" designates the *process* as much as the system: start from zero, build, deploy, then test through the deployed system | 32 |
| **Mappa Mundi** | Public drawing of the system structure, displayed in the workspace, to keep the team oriented | 34 |
| **Chartering** | Initial project scoping: system purpose, functional and non-functional requirements. Explicitly outside the book's scope | 34 |
| **Acceptance test** | Test that demonstrates a feature is absent, then that it is present. Written in domain vocabulary, never in technical vocabulary | 39-40 |
| **Regression suite** | Acceptance tests of finished features, always green. A red there signals a regression, not work in progress | 40 |

## Objects and design

| Term | Definition | Page |
|---|---|---|
| **Follow the messages** | Design is read in the messages exchanged between objects, not in the static classification of classes | 14 |
| **Tell, Don't Ask** | An object must receive an instruction and execute it, not be interrogated about its state then manipulated from outside | 17 |
| **OBJECT PEER** | Object with which the object under test collaborates to fulfill its responsibility | 50 |
| **DEPENDENCY** (peer stereotype) | Peer without which the object cannot function: its absence prevents the service, it does not degrade it | 50 |
| **NOTIFICATION** (peer stereotype) | Peer the object informs of an event, without expecting a value or an exception | 50-53 |
| **ADJUSTOR** (peer stereotype) | Peer that transforms or adapts a value on the object's behalf | 52-53 |
| **VALUE TYPE** | Object without identity, compared by its value, immutable in the use made of it | 59-60 |
| **Budding off** | Extracting an interface from the need expressed by the client, at the moment the test demands it, rather than designing it in advance | 59, 61-62 |
| **Ports and adapters** | Architecture where the domain defines ports and infrastructure adapts them; a consequence of the object-style heuristics | 48 |
| **Third-party code** | Code we do not own and cannot modify; handled by a thin adapter layer, tested separately | 69-72 |

## Tests

| Term | Definition | Page |
|---|---|---|
| **Mock object** | Object that replaces a peer and allows specifying, in the test, the expected interactions. For the authors, first serves to make a relationship between objects visible | 18-20 |
| **Support logging** | Log intended for support, administrators, or operators: part of the system interface, hence driven by requirements and tested | 233-234 |
| **Diagnostic logging** | Debug log intended for programmers, considered scaffolding, not test-driven by default | 234 |
| **Canonical test structure** | Setup / Execute / Verify / Teardown skeleton, common to all tests in a suite | 251-252 |
| **TEST DATA BUILDER** | Test object that builds a complex value with safe defaults and targeted overrides, instead of a fixed factory | 258-259 |
| **SELF-DESCRIBING VALUE** | Test value whose content says what it represents, so that failure is readable without opening the code | 269 |
| **OBVIOUSLY CANNED VALUE** | Deliberately implausible test value, impossible to confuse with a real value | 270 |
| **TRACER OBJECT** | Object that records received calls, named after what it traces, to make a failure explicit | 270-271 |
| **GUINEA PIG OBJECTS** | Types dedicated to testing, independent of the application model, that exercise a generic mechanism without coupling the test to the domain | 284 |
| **Allow queries, expect commands** | Calls that *read* are allowed without constraint; calls that *command* are expected explicitly | 278 |
| **Listening to the tests** | Treating the difficulty of writing a test as a signal about the production code's design, before looking for a tool or workaround | 44, 229 |

## What the glossary does not cover

The book has no glossary of its own. The definitions above are reconstructed from the passages that use the term, not from an authors' list. Two expressions remain without formal definition: *outside-in* (the book describes the practice without systematically naming it) and *walking skeleton* beyond its operational definition on page 32.
