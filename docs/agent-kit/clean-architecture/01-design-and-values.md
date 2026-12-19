# Chapters 1 and 2 — Design and values (p. 27-42)

Martin does not start with patterns. He starts with a sum: how much mess costs. Before saying how to structure, one must establish that structure is an asset, that its absence is paid in dollars and people, and that the argument "we'll clean it up later" is false in the present, not only in the future. Chapter 2 draws the political consequence: structure is the **important** value, never the **urgent** one — so nobody defends it unless the technical team does.

Pagination of the source PDF (the copy has no printed folio). The quotes are short and referenced to that pagination.

---

## 1. Design and architecture are one (p. 27-28)

The opening question is lexical: "What is design? What is architecture?" (p. 27). Common usage reserves *architecture* for the high level and *design* for the low level. Martin calls this usage "nonsensical" and settles it: "there is no difference between them. None at all." (p. 27).

**The demonstration goes through the architect of one's house** (p. 27-28). Plans do not contain only volumes and elevations: they carry the location of every outlet, every switch, the position of the boiler, the construction detail of walls and foundations. High and low decisions belong to the same document, the same act.

**Consequence**: "a continuum of decisions from the highest to the lowest levels" (p. 28). There is no clear dividing line, hence no two watertight trades. An "architect" who does not go down into the detail produces a drawing nobody can build; a developer who ignores the high-level decisions optimizes locally against the structure.

| Claim | What it eliminates | Page |
|---|---|---|
| Design = architecture | The architect/developer hierarchy, the high/low separation | 27 |
| A continuum of decisions | The idea of a clear boundary between the two activities | 28 |
| The building analogy | The objection "software is not building": it serves to show the detail, not to justify it | 27-28 |

---

## 2. The goal, and therefore the measure (p. 28)

The definition is operational, not aesthetic:

> The goal of software architecture is to minimize the human resources required to build and maintain the required system. (p. 28)

It is followed by its corollary, which is the only metric in the book:

> The measure of design quality is simply the measure of the effort required to meet the needs of the customer. (p. 28)

Three consequences to remember:

1. **The criterion is effort, not elegance.** A design that is beautiful but costly to maintain is bad by definition.
2. **The criterion is dynamic.** "If that effort is low, and stays low throughout the lifetime of the system, the design is good" (p. 28). A design that works for a year and then degrades is bad.
3. **The measure is aggregated.** It includes the team, time, the number of people — not just typing speed.

**Agent reading**: this definition gives a test applicable to a review. Asking "what will it cost to change this in two years?" is a design question, not a style question.

---

## 3. The case study: the signature of a mess (p. 28-31)

A real, anonymized company, over eight releases. Five curves (figures 1.1 to 1.5) and one experiment (figure 1.6):

| Figure | What it shows | What it suggests | Page |
|---|---|---|---|
| 1.1 | Growth of engineering headcount | Apparent success | 29 |
| 1.2 | Productivity in lines of code | The code "approaches an asymptote" despite more developers | 30 |
| 1.3 | Cost per line of code | The code costs **40 times** more in release 8 than in release 1 | 30 |
| 1.4 | Productivity per release, developers' view | Trajectory toward zero; from the fourth release on, the outcome is settled | 31 |
| 1.5 | Monthly development payroll | A few hundred thousand dollars, then $20M per month in release 8 | 32 |
| 1.6 | Gorman experiment: TDD versus non-TDD | TDD is faster, including on its worst day | 34 |

The figures themselves are not reproduced by the extraction; the cited values come from the sentences commenting on them.

The diagnosis fits in one sentence: "What you are looking at is the signature of a mess." (p. 30). The signature is not a measurement accident; it appears when systems are "thrown together in a hurry", when the number of programmers becomes the only engine of production, and when nobody thinks about code cleanliness or structure.

**The point that matters for an agent**: the curve in figure 1.4 is seen **by the developers**, and it is experienced as an injustice. "everyone is working hard. Nobody has decreased their effort." (p. 31). Effort has not decreased; it has been reallocated. Real work becomes "moving the mess from one place to the next" (p. 31), to add one more feature.

