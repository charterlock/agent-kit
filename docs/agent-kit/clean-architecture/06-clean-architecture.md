# Chapitres 20 à 25 — La Clean Architecture (p. 185-218)

Tout le modèle tient sur une phrase, et cette phrase est une interdiction : le code des cercles intérieurs ne doit rien savoir des cercles extérieurs. Le reste — Entités, cas d'usage, adaptateurs, présentateurs, frontières partielles — n'est que l'application obstinée de cette règle, et l'inventaire de ce qu'elle coûte.

> « Source code dependencies must point only inward, toward higher-level policies. » (p. 197)

Ce digest suit l'ordre du livre : définir les règles métier (ch. 20), exiger qu'elles crient leur usage (ch. 21), poser les cercles et la règle (ch. 22), rendre les frontières testables (ch. 23), les réaliser à moitié quand c'est rationnel (ch. 24), et reconnaître qu'elles sont partout (ch. 25).

---

## 1. Règles métier : Entités et cas d'usage (p. 185-190)

### La définition stricte

> « Strictly speaking, business rules are rules or procedures that make or save the business money. » (p. 185)

La précision qui suit est plus exigeante encore : ces règles feraient ou économiseraient de l'argent **même sans ordinateur**, même exécutées à la main. Un taux d'intérêt de N % est une règle métier, que le calcul soit fait par un programme ou par un employé avec un boulier.

On distingue alors :

| Terme | Définition | Exemple |
|---|---|---|
| **Critical Business Rules** | règles critiques pour l'entreprise, existant sans système | intérêt d'un prêt, inventaire |
| **Critical Business Data** | données nécessaires à ces règles, existant sans système | solde, taux, échéancier |
| **Entity** | objet qui réunit les deux dans un module unique et séparé | `Loan` |

### ENTITIES

Une Entité « embodies a small set of critical business rules operating on Critical Business Data » (p. 186). Elle contient les données ou y accède très facilement ; son interface est faite des fonctions qui implémentent les règles. L'exemple du livre : une classe `Loan` avec trois données critiques et trois règles à son interface.

La propriété qui compte n'est pas l'élégance, c'est l'isolement : « This class stands alone as a representative of the business. » Elle est sans base de données, sans interface utilisateur, sans framework tiers ; elle pourrait servir l'entreprise dans n'importe quel système, quel que soit le mode de présentation ou de stockage.

> « The Entity is pure business and nothing else. » (p. 187)

Deux précisions désamorcent deux contresens fréquents. D'abord, le mot « classe » ne doit pas inquiéter : aucune obligation d'utiliser un langage objet. Il suffit de lier données et règles critiques dans un module logiciel unique et séparé. Ensuite, « pure » ne veut pas dire « sans comportement » : l'Entité est précisément l'endroit où le comportement métier le plus général réside.

### USE CASES

Toutes les règles ne sont pas aussi pures. Certaines ne font gagner de l'argent qu'en définissant et contraignant le fonctionnement d'un système **automatisé** ; elles n'auraient aucun sens dans un environnement manuel (p. 187).

L'exemple est un parcours de prêt bancaire : la banque exige que les informations de contact soient saisies et validées, et que le score de crédit soit ≥ 500, avant d'atteindre l'écran d'estimation des mensualités. C'est un cas d'usage : la description d'une manière d'utiliser le système automatisé — entrées fournies, sorties rendues, étapes de traitement.

| | Entité | Cas d'usage |
|---|---|---|
| Portée | entreprise, plusieurs applications | une seule application |
| Nature des règles | Critical Business Rules | règles **spécifiques à l'application** |
| Distance aux IO | la plus grande | plus proche des entrées-sorties |
| Dépendance | ne connaît pas les cas d'usage | dépend des Entités |
| Page | 186-189 | 187-189 |

Un cas d'usage ne décrit **pas** l'interface : il indique informellement les données qui entrent et sortent, rien de plus. Impossible, à sa lecture, de dire si l'application est web, client lourd, console ou pur service. « How the data gets in and out of the system is irrelevant to the use cases » (p. 188).

C'est un objet : des fonctions qui implémentent les règles applicatives, et des éléments de données — entrées, sorties, références aux Entités concernées. Et il **contrôle** les Entités sans que celles-ci le sachent :

> « Use cases control the dance of the Entities. » (p. 188)

La justification du niveau est celle du chapitre 19, appliquée : les cas d'usage sont spécifiques à une application, donc proches des IO ; les Entités sont des généralisations utilisables dans plusieurs applications, donc éloignées. D'où la flèche :

> « Use cases depend on Entities; Entities do not depend on use cases. » (p. 189)

