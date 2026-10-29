# Chapitres 11 à 13 — Systèmes, émergence et concurrence (p. 153-192)

Le chapitre 11 (Kevin Dean Wampler) monte d'un cran : le code propre ne suffit pas si l'architecture est invasive, et la seule architecture défendable est celle qu'on peut tester et faire grandir par petits pas. Le chapitre 12 (Jeff Langr) donne à cette croissance une méthode : quatre règles ordonnées, dont la première — les tests — rend les trois autres possibles. Le chapitre 13 (Brett L. Schuchert) change de registre : la concurrence y est traitée comme un danger reconnu, un découplage du *quoi* et du *quand* qui exige ses propres règles et son propre outillage de test. Les trois chapitres partagent une même opération intellectuelle — séparer ce qui change pour des raisons différentes — appliquée à trois échelles : le système, le design, l'exécution. Mais ils ne se citent jamais entre eux, et aucun exemple ne déroule les trois ensemble.

## Repères

| Pages | Contenu |
|---|---|
| 153-156 | Ouverture de Wampler ; *How Would You Build a City?* ; construction vs usage ; `getService()` ; Separation of Main ; Factories (figures 11-1, 11-2) |
| 157-160 | Dependency Injection ; *Scaling Up* ; contre-exemple EJB2 ; listings 11-1 et 11-2 ; descripteurs XML ; DTO |
| 160-166 | Cross-Cutting Concerns ; Java Proxies (11-3) ; Pure Java AOP (11-4) ; figure 11-3 ; EJB3 (11-5) ; AspectJ |
| 166-169 | Test Drive the System Architecture ; BDUF ; Optimize Decision Making ; standards ; DSL ; conclusion |
| 169-170 | Bibliographie du chapitre 11 |
| 171-172 | Ouverture de Langr ; les quatre règles ; règle 1 ; règles 2-4 |
| 173-176 | No Duplication ; `isEmpty`/`size` ; `replaceImage` ; TEMPLATE METHOD ; Expressive ; Minimal ; conclusion |
| 177-180 | Ouverture de Schuchert ; Why Concurrency? ; Myths ; Challenges |
| 180-183 | Concurrency Defense Principles ; Know Your Library ; Thread-Safe Collections |
| 183-185 | Know Your Execution Models |
| 185-186 | Synchronized methods ; taille des sections critiques ; shut-down |
| 186-190 | Testing Threaded Code et ses sous-sections ; instrumentation |
| 190-191 | Conclusion ; bibliographie |

La page 192 est blanche. Le chapitre 11 contient trois figures (11-1, 11-2, 11-3) dont la source ne donne que la **légende** : le dessin est absent, et rien dans ce document ne prétend le reconstituer. Les cinq listings (11-1 à 11-5) sont présents mais dégradés par l'extraction : le constructeur de `BankProxyHandler` s'appelle `BankHandler` (p. 162), les imports Java sont fautifs (`java.utils`), et le listing 11-5 a des accolades décalées autour de `addAccount` (p. 165-166). Les chapitres 12 et 13 n'ont ni figure ni listing numéroté : uniquement du code en ligne.

---

## Chapitre 11 — Systems (p. 153-170)

### 11.1 How Would You Build a City? (p. 154)

L'épigraphe de Ray Ozzie pose le ton : « Complexity kills. It sucks the life out of developers, it makes products difficult to plan, build, and test. » (p. 153). La ville sert alors de modèle de division du travail : personne ne gère seul l'eau, l'électricité, la circulation, la police, les codes de construction ; certains tiennent la vue d'ensemble, d'autres le détail. La ville fonctionne parce qu'elle a fait évoluer des niveaux d'abstraction et de modularité adaptés, qui permettent aux composants de travailler sans comprendre le tout (p. 154).

Le diagnostic suit immédiatement : les équipes logicielles sont souvent organisées comme des villes, mais leurs systèmes n'ont pas cette séparation des préoccupations ni ces niveaux d'abstraction. Le code propre règle le problème aux bas niveaux ; le chapitre annonce le même soin au niveau système. Une remarque que le texte ne tire pas lui-même : la ville n'a pas d'architecte unique, et elle produit ses standards par évolution — deux idées que le chapitre réutilisera (décisions décentralisées p. 167, standards p. 168) sans les rattacher à la métaphore.

### 11.2 Separate Constructing a System from Using It (p. 154-155)

La métaphore de l'hôtel en construction est concrète : grue, ascenseur de chantier, casques, puis, un an plus tard, façade de verre et occupants. La thèse : séparer le processus de démarrage — construction des objets et câblage des dépendances — de la logique d'exécution qui prend le relais ensuite (p. 154). La séparation des préoccupations est présentée comme l'une des techniques de conception les plus anciennes et les plus importantes du métier.

Le contre-exemple est le plus instructif parce qu'il est **raisonnable** :

```java
public Service getService() {
  if (service == null)
    service = new MyServiceImpl(...); // Good enough default for most cases?
  return service;
}
```

L'idiome LAZY INITIALIZATION a trois mérites réels : pas de coût de construction si l'objet n'est pas utilisé, démarrage plus rapide, jamais de `null` retourné. Le chapitre concède tout cela, puis aligne les coûts :

| Mérite annoncé | Coût correspondant |
|---|---|
| Construction seulement à l'usage | Dépendance codée en dur à `MyServiceImpl` et à tout ce que son constructeur exige |
| Démarrage rapide | Compilation impossible sans résoudre ces dépendances, même si le type n'est jamais instancié au runtime |
| Jamais `null` | En test, il faut placer un TEST DOUBLE ou un MOCK avant l'appel, et tester les deux chemins (`null` et non-`null`) |
| — | La méthode fait construction **et** logique : violation du SRP « in a small way » (p. 155) |
| — | La classe doit connaître le contexte global pour choisir l'implémentation ; rien ne dit qu'un seul type convienne à tous les contextes |

Le point décisif n'est pas l'idiome isolé, mais sa **multiplication** : beaucoup de petits dispositifs de mise en place dispersent la stratégie globale d'initialisation, avec peu de modularité et souvent une duplication significative (p. 155). C'est un argument de propagation, pas de faute locale. La conséquence pratique est un principe de revue : chercher les `new` dans le domaine, les singletons paresseux et les service locators, non parce qu'ils sont faux une fois, mais parce qu'ils deviennent le système de câblage par défaut.

D'où la recommandation : modulariser le processus de démarrage à part et se doter d'une stratégie globale et cohérente de résolution des dépendances majeures (p. 155).

| | Construction | Usage |
|---|---|---|
| Moment | démarrage | runtime |
| Responsabilité | instancier, câbler | exécuter la logique métier |
| Connaissance | connaît les implémentations concrètes | ne connaît que les abstractions |
| Dépendances | partent de `main` vers l'application | aucune flèche vers `main` (figure 11-1, p. 156) |
| Testabilité | remplacée par le test ou le conteneur | testable seule, sans conteneur |

#### Separation of Main (p. 155)

La solution minimale : déplacer toute la construction dans `main`, ou dans des modules appelés par `main`, et concevoir le reste du système en supposant les objets construits et câblés. Le flux de contrôle est lisible, et surtout la direction des flèches de dépendance est **unique** : de `main` vers l'application. L'application ignore l'existence de `main` et du processus de construction ; elle attend que tout soit prêt.

C'est la forme architecturale du Dependency Inversion Principle du chapitre 10, mais le chapitre ne le nomme pas ici. Le coût n'est pas discuté : `main` devient un module omniscient, et rien n'est dit de sa taille, de sa lisibilité ni de son test. La figure 11-1 n'étant présente que par sa légende, la géométrie exacte du « barrier » reste invérifiable.

#### Factories (p. 155-156)

Cas où l'application doit décider **quand** un objet est créé : dans un traitement de commandes, elle doit fabriquer les `LineItem` d'un `Order`. L'ABSTRACT FACTORY permet de lui laisser ce contrôle temporel tout en gardant les détails de fabrication du côté de `main`. L'interface de fabrique est côté application, l'implémentation (`LineItemFactoryImplementation`) côté `main` ; les dépendances pointent toujours de `main` vers l'application. L'application contrôle le moment et peut même fournir des arguments de constructeur spécifiques, sans savoir comment on construit.

La distinction à retenir est celle de deux responsabilités : **le quand** reste au domaine, **le comment** part en configuration. C'est le même partage que dans la suite du chapitre, un degré plus fin.

#### Dependency Injection (p. 157)