This is the central distinction of the chapter: **effort produced is not useful effort**. A team can fill its days and deliver less and less, without anyone being accused of laziness.

**What the curves measure, and what they do not measure**:

| Question | Answer of the chapter | Page |
|---|---|---|
| Is mess visible in the code? | No, it is visible in marginal cost and throughput | 30 |
| Are developers less productive? | No: their effort is diverted toward managing the mess | 31 |
| Is the problem temporary? | No: the slope is structural and worsens with each release | 30 |
| Can an extra release absorb it? | No: the curve is asymptotic, it does not recover on its own | 31 |

**Agent reading**: three indicators suffice to reproduce the diagnosis on a real repository — number of people per delivered feature, cost of a change of constant scope, time spent outside the produced code (workarounds, patches, searches). None requires instrumenting "quality".

---

## 4. The executive's view (p. 31-32)

Martin changes camera. What the developer experiences as daily frustration, the executive reads on a payroll curve:

- release 1: a few hundred thousand dollars per month;
- release 8: 20 million per month, "and climbing" (p. 32);
- and at the same time, almost no additional code.

Bringing figures 1.2 and 1.5 together gives the formula that hits a CFO: "the final $20 million bought almost nothing!" (p. 32).

**The question the chapter leaves open** is deliberately brutal: what action remains? An executive can "stamp their feet and rage at the developers" (p. 32), but that changes neither the structure nor the curve. The chapter therefore installs a problem that neither management nor developers can answer alone — which prepares chapter 2.

---

## 5. The hare, the tortoise and the Gorman experiment (p. 32-34)

Aesop's fable serves as a moral diagnosis. Modern developers do not sleep; they work "their butts off" (p. 33). But part of their brain sleeps: the part that knows clean, well-designed code matters.

The lie they accept has two levels:

1. **Deferral**: "We can clean it up later; we just have to get to market first!" (p. 33). It is false because market pressure never lets up; arriving first means having competitors on your heels.
2. **The speed trade-off**: writing dirty code would save time in the short term and cost in the long term. Martin calls this second belief a "bigger lie" (p. 33).

His refutation is a fact, not an opinion: "making messes is always slower than staying clean, no matter which time scale you are using" (p. 33). There is therefore no temporal trade-off to make; there is a factual error to correct.

**Jason Gorman's experiment** (p. 33-34) is the only experimental device in the chapter:

- six days, a program converting integers into Roman numerals;
- stopping criterion: a series of predefined acceptance tests;
- about 30 minutes per day;
- TDD on days 1, 3 and 5; without discipline on the other days;
- result: about **10% faster** with TDD; the slowest TDD day remains faster than the fastest non-TDD day.

Two reading caveats: the learning effect is pointed out by Martin himself (the last days are faster), without being neutralized in the comparison; and the sample is six days on a single person. The book draws a principle from it, not statistical proof.

The chapter's conclusion is a slogan that stands as a priority rule: "The only way to go fast, is to go well." (p. 34).

---

## 6. Rewriting is still the hare (p. 34-35)

The next temptation is to start from scratch. Martin places it in the same category: "that's just the Hare talking again" (p. 34). The overconfidence that produced the mess is exactly the one that promises to build better next time.

> Their overconfidence will drive the redesign into the same mess as the original project. (p. 34)

This is the most useful argument in the chapter for an agent: a rewrite is not a quality strategy, it is a strategy of **the same discipline applied to new code**. Without a change of practice, the curve reproduces itself.

The way out is therefore an explicit acknowledgment: "start taking responsibility for the mess that they've made" (p. 34), then work on what defines a good architecture (p. 35). The book does not promise a miracle method; it promises to describe what a clean architecture looks like.

---

## 7. Two values, only one of which is defended (p. 36)

Chapter 2 states the thesis in one sentence: every system provides **two** values to stakeholders, behavior and structure. Developers must uphold both. Yet "they often focus on one to the exclusion of the other" (p. 36), and most often on the lesser one.

