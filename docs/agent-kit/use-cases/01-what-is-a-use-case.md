# What a use case is

## Two examples, two levels

The book opens with two use cases written for different needs (p. 13-14).

**Example 1 — user-goal level, system scope.** "Register arrival of a box": the receiving clerk receives a parcel, validates its identifier, records it in the system, forwards the bags. The text names actors by abbreviation (RA, RO, DS) and lists extensions (`2a. box id does not match transport company`).

**Example 2 — strategic level, corporate scope.** "Get paid for car accident": the customer reports a claim, the insurer checks the policy, assigns an adjuster, pays. Five steps, four extensions. The entire company is treated as a black box.

## Five dimensions, seventy-two combinations

A use case is not a single object. The book describes it along five axes (p. 14-15):

| Axis | Values |
|---|---|
| form | *casual* (paragraphs, no numbers) / *fully dressed* (numbered steps, named fields) |
| domain | *business* / *system* |
| scope | *corporate* / *computer system* / *system innards* |
| visibility | *black-box* / *white-box* |
| goal level | *strategic* / *user-goal* / *subfunction* |

Seventy-two combinations. That is why two people can disagree about "the right way to write a use case" without either being wrong: they are not talking about the same object (p. 15). Any review therefore starts by naming the form, scope and level.

## Working definition

> A use case is a description of the possible sequences of interactions between the system under discussion and its external actors, related to a particular goal. (p. 15)

Three immediate consequences:

1. **A use case has a single goal**, that of a primary actor. A description that pursues two goals is two use cases.
2. **It describes sequences**, not a function. Each possible sequence is a *scenario* (p. 17).
3. **It stays black-box**: it shows what the system must do, never how its components are built (p. 16).

The book insists: a use case is fundamentally **a text**. It can be drawn, but the text carries the content (p. 16, 71).

## The system-in-use story

Before writing the use case, write a scene: a named actor, a concrete situation, a beginning and an end (p. 17).

The book's example: Mary drops off her daughters, stops at the ATM, withdraws $35, receives one $20 bill and three $5 bills. She likes this ATM because it dispenses $5 bills and she does not have to get out of her car (p. 17-18).

The system-in-use story **is not** a use case. It is a warm-up: it gives the context and motivations, which the use case then generalizes (p. 17). Written by several people, it reveals disagreements about what the system must optimize.

## Place in the requirements document

Use cases are **not** the requirements document: they occupy its chapter 2, the behavioral part (p. 18-20). The rest — business rules, glossary, performance, security, operations, human backup — lives in other chapters.

The book estimates that about **25%** of the requirements document lends itself to the use case form; the remaining 75% require other forms (p. 89). A use case is a **hub**: other requirements attach to it like spokes (p. 89).

## Precision, energy, tolerance

### Precision is not accuracy

"To say pi is 4.141592 is precise and wrong; to say 'about 3' is imprecise and accurate" (p. 21). A poorly stated but readable goal is better than a detailed scenario built on that wrong goal: the energy spent on detail would be lost.

### Four levels of precision, four levels of energy

| Level | Content | Cost |
|---|---|---|
| 1 | actors and goals | low, revisable |
| 2 | main success scenario + stakeholders | medium |
| 3 | list of failure conditions | medium, to be done **before** level 4 |
| 4 | handling of each failure | high |

The order matters: writing the handling of a failure before finishing the list of failures exhausts the energy needed for the list (p. 21).

### Tolerance and rigor

The degree of formalism depends on the cost of error: direct communication and short project → loose form; distributed team, multiple subcontractors, critical system → strict form, complete fields, verified preconditions (p. 22, 118, 133).

## "Your use case is not my use case"

The same word covers different objects depending on scope and level. The book draws a rule of conduct from this: before discussing a use case, state **which form, which scope, which level** (p. 22). Without that, the review is about misunderstandings.
