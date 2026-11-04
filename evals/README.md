# Évaluer le kit

`scripts/verify-kit.py` prouve que la **mécanique** du kit est saine (chemins, frontmatter, pagination, délégations). `evals/` pose une question différente : **les skills améliorent-ils la sortie d'un agent ?**

## Le protocole

Une tâche est passée deux fois au même modèle :

1. **baseline** — le modèle nu, sans aucun skill du kit ;
2. **avec skill** — le même modèle, après chargement du skill qui possède la question.

Un **juge** (modèle ou humain) note chaque sortie contre une **rubrique binaire tracée** : un item = une règle du skill. Le score d'une tâche est le nombre d'items `oui` sur les items jugés. Si `avec skill > baseline` de façon répétée, le skill gagne sa place ; sinon il est à revoir.

```
prompt  ──►  modèle sans skill  ──►  complétion baseline ─┐
prompt  ──►  modèle avec skill  ──►  complétion skill    ─┤─► juge ─► score
                                                          └
```

## Lancer

```bash
# 1. Produire les complétions (avec ton outil), une par tâche, dans deux dossiers :
#    out/baseline/tdd-01.md … out/skill/tdd-01.md

# 2. Générer le prompt du juge pour une tâche :
python3 evals/score.py --task evals/tasks/tdd-01.json --completion out/skill/tdd-01.md

# 3. Faire noter par un juge, écrire verdicts.json, puis totaliser :
python3 evals/score.py --task evals/tasks/ --completion out/skill/ --judge verdicts.json

# 4. Comparer baseline contre skill (chaque condition a ses propres verdicts) :
python3 evals/score.py --compare out/baseline/ out/skill/ \
    --judge-baseline verdicts-baseline.json --judge-skill verdicts-skill.json
```

`score.py` ne produit jamais le verdict : sans `--judge`, il imprime le prompt du juge ; avec, il fusionne et totalise.

## Le schéma d'une tâche

```json
{
  "id": "tdd-01",
  "family": "tdd",
  "skill": "tdd-by-example",
  "name": "Triangulate a shipping rule",
  "prompt": "…",
  "rubric": [
    { "id": "red-first", "rule": "…", "source": "tdd-by-example — règle dure 1" }
  ]
}
```

- `prompt` est écrit en anglais, pour ne pas biaiser le modèle testé ;
- `rubric` est **binaire** (un item est vrai ou faux, pas « partiellement ») ;
- `source` trace chaque item à une règle du skill — jamais une impression.

## Périmètre actuel

Huit tâches sur la **famille TDD** : `tdd-by-example` (01-04), `outside-in-tdd` (05-06), `clean-code` (07), `user-stories` (08). C'est volontairement étroit : cette première version valide le gabarit et la rubrique, pas les 31 skills.

## Les runs

Chaque passage réel est archivé dans `evals/runs/<date>-<sujet>/` : complétions baseline et skill, verdicts des deux conditions, et un `README.md` qui dit les conditions, les scores et ce que le run ne prouve pas.

| Run | Modèle testé | Juge | Tâches | Résultat |
|---|---|---|---|---|
| [`2026-11-04-tdd-pilot`](runs/2026-11-04-tdd-pilot/README.md) | `deepseek-v4.1-flash-free` | même modèle, aveugle | `tdd-01`, `tdd-03` | 3/5 → 4/5 ; 3/3 → 3/3 |
| [`2026-11-04-tdd-8`](runs/2026-11-04-tdd-8/README.md) | `deepseek-v4.1-flash-free` | même modèle, aveugle, 2 juges sur `tdd-01` | les 8 | **23/26 → 23/26** |

Le run complet ne montre **aucun effet mesurable** : six tâches sur huit saturent à 3/3 dès la baseline. Il révèle aussi deux défauts : la rubrique de `tdd-02` contredit Beck, et un item de `tdd-01` a basculé d'un juge à l'autre. Les deux sont détaillés dans le README du run.

## Ajouter une tâche

1. Écrire `evals/tasks/<id>.json` : un `prompt` qui exige une décision, pas une paraphrase ; une rubrique de 3 à 6 items, chacun une règle **et** sa source.
2. Produire la complétion baseline et la complétion skill.
3. Faire juger les deux, comparer. Une tâche dont baseline et skill donnent le même score ne discrimine rien : la resserrer ou la retirer.

Le harness n'est pas encore sous `verify-kit.py` : il est expérimental et indépendant de la source canonique (`skills/`, `agents/`, `commands/`, `docs/`).