**Value 1 — behavior** (p. 36-37). Programmers are hired to make a machine do what brings in or saves money. The vehicle is a functional specification or a requirements document; bugs are fixed in the debugger. Many believe that is their whole job: "They are sadly mistaken." (p. 37).

**Value 2 — structure** (p. 37). The word *software* is a compound: *ware* = product, *soft* = the second value. Software was invented to be soft, otherwise it would have been called *hardware*. It must therefore be easy to change.

The decisive passage is the distinction between **scope / shape**:

> The difficulty in making such a change should be proportional only to the scope of the change, and not to the shape of the change. (p. 37)

Scope is a property of the request; shape is a property of the system. Costs explode when the second adds to the first. Stakeholders see a stream of requests of comparable magnitude; developers see "a stream of jigsaw puzzle pieces" (p. 37) to insert into an ever more complex puzzle. Hence the image of square pegs in round holes.

| Change | Scope | Shape | Expected cost if the architecture is sound |
|---|---|---|---|
| Add a calculation rule | One rule | None | Local |
| Change a screen's presentation | One screen | None | Local |
| Replace the database | One implementation | Strong | Bounded by the boundary |
| Change the pricing policy | One module | Strong | Bounded if dependencies are inverted |
| Add a sales channel | One component | Strong | Component cost, not system cost |

The last row explains why chapter 2 precedes the technical chapters: without dependency inversion, the system's shape is frozen by its history, and every new request collides with that shape.

**Architectural consequence**: "architectures should be as shape agnostic as practical" (p. 38; the source reads "are practical"). The clause "as practical" is essential — the book does not demand total agnosticism, it demands not preferring a shape out of comfort.

---

## 8. Which is worth more? The argument from extremes (p. 38)

Managers often answer "that it works". Developers often follow. Martin considers this attitude wrong and refutes it with two limit cases:

| Case | What happens | Verdict |
|---|---|---|
| Perfect program, impossible to change | It stops working as soon as the requirement changes, and it cannot be repaired | Becomes useless |
| Program that does not work, easy to change | It is made to work, and maintained as requirements change | Remains useful |

The predictable objection — a program that is absolutely impossible to change does not exist — is addressed: there are systems **practically** impossible to change, "because the cost of change exceeds the benefit of change" (p. 38). Many systems reach that point on certain features or configurations.

The rhetorical reversal is useful: the same managers who declare functionality the priority will be "furious" (p. 38) if the estimate for a change is unaffordable. They therefore have a real interest in structure, which they do not express in the vocabulary of structure.

---

## 9. The Eisenhower matrix (p. 38-40)

Martin borrows the importance/urgency matrix and quotes Eisenhower:

> I have two kinds of problems, the urgent and the important. The urgent are not important, and the important are never urgent. (p. 39)

Application:

| | Urgent | Not urgent |
|---|---|---|
| **Important** | 1. To handle | 2. **Architecture** |
| **Not important** | 3. **Behavior** (often) | 4. To eliminate |

Ranking of priorities according to the book (p. 39):

1. urgent and important;
2. not urgent and important;
3. urgent and not important;
4. not urgent and not important.

Architecture occupies the top two places; behavior the first and the third. The shift is named bluntly: managers and developers promote position-3 items to position 1. "This failure then leads to ignoring the important architecture" (p. 40).

**Why the shift is structural, not moral**: a manager is not equipped to evaluate the importance of an architecture; that is the developers' trade. "That's what software developers were hired to do." (p. 40). Responsibility is therefore localized, not diffuse.

---

## 10. Fight for the architecture (p. 40)

The consequence is a duty to conflict. Martin uses two words: *fight*, then *struggle*, which he considers better.

> It's always a struggle. (p. 40)

Three points to remember:

- **Conflict is normal.** Management, marketing, sales, operations also defend what they believe is good for the company. The technical team is not a victim; it is a party.
- **The developer is a stakeholder.** "you are a stakeholder" (p. 40). They have their own interest in the software, and defending it is part of the job.
- **The duty is redoubled for the architect**, whose job description concerns structure, not features.

