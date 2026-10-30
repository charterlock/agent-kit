---
name: impact-mapping
description: Relier un objectif business à des livrables par une carte d'impact (Why/Who/How/What) — écrire l'objectif mesurable, nommer les acteurs, formuler les changements de comportement, choisir les livrables et décider quand arrêter. Use when a roadmap is a feature list, when nobody can say which behaviour must change, or when a sponsor asks "what do we get for this cost?".
---

# Impact mapping — de l'objectif au livrable, et retour

## Question à laquelle ce skill répond

**Quel impact doit changer, chez quel acteur, par quel livrable — et comment saura-t-on que c'est fait ?**

Il ne répond ni « quel résultat poursuivre ? » (`framing-outcomes`), ni « quelle hypothèse tester et comment ? » (`testing-assumptions`), ni « cette story est-elle prête ? » (`user-stories`), ni « comment découper ce livrable ? » (`story-slicing`). Il produit une **chaîne justifiée** : objectif de jalon → acteurs → impacts → livrables, avec ses mesures et son critère d'arrêt.

## 1. Règles dures

1. **Quatre niveaux, dans cet ordre.** Why → Who → How → What. Sauter un niveau est une erreur nommée, *The Jumper* : la carte ne sert plus à diverger et les hypothèses restent cachées (p. 118).
2. **Un objectif par jalon.** Cinq jalons successifs à un objectif chacun valent mieux qu'un jalon qui en satisfait cinq partiellement (p. 86). Plusieurs objectifs à la fois : *The Octopus* (p. 123).
3. **L'objectif décrit un problème, pas une solution.** Pas de périmètre, pas de contrainte de conception dans l'objectif (p. 19). Il doit être SMART et, pour un produit commercial, avoir un lien évident avec l'argent (p. 19-20, 51).
4. **Réussir, c'est atteindre l'objectif, pas livrer le périmètre.** Un périmètre exact qui rate l'objectif est un échec ; un périmètre différent qui l'atteint est un succès (p. 18-19).
5. **Un acteur est précis ou n'est pas un acteur.** Jamais « les utilisateurs », « les gens ». Descendre : individu → persona → rôle → groupe (p. 22-23). Distinguer acteur primaire, secondaire, hors scène (p. 22).
6. **Un impact est un changement de comportement observable.** Pas une fonctionnalité, pas un écran. Il se lit comme un écart avec aujourd'hui : « vendre des billets cinq fois plus vite », pas « vendre des billets » (p. 25). Un objectif ou un impact sans mesure observable est *The Astronaut* (p. 119).
7. **Les impacts bloquants sont obligatoires.** « Qui peut nous bloquer ? » fait partie des trois questions de divergence (p. 92). Une carte sans branche bloquante est *The Optimist* (p. 121).
8. **Le niveau 3 est le moins important.** Des options de haut niveau, jamais une liste complète ; jamais l'objectif de tout implémenter (p. 28-29).
9. **Chaque livrable est justifié ou budgété.** Soit il repose sur une hypothèse déjà validée, soit il tient dans le **budget d'apprentissage** convenu (p. 97).
10. **Les traits sont des hypothèses.** Livrer quelques éléments, mesurer, puis continuer, changer de branche ou arrêter (p. 105-107). À objectif atteint, on s'arrête, même si le budget n'est pas dépensé (p. 107).
11. **On classe les impacts avant de proposer les livrables.** L'étape 3 précède l'étape 4 (p. 95-99) : si une fonctionnalité est dans la salle pendant le classement, c'est elle qui décide.

## 2. Arbre de décision

```
La demande arrive sous forme de fonctionnalités ou de roadmap.
│
├─ Personne ne peut nommer l'objectif business ?
│  └─ OUI → préparation 1 : partir des fonctionnalités, demander
│           « quel comportement cela change ? » puis « pourquoi ? »
│           jusqu'à économiser, gagner ou protéger de l'argent (p. 80-81).
│
├─ L'objectif est vague ou non mesurable ?
│  └─ OUI → préparation 2 : scale, meter, benchmark, constraint, target
│           (p. 83-84) ; contester cible et contrainte.
│
├─ Plusieurs objectifs pour le même jalon ?
│  └─ OUI → préparation 3 : un objectif moteur, les autres en jalons
│           séparés, avec critères de mesure (p. 86-87).
│
├─ La carte saute des niveaux (livrable → acteur) ?
│  └─ OUI → reconstruire le niveau manquant (impacts, p. 118).
│
├─ Aucun acteur bloquant, aucune hypothèse risquée ?
│  └─ OUI → *The Optimist* : demander qui peut empêcher la livraison (p. 121).
│
├─ Tous les livrables sont techniques ?
│  └─ OUI → *The Robot* : demander comment tester sans logiciel, ou
│           quel processus manuel ferait gagner plus tôt (p. 98, 122).
│
├─ Le livrable n° 1 repose sur une hypothèse non validée ?
│  └─ OUI → trouver un test dans le budget d'apprentissage (p. 99) ;
│           déléguer le design du test à `testing-assumptions`.
│
└─ L'objectif est atteint, ou les cibles minimales sont ratées ?
   └─ OUI → arrêter ou repenser la stratégie (p. 107).
```

