# Chapitres 3 à 6 — Paradigmes (p. 43-74)

Les trois paradigmes ne sont pas trois façons d'écrire du code. Ce sont trois **interdits**. La programmation structurée retire le `goto` non contraint, l'objet retire les pointeurs de fonction artisanaux, le fonctionnel retire l'affectation. Martin insiste : aucun n'ajoute de pouvoir, chacun impose une discipline « negative in its intent » (p. 45). Cette thèse commande la lecture de toute la partie : une architecture propre est faite de contraintes choisies, pas de liberté accumulée.

Pagination du PDF source (l'exemplaire n'a pas de folio imprimé). Les figures (5.1 à 5.3, 6.1) ne sont pas restituées par l'extraction : elles ne sont décrites qu'à travers le texte qui les entoure.

---

## 1. Vue d'ensemble : trois paradigmes, un seul geste (p. 43-45)

Le chapitre 3 est un tableau de trois lignes. Il ouvre la partie II, qui commence par le code parce que « software architecture begins with the code » (p. 41). Le rappel historique est bref : Turing comprend en 1938 que les programmes sont des données, écrit de vrais programmes en 1945, et la révolution des langages suit — assembleurs à la fin des années 1940, compilateur A0 de Grace Hopper en 1951, Fortran en 1953 (p. 41).

Puis la distinction qui porte tout le reste : les langages sont une révolution, les **paradigmes** en sont une autre, « relatively unrelated to languages » (p. 41). Un paradigme dit quelles structures employer et quand. Il y en a trois, et « there are unlikely to be any others » (p. 41-42).

| Paradigme | Découverte (selon le texte) | Discipline imposée | Page |
|---|---|---|---|
| Structuré | Dijkstra, 1968 | Transfert **direct** de contrôle | 43-44 |
| Orienté objet | Dahl et Nygaard, 1966 | Transfert **indirect** de contrôle | 44 |
| Fonctionnel | Church, 1936 ; LISP 1958 | **Affectation** | 44 |

Les trois définitions du livre, à retenir mot pour mot :

> Structured programming imposes discipline on direct transfer of control. (p. 44)

> Object-oriented programming imposes discipline on indirect transfer of control. (p. 44)

> Functional programming imposes discipline upon assignment. (p. 44)

**Le raisonnement de la page 45** est le cœur du chapitre :

1. Chaque paradigme **retire** des capacités ; aucun n'en ajoute.
2. Ils sont négatifs par intention : ils disent ce qu'il ne faut **pas** faire.
3. Ensemble, ils retirent trois choses : les `goto`, les pointeurs de fonction, l'affectation.
4. « Is there anything left to take away? Probably not. » (p. 45).
5. Ils ont tous été découverts dans la décennie 1958-1968 ; rien de nouveau depuis.

**Tension interne à signaler** : le même texte date le λ-calcul de 1936 et affirme que les trois paradigmes ont été découverts entre 1958 et 1968. La date de 1936 est celle de l'invention mathématique ; la décennie citée est celle de leur **adoption** comme paradigmes de programmation. Le livre ne fait pas la distinction explicitement — ne pas la lui prêter.

**Conclusion du chapitre 3** (p. 45) : le polymorphisme sert à franchir les frontières architecturales, le fonctionnel à discipliner la place et l'accès aux données, le structuré à fonder les algorithmes des modules. Les trois correspondent aux trois grands soucis de l'architecture : fonction, séparation des composants, gestion des données.

---

## 2. Programmation structurée : prouver, puis tester (p. 46-51)

### Le problème de départ

Dijkstra, premier programmeur des Pays-Bas en 1952, travaille à l'époque des tubes à vide, des bandes perforées et d'un cycle édition/compilation/test de plusieurs heures ou jours (p. 47). Son constat : « programming is hard » (p. 47), et les programmeurs ne le font pas bien. Un programme un peu complexe contient trop de détails pour un cerveau ; un seul détail négligé produit un programme qui **semble** marcher et échoue étrangement.

Détail biographique que Martin utilise comme argument : en 1957, les autorités néerlandaises refusent d'inscrire « programmeur » comme profession sur l'acte de mariage, faute d'avoir jamais entendu ce mot ; Dijkstra déclare « physicien théorique » (p. 47). La profession n'avait pas encore de discipline reconnue.

### Le projet : une hiérarchie euclidienne

La solution envisagée est la **preuve** mathématique : un enchaînement de postulats, théorèmes, corollaires et lemmes, où le programmeur réutilise des structures prouvées et assemble le reste en le prouvant lui-même (p. 47).

