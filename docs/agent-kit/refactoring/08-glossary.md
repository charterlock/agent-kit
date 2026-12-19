# Refactoring glossary

The terms are those of the text, in English; the proposed gloss is the kit's. The "page" column refers to the source file (see `00-index.md`). When the book does not define a term, it is flagged "not defined".

## Concepts

| Term | Meaning in the book | Page |
|---|---|---|
| **refactoring** (noun) | "a change made to the internal structure of software to make it easier to understand and cheaper to modify without changing its observable behavior" | 46 |
| **refactor** (verb) | "to restructure software by applying a series of refactorings without changing its observable behavior" | 46 |
| **observable behavior** | Everything a user — end user or another programmer — can notice. The validity criterion of a refactoring. | 47 |
| **two hats** | The two hats: adding a feature, or refactoring. Never both at the same time. | 47 |
| **Rule of Three** | Do not abstract at the first occurrence, duplicate at the second, refactor at the third. "Three strikes and you refactor." | 49 |
| **indirection** | Intermediate layer (delegation, sub-method, hierarchy). "a two-edged sword": add it when it pays off, remove it when it is parasitic. | 52-54 |
| **parasitic indirection** | Indirection that has become useless: an unused intermediate method, a polymorphic component used in only one place. | 53-54 |
| **published interface** | Interface used by code that can neither be found nor modified; "a step beyond a public interface". | 55 |
| **code ownership** | Code ownership policy; too strict, it hinders refactoring. | 55 |
| **technical debt** | Ward Cunningham's metaphor: unfinished refactoring = debt, with maintenance interest. | 56 |
| **design stamina hypothesis** | Implicit idea that good design lets you sustain speed; not named as such in the book. | — |
| **semantic distance** | Gap between a method's name and what its body does: the real criterion for splitting, not length. | 64, 90 |
| **duplication** | The main evil: "the root of all software evil" (quoted formula), to eliminate above all. | 48, 63 |
| **time budgeting** | Allocating a time/memory budget per component; reserved for hard real time. | 59 |
| **profiling** | Measuring actual execution to target optimization instead of speculating. | 59-60 |
| **tunable software** | Well-factored software, hence easy to optimize afterwards. | 59 |

## Rhythm and safety

| Term | Meaning | Page |
|---|---|---|
| **test, small change, test** | The rhythm of refactoring. "It is the rhythm that makes for refactoring, not the individual notes." | 45, 333 |
| **self-testing code** | Code whose every class carries its own tests, fully automatic and self-checking. | 73 |
| **self-checking** | A test that prints "OK" or the list of differences, never values to check by hand. | 17 |
| **test suite** | The safety net; explicit precondition of refactoring. | 73 |
| **unit test** | Localized test, for the programmer's productivity; assumes the rest of the system is correct. | 79 |
| **functional test** | End-to-end test, for the customer, developed by another team. | 79-80 |
| **failure / error** | Assertion failure vs exception; "the debugging process is different". | 78 |
| **fixture** | Sample object created by `setUp`, torn down by `tearDown`, to isolate tests. | 82 |
| **boundary condition** | Limit condition to test first: first character, last, end of file. | 82 |
| **deliberate bug** | Bug introduced on purpose to check that the test really exercises the new branch. | 42, 78 |

## The smells (ch. 3)

