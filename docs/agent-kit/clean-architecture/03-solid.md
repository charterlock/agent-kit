# Chapitres 7 à 11 — SOLID (p. 75-104)

Les cinq principes sont exposés dans l'ordre SRP, OCP, LSP, ISP, DIP. Chacun répond à la même question à un niveau différent : **quelles dépendances le code doit-il porter, et lesquelles doit-il refuser ?** Martin ne les présente pas comme cinq recettes indépendantes ; il les fait dialoguer, et c'est souvent ce dialogue qui manque aux versions mnémoniques.

| Principe | Définition reçue | Ce que ces pages ajoutent | Page |
|---|---|---|---|
| SRP | une classe n'a qu'une raison de changer | « raison » = **acteur** ; le symptôme est la duplication accidentelle et les merges | 75-81 |
| OCP | ouvert à l'extension, fermé à la modification | le principe vise aussi les **composants** ; l'idéal est zéro ligne existante changée | 82-88 |
| LSP | un sous-type remplace son type | la substituabilité s'applique aux interfaces et aux services ; une violation **pollue l'architecture** | 89-94 |
| ISP | ne pas dépendre de ce qu'on n'utilise pas | le critère est le **besoin du client** ; le vrai problème est le bagage transporté | 95-98 |
| DIP | dépendre d'abstractions | la cible est la concrétion **volatile** ; les violations se concentrent dans `main` | 99-103 |

Trois déplacements structurent le chapitre. Le SRP est reformulé pour devenir vérifiable (« acteur », pas « chose »). L'OCP est déplacé du niveau classe au niveau composant, où il devient une hiérarchie de protection. Le DIP est présenté comme la matrice de la future **Dependency Rule** (p. 103) : la ligne courbe de la figure 11.1 deviendra la frontière architecturale des chapitres suivants.

Les principes se composent explicitement : l'OCP s'obtient par **SRP + DIP** (p. 83), le SRP reparaît au niveau des composants comme CCP et au niveau architectural comme *Axis of Change* (p. 81), l'ISP est la version classe du CRP (p. 98). Lire un principe seul est donc déjà une erreur de lecture.

> Note d'extraction : les figures 7.1 à 11.1 sont des images absentes du fichier texte. Les descriptions ci-dessous s'appuient uniquement sur la prose, qui les commente. Deux coquilles sont corrigées silencieusement : p. 83 « undo modification » (lire *undue*) et p. 85 « FinancialGateway » (lire *FinancialDataGateway*).

---

## 1. SRP — une seule raison de changer, c'est-à-dire un seul acteur

**Le nom est mauvais, et le chapitre commence par le dire.** « Single Responsibility Principle » laisse croire qu'un module doit « do just one thing » (p. 75). Martin reconnaît qu'un tel principe existe — pour les **fonctions**, au niveau le plus bas, quand on découpe une grande fonction en fonctions plus petites — mais affirme que ce n'est **pas** le SRP (p. 75).

### Les trois formulations successives

| Formulation | Énoncé | Ce qu'elle laisse passer | Page |
|---|---|---|---|
| Historique | « A module should have one, and only one, reason to change. » | « raison » reste vague : personne ne sait qui la définit | 76 |
| Utilisateur | « A module should be responsible to one, and only one, user or stakeholder. » | plusieurs utilisateurs peuvent vouloir le **même** changement | 76 |
| Acteur | « A module should be responsible to one, and only one, actor. » | version retenue par le livre | 76 |

**Acteur** : « one or more people who require that change » (p. 76). Ce n'est donc pas une personne physique, ni un service, ni un rôle technique : c'est le **groupe qui demande la même évolution**. Un module qui répond à deux groupes répond à deux acteurs, même si ces groupes travaillent dans le même service.

**Module** : le plus souvent un fichier source ; dans les langages qui n'en ont pas, « a cohesive set of functions and data structures » (p. 76). La cohésion n'est pas un supplément d'élégance : « Cohesion is the force that binds together the code responsible to a single actor » (p. 76). Autrement dit, la cohésion est la **conséquence** du SRP, pas son critère de départ.

### Symptôme 1 — la duplication accidentelle

