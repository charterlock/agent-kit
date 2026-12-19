# Part III (2/2) — Supple design, analysis and design patterns (p. 170-232)

Part III has two halves. The first (`03`) looks for **which** concept is missing. This one looks for **how** to make the code expressing it pleasant to use and to change. The two turns are inseparable: a deep concept in rigid code remains unusable.

---

## 1. The thesis: software must first serve those who modify it (p. 170-171)

> "The ultimate goal of software is to serve users. But first it must serve developers." (p. 170)

The diagnosis of missing design (p. 170): duplication appears when a developer is no longer sure of foreseeing all the implications of a computation; it is **forced** when elements are monolithic and cannot be recombined; conversely, an overly fine split makes tracking impossible. Developers then dread reading the mess, still more modifying it. "This places a ceiling on the richness of behavior it is feasible to build" — and that ceiling stops refactoring.

**Two roles of the same developer** (p. 171), which a design must serve:

| Role | What they expect |
|---|---|
| **Client** developer | Express a range of scenarios with a minimum of concepts, with a predictable and robust result |
| Developer who **modifies** the design | Understand quickly, see the underlying model, bend the code at flexible points |

Two warnings to keep together:
- "Much overengineering has been justified in the name of flexibility. But more often than not, excessive layers of abstraction and indirection get in the way" (p. 170).
- "Simple is not easy": supple design requires real skill, including for writing client code (p. 170, 191).

Evans also states the limits: first versions are rigid, many never gain suppleness, and he has never seen a large program supple **everywhere**. Effort concentrates where complexity blocks.

### The pattern map (p. 171)

| Pattern | Effect |
|---|---|
| SIDE-EFFECT-FREE FUNCTIONS, ASSERTIONS | Make composition safe |
| CONCEPTUAL CONTOURS | Makes it possible to **use** INTENTION-REVEALING INTERFACES |
| INTENTION-REVEALING INTERFACES, STANDALONE CLASSES, CLOSURE OF OPERATIONS | Simplify; the last two also reduce the cost of change |

---

## 2. INTENTION-REVEALING INTERFACES (p. 172-174)

**Problem.** Code that produces the effect of a rule without stating the rule forces thinking in procedures. If the interface does not say what needs to be known, the client developer must dig into internals: "if a developer must consider the implementation of a component in order to use it, the value of encapsulation is lost" (p. 172). Worse, they may infer a purpose the operation only fulfills by accident: "the conceptual basis of the design is corrupted, and the two developers work at cross purposes."

**Therefore (p. 172)**:
> Name classes and operations to describe **effect and purpose**, without reference to the **means**. Names conform to the UBIQUITOUS LANGUAGE. Write the test for a behavior before creating it, to force thinking in client-developer mode.

**Concrete rule**: in a public domain interface, you
- state relationships and rules, not their application;
- describe events and actions, not their execution;
- state the equation, not the numerical method;
- pose the question, not the means of finding the answer.

**Example (p. 172-174)**: `Paint` exposes `double v, int r, y, b` and `paint(Paint)`. Only reading the code reveals that it is a mix. The approach is test-first: rewrite the test as you **would like** to talk to the objects (`mixIn(blue)`, `getVolume()`, `getYellow()`) — it does not compile — then refactor the class to make it pass. The name does not say everything (hence ASSERTIONS), but it is enough to read the client code.

Whole subdomains can be encapsulated behind such interfaces (refer to COHESIVE MECHANISMS and GENERIC SUBDOMAINS).

---

## 3. SIDE-EFFECT-FREE FUNCTIONS (p. 175-178)

**Vocabulary.** *Queries* (obtain information) vs *commands* / *modifiers* (change state). "Side effect" does not mean "unintended consequence" but any effect on the system's state; Evans restricts it to **any state change that will affect future operations** (p. 175).

**Why it matters.** Operations call one another in a cascade to arbitrary depth. Anticipating consequences becomes impossible; the developer suffers second- and third-level effects they did not intend. They must then understand the implementation of the operation **and of all its delegations**: abstraction is lost. Without predictable abstraction, combinatorial explosion must be limited — hence the ceiling.