| Smell | Gloss | What it signals | Page |
|---|---|---|---|
| **Duplicated Code** | Duplicated code | A program that can be unified | 63-64 |
| **Long Method** | Overly long method | Semantic distance too large | 64 |
| **Large Class** | Overly large class | Multiple responsibilities | 65 |
| **Long Parameter List** | Overly long parameter list | Non-object design, data clumps | 65-66 |
| **Divergent Change** | Divergent change | One class changes for several reasons | 66 |
| **Shotgun Surgery** | Shotgun surgery | One change touches many classes | 66 |
| **Feature Envy** | Feature envy | Misplaced behavior | 66-67 |
| **Data Clumps** | Data clumps | An object waiting to be born | 67 |
| **Primitive Obsession** | Primitive obsession | Unmodeled domain type | 67-68 |
| **Switch Statements** | `switch` statements | Missing polymorphism | 68 |
| **Parallel Inheritance Hierarchies** | Parallel hierarchies | Special case of Shotgun Surgery | 68 |
| **Lazy Class** | Lazy class | Class that does not pay for its cost | 68 |
| **Speculative Generality** | Speculative generality | Machinery for a hypothetical need | 68-69 |
| **Temporary Field** | Temporary field | Inconsistent state, poorly isolated algorithm | 69 |
| **Message Chains** | Message chains | Coupling to the navigation structure | 69 |
| **Middle Man** | Middle man | Excessive delegation | 69-70 |
| **Inappropriate Intimacy** | Inappropriate intimacy | Overly coupled classes | 70 |
| **Alternative Classes with Different Interfaces** | Equivalent classes with different interfaces | Unaligned protocols | 70 |
| **Incomplete Library Class** | Incomplete library class | Library that cannot be modified | 70 |
| **Data Class** | Data class | Field holder without behavior | 70-71 |
| **Refused Bequest** | Refused bequest | Partially useless inheritance | 71 |
| **Comments** | Comments | Often a deodorant over bad code | 71-72 |

## The refactorings, by chapter

The names remain in English in the code and commits; the gloss is for discussion. Pages are those of the entry.

### Ch. 6 — Composing Methods

| Refactoring | Gloss | Page |
|---|---|---|
| **Extract Method** | Extract a method | 89-95 |
| **Inline Method** | Inline a method | 95-96 |
| **Inline Temp** | Inline a temporary variable | 96-97 |
| **Replace Temp with Query** | Replace a temporary with a query | 97-100 |
| **Introduce Explaining Variable** | Introduce an explaining variable | 101-104 |
| **Split Temporary Variable** | Split a temporary variable | 104-107 |
| **Remove Assignments to Parameters** | Remove assignments to parameters | 107-110 |
| **Replace Method with Method Object** | Replace a method with a method object | 110-113 |
| **Substitute Algorithm** | Substitute the algorithm | 113-114 |

### Ch. 7 — Moving Features Between Objects

| Refactoring | Gloss | Page |
|---|---|---|
| **Move Method** | Move a method | 115-119 |
| **Move Field** | Move a field | 119-122 |
| **Extract Class** | Extract a class | 122-125 |
| **Inline Class** | Inline a class | 125-127 |
| **Hide Delegate** | Hide the delegate | 127-130 |
| **Remove Middle Man** | Remove the middle man | 130-131 |
| **Introduce Foreign Method** | Introduce a foreign method | 131-133 |
| **Introduce Local Extension** | Introduce a local extension | 133-137 |

### Ch. 8 — Organizing Data

| Refactoring | Gloss | Page |
|---|---|---|
| **Self Encapsulate Field** | Self-encapsulate a field | 138-141 |
| **Replace Data Value with Object** | Replace a data value with an object | 141-144 |
| **Change Value to Reference** | Change a value to a reference | 144-148 |
| **Change Reference to Value** | Change a reference to a value | 148-150 |
| **Replace Array with Object** | Replace an array with an object | 150-153 |
| **Duplicate Observed Data** | Duplicate observed data | 153-159 |
| **Change Unidirectional Association to Bidirectional** | Make an association bidirectional | 159-162 |
| **Change Bidirectional Association to Unidirectional** | Make an association unidirectional | 162-166 |
| **Replace Magic Number with Symbolic Constant** | Replace a magic number with a symbolic constant | 166-167 |
| **Encapsulate Field** | Encapsulate a field | 167 |
| **Encapsulate Collection** | Encapsulate a collection | 168-175 |
| **Replace Record with Data Class** | Replace a record with a data class | 175-176 |
| **Replace Type Code with Class** | Replace a type code with a class | 176-181 |
| **Replace Type Code with Subclasses** | Replace a type code with subclasses | 181-184 |
| **Replace Type Code with State/Strategy** | Replace a type code with state/strategy | 184-188 |
| **Replace Subclass with Fields** | Replace a subclass with fields | 188-191 |