Le cas canonique est la classe `Employee` d'une application de paie, avec `calculatePay()`, `reportHours()` et `save()` (p. 76-77). Trois méthodes, trois acteurs :

- `calculatePay()` est spécifiée par la comptabilité, qui rend compte au **CFO** ;
- `reportHours()` est spécifiée et utilisée par les RH, qui rendent compte au **COO** ;
- `save()` est spécifiée par les administrateurs de base, qui rendent compte au **CTO**.

En réunissant ces trois méthodes dans un même fichier, les développeurs **couplent les acteurs entre eux** : les décisions du CFO peuvent casser ce dont dépend le COO (p. 77). Le scénario est détaillé :

1. `calculatePay()` et `reportHours()` partagent le calcul des heures non supplémentaires ; pour éviter la duplication, les développeurs l'extraient dans `regularHours()` (p. 77).
2. Le CFO demande un ajustement de ce calcul ; les RH ne le veulent pas, car elles utilisent ces heures pour autre chose (p. 78).
3. Le développeur modifie `regularHours()`, teste le calcul de paie, ne remarque pas l'autre appelant ; le CFO valide, on déploie (p. 78).
4. Les rapports RH contiennent désormais des chiffres faux ; le COO découvre le problème et parle de millions de dollars perdus (p. 78).

La leçon n'est pas « ne pas factoriser » : c'est que la factorisation a été faite **au mauvais endroit**. « These problems occur because we put code that different actors depend on into close proximity » (p. 78). Le SRP dit : « separate the code that different actors depend on » (p. 78).

### Symptôme 2 — les merges

Le second symptôme est plus banal et plus coûteux à l'échelle d'une équipe. Les DBA veulent changer le schéma de la table `Employee` ; les RH veulent changer le format du rapport d'heures. Deux développeurs, parfois de deux équipes, modifient la même classe ; les changements entrent en collision (p. 78-79).

- Le merge est « a risky affair » ; les outils sont bons, mais « no tool can deal with every merge case » (p. 79).
- Le merge met le CTO et le COO en danger, et le CFO peut être touché aussi (p. 79).
- Tous les symptômes de ce type ont la même forme : **plusieurs personnes modifient le même fichier source pour des raisons différentes** (p. 79).

C'est le critère de diagnostic le plus simple du chapitre : si deux acteurs peuvent déclencher des modifications du même fichier, le SRP est violé, même si le code est « propre ».

### Les solutions : séparer, puis introduire une façade

| Solution | Mécanisme | Coût | Page |
|---|---|---|---|
| Séparer les données des fonctions | `EmployeeData` sans méthodes ; trois classes qui ne se connaissent pas | trois objets à instancier et à suivre | 79-80 |
| Facade dédiée | `EmployeeFacade` instancie et délègue ; il contient très peu de code | un niveau d'indirection | 80 |
| Garder la méthode principale dans `Employee` | `Employee` sert de façade pour les fonctions secondaires | la classe d'origine reste un point de passage | 80-81 |

La première solution supprime la duplication accidentelle : chaque classe ne détient que le code nécessaire à sa fonction, et « the three classes are not allowed to know about each other » (p. 79). La deuxième répond au seul vrai reproche — devoir instancier trois objets — sans refusionner les responsabilités. La troisième est un compromis assumé : garder les règles métier les plus importantes près des données, et déléguer le reste.

**Objection anticipée** : « chaque classe n'aurait plus qu'une fonction ». Martin répond que c'est faux en pratique : le nombre de fonctions nécessaires pour calculer une paie, produire un rapport ou sauvegarder des données est « likely to be large in each case », et chaque classe aura beaucoup de méthodes **privées** (p. 81). Une classe est un **scope** : « Outside of that scope, no one knows that the private members of the family exist » (p. 81). Le SRP ne compte pas les méthodes ; il compte les acteurs.

### Le SRP aux autres niveaux

- **Composants** : le SRP devient le **Common Closure Principle** — un composant ne doit pas avoir plusieurs raisons de changer (p. 81, 114).
- **Architecture** : il devient l'*Axis of Change* qui justifie la création des frontières architecturales (p. 81).
- **Fonctions** : le « une fonction fait une seule chose » reste un principe distinct, utile au niveau le plus bas, mais il ne faut pas l'appeler SRP (p. 75).

