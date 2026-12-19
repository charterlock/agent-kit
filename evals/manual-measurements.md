# Manual measurements 1 and 4 — protocol

These two measurements require opening OpenCode yourself: a sub-agent sees neither the actual system prompt nor its own tokens (the `subagent` tool does not report them), and the locally installed `opencode` CLI (1.18.29) only has OpenAI credentials and does not see V2 TUI sessions. They are independent of each other and of measurement 5, already done. Allow 15 minutes for both and a few cents.

Before starting, from the repository root:

```bash
python3 scripts/build.py && python3 scripts/build.py --check
```

**Model**: `anthropic/claude-haiku-5-5`, same reasoning variant everywhere. Note it down.

## Measurement 1 — actual tokens on opening

**Question**: how many tokens does the kit add before any work, and how much do `/route` and the first turn of `tdd-pair` cost? Skills are only loaded when the `skill` tool is called: only their descriptions (~5.7 KB) and the list of agents and commands are in the opening context. Current estimate: ~1.7k tokens, never measured.

### Prepare two folders identical except for the kit

```bash
for d in kit-on kit-off; do
  mkdir -p /tmp/$d && git -C /tmp/$d init -q
  cp opencode.jsonc /tmp/$d/          # cuts the same global MCPs in both
done
cp -R dist/opencode-v2/. /tmp/kit-on/  # the kit only in kit-on
```

`opencode.jsonc` is copied into both: without it, global MCPs would inflate both sessions unevenly and hide the difference.

### Record, in this order, in a **new session** for each folder

| # | Folder | Action | To record |
|---|---|---|---|
| A | `kit-off` | `opencode` in `/tmp/kit-off`, Haiku model, send exactly `Reply only: ok` | first-turn input tokens (and cache read/write if shown) |
| B | `kit-on` | same in `/tmp/kit-on`, **same message** | same |
| C | `kit-on` | same session, `/route I have a class without tests to modify, where do I start?` | turn tokens, **and** by how much the context grows |
| D | `kit-on` | new session, choose the `tdd-pair` agent (Ctrl+X then A), send `Reply only: ok` | first-turn input tokens |

- **Where to read tokens**: the TUI's context or cost indicator if it exists (Ctrl+P to search); otherwise `opencode session export <id>` then look for the token fields of the first assistant message. I could not verify the export format: **paste it to me as-is** if the TUI shows nothing, I will read it.
- Record the three values separately if they are split (input, cache read, cache write) rather than a sum: a warm cache skews the difference.
- Do not send anything else before the first reading: a second turn mixes in the first's context.

### Decision (the one in the plan, `ROADMAP.md`)

Difference **B − A** on opening:

| Difference | Decision |
|---|---|
| ≤ 2.5k tokens | keep the full kit, build profiles still deferred |
| > 5k tokens | reopen build profiles (axis 5, points 1-2) |
| in between | up to you to decide |

C and D are absolute costs of the kit: they replace the estimates (`/route` ~1.9k) but do not trigger a decision.

## Measurement 4 — `subagent: true` and the `question` tool

**Question**: can a child launched in the background by a `subagent: true` command question the user? `/verify-us` stops to ask a question when the story or baseline is missing; if the child cannot, isolating it in a clean context would break it.

### Prepare a throwaway command, outside the repository

```bash
mkdir -p /tmp/probe/.opencode/commands && git -C /tmp/probe init -q
cat > /tmp/probe/.opencode/commands/probe-child.md <<'EOF'
---
description: Throwaway probe — can a background child question the user?
agent: general
model: anthropic/claude-haiku-5-5
subagent: true
---

Use the `question` tool to ask the user: "What is your favorite fruit?", with two options: apple, pear. Then write only: "Answer received: <the answer>". If the `question` tool is missing or the call fails, write only: "QUESTION IMPOSSIBLE: <the exact reason, word for word>".
EOF
sed 's/^subagent: true/subagent: false/' /tmp/probe/.opencode/commands/probe-child.md > /tmp/probe/.opencode/commands/probe-current.md
sed 's/^agent: general/agent: build/' /tmp/probe/.opencode/commands/probe-child.md > /tmp/probe/.opencode/commands/probe-child-primary.md
```

Three commands: the child with the `general` agent, the control in the current session (`subagent: false`), and the child with a primary agent (`build`, which `subagent: true` forces into a child according to the documentation).

### Run, in `/tmp/probe`

`opencode`, then in order:

| # | Command | What to observe |
|---|---|---|
| 1 | `/probe-current` | **Control.** Does a question box appear? Does the answer come back? If not, the probe is badly written: stop there. |
| 2 | `/probe-child` | Does the question box appear, and **where** (parent session, child tab, nowhere)? Can it be answered? What does the parent receive at the end? |
| 3 | `/probe-child-primary` | Same observation. |

Record, for 2 and 3: (a) is the question asked, (b) does the answer reach the child, (c) the parent's final message, **word for word** if it contains `QUESTION IMPOSSIBLE`.

### Decision (the one in the plan)

| Result | Next step |
|---|---|
| The child can question the user and the answer reaches it (2 or 3) | implement the neutral field translated per target (like `access`) in `build.py` and apply it to `/verify-us` |
| The child cannot, or the question remains unanswered | leave `/verify-us` in the current session, note it in `ROADMAP.md` |
| 2 and 3 differ | say so: the neutral field will have to require a specific agent |

A child that asks the question **but** whose parent sees nothing is a failure for `/verify-us`: the user would not know they need to answer.

## Reporting the results

Paste me, per measurement, the completed table (A to D; 1 to 3) and, if needed, the session export. I will then update `ROADMAP.md`, replace the token estimates of axis 5 with the measurements, and apply the resulting decision.