C'est le DIP en action. Une Entité qui importerait un type de cas d'usage serait le signal d'une inversion ratée.

### Modèles de requête et de réponse

Un cas d'usage reçoit des données et en produit. Il ne doit avoir **aucune idée** du moyen de communication : surtout pas de HTML ni de SQL dans la classe de cas d'usage (p. 189).

La solution est un couple de structures simples : requête en entrée, réponse en sortie.

> « These data structures are not dependent on anything. » (p. 189)

Concrètement : pas d'héritage de `HttpRequest` ou `HttpResponse`, aucune connaissance du web, aucun attribut d'interface. Cette absence de dépendance est **critique** : si les modèles dépendent de quelque chose, tous les cas d'usage qui les utilisent en héritent indirectement.

La tentation à refuser explicitement : faire porter aux modèles des références aux Entités, sous prétexte qu'ils partagent beaucoup de données. Leurs buts diffèrent, leurs raisons de changer diffèrent ; les lier viole CCP et SRP. Le résultat annoncé est précis : « lots of tramp data, and lots of conditionals in your code » (p. 189).

Conclusion du chapitre : les règles métier sont la raison d'être du système, « the family jewels » (p. 189). Elles doivent rester pures, être le cœur autour duquel les autres préoccupations se branchent, et constituer le code le plus indépendant et le plus réutilisable du système.

---

## 2. Screaming Architecture (p. 191-194)

### Ce que crie le plan

Les plans d'une maison individuelle montrent une entrée, un hall, un salon, une salle à manger, une cuisine proche, un coin repas, une salle familiale. Aucun doute : l'architecture crie « HOME ». Les plans d'une bibliothèque montrent un grand hall, un comptoir de prêt, des salles de lecture, des salles de réunion, des galeries de rayonnages : elle crie « LIBRARY » (p. 191-192).

Question transposée, qui est le test le plus rapide de tout le livre : que crie l'architecture de votre application ? Quand on regarde le répertoire de premier niveau et le paquet le plus haut, lit-on « Health Care System », « Accounting System », « Inventory Management System » — ou « Rails », « Spring/Hibernate », « ASP » (p. 192) ?

### Le thème

Jacobson, dans *Object Oriented Software Engineering*, a pour sous-titre *A Use Case Driven Approach*. Sa thèse : les architectures logicielles sont des structures qui **soutiennent les cas d'usage** du système. Une maison crie ses usages ; une application doit crier les siens (p. 192).

D'où la conséquence, formulée comme une interdiction :

> « Frameworks are tools to be used, not architectures to be conformed to. » (p. 192)

Et l'argument logique qui la rend difficile à contourner : si votre architecture est fondée sur un framework, elle ne peut pas être fondée sur vos cas d'usage. Les deux ne peuvent pas occuper la même place.

### Le but

Une bonne architecture est centrée sur les cas d'usage, ce qui permet de décrire les structures qui les soutiennent **sans s'engager** sur les frameworks, les outils, les environnements (p. 192). L'analogie de la maison est précise : le premier souci de l'architecte est que la maison soit habitable, pas qu'elle soit en briques. Il fait en sorte que le propriétaire choisisse le matériau de façade — briques, pierre, cèdre — plus tard, une fois les usages satisfaits.

> « Frameworks are options to be left open. » (p. 192)

Donc : ne pas décider Rails, Spring, Hibernate, Tomcat ou MySQL avant longtemps ; et rendre facile de changer d'avis. Une bonne architecture met les cas d'usage en avant et les découple des préoccupations périphériques.

### « Et le web ? »

Le web est-il une architecture ? Le fait d'être livré sur le web dicte-t-il la structure ? Non : « The web is a delivery mechanism—an IO device » (p. 193). C'est un détail, qui ne doit pas dominer la structure. La décision de livrer sur le web est elle-même **différable** ; l'architecture doit être aussi ignorante que possible du mode de livraison, et permettre console, web, client lourd ou service web sans changement fondamental.

### Les frameworks sont des outils, pas des modes de vie

Le passage est un avertissement sociologique autant que technique. Les auteurs de frameworks croient profondément à leur framework ; leurs exemples sont écrits du point de vue d'un croyant, et les autres auteurs qui en parlent sont des disciples. Ils montrent « the way » et adoptent souvent une position totale : « all-encompassing, all-pervading, let-the-framework-do-everything » (p. 193).

« This is not the position you want to take. » Il faut regarder chaque framework d'un œil blasé, sceptique : oui, il peut aider, mais à quel coût ? Comment l'utiliser, et comment se **protéger** de lui ? Comment préserver l'accent mis sur les cas d'usage ? Il faut une stratégie qui empêche le framework de prendre l'architecture (p. 193).

### Architectures testables

