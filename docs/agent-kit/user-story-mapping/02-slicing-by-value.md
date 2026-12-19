# Slicing by value — cake, rocks, and who breaks what

Chapters 10 to 12 (p. 131-166), with a reference to chapter 4 for the rule "a slice is not a release". Three distinct questions, often confused: what is the right **size** of a story? which **move** reduces it? and **who** leads the conversation that reduces it?

## 1. The cake: two rules, not one

Patton tells the story of his baker, Sydnie, from whom he orders a birthday cake (p. 131). The metaphor carries two different rules, and confusing them is the most frequent mistake.

### Rule A — if the solution costs too much, change the solution

> "If the story describes a solution that's too expensive, consider a different solution that helps you reach the goal." (p. 134)

This is not slicing: it is a change of option. A three-tier cake over budget can become a pie. Patton refers to chapter 7: go back to the problem and the outcome, then consider other alternatives (p. 134).

### Rule B — if the solution is affordable but big, slice it

> "If the story describes a solution that's affordable but big, break it into smaller parts that allow you to evaluate and see progress sooner." (p. 134)

The justification is twofold: funders see progress sooner, and the team can evaluate parts before the end (p. 134).

**Sorting test**: before taking out the knife, ask whether the problem is **cost** or **size**. Slicing too expensive a solution produces several pieces that are still too expensive.

## 2. Do not slice like a cake

The metaphor deliberately breaks down midway through the chapter, and that is the useful part:

> "Most people break down software the same way. Instead of just a little user interface, a little business logic, and a little database interaction, there's lots of each." (p. 134)

The result of this "logical" slicing: weeks of front-end, weeks of business logic, weeks of database — and nothing to taste before the end (p. 134-135).

> "Don't break down big things into big plans. Break big things into small things with small plans." (p. 135)

The right unit is the **cupcake**: each piece is deliverable and contains a bit of every ingredient — "a little sugar, a little flour, an egg or two" (p. 135). In other words: a **vertical** cut, not a cut by layer.

> "With software, the cupcakes are portions of working software that allow users to evaluate if they can effectively complete a user task." (p. 136)

And the formula to remember for slicing review:

> "You can deliver half a baked cake, not a half-baked cake." (p. 136, quoting Luke Hohman)

Half a baked slice can be tasted; a half-baked slice cannot. The difference is not size, it is the **completeness of the experience**.