En cherchant comment prouver des algorithmes simples, Dijkstra découvre que **certains** `goto` empêchent la décomposition récursive d'un module en unités plus petites — donc interdisent le diviser-pour-régner nécessaire à une preuve raisonnable (p. 47). Les autres usages du `goto` correspondent à la sélection et à l'itération (`if/then/else`, `do/while`) et, eux, se laissent subdiviser en unités prouvables (p. 48).

### Böhm-Jacopini : la coïncidence fondatrice

Deux ans plus tôt, Böhm et Jacopini ont prouvé que tout programme se construit avec trois structures : **séquence, sélection, itération** (p. 48). Le concours est remarquable : les structures qui rendent un module prouvable sont exactement l'ensemble minimal à partir duquel tout programme se construit. « Thus structured programming was born. » (p. 48).

Les techniques de preuve, telles que le livre les décrit :

| Structure | Méthode | Page |
|---|---|---|
| Séquence | Énumération : tracer les entrées vers les sorties | 48 |
| Sélection | Énumération de chaque chemin ; les deux doivent produire un résultat correct | 48 |
| Itération | Induction : cas 1 par énumération, puis N ⇒ N+1, plus les critères d'entrée et de sortie | 48 |

Le coût est explicite : ces preuves sont « laborious and complex » (p. 48).

### La lettre de 1968

En mars 1968, Dijkstra publie dans *CACM* « Go To Statement Considered Harmful ». La bataille dure environ dix ans, par courrier interposé (p. 48-49). Elle s'arrête parce que Dijkstra a gagné : le `goto` recule à mesure que les langages évoluent, jusqu'à disparaître. LISP, lui, ne l'a jamais eu (p. 49).

Nuance que le livre prend soin d'ajouter : les `break` nommés de Java ou les exceptions ne sont pas des équivalents du `goto` ; ce ne sont pas des transferts totalement non restreints, et les langages qui conservent le mot-clé limitent souvent la cible à la fonction courante (p. 49).

### Décomposition fonctionnelle

La conséquence pratique est la **décomposition fonctionnelle** : un énoncé de problème se découpe en fonctions de haut niveau, elles-mêmes découpées, jusqu'à des unités prouvables, chacune exprimable avec les trois structures (p. 49). L'analyse et la conception structurées des années 1970-1980 (Yourdon, Constantine, DeMarco, Page-Jones) en dérivent (p. 49).

### L'échec des preuves, et le sauvetage par la science

« But the proofs never came. » (p. 50). La hiérarchie euclidienne n'a jamais été construite ; les programmeurs n'ont jamais vu le bénéfice de prouver formellement chaque fonction. Le rêve s'éteint.

Le remplacement est la méthode scientifique, qui ne prouve pas mais **réfute** :

> Science does not work by proving statements true, but rather by proving statements false. (p. 50)

Une loi physique est falsifiable et non prouvable : on parie sa vie sur `F = ma` sans jamais la démontrer. De même, un test peut prouver qu'un programme est incorrect, jamais qu'il est correct — c'est la citation de Dijkstra que Martin reprend :

> Testing shows the presence, not the absence, of bugs. (p. 51)

D'où la thèse : le développement logiciel n'est pas une activité mathématique, il est **comme une science** (p. 51). Et la restriction structurée garde tout son sens : seuls les programmes **prouvables** peuvent être déclarés corrects par échec de réfutation. Un programme non décomposable à cause de `goto` non contraints ne peut être déclaré correct, quel que soit le nombre de tests.

**Conclusion du chapitre 4** (p. 51) : ce qui rend la programmation structurée précieuse aujourd'hui, c'est la capacité à produire des **unités falsifiables**. La décomposition fonctionnelle reste une bonne pratique, y compris au niveau architectural : les architectes définissent des modules, composants et services facilement testables, avec des disciplines restrictives analogues mais à un niveau supérieur.

---

## 3. Programmation orientée objet : trois promesses, une seule tenue (p. 52-64)

Martin commence par écarter deux définitions courantes :

- « The combination of data and function » (p. 52) : elle impliquerait que `o.f()` diffère de `f(o)`, ce qu'il juge « absurde » — on passait des structures à des fonctions bien avant 1966.
- « A way to model the real world » (p. 52) : « an evasive answer at best » (p. 52) ; elle ne dit pas ce qu'est l'OO.