**Two mitigations** (p. 175):
1. **Strictly segregate** commands and queries: commands return no domain data and stay trivial; computations live in methods with no observable effect (Meyer 1988).
2. **Change the model rather than the state**: return a new VALUE OBJECT. Immutable, hence all its operations are functions. An operation mixing logic and state change splits in two, then the computation migrates into the VALUE OBJECT.

**Therefore (p. 175)**:
> Place as much logic as possible in functions with no observable side effect. Segregate commands into very simple operations, with no feedback from the domain. Move complex logic into VALUE OBJECTS whose conceptual definition matches the responsibility.

**Example (p. 176-178)**: the concept of color is made explicit as **`Pigment Color`** — not `Color`, because mixing pigments is not the RGB mixing of screens. `mixedWith(other, ratio) : PigmentColor` returns a new color; `Paint.mixIn` reduces to three lines (volume, ratio, reassignment).

**Refactoring question to ask systematically**: "Can the side effect be eliminated by deriving a VALUE OBJECT instead of changing the existing state? Can the whole responsibility be moved into a VALUE OBJECT?"

---

## 4. ASSERTIONS (p. 179-181)

**Problem.** After extracting functions, "a residue of commands" remains on ENTITIES. A command that invokes others forces you to follow every consequence: "so much for encapsulation." And since an interface does not forbid side effects, two subclasses may have different effects: "so much for abstraction and polymorphism." When effects are defined only by implementation, "the need to trace concrete execution defeats abstraction" (p. 179).

**Design by contract (Meyer 1988)**:

| Element | Role |
|---|---|
| **Post-condition** | What the operation guarantees on exit: side effects and result |
| **Pre-condition** | "The fine print of the contract": what must be true for the guarantee to hold |
| **Class / AGGREGATE invariant** | What is true of the state at the end of **every** operation |

Assertions describe **states**, not procedures — so they can be analyzed. If a post-condition is trusted, you no longer need to know how it works, **provided delegations are incorporated in the statement**.

**Therefore (p. 179)**:
> State the post-conditions of operations and the invariants of classes and AGGREGATES. If the language does not encode them, write automated unit tests. Look for models whose concepts naturally lead to inferring the desired assertions.

Anthropological nuance to retain: "Theoretically, any consistent set of assertions would do. But humans do not simply compile predicates in their heads" (p. 179).

**The paint example, second round (p. 179-181)** — the book's most instructive case on assertions. The literal post-condition of `p1.mixIn(p2)`: the volume of `p1` increases, that of `p2` does not change. Yet this post-condition **contradicts the concepts** invited into the developer's mind. The naive fix (empty `p2`) is bad practice but intuitive, with the invariant "total volume is unchanged." Then the discovery of the real reason: the program must display the **unmixed** paints added, to help the user compose their mix. Making the volume consistent would make the model unsuitable. "Not everything is intuitive in this world, and sometimes that is the best answer. But here, the awkwardness seems to point to missing concepts" (p. 180).

The new model separates `Paint` (abstract) / `Stock Paint` / `Mixed Paint`. `mixIn()` becomes **the only command**: it adds to a collection. `getVolume()` and `getColor()` become functions on the constituents. "There is only one command left […] apparent effect on understanding the model. All other operations are SIDE-EFFECT-FREE FUNCTIONS."

**Criterion of a good model**: invariants and post-conditions **make common sense**. That is what makes them maintainable.

---

## 5. CONCEPTUAL CONTOURS (p. 183-187)

**Problem: grain.** Three over-simplifications that do not work as general rules: split finely to recombine, group to encapsulate, seek uniform granularity. The monolith causes duplication; excessive splitting "can completely lose a concept." And above all: it is not the **size** of the grain that matters, it is **where the cut goes** (wood metaphor).

**Foundation**: "Cooking rules do not work. But there is a deep logical coherence in most domains, otherwise they would not be viable in their sphere" (p. 183). A model that resonates with a part of the domain is more likely to be consistent with what will be discovered next — which is why repeated refactoring eventually produces suppleness.

