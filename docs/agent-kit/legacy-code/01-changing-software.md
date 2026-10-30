# Chapitres 1 et 2 — Changer du logiciel, travailler avec le feedback (p. 3-20)

Deux chapitres de cadre. Le premier répond à « qu'est-ce qu'un changement, et pourquoi est-ce risqué ? » ; le second à « comment savoir qu'on ne casse rien ? ». La réponse du second tient en un mot — les tests — mais le livre met dix-huit pages à montrer pourquoi la version habituelle (le test système de fin de cycle) ne suffit pas.

## 1. Quatre raisons de changer, et une seule chose qui compte

Feathers ramène tous les changements à quatre (p. 4) :

1. **Ajouter une fonctionnalité**
2. **Corriger un bug**
3. **Améliorer le design**
4. **Optimiser l'usage d'une ressource**

La distinction entre fonctionnalité et bug est une distinction **comptable**, pas technique : elle sert à facturer et à remplir des indicateurs qualité (p. 4). Techniquement, la seule distinction qui compte est celle-ci : **ajoute-t-on du comportement, ou en change-t-on ?** (p. 4).

### Ce qui change, ce qui est préservé

Feathers croise les quatre raisons avec trois dimensions — structure, fonctionnalité, usage des ressources — et obtient un tableau qui vaut d'être retenu (p. 6) :

| Changement | Structure | Fonctionnalité | Usage des ressources |
|---|---|---|---|
| Ajouter une fonctionnalité | change | change (nouvelle) | — |
| Corriger un bug | change | change (petite) | — |
| Refactorer | change | **invariante** | — |
| Optimiser | — | **invariante** | change |

La lecture utile est verticale : **refactorer et optimiser sont les deux seuls changements qui tiennent la fonctionnalité invariante**. Ils ne diffèrent que par ce qu'ils font varier — la structure pour l'un, une ressource pour l'autre (p. 6). Tout le reste est un changement de comportement, même petit.

Corollaire souvent oublié : **ajouter une méthode ne change pas le comportement tant que personne ne l'appelle** (p. 5). Le comportement change quand un appelant, une interface ou une configuration entre en jeu. C'est pourquoi « j'ai seulement ajouté du code » n'est pas une preuve d'innocuité.

### La définition du refactoring, et sa différence avec le nettoyage

« The act of improving design without changing its behavior is called refactoring » (p. 5). Ce qui distingue le refactoring du simple nettoyage, c'est le **rythme et la preuve** : une série de petites modifications structurelles, soutenues par des tests, pas un reformatage massif ni une réécriture de morceaux (p. 5).

L'optimisation suit la même logique, avec un autre objectif : garder la fonctionnalité exactement identique et changer le temps ou la mémoire consommés (p. 6). Les deux opérations sont donc plus proches l'une de l'autre qu'elles ne le sont d'un ajout de fonctionnalité — ce qui explique pourquoi elles exigent le même filet.

### L'encadré à retenir

> « Behavior is the most important thing about software. It is what users depend on. Users like it when we add behavior (provided it is what they really wanted), but if we change or remove behavior they depend on (introduce bugs), they stop trusting us. » (p. 4)

## 2. Le vrai problème : préserver ce qu'on ne change pas

« Preserving existing behavior is one of the largest challenges in software development » (p. 7). Le volume de comportement à préserver est énorme, mais ce n'est pas le pire. Le pire est qu'**on ne sait pas quelle part de ce comportement est en jeu** quand on touche au code (p. 7).

D'où les trois questions qui structurent tout le livre (p. 8) :

1. **Quels changements devons-nous faire ?**
2. **Comment saurons-nous que nous les avons faits correctement ?**
3. **Comment saurons-nous que nous n'avons rien cassé d'autre ?**

Un agent qui ne répond qu'à la première question ne fait pas du legacy code : il parie.

### La stratégie conservatrice est un piège

La réaction spontanée d'une équipe est de **minimiser le nombre de changements** : « if it's not broke, don't fix it », ou plus insidieusement, « je vais mettre les lignes ici plutôt que créer une méthode, ça fait moins d'édition, c'est plus sûr » (p. 8).

Feathers retourne l'argument : en évitant de créer des classes et des méthodes, **les existantes grossissent et deviennent plus difficiles à comprendre** (p. 8). Et l'évitement a trois conséquences en chaîne :

- on **rouille** : découper une grosse classe devient un exploit si on ne le fait jamais ;
- on **perd le calme** : dans un bon système, après l'apprentissage de la zone, on est confiant ; dans un mauvais, le passage à l'édition ressemble à « jumping off a cliff to avoid a tiger » (p. 8) ;
- on installe la **peur**, qui empire chaque jour et dont l'équipe ne mesure l'ampleur qu'une fois qu'elle a de meilleures techniques (p. 8).

