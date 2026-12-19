# Bad Smells in Code — diagnostic catalog

Source: chapter 3, Kent Beck and Martin Fowler (p. 63-72). Epigraph from Grandma Beck: "If it stinks, change it."

---

## 1. Status of the diagnosis

Knowing *how* to refactor does not say *when*. Deciding when to start and when to stop is "just as important [...] as knowing how to operate the mechanics" (p. 63).

The "smell" idea — born at Beck's in Zurich — designates structures that **suggest** refactoring, not thresholds. Warning: "no set of metrics rivals informed human intuition" (p. 63). No precise criterion for "refactoring is late": readers must develop their own sense (how many instance variables, how many lines per method).

Intended use: read the chapter or the table on the inside cover, identify the smell, then go to the proposed refactorings.

**Agent reading**: a smell is not a proven defect. It is a **rework hypothesis** to be confirmed by reading the code and by a test. Never refactor on the sole basis of a counter.

---

## 2. The 22 smells

### 1. Duplicated Code (p. 63-64)

**Definition.** The same code structure in more than one place.

**Signals.** A program that can be unified, hence easier to modify.

**Refactorings.**
- Same expression in two methods of a class → `Extract Method` + calls.
- Same expression in two sibling subclasses → `Extract Method` in both, then `Pull Up Field` / `Pull Up Method`.
- Similar but non-identical code → `Extract Method` to separate the similar from the different, then possibly `Form Template Method`.
- Same thing with a different algorithm → choose the clearer one and `Substitute Algorithm`.
- Unrelated classes → `Extract Class` in one then reuse of the component in the other; or the method belongs to only one class and is called by the other; or belongs to a third class referenced by both. "You have to decide where the method makes sense and ensure it is there and nowhere else."

### 2. Long Method (p. 64)

**Definition.** A method that is too long. Object programs that "live best and longest" have short methods; beginners believe nothing happens (delegations in series), experience shows the value of these small methods.

**Signals.** The **semantic distance** between what the method does and how it does it. "The key here is not method length but the semantic distance between what the method does and how it does it."

**Heuristic.** "whenever we feel the need to comment something, we write a method instead" — named after the **intention**, not the manner. Applicable to a group of lines or to a single one; even if the call is longer than the replaced code, if the name explains the purpose.

**Refactorings.** `Extract Method` in 99% of cases. Against the many parameters and temporaries that hinder extraction: `Replace Temp with Query`, `Introduce Parameter Object`, `Preserve Whole Object`; as a last resort `Replace Method with Method Object`. Extraction cues: **comments** (a commented block becomes a method named after the comment, even a single line), conditionals (`Decompose Conditional`), loops (extract the loop and its contents).

### 3. Large Class (p. 65)

**Definition.** A class that does too much, often recognizable by its too many instance variables — and "duplicated code cannot be far behind".

**Signals.** Multiple responsibilities, duplication, chaos.

**Refactorings.** `Extract Class` to group variables that go together (e.g., `depositAmount` and `depositCurrency`); common prefixes/suffixes as a clue; `Extract Subclass` if the component makes sense as a subclass; if the class does not use all its variables all the time, repeat. Too much code: first eliminate internal redundancy (five 500-line methods → five 10-line + ten 2-line), then `Extract Class`/`Extract Subclass`; trick: examine uses by clients and do `Extract Interface` for each. GUI class: move data and behavior to a domain object, with `Duplicate Observed Data`; with AWT, then consider Swing.

### 4. Long Parameter List (p. 65-66)

**Definition.** A long parameter list.

**Signals.** A "traditional" design (pass everything, because the alternative was global data, "evil and usually painful") unsuited to objects, where you pass "enough so that the method can get to everything it needs". Long lists: hard to understand, inconsistent, unstable.

**Refactorings.** `Replace Parameter with Method` (data obtained through an object already known); `Preserve Whole Object` (replace a bundle of extracted data with the object); `Introduce Parameter Object` (data without a logical object).

**Explicit exception.** When you **do not want** to create a dependency from the called object to the larger object, unpacking the data is reasonable, but "pay attention to the pain involved"; if the list is too long or changes too often, revisit the dependency structure.

### 5. Divergent Change (p. 66)

**Definition.** A class is modified in different ways for different reasons: "I will have to change these three methods every time I get a new database; [...] these four methods every time there is a new financial instrument."