The final warning is a causal chain, not a threat:

> If architecture comes last, then the system will become ever more costly to develop (p. 40)

then, eventually, change becomes practically impossible on part or all of the system. And if that happens, the cause is named: the team "did not fight hard enough for what they knew was necessary" (p. 40).

**Agent reading**: the phrase does not say "impose the architecture". It says "fight on equal terms", with arguments of cost and shape. An agent that refuses a request without quantifying its future cost does not apply this chapter; it imitates it.

---

## 11. What these two chapters establish for what follows

Three takeaways that the rest of the book assumes:

1. **A testable definition**: quality is measured by human effort over the system's lifetime (p. 28). Everything that follows — SOLID, boundaries, dependency policy — is judged by that yardstick.
2. **An economic fact**: mess costs more than order, including in the short term (p. 33). So it is not a loan against the future: it already costs in the present.
3. **A balance of power**: structure is never urgent, so it is never defended by the other stakeholders (p. 39-40). Defending it is technical work, continuous, argued in terms of cost.

The rest of the book answers the question left by chapter 1: what does an architecture that keeps effort low look like? Chapters 3 to 6 start at the smallest level, the code, and with what three paradigms have taught us no longer to do (p. 41-45).

---

## Summary table — Martin's argument

| Argument | What it answers | Page |
|---|---|---|
| Design and architecture are a continuum | The separation of roles and contempt for detail | 27-28 |
| The goal is to minimize human resources | Architecture as an aesthetic exercise | 28 |
| Cost per line is multiplied by 40 in release 8 | The idea that mess is a matter of taste | 30 |
| Productivity collapses while effort increases | The accusation of laziness | 31 |
| $20M per month buys almost nothing | The idea that budget solves the problem | 32 |
| Making a mess is always slower, on any time scale | The trade-off "fast now, clean later" | 33 |
| Gorman: TDD 10% faster | "We don't have time to do it right" | 33-34 |
| Rewriting reproduces the mess | Headlong flight forward | 34 |
| Behavior is urgent, architecture is important | The tyranny of the ticket | 39 |
| Change speed must depend only on scope | The idea that all change is expensive "by nature" | 37 |
| An unchangeable program becomes useless | "Feature first" | 38 |
| Responsibility for importance is technical | "That's not my job" | 40 |

---

## Warning signs

| Observed signal | What the book says about it | Page |
|---|---|---|
| The team delivers faster by dirtying the code | "making messes is always slower than staying clean" | 33 |
| Each release requires more people for less code | The curve is the signature of a mess | 30-31 |
| Cost per line rises with each release | The trends are unsustainable, whatever the profitability | 30 |
| Nobody on the team can define a good architecture | Quality cannot be taken seriously without knowing this | 35 |
| "We'll clean up after the release" | Market pressure never lets up | 33 |
| The debate is only about features | Behavior is urgent and often not important | 39 |
| Someone proposes rewriting everything | That's the hare talking again | 34 |
| Structure is a topic "between developers" | Managers are not equipped to evaluate it | 40 |
| A change of constant scope costs more and more | The architecture is not shape-agnostic | 37 |
| Design is judged on its beauty | The criterion is effort over the lifetime | 28 |

## What the book forbids

- Separating design (low level) from architecture (high level) and entrusting one to people who ignore the other (p. 27-28).
- Judging an architecture on anything other than the human effort needed to build and maintain it (p. 28).
- Claiming that writing dirty code saves time in the short term: that is a factual error, not a trade-off (p. 33).
- Presenting a rewrite as the way out of the mess (p. 34).
- Treating behavior as the only value of software (p. 36-37).
- Accepting an architecture that "prefers a shape" without necessity (p. 38).
- Confusing urgency with importance, or letting a position-3 item rise to position 1 (p. 40).
- Leaving architecture last and then being surprised (p. 40).
- Justifying a request by urgency without ever quantifying its shape cost (p. 38, 40).
