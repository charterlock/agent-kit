# Concevoir et évaluer une architecture

Chapitres 20 (p. 289-307) et 21 (p. 309-327).

## ADD — Attribute-Driven Design

> Design—including architectural design—is a complex activity. […] A systematic method provides guidance in performing this complex activity so that it can be learned and capably performed by mere mortals. (p. 289)

ADD transforme des **pilotes architecturaux** en **structures** (p. 289-290). Les pilotes comprennent les ASR, mais aussi la fonctionnalité principale, les contraintes, les préoccupations architecturales et le but de la conception (p. 289).

### Le contexte d'abord

Avant de concevoir, délimiter le système : un **diagramme de contexte** montre ce qui est dedans, ce qui est dehors, et quelles entités externes interagissent (p. 290).

### Sept étapes

| Étape | Contenu |
|---|---|
| 1. **Revoir les entrées** | but de la conception, fonctionnalités principales, scénarios de qualité, contraintes, préoccupations (p. 292) |
| 2. **Fixer le but de l'itération** | choisir un sous-ensemble de pilotes à satisfaire dans cette itération (p. 292-293) |
| 3. **Choisir l'élément à raffiner** | décomposer, combiner ou améliorer un élément existant (p. 293) |
| 4. **Choisir un ou des concepts de conception** | tactiques, patterns, architectures de référence, composants tiers (p. 293) |
| 5. **Instancier les éléments, allouer les responsabilités, définir les interfaces** | un pattern ne prescrit pas le nombre de couches ni les contrats (p. 294) |
| 6. **Esquisser les vues et consigner les décisions** | sinon les structures conçues en réunion sont perdues (p. 294-295) |
| 7. **Analyser la conception courante** | vérifier le but de l'itération et l'atteinte des pilotes (p. 295-298) |

Les étapes 2 à 7 forment une itération ; une **ronde** en contient plusieurs (p. 291).

### Le backlog architectural

Les pilotes forment un **backlog de conception** : la ronde est terminée quand chaque item a reçu une décision qui le traite (p. 292).

### L'étape 4 est la plus difficile

> Choosing the design concept(s) is probably the most difficult decision you will face. (p. 293)

Il faut identifier les concepts plausibles, puis **choisir entre les alternatives** (p. 293).

### L'étape 5 décide vraiment

Choisir « layers » ne dit ni combien de couches, ni quelles dépendances sont permises. Instancier, c'est décider du nombre, des responsabilités et des **interfaces** — le contrat par lequel les éléments échangent (p. 294).

## Évaluer une architecture

> Evaluation as a risk reduction activity. (p. 309)

Une évaluation ne dit pas si l'architecture est « bonne » dans l'absolu : elle identifie les **risques** au regard des exigences de qualité (p. 309-310).

### Qui évalue

| Acteur | Rôle |
|---|---|
| équipe d'évaluation | 3 à 5 personnes, externes au projet, sans conflit d'intérêts (p. 313) |
| décideurs du projet | chef de projet, client ; **l'architecte participe toujours** (p. 313) |
| parties prenantes | 10 à 25 pour un grand système ; elles apportent les scénarios (p. 314) |

> A cardinal rule of architecture evaluation is that the architect must willingly participate. (p. 313)

### Les sorties de l'ATAM

1. une présentation concise de l'architecture (une heure maximum) ;
2. l'articulation des objectifs métier ;
3. des scénarios de qualité priorisés ;
4. des **risques** et des **non-risques** ;
5. des **thèmes de risque** (faiblesses systémiques) ;
6. la correspondance entre décisions architecturales et exigences de qualité ;
7. des **points de sensibilité** et des **points de compromis** (p. 314-315).

Définitions qui comptent :

- **risque** : décision susceptible d'avoir une conséquence indésirable au regard d'une exigence de qualité (p. 314) ;
- **non-risque** : décision jugée sûre après analyse (p. 314) ;
- **point de sensibilité** : décision qui a un effet marqué sur une réponse de qualité (p. 315) ;
- **compromis** : deux réponses de qualité sensibles à la même décision, l'une s'améliorant quand l'autre se dégrade (p. 315).

### Les quatre phases

| Phase | Contenu | Durée typique |
|---|---|---|
| 0 | partenariat et préparation | quelques semaines, informel |
| 1 | évaluation avec les décideurs | 1 à 2 jours |
| 2 | évaluation avec les parties prenantes | 2 jours |
| 3 | suivi et rapport | 1 semaine |

D'après la table 21.2, p. 316.

### Les neuf étapes

1. présenter l'ATAM ;
2. présenter les objectifs métier ;
3. présenter l'architecture ;
4. identifier les approches architecturales ;
5. construire l'arbre d'utilité ;
6. analyser les approches sur les scénarios les mieux classés ;
7. brainstormer et prioriser de nouveaux scénarios avec les parties prenantes ;
8. analyser ces scénarios ;
9. présenter les résultats (p. 316-321).

**Le point de contrôle** : en phase 2, si les scénarios des parties prenantes diffèrent fortement de l'arbre d'utilité de l'architecte, c'est déjà un risque — le désaccord porte sur ce qui compte (p. 320).

### La fiche d'analyse

Le livre propose un gabarit qui rend l'analyse vérifiable (p. 319) :

```
Scénario # : ...        Attribut : ...
Environnement : ...     Stimulus : ...     Réponse : ...
Décisions architecturales | Sensibilité | Compromis | Risque | Non-risque
Raisonnement : ...
```

### L'évaluation légère (LAE)

Version interne, par les pairs, répétée régulièrement (p. 324). Mêmes concepts que l'ATAM, mais beaucoup d'étapes peuvent être omises ou abrégées (p. 324-325) :

- durée de quelques heures à une journée ;
- menée par l'architecte du projet ;
- centrée sur **ce qui a changé** depuis la revue précédente ;
- l'arbre d'utilité existe déjà et est mis à jour.

## Ce que ces chapitres imposent à un HLD

1. **Une méthode par itérations**, pas une conception en un seul jet (p. 291).
2. **Un but par itération**, explicite (p. 292).
3. **Chaque décision consignée** avec son alternative écartée (p. 294-295).
4. **Une évaluation** au regard des scénarios, pas des goûts (p. 309).
5. **Des risques nommés**, pas un verdict « bonne architecture » (p. 314).