**Signals.** Two objects would be better than one; each object would change for only one kind of change.

**Rule.** "Any change to handle a variation should change a single class, and all the typing in the new class should express the variation."

**Refactorings.** Identify everything that changes for the same cause, `Extract Class`.

### 6. Shotgun Surgery (p. 66)

**Definition.** Inverse of *Divergent Change*: one kind of change requires many small modifications in many classes.

**Signals.** Scattered changes, hard to find, risk of missing some.

**Refactorings.** `Move Method` and `Move Field` to gather into a single class; create one if none fits; often `Inline Class` to gather behavior (you then get a small dose of *Divergent Change*, which is manageable).

**Common ideal to both smells.** A **one-to-one** link between common changes and classes.

### 7. Feature Envy (p. 66-67)

**Definition.** A method that is "more interested in a class other than the one it actually is in"; envy most often concerns **data** (calls to half a dozen getters of another object).

**Signals.** Misplaced behavior.

**Refactorings.** `Move Method`; if only part is envious, `Extract Method` on the jealous part then `Move Method`. Ambiguous case (method using several classes): heuristic = the class that holds **the most data**; `Extract Method` to split it into pieces going to different places.

**Acknowledged exceptions.** `STRATEGY` and `VISITOR` (Gang of Four), Beck's `Self Delegation`, fight *Divergent Change*. Underlying rule: "put things together that change together". Behavior is sometimes moved to keep changes in the same place; STRATEGY and VISITOR isolate the little behavior to override, at the cost of more indirection.

### 8. Data Clumps (p. 67)

**Definition.** The same three or four data items hang out together everywhere (fields of several classes, parameters of many signatures).

**Signals.** An object waiting to be born. Decisive test: remove one of the values — do the others still make sense? If not, "it's a sure sign that you have an object that's dying to be born".

**Refactorings.** First spot the fields, `Extract Class`; then `Introduce Parameter Object` or `Preserve Whole Object` on signatures. Do not worry if the object uses only some of the fields: replacing two or more fields is already a gain. Then look for *Feature Envy* to move behavior there.

### 9. Primitive Obsession (p. 67-68)

**Definition.** Refusal to use small objects for small tasks (money = amount + currency, ranges, special strings like phone numbers or postal codes), in favor of primitives. In Java, `String` and dates are classes, which blurs the boundary.

**Signals.** More verbose and less expressive code; conditionals on type codes.

**Refactorings.** `Replace Data Value with Object` for a value; type code with no effect on behavior → `Replace Type Code with Class`; conditionals depending on the code → `Replace Type Code with Subclasses` or `Replace Type Code with State/Strategy`; group of fields → `Extract Class`; primitives in parameters → `Introduce Parameter Object`; array being picked apart → `Replace Array with Object`.

### 10. Switch Statements (p. 68)

**Definition.** Abundance of `switch`/`case`. "One of the most obvious symptoms of object-oriented code is its comparative lack of switch (or case) statements."

**Signals.** Duplication (the same `switch` scattered; adding a clause requires finding them all); missing polymorphism.

**Refactorings.** `Extract Method` on the `switch`, then `Move Method` to the class that carries the type code; choose `Replace Type Code with Subclasses` or `Replace Type Code with State/Strategy`; once the hierarchy is in place, `Replace Conditional with Polymorphism`.

**Exception.** Few cases, only one method concerned, no change expected → polymorphism is "overkill"; `Replace Parameter with Explicit Methods`; a `null` case → `Introduce Null Object`.

### 11. Parallel Inheritance Hierarchies (p. 68)

**Definition.** Special case of *Shotgun Surgery*: every subclass of one hierarchy requires a subclass in another. Recognizable by **identical class-name prefixes** across the two hierarchies.

**Refactorings.** Make instances of one hierarchy reference the other; `Move Method` and `Move Field` make the hierarchy of the referencing class disappear.

### 12. Lazy Class (p. 68)

**Definition.** A class that does not do enough to pay for its maintenance and comprehension cost (a class once useful then reduced by refactoring, or added for changes never made).

**Refactorings.** `Collapse Hierarchy` for subclasses; `Inline Class` for "nearly useless" components. "Either way, you let the class die with dignity."

### 13. Speculative Generality (p. 68-69)

**Definition** (name proposed by Brian Foote). Hooks and special cases added for a hypothetical need: "Oh, I think we need the ability to this kind of thing someday".

