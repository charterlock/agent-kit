# Critères de couverture et subsumption

Chapitre 5 (p. 107-118 du PDF). Ce chapitre donne le vocabulaire formel que la mutation réutilisera : ce qu'est un critère, une exigence de test, la couverture, et la subsumption qui permet de comparer deux critères.

## Exigence, critère, couverture

Le livre définit un critère de couverture comme une **recette** pour produire des exigences de test (p. 107-108) :

| Définition | Contenu (résumé) |
|---|---|
| *Test requirement* (5.23) | Une exigence précise qu'un test doit satisfaire (une propriété à couvrir). |
| *Coverage criterion* (5.24) | Une règle, ou un ensemble de règles, qui impose des exigences de test à un ensemble de tests. |
| *Coverage* (5.25) | La fraction des exigences satisfaites par un ensemble de tests. |
| *Minimal test set* (5.26) | Un ensemble de tests qui satisfait toutes les exigences, et dont on ne peut retirer aucun test sans perdre une exigence. |
| *Minimum test set* (5.27) | Le plus petit ensemble possible qui satisfait toutes les exigences. |
| *Coverage level* (5.28) | Le rapport exigences satisfaites / exigences totales. |

La distinction *minimal* / *minimum* (5.26 vs 5.27) est utile et souvent négligée : *minimal* interdit de retirer un test, *minimum* exige qu'il n'existe pas de plus petit ensemble. Trouver un *minimum* est généralement hors de portée ; viser *minimal* suffit.

## La subsumption

Quand deux critères se recouvrent, on les compare par subsumption (p. 111) :

> Definition 5.29 Criteria Subsumption: A coverage criterion C₁ subsumes C₂ if and only if every test set that satisfies criterion C₁ also satisfies C₂. (p. 111)

Deux mécanismes produisent la subsumption (p. 111) : les exigences de C₁ forment un **sur-ensemble** de celles de C₂, ou il existe une correspondance **plusieurs-vers-un** entre elles. L'exemple canonique : la couverture de branche subsume la couverture d'instruction — couvrir toutes les branches garantit d'avoir couvert toutes les instructions (p. 112).

**Subsumption ≠ relation d'ensemble** : ce n'est pas la même chose qu'une inclusion d'ensembles, et il faut que ce soit vrai pour *tous* les ensembles de tests, pas seulement certains (p. 111).

## L'infaisabilité et la subsumption

Un test requirement **infaisable** ne peut être satisfait par aucun test (p. 113). Deux exemples : le code mort, et une branche logiquement impossible. Reconnaître l'infaisabilité est **indécidable** pour la plupart des critères (p. 113).

L'infaisabilité empoisonne la subsumption : si C₁ subsume C₂ mais que certaines exigences de C₂ sont infaisables, alors « C₁ subsume C₂ » peut devenir faux (p. 113). Le chapitre 9 retrouvera exactement ce problème avec les **mutants équivalents** : un mutant équivalent est un test requirement infaisable (on ne peut pas le tuer), et il faut l'écarter avant de calculer le score.

## Ce que le chapitre ne donne pas

- **Aucune hiérarchie complète des critères.** La subsumption est posée comme outil de comparaison, pas appliquée exhaustivement ; le classement complet des critères du livre vient au fur et à mesure (ch. 6-9).
- **Le chapitre avertit** que la subsumption est « at best a very rough way to compare criteria » (p. 118) : un critère qui en subsume un autre n'est pas forcément « meilleur » dans la pratique, seulement plus fort au sens des exigences.
