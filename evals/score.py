#!/usr/bin/env python3
"""Score model completions against traced rubrics, and compare A/B.

The harness never produces the judge's verdict itself: a rubric item is
behavioral, so a judge (model or human) answers `yes`/`no` per item.
`score.py` does two things:

  * without `--judge`: prints the judge prompt for each task+completion pair;
  * with `--judge`: merges verdicts and prints a scorecard.

A task's score is the number of `yes` items over the judged items; an item
with no verdict is counted separately, never as a failure.

Usage:
    python3 evals/score.py --task evals/tasks/tdd-01.json --completion completion.md
    python3 evals/score.py --task evals/tasks/ --completion out/ --judge verdicts.json
    python3 evals/score.py --compare out/baseline/ out/skill/ \
        --judge-baseline verdicts-baseline.json --judge-skill verdicts-skill.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TASKS = ROOT / "tasks"


def load_task(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    for key in ("id", "name", "skill", "prompt", "rubric"):
        if key not in data:
            raise SystemExit(f"{path.name}: missing key \"{key}\"")
    return data


def task_files(path: str) -> list[Path]:
    p = Path(path)
    if p.is_dir():
        return sorted(p.glob("*.json"))
    return [p]


def completion_for(task_id: str, completion: str) -> str | None:
    c = Path(completion)
    if c.is_dir():
        f = c / f"{task_id}.md"
        if not f.is_file():
            return None
        return f.read_text(encoding="utf-8")
    return c.read_text(encoding="utf-8")


def verdicts_from(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def judge_prompt(task: dict, completion: str) -> str:
    rubric = "\n".join(
        f"- `{item['id']}` — {item['rule']}" for item in task["rubric"]
    )
    return (
        "You score whether a completion satisfies a rubric, item by item.\n"
        "Answer with a strict JSON object: {\"item-id\": true|false, ...}.\n"
        "An item is true only if the completion fully satisfies it.\n\n"
        f"## Task\n{task['prompt']}\n\n"
        f"## Completion\n{completion}\n\n"
        f"## Rubric\n{rubric}\n"
    )


def tally(task: dict, verdicts: dict) -> tuple[int, int, int, list]:
    """(yes, no, unjudged, items with their verdict)."""
    per_task = verdicts.get(task["id"], {})
    items = [(item, per_task.get(item["id"])) for item in task["rubric"]]
    passed = sum(1 for _, v in items if v is True)
    failed = sum(1 for _, v in items if v is False)
    unjudged = sum(1 for _, v in items if v is None)
    return passed, failed, unjudged, items


def score_label(passed: int, failed: int) -> str:
    total = passed + failed
    return f"{passed}/{total}" if total else "—"


def print_scorecard(task: dict, completion: str | None, verdicts: dict) -> None:
    if completion is None:
        print(f"[{task['id']}] completion not found")
        return
    passed, failed, unjudged, items = tally(task, verdicts)
    print(f"{task['id']}  {task['name']}  {score_label(passed, failed)}"
          f"{f'  (+{unjudged} not judged)' if unjudged else ''}")
    for item, verdict in items:
        mark = "yes" if verdict is True else "no" if verdict is False else "·"
        print(f"  {mark}  {item['id']}  {item['rule']}")


def emit_prompts(task: dict, completion: str | None) -> None:
    if completion is None:
        print(f"[{task['id']}] completion not found")
        return
    print(f"---- {task['id']} ----")
    print(judge_prompt(task, completion))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", help="task file or folder (JSON); default: evals/tasks/")
    parser.add_argument("--completion", help="model completion (file or folder)")
    parser.add_argument("--judge", help="judge verdicts (JSON: {id: {item: bool}})")
    parser.add_argument("--compare", nargs=2, metavar=("BASELINE", "SKILL"),
                        help="compare two completion folders (A/B)")
    parser.add_argument("--judge-baseline", help="verdicts for the baseline condition")
    parser.add_argument("--judge-skill", help="verdicts for the skill condition")
    args = parser.parse_args(argv)

    verdicts = verdicts_from(args.judge) if args.judge else {}

    if args.compare:
        baseline_dir, skill_dir = args.compare
        if not (args.judge_baseline and args.judge_skill):
            parser.error("--compare requires --judge-baseline and --judge-skill "
                         "(both conditions have distinct verdicts)")
            return 2
        verdicts_b = verdicts_from(args.judge_baseline)
        verdicts_s = verdicts_from(args.judge_skill)
        print(f"{'task':<10} {'name':<34} {'without':>7} {'with':>7} {'Δ':>5}")
        print("-" * 67)
        for path in task_files(args.task or str(TASKS)):
            task = load_task(path)
            b = completion_for(task["id"], baseline_dir)
            s = completion_for(task["id"], skill_dir)
            bp, bf, bu, _ = tally(task, verdicts_b) if b is not None else (0, 0, 0, [])
            sp, sf, su, _ = tally(task, verdicts_s) if s is not None else (0, 0, 0, [])
            blabel = score_label(bp, bf)
            slabel = score_label(sp, sf)
            delta = (sp - bp) if (bp + bf) and (sp + sf) else "·"
            print(f"{task['id']:<10} {task['name']:<34} {blabel:>7} {slabel:>7} {delta:>5}")
        return 0

    if not args.task or not args.completion:
        parser.error("--task and --completion are required (or --compare)")
        return 2

    for path in task_files(args.task):
        task = load_task(path)
        completion = completion_for(task["id"], args.completion)
        if args.judge:
            print_scorecard(task, completion, verdicts)
        else:
            emit_prompts(task, completion)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
