# Run de routage — 2026-11-05, jeu de cas v2 durci

**Modèle testé** : `opencode/deepseek-v4.1-flash-free` (DeepSeek V4.1 Flash), une seule passe, sans skill chargé.
**Jeu de cas** : v2, 45 cas, un par entrée du catalogue plus cinq cas `none`. Les questions décrivent une situation et évitent le vocabulaire des `description`.
**Prompt** : un prompt unique (`--batch`), catalogue complet, questions numérotées `route-01` … `route-45`.
**Conditions** : `opencode run --pure`, répertoire vide hors du dépôt, aucun skill, agent, commande ni `AGENTS.md` chargé. Le modèle n'a vu que le catalogue et les questions.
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

## Pourquoi ce n'est pas de la correspondance de mots-clés

Deux contrôles.

**1. Le vocabulaire ne fuit plus.** Le jeu v1 partageait jusqu'à neuf mots avec la `description` de l'entrée attendue (`route-32`, `route-34`), dont les termes signature (« walking skeleton », « at-least-once », « read-only »). Le jeu v2 tombe à six mots au maximum, et ce sont des mots génériques (`code`, `model`, `test`, `first`). Les questions v1 et v2 sont conservées dans `runs/2026-11-05-v1-saturated/cases.json` et `cases.json` ici : la comparaison est rejouable.

**2. Le contrôle négatif.** Cinq entrées ont été retirées du catalogue, puis leurs cinq questions ont été reposées :

| Cas | Entrée retirée | Réponse | Lecture |
|---|---|---|---|
| `route-11` | `mutation-testing` | `none` | le modèle constate l'absence au lieu de l'inventer |
| `route-13` | `legacy-code` | `clean-architecture` | repli défendable sur la dépendance qui bloque le test |
| `route-29` | `ddd-integrating` | `resilience` | repli défendable sur le point d'intégration |
| `route-32` | `code-reviewer` | `clean-code` | repli défendable sur la revue au niveau unité |
| `route-40` | `sync-docs` | `none` | le modèle constate l'absence |

Aucune entrée retirée n'est réapparue. Le modèle lit le catalogue fourni ; il ne restitue pas une liste mémorisée. Le score de 100 % mesure donc bien un routage, pas une fuite.

## Ce que ce run prouve

Avec le catalogue complet et des questions propres, ce modèle choisit la bonne entrée 45 fois sur 45, y compris les cinq cas où il faut répondre `none`. Pour ce modèle, **le routage n'est pas le goulot d'étranglement** : la découverte des skills fonctionne quand les `description` sont visibles.

## Ce que ce run ne prouve pas

- Que le modèle tient les règles du skill une fois chargé — c'est le niveau « adhérence ».
- Que la sortie s'améliore — c'est le niveau « effet », et le run TDD complet ne montre encore aucun effet mesurable.
- Que le routage fonctionne dans une vraie session, où plusieurs skills peuvent se déclencher et où la question arrive au milieu d'un contexte.
- Que le jeu de cas est neutre : il a été écrit par la même famille de modèle que le modèle testé. Un auteur d'une autre famille verrait d'autres ambiguïtés.

## Reproduire

```bash
python3 evals/routing/score_routing.py \
  --cases evals/routing/runs/2026-11-05-v2-hardened/cases.json \
  --answers evals/routing/runs/2026-11-05-v2-hardened/answers.json
```

Le contrôle négatif se rejoue en retirant du catalogue les cinq entrées du tableau ci-dessus et en reposant leurs questions ; la sortie brute est dans `negative-control.json`.