Le critère de vérification est immédiat : si l'architecture est vraiment centrée sur les cas d'usage et si les frameworks sont tenus à distance, alors **tous** les cas d'usage doivent être testables unitairement sans aucun framework en place. Pas de serveur web à lancer, pas de base à connecter. Les Entités sont des objets ordinaires sans dépendance ; les objets de cas d'usage coordonnent les Entités ; l'ensemble est testable *in situ* (p. 193-194).

C'est le point où le chapitre 21 et le chapitre 23 se rejoignent : la testabilité n'est pas un bonus, c'est la preuve que la frontière existe.

### Conclusion

> L'architecture doit parler du système, pas des frameworks employés.

Si le système est un système de santé, un nouveau programmeur doit ouvrir le dépôt et penser : « Oh, this is a health care system. » Il doit pouvoir apprendre tous les cas d'usage sans savoir comment le système est livré. Le dialogue final du chapitre mérite d'être retenu comme critère de revue :

- « We see some things that look like models—but where are the views and controllers? »
- « Oh, those are details that needn't concern us at the moment. We'll decide about them later. » (p. 194)

---

## 3. THE CLEAN ARCHITECTURE (p. 195-201)

### Une famille, un objectif

Le modèle intègre plusieurs traditions : l'architecture hexagonale (Ports and Adapters) d'Alistair Cockburn, adoptée par Steve Freeman et Nat Pryce ; DCI de James Coplien et Trygve Reenskaug ; BCE d'Ivar Jacobson (p. 195). Elles diffèrent dans le détail, pas dans l'objectif : la **séparation des préoccupations**, obtenue en découpant le logiciel en couches, avec au moins une couche pour les règles métier et une pour les interfaces.

Cinq propriétés en découlent (p. 196) :

| Propriété | Formulation du livre |
|---|---|
| Indépendant des frameworks | l'architecture ne dépend pas de l'existence d'une bibliothèque ; les frameworks restent des outils |
| Testable | les règles métier se testent sans UI, base, serveur web ni aucun élément externe |
| Indépendant de l'UI | une UI web remplaçable par une console, sans toucher aux règles |
| Indépendant de la base | Oracle ou SQL Server remplaçables par Mongo, BigTable, CouchDB |
| Indépendant de toute agence externe | les règles ne savent rien des interfaces vers le monde extérieur |

### Les cercles

Les cercles concentriques représentent des zones de logiciel : plus on va vers l'intérieur, plus le niveau est élevé. « The outer circles are mechanisms. The inner circles are policies » (p. 197).

| Cercle | Contenu | Ce qui a le droit d'y entrer | Page |
|---|---|---|---|
| **Entities** | Critical Business Rules d'entreprise ; objets les plus généraux, les moins susceptibles de changer | rien d'extérieur : ni navigation, ni sécurité, ni type de framework | 197 |
| **Use Cases** | règles métier spécifiques à l'application ; orchestration du flux vers les Entités | Entités, modèles de requête/réponse, ports de sortie définis par le cas d'usage | 197-198 |
| **Interface Adapters** | presenters, vues, contrôleurs, conversion de données, SQL | interfaces des cas d'usage, view models, structures de données ; le SQL y reste confiné | 198 |
| **Frameworks & Drivers** | base, framework web, outils ; code de colle | rien n'est imposé vers l'intérieur : cette couche est faite pour être remplacée | 198 |

Détail des cercles :

- **Entités.** Elles encapsulent les règles critiques **à l'échelle de l'entreprise**. Objet avec méthodes, ou ensemble de structures et de fonctions : peu importe, tant qu'elles servent plusieurs applications. Dans une application unique, ce sont les objets métier les plus généraux. Elles changent le moins quand l'extérieur change : une modification de navigation ou de sécurité ne doit pas les atteindre (p. 197).
- **Cas d'usage.** Ils contiennent les règles **applicatives**, orchestrent le flux de données depuis et vers les Entités, et dirigent celles-ci pour atteindre le but du cas d'usage. On n'attend pas que ce cercle soit affecté par la base, l'UI ou les frameworks ; on attend en revanche qu'il change quand le **fonctionnement** de l'application change (p. 197-198).
- **Adaptateurs d'interface.** Ils convertissent du format commode pour les cas d'usage et les Entités vers le format commode pour l'agence extérieure. Le MVC d'une GUI est **entièrement** ici : presenters, vues, contrôleurs. Les modèles sont des structures de données passées du contrôleur au cas d'usage, puis du cas d'usage au presenter et à la vue. Aucun code intérieur ne connaît la base ; si elle est SQL, **tout** le SQL est confiné à cette couche (p. 198).
- **Frameworks et drivers.** On n'y écrit guère que de la colle vers le cercle suivant. « The web is a detail. The database is a detail. We keep these things on the outside where they can do little harm » (p. 198).

