# Fondations : faute, défaillance, RIPR

Chapitre 2 (p. 48-66 du PDF), section 2.1 « Software Testing Foundations ». Seul le modèle faute/défaillance est digéré ici ; les activités de test (2.2-2.6) restent hors tranche.

## Tester, c'est observer, pas prouver

Le point de départ est une limite théorique :

> Testing can show only the presence of failures, not their absence. (p. 49)

Trouver toutes les défaillances d'un programme est **indécidable** (p. 49). La suite du livre est une réponse à cette limite : si on ne peut pas prouver l'absence de faute, on peut au moins **choisir quels tests** écrire, selon un critère.

Trois définitions fixent le vocabulaire (p. 49) :

| Terme | Définition (résumé) |
|---|---|
| *Testing* (2.6) | Évaluer un logiciel en observant son exécution. |
| *Test failure* (2.7) | Exécution d'un test qui aboutit à une défaillance logicielle. |
| *Debugging* (2.8) | Trouver la faute à partir d'une défaillance. |

Tester et déboguer sont deux activités distinctes : le test observe, le débogage localise. Le livre les sépare dès le départ, et toute la mécanique de mutation reposera sur cette séparation (le mutant *remplace* le débogage : il dit « il y a une faute ici », sans la localiser dans le programme réel).

## Le modèle RIPR

Pour qu'une faute devienne une défaillance **observée**, quatre conditions doivent être réunies (p. 50) :

| Condition | Question | En mutation (ch. 9) |
|---|---|---|
| **R**eachability | Le test atteint-il l'endroit de la faute ? | Atteindre la ligne mutée. |
| **I**nfection | L'état du programme devient-il incorrect après exécution de cet endroit ? | L'état après la ligne mutée diffère. |
| **P**ropagation | L'état infecté se propage-t-il jusqu'à une sortie ou un état final incorrect ? | La sortie diffère. |
| **R**evealability | Le testeur observe-t-il la partie incorrecte de l'état final ? | L'assertion lit la valeur qui a divergé. |

> Collectively, these four conditions are known as the fault/failure model, or the RIPR model. (p. 50)

La **revealability** est la condition qu'on oublie : si le testeur n'observe que la partie correcte de l'état final, la défaillance n'est pas révélée (p. 50). Un test peut atteindre, infecter et propager sans jamais *révéler* — c'est exactement ce qui distingue une couverture d'exécution d'une détection de défaut.

Le modèle tient aussi pour les **fautes d'omission** (le code manquant) : quand l'exécution traverse l'endroit où le code manquant aurait dû être, le compteur ordinal — qui fait partie de l'état — a nécessairement la mauvaise valeur (p. 50).

## Pourquoi ce chapitre porte la mutation

La mutation (ch. 9) est la seule famille de critères du livre qui exige **les quatre** conditions : les critères de graphes n'exigent que la reachability, les critères logiques ajoutent l'infection, et seule la mutation exige la propagation jusqu'à la sortie (p. 318). Le chapitre 2 fournit donc le vocabulaire sans lequel « tuer un mutant » (reachability + infection + propagation) ne veut rien dire.

## Ce que le chapitre ne donne pas

- **Aucun critère quantitatif** : RIPR est qualitatif. « Combien de tests » est laissé aux critères du chapitre 5 et suivants.
- **La revealability est renvoyée au ch. 4** (automatisation) : le livre dit qu'elle sera traitée plus loin, sans la formaliser ici.