**Signals.** Unused machinery that gets in the way. "If all this machinery were being used, it would be worth it. But if it isn't, it isn't."

**Refactorings.** Useless abstract classes → `Collapse Hierarchy`; useless delegation → `Inline Class`; unused parameters → `Remove Parameter`; weird abstract names → `Rename Method`.

**Strong clue.** The only users of a method/class are **test cases** → delete the method/class **and** the test that exercises it; unless it is a helper for a test exercising legitimate functionality.

### 14. Temporary Field (p. 69)

**Definition.** An instance variable set only in certain circumstances.

**Signals.** Code that is hard to understand, because an object is expected to need all of its variables. "Trying to understand why a variable is there when it doesn't seem to be used can drive you nuts."

**Refactorings.** `Extract Class` to host the orphan variables with the code concerned; `Introduce Null Object` to eliminate the conditional when the variables are not valid. Common case: a complex algorithm whose author put the variables into fields to avoid a large parameter list → `Extract Class` with those variables and the required methods, the resulting object being a **method object** [Beck].

### 15. Message Chains (p. 69)

**Definition.** The client asks an object for an object, then that object for another object, etc. (`a.getB().getC().getD()`, or a series of temporaries).

**Signals.** The client is coupled to the **navigation structure**; any change in the intermediate relationships breaks the client.

**Refactorings.** `Hide Delegate`, at various points in the chain — but doing it everywhere turns every intermediary into a *Middle Man*. Often better: look at how the final object is used, `Extract Method` on the code using it, then `Move Method` to push it into the chain; if several clients want to navigate, add a method that makes the trip.

**Nuance.** Some consider every chain an abomination; the authors call themselves "known for our calm, reasoned moderation. Well, at least in this case we are."

### 16. Middle Man (p. 69-70)

**Definition.** A class whose methods mostly just delegate (encapsulation is often accompanied by delegation; the example of the manager who delegates to his calendar).

**Signals.** Excessive delegation. "You look at a class's interface and find half the methods are delegating to this other class."

**Refactorings.** `Remove Middle Man` to talk to the object that knows; only a few methods → `Inline Method` in the caller; additional behavior → `Replace Delegation with Inheritance` (the middle man becomes a subclass of the real object).

### 17. Inappropriate Intimacy (p. 70)

**Definition.** Classes that are too intimate, poking around in each other's "private parts".

**Refactorings.** `Move Method` and `Move Field` to separate them; `Change Bidirectional Association to Unidirectional`; common interests → `Extract Class` to put the common part "in a safe place" and make the classes honest; `Hide Delegate` for an intermediary. Inheritance encourages intimacy (a subclass knows too much about its parent): to "leave home", `Replace Inheritance with Delegation`.

### 18. Alternative Classes with Different Interfaces (p. 70)

**Definition.** Classes doing the same thing with different signatures/protocols.

**Refactorings.** `Rename Method` on equivalent methods; often insufficient: repeated `Move Method` to align protocols; if code must be moved redundantly, `Extract Superclass` "to atone".

### 19. Incomplete Library Class (p. 70)

**Definition.** A library class missing what you need.

**Context.** "Reuse is often touted as the purpose of objects. We think reuse is overrated (we just use)." Library authors are not omniscient — a design is only stabilized by almost building it. Modifying the class is often bad taste and generally impossible, so `Move Method` does not work.

**Refactorings.** A few missing methods → `Introduce Foreign Method`; a lot of additional behavior → `Introduce Local Extension`.

### 20. Data Class (p. 70-71)

**Definition.** A class with fields, getters/setters, and nothing else; "dumb data holders" manipulated too closely by other classes.

**Refactorings.** Public fields → `Encapsulate Field` immediately; collections → check and `Encapsulate Collection`; a field that must not change → `Remove Setting Method`; examine uses of the accessors, `Move Method` to bring behavior into the data class; if the whole method cannot be moved, `Extract Method` to create a movable one; then `Hide Method` on getters and setters.

**Formula.** "Data classes are like children. They are okay as a starting point, but to participate as a grownup object, they need to take some responsibility."

### 21. Refused Bequest (p. 71)

**Definition.** A subclass uses only part of what it inherits.

**Traditional reading.** Wrong hierarchy → new sibling class, `Push Down Method` and `Push Down Field` to push the useless part down, the parent keeping only the common part; hence the advice that all superclasses be abstract.

