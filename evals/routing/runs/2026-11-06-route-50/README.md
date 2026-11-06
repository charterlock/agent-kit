# Run de routage — 2026-11-06, cas `route-50`

Mesure ciblée du cas ajouté avec la commande `/start` : l'entrée d'onboarding est-elle choisie pour la question qu'elle possède, alors que `/discover`, `/backlog`, `/refine-us` et `/survey` restent plausibles ?

## Conditions

| | |
|---|---|
| Modèle testé | `opencode/deepseek-v4.1-flash-free` (variante gratuite d'OpenCode) |
| Jeu de cas | `route-50` seul, extrait de `evals/routing/cases.json` |
| Prompt | un prompt par cas (`--prompts --case route-50`), catalogue complet, réponse attendue invisible |
| Contexte | répertoire vide hors du dépôt, `--pure`, aucun skill, agent, commande ni `AGENTS.md` du kit chargé |
| Date | 2026-11-06 |

Deux différences avec les runs précédents, à ne pas effacer :

- Le modèle n'est **pas** `opencode-go/deepseek-v4.1-flash`, celui des runs `v3-48` et `route-49` : c'est la variante gratuite, seul identifiant disponible ici. Rien ne dit qu'elle se comporte comme le modèle de l'abonnement Go.
- Le modèle n'a exécuté aucun outil : la sortie brute ne contient que la réponse. Le run `route-49`, lui, avait lancé un `execute` avant de répondre.

Un seul appel, sans erreur upstream. La sortie brute est dans `raw.txt`.

## Résultat

```
Top-1 : 1/1 (100%)
Exact : 1/1 (100%)
Sans réponse : 0
  command  1/1
```

Réponse :

```json
{
  "choice": "start",
  "kind": "command",
  "why": "Cette commande ouvre un cycle à partir d'une idée, d'un outcome et de notes clients, choisit entre les trois parcours (découverte, stories, code existant) et rend un plan d'une page avec le premier pas."
}
```

Le modèle choisit la commande qui **choisit le parcours**, pas l'une des commandes qu'elle pourrait recommander. Sa justification recopie les trois branches de la description de `/start` — c'est exactement le signal qui doit la distinguer de `/discover` (un artefact), `/refine-us` (une US) et `/survey` (un code).

## Ce que ce run prouve

- La description de `/start` est discriminante face au catalogue complet : ni `/discover`, ni `/backlog`, ni `/refine-us`, ni `/survey` ne sont choisis pour une question qui demande d'abord *par où commencer*.
- L'entrée ajoutée au catalogue est routable dès sa première exposition.
- Le cas `route-50` n'est pas ambigu au point de tomber sur une entrée voisine.

## Ce que ce run ne prouve pas

- Que les 50 cas passent ensemble : seul `route-50` a été reposé.
- Que `opencode-go/deepseek-v4.1-flash` donne le même résultat : il n'a pas été testé ici.
- Que `/start` tient ses règles une fois chargée — un plan d'une page, un seul parcours, aucune décision produit. C'est l'adhérence, non mesurée ici.
- Que le plan rendu sur une vraie situation est utile : aucun parcours réel n'a été déroulé.

## Reproduire

```bash
python3 evals/routing/score_routing.py \
  --cases evals/routing/runs/2026-11-06-route-50/cases.json \
  --prompts --case route-50
# donner le prompt au modèle, écrire answers.json
python3 evals/routing/score_routing.py \
  --cases evals/routing/runs/2026-11-06-route-50/cases.json \
  --answers evals/routing/runs/2026-11-06-route-50/answers.json
```

Le score affiche les 44 autres entrées comme « sans cas » : c'est attendu, le jeu de ce run ne contient que `route-50`.