### La règle

La règle qui fait fonctionner l'architecture est énoncée en une phrase, et elle est la contrainte de tout le modèle :

> « Source code dependencies must point only inward, toward higher-level policies. » (p. 197)

> « Nothing in an inner circle can know anything at all about something in an outer circle. » (p. 197)

La formulation est d'une sévérité qu'il faut mesurer : le **nom** d'une chose déclarée à l'extérieur ne doit pas être **mentionné** à l'intérieur — fonctions, classes, variables, n'importe quelle entité logicielle nommée. Et les formats de données déclarés à l'extérieur ne doivent pas être utilisés à l'intérieur, surtout s'ils sont générés par un framework extérieur. Rien d'extérieur ne doit impacter l'intérieur.

### Seulement quatre cercles ?

Non. Les cercles sont **schématiques** : on peut en avoir besoin de plus, et aucune règle n'impose d'en avoir exactement quatre. Mais la règle de dépendance s'applique toujours : « the Dependency Rule always applies. Source code dependencies always point inward » (p. 199). Plus on avance vers l'intérieur, plus le niveau d'abstraction et de politique monte ; le cercle extérieur est fait de détails concrets de bas niveau, le cercle intérieur est le plus général et le plus haut.

### Traverser une frontière

Le scénario de la figure 22.1 est celui d'un contrôleur et d'un presenter qui communiquent avec les cas d'usage du cercle suivant. Le **flux de contrôle** commence dans le contrôleur, traverse le cas d'usage, et finit dans le presenter. Les **dépendances de code** pointent toutes vers l'intérieur, vers les cas d'usage.

La contradiction n'est qu'apparente ; on la résout par le DIP : on arrange interfaces et héritages pour que les dépendances de code s'opposent au flux de contrôle aux bons endroits (p. 199). Cas concret : le cas d'usage doit appeler le presenter, mais l'appel direct violerait la règle. Le cas d'usage appelle donc une interface qu'il possède — le *use case output port*, dans le cercle intérieur — et le presenter, à l'extérieur, l'implémente.

> On exploite le polymorphisme dynamique pour créer des dépendances de code qui vont contre le flux de contrôle, quel que soit le sens de ce flux.

### Quelles données traversent

Des structures simples : structs, DTO, arguments de fonction, hashmap, objet quelconque — l'important est qu'elles soient **isolées et simples** (p. 199). Ce qu'on ne fait pas : passer des objets Entité ou des lignes de base. Un framework de base renvoie volontiers une « row structure » ; la faire entrer viole la règle, puisqu'elle force un cercle intérieur à connaître un cercle extérieur.

> « when we pass data across a boundary, it is always in the form that is most convenient for the inner circle » (p. 200)

### Le scénario typique

Le déroulé d'un système Java web avec base (p. 200-201) :

1. le serveur web recueille les données et les remet au `Controller` ;
2. le `Controller` les emballe dans un POJO et le passe par `InputBoundary` au `UseCaseInteractor` ;
3. l'interactor interprète les données, contrôle la danse des `Entities`, et utilise `DataAccessInterface` pour charger en mémoire ce dont elles ont besoin ;
4. il rassemble les données des Entités et construit `OutputData`, autre POJO ;
5. `OutputData` passe par `OutputBoundary` au `Presenter` ;
6. le presenter le réemballe en `ViewModel` : chaînes déjà formatées, booléens pour les boutons grisés, noms de menus et de champs ;
7. la `View` n'a presque plus rien à faire : recopier le ViewModel dans la page HTML.

Toutes les dépendances traversent les frontières vers l'intérieur. Et la conclusion est modeste : se conformer à ces règles n'est pas difficile, et cela rend le système intrinsèquement testable ; quand la base ou le framework web devient obsolète, on le remplace « with a minimum of fuss » (p. 201).

### Tableau de la Dependency Rule

| Ce qui est permis | Ce qui est interdit | Exemple concret | Page |
|---|---|---|---|
| Nommer une interface **définie** dans le cercle intérieur, et l'implémenter dehors | Nommer directement une classe, fonction ou variable extérieure | le cas d'usage appelle `OutputBoundary` ; le `Presenter` l'implémente | 197, 199 |
| Faire traverser des structures de données simples | Faire traverser des objets Entité ou des lignes de base | la « row structure » renvoyée par un framework de base | 199-200 |
| Inverser la dépendance pour opposer le flux de contrôle | Appeler directement le presenter depuis le cas d'usage | `Presenter` nommé dans le code de l'interactor | 199 |
| Utiliser des modèles de requête/réponse autonomes | Dériver ces modèles de types de framework | un modèle héritant de `HttpRequest` / `HttpResponse` | 189, 197 |
| Confiner le SQL aux adaptateurs d'interface | Écrire du SQL dans les cas d'usage | une requête dans l'interactor | 198 |
| Employer des formats déclarés à l'intérieur | Employer un format généré par un framework extérieur | un DTO d'ORM utilisé dans le cercle des cas d'usage | 197 |

