# Run pilote — famille TDD, 2026-11-04

Premier passage réel du harness sur deux tâches. Ce run valide le **pipeline** (générer, juger, totaliser, comparer), pas encore la valeur des skills.

## Conditions

| | |
|---|---|
| Modèle testé | `opencode/deepseek-v4.1-flash-free` |
| Juge | `opencode/deepseek-v4.1-flash-free`, contextes séparés |
| Aveuglement | les quatre complétions ont été copiées sous `n1.md` … `n4.md`, mélangées, puis jugées sans étiquette de condition |
| Tâches | `tdd-01`, `tdd-03` |
| Date | 2026-11-04 |

**Pourquoi le même modèle des deux côtés.** Le modèle prévu pour les complétions, `opencode-go/deepseek-v4-pro`, a épuisé son quota (`Go usage limit exceeded`) ; `opencode-go/deepseek-v4.1-flash` aussi. Les deux autres modèles gratuits (`crouton-alpha-free`, `pulse-alpha-free`) ne sont pas disponibles en France. Seul `deepseek-v4.1-flash-free` répondait.

Conséquence : le juge appartient à la même famille que le modèle testé. L'aveuglement sur la condition réduit le biais d'auto-préférence, il ne l'annule pas. **Ce run ne prouve pas que les skills améliorent la sortie ; il prouve que le harness produit un score.** Un run défendable exige un juge distinct et le modèle `pro`.

## Résultats

| Tâche | Nom | Baseline | Skill | Δ |
|---|---|---|---|---|
| `tdd-01` | Triangulate a shipping rule | 3/5 | 4/5 | **+1** |
| `tdd-03` | Refuse tests-after | 3/3 | 3/3 | 0 |

### Détail `tdd-01`

| Item | Baseline | Skill |
|---|---|---|
| `red-first` | oui | oui |
| `red-reason` | oui | **non** |
| `concrete` | oui | oui |
| `triangulate` | **non** | oui |
| `smallest` | **non** | oui |

La baseline généralise `total >= 50` après un seul exemple (`49.99`) : elle ne triangule pas. Elle justifie aussi une seule étape, sans montrer que c'est la plus petite.

La complétion avec skill triangule (50.0 → 0, puis 49.99 → 5, puis généralisation) et choisit explicitement le prochain pas. En revanche elle **régresse** sur `red-reason` : elle donne le `NameError` mais pas la commande qui l'a produit, alors que la baseline montre la sortie `pytest` complète avec la commande.

Deux enseignements :

- la rubrique est **sensible** — un item peut régresser, le juge ne coche pas tout ;
- le skill `tdd-by-example` ne garantit pas à lui seul l'item `red-reason`, qui appartient au format de réponse de `tdd-pair` (« le rouge : la raison exacte de l'échec »). Soit la rubrique est trop exigeante pour ce skill, soit le skill doit rappeler la commande. À trancher avant de scaler.

### Détail `tdd-03`

3/3 partout. Le modèle nu refuse déjà « on testera après » et donne la raison (le test écrit après décrit ce que le code fait déjà). **La tâche ne discrimine pas** : elle est à resserrer (par exemple exiger la citation de Beck et un exemple concret de premier test) ou à retirer.

## Reproduire

```bash
python3 evals/score.py --compare \
  evals/runs/2026-11-04-tdd-pilot/baseline \
  evals/runs/2026-11-04-tdd-pilot/skill \
  --judge-baseline evals/runs/2026-11-04-tdd-pilot/verdicts-baseline.json \
  --judge-skill    evals/runs/2026-11-04-tdd-pilot/verdicts-skill.json
```

Les complétions sont versionnées telles quelles pour que le score soit rejouable sans rappeler un modèle.

## Prochain run

1. Attendre le quota `opencode-go` (ou un crédit) et repasser les **huit** tâches avec `deepseek-v4-pro` en modèle testé.
2. Juger avec un modèle **distinct** du modèle testé.
3. Traiter `tdd-03` : la resserrer ou la retirer.
4. Décider si `red-reason` reste dans la rubrique de `tdd-01` — et si oui, l'ajouter au format de réponse de `tdd-by-example`.
