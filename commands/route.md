---
description: Routes a question to the right skill, agent or command in the kit — reads docs/agent-kit/routing.md and returns a routing finding, never a decision. Use when someone does not know which skill, agent or command applies to a need.
---

Question: $ARGUMENTS

If the input above is empty, ask for the question or need to route, then stop. Without a question, you do not know what to route.

You apply **no** method: you say who applies it. Before answering, read `docs/agent-kit/routing.md` (one page: skills, agents, commands).

Read `docs/agent-kit/skills-map.md` only if two skills overlap, and then only the "Hot boundaries" section (search for its title, do not load the whole file): it is what provides the arbitration line to quote.

A routing is a **finding** to validate, not a decision: it is a command, not an agent.

## Routing

**Question**: rephrased in one sentence, as close as possible to what is being asked.

**Main skill**: `<name>` — the question this skill owns, in one line. If there is only one, say so.

**Complementary skills**: in loading order, each justified in one line. "None" if the main one is enough. Never more than three in total.

**Role**:
- an **agent** (`domain-modeler`, `tdd-pair`, `tdd-worker`, `code-reviewer`) if the request is about a **decision to settle or a role to hold**;
- a **command** (`/backlog`, `/discover`, `/impact-map`, `/refine-us`, `/setup`, `/start`, `/survey`, `/sync-docs`) if the step produces a **hypothesis to validate** by the PO;
- "none" if one skill is enough.

**Arbitration**: if two skills overlap, quote verbatim the line from the map that settles it.

## Uncertainties

The cases where the routing depends on a detail the question does not provide, one per line. If there are none, write "None".

## Refusals

If no kit entry matches, say so and name the closest one, marked "uncertain". Never invent a skill, agent or command.