### Ch. 9 — Simplifying Conditional Expressions

| Refactoring | Gloss | Page |
|---|---|---|
| **Decompose Conditional** | Decompose a conditional | 192-193 |
| **Consolidate Conditional Expression** | Consolidate a conditional expression | 194-196 |
| **Consolidate Duplicate Conditional Fragments** | Consolidate duplicate conditional fragments | 196-197 |
| **Remove Control Flag** | Remove the control flag | 197-201 |
| **Replace Nested Conditional with Guard Clauses** | Replace nested conditionals with guard clauses | 201-205 |
| **Replace Conditional with Polymorphism** | Replace a conditional with polymorphism | 205-209 |
| **Introduce Null Object** | Introduce a null object | 209-216 |
| **Introduce Assertion** | Introduce an assertion | 216-219 |

### Ch. 10 — Making Method Calls Simpler

| Refactoring | Gloss | Page |
|---|---|---|
| **Rename Method** | Rename a method | 221-222 |
| **Add Parameter** | Add a parameter | 222-223 |
| **Remove Parameter** | Remove a parameter | 223-225 |
| **Separate Query from Modifier** | Separate query from modifier | 225-228 |
| **Parameterize Method** | Parameterize a method | 228-230 |
| **Replace Parameter with Explicit Methods** | Replace a parameter with explicit methods | 230-232 |
| **Preserve Whole Object** | Preserve the whole object | 232-235 |
| **Replace Parameter with Method** | Replace a parameter with a method | 235-238 |
| **Introduce Parameter Object** | Introduce a parameter object | 238-242 |
| **Remove Setting Method** | Remove the setter | 242-245 |
| **Hide Method** | Hide a method | 245-246 |
| **Replace Constructor with Factory Method** | Replace the constructor with a factory method | 246-249 |
| **Encapsulate Downcast** | Encapsulate the downcast | 249-251 |
| **Replace Error Code with Exception** | Replace an error code with an exception | 251-255 |
| **Replace Exception with Test** | Replace an exception with a test | 255-258 |

### Ch. 11 — Dealing with Generalization

| Refactoring | Gloss | Page |
|---|---|---|
| **Pull Up Field** | Pull up a field | 259-260 |
| **Pull Up Method** | Pull up a method | 260-262 |
| **Pull Up Constructor Body** | Pull up the constructor body | 263-265 |
| **Push Down Method** | Push down a method | 266 |
| **Push Down Field** | Push down a field | 266-267 |
| **Extract Subclass** | Extract a subclass | 267-272 |
| **Extract Superclass** | Extract a superclass | 272-277 |
| **Extract Interface** | Extract an interface | 277-279 |
| **Collapse Hierarchy** | Collapse a hierarchy | 279-280 |
| **Form Template Method** | Form a template method | 280-287 |
| **Replace Inheritance with Delegation** | Replace inheritance with delegation | 287-289 |
| **Replace Delegation with Inheritance** | Replace delegation with inheritance | 289-292 |

### Ch. 12 — Big Refactorings

| Refactoring | Gloss | Page |
|---|---|---|
| **Tease Apart Inheritance** | Tease apart a hierarchy | 294-300 |
| **Convert Procedural Design to Objects** | Convert a procedural design to objects | 300-302 |
| **Separate Domain from Presentation** | Separate domain from presentation | 302-306 |
| **Extract Hierarchy** | Extract a hierarchy | 306-310 |

## Catalog mechanics and vocabulary

