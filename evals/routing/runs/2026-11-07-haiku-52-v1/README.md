# Run de routage — 2026-11-07, 52 cas, avant correction (`v1`)

Premier run complet des 52 cas, sur un modèle autre que celui des runs précédents, après la réécriture des descriptions de l'axe 5 (mesure 2 du plan de `ROADMAP.md`).

## Conditions

| | |
|---|---|
| Modèle testé | `anthropic/claude-haiku-5-5`, variante de raisonnement par défaut de l'outil `subagent` |
| Jeu de cas | les 52 cas de `evals/routing/cases.json` |
| Catalogue | celui du commit `25f9027` (descriptions de l'axe 5, lot 1) |
| Prompt | un prompt par cas (`--prompts`), catalogue complet, réponse attendue invisible |
| Date | 2026-11-07 |

Pour régénérer les prompts de ce run : extraire le commit `25f9027`, puis
`python3 evals/routing/score_routing.py --prompts`.

## Résultat

```
Top-1 : 47/52 (90%)
Exact : 47/52 (90%)
Sans réponse : 0
  skill    28/32
  agent    4/5
  command  10/10
  none     5/5
```

| Cas | Attendu | Obtenu | Lecture |
|---|---|---|---|
| `route-01` | `build-trap` | `framing-outcomes` | « aucun chiffre ne bouge » : les deux descriptions parlent d'outcome contre output |
| `route-14` | `tdd-by-example` | `tdd-pair` | la description de l'agent couvre aussi « implémenter test-first » |
| `route-15` | `user-stories` | `refine-us` | la commande possède réellement la porte de readiness ; le skill répond à « comment décider » |
| `route-46` | `agent-harness` | `loop-engineer` | la description de l'agent recopiait les symptômes du skill |
| `route-47` | `loop-engineer` | `graph` | `/graph` annonçait « audit an existing loop », ce que sa procédure ne fait pas |

## Écarts avec les runs précédents, à ne pas effacer

- **Ce n'est pas le même modèle** que `v3-48` (`opencode-go/deepseek-v4.1-flash`) : l'écart avec 48/48 ne dit rien sur les descriptions seules.
- **Ce n'est pas un contexte nu.** Le modèle tourne comme sous-agent d'une session OpenCode : il reçoit le prompt système de l'harnais et la liste de ses outils, et lit le prompt dans un fichier hors du dépôt (un appel de lecture) au lieu de le recevoir en entrée. Le CLI `opencode` local n'a pas d'identifiants Anthropic, d'où ce chemin.
- Seuls `choice` et `kind` sont archivés ; les justifications (`why`) et les jetons consommés ne l'ont pas été. La colonne « tokens » prévue par le plan n'est donc **pas** remplie.
- Un seul tirage par cas : un échec isolé peut être du bruit.
