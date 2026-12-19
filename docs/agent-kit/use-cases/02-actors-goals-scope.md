# Actors, goals and scope

## Actor

> An actor is anything having behavior. (p. 28)

An actor can be a person, a group, an organization, software, hardware. The exact word would be **role**: "the role that a person plays at the moment they use the system" (p. 28). The book keeps "actor" because the industry has adopted it.

### Four kinds of actors

| Kind | Role |
|---|---|
| the system under discussion (SuD) | special actor, never primary nor secondary |
| its subsystems | internal actors, only in white-box mode |
| the primary actor | the one whose goal defines the use case |
| the secondary actor | the one that provides a service to the SuD |

**Primary actor.** "The one and only primary actor of a use case is the external actor whose goal the use case is trying to satisfy" (p. 28). When the one who triggers is not the one who gains, the book prefers **the one to whom the use case brings value**. Example: the marketing department requires a use case triggered by an employee; the primary actor is marketing, not the employee (p. 29).

A trigger can be **time**: midnight, end of month. Then there is no operator; the primary actor is the one who cares that the use case runs (p. 29).

**Secondary actor.** It provides a service to the SuD: printer, web service, coroner's office. "Secondary" does not mean "secondary in importance" (p. 29).

### Actors matter, then do not, then matter again

| Moment | Usefulness of actors |
|---|---|
| start of elicitation | brainstorm actors to find goals; characterize user skills; produce the actor-goal list (p. 29-30) |
| while writing | almost none: a use case serves several roles, the primary actor's name degrades to "order taker" (p. 30) |
| before delivery | decisive: splitting into batches, security levels, training plan (p. 30) |

Practical consequence: **do not fight over the exact name of the primary actor**. Getting it wrong costs little; forgetting an actor at the start costs part of the requirements (p. 30).

### Actor list

Two columns: role name, characterization of skills (p. 32). Book example: "Customer — person walking in off the street, able to use a touch screen, but not a subtle GUI; may have reading difficulties, be nearsighted or colorblind". The book rates it "relatively useful, but not crucial" (p. 32).

## Stakeholder

> A stakeholder is someone with a vested interest in the behavior of the use case, even if they never interact directly with the system. (p. 31)

A bank's board of directors, the tax authority, a regulatory body: they type nothing into the system but have interests to protect. They **do not appear** in the use case text; their interests translate into validations, logs and actions (p. 31).

Two confusions to avoid:

- a stakeholder is not a primary actor, unless they actually interact;
- a stakeholder is not a secondary actor because they "are important" (p. 31).

## Functional scope and design scope

| Scope | Question | Tool |
|---|---|---|
| functional | which functions are delivered? | list of goals marked *in* / *out* (p. 33) |
| design | what is the extent of the system to design? | scope label on each use case (p. 33-34) |

The *in/out* list is a discussion technique: list the topics, each person marks *in* or *out*, and you discover that disagreement is often total on one specific point (p. 33).

### Three named scopes

| Scope | Meaning |
|---|---|
| *Corporate* / organization | the entire company, black box, facing an external actor (p. 35) |
| *System* | the hardware/software to design; everything else is outside (p. 35) |
| *Subsystem* | the inside of the system, deliberately opened (p. 35) |

The book tells the classic mistake: a priced proposal where the printer had been assumed in scope. It was out of scope, and the real interface — magnetic tapes, two days of batch processing — changed the estimate by a factor of 2 (p. 34).

**Rule**: label each use case with its scope. Without a label, one author thinks of the company, another of the customer, a third of the server (p. 34).

The book recommends writing **at least one corporate-scope use case**: it shows the value for an external actor and links the system use cases (p. 35).

## Goal levels

Goals nest: get a contract → have lunch → withdraw money → insert card → find the slot (p. 46). You must choose a level, and say so.

### Three levels are enough

| Level | Color | Definition | Test |
|---|---|---|---|
| **user goal** | blue, *sea level* | the primary actor's work goal | one person, one place, one moment (2 to 20 min); "can I go to lunch?"; "can I ask for a raise if I do a lot of this?" (p. 47) |
| **strategic** | white | several user goals | hours, days, months, years; context, life sequence, table of contents (p. 48) |
| **subfunction** | indigo | needed to accomplish a user goal | included only as needed (p. 49) |

"Black" designates what is at such a low level that it should not be written as a use case (p. 49).

### The blue level is the decisive level

"Log on" is not a user goal: doing it 43 times in a row does not satisfy the job responsibility. "Register a new customer" is one (p. 47).

The list of blue goals is **the** short description of the system: it serves to prioritize, deliver, allocate teams, estimate (p. 47). The book cites Jacobson: "a very large system can have seven use cases" — he is talking about strategic use cases (p. 49).

### The gradient

| Use case | Its steps |
|---|---|
| white | white or blue |
| blue | indigo |
| indigo | indigo or black |

The boundary is *sea level* (p. 50). Exception: a blue use case can call another — "Rent a Video" contains "Set up a Membership" when membership is created on the fly (p. 50).

### Stating a goal

Active form: **verb + direct object**. "Get a quote", "Buy a policy". The gerund ("Getting a quote") is equivalent; choose one form for the project and do not revisit it (p. 51).

## Actor-goal list

Two columns, sometimes three: actor, blue-level goal, priority. Sometimes: trigger, complexity (p. 53).

> I cannot overstate the importance of producing this list. (p. 54)

It is the negotiation point between the user representative, the financial sponsor and the development team: short, readable, carrying the trade-offs. Goals must be **blue-level** (p. 54).
