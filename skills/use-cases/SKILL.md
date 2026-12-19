---
name: use-cases
description: Use cases (Cockburn) — goal level, actors, main success scenario, extensions and failures. When writing a scenario with alternatives or judging a use case's completeness.
---

# Use cases — Alistair Cockburn

Full reference: `docs/agent-kit/use-cases/` (`02-actors-goals-scope.md` for goal levels, `03-scenario-anatomy.md` for the main success scenario, `04-extensions-and-failures.md` for branches, `06-writing-reminders-and-quality.md` for the passing tests).

**Scope**: this skill owns **writing a behavior as a scenario** — goal level, main success scenario, extensions, text quality. It owns neither story splitting (`user-stories`), nor acceptance testing as a code object (`outside-in-tdd`), nor the unit cycle (`tdd-by-example`).

**Reading premise**: a use case is "an exercise in writing natural language essays" (p. 115). It is not a notation: it is text meant to be read by a business expert and a developer. An unreadable use case is a wrong use case, even if it is complete.

## 1. Division of labor — who judges what

| Question asked | Skill |
|---|---|
| Is this story ready? Should it be split? | `user-stories` |
| At what level to describe this behavior, and which branches? | this skill |
| Which test proves the feature is done? | `outside-in-tdd` |
| How to code, test by test? | `tdd-by-example` |

**Watch out for the word "scenario".** Three objects circulate: Cohn's interaction narrative (p. 141-143 of his book), Cockburn's use case (one goal and all its sequences), and the kit's `Given / When / Then` test. This skill deals with the second. Do not translate one into another without saying so.

## 2. Hard rules

1. **A use case has a single goal**, that of a primary actor, expressed as verb + object (p. 15, 51).
2. **Name the scope and level before writing.** Without these two labels, two readers are not talking about the same object (p. 34-35, 22).
3. **The system is a black box.** A step says what the system must do, never how a component does it (p. 16, 135).
4. **No interface steps.** A step states the actor's intention, not the gestures (p. 59).
5. **Each step moves the process forward and names who acts.** If it does not move forward, it is at the wrong level: ask "why?" (p. 57-58).
6. **The main success scenario contains no failures**, and has 2 to 11 steps (p. 56, 58).
7. **No `if` in the scenario.** Branches go in the extensions (p. 69).
8. **List the extensions before handling them.** Writing the handling first exhausts the energy for the list (p. 72).
9. **A use case has two exits**: success and failure, each with its protected interests (p. 132).
10. **A precondition is guaranteed by the system and never rechecked** (p. 54, 132).
11. **The usage narrative is not the use case.** It serves as a warm-up, it specifies nothing (p. 17).
12. **A use case is not the requirements file.** It covers about 25% of requirements, the behavioral part (p. 18-20, 89).

## 3. Decision tree — at what level to write?

```
What am I asked to describe?
├─ the user reaches a goal in one sitting (2-20 min)
│   └─ USER GOAL level (blue, sea level) ......... this is the reference level
│      test: "can I go to lunch afterwards?" (p. 47)
├─ several user goals follow one another over days
│   └─ STRATEGY level (white) .................... context and table of contents (p. 48)
├─ it is a necessary sub-step, reused elsewhere
│   └─ SUBFUNCTION level (indigo) ................ extract only as needed (p. 49)
├─ it is a technical gesture (typing, clicking, opening a connection)
│   └─ too low: raise the goal, or do not write it at all (p. 58, 49)
└─ it is a complete business process
    └─ business use case, enterprise scope ........ same rules, other scope (p. 83-84)
```

**Goal level and scope are two distinct axes.** A blue use case can be written at enterprise or system scope; so can a strategy-level one. Label both (p. 34-35, 52).

## 4. Writing the main success scenario

| Rule | Form |
|---|---|
| Visible subject | the acting actor is the subject of the sentence (p. 58) |
| Simple grammar | subject, verb, direct object, complement (p. 58) |
| Bird's-eye view | "The customer puts in the card", not "Get card" (p. 59) |
| Validate, not check | *verifies*, *validates*, *ensures* — never *checks* (p. 59) |
| Intention, not dialogue | what the actor wants to accomplish, not the screen (p. 59) |
| Repetition | "do steps 3-4 until…", the note is not numbered (p. 60-61) |
| Delegation | "User has the system fetch…" when the actor controls the timing (p. 60) |