---

## 2. OCP — ouvert à l'extension, fermé à la modification

Le principe est formulé par Bertrand Meyer en 1988 : « A software artifact should be open for extension but closed for modification » (p. 82). La glose de Martin est la partie opératoire : « the behavior of a software artifact ought to be extendible, without having to modify that artifact » (p. 82).

**L'enjeu est architectural avant d'être local.** Si une extension simple des exigences force des changements massifs, « the architects of that software system have engaged in a spectacular failure » (p. 82). Les étudiants le lisent souvent comme un principe de conception de classes ; le chapitre insiste sur son sens au niveau des composants (p. 82-83).

### L'expérience de pensée

Un système affiche un résumé financier sur une page web : données défilantes, nombres négatifs en rouge. Les parties prenantes demandent le **même** contenu sous forme de rapport imprimé :

- impression noir et blanc ;
- pagination correcte, en-têtes, pieds de page, libellés de colonnes ;
- nombres négatifs entre parenthèses (p. 83).

Il faudra écrire du nouveau code. La seule question qui compte est : **combien de code ancien devra changer ?** « A good software architecture would reduce the amount of changed code to the barest minimum. Ideally, zero » (p. 83).

### Comment obtenir zéro

La recette est explicite et tient en deux temps (p. 83) :

1. **Séparer ce qui change pour des raisons différentes** — c'est le SRP. Ici, deux responsabilités : le calcul des données à reporter et leur présentation.
2. **Organiser les dépendances entre ces choses** — c'est le DIP. Les dépendances de code source doivent traverser la frontière dans le bon sens.

Le découpage obtenu (figure 8.2) isole `Controller`, `Interactor`, `Database` et quatre composants pour les `Presenters` et les `Views` (p. 84-85). Deux conventions de lecture : les flèches ouvertes sont des relations *using*, les flèches fermées des relations *implements* ou d'héritage ; toutes les flèches sont des dépendances de **code source** : « A depends on B » signifie que le code de A mentionne le nom de B, et non l'inverse (p. 85).

### La règle de direction

Chaque double ligne du diagramme n'est franchie que dans un seul sens ; le graphe de composants est unidirectionnel et les flèches pointent vers ce qu'on veut **protéger** (p. 85-86). D'où la formule à retenir :

> « If component A should be protected from changes in component B, then component B should depend on component A. » (p. 86)

Application au schéma : on protège le `Controller` des `Presenters`, les `Presenters` des `Views`, et l'`Interactor` de « anything » (p. 86). L'`Interactor` est le plus protégé parce qu'il contient les règles métier et les politiques de plus haut niveau ; les autres composants traitent des préoccupations périphériques (p. 86). Le `Controller`, périphérique pour l'`Interactor`, est central pour les `Presenters` et les `Views` : la protection est donc une **hiérarchie de niveaux**, pas un classement absolu (p. 86-87).

Martin résume : « Architects separate functionality based on how, why, and when it changes » (p. 87) ; il organise ensuite cette fonctionnalité en une hiérarchie où les composants de haut niveau sont protégés des changements des composants de bas niveau.

### Deux usages distincts d'une interface

Le diagramme paraît complexe parce que les interfaces n'y servent pas toutes à la même chose. Martin distingue explicitement :

| Interface | Rôle | Ce qu'elle empêche | Page |
|---|---|---|---|
| `FinancialDataGateway` | inversion de dépendance | que l'`Interactor` dépende de la `Database` | 87 |
| `FinancialReportPresenter`, interfaces de `View` | inversion de dépendance | que l'`Interactor` dépende des présentateurs et des vues | 87 |
| `FinancialReportRequester` | **information hiding** | que le `Controller` connaisse les internes de l'`Interactor` | 87 |

Sans la dernière, le `Controller` aurait des dépendances **transitives** sur les `FinancialEntities`. Or « software entities should not depend on things they don't directly use » (p. 87) — principe que le livre retrouve avec l'ISP et le CRP. Une interface peut donc protéger contre un changement (inversion) ou contre une connaissance inutile (masquage) ; confondre les deux produit des abstractions qui ne protègent rien.

