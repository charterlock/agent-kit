# La carte et ses quatre questions

Ce fichier couvre le cœur du livre : ce qu'est une carte d'impact, les quatre questions qui la construisent, et le critère de chaque niveau. Les exemples de la fin (p. 30-33) servent de test : si une carte proposée ne ressemble à aucun des deux, l'un des quatre niveaux est faux.

**Thèse de départ.** Une carte d'impact est « une visualisation du périmètre et des hypothèses sous-jacentes, créée collaborativement par des responsables techniques et métier » (p. 16-17). C'est une mind-map qui grandit pendant une discussion, pas un livrable documentaire. Tom Poppendieck, dans la préface, en donne la meilleure définition : « une carte d'hypothèses qui relient causes et effets » et un outil pour « trouver les bonnes questions », ce qui est plus difficile que trouver de bonnes réponses (p. 4).

**Pourquoi s'y intéresser.** Trois avantages que le livre revendique face aux méthodes voisines (p. 14-15) :

| Avantage | Ce que cela change |
|---|---|
| Collaboration | méthode née dans une agence de design, moins bureaucratique que l'ingénierie des exigences orientée buts ; fait participer métier et technique dans la même salle |
| Hypothèses visibles | les modèles alternatifs ne montrent pas leurs hypothèses ; une carte les rend discutables quand le contexte change |
| Rapidité | un client d'Adzic estimait à plusieurs mois ce qui a été fait en deux jours (p. 15) |

Le livre ajoute la raison de fond : les méthodes de planification courantes soit supposent que le monde ne bouge pas pendant la livraison, soit abandonnent toute vue d'ensemble, ce qui creuse l'écart entre le sponsor et l'équipe (p. 14). La carte visualise la relation dynamique entre le plan et le monde.

## 1. Les quatre questions

| Question | Niveau | Ce qu'on cherche | Ce qu'on refuse |
|---|---|---|---|
| **Why?** | centre | l'objectif business du jalon | une liste de fonctionnalités |
| **Who?** | 1 | les acteurs qui influencent le résultat | « les utilisateurs » |
| **How?** | 2 | le changement de comportement de chaque acteur | une fonctionnalité déguisée |
| **What?** | 3 | les livrables et activités qui soutiennent ces changements | un périmètre complet |

L'ordre n'est pas décoratif : il est l'ordre de la discussion. On ne peut pas classer des livrables sans impacts, ni choisir des impacts sans acteurs, ni choisir des acteurs sans objectif.

## 2. Why? — l'objectif au centre

Le centre répond à « pourquoi faisons-nous cela ? ». Adzic constate que très peu de gens qui livrent connaissent l'objectif business réel : il est parfois dans un document de vision, plus souvent « à l'arrière du cerveau d'un sponsor » (p. 18).

La règle de succès est double :

- **Un objectif se juge sur ce qu'il permet de décider**, pas sur sa formulation. Son but est de permettre à l'organisation de **réévaluer le plan** quand une information nouvelle arrive (p. 19).
- **Un objectif décrit un problème, pas une solution.** « Goals should not be about building products or delivering project scope » ; pas de contrainte de conception dans la définition (p. 19).

Le critère pratique est **SMART** — Specific, Measurable, Action-oriented, Realistic, Timely (p. 19, repris p. 51). Deux exemples donnés : « commencer à vendre au Brésil d'ici mars » et « augmenter la conversion de 20 % en trois mois » (p. 20). Pour un produit commercial, Adzic demande de viser un objectif « avec un lien évident avec l'argent » (p. 20).

Une conséquence souvent oubliée : **réussir, c'est atteindre l'objectif, pas livrer le périmètre**. « Si un jalon livre exactement le périmètre demandé mais rate l'objectif business, c'est un échec » (p. 18-19). Inversement, un périmètre différent qui atteint l'objectif est un succès.

## 3. Who? — les acteurs

Le premier niveau répond à quatre questions (p. 21) : qui peut produire l'effet ? qui peut l'empêcher ? qui consomme le produit ? qui subit l'impact ?

La définition de la qualité qui justifie ce niveau vient de Gerald Weinberg : « la valeur livrée à une personne » (p. 21). Si l'on veut livrer de la valeur, il faut d'abord savoir à qui.

Adzic reprend la typologie d'Alistair Cockburn (p. 22) :

| Type | Définition | Exemple du livre |
|---|---|---|
| Acteur primaire | son but est satisfait par le système | les joueurs d'un jeu |
| Acteur secondaire | il fournit un service | l'équipe anti-fraude |
| Acteur hors scène | il s'intéresse aux comportements sans en bénéficier ni fournir de service | les régulateurs, les décideurs seniors |

**Règle de spécificité.** Éviter les catégories génériques : « les utilisateurs » n'est pas un acteur, parce que des catégories différentes ont des besoins différents et que toutes ne comptent pas pour un jalon donné (p. 22). L'ordre de descente est : **individu précis → persona → rôle ou intitulé de poste → groupe ou département** (p. 22-23). Exemples : « Mike Smith du marketing », « les moins de 18 ans avec un mobile à un concert », « les approbateurs de l'App Store d'Apple » (p. 23).

**Ce que le niveau 1 achète.** Prioriser le travail : satisfaire d'abord les acteurs les plus importants (p. 22). Le livre note que la plupart des modèles d'exigences ignorent complètement ce niveau, puis voient surgir un acteur inconnu au milieu du projet, ou un décideur influent arrêter la livraison (p. 21-22).

## 4. How? — les impacts