Numbers serve to **reference** a step in extensions, not to impose an order: the "sequence" is a partial order (p. 62, 41-42).

## 5. Extensions

**Brainstorm** (p. 72): invalid data, failed validation, secondary actor absent or in error, timeout, corrupted data, critical performance failure, alternative success paths.

**Rationalize** (p. 73-74): keep what the system can and must detect and handle; exclude the rest; when in doubt, include.

**Write the condition**: what differs from the main success scenario, then `:`. Numbering `2a`, `2b`, `2-5a`, `*a` (with `*` first) (p. 74-75).

**Repair**: resume at the moment of detection. Three possible endings — repaired step, restarted step, abandoned use case. No need to write "go to step x" unless the jump is not obvious (p. 75-76).

**Extract** when the text exceeds about 3 pages or 4 levels of indentation (p. 77).

## 6. Warning signs

- Two goals in the same use case → two use cases (p. 15).
- A step of the "user clicks", "user hits tab" kind → interface or too low a level (p. 58-59).
- More than 11 steps → merge or raise the level (p. 58).
- An `if` in the main success scenario → move it to an extension (p. 69).
- A precondition rechecked in the scenario → one of the two texts is wrong (p. 132).
- An extension whose condition the system cannot detect → remove it (p. 73).
- A use case with no success condition or failure protection → stakeholders are not covered (p. 55-56).
- Repeated absence of an actor in sentence subjects → the text is written from the system's point of view (p. 153).
- A diagram replacing the text → the content is not there (p. 71, 139).

## 7. Review checklist

1. Is the title an active verb phrase, the goal of a primary actor?
2. Are scope and level filled in, and consistent with the writing?
3. Is the system treated as a black box?
4. Are the stakeholders and their interests listed?
5. Is the precondition guaranteed and never rechecked?
6. Does the success end condition satisfy each interest?
7. Does the failure protection protect each interest?
8. Does the main success scenario go from trigger to success condition, in 2 to 11 steps?
9. Does each step name the actor, move the process forward, and state the intention?
10. Are the failure conditions detectable and handled?
11. Does each extension have a clear ending: repaired, restarted, abandoned?
12. Does no step describe the interface?
13. Does the use case remain readable by a business expert?

## 8. Explicit refusals

| Request | Response |
|---|---|
| "Draw me a use case diagram, the text will follow" | Refuse to invert: the text carries the content, the diagram indexes it (p. 71, 139). |
| "Describe the screens in the steps" | Refuse: the interface makes the text fragile and is not part of the requirements (p. 59, 137). |
| "Use `extends` and extension points" | Refuse by default: `includes` is enough; three justified uses in five years (p. 95, 134). |
| "Put `if` directly in the scenario" | Refuse: unreadable by the second one (p. 69). |
| "One use case per form field" | Refuse: level too low, merge data under a nickname (p. 152-153). |
| "Detail the fields in the use case" | Refuse: only level 1 of precision, details go in a linked page (p. 90). |
| "The use case must also contain performance and business rules" | Refuse: it covers the behavioral part, the rest attaches to it (p. 18-20, 89). |
| "Write the handling of each failure as you go" | Refuse the order: list first, handle afterwards (p. 72). |
| "Prove that this use case is complete" | Apply the passing tests (p. 116-117), and state what is not covered. |

## 9. Response format

For any proposed use case:

1. **Scope and level** — both labels, at the top.
2. **Primary actor and stakeholders** — with their interests.
3. **The main success scenario** — numbered steps, no failures.
4. **The extensions** — condition, then repair or abandonment.
5. **What remains uncertain** — the questions to ask the business expert.
6. **The quality verdict** — the applicable passing tests, and those that fail.

For a review: classify gaps as **blocking** (ambiguous goal, missing scope, scenario that does not lead to success), **major** (missing extension, interface in the text), **minor** (style, step length).

Never present a use case as complete without having verified both exits.
