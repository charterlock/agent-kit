# Testing assumptions, not ideas — chapter 10

Source: Teresa Torres, *Continuous Discovery Habits*, 2021. Pagination: pages 192-208 of the 271-page PDF edition (see the caveat in `00-index.md`).

## 1. The trap the chapter attacks

Torres describes teams that have learned to identify their assumptions then rush into testing (p. 192). Four defects recur:

- the test does not test the "leap of faith" assumption, but **the entire idea** (p. 192);
- nobody has defined **what would count as success** before launching (p. 192);
- the wrong people were tested (p. 192);
- interesting but off-topic data diverted attention (p. 192).

The image used is that of spaghetti thrown at the wall: one tries variants without a system, one gets ambiguous answers (p. 193).

> "If you've ever finished an experiment without knowing how to interpret the result, this chapter is for you." (p. 193, translated)

## 2. One tests a set of ideas, not one idea

Chapter 9 justified identifying the assumptions of three ideas; chapter 10 draws the consequence: one tests **the assumptions shared by a set of ideas** (p. 193-194).

Reason: testing a single idea reactivates the two biases of chapter 9. One notices favorable evidence, ignores the rest; and the more time one spends on it, the more attached one becomes (p. 193-194).

Measurable benefit: after one or two rounds of tests, one can **compare** the ideas, and certain shared assumptions make it possible to propose better ones (p. 196).

> "We don't test one idea at a time; we test the assumptions that a set of ideas depends on." (p. 194, translated)

## 3. Simulating an experience, evaluating a behavior

The framework has three steps (p. 194):

1. **Start from a poorly supported assumption**, located on the right of the chapter 9 map.
2. **Simulate a moment** where the participant can act for or against the assumption.
3. **Evaluate the observed behavior**, not stated intentions.

The rule on observation is the same as in chapter 5: one wants behaviors in a context, not general opinions nor statements about what one would do (p. 194).

### Do not over-simulate

> "The scope of the simulation must not exceed what is necessary." (p. 194, translated)

It is what makes it possible to hold several tests per week. A mock-up screen often suffices; there is no need to build a high-fidelity prototype.

### Choose the moment, not the feature

The streaming sports example (p. 195):

| Assumption | Simulated moment | What is observed |
|---|---|---|
| "our subscribers want to watch sports" | the user opens the service and chooses what to watch | how many choose a sports offering among movies and series |
| "they want to watch sports **with us**" | an important match is about to start | how many choose our service among three (or five) |

The second simulation is explicitly imperfect: the choice of one day does not predict that of another (p. 195). Torres does not seek perfection; she asks to take it into account when setting the threshold (p. 198).

## 4. The success criterion: people, not percentages

The most operational point of the chapter. "Some people" means nothing: the PM thinks 5 out of 10, the designer thinks 20 out of 100, and the team learns nothing (p. 196-197).

> "Don't say 'some people choose sports', say 'at least 3 people out of 10 choose sports'." (p. 197, translated)

Two effects, both necessary (p. 197):

1. **the team agrees on what the result will mean** — otherwise the test cannot support a decision;
2. **confirmation bias is countered** — without a prior threshold, the brain looks for favorable evidence when interpreting.

### How many people?

The number is a **subjective choice**, to be negotiated within the team (p. 197). Torres's criterion is not statistical:

> "The goal is not to prove that the assumption is true — it is to reduce risk." (p. 197, translated)

One tests as few people as possible to go fast, and enough for the team to dare act on the result. If the threshold seems too low given the imperfections of the simulation, one raises it; if it is too high, one lowers the number of participants (p. 198).

## 5. Early signal, then ramp-up

Torres refuses to start with a large experiment (p. 198): a survey of hundreds of customers, an A/B test in production, a representative sample. The cost is time, and it is paid **before** knowing whether the direction is right.

> "Start small. Only after a signal that justifies investing more, move to a larger, more reliable, more rigorous test." (p. 200, translated)

