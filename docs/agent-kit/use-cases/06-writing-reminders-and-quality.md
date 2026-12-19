# Reminders and quality

## Twelve-step recipe

The book condenses the method (p. 115):

1. find the system boundaries (context diagram, *in/out* list);
2. brainstorm and list the primary actors;
3. brainstorm and list their goals against the system;
4. write the most external strategic use cases covering all of this;
5. revise: add, remove, merge goals;
6. choose one goal to develop; if needed, first write a system-in-use story;
7. fill in stakeholders and interests, precondition, success condition, failure protection;
8. write the main success scenario and check it against the interests;
9. brainstorm and list the failure conditions;
10. write the recovery for each failure;
11. extract the sub-use cases that need their own space;
12. re-read from top to bottom, adjust, check completeness and readability.

## Passing tests

The book gives a list of twenty-eight "yes" questions (p. 116-117). The most discriminating:

| Subject | Question |
|---|---|
| title | is it an active verb group, the primary actor's goal? |
| title | can the system deliver that goal? |
| scope, level | are both fields filled in and consistent with the writing? |
| scope | is the system treated as a black box (except for an acknowledged white box)? |
| actor | does it have behavior? |
| primary actor | does it have a goal that is a service promise from the system? |
| precondition | is it guaranteed by the SuD? is it never re-checked? |
| success | are all stakeholder interests satisfied? |
| failure | are they protected? |
| main success scenario | does it go from trigger to success condition? |
| main success scenario | does it have 2 to 11 steps? |
| each step | is it a goal that succeeds, and does it move the process forward? |
| each step | do we know who has the ball, and what the intent is? |
| each step | is the step's level lower than that of the use case? |
| each step | are we sure it does not describe the interface? |
| each step | does it validate, rather than "check whether"? |
| extension | can and must the system detect and handle it? |
| variation | is it truly a change of means, not of behavior? |

### Quality of the set

Three questions (p. 118):

1. does the list of goals cover all the services expected from primary actors?
2. do the use cases form a story from highest to lowest?
3. is there a context use case at the most external level, for each primary actor?

## Readability habits

The book compares itself to an eighth-grade English teacher (p. 117):

1. keep it short;
2. start from the top and create a narrative line;
3. name it with a short verb group;
4. start from the trigger, end at the delivered or abandoned goal, plus accounting;
5. write complete sentences, in the active voice, that describe achieved subgoals;
6. make the actor visible at each step;
7. make failure conditions and recoveries stand out;
8. put alternatives in extensions, never in `if`s;
9. use `includes` between use cases.

## The cost of error decides the formalism

The more direct the communication, the less the error costs: people talk to each other and correct things (p. 118). The more distributed, outsourced, numerous the team, or the more critical the system, the higher the cost (p. 118).

Consequence: do not overdo a small casual project, be rigorous when a misunderstanding costs a lot (p. 118).

## A bad use case is still a good use case

The mere act of writing improves communication between users, executives and developers (p. 118).

Two possible errors: writing too little, or too much. **Writing too little** (p. 118).

The book cites two cases where the minimum was enough: a $15M project that succeeded with the main success scenario and a few failures in paragraphs, and the Chrysler team whose card "stories" were promises of conversation (p. 118).

## The two outputs

Each use case has **two outputs**, success and failure (p. 132).

- success output of a sub-use case: return to the step that named it;
- failure output: return to the condition that names it, so the caller handles it.

There are rare cases of partial success (p. 132).

## Precondition and postconditions: writing mistakes

A precondition is wrong if (p. 132):

- an extension names its failure;
- the use case can start without it, even in a degenerate case.

Example of an oversized precondition: "Evaluate order" can only start if the order contains at least one item. This is neither a requirement (an empty order costs zero) nor a possible guarantee (the user can evaluate any order) (p. 132).

On a loose project, the mistake is fixed orally; on a strict project, it costs development time (p. 132-133).

## Essential values

The book draws a consensus on what makes the value of a use case (p. 134-135):

| Value | Meaning |
|---|---|
| **readable** | it is the reason for being; you can sacrifice a little precision, not readability |
| **not too much energy** | the first draft brings about two thirds of the value; continuing to polish sentences adds nothing more (p. 134) |
| **goal-based** | each sentence is an achieved subgoal |
| **bird's-eye view** | the scene, not the inside of the system |
| **usable for several purposes** | specification, process, tests, design documentation |
| **black box** | for a functional specification, do not guess the inside: the text becomes fragile (p. 135) |
| **alternatives after the main success scenario** | the form readers prefer (p. 135) |

## Acceptable and unacceptable variants

| Variant | Verdict |
|---|---|
| numbered steps or paragraphs | acceptable (p. 135) |
| *casual* or *fully dressed* template | acceptable depending on available energy (p. 135) |
| complete sentences or play-script style | acceptable (p. 135) |
| prior business modeling, with or without use cases | acceptable (p. 135) |
| diagram or actor-goal list | acceptable (p. 136) |
| `if` in the main success scenario | **unacceptable** (p. 136) |
| sequence diagram instead of text | **unacceptable** (p. 136) |
| graphical interface in the specification | **unacceptable** (p. 137) |

## Planning by goals

An actor / goal / business value / technical difficulty / priority / number table serves to negotiate the development sequence (p. 137).

Partial delivery of a use case is normal: highlight the delivered part and note the first and last version (p. 138).

Consequence for classes: they are never "complete" in the abstract, only **complete relative to the delivered use cases** (p. 138). The book tells the conflict with a team lead from the database world who wanted to reach "100%" of a class while the application delivered everything the customer asked for (p. 138).

## The drawing hoax

The book denounces the focus on ellipses and stick figures: "use cases are fundamentally a text form" (p. 138-139). The diagram does not replace the text; it serves as a table of contents, a context diagram, an overview (p. 139).

The sailboat image: user goals are at the surface, strategic goals above, subfunctions below (p. 141). Coloring the ellipses indicates project progress — the author admits he has never seen it done (p. 140-141).