### Le piège de l'anticipation

Le contresens classique consiste à lire l'OCP comme « prévoir toutes les extensions futures » et à multiplier les points d'extension « au cas où ». Ces pages ne le disent pas :

- L'OCP fixe un **critère de résultat** — réduire le code à changer, idéalement zéro (p. 83) — pas une obligation de deviner l'avenir.
- La fermeture à 100 % est explicitement impossible : « closure must be strategic », limitée aux changements les plus fréquents, attendus ou déjà vécus (p. 114-115).
- Une abstraction anticipée et jamais utilisée a un nom dans le livre : elle peuple la **Zone of Uselessness** (p. 136).
- Une dépendance « au cas où » est exactement ce que le CRP interdit : ne pas dépendre de ce dont on n'a pas besoin (p. 115-116).

**Lecture d'agent** : l'OCP autorise à ne pas abstraire tant qu'aucun changement réel ne l'exige ; il n'autorise pas à laisser les règles métier dépendre d'un détail volatil. La différence est celle entre *spéculation* et *protection d'un axe de changement identifié*.

---

## 3. LSP — la substituabilité

En 1988, Barbara Liskov définit la notion de sous-type par une propriété de substitution : pour tout objet `o1` de type `S`, s'il existe un objet `o2` de type `T` tel que, pour tout programme `P` défini sur `T`, « the behavior of P is unchanged when o1 is substituted for o2 », alors `S` est un sous-type de `T` (p. 89).

Trois conséquences de lecture :

- le critère est **comportemental**, pas structurel : hériter ou implémenter ne suffit pas ;
- il est relatif à un **programme client** `P` : la substituabilité se juge du point de vue de l'utilisateur ;
- il ne parle pas de hiérarchie de classes, mais de types et de contrats.

### Le cas conforme

`License` expose `calcFee()`, appelé par l'application `Billing` ; `PersonalLicense` et `BusinessLicense` calculent des frais différents (p. 90). Le design respecte le LSP parce que le comportement de `Billing` « does not depend, in any way, on which of the two subtypes it uses » (p. 90). Deux implémentations différentes, un seul contrat : c'est le modèle à reproduire.

### Le cas canonique de violation : carré et rectangle

`Square` n'est pas un sous-type correct de `Rectangle` : la hauteur et la largeur d'un rectangle sont **indépendamment** modifiables, celles d'un carré doivent changer **ensemble** (p. 91). L'appelant croit parler à un rectangle :

- il fixe la largeur à 5 ;
- il fixe la hauteur à 2 ;
- il vérifie que l'aire vaut 10.

Si l'objet est un carré, l'assertion échoue (p. 91). Le problème n'est pas dans l'arithmétique de `Square` : il est dans la relation de sous-typage, qui promet un contrat que `Square` ne peut pas honorer.

**La seule défense est un aveu d'échec** : « The only way to defend against this kind of LSP violation is to add mechanisms to the User » (p. 91), par exemple un `if` qui détecte que le rectangle est en fait un carré. Dès que le client doit tester le type concret, la substituabilité est perdue : « those types are not substitutable » (p. 91). Un `if` sur le type n'est donc jamais la correction d'une violation LSP ; c'est son symptôme.

### Du langage à l'architecture

Le LSP a « morphed into a broader principle of software design that pertains to interfaces and implementations » (p. 92). Les interfaces concernées peuvent être :

- une interface à la Java, implémentée par plusieurs classes ;
- plusieurs classes Ruby qui partagent les mêmes signatures de méthodes ;
- un ensemble de services qui répondent à la même interface REST (p. 92).

Dans tous les cas, des utilisateurs dépendent d'interfaces bien définies **et de la substituabilité de leurs implémentations** (p. 92). La question n'est plus « faut-il hériter ? » mais « le client peut-il ignorer quelle implémentation il utilise ? ».

### Ce que la violation casse dans l'architecture

Le contre-exemple est un agrégateur de services de taxi. Le client choisit un taxi sur le site ; le système dispatche via un service REST dont l'URI est stockée dans la base des chauffeurs (p. 92). L'URI de Bob ressemble à `purplecab.com/driver/Bob`, et le système y ajoute les champs `pickupAddress`, `pickupTime`, `destination` (p. 92-93).

