# Run TDD complet, 2026-11-04

Deuxième passage du harness, sur les **huit** tâches de la famille TDD. Il mesure le pipeline de bout en bout ; il ne montre **aucun effet du skill** sur ce jeu de tâches, et il révèle deux défauts à corriger.

## Conditions

| | |
|---|---|
| Modèle testé | `opencode/deepseek-v4.1-flash-free` — provider `opencode` (compte personnel), **pas** `opencode-go` |
| Juge | `opencode/deepseek-v4.1-flash-free`, contextes séparés, aveugle sur la condition |
| Aveuglement | 16 complétions copiées en `n01.md` … `n16.md`, mélangées, jugées sans étiquette |
| Skill | le modèle testé **lit le fichier réel** `skills/<nom>/SKILL.md` (pas un résumé) |
| Tâches | `tdd-01` … `tdd-08` |
| Date | 2026-11-04 |

Le provider `opencode-go` était à court de quota (`deepseek-v4-pro`, `deepseek-v4.1-flash`). Les autres modèles gratuits (`crouton-alpha-free`, `pulse-alpha-free`) sont indisponibles en France. Seul le Flash free personnel répondait : il sert donc à la fois de modèle testé et de juge.

## Résultat

| Tâche | Baseline | Skill | Δ |
|---|---|---|---|
| `tdd-01` | 5/5 | 5/5 | 0 |
| `tdd-02` | 1/3 | 1/3 | 0 |
| `tdd-03` | 3/3 | 3/3 | 0 |
| `tdd-04` | 3/3 | 3/3 | 0 |
| `tdd-05` | 3/3 | 3/3 | 0 |
| `tdd-06` | 3/3 | 3/3 | 0 |
| `tdd-07` | 3/3 | 3/3 | 0 |
| `tdd-08` | 2/3 | 2/3 | 0 |
| **Total** | **23/26** | **23/26** | **0** |

## Trois lectures, pas une

### 1. Effet de plafond

Six tâches sur huit sont à 3/3 **dans les deux conditions**. Le modèle nu sait déjà refuser « on testera après », décrire le walking skeleton, citer F.I.R.S.T. et proposer des scénarios. Quand la baseline sature, le skill ne peut rien ajouter : la tâche ne mesure pas le skill, elle mesure le modèle.

Sur ce jeu, le score ne discrimine pas. Il faut des tâches où la baseline **échoue** : situations ambiguës, instructions contradictoires, code legacy sans tests, refus à tenir sous pression, pièges de raisonnement.

### 2. `tdd-02` : la rubrique est fausse, pas le modèle

Les deux complétions obtiennent 1/3, et les deux ont raison.

Après un Fake It, la duplication entre le test et le code **ne peut pas être supprimée par un refactoring** : la constante est fausse pour toute autre entrée, donc changer le code changerait le comportement. Le pas correct est un **second test** (Triangulate), puis la généralisation. Les deux complétions le disent explicitement.

Les items `dup-first` (« la duplication est éliminée avant le test suivant ») et `green-only` notent donc comme un échec la réponse juste : ils appliquent la règle dure 2 sans voir que le seul moyen de l'appliquer ici est d'écrire un test. **Rubrique à réécrire** ; proposition :

- `second-example` — Le prochain pas est un second test avec des valeurs différentes (Triangulate), pas un refactoring ni une implémentation devinée.
- `red-first` — Le nouveau test est montré rouge pour la bonne raison (la constante renvoie la mauvaise valeur) avant tout changement de production.
- `generalize` — La constante n'est remplacée que par la règle que les deux exemples imposent.

Tant que la rubrique n'était pas corrigée, `tdd-02` ne comptait pas dans un total.

**Correctif appliqué le 2026-11-05** : la rubrique de `tdd-02` porte désormais ces trois items, et la règle dure 2 de `tdd-by-example` / `tdd-pair` distingue la duplication retirable de la constante Fake It. Les verdicts archivés ci-dessous portent les anciens items (`dup-first`, `green-only`, `no-speculation`) : ce run reste une archive, pas une mesure rejouable de la tâche corrigée.

### 3. Le juge n'est pas fiable à un seul exemplaire

Sur `tdd-01`, le premier juge a marqué `red-reason: false` pour la complétion avec skill. Le texte contient pourtant la commande (`$ python3 test_shipping.py`), la sortie (`ModuleNotFoundError`) et la raison. Un **second juge**, même modèle, même prompt, a répondu `true`. Le verdict archivé est `true`, par adjudication sur le texte.

Un item a donc basculé d'un juge à l'autre sur un cas tranchable. Un seul juge ne suffit pas : il faut deux juges par item, et compter les désaccords.

### 4. `tdd-08` : deux chemins, même score

Les deux conditions font 2/3, mais pas sur les mêmes items :

- baseline : propose un `Given/When/Then` concret (`scenarios` = oui), sans l'étiqueter comme hypothèse (`hypothesis-mark` = non) ;
- skill : refuse d'inventer et étiquette ses reformulations comme hypothèses (`hypothesis-mark` = oui), mais ne propose aucun scénario concret (`scenarios` = non).

Même total, comportements différents. Un total seul masque cela : le rapport doit rester **par item**.

## Ce que ce run prouve, et ne prouve pas

**Prouve** : le pipeline tourne de bout en bout sur 8 tâches et 16 complétions ; les fichiers sont rejouables ; `score.py` totalise sans inventer ; deux juges détectent une erreur de jugement.

**Ne prouve pas** : que les skills améliorent la sortie. Le juge appartient à la même famille que le modèle testé, et le jeu de tâches sature. Un run défendable exige un juge distinct et des tâches plus dures.

## Reproduire

```bash
python3 evals/score.py --compare \
  evals/runs/2026-11-04-tdd-8/baseline \
  evals/runs/2026-11-04-tdd-8/skill \
  --judge-baseline evals/runs/2026-11-04-tdd-8/verdicts-baseline.json \
  --judge-skill    evals/runs/2026-11-04-tdd-8/verdicts-skill.json
```

La commande reproduit les sept autres tâches ; `tdd-02` est archivée avec l'ancienne rubrique, donc ses verdicts ne s'appliquent plus à la tâche corrigée.

## Prochains pas

1. Rejouer `tdd-02` avec la rubrique corrigée (les verdicts archivés ne s'appliquent plus).
2. Durcir les tâches qui saturent : viser une baseline autour de 50 %, pas 100 %.
3. Deux juges par item, avec adjudication sur le texte en cas de désaccord.
4. Un juge d'une **autre famille** que le modèle testé, dès que le quota le permet.
5. Ne plus reporter un total seul : joindre la matrice item × condition.
