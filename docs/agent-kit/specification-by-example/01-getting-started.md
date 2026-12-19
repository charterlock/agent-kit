# Part 1 — Getting started (ch. 1-4)

## 1. The benefits

> Building the product right and building the right product are two different things. We need to do both in order to succeed. (p. 3)

For ten years, the community has focused on **building right** (technical practices, TDD, CI). But delivering a wrong product fast is no better than delivering a right product slowly. To build the **right** product, you need (p. 4): the same understanding shared by all participants, precise specifications (no rework caused by ambiguity), an objective way to measure "it's done", and documentation that makes change easier.

Four benefits stand out from the ~50 projects studied (p. 6):

1. **Changing more effectively** — thanks to *living documentation*, a reliable source on functionality, as reliable as code but readable. Iowa Student Loan rewrote a core system in a month; Songkick estimates it saved 50% of change time (p. 6-8).
2. **Better quality** — clear expectations and effective validation. Sabre delivered with a single severity-1 incident; BNP Paribas (Sierra) has run without a major incident since 2005 (p. 8-9).
3. **Less rework** — collaboration on specs eliminates back-and-forth. Sky Network Services: "we deliver when we say we deliver"; Trader Media saw quality plummet when the team abandoned the practice under pressure (p. 12-14).
4. **Better role alignment** — an end to the "done", "done-done", "done-done-done" columns; analysis, development and testing converge (p. 14-16).

The benefit is not limited to agile: a telecom company in Waterfall saved £1.7M in 2007 by detecting defects earlier (p. 12).

## 2. The seven patterns, in overview

The seven patterns of the process (p. 19-24), in a deliberate but **just-in-time** order (they are not chained all at once, nor before development — p. 18):

1. **Derive scope from goals.** A scope is a solution. Handing the solution to the customer amounts to asking them to be a software designer; yet "business users aren't software designers" (p. 19).
2. **Specify collaboratively.** A spec written alone lets details get lost; collaboration captures the whole team's knowledge (p. 19-20).
3. **Illustrate with examples.** Natural language is ambiguous; concrete examples chase away misunderstandings and define the target (p. 20).
4. **Refine the specification.** Raw examples carry too much detail; remove the superfluous to keep only *what* the software must do, not *how* (p. 20-21).
5. **Automate without changing the specification.** Automation does not translate the spec; it keeps it literally identical → executable specification, a single source of truth (p. 21-22).
6. **Validate frequently.** A spec executed often becomes as reliable as code (p. 23).
7. **Evolve documentation.** Well-organized and up-to-date specs form living documentation (p. 24).

**Tests = specifications.** When a spec is written as very concrete examples, it serves as a test; automated, it becomes an executable acceptance test. For this book, the two words are interchangeable (p. 23). Exploratory or usability tests, however, are not specs.

The running "free delivery" example (p. 24-27) shows the artifact end to end: business goal → scope (user stories) → key examples → specification with examples → executable specification → living documentation.

## 3. Living documentation

Two models coexist (p. 29): the **acceptance-test-driven model** (ATDD — clear targets, anti-regression) and the **behavior-specification-driven model** (BDD — understanding shared through collaboration). Neither is superior: the first serves initial adoption, the second explains delivery once the process is running smoothly.

But the long-term benefit is not anti-regression (regression defect-detection effectiveness is only 23%, Capers Jones, p. 29). It is **documentation**. The real problem that living documentation solves: "**system archeology**" — reverse-engineering functionality from the code when no one knows anymore what the system does (Christian Hassa, p. 30).

- Paper documentation that is "not quite correct" ages like bad wine (p. 30); undocumented code forces archeology.
- **Automated tests** suffer from the opposite problem: easy to find (they fail), but hard to maintain if they do not reveal their *purpose* (p. 31).
- Living documentation reconciles the two: executable specs live with the code, always synchronized. Tim Andersen (Iowa Student Loan): "if I can't have it automated, I don't trust it" (p. 32).
- **"If specifications with examples were pages, living documentation would be the book"** (p. 32).

Treating documentation as a delivery artifact in its own right settles questions up front: specs go into version control, remain in business language (not technical), their clarity is no longer technical debt, and they are not delegated to a junior (p. 34-35). The model is especially valuable for systems that automate complex business processes; a UI-focused project will get less out of it (p. 35).

## 4. Starting the change

The ideas are old (Weinberg & Gause 1989, the V model 1986, Ward Cunningham and WyCASH+ 1989), but long delivery phases made them impractical. Agile, by shortening the phases, makes them viable (p. 36). Adam Geras: "quality is being prepared for the usual so that you have time to deal with the unusual" (p. 37).

Starting involves the **process** (p. 37-42: start with functional test automation, avoid "agile" vocabulary with skeptics, keep one person on legacy scripts, obtain sign-off on scope rather than on specs) and the **culture** (p. 43-49: ensure management support, sell the practice as a better way to do acceptance testing, do not make automation a goal, do not focus on a single tool).

Two points on sign-off and traceability (p. 55-59): keep executable specs in version control, and adapt sign-off (iteration by iteration, longer milestones, regulatory requirements). The **warning signs** (p. 59-62): tests that keep changing, "boomerangs" (one change breaks another), organizational misalignment, "just in case" code, and "shotgun surgery" (a modification that explodes everywhere).