Acme, le plus gros fournisseur local, abrège `destination` en `dest` (p. 93). Conséquences en cascade :

1. Il faut un **cas spécial** pour tous les chauffeurs Acme.
2. Le réflexe le plus simple — un `if` sur `acme.com` dans le module de construction de la commande — est refusé : mettre le nom d'un fournisseur dans le code crée « all kinds of horrible and mysterious errors », sans compter les failles de sécurité (p. 93).
3. Le rachat de Purple Taxi pose immédiatement la question d'un second `if` (p. 93).
4. L'architecte finit par créer un module de construction de commandes piloté par une **base de configuration indexée par l'URI** (p. 93-94).

| URI | Format de dispatch |
|---|---|
| `Acme.com` | `/pickupAddress/%s/pickupTime/%s/dest/%s` |
| `*.*` | `/pickupAddress/%s/pickupTime/%s/destination/%s` |

Le résultat est un mécanisme « significant and complex » ajouté uniquement parce que les interfaces REST ne sont pas toutes substituables (p. 94). La violation n'a pas cassé un test : elle a ajouté une couche de configuration, un axe de variation par fournisseur, et une dépendance de l'architecture à l'identité des partenaires. C'est exactement ce que le LSP au niveau architectural permet d'éviter.

> « A simple violation of substitutability, can cause a system's architecture to be polluted with a significant amount of extra mechanisms. » (p. 94)

---

## 4. ISP — ne dépendre que de ce dont on a besoin

Le nom vient du diagramme : une classe `OPS` expose `op1`, `op2`, `op3` ; `User1` n'utilise que `op1`, `User2` que `op2`, `User3` que `op3` (p. 95-96).

Dans un langage statique comme Java, le code source de `User1` dépend **aussi** de `op2` et `op3`, même s'il ne les appelle pas (p. 96). La conséquence est concrète : une modification de `op2` force `User1` à être recompilé et redéployé, alors que rien de ce qui l'intéresse n'a changé (p. 96). La solution est de découper `OPS` en interfaces `U1Ops`, `U2Ops`, `U3Ops` : `User1` ne dépend plus que de `U1Ops` et de `op1` (p. 96-97).

### Une question de langage, puis une question d'architecture

Le mécanisme dépend du typage : les langages statiques imposent des déclarations importées ou incluses, qui créent les dépendances de code source ; les langages dynamiques (Ruby, Python) infèrent à l'exécution, donc n'ont pas ces dépendances et sont « more flexible and less tightly coupled » (p. 97). On pourrait en conclure que l'ISP est un problème de langage.

Le chapitre refuse cette conclusion en regardant la motivation profonde : « it is harmful to depend on modules that contain more than you need » (p. 97). C'est vrai des dépendances de code source, et c'est vrai **plus haut**, au niveau architectural.

### Le cas du framework et de la base

Un architecte veut intégrer un framework `F` dans son système `S`. Les auteurs de `F` l'ont lié à une base `D` : `S` dépend de `F`, qui dépend de `D` (p. 97-98). Si `D` contient des fonctionnalités que `F` n'utilise pas :

- une modification de ces fonctionnalités peut forcer le redéploiement de `F`, donc de `S` ;
- une **panne** de l'une de ces fonctionnalités peut provoquer des pannes dans `F` et dans `S` (p. 98).

Le critère de l'ISP n'est donc pas la taille de l'interface, ni le nombre de méthodes. C'est le **besoin du client** : un client ne doit dépendre de rien qu'il n'utilise. Une interface grasse est un symptôme ; la cause est une dépendance qui transporte du bagage.

> « depending on something that carries baggage that you don't need can cause you troubles that you didn't expect » (p. 98)

Le lien avec le chapitre 13 est explicite : l'ISP est la version « classe » du **Common Reuse Principle** (p. 98, 116).

---

## 5. DIP — inverser la direction des dépendances

