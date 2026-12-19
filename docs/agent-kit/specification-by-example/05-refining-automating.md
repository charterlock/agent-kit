# Patterns 4-5 — Refining and automating (ch. 8-9)

## Refining the specification

Open discussion produces examples more detailed than necessary. Business users think in terms of UI (clicks, fields); these wordy descriptions constrain the system by detailing *how* to do things rather than *what* to do (p. 20). Examples must be **concise** to be useful.

A good spec (p. 116) looks like the "free delivery" table: a title, a goal sentence, a table *customer type × basket content → delivery*. A bad spec (p. 117) describes the click path instead of the behavior.

The rules (p. 119-135):

- **Precise and testable examples**; **scripts are not specs** (p. 119).
- **No flow descriptions** ("then click, then…") — describe behavior, not the path (p. 120).
- **The spec talks about business functionality, not software design** (p. 121). Avoid specs tightly coupled to code (p. 121); on legacy systems, describe expected behavior, not implementation (p. 122).
- **Self-explanatory**: a spec must explain itself. Start with basic examples then extend; use **Given-When-Then** language; do not declare all dependencies; do not always rely on defaults; give a descriptive title and a goal sentence (p. 124-125).
- **Do not over-specify** examples (p. 126); describe rules with many parameter combinations through the concept, not by enumeration (p. 128).
- **Apply defaults in the automation layer**, not in the spec (p. 131).
- **The spec in domain language** (p. 132): business vocabulary, not technical jargon.

## Automating without changing the specification

Validation will be repeated dozens of times; doing it by hand introduces delays and slow feedback. Automation is the solution, but it differs from classic automation (p. 21): **automate while keeping the information literally identical**, without translation. No "second version of the truth" (Word + tests) that drifts out of sync.

- **Is automation required?** Start with a simple project to learn the tools; build confidence with UI tests; automate **along system boundaries** and **under the skin** of the application (p. 137-139). Only verify UI functionality with UI specs (p. 139); avoid pre-filled data (p. 139).
- **Getting started**: plan automation from the outset (p. 140); do not **postpone or delegate** it (p. 141); do not automate existing manual test scripts (p. 142).
- **Managing the automation layer**: do not treat it as second-class code (p. 145); describe validation processes in the automation layer (p. 146); **do not replicate business logic** in the test layer (p. 147); on complex integrations, isolate (p. 148); **do not verify business logic through the UI** (p. 149).
- **Automate the UI** at a higher level of abstraction (p. 152-153); when the UI contains complex logic, handle it separately (p. 154); avoid recorded UI tests (p. 155); raise the context in the database (p. 157).
- **Test data management** (p. 157-160): for non-data-driven logic, use pre-filled reference data; for data-driven systems, draw prototypes from the database.

The result: the **executable specification** — understandable by all, target for development, validation criterion, and clarification document. A single place to change (p. 21).
