# Run de routage — 2026-11-07, 52 cas, après correction (`v2`)

Rejeu des 52 cas avec le même modèle, après correction de six descriptions à partir des cinq échecs de [`v1`](../2026-11-07-haiku-52-v1/README.md).

## Conditions

Identiques à `v1` : `anthropic/claude-haiku-5-5` en sous-agent, un prompt par cas, un tirage. Seul le catalogue change.

Pour régénérer les prompts : `python3 evals/routing/score_routing.py --prompts` sur l'arbre qui porte les six descriptions ci-dessous.

## Ce qui a changé

| Entrée | Correction |
|---|---|
| `build-trap` | ajoute « Quand on livre sans qu'aucun chiffre ne bouge » |
| `tdd-by-example` | ajoute « le premier pas test-first » |
| `user-stories` | « décide si elle peut entrer dans un sprint » |
| `agent-harness` | symptôme : « un agent s'arrête de lui-même ou on ne sait pas si une étape a réussi » |
| `loop-engineer` | retire les symptômes du skill ; garde session de travail, audit, diagnostic d'une boucle |
| `/graph` | retire « audit an existing loop » (la commande ne le fait pas) ; devient « one-shot » |

Aucun cas n'a été modifié.

## Résultat

```
Top-1 : 51/52 (98%)
Exact : 51/52 (98%)
Sans réponse : 0
  skill    32/32
  agent    4/5
  command  10/10
  none     5/5

Manqué : route-47  attendu loop-engineer  obtenu graph
```

Les quatre cas `route-01`, `route-14`, `route-15`, `route-46` sont corrigés. Les 47 autres réponses sont identiques à `v1` : aucune régression.

## Ce que ce run ne prouve pas

- **Ce n'est pas une validation indépendante.** Les descriptions ont été corrigées en lisant les échecs de ces mêmes cas, puis rejouées sur eux. Une justification de `route-01` recopie la nouvelle formulation de `build-trap` (« livrer sans qu'aucun chiffre ne bouge »). Un jeu de cas neuf, écrit sans voir les descriptions, reste à produire.
- **`route-47` restait manqué, et ce n'était pas un défaut de description corrigible.** `route-47` et `route-48` demandaient la même chose (un cap devenu graphe) ; seule la forme change : conversation avec l'agent ou passe unique avec la commande. La question a donc été **réécrite après ce run** en audit d'une chaîne existante, sur plusieurs tours (ce que fait `loop-engineer` et que `/graph` ne fait pas) ; `expected` n'a pas changé et `accept` n'a pas été élargi. Rejeu de ce seul cas : `loop-engineer`, réussi (`answers-route-47-rewritten.json`). Le **51/52 ci-dessus porte sur l'ancienne formulation** ; avec la nouvelle, le jeu donne 52/52, mais ce dernier cas n'a été tiré qu'une fois et sa justification recopie la description (« session de travail », « auditer »).
- Les écarts de contexte de `v1` valent aussi ici : sous-agent, pas de `--pure`, un tirage, pas de jetons relevés. Une seconde lecture du fichier par le modèle a été observée sur `route-24` (écart mineur au protocole, même réponse).