**Criterion to apply to every splitting decision**:
> "Is this a stopgap based on a particular set of relations in the current model and code, or does it echo a contour of the underlying domain?" (p. 183)

**Therefore (p. 183)**:
> Decompose into cohesive units, taking into account intuition about the important divisions of the domain. Observe the axes of change and stability across refactorings, look for the underlying contours that explain those cleavage patterns. Align the model with the coherent aspects of the domain.

**Operational test**: if "adding" two objects has a coherent meaning in the domain, implement methods at that level — do not split `add()` into two steps, do not chain the next step in the same operation. Each object must be a **WHOLE VALUE** (Ward Cunningham). Symmetrically: where detail does not interest users, group. "A paint mixer would never want to add red or blue pigment; it combines complete paints."

**Diagnosis of *model fit***: when successive refactorings remain **localized** and do not shake several large concepts, the split is good. A requirement that forces extensive changes is "a message": understanding of the domain must be refined.

**Example (p. 184-186)**: accruals. The initial model has `Interest Calculator` / `Fee Calculator` and two payment histories. The new one breaks schedules into classes by type (`Daily Compound Interest`, `Monthly Fee`) and **groups** payments. Then an unanticipated change arrives — early/late payment rules are the same for fees and interest — and it plugs naturally into a single `Payment` class. "This ease of extension does not come from having anticipated the change. Nor from a design versatile enough to accommodate anything. It comes from the design having been aligned with the underlying concepts of the domain" (p. 186).

---

## 6. STANDALONE CLASSES (p. 188-189)

**Problem: the arithmetic of dependencies.** "With one dependency, you must think about two classes at once"; with two, three classes and their relationships; "with three… it snowballs" (p. 188). **Implicit concepts weigh as much as explicit references.**

**Rule**: "Any dependency is suspect until proven fundamental to the concept behind the object" (p. 188). In an important subset of distilled models, the number of dependencies falls to **zero**: the class is understandable alone, with primitives and the base library. "Practically, integers do not add to the intellectual load"; beyond that, every concept weighs.

**Therefore (p. 189)**:
> Factor the most delicate computations into STANDALONE CLASSES, possibly modeling as VALUE OBJECTS those carried by the most connected classes.

**Explicit guardrail**: eliminating dependencies must not "level the model down" by reducing everything to primitives. "The goal is not to eliminate all dependencies, but all non-essential ones."

Example: making `Pigment Color` explicit adds **no** new concept — it makes explicit and simpler those already there. Conversely, `Collection.size()` returns an integer that implies no concept.

---

## 7. CLOSURE OF OPERATIONS (p. 190-191)

**Definition** (borrowed from mathematics): an operation is **closed** on a set if its result belongs to the same set — multiplying two reals yields a real, "no way out of the set." Chaining and composition become thinkable without an additional concept (an XSLT transformation returns an XML document).

**Therefore (p. 190)**:
> Define, where appropriate, an operation whose return type is that of its arguments. If the implementer has a state used in the computation, the implementer is **an argument** of the operation: arguments and return must be of its type.

**Where to apply it**: mainly to **VALUE OBJECTS**. "Generally ENTITIES are not the kind of concepts likely to be the result of a computation" — an ENTITY's life cycle has meaning in the domain; you do not summon a new instance to answer a question.

**Half-closures**: argument of the same type with a different return, or vice versa. Partial benefit, but "when the additional type is a primitive or a base library class, it frees the mind almost as much as closure" (p. 190).

**Example (p. 191)**: in Java, selecting a subset requires asking for an `Iterator`, looping, accumulating. In Smalltalk, `employees select: [...]` returns a new collection: operations **chain like a series of filters**. The block is a base library type, so it costs nothing conceptually.

---

## 8. Declarative design (p. 192-193)

Hand-written assertions guarantee nothing formally. Declarative design aims at "a kind of executable specification": a precise description of properties **actually controls the software** (through reflection or code generation). Evans calls it "a kind of Holy Grail of model-driven design."

