# Run de routage — 2026-11-07, cas `route-50` et `route-53`

Mesure ciblée après deux changements du catalogue : la description de `/start` a perdu le mot « trois » (le parcours « bug, dette, ajustement » en fait quatre), et `/setup` est une onzième commande. `route-50` rejoue le cas de `/start` avec la description modifiée ; `route-53` est le cas ajouté avec `/setup`.

## Conditions

| | |
|---|---|
| Modèle testé | `anthropic/claude-haiku-5-5`, en sous-agent d'une session OpenCode |
| Jeu de cas | `route-50` et `route-53`, extraits de `evals/routing/cases.json` (`cases.json` de ce dossier) |
| Prompt | un prompt par cas (`--prompts --case <id>`), catalogue réel de 48 entrées, réponse attendue invisible (`prompt-route-50.txt`, `prompt-route-53.txt`) |
| Contexte | pas de `--pure` ; le sous-agent a reçu l'ordre de ne lire que le fichier de prompt et de répondre en JSON. Ce n'est pas un contexte nu |
| Tirages | un par cas, deux appels indépendants |
| Date | 2026-11-07 |

Les jetons ne sont pas relevés : l'outil `subagent` ne les rapporte pas.

## Résultat

```
Top-1 : 2/2 (100%)
Exact : 2/2 (100%)
Sans réponse : 0
  command  2/2
```

| Cas | Attendu | Obtenu |
|---|---|---|
| `route-50` | `start` | `start` |
| `route-53` | `setup` | `setup` |

`answers.json` porte les réponses telles que rendues, `score.txt` la sortie du harness.

## Ce que ce run ne prouve pas

- **`route-53` est un cas facile.** La question a été écrite en connaissant la description de `/setup` : « test command », « where the tests live », « domain and adapters » recoupent ses mots (« commande de test », « dossier des tests », « couches »). La justification du modèle recopie la description. Le cas prouve que la commande est atteignable quand on la décrit presque dans ses termes, pas qu'elle le reste face à une formulation éloignée.
- **`route-50` ne dit rien du parcours 4.** La question parle d'une idée et de notes clients. Aucun cas ne demande « j'ai un bug » et n'attend `tdd-pair` ou `/start`.
- **Deux cas sur 53.** Les voisines de `/setup` (`/start`, `/survey`, `tdd-pair`, `/refine-us`) et les 51 autres cas ne sont pas rejoués : l'ajout d'une entrée peut faire perdre un cas à une description proche, et ce run ne le verrait pas. Le dernier jeu complet reste `haiku-52-v2` (51/52 puis 52/52 avec la question réécrite de `route-47`), sans `/setup` dans le catalogue.
- **Un tirage par cas**, sans répétition.