Reste le trio magique : encapsulation, héritage, polymorphisme. Le chapitre les note un par un.

### Encapsulation : zéro point

Le C faisait mieux que l'objet. Avec une déclaration anticipée dans un en-tête et l'implémentation dans un fichier séparé, l'utilisateur n'a **aucune** connaissance de la structure ni des fonctions :

> This is perfect encapsulation—in a non-OO language. (p. 54)

C++ casse cela pour une raison technique : le compilateur a besoin de connaître la taille des instances de chaque classe (note 1, p. 64), donc les membres doivent figurer dans l'en-tête. Le client sait que `x` et `y` existent ; renommer un membre force la recompilation du fichier d'implémentation. « Encapsulation has been broken. » (p. 55). Les mots-clés `public`, `private`, `protected` sont décrits comme « a hack » rendu nécessaire par cette contrainte (p. 55). Java et C# suppriment la séparation en-tête/implémentation et affaiblissent encore l'encapsulation : on ne peut plus séparer déclaration et définition.

Le livre va plus loin : beaucoup de langages OO — Smalltalk, Python, JavaScript, Lua, Ruby (note 2, p. 64) — n'appliquent que peu ou pas l'encapsulation. Conclusion nuancée : l'OO dépend de la bonne conduite des programmeurs, pas d'une barrière vérifiée par la machine.

**Point de méthode** : l'argument n'est pas « l'encapsulation est inutile ». Il est « l'encapsulation n'est pas ce que l'OO a apporté ». Un agent qui cite l'encapsulation comme bénéfice de l'objet se trompe de chapitre.

### Héritage : un demi-point

L'héritage est « simply the redeclaration of a group of variables and functions within an enclosing scope » (p. 56). Les programmeurs C le faisaient à la main : une structure `NamedPoint` dont les deux premiers champs reprennent l'ordre de `Point` peut se faire passer pour `Point` par conversion de pointeur. C'est exactement ainsi que C++ implémente l'héritage simple (p. 57).

Différences réelles : la conversion est explicite en C, implicite en objet ; l'héritage multiple est beaucoup plus difficile à contrefaire. Bilan du livre : « no point to OO for encapsulation, and perhaps a half-point for inheritance » (p. 57).

### Polymorphisme : le point décisif

Le polymorphisme existait avant l'objet. `getchar()` et `putchar()` se comportent différemment selon le périphérique derrière `STDIN` et `STDOUT` (p. 58). Le mécanisme est simple : la structure `FILE` contient cinq pointeurs de fonction — `open`, `close`, `read`, `write`, `seek` — et chaque pilote remplit cette structure avec ses adresses (p. 58-59). `getchar()` se réduit à `STDIN->read()`.

En C++, chaque fonction virtuelle a une entrée dans une `vtable` ; les constructeurs des dérivés y chargent leurs versions (p. 59). La conclusion est nette :

> polymorphism is an application of pointers to functions (p. 59)

Donc « OO has provided nothing new » (p. 59) — corrigé aussitôt : l'OO n'a pas inventé le polymorphisme, il l'a rendu **sûr et commode**. Le problème des pointeurs de fonction est qu'ils reposent sur des conventions manuelles : initialiser, appeler à travers, partout. Un oubli produit un bug très difficile à traquer (p. 60). L'OO supprime ces conventions, donc ces dangers, et permet de conclure : « OO imposes discipline on indirect transfer of control » (p. 60).

### Le pouvoir du polymorphisme : le plugin

Le programme `copy` n'a besoin d'**aucune** modification pour lire un nouveau périphérique, pas même d'une recompilation : son code source ne dépend pas de celui des pilotes (p. 60). Les périphériques sont devenus des plugins.

L'histoire justifie le design : dans les années 1950, les programmes dépendaient des cartes perforées ; quand les clients sont passés aux bandes magnétiques, il fallait réécrire de grandes parties. L'architecture à plugins a été inventée pour l'indépendance vis-à-vis des périphériques et équipe presque tous les systèmes d'exploitation depuis (p. 60-61). Mais les programmeurs ne l'ont pas étendue à leurs propres programmes, parce que les pointeurs de fonction étaient dangereux.

> OO allows the plugin architecture to be used anywhere, for anything. (p. 61)

### Inversion de dépendance

Avant le polymorphisme sûr, l'arbre d'appels imposait la structure : `main` appelait du haut niveau, qui appelait du milieu, qui appelait du bas ; les dépendances du code source suivaient le flux de contrôle (p. 61). Pour appeler, il fallait nommer le module appelé — `#include`, `import`, `using`. L'architecte n'avait presque aucune option.

