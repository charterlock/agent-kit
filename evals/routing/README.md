# Routage — le bon skill est-il choisi ?

`evals/` mesure trois choses différentes. Ce dossier couvre la **première** :

| Niveau | Question | Où |
|---|---|---|
| **Routage** | le modèle choisit-il la bonne entrée du kit ? | ce dossier |
| **Adhérence** | une fois le skill chargé, tient-il ses règles dures ? | `evals/tasks/` |
| **Effet** | la sortie est-elle meilleure qu'en baseline ? | `evals/tasks/` + `runs/` |

Un skill excellent mais jamais chargé ne vaut rien. Le routage est le test le moins cher et le plus diagnostique : il porte la promesse centrale du kit — « l'agent trouve la bonne méthode au bon moment ».

## Le protocole

Pour chaque cas, le modèle reçoit :

1. le **catalogue réel** — nom et `description` de chaque skill, agent et commande, tels que l'hôte les lit ;
2. une **question** en anglais, sans la réponse attendue.

Il rend une seule entrée :

```json
{ "choice": "<nom>", "kind": "skill|agent|command|none", "why": "<une phrase>" }
```

Le modèle testé ne voit ni `expected`, ni `accept`, ni `why` du cas. Le jeu de cas n'est pas dans le prompt.

## Pas de catalogue machine-readable

Le catalogue n'est pas un fichier livré : `score_routing.py` le **dérive** des sources réelles (`skills/*/SKILL.md`, `agents/*.md`, `commands/*.md`) à chaque exécution, par `load_catalog()`. Un `catalog.json` versionné serait une seconde source de vérité : il faudrait le régénérer à chaque ajout, et rien ne prouverait qu'il décrit encore ce que l'hôte lit. `--check` valide les cas contre ce que le dépôt contient maintenant, ce qui est précisément la propriété qu'on veut garder.

## Lancer

```bash
# 1. Valider le jeu de cas contre le catalogue réel
python3 evals/routing/score_routing.py --check

# 2. Produire les réponses — un prompt unique pour les 54 cas
python3 evals/routing/score_routing.py --batch > prompt.txt
#    … faire répondre le modèle, écrire answers.json

#    ou un prompt par cas, pour isoler les erreurs de routage
python3 evals/routing/score_routing.py --prompts --case route-01

# 3. Scorer
python3 evals/routing/score_routing.py --answers answers.json
python3 evals/routing/score_routing.py --answers answers/   # un <id>.json par cas
```

`score_routing.py` ne produit jamais la réponse : sans `--answers`, il imprime un prompt ou valide les cas. Le verdict vient du modèle testé, pas du harness.

## Format des réponses

Un fichier plat, une clé par cas :

```json
{
  "route-01": { "choice": "build-trap", "kind": "skill", "why": "Output measured instead of outcome." },
  "route-41": { "choice": "none", "kind": "none", "why": "No kit entry owns Nginx configuration." }
}
```

Une chaîne (`"build-trap"`) est acceptée ; seul `choice` entre dans le score, `kind` et `why` servent au diagnostic. Un dossier `answers/` contenant `route-01.json` … `route-45.json` fonctionne aussi.

## Ce que le score dit

- **Top-1** : la réponse est l'entrée attendue, ou une alternative déclarée dans `accept`.
- **Exact** : la réponse est exactement l'entrée attendue, sans alternative.
- **Par kind** : skills, agents, commandes et cas `none` sont comptés séparément — un modèle qui répond toujours un skill peut scorer haut sur les skills et bas sur les commandes.
- **Manqués** : la liste `attendu → obtenu`, cas par cas. Un total seul masque le motif.
- **Entrées sans cas** : le catalogue couvert, pour éviter de mesurer 32 skills avec 8 cas.

## Les cas

`cases.json` contient **54 cas** : un par entrée du catalogue (32 skills, 5 agents, 11 commandes), **5 cas `none`** et **1 cas de parcours** (`route-54`, le bug) — des questions qu'aucune entrée ne possède. Les cas `none` mesurent la sur-activation : un catalogue qui répond toujours quelque chose n'est pas un routeur.

Chaque cas porte :

```json
{
  "id": "route-01",
  "family": "product",
  "prompt": "…",
  "expected": { "kind": "skill", "name": "build-trap" },
  "accept": [],
  "why": "…"
}
```

`accept` n'est pas une indulgence : il déclare une **alternative que le kit lui-même nomme** (« ddd-tactical puis ddd-implementing », « user-stories puis story-slicing »). Une alternative inventée fausse la mesure.

## Ajouter ou durcir un cas

1. Écrire la question en anglais, sans le nom de l'entrée attendue ni son vocabulaire exact.
2. Choisir **une** entrée propriétaire ; mettre les alternatives réellement défendables dans `accept`.
3. Justifier `why` en une phrase : si la justification demande deux phrases, le cas est ambigu.
4. Lancer `--check` : le nom attendu doit exister dans le catalogue.
5. Ne pas ajouter un cas pour faire monter le score. Un cas dont la baseline réussit déjà ne discrimine rien : le durcir ou le retirer.
6. **Mesurer la fuite lexicale avant de lancer.** Compter les mots de quatre lettres ou plus communs entre la question et la `description` de l'entrée attendue. Au-delà de six, la question dicte la réponse : la réécrire.

