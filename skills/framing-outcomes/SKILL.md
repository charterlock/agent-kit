---
name: framing-outcomes
description: Formuler un résultat produit mesurable à partir d'un objectif business — outcome contre output, business outcome / product outcome / usage metric, leading contre lagging, négociation avec le leadership, objectif d'apprentissage avant objectif de performance, health metrics. Use when someone brings a feature to build, when a business metric must become something a team can act on weekly, when a team chases five goals at once, or when a usage metric is disguised as an outcome.
---

# Cadrer un outcome — Teresa Torres

Référence complète : `docs/agent-kit/continuous-discovery/00-index.md` pour la carte, `docs/agent-kit/continuous-discovery/02-outcomes.md` pour le chapitre 3.

**Périmètre** : ce skill possède **le choix et la formulation du résultat à poursuivre**. Il ne possède ni la carte des opportunités (`mapping-opportunities`), ni la conduite des entretiens (`conducting-weekly-customer-interviews`), ni la priorisation des branches à explorer (chapitre 7, non digéré), ni la découpe en stories (`user-stories`).

**Postulat de lecture** : un outcome est un **changement de comportement humain**, pas une livraison (p. 54, citant Josh Seiden). Si la phrase décrit ce que l'équipe va produire, ce n'est pas un outcome.

## 1. Règles dures

1. **Un outcome décrit un changement de comportement**, chez un acteur nommé. « Lancer une application Android » n'en est pas un ; « augmenter l'engagement mobile » en est un (p. 69).
2. **Un outcome s'exprime par un nombre**, même si l'on ne sait pas encore comment le mesurer. Sinon c'est une intention (p. 69).
3. **Un seul outcome par trio à la fois.** Plusieurs outcomes dispersent l'effort et n'en déplacent aucun (p. 68).
4. **Le même outcome se tient plusieurs trimestres.** Changer d'outcome annule la courbe d'apprentissage et le coût de remise à niveau (p. 62-63, 68).
5. **Un product outcome, pas un business outcome.** Le trio ne contrôle pas le revenu ni la rétention globale ; il contrôle ce que le produit y apporte (p. 59-60).
6. **Un product outcome est un indicateur avancé du business outcome.** Si l'on ne peut pas dire quel business outcome il précède, le lien est une croyance, pas un cadrage (p. 59).
7. **Un usage metric n'est pas un outcome de découverte.** Il est légitime pour optimiser une solution déjà comprise, ou pour un trio junior (p. 61).
8. **L'outcome se négocie.** Le leadership apporte le contexte business, le trio apporte la connaissance client et technique et une amplitude crédible — jamais une promesse de fonctionnalités (p. 61-63).
9. **Objectif d'apprentissage d'abord, objectif de performance ensuite**, quand la métrique est nouvelle (p. 63-64).
10. **Chaque outcome porte ses health metrics.** Un objectif unique sans garde-fou dérive (p. 69-70).

## 2. Les trois objets — ne pas les confondre

| Objet | Ce qu'il mesure | Test | Exemple |
|---|---|---|---|
| **Business outcome** | La progression de l'entreprise | Est-ce partagé entre plusieurs fonctions ? | Rétention à 90 jours, revenu |
| **Product outcome** | Ce que le produit apporte à cette progression | Le trio peut-il le déplacer seul ? | Nombre de chiens qui aiment l'aliment |
| **Usage metric** | L'usage d'une fonctionnalité précise | Suppose-t-on déjà quelle solution construire ? | Participation au calendrier de changement d'aliment |

Une hiérarchie, pas trois égaux : le business outcome est la cible lointaine, le product outcome est
l'objectif de travail, l'usage metric est un instrument d'optimisation (p. 57-61).

## 3. Arbre de décision — est-ce un outcome ?

```
La phrase décrit-elle une livraison (« lancer », « livrer », « migrer ») ?
├─ oui ..................................... OUTPUT : demander quel effet il produira (p. 69)
└─ non
   Est-ce un chiffre, ou peut-il le devenir ?
   ├─ non .................................. INTENTION : reformuler en comportement observable (p. 69)
   └─ oui
      Est-ce partagé avec d'autres fonctions (revenu, coût, part de marché) ?
      ├─ oui ............................... BUSINESS OUTCOME : chercher le product outcome qui le précède (p. 59-60)
      └─ non
         Suppose-t-on déjà la solution à construire ?
         ├─ oui ............................ USAGE METRIC : n'est un outcome que si la découverte est faite (p. 60-61)
         └─ non ............................ PRODUCT OUTCOME : vérifier leading, contrôle, health metrics
```

