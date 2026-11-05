# Run de routage — 2026-11-05, jeu de cas v1

**Modèle testé** : `opencode/deepseek-v4.1-flash-free` (DeepSeek V4.1 Flash), une seule passe, sans skill chargé.
**Jeu de cas** : v1, 45 cas, un par entrée du catalogue plus cinq cas `none`.
**Prompt** : un prompt unique (`--batch`), catalogue complet, questions numérotées `route-01` … `route-45`.
**Conditions** : `opencode run --pure`, répertoire vide hors du dépôt, donc aucun skill, agent, commande ni `AGENTS.md` du kit chargé. Le modèle n'a vu que le catalogue et les questions.
**Date** : 2026-11-05.

## Résultat

```
Top-1 : 45/45 (100%)
Exact : 45/45 (100%)
Sans réponse : 0
  skill    31/31
  agent    3/3
  command  6/6
  none     5/5
```

## Ce que ce run prouve

Presque rien. Un score parfait sur un jeu de cas ne mesure pas la qualité du routage : il mesure d'abord la facilité des questions.

Les questions v1 ont été écrites en reprenant le vocabulaire des `description`. L'analyse lexicale le montre : `route-32` (code-reviewer) partage neuf mots avec sa description (« diff », « review », « finding », « severity », « file », « line », « read-only »), `route-34` (tdd-pair) neuf, `route-23` (outside-in-tdd) huit dont « walking skeleton », `route-29` (ddd-integrating) huit dont « at-least-once ». Le modèle n'a pas routé : il a fait de la correspondance de mots-clés.

Un cas dont la réponse est dans l'énoncé ne discrimine rien. Le jeu de cas v1 est donc **retiré** et remplacé par une v2 où chaque question décrit une situation, sans le vocabulaire de la méthode attendue.

## Ce que ce run ne prouve pas

- Que le modèle choisit la bonne entrée quand la question ne contient pas les mots de la description.
- Que le routage en choix unique reflète le comportement réel de l'hôte, où plusieurs skills peuvent se déclencher.
- Que le skill chargé améliore ensuite la sortie — c'est le niveau « effet », mesuré par `evals/tasks/`.

## Reproduire

```bash
python3 evals/routing/score_routing.py \
  --cases evals/routing/runs/2026-11-05-v1-saturated/cases.json \
  --answers evals/routing/runs/2026-11-05-v1-saturated/answers.json
```

Les fichiers `cases.json` et `answers.json` sont figés : le run reste rejouable même après le durcissement du jeu courant.