---

## 4. Presenters et Humble Objects (p. 202-205)

### Le pattern

Les presenters sont une forme du **Humble Object**, un pattern né pour aider les testeurs unitaires à séparer les comportements difficiles à tester de ceux qui sont faciles (p. 202). L'idée tient en une phrase : couper le comportement en deux modules. L'un est **humble** ; il contient les comportements difficiles à tester, réduits à leur plus simple expression. L'autre contient tout ce qui a été retiré de l'humble et qui, lui, est testable.

L'exemple fondateur est la GUI : difficile à tester unitairement, parce qu'il faudrait voir l'écran et vérifier que les bons éléments y sont. Pourtant, l'essentiel du comportement d'une GUI est facile à tester. D'où la séparation en `Presenter` et `View` (p. 203).

### Presenter et vue

> « The View is the humble object that is hard to test. » (p. 203)

La `View` déplace les données vers la GUI, elle ne les traite pas. Le `Presenter`, lui, reçoit les données de l'application et les met en forme pour que la vue n'ait plus qu'à les afficher. Le catalogue des transformations est volontairement prosaïque, et c'est ce qui le rend convaincant :

| Donnée applicative | Ce que fait le presenter | Ce que reçoit la vue |
|---|---|---|
| `Date` | formatage en chaîne adaptée | une `String` |
| `Currency` | décimales et symboles monétaires | une `String` |
| valeur négative | position d'un booléen | un drapeau « rouge » |
| bouton, menu, radio, case à cocher, champ | nom + état | `String` et `Boolean` dans le ViewModel |
| tableau de nombres | formatage de chaque cellule | tableau de chaînes formatées |

Tout ce qui apparaît à l'écran et que l'application contrôle est représenté dans le ViewModel par une chaîne, un booléen ou un enum. Il ne reste à la vue que le chargement. « Thus the View is humble » (p. 203).

### Testabilité et architecture

La testabilité est depuis longtemps reconnue comme un attribut des bonnes architectures. Le Humble Object en est un exemple privilégié, parce que la séparation entre testable et non testable **définit souvent une frontière architecturale** : la frontière Presenter/View en est une, il y en a beaucoup d'autres (p. 204).

### Database gateways

Entre les interactors de cas d'usage et la base se trouvent les **gateways**. Ce sont des interfaces polymorphes qui exposent une méthode par opération CRUD possible (p. 204). L'exemple donné est délibérément métier : `getLastNamesOfUsersWhoLoggedInAfter(Date)` renvoie une liste de noms. La méthode dit le besoin, pas la requête.

Le montage est le suivant :

- pas de SQL dans la couche des cas d'usage ;
- des interfaces de gateway avec les bonnes méthodes ;
- des implémentations dans la couche base — **ce sont elles, l'objet humble** : elles se contentent d'utiliser SQL ou l'interface de la base ;
- les interactors, eux, ne sont pas humbles — ils encapsulent les règles applicatives — mais ils sont **testables**, parce qu'on peut remplacer les gateways par des stubs et des doubles de test.

### Data mappers

La question posée est celle de la couche d'accueil des ORM comme Hibernate. La réponse commence par une provocation argumentée :

> « There is no such thing as an object relational mapper (ORM). » (p. 204)

Raison : les objets ne sont pas des structures de données, du moins pas du point de vue de leurs utilisateurs. Les données sont privées ; l'utilisateur ne voit que les méthodes publiques. « From the user's point of view, an object is simply a set of operations. » Une structure de données, à l'inverse, est un ensemble de variables publiques sans comportement implicite. Les ORM devraient donc s'appeler **data mappers** : ils chargent des données de tables relationnelles dans des structures de données (p. 204-205).

Où les placer ? Dans la couche base. Ils forment une autre frontière de type Humble Object, entre les interfaces de gateway et la base elle-même.

### Service listeners

Le pattern s'applique aussi aux services. En sortie, l'application charge des structures simples, les passe à la frontière, et des modules les mettent en forme et les envoient. En entrée, les **service listeners** reçoivent les données de l'interface de service, les mettent en forme en une structure simple utilisable par l'application, et la structure traverse la frontière (p. 205).

### Tableau du Humble Object

