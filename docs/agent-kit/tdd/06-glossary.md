# TDD glossary

Terms are those of the text. The "page" column refers to this file (see `00-index.md`). When the book does not define a term, that is flagged.

## States and cycle

| Term | Definition in the book | Page |
|---|---|---|
| **red bar** | Red bar of the test tool: the test fails. "Failure is progress." | 18 |
| **green bar** | Green bar: all tests pass. "the green bar, fabled in song and story" | 18 |
| **red/green/refactor** | The mantra: write a failing test, make it pass quickly, eliminate duplication | 9 |
| **TDD** | "an awareness of the gap between decision and feedback during programming, and control over that gap" | 10 |
| **test-first** | Write the test before the tested code. "You won't test after." | 98-99 |
| **assert first** | Write assertions before the rest of the test | 99-100 |
| **ratchet** | Each green test is a definitive notch | 10 |
| **known-to-unknown** | Process formulation: programs grow from the known toward the unknown | 107 |

## Lists and steering

| Term | Definition | Page |
|---|---|---|
| **Test List** | List of all known tests, kept before and during the session | 97-98 |
| **One Step Test** | Choose a test that teaches something and that you are sure you can implement | 106 |
| **Starter Test** | Start with a variant of an operation that does nothing | 107 |
| **Child Test** | Smaller test representing the broken part of a test that is too big | 111 |
| **Regression Test** | Smallest failing test whose passing fixes the defect | 108-109 |
| **Another Test** | Note a stray idea as a test and return to the topic | 108 |
| **Explanation Test** | Ask for and give explanations in terms of test cases | 108 |

## Implementation strategies

