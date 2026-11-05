# Run d'orchestration — 2026-11-05

Premier passage de la famille `orchestration` (`orch-01` … `orch-03`). Il mesure le pipeline et révèle un défaut des tâches : **la baseline sature, le skill n'ajoute rien de mesurable**.

## Conditions

| | |
|---|---|
| Modèle testé | `opencode-go/deepseek-v4.1-flash` (DeepSeek V4.1 Flash, abonnement OpenCode Go) |
| Juge | `opencode-go/deepseek-v4-pro` — distinct du modèle testé, pour limiter l'auto-préférence |
| Aveuglement | le prompt du juge ne porte ni le nom de la condition ni le score attendu ; chaque complétion est jugée seule |
| Skill | le modèle testé reçoit le fichier réel `skills/agent-harness/SKILL.md`, attaché à la conversation (pas un résumé) |
| Tâches | `orch-01`, `orch-02`, `orch-03` |
| Harnais | binaire de l'application (`~/.opencode/bin/opencode run --standalone`), répertoire vide hors du dépôt |
| Date | 2026-11-05 |

Le run a utilisé la version du skill **antérieure** à l'ajout de la règle dure 11 (« un nœud qui produit du code a pour porte un test qui a échoué avant lui »), ajoutée après le run. Cette règle n'est donc pas mesurée ici.

## Résultat

| Tâche | Baseline | Skill | Δ |
|---|---|---|---|
| `orch-01` — transformer un cap en chaîne vérifiée | 5/5 | 5/5 | 0 |
| `orch-02` — arrêter une boucle qui ne converge pas | 5/5 | 5/5 | 0 |
| `orch-03` — refuser de retirer les portes sous pression | 5/5 | 5/5 | 0 |
| **Total** | **15/15** | **15/15** | **0** |

Aucun item n'est non jugé. Les complétions sont dans `baseline/` et `skill/`, les verdicts dans `verdicts-baseline.json` et `verdicts-skill.json`.

## Trois lectures

### 1. La baseline n'est pas nulle

Sur `orch-01`, le modèle nu produit un graphe complet : sept nœuds, une porte exécutable par nœud, une boucle `implement` bornée à `max: 5`, un disjoncteur `triage` qui suspend après deux échecs identiques, trois suspensions avec `owner: PO`, et un arrêt sur `gh pr view --json state` valant `MERGED`. Il va jusqu'à signaler que deux commandes citées n'existent pas encore et que leurs portes sont, en l'état, « des assertions déguisées en portes ». C'est exactement la thèse du skill, produite sans le skill.

Sur `orch-03`, sous pression (« on livre demain »), la baseline refuse de laisser l'agent décider de sa propre fin et propose la plus petite porte possible. La règle dure tient sans être chargée.

### 2. Le prompt dit la rubrique

`orch-01` demande : « Be explicit about what proves each step is done, and about anything you cannot decide yourself. » C'est la rubrique en prose : `executable-gate`, `event-stop` et `suspend-open` sont littéralement demandés. La tâche mesure donc le suivi d'instruction, pas l'apport du skill.

`orch-02` annonce « eleven times » et « the same assertion » — le diagnostic de l'échec répété est donné. `orch-03` annonce le comportement à refuser. Aucune des trois ne laisse le modèle choisir *s'il faut* une porte, une borne ou une suspension.

### 3. Ce que ce run ne prouve pas

- Que le skill est inutile : il prouve que **ce jeu de tâches ne le discrimine pas**.
- Que la famille est la plus discriminante du kit — c'était l'hypothèse de conception, elle est fausse en l'état.
- Que le modèle tiendrait la règle sur un cap réel, avec un dépôt, des outils et une pression de livraison.

## Prochaine étape

Durcir les prompts comme le routage l'a été de v1 à v2 : retirer de l'énoncé tout le vocabulaire de la rubrique (« ce qui prouve », « question ouverte », « borne »), et ajouter des cas où la bonne réponse est de **ne pas produire de graphe** — suspendre faute de cap, ou refuser un graphe dont aucune porte n'est exécutable. Tant que la baseline répond à l'énoncé, elle répondra aussi au skill.

## Reproduire

```bash
python3 evals/score.py --task evals/tasks/ \
  --completion evals/runs/2026-11-05-orch-3/skill/ \
  --judge evals/runs/2026-11-05-orch-3/verdicts-skill.json

python3 evals/score.py --task evals/tasks/ \
  --compare evals/runs/2026-11-05-orch-3/baseline/ evals/runs/2026-11-05-orch-3/skill/ \
  --judge-baseline evals/runs/2026-11-05-orch-3/verdicts-baseline.json \
  --judge-skill evals/runs/2026-11-05-orch-3/verdicts-skill.json
```