## Les runs

| Run | Jeu de cas | Résultat | Lecture |
|---|---|---|---|
| [`2026-11-05-v1-saturated`](runs/2026-11-05-v1-saturated/README.md) | v1, questions recopiant les descriptions (45 cas) | **45/45** | saturé, ne prouve rien |
| [`2026-11-05-v2-hardened`](runs/2026-11-05-v2-hardened/README.md) | v2, situations sans le vocabulaire de la méthode (45 cas) | **45/45** | routage réel ; contrôle négatif concluant |
| [`2026-11-05-v3-48`](runs/2026-11-05-v3-48/README.md) | v2 durci + les 3 entrées d'orchestration (48 cas) | **48/48** | jeu complet ; contrôle négatif sur les 3 entrées neuves |
| [`2026-11-06-route-49`](runs/2026-11-06-route-49/README.md) | `route-49` seul, l'entrée `/discover` | **1/1** | l'entrée neuve est routable ; les 49 cas d'alors n'ont pas été reposés ensemble |
| [`2026-11-06-route-50`](runs/2026-11-06-route-50/README.md) | `route-50` seul, l'entrée `/start` | **1/1** | routable face à `/discover`, `/refine-us` et `/survey` ; mesuré sur la variante gratuite du modèle, pas sur `opencode-go` |
| [`2026-11-07-haiku-52-v1`](runs/2026-11-07-haiku-52-v1/README.md) | les 52 cas, `anthropic/claude-haiku-5-5` en sous-agent | **47/52** | premier run complet du jeu actuel ; 5 échecs, tous des chevauchements entre entrées voisines |
| [`2026-11-07-haiku-52-v2`](runs/2026-11-07-haiku-52-v2/README.md) | les 52 cas, mêmes conditions, six descriptions corrigées | **51/52** | pas d'indépendance : corrigé en lisant ces cas ; `route-47` reste ambigu entre `loop-engineer` et `/graph` |
| [`2026-11-07-haiku-53`](runs/2026-11-07-haiku-53/README.md) | les 53 cas, `anthropic/claude-haiku-5-5`, un sous-agent par cas | **53/53** (52/53 exact) | `/setup` ne fait perdre aucun cas à ses voisines ; pas indépendant (descriptions corrigées en lisant ces cas) ; `route-37` bascule sur l'alternative `user-stories`, cause indéterminée |
| [`2026-11-07-route-54`](runs/2026-11-07-route-54/README.md) | `route-54` seul, le parcours « bug » de `/start`, 3 tirages | **3/3** | routé vers `tdd-pair` grâce à « fixing a red bar » dans sa description ; ne mesure pas la ligne ajoutée à `/start` |
| [`2026-11-07-route-50-53`](runs/2026-11-07-route-50-53/README.md) | `route-50` et `route-53`, `anthropic/claude-haiku-5-5` en sous-agent | **2/2** | `/start` garde son cas malgré la description modifiée ; `/setup` est routable, mais `route-53` reprend le vocabulaire de sa description ; voisines et 51 autres cas non rejoués |

Le run v3 conclut que, pour `opencode-go/deepseek-v4.1-flash`, le routage n'est pas le goulot d'étranglement : avec le catalogue visible, le modèle trouve la bonne entrée, y compris `agent-harness`, `loop-engineer` et `/graph` ajoutés le même jour. Retirés du catalogue, ces trois noms ne sont pas inventés : le modèle répond `none`. Le run `route-49` étend ce constat à `/discover`, sans repasser les 48 autres cas. Le run `route-50` fait de même pour `/start`, mais sur `opencode/deepseek-v4.1-flash-free` : il ne transfère pas au modèle Go, et les 52 cas n'avaient alors pas été reposés ensemble. Le 2026-11-07, `haiku-52-v1` et `haiku-52-v2` les repassent avec `anthropic/claude-haiku-5-5` (47/52 puis 51/52), puis `haiku-53` repasse les 53 cas après l'ajout de `/setup` (53/53, non indépendant) ; `route-50` et `route-53` ont aussi un run isolé (`route-50-53`). La question ouverte reste l'**effet** — un bon routage ne dit pas que le skill chargé améliore la sortie.

## Ce que ce harness prouve, et ne prouve pas

**Prouve** : le catalogue contient une entrée par cas ; les descriptions sont discriminantes ou non ; les confusions sont nommées (par exemple `ddd-tactical` vs `ddd-implementing`, `clean-code` vs `refactoring`, `user-stories` vs `story-slicing`) ; un score parfait est vérifiable par un contrôle négatif (retirer l'entrée attendue du catalogue).

**Ne prouve pas** : que le skill chargé améliore la sortie. Un bon routage est une condition nécessaire, pas suffisante. L'adhérence et l'effet restent mesurés par `evals/tasks/`.

**Limite connue** : le routage en choix unique est un proxy. Dans l'hôte, plusieurs skills peuvent se déclencher et le modèle peut en charger plusieurs. Un score de 100 % ne garantit pas que l'agent charge le skill au bon moment dans une vraie session. Le jeu de cas a été écrit par la même famille de modèle que le modèle testé : un auteur d'une autre famille verrait d'autres ambiguïtés.