| Term | Definition | Page |
|---|---|---|
| **Fake It ('Til You Make It)** | Return a constant, then progressively replace constants with variables | 102-103 |
| **Triangulate** | Generalize only from two or more examples | 103-104 |
| **Obvious Implementation** | Type in the real implementation directly | 104 |
| **One to Many** | Implement without a collection, then generalize to the collection | 104 |
| **hardwired** | Functionality hard-coded, before generalization | 79 |

## Tests and fixtures

| Term | Definition | Page |
|---|---|---|
| **test case** | A method whose name starts with "test", run on a `TestCase` instance | 119 |
| **TestSuite** | Group of tests run together, responding to the same messages as a single test (Composite) | 90-93 |
| **TestResult** | Object collecting the number of tests run and failed | 87-89 |
| **fixture** | The common objects created before each test | 82, 117 |
| **setUp / tearDown** | Creating the environment before the test, destroying it after | 82-86 |
| **External Fixture** | Fixture that opens and closes an external resource in `setUp`/`tearDown` | 118-119 |
| **test coupling** | Dependency between tests: one broken test drags others, or order changes the result | 82 |
| **order independent** | Property of a test that can run alone, in any order | 76, 97 |
| **deterministic** | Property of a test that always gives the same result | 76 |
| **failure** | Assertion failure | 94 |
| **error** | Unexpected exception | 94 |

## Doubles and simulation

| Term | Definition | Page |
|---|---|---|
| **Mock Object** | Fake object returning constants in place of an expensive resource | 111-112 |
| **Self Shunt** | The test case itself serves as a collaborator to the object under test | 112-113 |
| **Log String** | Log of concatenated strings to verify the order of calls | 114 |
| **Crash Test Dummy** | Object that throws an exception in place of a real operation, to test an error path | 114-115 |
| **Parallel Testing** | Comparing the output of the current system with that of a previous system | 100 |

## Design patterns cited

| Term | Definition | Page |
|---|---|---|
| **Value Object** | Object whose state is fixed at construction and never changes; every operation returns a new object | 122-123 |
| **Null Object** | Object representing the special case, with the same protocol as normal objects | 120-121 |
| **Collecting Parameter** | Parameter in which an operation spread over several objects collects its result | 121 |
| **Composite** | Treat a single element and a collection of elements the same way | 90-93 |
| **Imposter** | Object with the same external protocol but a different implementation | 51 |
| **Pluggable Selector** | Dynamic invocation of a method by name. "should be used sparingly" | 79 |
| **Template Method** | `run()` calls `setUp`, the test method, then `tearDown` | 85, 114 |
| **Command**, **Pluggable Object** | Cited as TDD patterns, without body text in this file | 121 |
| **SBPP** | Term listed in the glossary, **not defined** in this file | 135 |

## Refactorings

| Term | Definition | Page |
|---|---|---|
| **refactoring** | In TDD: transforms code without changing **the passing tests** | 123 |
| **Reconcile Differences** | Progressively bring two pieces of code closer, unify only when they are identical | 123-124 |
| **Isolate Change** | Isolate the part to change before changing it | 124 |
| **Migrate Data** | Temporarily duplicate the data to change representation | 125-126 |
| **Method Object** | Turn a complicated method into an object | 126-127 |
| **Add Parameter** | Add a parameter, following compiler errors | 127 |
| **Method Parameter to Constructor Parameter** | Move a method parameter to the constructor | 127-128 |
| **Extract Method** | Extract a piece of a method. Cited, without body text here | 124, 126 |
| **Inline Method / Inline (variable)** | Put the body or expression back in place of the call or variable | 27, 45, 126 |
| **Extract Interface** | Extract an interface from a class. Cited, without body text here | 113, 126 |
| **Move Method** | Move a method. Cited, without body text here | 126 |

## Problems and smells

| Term | Definition | Page |
|---|---|---|
| **dependency** | "the key problem in software development at all scales": code and test cannot change independently | 19-20 |
| **duplication** | Symptom of a dependency. Can be logic or **data** | 20, 55 |
| **duplicate logic** | Same conditional expression repeated in several places | 20 |
| **data duplication** | Same value present in test and code | 55 |
| **smell / stinky / smelly** | Suspected defect, noted, handled later | 17, 35 |
| **aliasing** | Two references to the same object; modifying one modifies the other | 24, 122 |
| **over-engineering** | Introducing a design without a test demanding it | 35, 88 |
| **speculative** | Qualifier Beck applies to himself when working "ahead" without an obvious way back | 55 |

## Measures and properties

| Term | Definition | Page |
|---|---|---|
| **MTBF** | Mean Time Between Failure: criterion for choosing the number of tests | 129-130 |
| **cyclomatic complexity** | Control-flow complexity measure; equals 1 for branchless test code | 73-74 |
| **coverage** | Beck announces it as a work item, without tackling it | 75 |
| **fat tail** | Distribution of number of changes per refactoring: a few very long cases | 75 |
| **black box testing** | Testing without looking at the implementation; "different than TDD" | 131 |
| **white box testing** | Testing while looking at the implementation; Beck sees a design problem, not a test problem | 117 |
| **Realistic Data** | Real-world data, useful for traces, parallel runs and simulations | 100 |
| **Evident Data** | Data whose relationship between input and expected result is visible in the test | 101 |

## Organizational terms

| Term | Definition | Page |
|---|---|---|
| **pair programming** | Writing setting claimed for the book's examples | 11 |
| **Test Infected** | Erich Gamma's phrase for the lasting change in practice after learning TDD | 11 |
| **Clean Check-in** | In a team, check in only with all tests green | 116 |
| **Broken Test** | Solo, leave the last test broken to pick up the thread | 115 |
| **Do Over** | Throw away the code and start again | 110 |
| **Break** | Take a break, including a shower | 109-110 |
| **Shower Methodology** | "If you know what to type, type. If you don't know what to type, take a shower." | 110 |
| **Cheap Desk, Nice Chair** | Invest in the chair, not the desk | 110-111 |
| **One Step Test rule** (sequencing) | Start with one's own practice before wanting to change the organization | 133 |

## False friends and vocabulary traps

- **"unit test"**: Beck uses the term for his programmer tests, while acknowledging they "don't match the accepted definition of unit tests very well" (p. 133). Do not conclude that he advocates strictly isolated unit testing.
- **"refactoring"**: in TDD, the word is relative to **existing tests**, not to the absolute semantics of the program (p. 123). It is weaker, and it requires writing more tests.
- **"fake"**: for Beck, Fake It is a **starting strategy**, not a test double. The test double is called Mock Object or Crash Test Dummy.
- **"pattern"**: section III mixes test patterns, process patterns, design patterns and refactorings. The word does not have the uniform GoF meaning (p. 95).
- **"simple"**: Beck does not say "do the simplest thing" in this file. The formulations present are "don't code it until you need it" (p. 84), "the tests don't demand it" (p. 88) and "Make it run, make it right" (p. 30).
- **"once and only once"**: the phrase appears p. 4 in working notes, but the book's operational rule is "Eliminate duplication" (p. 9) and "Remove duplication" (step 4, p. 74).