**Extraction note**: figure 1 on page 136 (Mary Treseler's wedding cake) is an image, absent from the text. Only the prose is cited.

## 3. Three sizes, three interlocutors

Chapter 11 opens with the sentence that disarms debates about "the right size":

> "A right-sized story from a user's perspective is one that fulfills a need." (p. 137)

Then Patton adds two more and refuses to choose:

| Point of view | Definition | Page |
|---|---|---|
| User | a story that **fulfills a need** | p. 137 |
| Development team | a story that takes **a few days** to build and test | p. 138 |
| Business | a story that helps reach a **business outcome** | p. 138 |

> "The right size is the size that's relevant to the conversation you're having." (p. 138)

This is the sentence that prevents the classic mistake: imposing the "few days" size on a product-framing conversation. A user need does not have to fit in three days; it is the **development story** that must fit, and it is obtained by slicing, not by rephrasing the need.

Field rule given along the way: "A good rule of thumb is to break down stories to something that takes a couple of days to build and test." (p. 138)

## 4. Rocks: vocabulary does not make the slice

> "Think of stories like rocks." (p. 139)

A big rock breaks into rocks, which break into smaller rocks — and at every size, it is still a rock (p. 139-140). The vocabulary (`boulder`, `pebble`, `epic`, `theme`) is for **talking**, not deciding.

Two definitions given:

> "An epic is a story that we expect is large, and know needs to be broken down." (p. 141)

> "Use the term theme to describe a group of stories that it's useful to group together." (p. 142)

And a social warning, which serves as a communication rule:

> "If you are a team member, don't use the term epic as a stick to reprimand someone else." (p. 141)

Telling a requester that "this isn't a story, it's an epic" is a conversational fault: the epic may be exactly the right size from the business or user point of view (p. 141). The disagreement is about **who is speaking**, not about the validity of the need.

> "Conversations are one of the best tools for breaking down big stories." (p. 140)

Hard consequence for a skill: slicing is not a word-processing operation on a ticket. If nobody talked, there was no slicing — only relabeling.

## 5. The complete cycle, and where slicing comes in

Patton describes a four-step sequence (p. 143-154). Each step has its own slicing move, and the mistake is wanting to break everything down all at once on entry.

### a. Opportunity — decide to go forward or throw away

> "Use opportunity discussions to agree the problem is worth solving—to make a go-forward or trash decision." (p. 144)

"Go" does not mean "we build": it means "we dig" (p. 144). A polite "no" is called *trash*, and killing a mediocre opportunity early is something to celebrate (p. 144).

### b. Discovery — find a small, viable solution

Five questions to dig into (p. 145): who the customers and users are, how they cope today without the solution, what would change for them, what the solution would look like, how long it would take.

> "Use discovery conversations and exploration to find a small, viable solution." (p. 145)

This is where slicing pays off most: anything that can be thrown away or postponed is, before entering a release backlog (p. 146). A *spike* — work whose explicit purpose is to learn, with no guarantee to deliver — is also described as a story (p. 146).

### c. Delivery — slice as finely as possible, continuously

> "Delivery will move fastest and most effectively if we can keep breaking down those pieces into the smallest parts possible—keeping in mind that every part still needs to be something we can build and learn from." (p. 146)

The *story workshop* is the "last best conversation": acceptance criteria are settled there, and that is where you discover the story is too big (p. 147-148).

> "Plan to have lots of frequent, ad hoc story conversations every day." (p. 148)

### d. Evaluation — three scales, three audiences

| Scale | Question | Page |
|---|---|---|
| Team | quality, plan, way of working | p. 150 |
| Users and customers | "is this enough to test and learn?" | p. 151 |
| Stakeholders | progress toward the minimum viable solution | p. 152 |

> "Learn by testing meaningful chunks of working software with customers and users." (p. 151)

The practical threshold: *enough* generally means a whole screen or a sequence of screens that lets a user accomplish a task or reach a meaningful goal (p. 151).

Then:

> "Use metrics and face time with users to really learn if your target outcomes were met." (p. 154)

**Often forgotten point**: after release, the cycle does not stop. Lessons learned feed back to the start of the model (p. 154).

## 6. Who breaks the rocks

Chapter 12 attacks a widespread belief: that a single person — the *product owner* — writes the stories and leads all conversations. Patton gives two reasons (p. 155):

1. there are too many conversations for one person, who becomes a bottleneck;
2. one person brings neither the necessary expertise nor the necessary perspectives.

> "Requiring a single product owner to write all of the stories and be present for all story conversations doesn't work." (p. 155)

But he immediately rejects the opposite excess, *design by committee* (p. 156): when resources are lacking, a committee compromises and produces what nobody wanted. The PO remains responsible for the decision.

> "Design by community is not design by committee…design is never democratic." (p. 156, quoting Leisa Reichelt)

### The valuable-usable-feasible triangle

Borrowed from Cagan (p. 156): the solution lies at the intersection of what is **valuable** to the business and customers, **usable** by users, and **feasible** with the available time and tools. No single person covers all three; hence a small discovery team of **two to four people** (p. 157).

> "A small, cross-functional team led by a product owner orchestrates product discovery work." (p. 157)

The word *triad* refers to the three **concerns**, not three bodies: it is seen used for two, three or four people (p. 158).

### The three amigos

During the story workshop, three roles are enough (p. 159-160):

| Amigo | What they bring | Page |
|---|---|---|
| Developer | what is feasible, on the real code | p. 160 |
| Tester | the "what abouts", what can go wrong | p. 160 |
| Product / UX / BA | for whom, why, what it looks like | p. 160 |

It is in this conversation that acceptance criteria, the best estimate, and often the decision to slice into stories of **one to three days** come out (p. 161).

## 7. What these chapters forbid

| Move | Why | Page |
|---|---|---|
| Slice by technical layer | Nothing is evaluable before the end | p. 134-135 |
| Call a need a "story" and require it to fit in 3 days | Confuses the three points of view | p. 137-138 |
| Slice the whole backlog in advance | See ch. 17: the backlog fills with small rocks flying everywhere | p. 240 |
| Give all conversations to the PO | Bottleneck and loss of expertise | p. 155 |
| Decide by committee | A compromise nobody wants | p. 156 |
| Release every technical slice | They are not releases, they are milestones | p. 56 |

## 8. What these chapters leave open

- **Which move for which type of story?** Patton gives examples, not a decision tree; chapter 16 adds one (Good-Better-Best), without formally articulating them.
- **How many slices?** No number. The pace depends on the cycle and the risk.
- **How to measure that a slice is "enough"?** Refers to metrics and interviews, without a method (p. 151-154).