La DI est définie comme l'application de l'Inversion of Control à la gestion des dépendances. L'IoC déplace les responsabilités secondaires vers des objets dédiés, ce qui soutient le SRP : un objet ne doit pas s'instancier ses dépendances, il passe cette responsabilité à un mécanisme autoritaire — `main` ou un conteneur.

Le chapitre gradue les formes :

- **JNDI** est une DI *partial* : l'appelant ne choisit pas le type retourné, mais il résout activement la dépendance (`jndiContext.lookup(...)`).
- **DI véritable** : la classe est complètement passive ; elle expose des setters, des arguments de constructeur, ou les deux. Le conteneur instancie et câble, à partir d'un fichier de configuration ou d'un module de construction. Spring est donné comme le conteneur de référence en Java.

Le chapitre répond ensuite à l'objection LAZY : la plupart des conteneurs ne construisent qu'à la demande, et beaucoup savent invoquer des fabriques ou créer des proxys, ce qui permet LAZY-EVALUATION et des optimisations comparables. La note 5 tempère : « Don't forget that lazy instantiation/evaluation is just an optimization and perhaps premature! » (p. 157). Le gain de la DI est que le domaine ne contient plus de référence à la construction ; son coût — erreurs de câblage déplacées du compilateur vers le runtime, indirection qui brouille la navigation — n'est pas examiné.

### 11.3 Scaling Up (p. 157-160)

La croissance urbaine sert encore de modèle : routes étroites puis pavées puis élargies, petits bâtiments remplacés par des gratte-ciel, services ajoutés avec la densité. La douleur est réelle — la question classique du conducteur coincé dans un chantier — mais la réponse est que cela n'aurait pas pu se produire autrement : qui justifierait une autoroute six voies traversant un bourg qui anticipe sa croissance ?

D'où la formule : « It is a myth that we can get systems "right the first time." » (p. 158). La méthode est celle de l'agilité itérative : n'implémenter que les histoires du jour, puis refactorer et étendre pour celles de demain. TDD et refactoring le rendent possible **au niveau du code**. La question du niveau système est posée explicitement : l'architecture ne demande-t-elle pas une planification préalable ?

La réponse est la thèse du chapitre : les systèmes logiciels sont uniques parce qu'éphémères, et leurs architectures **peuvent** croître par incréments — à condition de maintenir une séparation des préoccupations correcte (p. 158). Le conditionnel porte tout le poids : la croissance incrémentale n'est pas gratuite, elle est la récompense du découplage construit plus haut.

#### Le contre-exemple EJB2 (p. 158-160)

Un Entity Bean est défini comme la représentation en mémoire d'une ligne de table. Pour un `Bank` persistant, il fallait :

1. une interface locale (même JVM) ou distante (JVM séparée) pour les clients — listing 11-1, qui duplique chaque attribut d'adresse en getter et setter, avec `throws EJBException`, plus `getAccounts`, `setAccounts`, `addAccount(AccountDTO)` ;
2. une classe d'implémentation qui étend les types du conteneur et implémente les méthodes de cycle de vie — listing 11-2 : `ejbCreate`, `ejbPostCreate`, `setEntityContext`, `unsetEntityContext`, `ejbActivate`, `ejbPassivate`, `ejbLoad`, `ejbStore`, `ejbRemove`, souvent vides ;
3. un ou plusieurs descripteurs XML de déploiement pour le mapping objet-relationnel, les transactions, la sécurité.

Les conséquences s'enchaînent : la logique métier est couplée au conteneur ; le test unitaire isolé exige de mocker le conteneur — difficile — ou de déployer sur un vrai serveur ; la réutilisation hors EJB2 est pratiquement impossible ; l'héritage entre beans est interdit, ce qui sape l'OO ; les DTO, structures sans comportement, dupliquent les types et imposent du code de recopie.

Le jugement est rétrospectif et sévère, mais il faut le lire pour ce qu'il est : ce n'est pas « les conteneurs sont mauvais », c'est « coupler le domaine au conteneur détruit la testabilité, la réutilisation et l'héritage ». Le chapitre reconnaîtra plus loin (p. 168) que l'EJB2 était surtout adopté parce qu'il était **un standard**.

### 11.4 Cross-Cutting Concerns (p. 160-166)

Une préoccupation transversale traverse les frontières naturelles du domaine : on veut persister tous les objets selon la même stratégie, avec les mêmes conventions de nommage, la même sémantique transactionnelle. En principe, la stratégie se pense de façon modulaire et encapsulée ; en pratique, le même code se répand dans beaucoup d'objets. La formulation précise du problème est le **croisement fin** de deux modularités : le framework est modulaire, le domaine est modulaire, leur intersection ne l'est pas (p. 160). L'architecture EJB « anticipait » l'AOP.

Un aspect est un construit modulaire qui spécifie **où** dans le système un comportement doit être modifié de façon cohérente pour servir une préoccupation, au moyen d'un mécanisme déclaratif ou programmatique succinct. La modification est non invasive : pas d'édition manuelle du code cible.

#### Java Proxies (p. 161-163)

Les proxys dynamiques du JDK ne fonctionnent que sur des interfaces ; pour proxifier des classes, il faut CGLIB, ASM ou Javassist. Le listing 11-3 montre le squelette : une interface `Bank`, un POJO `BankImpl`, un `BankProxyHandler implements InvocationHandler` qui dispatche sur le nom de méthode via réflexion et appelle la base, puis `Proxy.newProxyInstance(...)`.

Le raisonnement est un raisonnement de **coût de lecture** : il y a beaucoup de code, relativement compliqué même pour ce cas simple, et les bibliothèques de manipulation de bytecode sont tout aussi exigeantes ; ce volume et cette complexité rendent le code difficile à garder propre (p. 163). Surtout, un proxy n'offre aucun mécanisme pour désigner des points d'exécution à l'échelle du système : ce n'est donc pas une vraie solution AOP. La note 11 est conceptuellement la plus importante de la section :

> « The real value of an AOP system is the ability to specify systemic behaviors in a concise and modular way. » (p. 163)

Autrement dit : ne pas confondre l'AOP avec ses techniques d'implémentation (interception de méthode, wrapping par proxy). Le critère est la déclarativité, pas le mécanisme.

#### Pure Java AOP Frameworks (p. 163-165)

Spring AOP et JBoss AOP utilisent des proxys en interne pour implémenter des aspects en Java pur — « pure » signifiant sans AspectJ. Le renversement est que l'on écrit le métier en POJO : aucune dépendance aux frameworks d'entreprise, donc plus simple conceptuellement, plus facile à test-driver, à maintenir et à faire évoluer. L'infrastructure — persistance, transactions, sécurité, cache, failover — est déclarée dans des fichiers ou des API.

Le listing 11-4 (Spring 2.5) enchaîne trois beans : `appDataSource` (`BasicDataSource`, driver MySQL, URL, utilisateur), `bankDataAccessObject` (le DAO, avec `dataSource-ref`), `bank` (le modèle, avec `dataAccessObject-ref`). La figure 11-3, « Russian doll of decorators », décrit l'empilement : le client croit appeler `getAccounts()` sur un `Bank`, il parle en fait au décorateur le plus externe d'un ensemble de DECORATOR qui étendent le POJO. On peut ajouter des décorateurs pour les transactions, le cache, etc.

Côté application, deux lignes suffisent pour demander le bean racine au conteneur (`XmlBeanFactory`, `getBean("bank")`). Le code Spring-specific étant minime, l'application est presque entièrement découplée du framework, ce qui élimine les problèmes de couplage d'EJB2. Le XML est verbeux et difficile à lire, concède le chapitre, mais la « policy » qu'il exprime est plus simple que la logique de proxys et d'aspects cachée et générée automatiquement. Le succès de Spring a conduit à la refonte complète d'EJB en version 3, qui suit largement ce modèle déclaratif (XML et/ou annotations Java 5).

Le listing 11-5 montre le `Bank` EJB3 : `@Entity`, `@Table(name = "BANKS")`, `@Id @GeneratedValue`, une classe interne `@Embeddable Address`, un champ `@Embedded Address`, une collection `@OneToMany(cascade = ALL, fetch = EAGER, mappedBy = "bank")`, et des getters/setters ordinaires ; `addAccount` se contente de `account.setBank(this)` puis d'ajouter à la collection. Le code est beaucoup plus propre : des détails d'entité subsistent, mais contenus dans les annotations, donc localisés, et le code reste clair, testable et maintenable. Le chapitre juge le compromis acceptable si les mappings changent peu, et rappelle qu'on peut les déplacer en XML pour retrouver un POJO pur.

#### AspectJ Aspects (p. 166)