## 3. La carte, niveau par niveau

| Niveau | Question | Ce qu'on écrit | Test de validité | Page |
|---|---|---|---|---|
| Centre | Why? | l'objectif business du jalon | SMART ; décrit un problème ; relié à l'argent | 18-20 |
| 1 | Who? | acteurs qui produisent, bloquent ou subissent | rôle précis, jamais une catégorie générique | 21-23 |
| 2 | How? | changements de comportement | un écart avec aujourd'hui, pas une fonctionnalité | 24-26 |
| 3 | What? | livrables, fonctionnalités, activités | option de haut niveau, justifiée ou budgétée | 27-29, 97 |

**Les trois vérifications de l'ossature** (p. 90) : la fonctionnalité peut-elle contribuer à cet impact ? l'impact est-il valide pour cet acteur ? l'impact contribue-t-il vraiment à l'objectif ?

**La phrase de contrôle** : « Quelqu'un peut nous aider à atteindre notre objectif en faisant quelque chose **différemment**. »

## 4. Le déroulé en sept étapes

| Étape | Action | Ce qui prouve que c'est fait | Page |
|---|---|---|---|
| P1 | Découvrir les vrais objectifs | un objectif candidat formulé comme un problème, avec son lien à l'argent | 80-82 |
| P2 | Définir les mesures | les cinq points de Gilb renseignés ou assignés | 83-85 |
| P3 | Planifier le jalon | un objectif unique, ses seuils, le test « périmètre différent, même succès ? » | 86-88 |
| M1 | Dessiner l'ossature | quelques livrables reliés, les trois vérifications passées | 89-91 |
| M2 | Chercher des alternatives | plusieurs acteurs et impacts, dont des bloquants, sans critique | 92-94 |
| M3 | Identifier les priorités | les premiers impacts choisis au niveau 2, pas au niveau 3 | 95-96 |
| M4 | Gagner ou apprendre | chaque livrable justifié ou dans le budget d'apprentissage | 97-99 |

**Deux séances** : la première pour l'objectif et les mesures, la seconde pour la carte (p. 77). **Un objectif mesurable est l'entrée obligatoire** : sans lui, il n'y a pas de mapping, seulement un dessin.

## 5. Signaux d'alerte

| Signal | Erreur probable | Réponse |
|---|---|---|
| La carte ressemble à un backlog dessiné | Jumper, Shopper, Robot | remonter au niveau 2, arrêter le détail (p. 118, 120, 122) |
| « On ne sait pas si ça a marché » | Astronaut | définir les mesures avant de dessiner (p. 119) |
| « La cible est de 10 000 utilisateurs en un mois » sans base | Surrealist | vérifier que la salle peut livrer ce résultat, sinon changer d'objectif ou de salle (p. 119-120) |
| Aucun obstacle, aucune branche négative | Optimist | poser la question « qui peut nous bloquer ? » (p. 121) |
| Un acteur concentre tous les impacts, hors jalon | Dreamer | justifier par l'objectif ou écarter (p. 121-122) |
| Trois objectifs sur la même carte | Octopus | séparer en jalons (p. 123) |
| Le sponsor demande un devis avant tout objectif | coût contre investissement | retourner « combien ça vaut, combien voulez-vous investir, quand ? » (p. 75) |
| Le facilitateur critique les idées en phase 2 | critique trop tôt | annoncer divergence puis convergence, ne rien critiquer avant M3 (p. 113-114) |
| Un seul groupe, un seul décideur qui parle | un seul grand groupe | séparer, fusionner toutes les 20 minutes (p. 114) |
| Un projet en maintenance est cartographié | hors périmètre | refuser : la méthode n'est pas applicable (p. 38) |