Si le résultat est un business outcome, le travail continue : il faut le relier à un product outcome
avant de pouvoir découvrir. C'est exactement le chemin parcouru par l'équipe de tails.com
(p. 54-55).

## 4. Négocier — qui apporte quoi

| Question | Réponse attendue |
|---|---|
| « Quel business outcome cette initiative doit-elle pousser ? » | Le leadership nomme l'outcome, pas la solution |
| « Quel product outcome croyons-nous être un indicateur avancé ? » | Le trio propose, avec le raisonnement |
| « Jusqu'où pouvons-nous bouger la métrique ce trimestre ? » | Une amplitude crédible, pas un chiffre de façade |
| « Que faut-il retirer ou ajouter pour tenir cette ambition ? » | La contrepartie se négocie : ressources ou tâches concurrentes |
| « Quelles solutions allez-vous construire ? » | Refus : elles viendront de la découverte |

**Le piège de l'ambition.** Demander un impact plus fort, c'est demander des paris plus gros, donc
un risque d'échec plus élevé. Le dire fait partie de la négociation (p. 62).

## 5. Apprentissage ou performance ?

| Situation | Objectif à poser |
|---|---|
| Métrique nouvelle pour l'équipe | **Apprentissage** : découvrir quelles stratégies peuvent la déplacer (p. 64) |
| Métrique connue, stratégie identifiée | **Performance** : un chiffre spécifique et ambitieux (p. 63-64) |
| Tâche simple et directe | S.M.A.R.T. fonctionne (p. 63) |
| Tâche complexe sans stratégie | Un objectif ambitieux peut dégrader la performance ; « fais de ton mieux » fait mieux (p. 63-64) |

Un objectif d'apprentissage n'est pas un aveu de faiblesse : c'est ce qui évite de s'enfermer dans
une métrique mal choisie. L'équipe de tails.com a changé deux fois de métrique — 90, 30, puis
5 jours — avant de trouver les bons outcomes produit (p. 54-55).

## 6. Refus explicites

| Demande | Réponse |
|---|---|
| « Notre outcome, c'est de lancer l'application Android » | Refus : c'est un output. Quel comportement doit changer, chez qui ? (p. 69) |
| « Notre outcome, c'est +10 % de revenu » | Refus comme objectif de trio : c'est un business outcome partagé. Quel product outcome le précède ? (p. 59-60) |
| « On poursuit cinq outcomes ce trimestre » | Refus : un seul à la fois, sinon aucun n'est déplacé (p. 68) |
| « On change d'outcome chaque trimestre selon les plaintes » | Refus : la courbe d'apprentissage repart de zéro à chaque fois (p. 62-63, 68) |
| « Chaque membre du trio a son propre objectif » | Refus : l'outcome appartient au trio, pas à ses membres (p. 69) |
| « On s'engage sur ces trois fonctionnalités pour tenir l'objectif » | Refus : les solutions viennent de la découverte, pas de la négociation d'outcome (p. 62) |
| « Donne-nous un chiffre dès le premier trimestre sur cette métrique » | Refus si la métrique est nouvelle : objectif d'apprentissage d'abord (p. 63-64) |
| « On optimise la participation au calendrier, c'est notre outcome » | Refus si la découverte n'est pas faite : c'est un usage metric qui suppose la solution (p. 60-61) |

## 7. Format de réponse

```text
Outcome        : <changement de comportement, chez quel acteur>
Type           : business | product | usage
Métrique       : <nom, base actuelle, direction>
Indicateur de  : <quel business outcome il précède, et pourquoi>
Périmètre      : <segment, région, produit inclus>
Objectif       : apprentissage | performance — <formulation>
Health metrics : <ce qui ne doit pas se dégrader>
Hors périmètre : <ce que cet outcome ne cherche pas>
Incertitude    : <ce qu'on ne sait pas encore mesurer ou relier>
```

## 8. Signaux d'alerte

- L'outcome contient un nom de produit, d'écran ou de technologie : c'est un output (p. 69).
- La métrique est un revenu ou un coût : c'est un business outcome, pas un objectif de trio (p. 59-60).
- L'équipe ne sait pas quel comportement observer : l'outcome n'est pas mesurable (p. 69).
- Trois outcomes « prioritaires » : la dispersion est déjà là (p. 68).
- Le chiffre est exigé avant toute découverte : le cycle sera court-circuité (p. 63-64).
- Aucune health metric : l'optimisation peut détruire le reste (p. 69-70).
- L'outcome change à chaque trimestre : la courbe d'apprentissage est perdue (p. 68).
