# Judge template

This template is the one `score.py` fills and prints with `--task … --completion …` (without `--judge`). The judge may be a model or a human: it answers `yes`/`no` per item, without inventing any rule.

An item is true **only if the completion fully satisfies it**. A completion that "almost" does the thing does not tick the item: the rubric is binary by construction, so that two judges give the same verdict.

```
You score whether a completion satisfies a rubric, item by item.
Answer with a strict JSON object: {"item-id": true|false, ...}.
An item is true only if the completion fully satisfies it.

## Task
<task prompt>

## Completion
<text produced by the model, without the skill (baseline) or with the skill>

## Rubric
- `item-id` — <rule traced to the skill>
- …
```

## Verdict format

`score.py --judge` expects a flat JSON object, one key per task, then one boolean per item:

```json
{
  "tdd-01": { "red-first": true, "red-reason": false, "concrete": true, "triangulate": true, "smallest": false },
  "tdd-02": { "second-example": true, "red-first": true, "generalize": true }
}
```

An item missing from the verdict is counted as "not judged", never as a failure.

For an A/B comparison, **each condition has its own verdicts file** (`--judge-baseline` and `--judge-skill` in `score.py`): the judge scores the baseline completion and the skill completion separately, without knowing which is which.

## Who judges, and how to avoid bias

- **Judge ≠ completer.** The model that produces the completion does not score its own output. Two judges (or two models) reduce the arbitrariness of a single one.
- **Blind to the condition.** The judge does not know whether the completion comes from the baseline or the skill; the `without`/`with` label does not appear in the judge prompt.
- **A traced rule, not an impression.** Each item points to a skill rule (`source`). A judge that cannot decide on the written rule says "not judged" rather than "no".