« Try harder » n'est pas une alternative : plus de temps et plus d'inspection ne disent toujours pas si le résultat est correct (p. 8).

## 3. Edit and Pray contre Cover and Modify

Deux façons de changer un système (p. 9).

**Edit and Pray** — la pratique standard, dit Feathers. On planifie soigneusement, on comprend le code, on édite, puis on lance le système et on « farfouille » pour voir si rien n'a cassé (p. 9). Le poking around est essentiel : c'est là qu'on espère rattraper les dégâts.

Le problème n'est pas le soin, c'est le **strument**. « I don't think any of us would choose a surgeon who operated with a butter knife just because he worked with care » (p. 9). La sécurité n'est pas une fonction du soin ; c'est une fonction de l'outil et de la technique.

**Cover and Modify** — on travaille avec un filet. « Covering software means covering it with tests » (p. 9). Avec un bon jeu de tests autour d'un morceau de code, on découvre très vite si un effet est bon ou mauvais. Le soin reste, mais il est **informé**.

### Tester pour montrer le bon fonctionnement, ou pour détecter le changement

Le livre distingue deux usages des tests (p. 10) :

- **testing to attempt to show correctness** : vérifier que le logiciel répond à une spécification. C'est le usage traditionnel, avec une boucle longue — des semaines ou des mois avant le retour.
- **testing to detect change** : vérifier que le comportement connu n'a pas bougé. C'est le *regression testing*, et c'est celui qui sert à changer.

L'image du livre est celle de l'**étau** : « When we have tests that detect change, it is like having a vise around our code » (p. 10). Le comportement est fixé ; on ne change qu'une pièce à la fois.

### Le problème du test système : il arrive trop tard

Le livre oppose deux scénarios (p. 10-11).

*Scénario A* — la modification est faite, les tests de régression tournent la nuit, un appel le lendemain apprend que `AE1021` et `AE1029` ont échoué. Impossible de savoir si c'est nous ou un collègue.

*Scénario B* — vingt tests unitaires existent, ils passent en quelques secondes. On refactore, on casse une condition, **un test échoue et on récupère en une minute**. On ajoute les tests du nouveau comportement.

La question qui tranche : « Do you want your feedback in a minute or overnight? » (p. 11).

Le test de régression n'est pas mauvais — il est **mal placé**. « It pays to do it at a finer-grained level » (p. 11). C'est le niveau local qui donne le feedback utilisable pendant qu'on édite.

## 4. Ce qu'est un test unitaire — et ce qu'il n'est pas

La définition du livre est opérationnelle, pas taxinomique. Deux qualités suffisent (p. 13) :

1. **Il tourne vite.**
2. **Il aide à localiser le problème.**

D'où la formule : « A unit test that takes 1/10th of a second to run is a slow unit test » (p. 13). Le calcul est explicite : 3 000 classes × 10 tests × 0,1 s ≈ une heure d'attente ; à 0,01 s, cinq à dix minutes, ce qui devient supportable toutes les deux heures (p. 13-14).

Et la liste négative, qui est la plus utile en revue (p. 14) :

> A test is not a unit test if:
> 1. It talks to a database.
> 2. It communicates across a network.
> 3. It touches the file system.
> 4. You have to do special things to your environment (such as editing configuration files) to run it.

Ces tests ne sont pas mauvais — ils sont souvent nécessaires. Mais il faut pouvoir les **séparer** des vrais tests unitaires pour garder un jeu rapide (p. 14).

Les tests de plus haut niveau ont leur place : ils fixent le comportement d'un ensemble de classes et rendent souvent les tests unitaires plus faciles à écrire ensuite (p. 14). La hiérarchie n'est pas une substitution.

### Pourquoi les gros tests ne suffisent pas

Trois défauts, énoncés au chapitre 2 (p. 12-13) :

| Défaut | Conséquence |
|---|---|
| **Localisation de l'erreur** | plus le test est loin de ce qu'il teste, plus il faut de travail pour trouver où ça a cassé |
| **Temps d'exécution** | les gros tests sont lents, donc on finit par ne plus les lancer |
| **Couverture** | le lien entre un morceau de code et les valeurs qui l'exercent est difficile à voir ; ajouter du code demande beaucoup de travail pour le couvrir |

Le test unitaire remplit les trous : on teste des morceaux indépendamment, on groupe les tests, on localise vite (p. 13).

## 5. Le dilemme du legacy code

C'est la phrase qui donne son nom au problème central du livre (p. 16) :

> **The Legacy Code Dilemma** — When we change code, we should have tests in place. To put tests in place, we often have to change code.

Le cercle est réel. On ne peut pas tester sans avoir cassé la dépendance ; on ne peut pas casser la dépendance sans avoir de test. Le livre ne le résout pas par un principe : il le résout par des **techniques conservatrices**, faites sans tests, dont le risque est borné (p. 17).