**La règle, dans les mots du chapitre** : « the most flexible systems are those in which source code dependencies refer only to abstractions, not to concretions » (p. 99). En Java, les instructions `use`, `import` et `include` ne doivent viser que des modules contenant des interfaces, des classes abstraites ou des déclarations abstraites ; aucune dépendance ne doit viser une concrétion (p. 99). La même règle vaut en Ruby ou Python, avec une définition plus difficile du « module concret » : c'est tout module dans lequel les fonctions appelées sont **implémentées** (p. 99-100).

**Sa forme canonique** — les modules de haut niveau ne dépendent pas des modules de bas niveau ; les abstractions ne dépendent pas des détails ; les détails dépendent des abstractions — n'est pas citée mot pour mot dans ces pages. Le chapitre en donne la version opératoire : aucune dépendance de code source vers une concrétion **volatile** (p. 99-101).

### Pourquoi la règle n'est pas absolue

« Treating this idea as a rule is unrealistic » (p. 100). `String`, en Java, est concret ; forcer son abstraction serait absurde, et la dépendance à `java.lang.String` « cannot, and should not, be avoided » (p. 100). La raison n'est pas une exception culturelle : `String` est **stable**, ses changements sont rares et étroitement contrôlés (p. 100).

Le critère est donc la **volatilité**, pas la concrétude :

- on tolère les dépendances concrètes vers la plateforme et le système d'exploitation, parce qu'on peut compter sur leur stabilité ;
- on refuse les dépendances vers « the volatile concrete elements of our system », ceux qu'on développe activement et qui changent souvent (p. 100).

### Les abstractions sont plus stables

Tout changement d'une interface abstraite correspond à un changement de ses implémentations ; l'inverse n'est pas vrai. Donc « interfaces are less volatile than implementations » (p. 100). Les bons concepteurs travaillent à **réduire la volatilité des interfaces** et à ajouter des fonctionnalités aux implémentations sans toucher aux interfaces — « Software Design 101 » (p. 100).

### Les quatre pratiques de codage

| Pratique | Énoncé | Raison | Page |
|---|---|---|---|
| 1 | « Don't refer to volatile concrete classes. » | toute référence crée une dépendance de compilation | 100 |
| 2 | « Don't derive from volatile concrete classes. » | en langage statique, l'héritage est la relation « strongest, and most rigid » | 101 |
| 3 | « Don't override concrete functions. » | redéfinir une fonction concrète **hérite** de ses dépendances | 101 |
| 4 | « Never mention the name of anything concrete and volatile. » | reformulation du principe lui-même | 101 |

La pratique 1 « puts severe constraints on the creation of objects and generally enforces the use of Abstract Factories » (p. 100). La pratique 3 a une conséquence architecturale : si une fonction concrète doit varier, il faut la rendre abstraite et créer plusieurs implémentations, pas la redéfinir.

### Le problème de la création

Créer un objet exige, dans presque tous les langages, une dépendance de code source vers sa définition concrète (p. 101). La fabrique abstraite résout ce point :

1. l'`Application` utilise `ConcreteImpl` à travers l'interface `Service` ;
2. elle appelle `makeSvc()` sur `ServiceFactory`, une interface ;
3. `ServiceFactoryImpl` implémente cette interface et dérive de `ServiceFactory` ;
4. `ServiceFactoryImpl` instancie `ConcreteImpl` et le retourne comme `Service` (p. 101).

La ligne courbe de la figure 11.1 est une **frontière architecturale** : elle sépare l'abstrait du concret, et toutes les dépendances de code source la traversent dans le même sens, vers le côté abstrait (p. 102). Le composant abstrait contient les règles métier de haut niveau ; le composant concret, les détails que ces règles manipulent (p. 102).

**Le flux de contrôle traverse la ligne courbe dans le sens opposé** aux dépendances de code source. C'est cette inversion qui donne son nom au principe : « The source code dependencies are inverted against the flow of control » (p. 102).

### Le composant concret et `main`

Le composant concret de la figure ne contient qu'une seule dépendance : il viole donc le DIP. C'est normal : « DIP violations cannot be entirely removed, but they can be gathered into a small number of concrete components » (p. 102). La plupart des systèmes ont au moins un tel composant, souvent appelé `main`, qui contient la fonction `main` : c'est lui qui instancie `ServiceFactoryImpl` et place l'instance dans une variable globale de type `ServiceFactory`, que l'`Application` consulte (p. 102-103).

