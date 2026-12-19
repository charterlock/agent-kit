# Process and project standards

## Working in pairs

Three ways of writing: alone, in pairs, or in a large group with a facilitator (p. 185).

The book recommends this sequence (p. 185):

1. **start as a group**: brainstorm actors and goals, review the actor-goal list, write a system-in-use story together;
2. **move to pairs**: two people draft, check the main success scenario, brainstorm failures, hunt down interface details and wrong goal levels;
3. **circulate**: on paper, comments arrive all at once and you do a single editing pass, instead of revising in a loop to satisfy everyone;
4. **review with a designer and a domain expert**: the first checks that there is enough detail to implement (apart from data and interface), the second that the requirements are real;
5. **group review**: designers, domain experts, usage experts and interface designers;
6. **update**: the use case reaches its baseline, design can begin.

The pair has a specific reason: the two people ask each other business-rule questions and distinguish the real requirement from the habit inherited from the old system (p. 185).

## Lessons learned: eliciting use cases

The book reproduces an article by Andy Kraus (Object Magazine, May 1996) on sessions of 15 to 20 participants (p. 185-189). Operational lessons:

| Lesson | Detail |
|---|---|
| validate the RFP requirements | two years had passed since they were written (p. 186) |
| separate "what" from "how" | sessions do not discuss mockups, which avoids trivial debates (p. 186) |
| do not skimp on the room | you live in it for weeks, keep it (p. 186) |
| the right people, not the right functions | analysts, officers, investigators, data entry operators (p. 186) |
| large groups are harder to facilitate | from 8 to 25 people (p. 187) |
| do not exceed half a day per session | processing the material takes as long as eliciting it (p. 187) |
| involve management | administrator and project manager present (p. 187) |
| the architect present | they also train in writing (p. 187) |
| a dedicated scribe | fast, silent, no editorializing (p. 187) |
| display cumulative output | walls covered with use cases speed up what follows (p. 187-188) |
| beyond 50 use cases, get tooling | word processing is no longer enough (p. 188) |
| job title is not an actor | baseball caps unlocked the notion of role (p. 188) |
| secondary actors get forgotten | here, no supervisor had been identified (p. 188) |
| everyday use cases unlock things | writing the workday brings out real usage (p. 188) |
| do not expect steady output | elicitation has highs and lows (p. 188) |
| it is a social activity | tensions are part of the work (p. 189) |

The minimal template retained by this team fit in eleven fields: number, name, actors, goal, inputs, outputs, success scenario, alternate scenarios, system responsibilities, trigger, traceability to the RFP (p. 189).

## Five project standards

The book proposes five dosages depending on the intent of the moment (p. 190-196). All keep the same structure; only the amount of fields and detail changes.

### 1. Business process modeling project

Corporate or department scope, often white box. The use case describes the organization's response to an external event, without technology (p. 191-192).

### 2. Sketching and sizing system requirements

Goal: estimate the size and shape of the system, keep reminders. **Casual** form, paragraphs, reduced fields (p. 193).

```
Use Case: Accomplish whatever
Scope: <...>   Level: <...>
Context: <preconditions or normal usage conditions>
Primary actor: <...>
<one paragraph describing success>
<one paragraph mentioning alternatives>
Frequency of occurrence:
Open Issues: ...
```

### 3. Functional requirements for a short, pressured project

Same *casual* form, but with the complete fields: stakeholders and interests, success condition, failure protection, preconditions, triggers (p. 194). The goal is to avoid the overhead of numbering, not to omit commitments (p. 194).

### 4. Requirements elicitation task

Goal: discover, not deliver a document. Keep stakeholders and interests, lighten the rest, because the output may be reformatted (p. 195).

### 5. Detailed functional requirements, long project, start of increment

Full **fully dressed** form, numbered steps, numbered extensions (p. 196). This is the book's reference template.

## What these standards teach

1. **The template is a slider, not a dogma.** The same content is served at five dosages (p. 190-196).
2. **What never disappears**: the goal, the primary actor, the main success scenario, the success condition. They carry the commitment between stakeholders.
3. **What disappears first**: numbering and data details (p. 193).
4. **What remains even during elicitation**: stakeholders and their interests, because they reveal hidden requirements (p. 195).