AspectJ est l'outil le plus complet : extension de Java avec des aspects de première classe. Les approches Java pur suffisent dans 80 à 90 % des cas — chiffre affirmé sans mesure (p. 166). L'inconvénient est l'adoption : nouveaux outils, nouvelles constructions de langage, nouveaux idiomes. La forme « annotation » d'AspectJ et l'intégration Spring atténuent le coût. La discussion complète est explicitement hors périmètre.

| Mécanisme | Ce qu'il fait | Coût ou limite | Page |
|---|---|---|---|
| Java Proxies (JDK) | `InvocationHandler` + réflexion ; enveloppe des interfaces | volume et complexité ; classes non couvertes sans CGLIB/ASM/Javassist ; pas de points systémiques | 161-163 |
| Spring AOP / JBoss AOP | proxys générés, aspects déclaratifs, POJO préservés | XML verbeux ; « pure Java » = sans AspectJ | 163-165 |
| AspectJ | aspects de première classe, pointcuts | nouveaux outils et nouveau langage ; couvre le reste des cas | 166 |

La progression va du mécanisme explicite à la déclaration, avec un surcroît de puissance à mesure qu'on s'approche d'AspectJ — et un coût d'adoption croissant. Le critère de choix reste celui de la note 11 : combien de mécanisme fuit dans le domaine.

### 11.5 Test Drive the System Architecture (p. 166-167)

Si la logique métier s'écrit en POJO découplés des préoccupations d'architecture, alors l'architecture elle-même peut être test-drivée : elle évolue du simple au sophistiqué en adoptant les technologies à la demande. Le BDUF (Big Design Up Front) n'est pas seulement inutile, il est **nuisible**, pour deux raisons : la résistance psychologique à jeter un effort antérieur, et l'influence des choix d'architecture sur la pensée ultérieure. C'est un argument cognitif, pas économique — et c'est ce qui le rend intéressant.

Les architectes de bâtiment doivent faire du BDUF parce qu'une structure physique ne se réorganise pas radicalement une fois construite. Le logiciel a sa propre *software physics*, mais le changement radical y est économiquement faisable **si** la structure sépare efficacement ses préoccupations. On peut donc partir d'une architecture « naively simple » mais bien découplée, livrer vite, puis ajouter l'infrastructure. Les plus grands sites web sont convoqués comme preuve — sans nom, sans chiffre.

Nuance importante : pas de projet « rudderless ». On garde des attentes sur la portée, les objectifs, le calendrier et la structure générale ; on garde surtout la capacité de changer de cap. EJB est donné comme exemple d'API sur-ingénierée, et le chapitre généralise : même une bonne API peut être de trop, et une bonne API devrait largement disparaître de la vue la plupart du temps (p. 167), afin que l'effort créatif aille aux histoires utilisateur.

Le récapitulatif mérite d'être cité parce qu'il condense tout le chapitre :

> « An optimal system architecture consists of modularized domains of concern, each of which is implemented with Plain Old Java (or other) Objects. » (p. 167)

Avec l'intégration par aspects ou outils équivalents, cette architecture se test-drive « just like the code ». L'expression est plus forte que la démonstration : aucun exemple de test d'architecture n'est donné.

### 11.6 Optimize Decision Making (p. 167-168)

La modularité et la séparation des préoccupations rendent possible une gestion décentralisée : dans un système assez grand, personne ne peut prendre toutes les décisions. Deux règles : confier les responsabilités aux plus qualifiés, et **retarder** les décisions jusqu'au dernier moment possible. Ce n'est ni de la paresse ni de l'irresponsabilité : c'est la condition d'un choix informé, avec le maximum de retours client, de réflexion et d'expérience d'implémentation.

> « A premature decision is a decision made with suboptimal knowledge. » (p. 168)

La souplesse du POJO modularisé permet des décisions just-in-time et réduit leur complexité. Le chapitre ne dit pas quelles décisions sont **irréversibles** — format de données, protocole exposé, verrou fournisseur — alors que ce sont précisément celles pour lesquelles « attendre » n'est pas une option. C'est la limite pratique de la maxime.

### 11.7 Use Standards Wisely, When They Add Demonstrable Value (p. 168)

La construction est une industrie mature, avec des pièces, des méthodes et des standards optimisés par des siècles de pression. Le logiciel imite parfois mal ce modèle : beaucoup d'équipes ont choisi EJB2 **parce que c'était un standard**, même quand un design plus léger aurait suffi ; d'autres se sont obsédées sur des standards très médiatisés et ont perdu de vue la valeur pour le client.

Les bénéfices des standards sont réels : réutiliser idées et composants, recruter des gens expérimentés, encapsuler de bonnes idées, câbler des composants. Mais le processus de standardisation peut être trop lent pour l'industrie, et certains standards perdent le contact avec les besoins réels de leurs adoptants. Le titre donne le critère — « when they add demonstrable value » — sans fournir la méthode de démonstration. L'ironie historique n'est pas relevée : EJB3 est devenu un standard en adoptant le modèle de Spring, c'est-à-dire une pratique de facto consacrée ensuite de jure.

### 11.8 Systems Need Domain-Specific Languages (p. 168-169)

La construction a un vocabulaire, des idiomes, des patterns qui transmettent l'information essentielle avec concision. Le logiciel connaît un regain d'intérêt pour les DSL : petits langages de script séparés, ou API dans un langage standard, qui permettent d'écrire du code comme une prose structurée qu'un expert du domaine pourrait écrire.

Un bon DSL minimise l'écart de communication entre le concept métier et le code qui l'implémente ; si l'on implémente dans le langage de l'expert, le risque de traduction fautive diminue. Les DSL élèvent le niveau d'abstraction au-dessus des idiomes de code et des patterns, et laissent révéler l'intention au bon niveau. D'où la conclusion :

> « Domain-Specific Languages allow all levels of abstraction and all domains in the application to be expressed as POJOs […] » (p. 169)

JMock est cité comme exemple d'API Java qui crée un DSL. Mais le chapitre ne montre aucun DSL concret, ne distingue pas DSL interne (API fluent) et externe (langage dédié), et ne discute ni le coût de construction ni le coût de maintenance d'un langage maison. L'affirmation finale est plus un programme qu'un résultat.

### 11.9 Conclusion et bibliographie (p. 169-170)

Une architecture invasive submerge la logique métier et détruit l'agilité ; quand le domaine est obscurci, les bugs se cachent plus facilement et les histoires deviennent plus dures à implémenter ; l'agilité compromise, la productivité baisse et les bénéfices du TDD se perdent. À tous les niveaux d'abstraction, l'intention doit être claire — ce qui suppose des POJO et des mécanismes de type aspect, non invasifs. La dernière phrase est un garde-fou contre l'over-engineering du chapitre lui-même : « never forget to use the simplest thing that can possibly work » (p. 169).

La bibliographie (p. 169-170) est technique et datée : Alexander, AOSD, ASM, AspectJ, CGLIB, Colyer, DSL, Fowler (IoC/DI), Goetz, Javassist, JBoss, JMock, Kolence, Spring, Mezzaros, GOF. Elle sert de carte des outils, pas de corpus théorique.

---

## Chapitre 12 — Emergence (p. 171-176)

### 12.1 Getting Clean via Emergent Design (p. 171-172)

Le chapitre s'ouvre par trois questions rhétoriques : et si quatre règles simples suffisaient à produire de bons designs ? si elles donnaient accès à des principes comme SRP et DIP ? si elles faisaient **émerger** le design ? La référence est Kent Beck et ses quatre règles du Simple Design (`[XPE]`). Le mot clé est « emergence » : on n'applique pas un design, on suit des règles locales et une structure apparaît.

| Règle | Question de vérification | Page |
|---|---|---|
| 1. Runs all the tests | La suite passe-t-elle entièrement, tout le temps ? Le système est-il vérifiable ? | 172 |
| 2. Contains no duplication | Deux lignes identiques ou similaires, deux implémentations du même savoir ? | 173-175 |
| 3. Expresses the intent | Un lecteur devine-t-il la responsabilité au nom et le propos à la taille ? | 175-176 |
| 4. Minimizes classes and methods | Le découpage ne fabrique-t-il pas plus de pièces que le problème n'en demande ? | 176 |

L'ordre est un ordre de **priorité**, pas une séquence de projet : en cas de conflit, la règle 1 l'emporte sur la 2, la 2 sur la 3, la 3 sur la 4. Le chapitre affirme que les règles sont données par ordre d'importance (p. 172), ce qui implique cette procédure d'arbitrage sans l'expliciter.

### 12.2 Simple Design Rule 1: Runs All the Tests (p. 172)