Avec le polymorphisme, une interface s'intercale : `HL1` appelle `F()` de `ML1` **à travers** une interface. À l'exécution, l'interface n'existe pas (p. 62). Mais la dépendance de code source entre `ML1` et l'interface pointe dans le sens inverse du flux de contrôle (p. 62). C'est l'**inversion de dépendance**, et sa portée est absolue :

> any source code dependency, no matter where it is, can be inverted (p. 62)

L'architecte contrôle donc la direction de **toutes** les dépendances source, sans être contraint de les aligner sur le flux d'exécution.

**Conséquence concrète** (p. 63) : réarranger les dépendances pour que la base de données et l'interface utilisateur dépendent des règles métier, et non l'inverse. Les règles métier ne mentionnent ni l'UI ni la base ; les trois se compilent en unités de déploiement séparées (jar, DLL, Gem). D'où deux propriétés nommées :

- **independent deployability** : modifier un composant ne redeploie que lui ;
- **independent developability** : des équipes différentes peuvent développer les composants séparément.

**Définition finale du chapitre 5** (p. 63) : pour l'architecte, l'OO est la capacité, par le polymorphisme, d'obtenir un contrôle absolu sur chaque dépendance source du système, et donc de bâtir une architecture à plugins où les politiques de haut niveau ignorent les détails de bas niveau.

---

## 4. Programmation fonctionnelle : retirer l'affectation (p. 65-71)

Le chapitre part d'un exemple, pas d'une théorie. Afficher les carrés des 25 premiers entiers :

- en Java, une boucle `for` avec un compteur `i` mutable (p. 66) ;
- en Clojure, une composition de `range`, `map`, `take`, `println` (p. 66).

Le point n'est pas la concision mais l'absence de variable mutée : dans la version Clojure, `x` est initialisé et jamais modifié. Les listes infinies ne sont créées que jusqu'au 25e élément, parce que rien n'est évalué avant d'être accédé (p. 67).

> Variables in functional languages do not vary. (p. 67)

### Pourquoi cela concerne l'architecte

La réponse est d'une simplicité brutale : toutes les conditions de course, les interblocages et les problèmes de mise à jour concurrente viennent des variables mutables (p. 67). Sans variable mise à jour, pas de course ; sans verrou mutable, pas d'interblocage.

L'immutabilité n'est practicable qu'avec un stockage et une vitesse infinis. Sinon, il faut des compromis — et c'est là que le chapitre devient architectural.

### Ségrégation de la mutabilité

Le compromis standard : séparer l'application, ou les services, en composants **mutables** et **immutables** (p. 68). Les composants immutables travaillent de façon purement fonctionnelle ; ils communiquent avec des composants qui autorisent la mutation. Comme la mutation expose à tous les problèmes de concurrence, on protège les variables par une **mémoire transactionnelle**, qui traite les variables comme une base traite les enregistrements sur disque (p. 68).

L'exemple donné est l'`atom` de Clojure et `swap!`, qui applique un algorithme *compare and swap* avec reprise en cas de conflit (p. 68-69). Limite reconnue : l'`atom` suffit aux applications simples, pas aux mises à jour concurrentes de plusieurs variables dépendantes ; il faut alors des mécanismes plus élaborés (p. 69).

La règle d'architecte est un gradient, pas un dogme : pousser autant de traitement que possible dans les composants immutables, et faire sortir autant de code que possible de ceux qui doivent muter (p. 69).

### Event sourcing

Le raisonnement procède par l'absurde. Une banque stocke des soldes et les mute à chaque dépôt ou retrait. Variante : ne stocker que les transactions, et recalculer le solde en additionnant depuis l'origine (p. 69-70). Cela semble absurde — stockage et calcul croîtraient sans borne — mais seulement si l'on exige que le procédé marche **éternellement** (p. 70).

Or le stockage hors ligne croît au point que des téraoctets sont devenus peu de chose. On peut donc stocker les transactions, avec des raccourcis : enregistrer l'état à minuit, puis ne recalculer que depuis minuit (p. 70).

La conséquence architecturale est double :

1. **Rien n'est supprimé ni mis à jour** dans un tel magasin : les applications ne sont plus CRUD mais **CR** (p. 70).
2. Faute de mise à jour et de suppression, **aucun problème de mise à jour concurrente** ne peut survenir.