Le deuxième niveau met les acteurs dans la perspective de l'objectif. Trois questions (p. 24) : comment le comportement de l'acteur devrait-il changer ? comment peut-il nous aider ? comment peut-il nous bloquer ?

Le livre s'appuie sur deux voisins : Anthony Ulwick — comprendre le **travail** que le client veut accomplir plutôt que ses idées de produit (p. 24) — et Robert Brinkerhoff — viser le **changement désiré** dans ce travail (p. 24).

Les règles de succès (p. 25) :

1. **Ne pas lister tout ce qu'un acteur pourrait vouloir.** Seulement les impacts qui font réellement avancer vers l'objectif central.
2. **Un impact n'est pas une fonctionnalité.** Pas d'idées logicielles à ce niveau : des activités métier.
3. **Montrer un changement, pas un état.** « Vendre des billets » décrit le présent ; « vendre des billets cinq fois plus vite » est un impact.
4. **Inclure les impacts négatifs ou entravants.** Les acteurs importants peuvent aider ou gêner de plusieurs façons.
5. **Après le premier impact d'un acteur, demander quoi d'autre.** Un acteur important peut aider ou gêner de plusieurs façons.

Exemples du livre (p. 26) : « inviter plus d'amis », « acheter des billets sans appeler le centre d'appels », « vendre des billets plus vite ».

**Pourquoi ce niveau porte la priorisation.** La hiérarchie montre clairement qui crée un impact et comment il contribue à l'objectif ; c'est ce qui permet de décider quels impacts servent le mieux l'objectif et d'identifier les risques (p. 25). Adzic insiste ailleurs : les utilisateurs métier décident mieux au niveau 2 qu'au niveau 3 (p. 61, 95).

## 5. What? — les livrables

Le troisième niveau répond à : que pouvons-nous faire, comme organisation ou équipe, pour soutenir les impacts requis ? Ce sont les **livrables, fonctionnalités logicielles et activités organisationnelles** (p. 27).

Le diagnostic du livre est sévère : les plans de livraison sont des listes de courses sans contexte, et sans chaîne de justification livrable → impact → objectif, il est impossible d'argumenter pour ou contre un investissement. Dans les grandes organisations, cela produit un scope creep massif où les fonctionnalités chéries de chacun sont empilées (p. 27).

Les règles de succès (p. 28) :

| Règle | Formulation du livre |
|---|---|
| C'est le niveau le moins important | « Don't try to make it complete from the start » ; l'affiner au fil de la livraison |
| Ce sont des options | ne pas tenir pour acquis que tout sera livré |
| Rester de haut niveau | les niveaux 4 et suivants viennent plus tard (stories, cas d'usage) |
| Penser hors logiciel | publicité, script de centre d'appels, contrat de revente sont des livrables valides |
| Ne jamais viser la carte entière | « find the shortest path through the map to the goal » (p. 29) |

Exemples (p. 29) : « vente de billets en ligne », « page mobile avec formulaire d'achat », « optimiser les scripts du centre d'appels », « signer des contrats de revente ».

**Conséquence sur la qualité.** Si un livrable ne soutient aucun impact, il est un échec même s'il fonctionne techniquement ; il doit être traité comme un problème, amélioré ou retiré (p. 39).

## 6. Deux cartes complètes

### Online gaming (p. 30-31)

| Niveau | Contenu |
|---|---|
| Objectif | augmenter le nombre de joueurs actifs à 1 million |
| Acteurs | les joueurs ; les annonceurs |
| Impacts | recommander les jeux à des amis ; poster sur Facebook ; inviter directement des amis ; publier des publicités (annonceurs) |
| Livrables | invitations semi-automatisées ; expérience plus personnalisée ; niveaux et succès atteints |

L'intérêt pédagogique : plusieurs impacts d'un même acteur sont **groupés** parce qu'ils contribuent au même objectif — on n'a donc pas besoin de tous les soutenir. C'est le mécanisme qui permet de choisir une branche plutôt que de tout construire.

### Financial transaction processing (p. 32-33)

| Niveau | Contenu |
|---|---|
| Objectif | réduire de 10 % le coût de traitement des transactions |
| Hypothèse clé | des opérations IT moins chères produiraient cette économie |
| Acteurs | l'équipe de règlement en Allemagne ; les traders qui créent les ordres |
| Impacts | traiter plus vite les exceptions importantes ; réduire le travail manuel en aval ; créer des ordres demandant moins de travail manuel |
| Livrables | architecture simplifiée et décommissionnement des vieux systèmes à support coûteux (lourds et risqués) ; meilleurs rapports d'exception ; priorisation automatique du travail ; traitement straight-through ; standardisation des codes d'exception saisis par les traders |

Deux leçons que le texte met en avant :

- **Le livrable le moins cher n'est pas logiciel.** Standardiser les codes d'exception et faire saisir les codes au lieu de notes libres est « une tâche métier, pas une tâche de livraison logicielle », potentiellement rapide et peu coûteuse (p. 33).
- **Un livrable peut être une hypothèse coûteuse et risquée.** Changer l'architecture est présenté comme l'option évidente, puis immédiatement relativisé par le coût et le risque ; la carte sert précisément à comparer cette branche avec des branches moins chères.

## 7. Ce que ce fichier ne dit pas

Le livre ne fournit **aucune règle de dessin** (couleurs, formes, outil). Il ne fournit pas non plus de règle pour choisir entre deux acteurs également importants : c'est l'étape 3 du mapping (p. 95-96) qui traite la priorisation, et elle reste une décision de groupe, pas un calcul.
