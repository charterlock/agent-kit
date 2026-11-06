# Run de routage — 2026-11-06, cas `route-49`

Mesure ciblée du seul cas ajouté avec la commande `/discover` : la nouvelle entrée est-elle choisie pour la question qu'elle possède ?

## Conditions

| | |
|---|---|
| Modèle testé | `opencode-go/deepseek-v4.1-flash` (DeepSeek V4.1 Flash, abonnement OpenCode Go) |
| Jeu de cas | `route-49` seul, extrait de `evals/routing/cases.json` |
| Prompt | un prompt par cas (`--prompts --case route-49`), catalogue complet, réponse attendue invisible |
| Contexte | répertoire vide hors du dépôt, `--standalone`, aucun skill, agent, commande ni `AGENTS.md` du kit chargé |
| Date | 2026-11-06 |

Le premier appel a échoué en `overloaded` côté upstream ; le second a répondu. La sortie brute de la réponse est dans `raw.txt` ; l'erreur du premier essai n'a pas été conservée. Le modèle a exécuté un `execute {"code":"return \"ok\""}` avant de répondre — le routage n'est donc pas mesuré sans outils, mais aucun outil du kit n'était présent.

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
  "choice": "discover",
  "kind": "command",
  "why": "Cette commande prend un outcome et des récits clients pour cibler l'opportunité, proposer plusieurs solutions candidates, nommer l'hypothèse la plus risquée avec son plus petit test, et écrire le dossier dans docs/discovery/."
}
```

Le modèle choisit la commande, pas un des six skills qu'elle charge : il distingue l'artefact produit (« écrire le dossier ») de la méthode (`mapping-opportunities`, `testing-assumptions`…).

## Ce que ce run prouve

- La description de `/discover` est discriminante face au catalogue complet : le modèle ne la confond ni avec `mapping-opportunities`, ni avec `testing-assumptions`, ni avec `/impact-map`.
- L'entrée ajoutée au catalogue est routable dès sa première exposition.

## Ce que ce run ne prouve pas

- Que les 49 cas passent ensemble : seul `route-49` a été reposé.
- Que `/discover` tient ses règles une fois chargée — c'est l'adhérence, non mesurée ici.
- Que la commande produit un bon dossier sur une entrée réelle — aucun dossier n'a été généré.
- Que le routage résiste à une vraie session, avec les 49 questions dans un même contexte et plusieurs entrées concurrentes.

## Reproduire

```bash
python3 evals/routing/score_routing.py --prompts --case route-49
# donner le prompt au modèle, écrire answers.json
python3 evals/routing/score_routing.py \
  --cases evals/routing/runs/2026-11-06-route-49/cases.json \
  --answers evals/routing/runs/2026-11-06-route-49/answers.json
```

Le score affiche les 43 autres entrées comme « sans cas » : c'est attendu, le jeu de ce run ne contient que `route-49`.
