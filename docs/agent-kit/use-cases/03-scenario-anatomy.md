# Anatomy of a scenario

## The template's three conditions

### Precondition

The precondition is what the system **guarantees** to be true before the use case. It is **never re-checked** in the scenario (p. 54).

Passing test: "do you want the programmers to go to the trouble of making sure this use case absolutely does not start if the condition is false?" If yes, it is a precondition (p. 54).

Conditions that are "often true but not guaranteed" are therefore excluded: "the person has already submitted a request" is not a precondition, the system must handle an empty request (p. 54). These conditions go into the **context of use** (p. 55).

**Consistency test**: if an extension names the failure of a precondition, one of the two texts is wrong (p. 132).

### Success end condition

It states **which stakeholder interests are satisfied** at the end. It is written in the present or present perfect: "the claimant has been paid, the claim is closed, the settlement is logged" (p. 55).

Passing test: each stakeholder, on reading it, recognizes that their interest is satisfied (p. 55).

The book points out the most often forgotten one: **logging and accounting** (p. 55, 133).

### Failure protection

What remains true if the goal is abandoned. Often empty when there is nothing interesting to say — an interrupted order sends nothing and debits nothing (p. 56).

Typical form: "The account was only debited if the cash was successfully dispensed" (p. 56, 133).

The book recommends writing it **before** the main success scenario: you think about protections while writing, instead of discovering them afterward (p. 133).

## Main success scenario

> The main success scenario is the most common, or perhaps easiest to understand, scenario. […] it definitely will contain no failures. (p. 56)

It is not necessarily the shortest: it is the one that serves as the basis. Other successes attach to it as extensions (p. 56).

### Three kinds of actions

1. an **interaction** between two actors;
2. a **validation**;
3. an **internal state change** (p. 45, 57).

Each action exists to serve or protect a stakeholder's interest (p. 44-45).

### Basic form

```
At time z, actor y does x to actor w with data v
```

Three canonical forms (p. 57):

- `Actor1 verbs actor2 with some data.`
- `The system verifies that the something meets some criteria.`
- `The system changes the something to reflect something.`

### Five writing rules

**1. The step moves the process forward.** The degree of progress depends on the level: a white use case step advances a whole user goal (p. 57). If a step advances too little — "User hits the tab key" — ask "why?" until you get the real goal: "User enters name and address" (p. 58).

**2. Say who has the ball.** At each step, an actor has the ball; it is the subject of the sentence. At the end of the step, another has it (p. 58).

**3. Eighth-grade grammar.** "Noun… verb… direct object… prepositional phrase." If the first noun is missing, you no longer know who has the ball (p. 58).

**4. Bird's-eye view.** Write the play, not the system's view outward. Not: "Get ATM card and PIN. Deduct amount." Yes: "The customer puts in the ATM card and PIN. The system deducts the amount" (p. 59).

**5. "Verify", not "check".** "Checks" immediately invites "if the check passed…", which is not a goal. Use *verifies*, *validates*, *ensures*, *establishes* (p. 59).

### Intent, not interface

A step says what the actor wants to accomplish, not the gestures they make. A dialogue description makes requirements longer, more fragile and more constrained; it belongs to interface design (p. 59). Constantine and Lockwood call *essential use cases* those that capture interface semantics (p. 60).

### Size

The book has never seen a good use case with more than **11 steps**; it recommends **2 to 11** (p. 58, 116). Beyond that, merge steps or raise the goal level.

## Idioms

| Idiom | Use |
|---|---|
| `User has System A kick System B` | the actor controls the timing, the system delegates to a secondary actor (p. 60) |
| `Do steps x-y until condition` | repetition; the repetition note is not numbered (p. 60-61) |
| `Steps 3-5 can happen in any order` | explicit partial order (p. 62) |

The book reminds us that "sequence" is a euphemism for **partial order** (p. 41-42). Numbering does not mean the order is imposed.

## Numbering

Numbers serve **to reference a step** in extensions, not to impose a sequence (p. 62).

Cost: writing energy. Benefit: precision of references. On a project with strong direct communication, the *casual* form without numbers is enough; on a critical project, the numbered *fully dressed* form helps verify quality (p. 63).

Notes to the reader are not numbered (p. 62).

## Acceptable and unacceptable styles

| Style | Verdict |
|---|---|
| complete sentence ("The customer enters…") | acceptable (p. 63) |
| play script (`Customer: enters…`) | acceptable (p. 64) |
| play script with abbreviations (C:, S:) | acceptable if defined at the top (p. 64) |
| comma-separated item list | acceptable in a draft (p. 64) |
| tabulated item list | acceptable when the list grows long (p. 64) |
| `3. Enter "withdrawal" and amount` | **rejected**: the actor is missing (p. 64) |
| `3. The customer checks to see whether…` | **rejected**: that is not the goal (p. 64) |
| `if … then … else` in the main success scenario | **rejected**: unreadable from the second `if` on (p. 69) |

## *Fully dressed* template

```
Use Case: <number> <goal, active verb group>
Context of use: <normal occurrence, if necessary>
Scope: <design scope>
Level: <Strategic | User-goal | Subfunction>
Primary Actor: <role>
Stakeholders & Interests: <stakeholder — interest>
Precondition: <what the SuD guarantees>
Success End Condition: <state of the world on success>
Failed End Protection: <state of the world if the goal is abandoned>
Trigger: <what triggers it, including a time event>

Main Success Scenario
1. …

Extensions
<step><letter>. <condition>: <action or sub-use case>

I/O Variations
<variations that fork the scenario>
```

Reproduced from p. 65. The *casual* template contains the same information in paragraphs, without numbers (p. 63, 66).

## Alternative formats

| Format | What it brings | Limitation |
|---|---|---|
| one numbered column | precise references to steps | writing energy |
| one-column table | visual readability | visual noise from lines (p. 66) |
| Wirfs-Brock's two columns | separates actor and system | long, does not handle secondary actors (p. 67) |
| RUP, paragraphs | familiar in enterprises | verbose (p. 67-68) |
| sequence diagram | navigation tools | unreadable for the sponsor, hidden text (p. 70, 136) |
| UML use case diagram | table of contents | no sequence, no data, no sending actor (p. 71) |

The book concludes: "use cases are fundamentally a text form" (p. 71, 139). Diagrams **augment** the text, they do not replace it.
