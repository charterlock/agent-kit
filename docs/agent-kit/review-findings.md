# Review findings contract — JSON schema v1

The `code-reviewer` report remains readable by a human. When it must be consumed by a host executing the graph — in particular so that a `foreach` node fixes findings one by one through `tdd-microcycle@1` — it also carries a structured **`findings` block**.

The contract is stable and versioned: `schema_version: 1`. The Markdown format alone does not change; the block is added at the end of the report.

## Shape of the block

A structured report contains **exactly one** fenced code block, tagged `findings`, placed **at the end of the report**. The block content is a single JSON object, with no comment or text outside the JSON.

````text
```findings
{
  "schema_version": 1,
  "artifact": "diff:src/review.py",
  "grid": "clean-code",
  "findings": []
}
```
````

The block is mandatory for the `code-reviewer` agent at the end of the report; on the host side, its absence is tolerated as an unstructured report, while a present and invalid block is an explicit error. Three states are distinguished by the host:

| Report state | Effect |
|---|---|
| **Absent block** | Findings **unstructured**: the Markdown report remains a readable review, but no finding is indexed or iterated over by `foreach`. |
| **Block present and invalid** | **Explicit error**: unreadable JSON, non-conforming schema, duplicate `id`, value outside enum, invalid `line`, etc. The host names the report, the attempt and the reason; it does not ignore the block and does not silently truncate it. |
| **Block present and valid** | The host records the validated findings as evidence in its own storage layout and exposes them to `foreach`. |

The validated object is kept as evidence by the host; `<review>` is the name of the review node in the graph and `<attempt>` the host's attempt number. The evidence storage layout is host-defined and is not part of this contract.

## Root object

| Field | Type | Required | Constraint |
|---|---|---|---|
| `schema_version` | integer | yes | exactly `1` |
| `artifact` | string | yes | what was reviewed: diff, files or repository (non-empty) |
| `grid` | string | yes | slug of the grid used (`clean-code`, `refactoring`, …) |
| `findings` | array | yes | list of finding objects, possibly empty |

## Finding objects

**Required** fields:

| Field | Type | Constraint |
|---|---|---|
| `id` | string | non-empty and **unique** in the `findings` array |
| `severity` | string | `blocking`, `major`, `minor` or `nit` |
| `kind` | string | `behavior`, `structure` or `nit` |
| `category` | string (optional) | `behaviour`, `architecture`, `scope`, `spec-gap`, `debt` or `test-debt`; absent legacy value = `behaviour`; any other value is an explicit error |
| `title` | string | short, non-empty title |
| `file` | string | path of the file concerned, non-empty |
| `line` | integer or `null` | integer `>= 1`, or `null` for a file-level finding |
| `symptom` | string | what is concretely observed |
| `fix` | string | proposed minimal change |

**Optional** fields:

| Field | Type | Role |
|---|---|---|
| `rule` | string | rule or smell from the chosen catalogue, with its identifier |
| `impact` | string | concrete consequence if the finding remains |
| `test` | string | test to write, phrased in Given-When-Then (Given context, When action, Then observable result), which must fail before the fix |
| `skill` | string | skill that owns the decision |

Severity and class values use the human report's vocabulary: `blocking` = blocking, `major` = major, `minor` = minor, `nit` = preference; `kind` separates behavior, structure and nit. `category` separates code defects (`behaviour`, `architecture`, `scope`) from out-of-loop items (`spec-gap`, `debt`, `test-debt`); reviewers should emit it, readers accept its absence as legacy `behaviour`.

## Concrete example

```findings
{
  "schema_version": 1,
  "artifact": "diff:src/approval.py",
  "grid": "clean-code",
  "findings": [
    {
      "id": "F1",
      "severity": "major",
      "kind": "behavior",
      "category": "behaviour",
      "title": "A silent refusal is treated as an approval",
      "file": "src/approval.py",
      "line": 42,
      "symptom": "An empty response or a timeout falls back to the approval path.",
      "fix": "Make the result explicit and refuse when the response is absent.",
      "rule": "clean-code — do not hide an error case",
      "impact": "An unvalidated request may be executed.",
      "test": "Given an empty response, When the service processes the response, Then the refusal is explicit",
      "skill": "clean-code"
    },
    {
      "id": "F2",
      "severity": "nit",
      "kind": "nit",
      "category": "debt",
      "title": "Abbreviated variable name",
      "file": "src/approval.py",
      "line": null,
      "symptom": "The parameter `resp` does not say what it contains.",
      "fix": "Rename it `approval_response`.",
      "skill": "clean-code"
    }
  ]
}
```

## Consumption by `foreach`

A call node `foreach: <review>` iterates over the validated findings of the designated review node. In its `with` field, it exposes:

- `${finding.<field>}` for each finding field (`id`, `severity`, `kind`, optional `category`, `title`, `file`, `line`, `symptom`, `fix`, and the optional `rule`, `impact`, `test`, `skill`);
- `${finding.location}`, derived from `file` and `line`: `file:line` when `line` is an integer, `file` alone when `line` is `null`.

Example:

```text
node fix
  does: fix each finding through a bounded TDD cycle
  uses: tdd-microcycle@1
  foreach: review
  with: scenario=${finding.id}, test-command=`pytest -q`, test-path=tests/, src-path=src/
  out: fix-proof
  max: 3
  max-depth: 2
  pass: review
  fail: suspend:review-stuck
```

`graph_check` rejects an unknown `${finding.X}` placeholder. An absent block leaves the report unstructured: `foreach` then has no finding to iterate over. Bounding (`max`, `max-depth`) and resuming a review → fixes loop are described in [the reusable graphs](graphs.md).
