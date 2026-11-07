# Run de routage — 2026-11-07, 53 cas, avec `/setup` (`haiku-53`)

Premier jeu complet après l'ajout de la commande `/setup` (onzième commande, `route-53`) et du retrait du mot « trois » dans la description de `/start`. Il répond à une seule question : l'entrée de plus dans le catalogue a-t-elle fait perdre un cas à une entrée voisine ?

## Conditions

| | |
|---|---|
| Modèle testé | `anthropic/claude-haiku-5-5`, en sous-agent d'une session OpenCode |
| Jeu de cas | les 53 cas de `evals/routing/cases.json` |
| Catalogue | celui du commit `a2ca2e3` (48 entrées) |
| Prompt | un prompt par cas (`--prompts --case <id>`), catalogue complet, réponse attendue invisible |
| Contexte | un sous-agent **par cas**, donc aucune réponse ne voit les précédentes ; pas de `--pure` ; chaque sous-agent a reçu l'ordre de ne lire que son fichier de prompt et de répondre en JSON. Ce n'est pas un contexte nu |
| Tirages | un par cas |
| Date | 2026-11-07 |

Pour régénérer les prompts : extraire le commit `a2ca2e3`, puis `python3 evals/routing/score_routing.py --prompts`. Seuls `choice` et `kind` sont archivés (`answers.json`) ; les justifications et les jetons ne le sont pas, l'outil `subagent` ne rapportant pas ces derniers.

## Résultat

```
Top-1 : 53/53 (100%)
Exact : 52/53 (98%)
Sans réponse : 0
  skill    32/32
  agent    5/5
  command  11/11
  none     5/5
```

Aucun cas manqué. Les 5 cas `none` sont tous rendus `none`, y compris `route-45` (GitHub Actions) où le modèle cite `/setup` pour dire qu'il ne traite pas de CI : `/setup` n'attire pas les questions hors sujet.

Un cas n'est pas exact : `route-37`, attendu `refine-us`, rendu `user-stories`, une alternative déclarée dans `accept` (« get this ticket ready for planning: edge cases, open questions, go/no-go »). Il était exact dans `haiku-52-v2` (Top-1 et Exact à 51/52 : le seul échec était `route-47`). Ni `/start` ni `/setup` ne touchent à la readiness : l'écart peut venir du catalogue ou de la variance d'un tirage, **ce run ne permet pas de trancher**.

## Ce que ce run ne prouve pas

- **Ce n'est pas un résultat indépendant.** Six descriptions ont été corrigées en lisant ces mêmes cas après `haiku-52-v1`, et `route-47` a été réécrit après `v2`. Le 53/53 mesure que les corrections tiennent et que `/setup` n'en défait aucune, pas que le routage généralise à des formulations nouvelles.
- **`route-53` reprend le vocabulaire de la description de `/setup`** (voir [`2026-11-07-route-50-53`](../2026-11-07-route-50-53/README.md)) : un cas facile.
- **Aucun cas ne couvre le parcours « bug » de `/start`.** Une question « j'ai un bug » n'est pas dans le jeu.
- **Un seul tirage par cas.** Un score de 100 % sur un tirage ne borne pas la variance ; `route-37` en est peut-être l'illustration.
- **Même modèle que `haiku-52-v2`, pas que les runs `opencode-go` ou `opencode` gratuit.** Le résultat ne se transfère pas à un autre modèle.
