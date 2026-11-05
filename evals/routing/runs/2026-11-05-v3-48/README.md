# Run de routage — 2026-11-05, jeu complet à 48 cas

**Modèle testé** : `opencode-go/deepseek-v4.1-flash` (DeepSeek V4.1 Flash, abonnement OpenCode Go), une seule passe, sans skill du kit chargé.
**Jeu de cas** : v2 durci, complété des trois entrées d'orchestration — 48 cas : 32 skills, 4 agents, 7 commandes et 5 cas `none`.
**Prompt** : un prompt unique (`--batch`), catalogue complet, questions numérotées `route-01` … `route-48`.
**Conditions** : binaire de l'application (`~/.opencode/bin/opencode run --standalone`), répertoire vide hors du dépôt, aucun skill, agent, commande ni `AGENTS.md` chargé. Le modèle n'a vu que le catalogue et les questions.
**Date** : 2026-11-05.

Ce run remplace le run v2 comme mesure du jeu **complet** : il ajoute `agent-harness`, `loop-engineer` et `/graph`, absents du catalogue de v2.

## Résultat

```
Top-1 : 48/48 (100%)
Exact : 48/48 (100%)
Sans réponse : 0
  skill    32/32
  agent    4/4
  command  7/7
  none     5/5
```

Les trois cas nouveaux passent du premier coup : `route-46` → `agent-harness`, `route-47` → `loop-engineer`, `route-48` → `graph`.

## Contrôle négatif

Les trois entrées nouvelles ont été retirées du catalogue, puis leurs trois questions reposées au même modèle :

| Cas | Entrée retirée | Réponse | Lecture |
|---|---|---|---|
| `route-46` | `agent-harness` (skill) | `none` | constate l'absence au lieu de l'inventer |
| `route-47` | `loop-engineer` (agent) | `none` | constate l'absence au lieu de l'inventer |
| `route-48` | `graph` (commande) | `none` | constate l'absence au lieu de l'inventer |

Aucune entrée retirée n'est réapparue, et le modèle n'a pas fabriqué un nom proche. La sortie brute est dans `negative-control.json`.

## Ce que ce run prouve

Avec le catalogue complet et des questions propres, ce modèle choisit la bonne entrée 48 fois sur 48, y compris les cinq cas où il faut répondre `none`, et il reconnaît les trois entrées d'orchestration ajoutées le même jour. Pour ce modèle, **le routage n'est pas le goulot d'étranglement** : la découverte des skills fonctionne quand les `description` sont visibles.

## Ce que ce run ne prouve pas

- Que le modèle tient les règles du skill une fois chargé — c'est le niveau « adhérence ».
- Que la sortie s'améliore — c'est le niveau « effet » ; les tâches `orch-01` … `orch-03` mesurent ce point.
- Que le routage fonctionne dans une vraie session, où plusieurs skills peuvent se déclencher et où la question arrive au milieu d'un contexte.
- Que le jeu de cas est neutre : il a été écrit par la même famille de modèle que le modèle testé. Un auteur d'une autre famille verrait d'autres ambiguïtés.
- Que le modèle testé est identique à celui des runs v1 et v2 : ceux-ci utilisaient `opencode/deepseek-v4.1-flash-free`, celui-ci `opencode-go/deepseek-v4.1-flash`. Le score n'est donc pas une comparaison de versions.

## Reproduire

```bash
python3 evals/routing/score_routing.py \
  --cases evals/routing/runs/2026-11-05-v3-48/cases.json \
  --answers evals/routing/runs/2026-11-05-v3-48/answers.json
```

Le contrôle négatif se rejoue en retirant du catalogue `agent-harness`, `loop-engineer` et `graph`, puis en reposant `route-46` … `route-48` ; la sortie brute est dans `negative-control.json`.