Un design doit produire un système qui fait ce qui est prévu ; un design parfait sur le papier mais invérifiable rend tout l'effort papier douteux. La définition opératoire : est testable un système testé de façon complète et qui passe tous ses tests tout le temps. D'où la formule : « Systems that aren't testable aren't verifiable. » (p. 172), et la conclusion plus radicale qu'un système non vérifiable ne devrait jamais être déployé.

Le raisonnement central est une boucle de rétroaction, pas une preuve :

1. rendre le système testable pousse à des classes petites et à responsabilité unique ;
2. il est plus facile de tester des classes conformes au SRP ;
3. plus on écrit de tests, plus on pousse vers ce qui est simple à tester ;
4. le couplage serré rend les tests difficiles, donc on emploie DIP, injection de dépendances, interfaces, abstraction ;
5. le design s'améliore encore.

Le chapitre s'en étonne lui-même : une règle simple et évidente — avoir des tests et les exécuter en continu — agit de façon remarquable sur les objectifs OO de faible couplage et forte cohésion. Écrire des tests conduit à de meilleurs designs (p. 172). C'est la thèse la plus forte du chapitre, et elle repose sur une plausibilité d'expérience, pas sur une mesure.

### 12.3 Simple Design Rules 2–4: Refactoring (p. 172)

Une fois les tests en place, on est autorisé à nettoyer. On refactore par incréments : toutes les quelques lignes ajoutées, on s'arrête, on se demande si le design vient de se dégrader, on nettoie, on relance les tests. La présence des tests supprime la peur de casser — c'est le lien explicite avec le chapitre 9.

Pendant ce refactoring, on peut appliquer tout le corpus du bon design : augmenter la cohésion, réduire le couplage, séparer les préoccupations, modulariser, réduire fonctions et classes, mieux nommer. Les règles 2 à 4 ne sont donc pas trois activités séparées : ce sont les **critères** du refactoring continu. Cette lecture est la plus utile pour un agent, car elle transforme quatre slogans en une seule boucle : test → constat de dégradation → nettoyage → test.

### 12.4 No Duplication (p. 173-175)