Le DIP n'exige donc pas un système sans concrétions. Il exige que les concrétions volatiles soient **concentrées** là où elles ne contaminent pas le reste : à l'entrée du système.

### Vers la Dependency Rule

Le chapitre annonce la suite : la ligne courbe deviendra les frontières architecturales ; le sens unique des dépendances, vers les entités plus abstraites, deviendra la **Dependency Rule** (p. 103). C'est le principe le plus visible des diagrammes d'architecture du livre.

---

## Tableau récapitulatif

| Principe | Question à poser au code | Violation typique | Page |
|---|---|---|---|
| **SRP** | « Qui demande ce changement ? Ce fichier répond-il à plusieurs acteurs ? » | `Employee` avec paie, rapport et sauvegarde ; `regularHours()` partagé entre CFO et COO | 76-79 |
| **OCP** | « Ajouter ce cas oblige-t-il à modifier le cœur existant ? » | Un nouveau format de rapport force une modification de l'`Interactor` | 82-86 |
| **LSP** | « Puis-je remplacer cette implémentation sans que l'appelant change ? » | `if` sur `acme.com` dans le constructeur de commandes de dispatch | 89-94 |
| **ISP** | « Ce client dépend-il de méthodes qu'il n'appelle pas ? » | `User1` recompilé parce que `op2` a changé dans `OPS` | 95-97 |
| **DIP** | « Ce module de politique mentionne-t-il une classe concrète volatile ? » | `new ConcreteImpl()` dispersé dans les règles métier | 99-103 |

## Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| Une classe porte des méthodes dont les spécifications viennent de directions différentes | Les acteurs sont couplés ; le CFO peut casser le COO | 77-78 |
| Un calcul partagé est modifié pour un usage et casse silencieusement l'autre | Duplication accidentelle par mise en proximité de code | 78 |
| Deux équipes modifient le même fichier pour des raisons différentes | Merge probable, risque pour les deux acteurs | 78-79 |
| Ajouter une vue, un format ou un canal exige de modifier le cœur | L'OCP est violé ; l'architecture a échoué | 82-83 |
| Un `if` sur le type, le nom ou l'URI d'un fournisseur apparaît dans le domaine | Violation du LSP ; mécanisme de configuration en vue | 91-93 |
| Un client recompile parce qu'une méthode qu'il n'utilise pas a changé | Dépendance de code source inutile (ISP) | 96 |
| Un module métier importe une classe d'infrastructure concrète | Dépendance vers une concrétion volatile (DIP) | 99-100 |
| Une interface change à chaque évolution de l'implémentation | Les interfaces deviennent aussi volatiles que les détails | 100 |
| Des `new` de classes concrètes sont dispersés dans les règles métier | Création non isolée ; fabrique abstraite absente | 101-102 |
| Une interface existe « au cas où », sans client ni implémentation | Abstraction spéculative ; coût sans bénéfice | 136 |

## Ce que le livre interdit

- **Lire le SRP comme « une classe fait une seule chose »** : c'est un autre principe, réservé aux fonctions (p. 75).
- **Laisser deux acteurs dépendre du même fichier source** : le couplage des acteurs est le défaut, pas la taille de la classe (p. 78).
- **Compter sur l'outil de merge** pour absorber des changements concurrents d'acteurs différents (p. 79).
- **Considérer qu'une extension correcte doit modifier le code existant** : l'objectif annoncé est zéro ligne changée, pas seulement « peu » (p. 83).
- **Mettre le nom d'un partenaire concret dans le code** : erreurs mystérieuses et failles de sécurité (p. 93).
- **Faire dépendre un client d'une interface dont il n'utilise qu'une partie** (p. 96, 98).
- **Mentionner le nom d'une classe concrète volatile, dériver d'elle ou redéfinir ses fonctions concrètes** (p. 100-101).
- **Prétendre supprimer toute violation du DIP** : elles se concentrent dans un petit nombre de composants concrets, dont `main` (p. 102).
- **Croire que l'ISP n'est qu'une affaire de langage** : le bagage d'un framework ou d'une base reste au niveau architectural (p. 97-98).
