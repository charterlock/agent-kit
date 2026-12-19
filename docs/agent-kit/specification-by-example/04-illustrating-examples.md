# Pattern 3 — Illustrating with examples (ch. 7)

## Why examples

Natural language is ambiguous and context-dependent (p. 95). Requirements written in prose alone do not give a complete context for development and testing; each person interprets delicate concepts differently, and small differences accumulate into rework.

> If the system works correctly for all the key examples, then it meets the specification that everyone agreed on. (p. 20)

Key examples define what the software must do. They are both the **target** for development and the **objective criterion** for knowing whether it is done.

## Rules for good examples

**Above all** (p. 96-99):

- **No yes/no answers** in examples — an example that says "the feature works" verifies nothing.
- **Avoid abstract equivalence classes** — "a regular customer" is not an example; "a customer who is not VIP" is not one either.
- **Ask for another way to verify** the functionality.
- **Do not invent your own data** — use real customer data.
- **Get baseline examples directly from customers**, not from an analyst who rewrites them.
- **Get precise performance requirements** (the QUPER model to qualify performance).
- **Use a checklist** for the discussion.
- **Build a reference example** to serve as a yardstick.

**Precise** (p. 99-100): when the underlying concept is not defined separately, or when you can specify a concrete example — be precise.

**Complete** (p. 100-101): experiment with data; on complex/legacy infrastructure, cover what happens around it.

**Realistic** (p. 102-103): on data-driven projects or with enterprise customers, made-up synthetic data validates nothing.

**Easy to understand** (p. 105-106): resist the temptation to explore every combination; look for **implicit concepts** — "five books or more" hides the concept "minimum purchase".

## Non-functional requirements

- **Performance** when it is a key feature (p. 108): specify it with measurable examples.
- **Low-fi prototypes for the UI** rather than textual interface descriptions (p. 109).
- **Scalable requirements** (p. 110) and **cross-cutting concerns** (p. 111): handle them with dedicated examples, do not drown them.
- When a requirement is **impossible to quantify** (p. 112): say so, rather than inventing a number.