« Duplication is the primary enemy of a well-designed system. » (p. 173). Elle représente travail, risque et complexité supplémentaires. Le chapitre distingue plusieurs formes : lignes identiques, lignes similaires (qu'on peut rapprocher pour mieux les factoriser), et duplication d'implémentation.

| Forme | Exemple du chapitre | Remède |
|---|---|---|
| Lignes identiques | `dispose()`, `System.gc()`, réaffectation dans deux méthodes | extraire `replaceImage` |
| Lignes similaires | `scaleToOneDimension` et `rotate` | normaliser, puis extraire |
| Duplication d'implémentation | `isEmpty` avec un booléen, `size` avec un compteur | exprimer l'un par l'autre |
| Duplication de haut niveau | `accrueUSDivisionVacation` / `accrueEUDivisionVacation` | TEMPLATE METHOD |

Le cas `isEmpty`/`size` est le plus abstrait et le plus utile : deux implémentations séparées, c'est deux fois le même savoir — la définition de la vacuité — avec deux risques de désynchronisation. La solution `return 0 == size();` ne supprime pas seulement des lignes, elle **dérive** une définition de l'autre.

Le cas `replaceImage` est minuscule : `scaleToOneDimension` et `rotate` partagent `image.dispose(); System.gc(); image = newImage;`. Extraire ce bloc paraît disproportionné ; c'est précisément l'argument du chapitre : un système propre exige la volonté d'éliminer la duplication, même sur quelques lignes (p. 173). Et l'effet secondaire est la découverte : en extrayant, on voit une violation du SRP, on peut déplacer la méthode dans une autre classe, élever sa visibilité, et un collègue la réutilisera ailleurs. C'est la « reuse in the small » qui, selon le texte, fait fondre la complexité et conditionne la « reuse in the large » (p. 174) — une affirmation de principe, non mesurée.

Le TEMPLATE METHOD traite la duplication de plus haut niveau. `VacationPolicy` contient deux méthodes qui calculent les heures, appliquent les minimums légaux, puis passent à la paie ; seul le calcul des minimums diffère (US vs EU). La refactorisation extrait `accrueVacation()` qui appelle `calculateBaseVacationHours()`, `alterForLegalMinimums()` (abstraite) et `applyToPayroll()` ; `USVacationPolicy` et `EUVacationPolicy` remplissent le trou. Le raisonnement est celui d'un **algorithme à emplacements variables** : la partie stable devient un squelette, la partie variable une méthode abstraite. Le chapitre ne signale pas que ce remède introduit de l'héritage, donc du couplage — précisément ce que le chapitre 10 recommandait de surveiller.

### 12.5 Expressive (p. 175-176)

La thèse économique : l'essentiel du coût d'un projet est la maintenance à long terme ; pour réduire les défauts lors d'un changement, il faut pouvoir comprendre ce que fait le système ; plus le système est complexe, plus la compréhension prend du temps et plus la méprise est probable. Le code doit donc exprimer clairement l'intention de son auteur.

Les moyens énumérés :

- **les noms** : entendre un nom de classe ou de fonction sans être surpris par ses responsabilités ;
- **la taille** : fonctions et classes petites, donc faciles à nommer, écrire, comprendre ;
- **la nomenclature standard** : nommer les classes avec les patterns qu'elles implémentent (`COMMAND`, `VISITOR`) est un acte de communication ;
- **les tests** : des tests bien écrits servent de documentation par l'exemple et donnent une idée rapide de ce qu'est une classe.

Le moyen le plus important est le moins outillé : **essayer**. On obtient souvent un code qui marche, puis on passe au problème suivant sans le rendre lisible. Le rappel est sec : « the most likely next person to read the code will be you » (p. 176). La conclusion est un appel à l'artisanat — choisir de meilleurs noms, découper les grandes fonctions, prendre soin de ce qu'on a créé — et le texte rappelle que l'attention est une ressource précieuse (p. 176).

### 12.6 Minimal Classes and Methods (p. 176)

Contrepoids explicite aux trois premières règles : l'élimination de la duplication, l'expressivité et le SRP peuvent être poussés trop loin, jusqu'à produire une multitude de classes et de méthodes minuscules. La règle demande donc de garder bas les **comptes**. Deux dogmes sont nommés : l'interface obligatoire pour chaque classe, et la séparation systématique des champs (data classes) et des comportements (behavior classes). Il faut leur résister et adopter une approche pragmatique.

Le chapitre assume la hiérarchie : c'est la règle la moins prioritaire. Mieux vaut des tests, pas de duplication et de l'expression qu'un compte bas. On notera la tension avec le chapitre 10, qui refusait précisément de mesurer une classe en lignes ou en méthodes : ici, le compte revient comme indicateur, mais seulement comme frein, jamais comme objectif.

### 12.7 Conclusion et bibliographie (p. 176)

Aucun ensemble de pratiques ne remplace l'expérience — la réponse est nette. Mais les pratiques du livre sont une forme cristallisée de décennies d'expérience, et le Simple Design encourage et permet d'adhérer à des principes et patterns qui prendraient sinon des années à apprendre. Bibliographie : `[XPE]` (Beck, *Extreme Programming Explained*, 1999) et `[GOF]`.

---

## Chapitre 13 — Concurrency (p. 177-192)

Le chapitre est signé Brett L. Schuchert et s'ouvre sur une épigraphe de James O. Coplien : « Objects are abstractions of processing. Threads are abstractions of schedule. » (p. 177). Il annonce d'emblée son statut : la concurrence est un sujet de livre entier, et ce chapitre n'est qu'un survol, avec un tutoriel plus détaillé dans « Concurrency II » à la page 317 — c'est-à-dire l'annexe A. Cette annonce structure toute la lecture : le chapitre donne des principes et des heuristiques, pas des preuves ni des algorithmes complets.

### 13.1 Why Concurrency? (p. 178-179)

« Writing clean concurrent programs is hard—very hard. » (p. 178). Le constat d'entrée est aussi une mise en garde : le code multithread peut sembler correct en surface et être cassé en profondeur ; il fonctionne jusqu'à la mise sous charge.

La définition est la plus citée du chapitre :

> « Concurrency is a decoupling strategy. It helps us decouple what gets done from when it gets done. » (p. 178)

En mono-thread, le *quoi* et le *quand* sont si fortement couplés que l'état de l'application se lit dans la pile d'appels : un point d'arrêt, ou une séquence de points d'arrêt, suffit à connaître l'état. Découpler les deux améliore le débit et la structure : l'application ressemble à plusieurs petits ordinateurs qui collaborent plutôt qu'à une grande boucle principale, ce qui peut la rendre plus compréhensible et séparer les préoccupations.

Le modèle servlet est l'exemple structurel : le conteneur gère partiellement la concurrence, les servlets s'exécutent de façon asynchrone à chaque requête, le programmeur ne gère pas toutes les requêtes entrantes, et chaque exécution vit « in its own little world ». Le bémol est immédiat : le découplage du conteneur est « far less than perfect », et le programmeur doit rester très attentif. Les bénéfices structurels demeurent, mais ils ne dispensent pas de comprendre.

Trois motifs non structurels sont ensuite donnés :

1. **Agrégateur d'information** : un programme mono-thread interroge les sites l'un après l'autre ; il doit finir en moins de 24 h ; à mesure que les sites s'ajoutent, il dépasse le délai ; le temps est passé à attendre l'I/O sur les sockets ; le multithread permet d'attaquer plusieurs sites à la fois.
2. **Réactivité** : un système traite un utilisateur à la fois, une seconde par utilisateur ; correct pour quelques utilisateurs, mais la file s'allonge ; personne ne veut attendre derrière 150 autres.
3. **Parallélisme de calcul** : de grands jeux de données ne donnent une solution complète qu'après traitement de tous ; on peut les répartir sur plusieurs machines.

Le chapitre les traite comme trois exemples de « concurrence », alors qu'ils appellent des modèles différents : I/O-bound et latence, réactivité par découplage de requêtes, parallélisme de données. Cette indifférenciation est un indice du niveau volontairement introductif.

### 13.2 Myths and Misconceptions (p. 179-180)

| Mythe | Correction | Page |
|---|---|---|
| La concurrence améliore toujours les performances | Parfois seulement, quand il y a beaucoup de temps d'attente partageable entre threads ou processeurs ; aucune des deux situations n'est triviale | 179 |
| Le design ne change pas quand on écrit du concurrent | Le design d'un algorithme concurrent peut être remarquablement différent ; le découplage quoi/quand a un effet structurel majeur | 179 |
| Comprendre la concurrence est inutile avec un conteneur Web ou EJB | Il faut savoir ce que fait le conteneur et se prémunir contre la mise à jour concurrente et le deadlock | 179 |

Suivent quatre « sound bites » plus équilibrés : la concurrence a un coût en performance et en code ; la concurrence correcte est complexe même pour des problèmes simples ; les bugs de concurrence ne sont généralement pas reproductibles, donc souvent ignorés comme des one-offs alors que ce sont de vrais défauts ; la concurrence exige souvent un changement fondamental de stratégie de design (p. 179-180).

> « Concurrency bugs aren't usually repeatable, so they are often ignored as one-offs » (p. 180)

C'est la phrase qui justifie tout le reste du chapitre : le problème n'est pas seulement technique, il est **épistémique**. Un défaut qu'on ne peut pas reproduire est un défaut qu'on n'apprend pas.

### 13.3 Challenges (p. 180)

Le cas d'école tient en trois lignes :

```java
public class X {
  private int lastIdUsed;
  public int getNextId() {
    return ++lastIdUsed;
  }
}
```

Deux threads partagent une instance, `lastIdUsed` vaut 42, les deux appellent `getNextId()`. Trois issues sont possibles : 43/44 avec 44, 44/43 avec 44, et 43/43 avec 43. La troisième est la surprenante : les deux threads se marchent dessus, et l'incrément est perdu.

Le chapitre explique pourquoi : il y a de nombreux chemins d'exécution possibles à travers **une seule ligne** de Java, et certains produisent un résultat incorrect. Le nombre exact dépend de ce que fait le JIT du bytecode et de ce que le Java Memory Model considère comme atomique. Une réponse rapide, au niveau du bytecode, donne 12 870 chemins pour deux threads dans `getNextId` ; avec un `long` au lieu d'un `int`, 2 704 156 (p. 180). La plupart sont valides ; le problème est la minorité qui ne l'est pas.

Le chiffre est cité sans dérivation, avec renvoi à « Possible Paths of Execution » (p. 321) et « Digging Deeper » (p. 323) : c'est le premier signe que les démonstrations techniques vivent dans l'annexe A. La leçon immédiate, elle, est autosuffisante : `++` n'est pas atomique, et la probabilité d'un entrelacement fautif n'est pas proportionnelle à la simplicité du code.

### 13.4 Concurrency Defense Principles (p. 180-182)

Quatre principes, chacun avec son geste concret et son risque visé.

**SRP.** Une méthode, une classe, un composant doit avoir une seule raison de changer ; la concurrence est une raison suffisante en soi, donc elle mérite d'être séparée. Trois arguments : le code de concurrence a son propre cycle de vie (développement, changement, réglage) ; ses défis sont différents et souvent plus difficiles ; le nombre de façons dont il peut échouer est déjà suffisant sans la charge du code applicatif alentour. Recommandation : « Keep your concurrency-related code separate from other code. » (p. 181).

**Limiter la portée des données.** Deux threads modifiant le même champ d'un objet partagé interfèrent. La solution est `synchronized` autour d'une section critique, mais il faut en **restreindre le nombre** : plus il y a d'endroits où la donnée partagée est mise à jour, plus on risque d'en oublier un — ce qui casse tout le code qui modifie cette donnée —, plus il faut d'efforts dupliqués pour tout garder (violation de DRY), et plus il est difficile de localiser des défaillances déjà difficiles à trouver. Recommandation : encapsulation sévère, accès fortement limité aux données partageables.

**Copier les données.** Éviter le partage plutôt que le protéger : copier des objets et les traiter en lecture seule, ou copier par thread, collecter les résultats, fusionner en mono-thread. L'objection du coût de création est traitée pragmatiquement : il faut expérimenter ; si les copies évitent la synchronisation, l'économie du verrou intrinsèque devrait probablement compenser la création et le GC (p. 182). C'est un pari empirique, pas un théorème.

**Indépendance des threads.** Écrire chaque thread comme s'il était seul au monde, avec des données provenant d'une source non partagée et stockées en variables locales. L'exemple est `HttpServlet` : `doGet` et `doPost` reçoivent tout en paramètres, chaque servlet agit comme sa propre machine, et tant qu'il n'utilise que des locales, il ne peut pas provoquer de problème de synchronisation. Le bémol est réaliste : la plupart des applications finissent par partager des ressources, ne serait-ce que des connexions à la base. Recommandation : partitionner les données en sous-ensembles indépendants, traités par des threads indépendants, éventuellement sur des processeurs différents.

### 13.5 Know Your Library (p. 182-183)

Java 5 apporte quatre conseils : utiliser les collections thread-safe fournies ; utiliser le framework d'`Executor` pour les tâches indépendantes ; préférer les solutions non bloquantes quand c'est possible ; se rappeler que plusieurs classes de la bibliothèque ne sont **pas** thread-safe.

Les collections thread-safe viennent de Doug Lea (`[Lea99]`), dont les travaux ont rejoint le JDK dans `java.util.concurrent`. Elles sont sûres et performantes ; `ConcurrentHashMap` se comporte mieux que `HashMap` dans presque toutes les situations, autorise lectures et écritures simultanées, et offre des méthodes pour des opérations composites qui ne seraient pas thread-safe autrement. Si Java 5 est l'environnement de déploiement, il faut commencer par `ConcurrentHashMap`.

Le chapitre cite ensuite trois classes, dont la présentation est brouillée par l'extraction (les définitions se chevauchent) : `ReentrantLock`, un verrou qui peut être acquis dans une méthode et libéré dans une autre ; `Semaphore`, le sémaphore classique, un verrou avec un compteur ; `CountDownLatch`, un verrou qui attend un nombre d'événements avant de libérer tous les threads en attente, ce qui leur donne une chance équitable de démarrer ensemble.

Recommandation : connaître `java.util.concurrent`, `java.util.concurrent.atomic`, `java.util.concurrent.locks`. Le chapitre ne dit rien de la taille des pools, du choix entre verrou et primitive atomique, ni du coût réel des structures ; il renvoie à la bibliothèque comme à une boîte à outils dont il faut connaître le contenu avant de bricoler.

### 13.6 Know Your Execution Models (p. 183-185)

Cinq définitions précèdent les modèles, également malmenées par la mise en page :

- **Bound resource** : ressource de taille ou de nombre fixe (connexions à la base, buffers d'écriture/lecture de taille fixe).
- **Mutual exclusion** : un seul thread accède à la donnée ou à la ressource partagée à la fois.
- **Starvation** : un thread ou un groupe est empêché de progresser pendant très longtemps, ou pour toujours — par exemple si les threads rapides passent toujours d'abord.
- **Deadlock** : deux threads ou plus s'attendent mutuellement ; chacun détient une ressource que l'autre exige.
- **Livelock** : threads en lockstep, chacun essayant d'avancer mais trouvant l'autre « in the way » ; par résonance, ils réessaient sans progresser.

| Modèle | Schéma | Risque principal |
|---|---|---|
| **Producer-Consumer** | des producteurs déposent du travail dans une file bornée ; des consommateurs le retirent ; la file est la ressource bornée ; signaux de non-vacuité et de non-saturation | producteurs bloqués faute d'espace, consommateurs bloqués faute d'élément ; deadlock si la signalisation est incorrecte |
| **Readers-Writers** | ressource surtout lue, parfois mise à jour ; il faut équilibrer débit, correction et famine | famine des writers si les lecteurs sont continus ; chute du débit si les writers sont prioritaires ; information périmée |
| **Dining Philosophers** | N threads autour d'une table, N ressources ; chacun a besoin de deux ressources voisines | deadlock, livelock, dégradation du débit et de l'efficacité |

Le modèle producteur-consommateur est décrit avec précision : la file est la ressource bornée, les producteurs attendent de l'espace, les consommateurs attendent un élément, et la coordination passe par des signaux mutuels. Le chapitre ne fournit pas de classe `ThreadSafeQueue` : la file sûre dont il parle est cette file bornée (p. 184), et l'outillage concret est celui de `java.util.concurrent` (p. 182-183). Le modèle lecteurs-écrivains est présenté comme un arbitrage : la stratégie simple — le writer attend qu'il n'y ait plus de lecteurs — famine les writers si les lecteurs ne s'arrêtent jamais ; donner la priorité aux writers dégrade le débit. Le modèle des philosophes est la version générique de la compétition pour des ressources dans les applications d'entreprise.

Le chapitre affirme que la plupart des problèmes rencontrés seront une variation de ces trois-là, et recommande de les étudier et de les réimplémenter soi-même. L'affirmation est forte et légèrement contredite par le chapitre lui-même : le cas `getNextId` de la p. 180 n'est **aucun** des trois modèles — c'est une course sur une donnée, pas une coordination de ressources. Les trois modèles couvrent la contention ; ils ne couvrent pas la visibilité mémoire ni l'atomicité, qui sont pourtant le cœur du « Challenges ».

### 13.7 Beware Dependencies Between Synchronized Methods (p. 185)

`synchronized` protège une méthode individuelle. Si plusieurs méthodes synchronisées coexistent sur la même classe partagée, le système peut être incorrect : chaque méthode est atomique, mais la **séquence** d'appels ne l'est pas. Deux threads peuvent s'intercaler entre le premier et le second appel et voir un état intermédiaire.

Recommandation : « Avoid using more than one method on a shared object. » (p. 185). Quand ce n'est pas possible, trois remèdes : le **Client-Based Locking**, où le client verrouille le serveur avant le premier appel et s'assure que l'étendue du verrou couvre le dernier appel ; le **Server-Based Locking**, où le serveur expose une méthode qui verrouille, appelle toutes les méthodes internes, puis déverrouille ; l'**Adapted Server**, un intermédiaire qui réalise le verrouillage, quand le serveur d'origine ne peut pas être modifié. Le premier remède déplace le protocole de verrouillage chez le client, donc fuite l'encapsulation ; le second est le plus propre mais gonfle l'interface ; le troisième est un cas particulier du second. Le chapitre ne discute pas ce compromis, il énumère.

### 13.8 Keep Synchronized Sections Small (p. 185)

Le mot-clé `synchronized` introduit un verrou ; toutes les sections gardées par le même verrou garantissent qu'un seul thread y circule à la fois. Les verrous sont coûteux : ils créent des délais et ajoutent de la surcharge. Il ne faut donc pas en parsemer le code. Mais les sections critiques doivent être gardées — une section critique étant toute section qui doit être protégée d'un usage simultané pour que le programme soit correct. Le bon design minimise le **nombre** de sections critiques.

Le chapitre vise alors une erreur naïve symétrique : certains programmeurs élargissent leurs sections critiques pour « simplifier ». C'est l'inverse du but : étendre la synchronisation au-delà de la section critique minimale augmente la contention et dégrade les performances (p. 185).

Il y a une tension non résolue avec la section précédente : moins de méthodes synchronisées et des sections plus petites poussent dans des directions opposées dès qu'une opération composite doit être atomique. La résolution est renvoyée à « Increasing Throughput » (p. 333), dans l'annexe A.

### 13.9 Writing Correct Shut-Down Code Is Hard (p. 186)

Un système destiné à rester vivant n'est pas un système qui s'arrête proprement. L'arrêt gracieux est difficile ; les problèmes courants sont des deadlocks avec des threads qui attendent un signal qui ne viendra jamais.

Deux scénarios :

1. Un parent crée plusieurs enfants et attend qu'ils finissent tous avant de libérer ses ressources. Si un enfant est deadlocké, le parent attend indéfiniment et le système ne s'arrête jamais.
2. Un système reçoit l'ordre de s'arrêter ; le parent demande aux enfants d'abandonner et de finir. Si deux enfants formaient un couple producteur/consommateur, le producteur peut recevoir le signal et s'arrêter vite ; le consommateur, qui attendait un message du producteur, reste bloqué et ne peut pas recevoir le signal d'arrêt ; le parent ne finit jamais.

Le chapitre en tire une expectation, pas une technique : il faudra passer beaucoup de temps à faire fonctionner l'arrêt. Recommandation : « Think about shut-down early and get it working early. » (p. 186), et relire les algorithmes existants, parce que c'est probablement plus dur qu'on ne le croit. Aucun patron d'arrêt (poison pill, interruption coopérative, timeout, état `shutdown`) n'est donné ici ; sur le deadlock, le chapitre renvoie à l'annexe A (p. 335).

### 13.10 Testing Threaded Code (p. 186-190)

Le cadrage est honnête : prouver la correction est impraticable ; le test ne garantit pas la correction ; un bon test minimise le risque. Vrai en mono-thread, et nettement plus complexe dès deux threads et des données partagées.

La recommandation principale est une **politique de test**, pas une technique : écrire des tests qui ont le potentiel d'exposer des problèmes, les exécuter fréquemment, avec différentes configurations programmatiques et système, et sous charge ; si un test échoue, traquer l'échec ; ne jamais l'ignorer parce qu'il passe à l'exécution suivante (p. 186). Sept recommandations plus fines suivent : traiter les échecs sporadiques comme des bugs de threading candidats ; faire marcher le code non threadé d'abord ; rendre le code threadé pluggable ; le rendre tunable ; exécuter avec plus de threads que de processeurs ; exécuter sur différentes plateformes ; instrumenter pour forcer les échecs.

#### Treat Spurious Failures as Candidate Threading Issues (p. 187)

Le code threadé échoue d'une manière qui « simply cannot fail ». La plupart des développeurs n'ont pas d'intuition de l'interaction entre threads — « authors included » — et les symptômes peuvent apparaître une fois sur mille ou un million. Les tentatives de reproduction sont frustrantes, ce qui conduit à classer l'échec en rayon cosmique, glitch matériel ou one-off. La consigne renverse la charge de la preuve : « It is best to assume that one-offs do not exist. » (p. 187). Plus on ignore ces one-offs, plus on construit de code sur une approche potentiellement fautive.

#### Get Your Nonthreaded Code Working First (p. 187)

Évidence utile : faire fonctionner le code hors des threads. Cela signifie généralement des POJO appelés par les threads, non conscients du threading, donc testables hors de l'environnement threadé. Plus le système tient dans de tels POJO, mieux c'est. Recommandation : ne pas chasser en même temps un bug de threading et un bug ordinaire.

#### Make Your Threaded Code Pluggable (p. 187)

Pouvoir exécuter dans plusieurs configurations : un thread, plusieurs, variable en cours d'exécution ; interaction avec du réel ou un test double ; test doubles rapides, lents, variables ; tests configurés pour N itérations. C'est la version concurrence de l'injection de dépendances : la configuration est un paramètre, pas une constante.

#### Make Your Threaded Code Tunable (p. 187-188)

Trouver le bon équilibre de threads demande des essais et des erreurs. Il faut tôt mesurer les performances sous différentes configurations, permettre de régler facilement le nombre de threads, envisager de le changer à chaud, et éventuellement l'auto-réglage selon le débit et l'utilisation système. Aucun algorithme de dimensionnement n'est donné.

#### Run with More Threads Than Processors (p. 188)

Les problèmes apparaissent lors des changements de tâche. Pour encourager le *task swapping*, il faut plus de threads que de processeurs ou de cœurs : plus les échanges sont fréquents, plus on a de chances de rencontrer une section critique manquante ou un deadlock. C'est une stratégie de **détection probabiliste**, pas une preuve ; le chapitre ne discute pas la sursouscription comme problème de performance en production.

#### Run on Different Platforms (p. 188)

Récit daté : en 2007, un cours de programmation concurrente est développé sous OS X et présenté sous Windows XP dans une VM. Les tests censés démontrer des conditions d'échec échouaient moins souvent sous XP que sous OS X, alors que le code testé était connu comme incorrect. Les politiques de threading diffèrent selon les OS. La note 16 ajoute que le modèle Java ne garantit pas le threading préemptif, même si les OS modernes le fournissent « for free ». Recommandation : exécuter sur toutes les plateformes cibles, tôt et souvent.

#### Instrument Your Code to Try and Force Failures (p. 188-190)

Les défauts de concurrence se cachent : les tests simples ne les exposent pas, et ils peuvent n'apparaître qu'une fois par heures, jours ou semaines. La raison est combinatoire : sur les milliers de chemins possibles à travers une section vulnérable, très peu échouent ; la probabilité d'emprunter un chemin fautif est donc extrêmement faible.

Pour augmenter les chances, on instrumente le code afin de changer l'ordre d'exécution, via `Object.wait()`, `Object.sleep()`, `Object.yield()` et `Object.priority()`. Deux options : à la main, ou automatisée.

**Hand-Coded** (p. 189). On insère les appels soi-même. L'exemple est `nextUrlOrNull()` : après `urlGenerator.next()`, on ajoute `Thread.yield(); // inserted for testing.` Le commentaire est important : si le code casse, ce n'est pas à cause du `yield`, c'est parce qu'il était déjà cassé et que le `yield` a rendu la faute visible. Les problèmes sont nombreux : où placer l'appel, quel appel choisir, le ralentissement en production, et surtout l'approche « shotgun » — on peut ou non trouver un défaut, les probabilités ne sont pas de son côté. D'où le besoin d'une instrumentation réservée aux tests et de configurations variées ; découper le système en POJO ignorants du threading et en classes qui contrôlent le threading facilite le placement, et permet de multiplier les « test jigs » qui invoquent les POJO sous différents régimes de `sleep`, `yield`, etc.

**Automated** (p. 189-190). On peut instrumenter par AOP, CGLIB ou ASM. L'exemple est une classe `ThreadJigglePoint` avec une méthode `jiggle()` vide, appelée à plusieurs endroits :

```java
ThreadJigglePoint.jiggle();
String url = urlGenerator.next();
ThreadJigglePoint.jiggle();
updateHasNext();
ThreadJigglePoint.jiggle();
```

Un aspect choisit au hasard entre ne rien faire, dormir ou céder. Ou bien la classe a deux implémentations : une version no-op en production, une version qui tire un nombre aléatoire et choisit entre sleep, yield et passage direct. Mille exécutions avec jiggling peuvent débusquer des défauts ; si les tests passent, on peut au moins dire qu'on a fait preuve de diligence. Le chapitre juge l'outil simpliste mais raisonnable, et cite ConTest d'IBM comme version plus sophistiquée. La formule qui résume : « The point is to jiggle the code so that threads run in different orderings at different times. » (p. 190). Le source contient une coquille (`ThreadJiglePoint`) : artefact d'impression.

### 13.11 Conclusion et bibliographie (p. 190-191)

Le code concurrent est difficile à écrire correctement ; du code simple à suivre devient cauchemardesque avec plusieurs threads et des données partagées. Il faut donc écrire proprement, avec rigueur, sous peine de défaillances subtiles et peu fréquentes.

Le programme de la conclusion tient en cinq gestes. **SRP d'abord** : découper le système en POJO qui séparent le code conscient du threading du code ignorant, et tester le code thread-aware seul, donc petit et focalisé. **Connaître les sources** : plusieurs threads sur des données partagées ou sur un pool commun, avec une attention spéciale aux cas limites — arrêt propre, fin d'itération de boucle. **Connaître la bibliothèque et les algorithmes fondamentaux**, et voir comment les fonctionnalités disponibles soutiennent des problèmes similaires. **Verrouiller juste** : trouver les régions qui doivent l'être, ne pas verrouiller le reste, éviter d'appeler une section verrouillée depuis une autre, garder peu d'objets partagés et une portée étroite, et changer le design des objets partagés pour accommoder les clients plutôt que forcer les clients à gérer l'état partagé. **Attendre et instrumenter** : les problèmes qui n'apparaissent pas tôt sont classés en one-offs et surviennent sous charge ; il faut tester en de nombreuses configurations et plateformes, de façon répétée, et instrumenter tôt, à la main ou automatiquement, pour faire tourner le code threadé le plus longtemps possible avant la production.

Bibliographie : `[Lea99]` (Doug Lea, *Concurrent Programming in Java*, 2e éd., 1999), `[PPP]` (Martin, 2002), `[PRAG]` (Hunt et Thomas, 2000).

### 13.12 Ce que le chapitre affirme, ce qu'il admet, et le renvoi à l'annexe A

**Ce qu'il affirme.** La concurrence est un découplage, pas un accélérateur automatique. Elle exige de séparer le code concurrent du reste (SRP), de réduire et d'encapsuler les données partagées, de préférer les copies et l'indépendance des threads, de connaître la bibliothèque et trois modèles d'exécution, d'éviter les dépendances entre méthodes synchronisées, de garder les sections critiques petites, de traiter l'arrêt comme un problème de premier ordre, et de tester par jiggling sur plusieurs configurations.

**Ce qu'il admet ne pas résoudre.** Il ouvre sur l'aveu que la chose est très difficile, qualifie le sujet de livre entier, concède que la concurrence correcte est complexe même pour des problèmes simples, que les bugs ne sont pas reproductibles, que le test ne garantit rien et que l'arrêt prendra plus de temps que prévu. Il ne fournit ni preuve, ni algorithme complet, ni métrique de test. Le chapitre est explicitement un **survol**.

**Pourquoi l'annexe A.** Les démonstrations retirées sont toutes techniques et localisées :

| Renvoi du chapitre | Page |
|---|---|
| « Client/Server Example » | 317 |
| « Possible Paths of Execution » (les 12 870 chemins) | 321 |
| « Digging Deeper » (le résultat 43/43) | 323 |
| « Dependencies Between Methods Can Break Concurrent Code » | 329 |
| « Increasing Throughput » (taille des sections critiques) | 333 |
| « Deadlock » | 335 |

Le renvoi n'est donc pas un renvoi de confort : il porte les **dérivations** (combinatoire des entrelacements), les **exemples complets** (client/serveur), et les **solutions** aux tensions que le chapitre laisse ouvertes (dépendances entre méthodes, arbitrage débit/contention, deadlock). Un lecteur qui n'a que ce chapitre possède une carte ; celui qui veut le territoire doit aller p. 317 et suivantes — hors de la source présente.

---

## Ce que les chapitres ne disent pas

**Systèmes.** Aucune métrique, aucun seuil, aucun coût. Les trois figures sont absentes de la source : on ne peut vérifier ni la géométrie de la barrière `main`/application, ni l'empilement des décorateurs. Le chapitre affirme qu'un `main` omniscient est préférable au câblage dispersé, mais ne dit rien de sa taille, de sa testabilité, ni du moment où il devient un god module. La DI est présentée par ses gains ; ses coûts — erreurs de câblage à l'exécution, indirection, navigation IDE, cycles de vie — ne sont pas pesés. Le « 80–90 percent » d'AspectJ n'est pas sourcé. Le BDUF est condamné par un argument psychologique et cognitif, jamais par une mesure. « Demonstrable value » n'est pas opérationnalisé. Le DSL n'est illustré par aucun exemple construit, et la distinction DSL interne/externe n'est pas faite. Enfin, « systems » désigne ici l'architecture applicative : malgré la métaphore urbaine, rien n'est dit de l'exploitation, du déploiement, de la supervision, de la sécurité opérationnelle ni des systèmes distribués.

**Émergence.** Les quatre règles sont ordonnées, mais aucune procédure d'arbitrage n'est donnée pour les conflits réels : une duplication peut rendre un test plus lisible, une classe minuscule peut améliorer l'expression, un test lent peut gêner la règle 1. Le chapitre 9 tolérait explicitement un double standard (performance sacrifiée, propreté non) ; le chapitre 12 ne reprend pas cette nuance et semble traiter la duplication comme un mal uniforme. La duplication est définie par l'exemple, pas par un critère : duplication de texte, de savoir, de structure ? Aucun outil, aucun seuil. L'expressivité n'est pas mesurable et le chapitre l'assume. « Minimal classes and methods » réintroduit un comptage que le chapitre 10 refusait. Le TEMPLATE METHOD introduit de l'héritage sans discuter le couplage correspondant. Enfin, tous les exemples sont minuscules : aucune application des quatre règles à une base legacy, où la règle 1 présuppose justement une suite de tests qui n'existe pas.

**Concurrence.** Aucun chiffre de performance, aucun dimensionnement de pool, aucune comparaison verrou/atomique, aucun modèle mémoire (happens-before, `volatile`, final) — tout cela est renvoyé à l'annexe A. Aucune alternative aux threads natifs : pas d'acteurs, pas de STM, pas de concurrence structurée, pas de programmation réactive. Le test est probabiliste : pas de critère d'arrêt statistique, pas de couverture des entrelacements, pas de borne sur le risque résiduel. « Plus de threads que de processeurs » est présenté comme un moyen de détection, sans discuter la sursouscription en production. Les différences de plateforme reposent sur une anecdote de 2007 (OS X vs XP en VM). Les trois modèles d'exécution sont présentés comme couvrant l'essentiel, alors que la course sur `lastIdUsed` n'en relève pas. Enfin, la concurrence distribuée est évoquée par l'exemple de l'agrégateur, mais le chapitre reste entièrement intra-processus : rien sur les horloges, les partitions, la cohérence entre machines.

**Ensemble.** Les trois chapitres ne se citent pas. La même opération — séparer ce qui change pour des raisons différentes — est appelée « separation of concerns » (ch. 11), « SRP / cohésion » (ch. 12) et séparation du code de concurrence (ch. 13), sans que le lien soit fait. Aucun exemple ne traverse les trois échelles : on ne voit jamais un système dont l'architecture POJO, le design émergent et le code concurrent sont montrés ensemble. Les arguments restent des plausibilités d'expérience, des analogies (ville, hôtel, route) et des récits (EJB2, cours de 2007), jamais des mesures. C'est cohérent avec le genre du livre, mais il faut le savoir avant d'en tirer des règles de décision chiffrées.

## Lecture d'agent

**Le test le plus rentable du chapitre 11 : le domaine se teste-t-il sans conteneur ?** Si instancier un objet métier exige un `main`, un conteneur, une base ou un fichier XML, l'architecture est invasive. Un audit peut le vérifier mécaniquement : chercher les imports de frameworks dans le domaine (`javax.ejb`, `org.springframework`, `javax.persistence`), les `new` d'implémentations concrètes dans les classes métier, les singletons paresseux, les `lookup` JNDI. Le remède est un **composition root** : tout le câblage dans `main` ou dans un module dédié, le domaine ne connaissant que des interfaces.

**Choisir un mécanisme AOP par son coût de fuite, pas par sa puissance.** Proxy JDK pour envelopper une interface simple ; Spring/JBoss AOP pour la majorité des cas, avec des POJO ; AspectJ quand il faut des pointcuts à l'échelle du système et que l'équipe accepte l'outillage. Ne pas écrire d'`InvocationHandler` à la main : le chapitre le montre précisément pour décourager. Le critère de la note 11 — spécifier un comportement systémique de façon concise et modulaire — est un bon test de revue : si la déclaration tient en une ligne, c'est de l'AOP ; si elle tient en cinquante lignes de réflexion, c'est un proxy.

**Ne pas confondre « découplé » et « sans dépendances ».** La DI déplace les dépendances, elle ne les supprime pas. Un agent qui inspecte un projet doit regarder la **direction** des flèches (domaine → abstractions, `main` → implémentations), pas l'absence de `new`. Et il doit vérifier la configuration : une erreur de câblage ne se voit plus à la compilation.

**Pour le chapitre 12, appliquer les règles dans l'ordre, comme une checklist de revue.** D'abord : la suite passe-t-elle ? Si non, on s'arrête, rien d'autre n'a de sens. Ensuite : y a-t-il duplication de savoir ? Puis : le nom et la taille expriment-ils l'intention ? Enfin seulement : y a-t-il trop de classes ? Un agent qui inverse l'ordre — découper d'abord, tester ensuite — produit exactement l'échec que le chapitre décrit.

**Détecter la duplication sémantique, pas textuelle.** Le test `isEmpty`/`size` donne la question : une des deux définitions peut-elle s'exprimer à partir de l'autre ? Si oui, il y a duplication de savoir même sans lignes identiques. Un agent peut chercher les dérivations possibles (`return 0 == size()`), les blocs de trois lignes répétés (`dispose/gc/reassign`), et les algorithmes qui ne diffèrent que par une étape (`TEMPLATE METHOD`). Attention à ne pas factoriser une coïncidence : deux blocs identiques qui changeront pour des raisons différentes doivent rester séparés — critère que le chapitre ne donne pas explicitement.

**Utiliser « minimal classes and methods » comme frein, jamais comme objectif.** Refuser une interface par classe, refuser la séparation dogmatique données/comportement, et se méfier d'un découpage qui produit plus de pièces que le problème n'a de concepts. La hiérarchie est explicite : tests > absence de duplication > expressivité > compte.

**Pour la concurrence, l'ordre d'audit est imposé par le chapitre.** 1) Localiser l'état mutable partagé — c'est la vraie source. 2) Compter les sections critiques et vérifier que chaque accès est couvert. 3) Vérifier les **séquences** : deux méthodes synchronisées sur le même objet ne rendent pas la séquence atomique. 4) Vérifier les opérations composites sur les collections thread-safe : `ConcurrentHashMap` protège chaque opération, pas `get` puis `put`. 5) Vérifier l'arrêt : qui attend quel signal, et que se passe-t-il si le producteur meurt avant le consommateur ? 6) Tester avec plus de threads que de cœurs, sur les plateformes cibles, avec jiggling.

