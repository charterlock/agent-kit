---
description: Opens a work cycle from an idea, a feature or existing code — asks three questions, chooses a kit path and returns a one-page plan. Do not code anything, do not decide anything.
---

Input: $ARGUMENTS

If the input is empty, ask exactly these three things, then stop:

1. **Where are you?** an idea, a feature, existing code to take over, or a bug, debt or adjustment?
2. **What result do you want to achieve in the next cycle?**
3. **What material do you already have?** interview stories, a spec, a repository, or nothing?

Do not choose any path before the answers. Without the situation, you cannot distinguish an idea from a feature; without the result, you cannot tell whether the path is suitable; without the material, you cannot know which first step is possible.

Read `docs/agent-kit/routing.md` before answering (the detailed paths are in `docs/agent-kit/README.md`, to open only if the path remains ambiguous). You replace neither `/route` nor the commands: you choose the **entry point**, then hand over.

## The four paths

| Situation | Path | First step |
|---|---|---|
| An idea, a problem, a new product | Discovery then delivery | `/discover` |
| A feature in an existing product | Readiness then delivery | `/refine-us` |
| Existing code to take over | Survey then path 2 | `/survey` |
| A bug, debt or adjustment **without a new business decision** | Test first, without upstream product work | `tdd-pair` (primary agent, `Tab`), input B or D |

If the business objective is already clear but the chain objective → actors → impacts → deliverables is missing, add `/impact-map` between discovery and `/backlog`.

**Path 4.** A bug is a gap from a behavior **already decided**: the red test is the case that reproduces it (input B), or a finding already recorded (input D). There is no US, therefore no `/verify-us`: `tdd-pair` writes the reason for its absence. `design-gate` and review are still due. On code without tests, `tdd-pair` switches to legacy mode. When the user gives the expected behavior as already decided or documented and describes a gap between the code and that behavior, it is a bug: choose path 4 unconditionally, even if the fix changes the computed amounts — fixing a calculation is not changing the rule. Write in "What is missing" the written source of the rule if you cannot find it, without making it a prerequisite. The deciding question is asked only if the input says nothing about the expected behavior, or if it **proposes a rule different** from the one that exists (another threshold, another rate, another right): then it is path 2. If the fix changes what the product promises — a rule, a right, an amount — it is no longer a bug: path 2, and the PO decides.

## Steps

1. **Classify the situation** as idea, feature, existing code, or bug/debt/adjustment. If two readings remain possible, ask **one** question and stop. For a bug, the deciding question is: does the fix change what the product promises?
2. **Check the result**: is it observable, measurable, and tied to a named actor? A solution-goal ("deliver the new portal") or a wish without a measure is not a result; say so and refer to `/discover` or `framing-outcomes`.
3. **Check the material**: discovery without customer stories is not discovery. If the material is missing, name it and propose the first collection before any construction.
4. **Choose a single path.** Do not stack the three. A path that starts with discovery can then move to `/backlog`, then to delivery.
5. **Return the one-page plan.** It names the first command, the human gate that follows, and what is missing to move forward.

## Output

Return exactly this:

### Starting point

One sentence: the situation, the targeted result, and the available material. If one of the three is missing, write `to be provided`.

### Recommended path

The path, the first command, and the reason for the choice in one sentence. If two paths remain possible, say so and ask the deciding question.

### First step

The exact command or agent to run, with the arguments to provide. A single step: no ten-command plan. For path 4, what is missing is almost always a reproducible case: steps and concrete values.

### What is missing

The information or material that prevents going further, one per line. `None` if the path can start.

### What I do not do

Two or three explicit refusals: I do not code anything, I do not decide the backlog, I do not replace the PO's validation.

## Rules

- **A project that was never set up is not ready for `tdd-pair`.** If `docs/us/00-index.md` has no filled `## Execution` block, or if the path crosses a boundary without `docs/architecture/boundaries.md`, say so in "What is missing" and place `/setup` before `tdd-pair`. Do not require it for discovery.
- **A single path.** An answer that proposes all three has chosen nothing.
- **A single first step.** The full plan is built in the commands, not here.
- **No invented material.** A missing customer story is written `to be collected`, never reconstructed.
- **No product decision.** The goal, the target and the readiness verdict belong to the PO.
- **No code, no test, no file modification.**
- **At most two skills**: one for the decision, one for the method. Routing is in `docs/agent-kit/routing.md`; the full map `docs/agent-kit/skills-map.md` is only used to arbitrate a collision.