**Two failures observed more than once** (p. 192):
1. a declaration language **not expressive enough**, in a framework that makes extension very difficult;
2. code-generation techniques that **cripple the iterative cycle** by merging generated code into hand-written code — regeneration becomes destructive.

Typical result: **impoverishment of the model**, developers "trapped by the framework's limits," practicing *design triage* to ship something. What works: a **narrowly scoped framework** that automates one precise, tedious aspect (persistence, mapping), leaving design free.

**Rule-based programming** (sidebar, p. 192): rule engines often add *control predicates* for performance; this control code reintroduces side effects, behavior is no longer dictated by the rules, and reordering rules produces unexpected results. "Everyone must follow the framework's rules to get the benefits of a declarative program."

**DSL** (p. 192-193): maximum expressivity and **the strongest connection with the UBIQUITOUS LANGUAGE**, but refining the model requires modifying the language (grammar, interpretation, libraries), and client code becomes difficult to refactor. Relevant use: **very mature models**, possibly with a client written by another team — with the risk of a "poisonous distinction between very technical framework builders and technically unskilled application builders" (Evans notes this is not inevitable).

**Pragmatic conclusion (p. 193)**: INTENTION-REVEALING INTERFACES + SIDE-EFFECT-FREE FUNCTIONS + ASSERTIONS already provide the essentials. "A supple design can make possible, for client code, a *declarative style* of design." It is the **style** that is targeted, not the framework.

---

## 9. Extending SPECIFICATION in declarative style (p. 193-199)

`and`, `or`, `not` are **closed on predicates**: combinations of SPECIFICATIONS exhibit a CLOSURE OF OPERATIONS. The argument is then typed on an abstraction:

```java
public interface Specification { boolean isSatisfiedBy(Object candidate); }
```

`ventilated.and(armored)` describes a product that is both volatile and explosive; `(ventilated.not()).and(armored.not())` forbids storing sand in a specialized container. "The ability to build complex specifications from simple elements increases the expressiveness of the code."

**Implementation** (fig. 10.13): `Composite Specification` (COMPOSITE) with `Leaf Specification` and the `And` / `Or` / `Not` nodes (DECORATOR for `not`). Evans accepts the simplicity: effective or not, "the important thing is a model that captures the key concepts of the domain, with an implementation faithful to that model."

**Two cost warnings, to cite in review**:
- Implement only the operators actually needed; `and` is often enough, it is "the most used and the least complex."
- Lived counterexample: a more elaborate version "produced millions of very fine-grained objects that helped bring the system down" (p. 196). The alternative (specification encoded as an interpreted string, operators as FLYWEIGHT) saves objects and memory but "requires more sophisticated developers."

**Subsumption** (p. 197-199): `boolean subsumes(Specification other)` — a stricter specification could replace the other without neglecting any requirement. Equivalent to **logical implication**. Use: list products whose regulatory requirements have been **tightened**, without revalidating the whole inventory. Easy for a threshold (`threshold >= other.getThreshold()`, hence `votingAge.subsumes(drivingAge)`), simple with `and` alone, but "when `or` and `not` come into play, these proofs become much weightier." Rule: give up some operators **or** subsumption; if both are necessary, assess whether the benefit justifies the difficulty.

---

## 10. Carving off subdomains, drawing on formalisms (p. 200)

- **Carve off Subdomains**: "You do not have to tackle the whole design at once. Pick away at it." Isolate a part of the model that is specialized mathematics, move error handling into a framework. At each step, not only is the module clean, but **what remains is smaller and clearer**. Refer to GENERIC SUBDOMAINS.
- **Draw on Established Formalisms**: accounting, predicate logic, specialized mathematics. "Many domains contain some somewhere. Look for it. Extract it. Specialized mathematics is clean, combinable by clear rules, and people find it easy to understand."

### Integrative case study: Shares Math (p. 200-206)

The complete journey, in four steps — the book's best example showing that supple design **is obtained in stages**, not all at once.

