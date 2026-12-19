# Corrected mistakes and samples

## Four mistakes, four corrections

The "Mistakes Fixed" chapter shows real use cases before and after correction (p. 143-154).

### 1. Take out the graphical interface

Real case: "Research a solution" at FirePond. Initial version: **8 pages**, of which 6 for the main success scenario and alternatives, in two columns, describing a question/answer sequence (p. 143-148).

Correction: rewrite in one column, focusing on the user's **intent** at each step. The author imagines a totally different interface — clicking on images, with no typing — which lets him extract the real need (p. 148).

Result: a text **four times shorter**, with the same information, without interface constraints (p. 143, 149).

### 2. Raise the goal level

Case: an order where each field was a step (p. 152).

Corrections (p. 152-153):

- merge data into a single "nickname": "personal information" instead of separate name, address, phone;
- merge pieces of information going in the same direction into one step;
- look for the slightly higher goal: "validate with the warehouse that the quantity is available" instead of four technical steps.

### 3. Put the actor back

Case: an ATM withdrawal written from the machine's point of view (p. 153).

```
1. Collects ATM card, PIN.
2. Collects transaction type as "Withdrawal"
3. Collects amount desired.
4. Validates that account has sufficient funds.
5. Dispenses money, receipt, card
6. Resets
```

The text describes everything the machine does, never what the actor does. It is harder to understand, verify and correct, and it omits critical information, often about sequencing (p. 153).

### 4. The three bears pattern

Borrowed from Kent Beck (p. 153-154): to learn a gradient, deliberately write **too much** on one side, then **too much** on the other, then choose the middle ground. The book applies it to gradients of scope, goal level and step size.

Exercise: three versions of the ATM — papa bear (too detailed), mama bear (too little), baby bear (just right) (p. 154).

## Writing samples

Pages 161-184 contain complete, real, anonymized use cases. They serve as style yardsticks.

| Sample | What it shows |
|---|---|
| Handle Claim, business then system | the same goal at two scopes, and the transition from one to the other (p. 161-165) |
| Register Loss | a use case full of parallel, asynchronous, exceptional activities (p. 165-170, 70) |
| Buy Goods | a business use case with interaction between external actors (p. 170) |
| Nighttime bank deposit | the business context around a system use case (p. 172-173) |
| Manage Reports | a CRUD use case, in RUP style, without numbers (p. 174-179) |
| Looping inside an extension | a loop in an extension branch (p. 179) |
| Documenting a framework | use cases to document an internal design (p. 180-184) |

### The CRUD case

"Manage Reports" is the book's example of a CRUD use case written in RUP style: paragraphs, alternate flows in sections, no numbering (p. 174-177). The book gives it as an acceptable variant, not as a model to imitate (p. 67-68).

### Documenting a framework

Six short use cases (p. 181-184) describe internal lock-management policies. This is the "white box" use: documenting a design, not specifying a need.

## What these samples teach

1. **A business use case and a system use case can describe the same goal**: both are useful, to different readers (p. 161-165).
2. **Style varies with the reader**: paragraphs for a sponsor, numbered steps for a team that must test (p. 174).
3. **Internal use cases exist**, but they document a design and do not replace requirements (p. 180).
4. **Length is not quality**: the most spectacular corrected example goes from 8 pages to a quarter of that length (p. 143).