Avec assez de stockage et de puissance, une application peut être entièrement immutable, donc « entirely functional » (p. 70). L'analogie finale rend le procédé familier : c'est exactement ainsi que fonctionne un système de gestion de versions.

---

## 5. Conclusion de partie : ce qu'on a appris à ne pas faire (p. 71)

| Paradigme | Formulation du livre | Page |
|---|---|---|
| Structuré | Discipline imposée au transfert direct de contrôle | 71 |
| Orienté objet | Discipline imposée au transfert indirect de contrôle | 71 |
| Fonctionnel | Discipline imposée à l'affectation de variable | 71 |

« Each of these three paradigms has taken something away from us » (p. 71). Aucun n'a accru la puissance ou les capacités. Le bilan de cinquante ans est un savoir négatif :

> What we have learned over the last half-century is what not to do. (p. 71)

D'où le constat inconfortable : le logiciel n'est pas une technologie qui progresse vite. Les règles sont les mêmes qu'en 1946, quand Turing écrivit le premier code exécuté sur un ordinateur électronique. Les outils et le matériel ont changé, l'essence non (p. 71). Et la définition finale, qui est aussi une liste de ce dont dispose un architecte :

> sequence, selection, iteration, and indirection. Nothing more. Nothing less. (p. 71)

Note de périmètre : les pages 72-74 ouvrent la partie III et résument SOLID (SRP, OCP, LSP, ISP, DIP) sans les développer. Elles ne sont pas traitées ici.

---

## Tableau de synthèse — paradigme | retrait | conséquence architecturale

| Paradigme | Ce qu'il retire au programmeur | Conséquence architecturale | Page |
|---|---|---|---|
| Structuré | Le `goto` non contraint | Modules décomposables en unités falsifiables ; décomposition fonctionnelle à tous les niveaux | 44, 48, 51 |
| Orienté objet | Les pointeurs de fonction artisanaux | Contrôle absolu de la direction des dépendances source ; architecture à plugins ; déploiement et développement indépendants | 44, 60-63 |
| Fonctionnel | L'affectation de variable | Discipline sur la place et l'accès aux données ; composants immutables, mutabilité ségréguée, event sourcing | 44, 67-70 |

---

## Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| L'OO est justifié par l'encapsulation | Le C l'avait parfaitement ; C++ l'a cassée | 54-55 |
| L'héritage est présenté comme le gain principal de l'objet | Un demi-point, au mieux | 57 |
| Un diagramme de classes tient lieu d'architecture | L'objet ne vaut que par le polymorphisme et l'inversion | 62-63 |
| `private` est traité comme une frontière de sécurité | C'est un contournement technique, peu ou pas appliqué partout | 55 |
| Les règles métier importent l'UI ou le schéma de base | Les dépendances source n'ont pas été inversées | 63 |
| Le `goto` est remplacé par des exceptions ou des `break` nommés pour la même souplesse | Ce ne sont pas des transferts non restreints | 49 |
| Une fonction géante à sauts multiples | Non décomposable, donc non falsifiable | 47-48, 51 |
| Les tests sont censés prouver que le code est correct | Ils ne prouvent que l'incorrection | 51 |
| Chaque état est protégé par un verrou supplémentaire | La cause est la variable mutable, pas le verrou | 67 |
| Personne ne peut expliquer comment l'état courant a été atteint | Stocker les transactions, pas seulement l'état | 70 |
| On attend un quatrième paradigme | Il n'y a plus rien à retirer | 45 |

## Ce que le livre interdit

- Définir l'OO par l'encapsulation ou par le « modelage du monde réel » (p. 52-55).
- Compter l'encapsulation comme un apport de l'objet, ou l'héritage comme son apport principal (p. 54-57).
- Écrire un `goto` non contraint, ou présenter une exception comme son équivalent (p. 48-49).
- Affirmer qu'un test prouve l'absence de bugs (p. 51).
- Laisser une dépendance source suivre le flux de contrôle quand elle pourrait être inversée (p. 61-62).
- Faire dépendre les règles métier de l'interface ou de la base de données (p. 63).
- Utiliser des pointeurs de fonction artisanaux là où le langage offre un polymorphisme sûr (p. 60).
- Traiter la mutabilité comme inévitable : la ségrégation est le compromis, pas la permission (p. 67-69).
- Attendre un nouveau paradigme qui ajouterait des capacités (p. 45).
- Confondre l'adoption d'un paradigme avec son invention mathématique (p. 44-45).