## 6. Checklist de revue d'une carte

- [ ] **Un** objectif au centre, mesurable, formulé comme un problème, avec un lien à l'argent.
- [ ] Les **cinq points de mesure** sont là : échelle, mètre, référence, contrainte, cible.
- [ ] Chaque **impact retenu** a aussi une mesure — au moins une contrainte et une cible — pas seulement l'objectif (p. 54, 84).
- [ ] Chaque acteur est **précis** ; aucun « utilisateurs » ni « gens ».
- [ ] Chaque impact est un **changement de comportement**, pas une fonctionnalité.
- [ ] Une **branche bloquante** existe et n'est pas vide.
- [ ] Chaque livrable du niveau 3 est **de haut niveau**, et aucun n'est présenté comme obligatoire.
- [ ] Chaque livrable repose sur une **hypothèse validée** ou tient dans le **budget d'apprentissage**.
- [ ] Les **mesures** sont placées dans la carte ou dans une table voisine, sans noyer la structure.
- [ ] Le **critère d'arrêt** est écrit : quel résultat, à quelle date, et que fait-on si les cibles minimales sont ratées.
- [ ] Le groupe comprenait **décideurs et experts techniques** ; sinon, le résultat est une proposition, pas une décision.

## 7. Format de réponse

```text
Objectif du jalon : <problème à résoudre, lien à l'argent>
Mesures           : <échelle | mètre | référence | contrainte | cible>
Périmètre refusé  : <ce qu'on ne promet pas de livrer>

| Acteur | Impact (changement observable) | Sens | Priorité |
|---|---|---|---|

| Livrable | Impact soutenu | Justification (hypothèse validée / budget d'apprentissage) |
|---|---|---|

Budget d'apprentissage : <durée ou coût maximal>
Critère d'arrêt        : <résultat atteint → stop ; cible minimale ratée → révision>
Prochaine mesure      : <quand, quoi, où>
```

Si la demande ne relève pas d'une carte d'impact : le dire en une phrase et renvoyer au skill compétent.

## 8. Refus explicites

- Refuser une **liste de fonctionnalités** présentée comme une carte : sans impacts, ce n'est pas une carte (p. 27-28).
- Refuser un **objectif-solution** (« livrer le nouveau portail ») : un objectif décrit un problème (p. 19).
- Refuser **plusieurs objectifs** sur un même jalon sans les séparer (p. 86, 123).
- Refuser un acteur générique (« les utilisateurs ») : descendre jusqu'à un rôle (p. 22-23).
- Refuser de **compléter le niveau 3 d'avance** ou de promettre toute la carte (p. 28-29).
- Refuser d'appeler **impact** une fonctionnalité, un écran ou un clic (p. 25).
- Refuser de **prioriser des livrables** : on priorise des impacts ou des acteurs (p. 95).
- Refuser d'**estimer coût et durée** avec la carte : le livre déplace la question vers la valeur (p. 74-76).
- Refuser d'appliquer la méthode à un **projet en maintenance** (p. 38).
- Refuser d'inventer un **score de priorisation** : Kano et *purpose alignment* sont cités, pas développés (p. 96).

## 9. Délégations

| Situation | Skill |
|---|---|
| Quel résultat poursuivre, et comment le mesurer ? | `framing-outcomes` |
| Quelle hypothèse risque le plus, et quel est le plus petit test ? | `testing-assumptions` |
| Quel travail le client cherche-t-il à accomplir ? | `defining-core-functional-jobs` puis `mapping-jobs` |
| Quelle branche d'opportunité travailler ? | `prioritizing-opportunities` |
| Cette story est-elle prête ? | `user-stories` |
| Comment découper ce livrable en tranches ? | `story-slicing` |
| Quel scénario complet, avec quelles branches ? | `use-cases` |
| Quel test d'acceptation prouve que le livrable soutient l'impact ? | `outside-in-tdd` |
| À qui revient cette décision, et quel artefact la rend inspectable ? | `scrum` |

## Référence complète

`docs/agent-kit/impact-mapping/` — livre complet (133 pages imprimées), page imprimée = page PDF − 7. Commencer par `00-index.md` pour la carte des fichiers ; le déroulé est dans `05-construire-la-carte.md`, les erreurs nommées dans `06-erreurs-typiques.md`.