The *smoke test* example (p. 199): after a first test where 4 out of 10 people choose sports, a "sports" section is added on the real home screen, with a thumbs up/down and a comment field. One week of development, 500 participants in three days, threshold: at least 100 thumbs up. Why not start there? Because this test costs two weeks, and there is no reason to spend them before the signal.

**When to stop** (p. 200): when the risk is sufficiently reduced, or when the next test costs as much as building the idea.

## 6. False negatives and false positives

The chapter accepts statistical imperfection and makes an economic calculation of it (p. 200-203).

| Error | Definition | Real cost | What limits it |
|---|---|---|---|
| **False negative** | the test fails, the assumption was good | one to two days, then another test | diversity of participants, triangulation (p. 200-202) |
| **False positive** | the test succeeds, the assumption was false | the next, larger test | subsequent tests almost always reveal it (p. 202) |

Three arguments disarm the fear of the false negative:

1. **One does not decide on a single test.** One accumulates data points by testing three ideas (p. 201).
2. **Most assumptions concern a solution, not the opportunity.** A failure leads to adjusting the design, not to abandoning the need (p. 201).
3. **Ideas and opportunities are abundant.** Discarding one wrongly costs little, as long as one finds one that works (p. 202).

**Triangulation** consists in testing the same assumption through several methods: stated past behavior, choice in front of a mock-up, choice in front of an imminent match (p. 202).

## 7. "We are not scientists"

The passage is short and must be quoted, because it protects against two excesses (p. 203-204).

- A scientist seeks truth and produces knowledge; a product team seeks to **reduce risk** (p. 203).
- A discovery is not a truth: it is **evidence for or against** an assumption (p. 204).

> "Our goal is not to seek truth, but to reduce risk. We only need enough research to reduce the risk that the business cannot afford." (p. 204, translated)

Consequence: neither is a test of 5 people a shame, nor is a test of 5,000 people proof. Rigor is measured by the remaining risk, not by the protocol.

## 8. The instruments

Three tools suffice for most tests (p. 204-206):

| Instrument | What it allows | When to use it |
|---|---|---|
| **Unmoderated user test** | publish a prototype, a task, questions; receive the videos | simulate a moment, observe a behavior |
| **One-question survey** | quickly question a panel | check a preference or past behavior |
| **Existing data** | look for the signal in one's own database | when the data is already there |

Two rules of use:

- **Ask about the past, not intention.** "When did you last watch a match?" rather than "would you watch…" (p. 205-206).
- **Define sampling before digging into the data**: how many queries, how many must be sports-related, what does "sports-related" mean (p. 206).

## 9. Five anti-patterns (p. 207-208)

| Anti-pattern | Why it fails | Correction |
|---|---|---|
| **Over-elaborate simulation** | days or weeks for one test | one to two days, one week maximum (p. 207) |
| **Percentage thresholds** | "70%" is ambiguous and overinterprets a small sample | "7 people out of 10" (p. 207) |
| **Insufficient criteria** | one misses a decisive measure | define the number tested, the number expected, and each measured behavior (p. 207) |
| **Wrong participants** | one tests the easiest to recruit | filter on the real need, and diversify (p. 208) |
| **Test designed to fail** | a failure becomes uninterpretable | design first the **most favorable** case; if it fails, the result is clear (p. 208) |

The last is counter-intuitive and worth retaining: one starts with the audience most likely to succeed, precisely so that failure is informative. If the test fails on the most favorable, nobody can say "you tested the wrong people" (p. 208).

## 10. What the chapter does not give

- **No sample size.** The number is negotiated, it is not calculated (p. 197-198).
- **No guarantee of external validity.** Torres accepts it: a small test is not representative, and this is compensated by repetition and triangulation.
- **No exhaustive catalog of experiments.** She refers to Klein (*UX for Lean Startups*) and Bland (*Testing Business Ideas*) for the encyclopedia of experiment types (p. 206).