| Composant | Partie humble | Partie testable | Page |
|---|---|---|---|
| Écran | `View` : déplace le ViewModel vers l'écran, sans traitement | `Presenter` : formatage, chaînes, booléens, noms | 203 |
| Accès aux données | implémentation de la gateway : SQL | interactor + interface de gateway remplaçable par un double | 204 |
| Persistance objet | ORM / data mapper : chargement des lignes | interface de gateway, règles applicatives | 204-205 |
| Entrée de service | service listener : réception et mise en forme depuis le service | structures de données de l'application | 205 |
| Sortie de service | module d'émission : formatage et envoi | structures simples côté application | 205 |

Conclusion : à chaque frontière architecturale, le Humble Object rôde. La communication implique presque toujours une structure de données simple, et la frontière sépare fréquemment le difficile-à-tester du facile-à-tester. Son usage aux frontières « vastly increases the testability of the entire system » (p. 205).

---

## 5. Frontières partielles (p. 206-209)

### Le coût, et le pari

Une frontière complète est chère : interfaces `Boundary` réciproques, structures de données d'entrée et de sortie, toute la gestion de dépendances pour rendre les deux côtés compilables et déployables indépendamment. Et elle est chère à **maintenir** (p. 206).

Un bon architecte peut juger le coût trop élevé tout en voulant **garder la place** pour la frontière future. Martin nomme le conflit : la communauté agile désapprouve cette conception anticipée au nom de YAGNI — « You Aren't Going to Need It ». La réplique est honnête et faible : « Yeah, but I might » (p. 206-207). D'où trois façons d'implémenter une frontière **partielle**.

### Sauter la dernière étape

On fait tout le travail d'une frontière complète — interfaces réciproques, structures d'entrée/sortie, conception préparatoire — puis on compile et déploie le tout comme **un seul composant** (p. 207).

| Ce que la frontière partielle garde | Ce qu'elle évite |
|---|---|
| les interfaces, les structures, la conception | l'administration de plusieurs composants |
| la possibilité de séparer plus tard | suivi de versions, gestion des releases |

Ce n'est pas un détail : « That difference should not be taken lightly. » Ce fut la stratégie initiale de FitNesse : le composant serveur web était conçu séparable du wiki et des tests, pour permettre d'autres applications web, sans imposer deux téléchargements — la règle « download and go », un seul jar (p. 207).

Le récit donne aussi **le danger** : comme il devint clair qu'un composant web séparé ne servirait jamais, la séparation s'est affaiblie ; des dépendances ont traversé la ligne dans le mauvais sens ; aujourd'hui, reséparer serait une corvée (p. 207). Une frontière partielle non entretenue se dégrade.

### Frontières unidimensionnelles

La frontière complète entretient l'isolation **dans les deux sens**, ce qui coûte cher à mettre en place et à maintenir. Une structure plus simple réserve la place : le **Strategy** classique. Une interface `ServiceBoundary` est utilisée par les clients et implémentée par les `ServiceImpl` (p. 207-208).

Le mérite : l'inversion de dépendance nécessaire est en place, le `Client` est isolé de l'implémentation. La faiblesse : sans interfaces réciproques, **rien** n'empêche un retour de dépendance — le « nasty dotted arrow » du schéma. Seule la diligence et la discipline des développeurs et architectes tiennent la ligne (p. 208).

### Façades

Plus simple encore : la façade sacrifie même l'inversion de dépendance. Une classe `Facade` liste les services comme méthodes et délègue aux classes que le client n'est pas censé atteindre (p. 208).

Deux coûts sont explicitement signalés : le client a une dépendance **transitive** sur toutes les classes de service ; en langage statique, un changement de code dans un `Service` force la recompilation du `Client`. Et les retours de dépendance sont faciles à créer avec cette structure (p. 209).

### Conclusion

Trois exemples, pas un catalogue : il en existe beaucoup d'autres. Chacun a ses coûts et bénéfices, chacun est approprié dans certains contextes comme **placeholder** d'une frontière complète, chacun peut se dégrader si la frontière ne se matérialise jamais (p. 209). Et la décision est explicitement du ressort de l'architecte : où une frontière pourrait un jour exister, et faut-il l'implémenter entièrement ou partiellement.

---

## 6. Couches et frontières (p. 210-218)

### Le modèle à trois composants ne suffit pas

UI, règles métier, base : c'est suffisant pour les systèmes simples, insuffisant pour la plupart (p. 210). Le chapitre le démontre sur un jeu trivial, *Hunt the Wumpus* (1972) : commandes `GO EAST`, `SHOOT WEST` ; le joueur chasse un Wumpus dans des cavernes, évite pièges et fosses ; le texte restitue ce qu'il voit, sent, entend.

