# Part III (1/2) — Deep model, implicit concepts (p. 133-169)

Thesis of the part: good models are not deduced from requirements; they are **discovered** through iterations, by crunching knowledge and refactoring.

---

## 1. Refactoring toward insight (p. 133-135)

Refactoring "re-designs without changing functionality." Two levels above micro-refactoring:
- **refactoring toward patterns**: a higher-level technical target;
- **refactoring toward a deeper model**: "the refactorings with the greatest impact are those motivated by new insights into the domain" (p. 133).

Key point for an agent: **do not look for a recipe**. "Modeling is as inherently unstructured as any exploration" (p. 133-134).

**Deep model** (p. 134): "a lucid expression of the primary concerns of domain experts and their most relevant knowledge, shedding superficial aspects." Practical signature: **a simple language that business experts like to use**.

**Loop**: a deep model makes an expressive design possible; a supple design in turn feeds discovery. "A well-worn glove becomes supple where the fingers bend" (p. 135).

---

## 2. Breakthrough (p. 136-144)

**Returns are not linear** (p. 136): long periods of small gains, sometimes "a shock." "It is not a technique; it is an event."

**The syndicated loans case** — the most useful demonstration:
- Initial model: `Facility` (limit), `Loan` (amount), `Investment`, `Loan Investment` (investor).
- Symptoms: "we kept stumbling over unexpected requirements that complicated the design"; and **rounding inconsistencies** that resist increasingly complex algorithms. "In a $100M deal, nobody cares where the pennies go, but they do not trust software that cannot account for them meticulously" (p. 137).
- Diagnosis: the model linked the facility and loan shares **in a way that did not match the business**.
- Breakthrough: "Investments" and "Loan Investments" were only two cases of a general concept — **shares**. "Shares of a facility, shares of a loan, shares of a distribution. Shares of any divisible value" (p. 140).
- Result: `Share Pie` with `prorate`, `plus`, `minus`, invariant `{sum of Share.amount = 1}`; `Loan Adjustment` disappears, "a great deal of special-case logic is eliminated."
- Two very instructive hindsight signals:
  - "Loan investment" was **not a banking term**. The experts had said they did not understand it; they had deferred to the developers. "In reality, we had created it based on our incomplete understanding of the domain" (p. 141).
  - Experts often said the diagrams were "too technical." "I came to regard such warnings as a signal that the model is not right or is not well expressed" (p. 141).

**The decision to refactor** (p. 141-142): three weeks without stable stopping points, no test coverage at the time, real fear. The decision rests on four questions: how long to regain functionality? can it be solved without? can we move forward without? is it the right thing to do? Then the project lead takes on the pressure personally. Done in three weeks, "surprisingly smoothly."

**Operational lessons**:
- Do not paralyze yourself trying to provoke a breakthrough: push the predictable levers (knowledge crunching, language, explicit concepts, supple design, distillation) — "generally a precursor of breakthroughs" (p. 143).
- Document the decision and its cost, not only the elegance of the new model.
- After a breakthrough, a **cascade** is common: in the loans case, a missing ENTITY ("Transaction") appeared afterward, when the field of vision became clearer (p. 143).

---

## 3. Making implicit concepts explicit (p. 145)

"This process really kicks in when an important concept is recognized and made explicit." Four sources, to be used in this order:

### 3.1 Listen to the language (p. 145-148)

Signals: a term that summarizes something complicated; a diplomatic correction of your vocabulary; the puzzled look that disappears when you use a certain phrase; a term used by experts **and** developers but absent from the design.

**Not** "nouns are objects": hearing a word gives only a **lead**, to be shaped by conversation.

**The `Itinerary` case** (p. 146-147): the expert asks for the loading date for each leg; the developer answers that it is derivable and "the table is normalized." The expert uses the word "itinerary." The developer objects that it is "just a report." Then understands: "this itinerary is really the link between the booking and the operations." Six immediate benefits: more expressive service interface, decoupling of the routing engine and the tables, clear relationship between two applications, eliminated duplication, business logic brought back into the domain, expanded language.

Success criterion: "there is a change in the quality of the discussion" (p. 145).

### 3.2 Scrutinize the awkwardness (p. 148-152)

"The place to dig is the most awkward part of your design": the procedures that are complicated to explain, the place where each new requirement adds complexity.

**The case of miscalculated interest** (p. 148-152): the model has `Interest Calculator` / `Fee Calculator` and two payment histories. The sticking point: payments that do not fall on the due date. The expert corrects the framing — "these are not special cases, there is a lot of flexibility" — then uses the word **accrual**: "our earned interest and the payment are quite separate entries." First attempt rejected by the expert: "you just moved it from one place to another." Then: "this aggregate you have here is a bit **awkward**."

The word "awkward" in the expert's mouth is the signal. Result: `Asset` → `Accrual Schedule` (Daily Compound Interest, Monthly Fee) → `Income Accrual` → `Payment`. Five gains: enriched vocabulary, decoupled accrual and payment, ledger knowledge brought back into the domain, fees and interest unified without duplication, extension through new schedules.