| Term | Meaning | Page |
|---|---|---|
| **mechanics** | The numbered procedure of an entry: "somewhat terse, usually without explanations of why the steps are done that way". | 85 |
| **motivation** | Why do this refactoring, and when not to do it. | 85 |
| **semantics preservation** | Preservation of observable behavior; condition of a refactoring. | 46, 321 |
| **compile and test** | The unit of progress: a small step, compiled and tested. | 85 |
| **delegation** | Forwarding a call to an internal object; alternative to inheritance. | 287-292 |
| **back pointer** | Reverse pointer of a bidirectional association. | 159-162 |
| **link object** | Object representing an association; outside the catalog, mentioned as another technique. | 162 |
| **reference object** | Object defined by its identity (customer, account). | 145 |
| **value object** | Object defined by its data, immutable (date, money). | 145, 149 |
| **aliasing bug** | Bug caused by two references to the same mutable object. | 143, 240 |
| **data clump** | Group of data items that travel together and should form an object. | 67, 238 |
| **constant method** | Method that returns a hard-coded value [Beck]. | 188, 271 |
| **polymorphic constant method** | Method redefined in each subclass to return a different constant. | 271 |
| **method object** | Object created to carry a method and its local variables [Beck]. | 110, 282 |
| **foreign method** | Method added to the client class because the server class cannot be modified. | 131-133 |
| **local extension** | Subclass or wrapper adding methods to a class that cannot be modified. | 133-137 |
| **wrapper** | Class that wraps an object and delegates its methods to it. | 133-137 |
| **downcast** | Explicit conversion to a subtype; "a necessary evil". | 249-251 |
| **control flag** | Boolean variable that drives a loop or method exit. | 197 |
| **guard clause** | Test of an unusual case that immediately exits the method. | 201 |
| **null object** | Object that answers the normal interface by doing nothing in particular. | 209-216 |
| **special case** | Broader pattern of which the null object is a case; `NaN` and infinity are examples. | 216 |
| **assertion** | Condition assumed always true; its failure is a programmer error. | 216-219 |
| **template method** | Superclass method that calls steps redefined in subclasses [Gang of Four]. | 280-287 |

## Conduct and tooling

| Term | Meaning | Page |
|---|---|---|
| **big refactoring** | Project lasting several weeks or months, with steps not spelled out. | 293-310 |
| **nibble** | Advance in small bites around the problem, never as a blocking project. | 293, 335 |
| **stopping** | "the strongest move in the refactorer's repertoire": stopping when confidence disappears. | 333 |
| **backtrack** | Return to the last green configuration and replay the changes one by one. | 334 |
| **duet** | Refactoring in pairs; "When your partner doesn't understand what you are doing, it is a sure sign that you don't either". | 334-335 |
| **program database** | Searchable database of all program entities, prerequisite of a refactoring tool. | 329 |
| **parse tree** | Syntax tree, needed to manipulate the structure of a method. | 330 |
| **accuracy** | Accuracy of a tool: "reasonable" preservation of behavior, never total. | 330-331 |
| **undo** | "we can explore with impunity". | 331-332 |
| **overhead activity** | The economic objection: "I'm paid to write new, revenue-generating features". | 320 |
| **technology transfer** | Spreading a practice through an organization; framework of chapter 13. | 324-325 |

## Formulas to quote

| Formula | Page |
|---|---|
| "Any fool can write code that a computer can understand. Good programmers write code that humans can understand." | 22 |
| "When you find you have to add a feature to a program, and the program's code is not structured in a convenient way to add the feature, first refactor the program to make it easy to add the feature, then add the feature." | 17 |
| "Refactoring is something you do all the time in little bursts. You don't decide to refactor, you refactor because you want to do something else." | 49 |
| "The most important lesson from this example is the rhythm of refactoring: test, small change, test, small change, test, small change." | 45 |
| "It is the rhythm that makes for refactoring, not the individual notes." | 333 |
| "Stopping is the strongest move in the refactorer's repertoire." | 333 |
| "A big refactoring is a recipe for disaster." | 335 |
| "Total preservation of behavior is impossible to achieve." | 331 |
| "Refactoring is a means rather than an end." | 320 |

## What the glossary does not cover

- **No security, concurrency, or distributed term** is defined by the book; the mechanics assume single-process systems (p. 87), and concurrency appears only as a warning (p. 220, 228).
- **No metric.** Smells are judgments, not thresholds: "No set of metrics rivals informed human intuition" (p. 63).
- **No definition of "good design"** independent of refactoring: the book refers to the reader's experience and to smells.