Hypothèse 1 : garder l'UI texte mais la découpler des règles, pour localiser le jeu. Les règles exposent une API indépendante de la langue ; l'UI traduit. Bien géré, n'importe quel nombre d'UI réutilisent les mêmes règles, qui ignorent la langue (p. 211).

Hypothèse 2 : l'état du jeu persiste — flash, cloud, RAM. Les règles ne doivent pas connaître les détails ; une API de stockage, dépendances dirigées selon la Dependency Rule (p. 211-212).

### « Clean architecture ? »

On pourrait appliquer la Clean Architecture telle quelle : cas d'usage, frontières, entités, structures de données. La question pertinente est ailleurs : **a-t-on trouvé toutes les frontières significatives** (p. 212) ?

Non. La langue n'est qu'un axe de changement de l'UI ; le **mécanisme** de communication en est un autre — fenêtre shell, SMS, application de messagerie. Il y a donc une frontière potentielle entre langue et mécanisme de livraison : une API qui isole l'une de l'autre.

La figure 25.3 devient complexe, mais sans surprise (p. 212-213). Les contours pointillés marquent des composants abstraits qui définissent une API implémentée au-dessus ou en dessous :

- `Language API` est implémentée par `English` et `Spanish` ;
- `GameRules` parle à `Language` par une API que **`GameRules` définit** et que `Language` implémente ;
- `Language` parle à `TextDelivery` par une API que **`Language` définit** et que `TextDelivery` implémente ;
- à l'intérieur de chaque composant, on trouve des interfaces `Boundary` polymorphes dans les deux sens.

> « The API is defined and owned by the user, rather than by the implementer. » (p. 213)

C'est la formulation la plus nette du principe d'inversion dans tout le livre. La figure simplifiée ne garde que les composants d'API, avec toutes les flèches vers le haut : `GameRules` en tête, parce qu'il contient les politiques de plus haut niveau (p. 214).

### Les flux

L'information entre par `TextDelivery`, en bas à gauche, monte par `Language` qui la traduit en commandes pour `GameRules` ; celui-ci traite et envoie les données vers `DataStorage`, en bas à droite ; puis il renvoie la sortie vers `Language`, qui la retraduit, et `TextDelivery` la délivre (p. 214).

La structure divise ainsi le flux en **deux ruisseaux** : à gauche la communication avec l'utilisateur, à droite la persistance. Les deux se rejoignent au sommet, dans `GameRules`, processeur ultime. Page-Jones aurait appelé ce composant le **Central Transform** (p. 214, note 3).

### Croiser les flux

Y a-t-il toujours deux ruisseaux ? Non. Une version multijoueur en réseau ajoute un composant `Network`, et le flux se divise en **trois** ruisseaux, tous contrôlés par `GameRules` (p. 214-215). Plus le système se complexifie, plus la structure se divise.

### Diviser les flux

Les ruisseaux ne se rejoignent pas forcément dans un seul composant. À l'intérieur de `GameRules` :

| Niveau | Politique | Exemples |
|---|---|---|
| Plus bas | mécanique de la carte | connexions des cavernes, objets présents, déplacement, événements |
| Plus haut | état du joueur | santé, coût ou bénéfice d'un événement, victoire ou défaite |

La mécanique déclare des événements (`FoundFood`, `FellInPit`) à la politique supérieure, qui gère l'état du joueur et finit par décider s'il gagne ou perd (p. 215).

Faut-il une frontière entre `MoveManagement` et `PlayerManagement` ? Le test est opérationnel : imaginons un massivement multijoueur, avec `MoveManagement` local sur la machine du joueur et `PlayerManagement` sur un serveur offrant une API de micro-service à tous les `MoveManagement` connectés. Dans ce cas, « a full-fledged architectural boundary exists » (p. 216). La frontière n'est pas dans le concept ; elle est dans le déploiement.

### Conclusion : voir l'avenir, puis surveiller

Pourquoi cet exemple absurde, un programme qui tiendrait en 200 lignes de Kornshell ? Pour montrer que « architectural boundaries exist everywhere » (p. 217), que l'architecte doit reconnaître celles qui sont nécessaires, et que les frontières pleinement implémentées sont chères — mais que les frontières ignorées sont très chères à ajouter plus tard, **même** avec des tests complets et de la discipline de refactoring.

Le conflit YAGNI est assumé sans être résolu par une formule. D'un côté, ne pas anticiper l'abstraction : « over-engineering is often much worse than under-engineering ». De l'autre, le coût d'ajout tardif peut être très élevé.

> « O Software Architect, you must see the future. You must guess—intelligently. » (p. 217)