1. **Initial design.** `Loan` holds a `Map` of `Share` (`owner`, `amount`); `distributePrinciplePayment(double)` **computes and modifies**. It works.
2. **Separate commands and functions.** `calculatePrinciplePaymentShares(double) : Map` and `applyPrinciplePaymentShares(Map)`. Better — but code multiplies with each transaction type (`applyDrawdown`, `calculateFeePaymentShares`…). "Perhaps this is the point where the granularity is too coarse."
3. **Make an implicit concept explicit.** The rules do not concern isolated shares but **groups** of shares: birth of **`Share Pie`**, an ENTITY with local identity in the `Loan` AGGREGATE. `Loan` delegates. "Loan is simplified […] Yet the calculations have not really become more versatile or easier to use."
4. **VALUE OBJECT + closure.** `Share Pie` becomes a VALUE OBJECT: `increase` / `decrease` are forbidden, the whole Pie is replaced. Then closure: instead of "increasing" a Pie, you **add two Pies**. Result, four operations: `prorate(Money) : SharePie`, `plus(SharePie) : SharePie`, `minus(SharePie) : SharePie`, `getAmount() : Money` — each stated by a common-sense assertion ("the whole is the sum of its parts," "the difference between two Pies is the difference between each owner's share").

The final gain (p. 205-206): the `Loan` code reads like a **definition of the business**, not like a computation.

```text
calculatePrinciplePaymentDistribution = getShares().prorated(paymentAmount)
applyPrinciplePayment               = setShares(shares.minus(paymentShares))
```

Three properties make recombination easy: complex logic encapsulated in specialized VALUE OBJECTS; no side effects (hence free use in intermediate computation, including analytical); closure (each operation produces a Pie or an amount).

---

## 11. Analysis patterns (ch. 11, p. 207-217)

**Definition quoted (Fowler 1997)**: "groups of concepts that represent a common construction in business modeling" (p. 207).

Evans's position, in three points:
- "They are **not** ready-made solutions": they short-circuit costly trial and error, then you refactor.
- They carry an **implementation discussion**, not just concepts.
- Danger: discussing them **out of context** "opens the fateful split between analysis and design, which is the primary motivation of MODEL-DRIVEN DESIGN."

**Example 1 — Account / Entry / Accrual (p. 208-212).** A nightly batch transmits amounts to the legacy general ledger. The *Account* pattern says: do not track a balance, track each **Entry**, never deleted; the balance is the combined effect. The dialogue with the expert is the heart: `Entry` is adopted immediately ("one could see a history of all accruals"); `Transaction` (double entry) is **rejected** — payments can be deferred, and the pattern assumes atomic creation. Then the expert corrects the framing: "these payments are not necessarily late, there is a lot of flexibility." The word **accrual** is adopted: "we recognize an expense or revenue when it is incurred, regardless of when the money actually changes hands."

Two distinctions of a different nature, explicitly separated (p. 212):
- `Payment` vs `Accrual`: **domain concepts**, genuinely different responsibilities;
- `Fee Payment` vs `Interest Payment`: **implementation trade-off** (separate tables interpretable without executing the program). "I slipped this in to represent the *rub of reality* that we run into all the time. We have to make the compromise that has an acceptable effect on our MODEL-DRIVEN DESIGN, then keep going without being derailed."

**Example 2 — Posting Rules (p. 212-216).** "Sometimes there are parts of our programs that we do not even suspect harbor useful domain models. […] Analysis patterns are particularly useful for showing us these blind spots." The nightly batch, "the place where things were swept under the rug," contained implicit domain logic.

The **Posting Rule** pattern: a new `Entry` in an input account triggers a rule that derives an Entry and inserts it into an output account. Three trigger modes, to bring into the UBIQUITOUS LANGUAGE — "as important to the pattern's success as the object definitions":
- *eager firing* (immediate, "the most obvious but typically the least practical");
- *account-based firing* (deferred, triggered by a message to the Account);
- *posting rule-based firing* (an external agent triggers, the rule fetches its entries).

The dialogue shows critical appropriation: the `Posting Service` becomes a FACADE over the accounting API ("it also gives it an INTENTION-REVEALING INTERFACE for posting to the legacy"); the `Method` class is **deleted** after reviewing vocabulary (the amount is always full, it is the rule that knows the destination account).

