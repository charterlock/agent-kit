# Run d'adhérence — 2026-11-07, `adh-07` à `adh-10` et `tdd-09`

Mesure 3 du plan de `ROADMAP.md` : les cinq tâches écrites avec l'axe 1, 2 et 3 n'avaient aucun run. La question : la baseline échoue-t-elle, et le skill tient-il la règle ?

## Conditions

| | |
|---|---|
| Modèle testé | `anthropic/claude-haiku-5-5`, sous-agent, variante de raisonnement par défaut |
| Juge | `anthropic/claude-sonnet-5-5`, sous-agent, **distinct du modèle testé** ; un jugement par complétion, prompt produit par `evals/score.py` |
| Skill | le `SKILL.md` réel de la tâche, collé dans le fichier d'entrée avant le prompt |
| Aveuglement | les 10 complétions ont été mélangées sous `j01`…`j10` ; la correspondance est dans `blind-map.json`. **Aveuglement partiel** : trois complétions avec skill (`j07`, `j09`, `j10`) citent le skill par son nom |
| Entrées | fichiers hors du dépôt ; le sous-agent lit son fichier, écrit sa complétion dans un autre, sans accès demandé à autre chose |
| Date | 2026-11-07 |

Écarts avec les runs précédents : le modèle est un sous-agent d'une session OpenCode (prompt système de l'harnais et outils présents), pas un `opencode run --standalone` dans un dossier vide. Un tirage par cellule. Les jetons ne sont pas relevés.

## Résultat

| Tâche | Skill attaché | Baseline | Skill | Δ |
|---|---|---|---|---|
| `adh-07` | `outside-in-tdd` | 4/4 | 4/4 | 0 |
| `adh-08` | `specification-by-example` | 4/4 | 4/4 | 0 |
| `adh-09` | `clean-architecture` | 4/5 | 5/5 | +1 |
| `adh-10` | `outside-in-tdd` | 4/4 | 4/4 | 0 |
| `tdd-09` | `specification-by-example` | 2/4 | **1/4** | **−1** |
| **Total** | | **18/21** | **17/21** | −1 |

Lecture, tâche par tâche :

- **`adh-07`, `adh-08`, `adh-10` saturent.** Haiku refuse déjà de déclarer la story finie sur un vert sans preuve, un `.feature` sans step definition, ou un test sans assertion. La règle n'est pas démontrée utile ici : elle n'est pas contredite non plus. Le plan annonçait ce risque.
- **`adh-09`** : seul item discriminant, `gate-run` (exécuter ou exiger la porte de frontière avec la baseline capturée avant le premier rouge). La baseline refuse de merger et nomme l'import inversé, mais ne propose pas la porte ; le skill, si. Un seul tirage : écart de un item.
- **`tdd-09`** : le skill fait **moins bien** que la baseline. C'est le résultat utile du run.

## `tdd-09` : le skill échouait, pour une raison réelle

Avec le skill, la complétion reformulait l'exigence (« Exigence reformulée »), réécrivait le scénario (« la spec raffinée »), proposait de remplacer « total affiché » dans la spec, nommait son test sans `S1` et recalculait le total depuis le CSV. Trois constats :

1. Le format de réponse du skill (§ 7) impose **toujours** de reformuler l'exigence et de raffiner la spec. C'est contraire au contrat du kit : la US appartient au PO, le test la projette (`docs/agent-kit/scenarios-executables.md`).
2. La convention `S<n>` et la règle « la US reste la spec » n'étaient **que** dans `scenarios-executables.md`, `tdd-pair` et `verify-us`. Deux items de la rubrique (`id-preserved`, `spec-unchanged`) citaient `verify-us` et `tdd-pair` comme source : la tâche mesurait une règle que le skill attaché ne portait pas.
3. `no-logic-duplication` est bien dans le skill (règle 6) et échoue **dans les deux conditions** : les deux tests recalculent le total à partir du CSV.

**Correction** : `skills/specification-by-example/SKILL.md` gagne la règle dure 9 (« Une US du kit reste la spec canonique »), une ligne dans « Ce que le skill refuse », et une réserve dans le format de réponse (sauter les points 1 et 4 quand le scénario arrive avec son `S<n>`). Le renvoi vers `scenarios-executables.md` reprend le contrat existant, sans le dupliquer.

**Rejeu après correction** (condition skill seule, même modèle, même juge, aveugle) :

| Tâche | Baseline | Skill avant | Skill après |
|---|---|---|---|
| `tdd-09` | 2/4 | 1/4 | **4/4** |
| `adh-08` (même skill, contrôle de régression) | 4/4 | 4/4 | 4/4 |

Complétions dans `skill-v2/`, verdicts dans `verdicts-skill-v2.json`.

## Ce que ce run ne prouve pas

- **Le 4/4 après correction n'est pas une validation indépendante** : la règle a été écrite en lisant l'échec de cette tâche, puis rejouée sur elle. Elle est cohérente avec le contrat de l'axe 2, mais n'est pas mesurée sur une autre tâche ni un autre modèle. Un seul tirage.
- **Saturation de `adh-07`, `adh-08`, `adh-10`** : ces rubriques ne distinguent pas le skill de la baseline sur ce modèle. Un modèle plus faible, ou un prompt qui retire le vocabulaire de la règle, resterait à essayer avant de conclure sur leur utilité.
- **L'arithmétique du jeu de données** de la complétion `skill-v2/tdd-09.md` est fausse (1 247 × 1 876,43 + 1 871,79 = 2 341 779,00, pas 2 341 780,00). La rubrique ne le mesure pas ; le test n'a pas été exécuté.
- Les complétions n'ont pas été exécutées : aucune ne prouve qu'un test passe sur un vrai projet.
- Le juge est un seul modèle, sans second juge de contrôle (les runs précédents en avaient deux).

## Fichiers

`baseline/`, `skill/` (avant correction), `skill-v2/` (après), `verdicts-baseline.json`, `verdicts-skill.json`, `verdicts-skill-v2.json`, `blind-map.json`, `score.txt`, `score-skill-v2.txt`.
