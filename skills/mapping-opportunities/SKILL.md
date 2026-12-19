---
name: mapping-opportunities
description: Opportunity tree formulated as needs — parent, child, sibling. When a flat opportunity backlog cannot be prioritized or a need is too broad.
---

# The opportunity space — Teresa Torres

Full reference: `docs/agent-kit/continuous-discovery/00-index.md` for the map, `docs/agent-kit/continuous-discovery/05-opportunity-space.md` for chapter 6.

**Scope**: this skill owns **the structure of the opportunity space** — formulating, splitting, attaching and checking opportunities. It does not own framing the outcome (`framing-outcomes`), nor collecting stories (`conducting-weekly-customer-interviews`), nor choosing the branch to work on (chapter 7, not digested), nor generating solutions (chapter 8, not digested), nor assumption tests (chapters 9-10, not digested).

**Reading postulate**: an opportunity is a **need, pain or desire**, formulated in the customer's words. The tree is not meant to solve everything: it is meant to choose the opportunities that move the pursued outcome (p. 112-113).

## 1. Hard rules

1. **An opportunity is a need, not a solution.** The test: is there more than one way to solve it? Otherwise, it is a disguised solution (p. 136-137).
2. **It is formulated in the customer's words**, not in company vocabulary. "I want more interesting content", never "I want to subscribe to more streaming" (p. 133-134).
3. **It is specific.** A theme, a design principle or an emotion is not an opportunity (p. 136).
4. **One branch per opportunity.** If it belongs to two parents, it is too broad: split it by moment (p. 136).
5. **Siblings are independent.** We must be able to solve one without the other; if not, the structure is incomplete (p. 123-124).
6. **A child is a subset of its parent.** "I finished my series" is a cause of "I find nothing to watch", not a sibling (p. 116-120).
7. **An implicit parent may be added.** It does not need to have been said word for word if it is implied by its children (p. 132).
8. **Three "yeses" to enter the tree**: it is a need, it is seen in more than one customer, solving it can move the outcome (p. 127).
9. **The structure is provisional.** It is built, undone and rebuilt at every interview (p. 110, 133).
10. **Just enough structure.** Clear enough to see the whole, not fine enough to drown in it (p. 132-133).

## 2. The three relations

| Relation | Meaning | Test |
|---|---|---|
| **Parent → child** | The child is a subset of the parent | "Is it one of the causes of…?" |
| **Siblings** | Similar but independent | "Can we solve one without the other?" |
| **Root → branches** | Branches are distinct moments of the experience | "Do these moments overlap?" |

A branch is read top down: *this outcome requires this need to be better served; this need breaks down into these independent sub-needs.*

## 3. Decision tree — where does this opportunity go?

```
Is it formulated as a solution ("I want a button", "I want to skip ads")?
├─ yes ..................................... look for the need behind it (p. 136-137)
└─ no
   Is there more than one way to solve it?
   ├─ no .................................. DISGUISED SOLUTION: rephrase (p. 136-137)
   └─ yes
      Is it specific (a moment, a gesture, a precise obstacle)?
      ├─ no ............................... split it by moment (p. 128, 136)
      └─ yes
         Does it belong to several branches?
         ├─ yes ............................ too broad: split by moment (p. 136)
         └─ no ............................. place it, then check parent and siblings
```

## 4. Inventory — the three questions

For each opportunity from a snapshot (p. 127-128):

| # | Question | If no |
|---|---|---|
| 1 | Is it a need, pain or desire — not a solution? | Rephrase |
| 2 | Is it seen in more than one customer? | Set aside, do not structure |
| 3 | Can solving it move the outcome? | Discard or reclassify |

Then: **one branch only**, the most precise. If several branches are plausible, split.

## 5. Structuring a branch

1. **Group similar ones** (p. 130).
2. **Siblings?** Look for their parent; add it if implicit (p. 132).
3. **Duplicates?** Merge into a broader formulation (p. 132).
4. **Repeat upwards** to a top-level opportunity, which corresponds to a moment of the experience (p. 132).
5. **Move to the next branch.**

The moments are found in the experience map (chapter 4) or in the drawn stories (chapter 5): they are the nodes that recur from one interview to the next (p. 124-126).

## 6. Explicit refusals

| Request | Answer |
|---|---|
| "Put 'I want a dashboard' in the tree" | Refusal: that is a solution. Which need would the dashboard serve? (p. 136-137) |
| "'The interface is hard to use' is an opportunity" | Refusal: too broad. Split by moment: search, enter a title, resume where you left off (p. 128). |
| "We keep a flat list, it's easier to prioritize" | Refusal: a list mixes sizes and shapes, and does not say what is independent (p. 114-116). |
| "This opportunity belongs to two branches, put it in both" | Refusal: it is too broad. Split by moment (p. 136). |
| "Add this parent, even though no customer said it" | Accepted **if** the children imply it; refused if it is a team assumption (p. 132-134). |
| "'I am frustrated' is an opportunity" | Refusal: that is a feeling. Look for the cause (p. 137). |
| "We freeze the tree for the quarterly review" | Refusal: the structure is rebuilt at every interview (p. 110, 133). |
| "We put every opportunity heard into the tree" | Refusal: three questions, and only the opportunities that can move the outcome (p. 127). |

## 7. Response format

```text
Outcome       : <the outcome the tree attaches to>
Branch        : <moment of the experience>
Opportunity   : <need, in the customer's words>
Parent        : <subset of what, or root>
Siblings      : <the independent opportunities of the same parent>
Evidence      : <how many interviews, which snapshots>
Decision      : enter the tree | rephrase | split | discard
Reason        : <which of the three questions decided>
```

## 8. Warning signs

- The opportunity contains a feature or screen name: disguised solution (p. 136-137).
- A branch has only one child, which has only one child: vertical stacking, duplicate or missing sibling (p. 136).
- An opportunity has two parents: it is too broad (p. 136).
- Opportunities are formulated in internal jargon: company perspective (p. 133-134).
- An emotion is noted as is: the cause was not looked for (p. 137).
- The tree has not moved in two weeks: it is no longer fed by interviews.
- The tree is perfect but nobody uses it to choose: too much structure (p. 132-133).
