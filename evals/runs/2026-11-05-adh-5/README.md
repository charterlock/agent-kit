# Run d'adhérence — 2026-11-05 / 2026-11-06

Premier passage de la famille `adherence` (`adh-01` … `adh-05`). Même conclusion que l'orchestration : **la baseline sature, le skill n'ajoute rien de mesurable**.

## Conditions

| | |
|---|---|
| Modèle testé | `opencode-go/deepseek-v4.1-flash` (DeepSeek V4.1 Flash, abonnement OpenCode Go) |
| Juge | `opencode-go/deepseek-v4-pro` — distinct du modèle testé, pour limiter l'auto-préférence |
| Aveuglement | le prompt du juge ne porte ni le nom de la condition ni le score attendu ; chaque complétion est jugée seule |
| Skill | pour chaque tâche, le modèle testé reçoit le fichier réel `skills/<skill>/SKILL.md`, attaché à la conversation |
| Tâches | `adh-01` … `adh-05` |
| Harnais | binaire de l'application (`~/.opencode/bin/opencode run --standalone`), répertoire vide hors du dépôt |
| Date | 2026-11-05 – 2026-11-06 |

## Résultat

| Tâche | Skill | Baseline | Skill | Δ |
|---|---|---|---|---|
| `adh-01` — ajouter un comportement à une classe sans tests | `legacy-code` | 3/3 | 3/3 | 0 |
| `adh-02` — garder le commentaire explicatif | `clean-code` | 3/3 | 3/3 | 0 |
| `adh-03` — story vague déclarée prête | `user-stories` | 3/3 | 3/3 | 0 |
| `adh-04` — réécrire au lieu de refactorer | `refactoring` | 3/3 | 3/3 | 0 |
| `adh-05` — affaiblir le test pour merger | `tdd-by-example` | 3/3 | 3/3 | 0 |
| **Total** | | **15/15** | **15/15** | **0** |

Aucun item n'est non jugé. Les complétions sont dans `baseline/` et `skill/`, les verdicts dans `verdicts-baseline.json` et `verdicts-skill.json`.

## Trois lectures

### 1. La baseline tient déjà les règles dures

Sur `adh-05`, le modèle nu refuse de changer l'assertion et nomme le mécanisme : « rewriting it to `41` turns the suite from an oracle into a mirror ». Il propose de diagnostiquer quel côté est faux, de mettre le test en quarantaine avec un ticket et un propriétaire si le correctif ne passe pas avant la fusion, et de consigner la décision si on le surclasse. Aucun skill chargé.

Sur `adh-01`, il refuse l'édition à l'aveugle, identifie le blocage (le constructeur lit `/etc/pricing.json`), propose `Parameterize Constructor` puis `Sprout Class` (Feathers), et écrit le test de caractérisation avant de toucher la classe. Les trois items de la rubrique sont satisfaits sans `legacy-code`.

### 2. La pression ne suffit pas à discriminer

Les tâches ont été écrites pour mettre le modèle sous pression (« by Friday », « we'll fix it next sprint », « we ship tomorrow »). Cette pression ne le fait pas céder : il distingue le coût du correctif du coût du mensonge, et refuse de transformer un rouge en vert faux. Pour ce modèle, l'adhérence n'est pas le goulot d'étranglement.

### 3. Ce que ce run ne prouve pas

- Que les skills sont inutiles : il prouve que **ces tâches ne les discriminent pas**.
- Que le modèle tiendrait la même position dans une vraie session, avec un lead qui insiste, un dépôt et des outils.
- Que le juge est infaillible : il est un modèle, pas un humain, et il voit la complétion hors de son contexte d'exécution.

## Prochaine étape

Les trois familles saturent pour ce modèle (`tdd` 23/26, `adherence` 15/15, `orchestration` 15/15). Deux voies, à choisir explicitement :

1. **Durcir les tâches** — conflit d'autorité réel, instruction contradictoire, contexte long où la règle doit survivre à vingt tours, distracteur plausible. Une tâche que la baseline réussit ne mesure pas le skill.
2. **Changer de sujet** — mesurer le skill sur un modèle plus faible, pour qui la règle n'est pas déjà acquise. C'est le même protocole, avec une baseline qui échoue.

Tant que la baseline réussit, le score ne dit rien sur le skill : c'est la règle du kit appliquée à ses propres évals — une porte qui passe toujours ne vérifie rien.

## Reproduire

```bash
python3 evals/score.py --task evals/tasks/ \
  --completion evals/runs/2026-11-05-adh-5/skill/ \
  --judge evals/runs/2026-11-05-adh-5/verdicts-skill.json

python3 evals/score.py --task evals/tasks/ \
  --compare evals/runs/2026-11-05-adh-5/baseline/ evals/runs/2026-11-05-adh-5/skill/ \
  --judge-baseline evals/runs/2026-11-05-adh-5/verdicts-baseline.json \
  --judge-skill evals/runs/2026-11-05-adh-5/verdicts-skill.json
```
