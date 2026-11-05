#!/usr/bin/env python3
"""Route each question to the kit entry that owns it, and score the answers.

The harness never calls a model. `--prompts` or `--batch` prints the prompt to
give to the model under test; `--answers` scores what the model returned;
`--check` validates the case set against the real catalogue.

Usage:
    python3 evals/routing/score_routing.py --check
    python3 evals/routing/score_routing.py --prompts
    python3 evals/routing/score_routing.py --batch > prompt.txt
    python3 evals/routing/score_routing.py --answers answers.json
    python3 evals/routing/score_routing.py --answers answers/
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CASES = ROOT / "evals" / "routing" / "cases.json"
KINDS = ("skill", "agent", "command", "none")
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
DESCRIPTION = re.compile(r"^description:\s*(.+)$", re.M)


def _description(path: Path) -> str | None:
    match = FRONTMATTER.match(path.read_text(encoding="utf-8"))
    if not match:
        return None
    description = DESCRIPTION.search(match.group(1))
    return description.group(1).strip() if description else None


def load_catalog(root: Path = ROOT) -> list[dict]:
    """The real routing signal: names and descriptions, as the host reads them."""
    catalog: list[dict] = []
    for kind, folder, pattern in (
        ("skill", "skills", "*/SKILL.md"),
        ("agent", "agents", "*.md"),
        ("command", "commands", "*.md"),
    ):
        for path in sorted((root / folder).glob(pattern)):
            name = path.parent.name if kind == "skill" else path.stem
            description = _description(path)
            if description:
                catalog.append(
                    {"kind": kind, "name": name, "description": description}
                )
    return catalog


def load_cases(path: Path = CASES) -> list[dict]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise SystemExit(f"{path} : un tableau de cas est attendu")
    return data


def validate(cases: list[dict], catalog: list[dict]) -> list[str]:
    problems: list[str] = []
    known = {(entry["kind"], entry["name"]) for entry in catalog}
    seen: set[str] = set()

    for case in cases:
        cid = case.get("id")
        if not cid:
            problems.append("un cas n'a pas d'id")
            continue
        if cid in seen:
            problems.append(f"{cid} : id dupliqué")
        seen.add(cid)

        expected = case.get("expected")
        if not expected or "kind" not in expected or "name" not in expected:
            problems.append(f"{cid} : expected manquant")
        elif expected["kind"] != "none":
            if (expected["kind"], expected["name"]) not in known:
                problems.append(
                    f"{cid} : expected {expected['kind']}/{expected['name']} "
                    "absent du catalogue"
                )

        for alt in case.get("accept", []):
            if not isinstance(alt, dict) or "kind" not in alt or "name" not in alt:
                problems.append(f"{cid} : accept doit être un objet {{kind, name}}")
            elif alt["kind"] != "none" and (alt["kind"], alt["name"]) not in known:
                problems.append(
                    f"{cid} : accept {alt['kind']}/{alt['name']} absent du catalogue"
                )

        if not case.get("prompt"):
            problems.append(f"{cid} : prompt vide")

    return problems


def catalog_text(catalog: list[dict]) -> str:
    return "\n".join(
        f"- [{entry['kind']}] {entry['name']} — {entry['description']}"
        for entry in catalog
    )


def case_prompt(case: dict, catalog: list[dict]) -> str:
    return (
        "Tu es un routeur. Choisis exactement une entrée du catalogue pour la question.\n"
        'Si aucune entrée ne convient, réponds "none".\n'
        'Réponds par un JSON strict : {"choice": "<nom>", '
        '"kind": "skill|agent|command|none", "why": "<une phrase>"}.\n'
        "N'invente aucune entrée hors catalogue.\n\n"
        f"## Catalogue\n{catalog_text(catalog)}\n\n"
        f"## Question\n{case['prompt']}\n"
    )


def batch_prompt(cases: list[dict], catalog: list[dict]) -> str:
    questions = "\n\n".join(
        f"### {case['id']}\n{case['prompt']}" for case in cases
    )
    return (
        "Tu es un routeur. Pour chaque question, choisis exactement une entrée "
        "du catalogue.\n"
        'Si aucune entrée ne convient, réponds "none".\n'
        'Réponds par un JSON strict : {"<id>": {"choice": "<nom>", '
        '"kind": "skill|agent|command|none", "why": "<une phrase>"}, ...}.\n'
        "N'invente aucune entrée hors catalogue.\n\n"
        f"## Catalogue\n{catalog_text(catalog)}\n\n"
        f"## Questions\n{questions}\n"
    )


def load_answers(path: str) -> dict:
    target = Path(path)
    if target.is_dir():
        answers: dict = {}
        for file in sorted(target.glob("*.json")):
            answers[file.stem] = json.loads(file.read_text(encoding="utf-8"))
        return answers
    data = json.loads(target.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SystemExit(f"{path} : un objet {{id: réponse}} est attendu")
    return data


def normalize(answer) -> dict | None:
    if isinstance(answer, str):
        return {"choice": answer, "kind": None, "why": ""}
    if not isinstance(answer, dict):
        return None
    choice = answer.get("choice") or answer.get("name") or answer.get("answer")
    if not choice:
        return None
    return {
        "choice": str(choice),
        "kind": answer.get("kind"),
        "why": answer.get("why", ""),
    }


def score(cases: list[dict], answers: dict) -> list[dict]:
    rows: list[dict] = []
    for case in cases:
        raw = answers.get(case["id"])
        answer = normalize(raw) if raw is not None else None
        expected = case["expected"]
        allowed = [expected["name"]] + [
            alt["name"] for alt in case.get("accept", [])
        ]
        got = answer["choice"] if answer else None
        if answer is None:
            status = "missing"
        elif got in allowed:
            status = "ok"
        else:
            status = "miss"
        rows.append(
            {
                "case": case,
                "answer": answer,
                "got": got,
                "allowed": allowed,
                "status": status,
                "exact": answer is not None and got == expected["name"],
            }
        )
    return rows


def pct(part: int, total: int) -> str:
    return f"{100 * part / total:.0f}%" if total else "—"


def report(rows: list[dict], catalog: list[dict]) -> None:
    total = len(rows)
    ok = sum(1 for row in rows if row["status"] == "ok")
    exact = sum(1 for row in rows if row["exact"])
    missing = sum(1 for row in rows if row["status"] == "missing")
    print(f"Top-1 : {ok}/{total} ({pct(ok, total)})")
    print(f"Exact : {exact}/{total} ({pct(exact, total)})")
    print(f"Sans réponse : {missing}")

    for kind in KINDS:
        subset = [row for row in rows if row["case"]["expected"]["kind"] == kind]
        if subset:
            passed = sum(1 for row in subset if row["status"] == "ok")
            print(f"  {kind:<8} {passed}/{len(subset)}")

    misses = [row for row in rows if row["status"] != "ok"]
    if misses:
        print("\nManqués :")
        for row in misses:
            expected = row["case"]["expected"]["name"]
            got = row["got"] or "—"
            print(f"  {row['case']['id']:<10} attendu {expected:<30} obtenu {got}")

    covered = {
        (row["case"]["expected"]["kind"], row["case"]["expected"]["name"])
        for row in rows
    }
    uncovered = [
        entry for entry in catalog if (entry["kind"], entry["name"]) not in covered
    ]
    if uncovered:
        print("\nEntrées sans cas :")
        for entry in uncovered:
            print(f"  {entry['kind']}/{entry['name']}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=str(CASES))
    parser.add_argument("--prompts", action="store_true", help="un prompt par cas")
    parser.add_argument("--batch", action="store_true", help="un prompt pour tous les cas")
    parser.add_argument("--case", help="limite --prompts à un id")
    parser.add_argument("--answers", help="fichier JSON ou dossier de réponses")
    parser.add_argument("--check", action="store_true", help="valide le jeu de cas")
    args = parser.parse_args(argv)

    cases = load_cases(Path(args.cases))
    catalog = load_catalog()
    problems = validate(cases, catalog)

    if args.check:
        for problem in problems:
            print(f"[cas] {problem}")
        print(
            f"{len(cases)} cas, {len(catalog)} entrées, "
            f"{len(problems)} problème(s)"
        )
        return 1 if problems else 0

    if problems:
        for problem in problems:
            print(f"[cas] {problem}")
        return 1

    if args.prompts:
        selected = [case for case in cases if not args.case or case["id"] == args.case]
        for case in selected:
            print(f"---- {case['id']} ----")
            print(case_prompt(case, catalog))
        return 0

    if args.batch:
        print(batch_prompt(cases, catalog))
        return 0

    if args.answers:
        report(score(cases, load_answers(args.answers)), catalog)
        return 0

    parser.error("choisir --check, --prompts, --batch ou --answers")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