**Le réflexe à interdire : élargir les verrous.** Face à une course, un agent peut être tenté d'ajouter `synchronized` partout ou d'élargir les sections critiques. Le chapitre dit l'inverse : les verrous coûtent, les grandes sections augmentent la contention, et multiplier les méthodes synchronisées crée des dépendances. Le bon geste est de **réduire le partage** (copies, données locales, partition), pas d'élargir la protection.

**Ce qu'un agent peut conclure, et ce qu'il ne peut pas.** Il peut établir : la séparation construction/usage, la pureté POJO du domaine, la présence de mécanismes AOP invasifs, l'ordre des quatre règles, les points de partage d'état, la taille des sections critiques, l'existence d'un chemin d'arrêt. Il ne peut pas conclure : que le code est thread-safe (le test ne prouve rien), qu'il tient la charge (aucune mesure), qu'il est exempt de deadlock (aucune analyse donnée), ni que l'architecture évoluera sans coût. Les renvois p. 317-335 sortent de ce fichier : ils sont traités dans `09-appendices.md`. Un rapport qui les cite doit renvoyer à l'annexe A, pas à ce document.

| Vérification | Signal dans le code | Renvoi |
|---|---|---|
| Construction isolée | `new` d'implémentations dans le domaine, `lookup`, singleton paresseux | p. 154-157 |
| Domaine POJO | imports de frameworks dans les classes métier | p. 163-166 |
| AOP non invasive | proxy écrit à la main, XML/annotations déclaratifs | p. 161-166 |
| Tests d'abord | suite absente ou rouge, refactoring sans filet | p. 172 |
| Duplication | deux définitions du même savoir, blocs répétés | p. 173-175 |
| Compte de classes | interface par classe, séparation dogmatique data/behavior | p. 176 |
| État partagé | champs mutables accessibles à plusieurs threads | p. 181-182 |
| Sections critiques | verrou large, plusieurs méthodes synchronisées | p. 185 |
| Arrêt et test | attente de signal sans timeout, pas de jiggling ni de configuration variée | p. 186-190 |

**Le point aveugle à signaler.** Ces trois chapitres donnent des heuristiques de jugement, pas un tableau de bord. Un audit fondé sur eux peut dire où regarder et dans quel ordre ; il ne peut pas produire de taux de couverture, de garantie de sûreté ni de prévision de performance. Toute conclusion chiffrée doit venir d'une mesure extérieure au livre — et toute affirmation sur l'annexe A doit être vérifiée dans l'annexe A.
