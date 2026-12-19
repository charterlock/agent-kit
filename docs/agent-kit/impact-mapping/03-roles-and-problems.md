# Roles of the map and problems it solves

This file answers two questions: **what a map is used for in an organization** (p. 35-41) and **which planning ailments it dissolves** (p. 42-46). This is the book's argumentative part; the method part is in `05-construire-la-carte.md`.

## 1. The book's position: between two worlds

Adzic places the method between two families that do not talk to each other (p. 37):

| Family | What it does well | What it lacks |
|---|---|---|
| Goal-oriented requirements engineering | provides a big picture, starts from goals | stops at the upstream phase; where classic specification techniques begin |
| Iterative delivery and lean startup | integrates delivery learning into scope | lacks a big picture; iterative plans remain myopic |

The map "builds the bridge": it enables strategic planning and the big picture while remaining a support for learning through delivery and for roadmap management (p. 37). It represents scope in a way that can **evolve, be reprioritized, grow and shrink** when market opportunities or knowledge change.

## 2. Three roles

The book distinguishes three uses, each with its **conditions of use** — it is those conditions that make the role operational.

### 2.1 Strategic planning (p. 38-39)

**Use**: engage senior business and technical experts at the start of a product module or project milestone to create a shared understanding of scope — not from a technical point of view, but a business one. Visual meeting techniques ensure that decision-makers share the key assumptions, which aligns everyone on the vision.

**Documented side effect**: the map's structure facilitates a good discussion and lets the group benefit from the wisdom of crowds. This often uncovers **quick wins** and cheaper, faster alternatives than the initial suggestions, for the same results (p. 38).

**Conditions**:

- **strategic goals** — "impact mapping is not applicable to maintenance mode projects" (p. 38);
- participation of **senior decision-makers and senior technical experts** (p. 39).

### 2.2 Defining quality (p. 39-40)

**Use**: the map shows the impacts that technical deliverables are supposed to produce, from the business point of view. This visualization defines the expected quality at the overall level and ensures that everyone shares the same understanding.

**Reversing the role of tests.** "The role of tests becomes to prove that deliverables support desired actor behaviors, instead of comparing software features against technical expectations" (p. 39). And the harsh consequence: a deliverable that supports no impact, even if it works correctly from a technical point of view, **is a failure** and must be treated as a problem, improved or removed.

**Conditions**:

- agreement that the purpose of deliverables is to support behavior changes;
- agreement on **metrics** that express stakeholders' expectations for those changes (p. 40).

### 2.3 Roadmap management (p. 40-41)

**Use**: the map communicates scope, goals and priorities, but also the assumptions **at two levels**:

1. a deliverable will produce a behavior change in an actor, hence an impact;
2. once the impact is achieved, the actor will contribute to the overall goals.

**What this enables**: once a deliverable is delivered, you measure the actual behavior change and the impact on the goal, then re-evaluate the strategy — continue on the same part of the map or go elsewhere (p. 40).

**Conditions**:

- agreement that the purpose is to reach a business goal, not to deliver a predefined scope;
- frequent, iterative releases to measure progress;
- agreement on metrics that express expectations for the central goal (p. 41).

## 3. Five problems the map solves

The book presents this as the method's unique feature: quickly solving common planning and delivery problems (p. 42).

| Problem | Map mechanism | Page |
|---|---|---|
| **Scope creep** | the deliverable → goal match makes it possible to measure when the goal is reached and to stop; once the impact is obtained, other ideas in that area are stopped | 42-43 |
| **Wrong solutions** | the deliverable is put back in the context of the goal: a solution looking for a problem, or serving another goal, is immediately visible; deliverables grouped by impact make over-sizing visible | 43 |
| **Pet features** | a feature that supports no desired activity has no place on the map; it can be set aside or deferred | 44 |
| **False assumptions** | assumptions are shown, hence tracked and validated; if the market opportunity changes, you know what is no longer relevant | 44 |
| **Ad hoc prioritization** | features are put in the context of behavior impacts, which allows stakeholders to connect a feature to a benefit and decide which impact to support first, or which actor to satisfy first | 45-46 |

Two points from the text deserve to be kept:

- **On over-sizing**: because deliverables are grouped by impact, "it is easy to argue that more complex solutions should be set aside or at least deferred until the simpler suggestions are proven wrong" (p. 43).
- **On large organizations**: the map also serves to communicate the big picture to many stakeholders who must coordinate their decisions, which aligns expectations and enables trade-offs between departments (p. 46).

## 4. What these roles require, and what they exclude

| Role | What you need | What not to expect |
|---|---|---|
| Strategic planning | strategic goals; senior decision-makers and experts | a detailed project plan; use on a maintenance project |
| Quality definition | agreement on the behavioral purpose of deliverables; impact metrics | a technical definition of quality; a test that compares against specifications |
| Roadmap management | agreement on the goal rather than scope; frequent releases; goal metrics | a scope commitment; a frozen roadmap |

## 5. What this file does not say

The book describes **no governance model**: who convenes the session, who arbitrates when decision-makers disagree, how the map fits into a portfolio. Nor does it address the case where decision-makers refuse to attend: it only says that without them the exercise is "pretty much useless" (p. 110).
