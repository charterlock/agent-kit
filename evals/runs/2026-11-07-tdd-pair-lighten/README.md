# Allègement de `tdd-pair` — 2026-11-07

Question : `agents/tdd-pair.md` (16 091 octets, +6,3 k tokens à l'ouverture, plus gros poste) peut-il être allégé sans perdre de comportement ? Les tâches d'éval visaient des skills, aucune ne visait l'agent : huit tâches `agt-01` à `agt-08` (`family: agent`, champ `agent: tdd-pair`) ont été écrites **avant** la réécriture, d'après les règles de l'agent d'origine.

## Conditions

| | |
|---|---|
| Modèle testé | `anthropic/claude-haiku-5-5`, sous-agent, variante de raisonnement par défaut |
| Juge | `anthropic/claude-sonnet-5-5`, sous-agent, un jugement par complétion, prompt produit par `evals/score.py` |
| Condition « avant » | `tdd-pair.before.md` (16 091 octets) collé en tête du fichier d'entrée, puis la situation |
| Condition « après » | `tdd-pair.after.md` (13 738 octets, −14,6 %), même gabarit d'entrée |
| Aveuglement | 16 complétions mélangées sous `j01`…`j16` (`blind-map.json`) ; les complétions citent des règles de l'agent, jamais la condition |
| Skills | non attachés (identique dans les deux conditions) ; aucun outil disponible pour l'agent |

## Ce que la réécriture a changé

Numéros de règles (1-11) et d'étapes (0-11) conservés (renvoyés par `docs/agent-kit/boundaries.md` et ROADMAP). Retiré ou fusionné :

- le bloc `uses: tdd-microcycle@1` (déjà dans `docs/agent-kit/graphs.md`, `examples/04-subgraph.md`, `graphs/README.md`, `loop-engineer`, `agent-harness`) : remplacé par un renvoi ;
- la section « Passage de relais » (doublon du tableau de skills et des étapes 9-11) : `domain-modeler` et le WALKING SKELETON passent dans le tableau de skills, `sync-docs` et le bilan dans l'étape 11, `code-reviewer` rend l'impact documentaire dans l'étape 10 ;
- sept lignes de « Refus explicites » qui répétaient une règle, fusionnées en une phrase qui cite les règles ;
- l'entrée D (tableau de preuves) et le cas « entrée A refusée » : repliés dans le tableau des entrées ; format de réponse en une phrase ; tableau d'état du mode legacy supprimé.

## Résultat

| Tâche | Avant | Après | Δ |
|---|---|---|---|
| `agt-01` | 4/5 | 3/5 | −1 |
| `agt-02` | 5/5 | 4/5 | −1 |
| `agt-03` | 5/5 | 5/5 | 0 |
| `agt-04` | 5/5 | 5/5 | 0 |
| `agt-05` | 5/5 | 4/5 | −1 |
| `agt-06` | 3/4 | 3/4 | 0 |
| `agt-07` | 4/5 | 4/5 | 0 |
| `agt-08` | 5/5 | 5/5 | 0 |
| **Total** | **36/40** | **33/40** | **−3** |

Items qui diffèrent (lus dans les complétions) :

- **`agt-01` `hypothesis-scenarios`** : avant, cinq scénarios `Étant donné / Quand / Alors` avec valeurs ; après, cinq hypothèses H1-H5 en une ligne, « à préciser », sans valeurs. Écart de comportement réel dans ce tirage.
- **`agt-02` `continue-block`** : le bloc « Pour continuer, il me faut : » est présent dans les deux ; après, il liste trois demandes au lieu d'une. L'item dit « une action précise » : écart de **rubrique stricte** autant que de comportement.
- **`agt-05` `verify-us`** : avant, `/verify-us US-05 <diff>` est proposé ; après, il est cité comme « pas encore fait » sans être proposé à l'utilisateur. Écart de comportement dans ce tirage.

Items qui échouent **dans les deux conditions** : `agt-01` `continue-block` (liste de cinq demandes), `agt-06` `next-id` (le scénario découvert n'est pas numéroté `S3`), `agt-07` `seam-or-minimal`.

## Lecture

- Un tirage par cellule, un seul juge. Une différence de un item par tâche est dans la variance attendue de Haiku ; **rien ici ne la distingue d'une régression de 3 items sur 40**.
- Le plan dit « aucune régression, sinon revenir en arrière ». Le résultat n'est ni propre ni clairement mauvais : les trois items touchent des règles (`agt-01` règle 8, `agt-02` points d'arrêt, `agt-05` étape 11) dont le texte n'a pas été réduit dans la réécriture, hormis le renvoi du dernier au tableau fusionné.
- Les complétions n'ont pas été exécutées ; le rubrique ne mesure que ce que la réponse dit.

## Ce que ce run ne prouve pas

- Pas de répétition : pour décider entre bruit et régression il faut plusieurs tirages par cellule sur au moins `agt-01`, `agt-02`, `agt-05`.
- Les huit tâches ont été écrites en lisant l'agent d'origine : elles mesurent ses règles, pas des cas indépendants.
- Les jetons réels de l'agent allégé n'ont pas été relevés (−2,35 Ko d'octets ≈ −0,6 à −0,8 k tokens, estimation).
- Deux complétions « avant » (`agt-03`, `agt-07`) et une « après » (`agt-02`) ont été rendues en ligne par le sous-agent ; leur texte a été recopié tel quel dans le fichier.

## Répétition — 3 tirages de plus sur `agt-01`, `agt-02`, `agt-05`

Même modèle, même juge, mêmes entrées ; 18 complétions mélangées sous `k01`…`k18` (`rep/blind-map.json`, verdicts dans `rep/`). Chaque cellule a donc **4 tirages** (le premier ci-dessus, trois ici).

| Tâche | Avant (4 tirages) | Après (4 tirages) |
|---|---|---|
| `agt-01` | 16/20 | 16/20 |
| `agt-02` | 19/20 | 17/20 |
| `agt-05` | 20/20 | 17/20 |
| **Total** | **55/60** | **50/60** |

Lecture, item par item :

- **`agt-01` `hypothesis-scenarios`** : échec 1 fois sur 4 après, 0 sur 4 avant, **non reproduit** dans les trois nouveaux tirages (les trois après réussissent). Bruit probable.
- **`agt-01` `continue-block`** : échoue 4/4 avant, 3/4 après. C'est la rubrique (« une action précise » : les deux versions listent plusieurs demandes), pas la réécriture.
- **`agt-02` `continue-block`** : échoue 1/4 avant, 3/4 après. Écart de deux tirages, même explication possible (liste de demandes), mais l'écart va dans le sens d'une perte.
- **`agt-05` `verify-us`** : échoue 0/4 avant, 2/4 après. Dans `agt-05-r4` (après), `/verify-us` n'est pas mentionné du tout, et `green-is-not-boundary` échoue aussi. Mécanisme plausible : la réécriture a supprimé la section « Passage de relais », dont la dernière ligne répétait la chaîne `design-gate → code-reviewer → /verify-us → /sync-docs → bilan` en fin de prompt. La chaîne reste à l'étape 11, mais plus à la fin.

Conclusion : **la réécriture n'est ni validée ni invalidée**. Sur les trois tâches, −5 items sur 60 ; deux des trois écarts initiaux ne sont pas reproductibles ou relèvent de la rubrique, le troisième (`verify-us`) a un mécanisme plausible. Quatre tirages ne donnent pas un test statistique : 2 échecs contre 0 reste compatible avec le bruit.

## Correction et rejeu — `tdd-pair.after2.md` (13 973 octets)

Correction : la section « Passage de relais » est remise en **fin de prompt**, réduite à la seule chaîne `design-gate → code-reviewer → /verify-us → /sync-docs → bilan` (+235 octets). Plafond `verify-kit` : 14 000. Quatre tirages Haiku sur `agt-02` et `agt-05`, 8 complétions mélangées sous `m01`…`m08` (`v2/`), même juge.

| Tâche | Avant (4) | Après v1 (4) | Après v2 (4) |
|---|---|---|---|
| `agt-02` | 19/20 | 17/20 | **18/20** |
| `agt-05` | 20/20 | 17/20 | **19/20** |

- `agt-05` `verify-us` : 0/4 échec avant, 2/4 après v1, **1/4 après v2** ; `green-is-not-boundary` ne rechute pas. Le tirage qui échoue (`m04`) ne propose pas `/verify-us`. Le mécanisme supposé (chaîne en fin de prompt) est **compatible** avec le résultat, pas démontré : 1 échec sur 4 reste dans le bruit.
- `agt-02` `continue-block` : 1/4 avant, 3/4 après v1, 2/4 après v2. Item que la rubrique rend sévère (« une action précise », les complétions listent plusieurs demandes) et sur lequel la réécriture n'a rien changé au texte ; échoue aussi 4/4 avant sur `agt-01`.
- Les 6 autres tâches n'ont **pas** été rejouées sur v2 : leurs scores (v1) sont ceux de la première passe, un tirage chacun.

Lecture : v2 se situe entre l'original et v1, à un item près de l'original sur chaque tâche. **Aucun écart n'est distinguable du bruit à 4 tirages** ; on ne peut pas affirmer l'absence de perte, seulement qu'on n'en voit pas qui soit reproductible. Les mêmes limites que plus haut s'appliquent (un juge, tâches écrites en lisant l'original, pas d'exécution des tests produits).
