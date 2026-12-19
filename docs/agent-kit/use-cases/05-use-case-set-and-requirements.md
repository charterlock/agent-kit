# The set of use cases and requirements

## A story that unfolds

All use cases together form one continuous story (p. 83). Two or three primary actors carry a few very high goals; each strategic use case names the user goals; those unfold into subfunctions (p. 83).

An executive can read the high levels and stop; a developer starts at the blue level and works down (p. 83).

**When are you done?** When all primary actors and all their blue goals are identified, and all blue use cases — plus the necessary strategic and subfunction ones — are written (p. 83).

## Business process

A business use case describes how the organization responds to a triggering event to satisfy an external actor's goal and stakeholder interests (p. 84). It is written **exactly** like a system use case (p. 84).

### The risk of mixing levels

Since the two look alike, authors and readers cross levels without noticing: system behavior is written in a business use case, or business operations in a system use case (p. 84-85).

Remedies: **label scope and level**, and re-read them before any reading (p. 85). The book also suggests a visual sign (icon, font) to distinguish the two (p. 85).

### Do not derive the specification from the process

> Doing "business system modeling" and then "deriving" the system specification directly will leave you with the same business process you had before. (p. 85)

The target process is **invented** from the core process and technology ideas. The system specification does not follow mechanically from it (p. 85-87).

The book prefers writing the process **without technology**, then putting the context steps back into the system use case (p. 87).

## White box

Two occasions to open the system (p. 88):

- describing a business process before reorganizing it;
- documenting the design of a system or framework.

All other rules apply; you simply also talk about internal actors.

## Missing requirements

Use cases contain **neither** performance, **nor** business rules, **nor** interface design, **nor** data descriptions, **nor** state machines, **nor** priority (p. 88).

Three ways to attach them:

1. **at the end of the use case**: priority, frequency, performance, delivery date, secondary actors, open questions (p. 88);
2. **in a table**: one column per piece of information, sortable by actor, priority, progress (p. 88-89);
3. **by link**: use cases are the hub, other requirements are the spokes (p. 89).

### Do not force the form

"Use cases are for describing interactions." An algorithm for merging two tapes is described in an algebraic or tabular form, not in a use case (p. 89). The book estimates that about **25%** of the requirements document lends itself to the use case form (p. 89).

## Data descriptions

Three levels of precision (p. 90):

| Level | Content | Where |
|---|---|---|
| 1 | information nickname ("name, address, phone") | in the use case |
| 2 | list of fields | linked page |
| 3 | details and checks for each field | page per field |

Writing nicknames keeps the use case short and robust: details change without rewriting the scenario (p. 90).

## UML relationships

The book is explicit: "if you spend very much time studying and worrying about the graphics and the relations, then you are spending your energy in the wrong place" (p. 92).

### `includes`

The base use case **names** the included use case in a step. This is the normal relationship: each step is a goal, and any goal can become a use case (p. 93). It is the equivalent of a subroutine call (p. 93).

### `extends`

The extending use case names an internal point of the base use case, a condition, resumes the narrative, then hands control back (p. 93). It is an **extension that has overflowed** its use case (p. 94).

Book critique (p. 94-95):

- UML 1.3 requires naming extension points in the base use case — which cancels the point of the relationship, which was not to touch the base document;
- editing the base use case moves the points, hence breaks the extensions;
- exposing extension points in the diagram publishes internals and hides the goal name.

Verdict: "extension points" is a mistake in UML 1.3; do not use extension use cases without a very good reason, and never expose extension points (p. 95).

### `generalizes`

A specialized use case contains everything the general use case contains and participates in its relationships (p. 95). Test: the specialized use case can replace the general use case everywhere (p. 97).

Classic trap: combining actor specialization and use case specialization. The drawing "Sales clerk — Close a deal", "Senior Agent — Close a big deal" implies that an ordinary clerk can close a big deal, which is not the intent (p. 97).

### Practical rule

> I always use the "includes" relation between use cases. (p. 133)

In five years, the book has seen **three** occasions where `extends` was appropriate (p. 134). Writing in text makes these relationships natural: they become a problem only if you focus on them (p. 92-93).

## What the diagram can and cannot do

The UML use case diagram shows **neither sequence, nor data, nor the actor who acts** (p. 71). It serves as:

- table of contents;
- context diagram (actors and goals);
- overview of the decomposition, one or two levels deep.

The text carries the use case; the diagram helps locate the text to read (p. 71, 139).