**Authors' position.** They do not apply that advice "all the time"; subclassing to reuse a little behavior is "a perfectly good way of doing business". The smell exists but "usually it isn't a strong smell"; "Nine times out of ten this smell is too faint to be worth cleaning."

**Strong case.** The subclass reuses the behavior but refuses the parent's **interface**. "We don't mind refusing implementations, but refusing interface gets us on our high horses." Then do not tinker with the hierarchy: `Replace Inheritance with Delegation`.

### 22. Comments (p. 71-72)

**Special status.** "comments aren't a bad smell; indeed they are a sweet smell". Comments are mentioned because they often serve as **deodorant**: "It's surprising how often you look at thickly commented code and notice that the comments are there because the code is bad."

**Method.** Comments lead to bad smells; first move = refactor to remove them, after which they are often superfluous.

**Refactorings.** Comment explaining a block → `Extract Method`; method already extracted but still needing explanation → `Rename Method`; rules on the required state of the system → `Introduce Assertion`.

**Tip.** "When you feel the need to write a comment, first try to refactor the code so that any comment becomes superfluous" (p. 71-72).

**Good uses.** When you do not know what to do (the comment flags areas of uncertainty) and to say **why** you did something — information useful to future modifiers, "especially forgetful ones".

---

## 3. Triage table

| Smell observed | First move | Main refactorings |
|---|---|---|
| Same code in two places | Locate the exact duplication | `Extract Method`, `Pull Up Method` |
| Method that needs a comment | Name the intention | `Extract Method`, `Decompose Conditional` |
| Class with too many fields | Look for groups that go together | `Extract Class`, `Extract Subclass` |
| Overlong signature | Check whether the data already exists elsewhere | `Preserve Whole Object`, `Introduce Parameter Object`, `Replace Parameter with Method` |
| One class changes for several reasons | Separate the causes of change | `Extract Class` |
| One change touches ten classes | Gather the behavior | `Move Method`, `Move Field`, `Inline Class` |
| Method that mostly uses another object's data | Move it | `Move Method`, `Extract Method` |
| The same 3-4 data items travel together | Create the missing object | `Extract Class`, `Introduce Parameter Object` |
| Primitives everywhere, conditions on codes | Enrich the type | `Replace Data Value with Object`, `Replace Type Code with Class` |
| `switch` on a type | Build the hierarchy | `Replace Type Code with Subclasses` / `State/Strategy`, then `Replace Conditional with Polymorphism` |
| Two hierarchies growing together | Break the parallelism | `Move Method`, `Move Field` |
| Almost empty class | Delete it | `Collapse Hierarchy`, `Inline Class` |
| Machinery for a hypothetical need | Check actual use | `Collapse Hierarchy`, `Inline Class`, `Remove Parameter` |
| Field used only sometimes | Isolate the algorithm | `Extract Class`, `Introduce Null Object` |
| Chain `a.getB().getC()` | Look at the final use | `Hide Delegate`, `Extract Method` + `Move Method` |
| Class that only delegates | Decide on the right dosage | `Remove Middle Man`, `Inline Method`, `Replace Delegation with Inheritance` |
| Two classes know each other too well | Separate them | `Move Method`, `Move Field`, `Change Bidirectional Association to Unidirectional` |
| Same behavior, different interfaces | Align the names | `Rename Method`, `Move Method`, `Extract Superclass` |
| Incomplete library | Do not modify it | `Introduce Foreign Method`, `Introduce Local Extension` |
| Class with only accessors | Give it responsibilities | `Move Method`, `Encapsulate Field`, `Encapsulate Collection`, `Hide Method` |
| Subclass refusing the parent's interface | Check whether implementation or interface is refused | `Push Down Method/Field`, `Replace Inheritance with Delegation` |
| Comment explaining the code | Replace it with code | `Extract Method`, `Rename Method`, `Introduce Assertion` |

---

## 4. What the chapter does not provide

- **No threshold.** No number of lines, fields, or parameters. "No set of metrics rivals informed human intuition" (p. 63).
- **No priority among smells.** The book does not say which to tackle first; it refers to context and functional need.
- **No guarantee.** A smell can be accepted: `Refused Bequest` is "usually [...] too faint to be worth cleaning" (p. 71); a `switch` can be legitimate (p. 68).
- **No security, concurrency, or performance smell.** The catalog is object-design oriented; it does not replace a security review.