Et surtout, ce n'est pas une décision unique en début de projet. On **regarde** : on note où des frontières pourraient être requises, on guette le premier signe de friction dû à leur absence, on pèse le coût d'implémentation contre le coût d'ignorance, et on révise fréquemment. Le but est de placer la frontière au **point d'inflexion** où l'implémenter devient moins cher que l'ignorer.

> « It takes a watchful eye. » (p. 218)

---

## Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| Une Entité importe un type de framework, de base ou d'UI | Elle n'est plus « pure business » ; la dépendance est inversée à l'envers | 187, 197 |
| Un cas d'usage contient du SQL ou du HTML | Les modèles de requête/réponse ne sont pas indépendants | 189 |
| Les modèles de requête/réponse référencent des Entités | Violation de CCP et SRP ; *tramp data* et conditions en cascade | 189 |
| Le répertoire de tête s'appelle `controllers`, `models`, `views` | L'architecture crie le framework, pas le domaine | 192 |
| Le framework impose la structure des paquets | L'architecture ne peut plus être fondée sur les cas d'usage | 192 |
| Les tests exigent un serveur web ou une base | La frontière n'existe pas ; l'architecture n'est pas testable | 193-194 |
| Un nom de classe extérieure apparaît dans le cercle intérieur | Violation littérale de la Dependency Rule | 197 |
| Une ligne de base ou un DTO d'ORM traverse vers l'intérieur | Le format extérieur contraint le cercle intérieur | 197, 199-200 |
| Le cas d'usage appelle directement le presenter | L'inversion n'est pas faite ; il manque un port de sortie | 199 |
| La vue formate des dates, des montants, des libellés | Elle n'est plus humble ; le presenter a été court-circuité | 203 |
| Un interactor contient SQL au lieu d'appeler une gateway | La couche base fuit dans les cas d'usage | 204 |
| Un « ORM » est présenté comme un mappeur d'objets | « There is no such thing as an object relational mapper » ; ce sont des data mappers | 204 |
| Une frontière partielle n'est plus surveillée | Les dépendances traversent dans le mauvais sens ; reséparer devient une corvée | 207-208 |
| Le client recompile à chaque changement d'un service | Façade : dépendance transitive, pas d'inversion | 209 |
| On ajoute une frontière après coup, en urgence | Très coûteux, même avec tests et refactoring | 217 |
| On implémente toutes les frontières « au cas où » | Sur-ingénierie ; souvent pire que sous-ingénierie | 217 |

## Ce que le livre interdit

- **Mélanger règles critiques et règles applicatives** : l'Entité est « pure business and nothing else » (p. 187).
- **Faire connaître les cas d'usage aux Entités** : la dépendance va des cas d'usage vers les Entités, jamais l'inverse (p. 189).
- **Laisser un cas d'usage connaître HTML, SQL ou le web** (p. 189).
- **Faire dépendre les modèles de requête/réponse d'un type de framework** : « not dependent on anything » (p. 189).
- **Fonder l'architecture sur un framework** : il est outil, pas mode de vie (p. 192).
- **Traiter le web comme une architecture** : c'est un mécanisme de livraison, un dispositif d'IO (p. 193).
- **Nommer, dans un cercle intérieur, quoi que ce soit d'un cercle extérieur** — fonctions, classes, variables, formats de données (p. 197).
- **Faire traverser des objets Entité ou des lignes de base** vers l'intérieur (p. 199-200).
- **Laisser du SQL en dehors des adaptateurs d'interface** (p. 198).
- **Laisser la vue traiter les données** : elle déplace, elle ne formate pas (p. 203).
- **Croire qu'un ORM mappe des objets** : il mappe des données vers des structures (p. 204).
- **Ajouter une frontière au dernier moment sans l'avoir préparée**, ou l'implémenter partout par anticipation : les deux coûtent cher (p. 217).

## Note sur les figures

Les figures de ces chapitres (20.1 à 25.7) sont des **images** dans le fichier source ; elles ne sont pas décrites au-delà de ce que le texte en dit : 20.1 l'Entité `Loan` en UML, 20.2 un cas d'usage, 22.1 les cercles, 22.2 le scénario typique, 24.1 Strategy, 24.2 Façade, 25.1 à 25.7 la progression de Hunt the Wumpus.

Deux précisions de vocabulaire, souvent source d'erreur :

- « use case » au chapitre 20 désigne **l'objet** qui porte les règles applicatives, pas la description textuelle du besoin. Le livre emploie le même mot pour les deux ; c'est le contexte qui tranche.
- « boundary » au chapitre 24 désigne l'**interface** `Boundary` (le contrat), pas la ligne conceptuelle du chapitre 17. Une frontière complète a des interfaces `Boundary` réciproques ; une façade n'en a aucune.