### 3.3 Contemplate contradictions (p. 152)

Two experts, or the same expert at two moments, state logically incompatible things. Many are only vocabulary variations; "but there is a residue where two factual statements seem to contradict each other."

The model is **Galileo's paradox**: the Earth seems motionless, yet it turns. Holding both statements at once produces the inertial frame.

Two precautions: "it is impractical to reconcile all contradictions, and it may not even be desirable" (refer to ch. 14: several contexts can coexist); and contemplation remains useful even without resolution.

### 3.4 Read the book (p. 153)

The domain has a literature. Example: the developer with no access to the expert finds **accrual basis accounting** in an accounting book and no longer has to reinvent the discipline.

Two rules: always distill with the experts *of your* problem; and acknowledge what reading has not resolved (in the example, the "Calculators" survive, ledger knowledge remains outside the domain).

Underestimated side effect: the expert, seeing a developer take an interest in the business, then responds eagerly.

### 3.5 Try again (p. 154)

"I can follow half a dozen leads in conversation before I find one that seems clear enough to try. I will end up replacing that one at least once." Each change integrates an insight; each refactoring leaves the design more supple for the next.

"Trying to avoid missteps in design will lead to a lower-quality result because it will be founded on less experience" (p. 155).

---

## 4. Explicit constraints (p. 155)

A constraint is a category of concept in its own right. Extracting a rule into a method with a revealing name (`constrainedToCapacity(volume)`) makes it discussable and gives it room to grow (p. 156).

**Three signals that a method is no longer enough**:
1. evaluating the constraint requires data foreign to the object's definition;
2. related rules appear in several objects, forcing duplication or artificial inheritance;
3. the constraint is prominent in the domain but hidden in procedural code.

Then: factor it into an explicit object, with written invariants (`{sum(cargo.size) < voyage.capacity * 1.1}` for overbooking).

---

## 5. Processes as domain objects (p. 157)

Preliminary warning: "we do not want to make procedures a prominent aspect of our model." This concerns processes that **exist in the domain**.

Two treatments: a domain SERVICE (complex algorithm encapsulated) or a full-fledged object when several ways of executing the process exist (each variant becomes a STRATEGY).

**The criterion, to be retained as is**:
> "Is this something that domain experts talk about, or is it just part of the mechanics of the computer program?" (p. 157)

---

## 6. SPECIFICATION (p. 157-169)

### Problem

A simple test method (`isOverdue`) becomes `isDelinquent`, then handles grace periods, payment history, policies per product line. "The clarity of Invoice as a request for payment will soon be lost in the sheer bulk of the rule-evaluation code" (p. 157). Refactoring it toward the application layer is **worse**: "rules were separated from the domain layer, leaving behind a dead data object."

### Definition

> "A SPECIFICATION states a constraint on the state of **another** object, which may or may not be present. […] A SPECIFICATION can test any object to see if it satisfies the specified criteria" (p. 158).

**Therefore (p. 159)**: create explicit VALUE OBJECTS of predicate type, for specialized use.

### The three unified usages (p. 159)

| Usage | Question |
|---|---|
| Validation | Does the object satisfy what is required of it? |
| Selection | Which objects in this collection satisfy the criterion? |
| Construction to order | Build an object that will satisfy the criterion |

"These three usages are conceptually the same." Without the pattern, the same rule appears in different, even contradictory, guises.

### Relationship to the invariant — a distinction not to confuse

| | Invariant | SPECIFICATION |
|---|---|---|
| Who carries it | The object itself | A separate object |
| Who enforces it | The object, on every operation | No one: it **observes** |
| Scope | Its own state | The state of **another** object |
| Page | 156, 179 | 158 |

A `Bucket` guarantees `{contents <= capacity}`; a SPECIFICATION says whether a candidate satisfies a criterion, without modifying it.

### Declarative extension (p. 193-199, detailed in `04`)

Predicates are **closed** under `and`, `or`, `not`: they can be combined without introducing a new concept. This is where SPECIFICATION meets CLOSURE OF OPERATIONS.

### Cost, not to be forgotten

An overly elaborate implementation "produced millions of very fine-grained objects that helped bring the system down" (p. 196). Rule: implement only the operators actually needed; `and` is often enough.

---

## Checklist — applying this part

- [ ] Does every business term used by experts exist in the code or the glossary?
- [ ] Has the most painful area of the code been examined for a missing concept (rather than mechanically refactored)?
- [ ] Are business rules named, or hidden in `if`s and queries?
- [ ] Are the domain's prominent constraints objects, or procedural code?
- [ ] Are the modeled processes those the experts talk about, or implementation details?
- [ ] Is an identical selection rule and validation rule expressed only once?
- [ ] Does the proposed model fit in one sentence the expert can repeat?