**Accepted trade-offs, and discomfort kept**: the developers depart from the pattern, have rules found by SINGLETON rather than by accounts. "They both felt that conceptually it would have been better to associate Posting Rules only with Accounts […] They hoped that later refactorings and deeper insight would bring them back there" (p. 216). **A documented compromise is not a forgotten compromise.**

**Final rule on vocabulary (p. 217)**: when using the term of a known analysis pattern, **keep the core concept intact** whatever the evolution of form. Otherwise change the name too. Reason: the pattern embeds an understanding that avoids problems, and "your UBIQUITOUS LANGUAGE is enriched when it includes widely understood terms."

And the distinction from code reuse: "A model, even a generalized framework, is a complete, functional whole, while an analysis is a kit of model fragments."

---

## 12. Design patterns as domain patterns (ch. 12, p. 218-229)

**Thesis**: *some* design patterns can serve as **domain patterns**, provided there is a **shift of emphasis**. They must be read on **two levels simultaneously**: "at the first level, they are technical design patterns in the code. At the second, they are conceptual patterns in the model" (p. 218).

### STRATEGY, alias POLICY (p. 219-222)

**Therefore (p. 219)**:
> Factor the variable part of a process into a separate "strategy" object **in the model**. Separate a rule and the behavior it governs. Implement the substitutable rule following STRATEGY. Several versions represent different ways of doing the process.

**Essential nuance**: "the conventional view of STRATEGY emphasizes the ability to substitute different algorithms; its use as a *domain pattern* emphasizes its ability to **express a concept**, generally a process or a policy rule" (p. 219-220).

**Example (p. 220-222)**: routing. Diagnostic symptom: "a close examination of the routing code would reveal conditionals in every computation, making the fast/cheapest decision appear everywhere." Solution: `find(Specification, LegMagnitudePolicy) : Itinerary` with `Leg Time Magnitude` and `Leg Money Magnitude`. The service handles all requests unconditionally.

The real gain is not flexibility but **the statement of the domain**: "The Routing Service chooses an Itinerary of minimum total Leg magnitude according to the chosen STRATEGY." And the pattern's technical consequences remain valid: clients must know the available strategies (a modeling concern), and stateless strategies can be shared if the number of objects becomes a problem.

### COMPOSITE (p. 223-228)

**The preliminary test, to apply before any use**:
> "You can find a case where it is convenient to move recursively among associated objects, but is it a real whole-part hierarchy? Have you found an abstraction under which all the parts are truly of the same conceptual type?" (p. 223)

**Criterion of power, often neglected**: "It is a relatively obvious pattern structurally, but designers often do not push themselves to flesh out the operational level. […] **This rigorous symmetry is the key to the pattern's power.**" In other words: meaningful questions must be askable indifferently of a leaf or a container.

**Example (p. 224-228)**: itineraries. The initial model sees an "arbitrary, undifferentiated chain of legs"; experts see **five logical segments** (origin door, pre-carriage, main carriage, on-carriage, destination door), planned by different people. The model respecting these distinctions loses "uniformity of handling in the operational plan" and complicates all traversals. Hence "routes made of routes": abstract `Route`, `Composite Route`, `Transport Leg` and `Door Leg` as leaves.

**Final warning**: "A design pattern should only be applied when it is necessary" (p. 228). Before needing distinct segments, the project got along very well without COMPOSITE.

### Why not FLYWEIGHT? (p. 229)

Good example of a pattern with **no correspondence to the domain model**. Reusing an expensive VALUE OBJECT as a FLYWEIGHT is "an **implementation option** available for VALUE OBJECTS and not for ENTITIES." COMPOSITE, by contrast, applies to **both** views — the essential trait of a domain pattern.

**Single selection criterion (p. 229)**:
> "The only requirement is that the pattern says something about the conceptual domain, and is not merely a technical solution to a technical problem."

---

## 13. Bringing the Pieces Together (ch. 13, p. 230-232)

**Three foci of attention** (p. 230): live in the domain; keep looking at things differently; maintain an uninterrupted dialogue with experts.

