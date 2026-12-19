# Part I — Language and model (p. 12-48)

Three patterns, one mechanism: the model must be **spoken**, **written in the code**, and **wielded by those who code**. None works without the other two.

---

## 1. Domain, model, diagram

- **Domain**: "the sphere of knowledge and activity around which the application logic revolves" (p. 12). Rarely computer science.
- **Model**: "a selectively simplified and consciously structured form of knowledge" (p. 12). It is **not** a diagram, nor the expert's raw knowledge: it is an abstraction chosen **for its usefulness** (p. 13).
- A model serves three purposes (p. 13):
  1. dictate the design shape of the core of the software;
  2. be the backbone of a language shared by the whole team;
  3. be distilled knowledge, the way the team has structured the domain's knowledge.

**Operational consequence**: a diagram, document, or glossary that changes neither the code nor the conversations is not the model. "The model is not the diagram" (p. 32, 292).

---

## 2. Knowledge crunching (p. 15-23)

The founding story (PCB) gives the concrete method: draw during discussions, walk through scenarios aloud with the model's objects, have the expert correct them, code a minimal prototype to close the loop.

**Five success factors, stated by the author** (p. 18-19):
1. tie model and implementation **as early as possible**;
2. cultivate a language based on the model;
3. a model **rich in knowledge**: objects carry behavior and enforce rules;
4. a **distilled** model: concepts are added, but also **abandoned**;
5. treat discussions as "model laboratories".

**Two practices explicitly condemned** (p. 19):
- the analysts' **waterfall**: "knowledge flows in one direction, but it does not accumulate";
- **iteration without abstraction**: useful features are delivered, but the software never reaches the stage where "powerful new features unfold as corollaries of old ones".

**Partial failure is normal**: the feature that launched the project (probe simulation) was abandoned along the way; the initial freight model (ships, containers) was overturned into "transfers of responsibility" (p. 20, 23). "Knowledge crunching is an exploration, and you cannot know where you will end up" (p. 23).

**What an agent must retain**: do not freeze a model before walking through real scenarios; accept deleting a concept that has become useless; never present an initial model as final.

---

## 3. UBIQUITOUS LANGUAGE (p. 25-30)

**Problem**: experts and developers translate for each other. "Translation is always inaccurate and masks gaps in understanding" (p. 25). The few bilingual people become bottlenecks; the same words end up meaning different things (**false cognates**) and the software no longer fits together.

**Therefore (p. 26)**:
> Use the model as the backbone of a language. Commit the whole team to exercising it relentlessly, in speech as well as in code, diagrams, and documents. Smooth out difficulties by trying alternative phrasings — which reflect alternative models — then refactor the code (classes, methods, modules) to conform.

**Derived rules**:
- The language is used **first to talk**, then to write. "Modeling out loud" (p. 29) is the tool: describing a scenario aloud with the model's objects reveals rough edges.
- A term used by experts but absent from the design is an **opportunity**, not a detail ("itinerary," p. 146).
- **One language per team.** "Do not shield business experts from the model": "if sophisticated business experts do not understand the model, there is something wrong with the model" (p. 30).
- Technical dialects are **extensions** of the language, never competing vocabularies for the same domain (p. 30).

**Documents and diagrams (p. 31-34)** — only two criteria:
1. a document must not redo what the code already does well;
2. it must be **involved in the project**: if its terms appear neither in conversations nor in code, it is useless. Archive it; do not maintain it "out of discipline".

Explicit rejections: the exhaustive UML diagram ("at once too complete and too incomplete," p. 32), code generation from UML ("every attempt I have seen has been counterproductive," p. 32), the idea that code speaks for itself ("a method name can be ambiguous, misleading, or out of date," p. 33).

---

## 4. MODEL-DRIVEN DESIGN (p. 37-40)

**Two symmetrical failures** (p. 37): a beautiful analysis model never tied to the code; code built without a model. "The end product of both processes was very similar": unreadable, unmaintainable, without intent.

**Problem**: the separate analysis model is **abandoned as soon as coding starts**, and the second pass is done without discipline. The gap is "fatal": insight from analysis does not feed design, and vice versa (p. 38-39).

**Therefore (p. 39)**:
> Design a portion of the system to reflect the model **very literally**, so that the mapping is obvious. Revisit the model and modify it so that it implements naturally. Demand **a single model** that serves both purposes well. Have a model, and tie the implementation slavishly to it.

**Three consequences**:
- If a new language appears during implementation, **the model has changed**: the change must come back into the discussion (p. 40).
- The model must be **shaped for implementation**: an impractical model is replaced, not forced.
- The design becomes the document: conceptual cut lines are also refactoring lines.

**Paradigms (p. 40-42)**: the pattern demands a literal correspondence, hence a tooled modeling paradigm. Objects fit; Prolog fits logic; procedural code does not capture the domain's active aspects — except mathematical domains where functions *are* the concept.

**Canonical example: the PCB "bus" (p. 41-45)**. Engineers wrote scripts that inferred a concept (the bus) by string sorting and naming conventions. "What they were trying to do was supplement the domain model of the tool with the concept of a bus" (p. 43). Model-driven design makes `Bus` explicit, with `AbstractNet.assignRule()` and `Net.assignedRules()` aggregating the bus rules. The test targets the concept, not the naming convention. Outcome: the scripts scale up to twenty operations, not beyond.

**"Letting the bones show" (p. 45-46)**: when the model reflects users' real concerns, the model can be exposed in the interface. The Internet Explorer favorites example (a favorite = a shortcut file) shows the cost of a hidden model: incomprehensible error messages, silently modified data.

---

## 5. HANDS-ON MODELERS (p. 47-48)

**Thesis**: "software development is all design"; separating modeling from programming breaks MODEL-DRIVEN DESIGN.

**Story**: a modeler forbidden to code produces a "beautiful core model" that will never be put to work, for two reasons — intent is lost in transmitting details ("the overall effect of a model can be very sensitive to details"), and performance implications surface only months later, too late.

**Therefore (p. 48)**:
> Any technical person contributing to the model must spend time touching the code. Anyone responsible for changing the code must learn to express a model through the code. Every developer participates in the model discussion and has contact with business experts.

Formula to remember: "The programmers are modelers, whether they like it or not" (p. 48).

---

## Warning signs — Part I

| Observed signal | What the book says about it | Page |
|---|---|---|
| The model lives in a document, not in the code | Analysis/design dichotomy; the model will be abandoned | 38 |
| Two people use the same word differently | False cognate, "more insidiously harmful" | 241 |
| Experts do not understand the diagrams | "The model is not right or is not well expressed" | 141 |
| A diagram contains every object in the code | No one sees the forest for the trees | 32 |
| A developer must read the implementation to use a class | The value of encapsulation is lost | 172 |
| A concept exists only as a script or a query | The model is incomplete, not the tool | 43 |
| A "perfect" model on paper is not implementable | Look for another model, do not force this one | 39 |

## What Part I forbids

- Producing a glossary or diagram with no effect on the code.
- Treating a model as final once validated by experts.
- Shipping a feature "because it is simpler" when it hides a business rule in a guard clause (p. 22).
- Confusing an explanatory (pedagogical) model with the design model (p. 34).
