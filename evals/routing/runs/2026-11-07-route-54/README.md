# Run de routage — 2026-11-07, cas `route-54` (parcours « bug »)

Mesure du cas ajouté pour le quatrième parcours de `/start` (bug, dette ou ajustement sans décision métier, qui passe par `tdd-pair`). Le jeu de routage n'avait aucune question de ce type : `haiku-53` ne pouvait pas le voir.

## Conditions

| | |
|---|---|
| Modèle testé | `anthropic/claude-haiku-5-5`, en sous-agent d'une session OpenCode |
| Jeu de cas | `route-54` seul (`cases.json` de ce dossier) |
| Catalogue | celui du commit `ae452db` (48 entrées) |
| Prompt | un prompt (`--prompts --case route-54`), catalogue complet, réponse attendue invisible |
| Contexte | un sous-agent par tirage, trois tirages indépendants ; pas de `--pure` ; ordre de ne lire que le fichier de prompt. Ce n'est pas un contexte nu |
| Date | 2026-11-07 |

L'attendu (`tdd-pair`, aucune alternative dans `accept`) a été fixé **avant** le premier tirage.

## Résultat

```
tirage 1 : Top-1 1/1   Exact 1/1   (tdd-pair)
tirage 2 : Top-1 1/1   Exact 1/1   (tdd-pair)
tirage 3 : Top-1 1/1   Exact 1/1   (tdd-pair)
```

`answers-1.json` à `answers-3.json` portent les réponses (`choice`, `kind` seuls), `score.txt` la sortie du harness.

## Ce que ce run ne prouve pas

- **Il ne mesure pas le parcours 4 de `/start`.** Les trois justifications citent « corriger une barre rouge » ou « red-green-refactor », formules déjà présentes dans la description de `tdd-pair` (« fixing a red bar »). Le cas passe parce que cette description couvre déjà le bug, pas à cause de la ligne ajoutée à `/start`. Il garde une régression de routage vers `tdd-pair` ; il ne dit pas que `/start` traite bien une situation « bug » quand on le lance.
- **La question reprend des mots de la description de `tdd-pair`** (« proves it stays fixed », « fixed ») : un cas moins éloigné que souhaité.
- **Trois tirages d'un modèle, un seul modèle.** Pas de transfert à un autre.
- **Aucune alternative plausible n'a été choisie** (`/start`, `tdd-by-example`) : le cas n'est donc pas discriminant contre elles dans ce run, il le serait si elles apparaissaient.