**Initiation**: refactoring toward insight can start from a code problem, but also "even when the code looks clean," if the model's language seems disconnected from experts or if new requirements do not fit naturally. "Seeing the trouble spot is often the hardest and most uncertain part."

**Exploration teams** (p. 230-231): four or five people, including an expert, **thirty minutes to an hour and a half** of brainstorming with sketches and scenario walkthroughs. Then code — or let it rest a few days. Three keys:
- **self-determination**: the team assembles on the fly and dissolves;
- **scope and sleep**: "two or three short meetings spaced a few days apart should produce a design worth trying. Letting it drag on does not help. If you are stuck, you are probably taking on too much at once";
- **exercise the UBIQUITOUS LANGUAGE**: the result of the effort is a **refinement of the language**, which the initiators will formalize in code.

**Prior art**: domain literature, analysis patterns, design patterns, established formalisms. The thread: treat model and design **in parallel**, without inventing everything.

**Summary definition of supple design (p. 231)** — the most compact in the book:
> "A supple design communicates its intent. It is easy to anticipate the effect of running the code, and therefore easy to anticipate the consequences of changing it. It helps limit mental overload, mainly by reducing dependencies and side effects. It is founded on a deep model of the domain that is fine-grained only where it is most critical to users. This produces flexibility where change is most frequent, and simplicity elsewhere."

**When to refactor — Therefore (p. 232)**:
> Rework when: the design does not express the team's current understanding; important concepts are implicit in it and you see how to make them explicit; you see an opportunity to make an important part more supple.

**The limits, just as explicit (p. 232)**:
> "Do not rework the eve of a release. Do not introduce 'supple designs' that are mere demonstrations of technical virtuosity and do not touch the core of the domain. Do not introduce a 'deeper model' you could not convince a domain expert to use, however elegant it looks."

On justification: requiring a benefit calculation before any refactoring "makes an already difficult thing impossibly difficult, and tends to stifle refactoring (or drive it underground)." "If you wait until you can fully justify a change, you have waited too long."

**Crisis as opportunity** (p. 232): the pace of refactoring toward insight is that of **punctuated equilibrium** — long periods of regular refinement, then a breakthrough that shakes everything. The situation looks like a crisis: obvious inadequacy, gaping hole, opaque area, false statements. "This means the team has reached a new level of understanding. From their now-elevated viewpoint, the old model looks poor."

---

## Smell → remedy table

| Observed smell | Pattern to examine | Page |
|---|---|---|
| You must read the implementation to use a class | INTENTION-REVEALING INTERFACES | 172 |
| A method computes **and** modifies state | SIDE-EFFECT-FREE FUNCTIONS | 175 |
| Impossible to anticipate the effect of a call | ASSERTIONS | 179 |
| The same rules shattered across several classes | CONCEPTUAL CONTOURS | 183 |
| A computation class drags ten dependencies | STANDALONE CLASSES | 188 |
| The client handles `Iterator`, loops, accumulators | CLOSURE OF OPERATIONS | 190 |
| A validation rule duplicated in selection | SPECIFICATION | 158, 193 |
| `if`s on a selection criterion scattered in a service | STRATEGY | 219 |
| Manual recursion to aggregate a hierarchy | COMPOSITE | 223 |
| A `Manager` class with no domain concept | SERVICE (drift) | 75 |
| A declarative framework that impoverishes the model | Declarative design — warning | 192 |

## Review checklist — supple design

- [ ] Do the names state the **effect**, never the **means**? Are they in the domain language?
- [ ] Are commands separated, trivial, with no return of domain data?
- [ ] Do complex computations live in VALUE OBJECTS?
- [ ] Are post-conditions and invariants stated (code, test, or document) — and do they **make common sense**?
- [ ] Does the split follow a domain contour, or a stopgap of the current code?
- [ ] Is every remaining dependency defensible as fundamental?
- [ ] Are value operations closed (return = type of arguments)?
- [ ] Does a design pattern used say something about the domain, or only about technique?
- [ ] Is the pattern used **necessary**, or anticipated?