L'exemple du chapitre 2 est instructif. `InvoiceUpdateResponder` prend un `DBConnection` réel et un `InvoiceUpdateServlet` dans son constructeur (p. 15). Pour le tester, il faut :

- remplacer le servlet par la seule information dont le responder a besoin — la liste des identifiants de factures (`Primitivize Parameter`, p. 385) ;
- remplacer `DBConnection` par une interface `IDBConnection` (`Extract Interface`, p. 362).

Ces deux refactorings sont faits **sans tests**, donc « very conservatively » (p. 17). Ils laissent parfois une cicatrice : un paramètre qui n'a pas d'usage en production, une classe découpée bizarrement (p. 17). C'est acceptable si le risque est faible, et le risque est faible parce que le pas est petit.

> « Dependency is one of the most critical problems in software development. Much legacy code work involves breaking dependencies so that change can be easier. » (p. 16)

## 6. L'algorithme de changement du legacy code

Le cœur opératoire du livre tient en cinq étapes (p. 18) :

1. **Identify change points.** Où faut-il modifier le code ?
2. **Find test points.** Où peut-on détecter l'effet de la modification ?
3. **Break dependencies.** Que faut-il casser pour pouvoir tester ?
4. **Write tests.** Quels tests caractérisent le comportement actuel ?
5. **Make changes and refactor.** Changer, puis nettoyer sous la protection des tests.

Ce n'est pas une recette linéaire : c'est un **ordre de priorité**. On ne commence pas par écrire des tests « en général » ; on part du point de changement, on cherche où l'effet est visible, et on casse seulement ce qui bloque.

### L'objectif quotidien

> « The day-to-day goal in legacy code is to make changes, but not just any changes. We want to make functional changes that deliver value while bringing more of the system under test. » (p. 18)

Chaque épisode de programmation doit laisser **deux choses** : la fonctionnalité et ses tests. Pas l'une ou l'autre.

L'image qui suit est celle des îles : les zones testées émergent comme des îles, le travail y devient plus facile, les îles deviennent des continents (p. 18). C'est une métaphore de progression, pas de couverture globale.

### Ce que chaque étape demande

| Étape | Question | Où aller |
|---|---|---|
| 1. Change points | Mon design est-il assez compris pour que je sache où changer ? | ch. 16-17 (non distillés) |
| 2. Test points | Où l'effet est-il détectable ? | `05` (effects, interception points, pinch points) |
| 3. Break dependencies | Comment instancier ou exécuter ce code ? | `04` (cas) et `06` (catalogue) |
| 4. Write tests | Quel comportement caractériser ? | `05` (characterization tests) |
| 5. Change and refactor | Comment ajouter du code testé ? | `03` (Sprout, Wrap, safe editing) |

### La cicatrice

L'image médicale revient, et elle est importante pour un agent qui hésite à casser une dépendance « proprement » (p. 18) :

> « When you break dependencies in legacy code, you often have to suspend your sense of aesthetics a bit. Some dependencies break cleanly; others end up looking less than ideal from a design point of view. They are like the incision points in surgery: There might be a scar left in your code after your work, but everything beneath it can get better. »

La règle qui en découle : **le premier pas peut être laid, il ne doit pas être faux**. La propreté vient après, quand les tests permettent de refactorer.

## 7. Les trois erreurs que ce chapitre interdit

| Erreur | Pourquoi elle est refusée | Page |
|---|---|---|
| « Je minimise les changements pour réduire le risque » | Les classes existantes grossissent, deviennent incompréhensibles, et l'équipe rouille | 8 |
| « J'ai ajouté une méthode, donc je n'ai rien changé » | Le comportement ne change que si quelqu'un appelle — mais l'appel, l'interface ou la config compte aussi | 5 |
| « Les tests de régression passeront cette nuit, on verra bien » | Le feedback arrive trop tard pour localiser ; il faut des tests locaux qui tournent en secondes | 10-11 |

## 8. Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| On ne peut pas nommer ce qui est préservé | On ne peut pas prouver la préservation ; c'est le risque maximal | 7 |
| Le seul test est un test système | Feedback en heures ou en jours, localisation impossible | 10-11 |
| Un test unitaire touche la base, le réseau ou le disque | Ce n'est pas un test unitaire ; il faut le séparer | 14 |
| Un test prend 1/10 s | C'est un test lent ; le calcul du livre le montre | 13 |
| « On verra après la livraison pour les tests » | Le retour en arrière n'a pas lieu ; c'est un problème de moral autant que de technique | 58-59 |
| Le diff ajoute une méthode et modifie un appelant | Deux changements : structure et comportement. À séparer | 5 |
