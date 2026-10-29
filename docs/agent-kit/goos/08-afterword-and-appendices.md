# Postface et annexes — pages 329-348

Ce fichier couvre quatre ensembles hétérogènes : une postface historique signée Tim Mackinnon, deux annexes techniques (jMock2, Hamcrest) et une bibliographie. La postface et les deux annexes éclairent la même pratique sous trois angles — son origine, son outillage mécanique, l'écriture des assertions qu'elle utilise — et la bibliographie donne la liste des lectures qui entourent le livre. La postface est traitée comme un récit à décrypter (qui parle, ce qui est daté, ce qui est revendiqué) ; les annexes sont décrites par leur périmètre plutôt que recopiées, leurs tableaux d'API n'ayant d'intérêt qu'en situation ; la bibliographie est lue comme une carte d'influences déclarées, avec la prudence que ce statut impose.

## Repères

| Ensemble | Contenu | Pages |
|---|---|---|
| Postface | « A Brief History of Mock Objects », par Tim Mackinnon | 329-333 |
| — | page blanche | 334 |
| Annexe A | « jMock2 Cheat Sheet » | 335-342 |
| Annexe B | « Writing a Hamcrest Matcher » | 343-345 |
| — | page blanche | 346 |
| Bibliographie | 34 entrées, de Abelson à Yourdon | 347-348 |

Un point de statut éditorial d'abord : la postface n'est pas écrite par les deux auteurs du livre mais par Tim Mackinnon, l'un des inventeurs de la technique. Le livre délègue donc son récit d'origine à un tiers partie prenante, ce qui est cohérent avec sa thèse — la technique est collective — mais qui a un effet sur le régime de preuve : on lit un témoignage, pas une histoire documentée.

## La postface : une brève histoire des mock objects (p. 329-333)

### Origines : un rond-point, des getters, un oignon (p. 329-330)

Le récit commence « on a roundabout near Archway station in London in late 1999 » (p. 329). Des membres d'un groupe londonien d'architecture logicielle — Tim Mackinnon, Peter Marks, Ivan Moore et John Nolan (n. 2, p. 329) — discutent d'Agile et de l'effet des tests sur le code, avant même la parution du premier livre sur XP. Le point de départ n'est pas une théorie du test mais une gêne de conception : Mackinnon voit son équipe ajouter des méthodes `get` aux objets pour pouvoir les tester, et juge cela contraire à l'orientation objet. La discussion porte sur la tension entre pragmatisme du test et design objet pur.

Deux images restent de cette soirée. D'abord un collègue, Oli Bye, qui remplace l'API Java Servlet par des bouchons pour tester une application web sans serveur (p. 330). Ensuite un schéma d'oignon dessiné par Nolan, avec la formule « No Getters! Period! » (p. 330) : comment peler et tester les couches sans abîmer le design. La réponse est la composition — les idées de Brad Cox sur les composants, discutées plusieurs fois par le groupe — c'est-à-dire ce qu'on appelle aujourd'hui l'injection de dépendances. La composition n'est donc pas arrivée par le test : elle est arrivée comme remède à une concession de test.

### Connextra : de la pratique au nom (p. 330)

Le lendemain, la petite équipe de Connextra applique l'idée : Tim Mackinnon, Tung Mac et Matthew Cooke, sous la direction de Peter Marks et John Nolan (n. 4, p. 330). Les getters disparaissent, remplacés par des constructeurs prenant en paramètres les objets convoités. L'auteur note la résistance de deux jeunes diplômés et son propre réflexe de développeur Smalltalk, pour qui composition et délégation allaient de soi. L'argument est intéressant : « no getters » est présenté comme un moyen de retrouver une sensation objet dans un langage qui la facilite mal.

Les motifs émergent de l'usage. Les conversations portent de plus en plus sur ce qui doit se passer entre objets, et les variables s'appellent `expectedURL`, `expectedServiceName`. Puis, lassés de déboguer, ils ajoutent `actualURL`, `actualServiceName` pour que les doubles produisent des messages utiles : « Printing the expected and actual values side-by-side showed us immediately what the problem was » (p. 330). Le souci du diagnostic est donc présent dès l'origine, pas ajouté après coup.

Les classes se stabilisent : `ExpectationValue` pour une valeur, `ExpectationList` pour plusieurs valeurs ordonnées, `ExpectationSet` pour des valeurs uniques sans ordre, puis `ExpectationCounter` (ajout de Tung Mac) quand on veut seulement compter les appels. Le nom vient de Peter Marks, après quelques propositions : « mock », utilisable comme nom et comme verbe, et qui « refactored nicely into our code » (p. 330). Le critère de nommage est donc explicitement celui du livre : un mot qui se laisse écrire dans le code.

### Diffusion : XTC, XP2000, et un accueil mitigé (p. 331)

Le groupe crée le London Extreme Tuesday Club (XTC) — Tim Mackinnon, Oli Bye, Paul Simmons et Steve Freeman, le nom étant une trouvaille d'Oli Bye (n. 5, p. 331). Mackinnon y présente l'expérience en la jugeant « such an obvious technique that I'm sure most people do it eventually anyway » ; Steve Freeman objecte que les choses évidentes sont justement les plus difficiles à décrire. La collaboration avec Philip Craig donne le papier XP2000 et la première bibliothèque.

Le récit ne cache pas l'échec relatif : « The XP2000 paper and the initial mock objects library had a mixed reception—for some it was revolutionary, for others it was unnecessary overhead » (p. 331). L'explication avancée est technique : Java n'offrait pas une bonne réflexion au départ, donc beaucoup d'étapes restaient manuelles ou passaient par de la génération de code, et « they couldn't separate the idea from the implementation » (p. 331). C'est la première formulation d'un malentendu que le livre combat : confondre l'outil avec la démarche. La note 6 crédite ensuite Java 1.1 puis EasyMock de Tammo Freese — datation curieuse, puisque le récit situe `Proxy` en Java 1.3 (p. 331) et commence fin 1999 ; il y a là une chronologie approximative qu'il vaut mieux ne pas citer comme exacte.

### La génération Pryce : du paramètre au message (p. 331-332)

Nat Pryce reprend les idées en Ruby, exploite la réflexion du langage pour écrire les attentes en blocs, et — influence de son doctorat sur les protocoles entre composants — déplace l'accent : « from asserting parameter values to asserting messages sent between objects » (p. 331). C'est le basculement conceptuel décisif. Le portage en Java utilise le type `Proxy` de Java 1.3 et des objets `constraint` ; Pryce offre sa bibliothèque au projet et vient travailler chez Connextra.

Ce que cette génération apporte, selon le texte, est d'abord du confort de diagnostic. Les `constraint` produisent des messages explicites, par exemple : « Expected a string parameter beginning with "http" but was called with a value of "ftp.domain.com" » (p. 332). Et Mackinnon en tire une observation de méthode : un message d'échec obscur est souvent le symptôme d'un objet aux trop nombreuses responsabilités (p. 332). Le message d'erreur devient donc un indicateur de conception, pas seulement de confort.

La version est publiée sous le nom Dynamock. Puis l'API grossit jusqu'à devenir difficile à maintenir, notamment à cause du support de plusieurs versions de Java. Steve Freeman, lassé de la duplication syntaxique, introduit une cascade à la Smalltalk ; il remarque ensuite qu'en langage statiquement typé la cascade peut renvoyer une chaîne d'interfaces qui contrôle les méthodes disponibles — « in effect, we could use types to encode a workflow » (p. 332) — et guide la complétion des IDE. Sur un an, Freeman et Pryce en tirent jMock, porté en C# sous le nom NMock. Ils constatent alors qu'ils écrivent en Java un langage d'expression des attentes, et le documentent dans un papier OOPSLA [Freeman06].

### Consolidation : rôles, besoins, propriété des types (p. 332-333)

Trois apports de cette phase. Steve Freeman forge « needs-driven development », inspiré par les premiers textes lean (p. 332). Joe Walnes propose une visualisation en îlots d'objets qui communiquent, et surtout l'idée d'utiliser les mocks pour piloter le design des interfaces entre objets. À l'époque, la technique est perçue — y compris par certains auteurs — comme un simple accélérateur de tests unitaires ; Walnes tranche avec une heuristique : « Only mock types you own » (p. 332).

Le second papier, « Mock Roles not Objects » [Freeman04], corrige la première description, trop centrée sur l'implémentation : l'idée critique est celle des rôles que les objets jouent les uns pour les autres (p. 333). Mackinnon observe que ceux qui utilisent bien les mocks dessinent d'abord, ou jouent les relations avec des cartes CRC, avant de traduire en attentes. Enfin, jMock2 et Hamcrest (les contraintes extraites par Walnes, adoptées par JUnit) ferment la boucle ; la note 7 (p. 332) rappelle que l'adoption des contraintes par NUnit doit à Charlie Poole, et que les matchers ont mis « some extra years » à entrer dans JUnit. La conclusion est mesurée : « there is now a well-documented and polished technique » (p. 333).

### Ce que la postface ajoute au livre

Quatre choses, et pas des moindres. Une **origine datée et située**, qui ancre la technique dans une pratique de code et non dans une théorie. Une **généalogie des erreurs** : les getters ajoutés pour tester, la confusion outil/démarche, l'API qui grossit. Un **critère de nommage** — un mot qui se refactore dans le code — qui éclaire les chapitres consacrés aux noms et à l'expressivité du code. Et une **explication du malentendu central** que le livre affronte : les mocks comme outil de design des relations, et non comme substitut de serveur. La postface apporte enfin ce que les chapitres techniques ne peuvent pas apporter : le témoignage que la démarche a été éprouvée par des équipes réelles — un témoignage, précisément, pas une mesure.

## Annexe A — jMock2 Cheat Sheet (p. 335-342)

### Ce qu'elle couvre

L'annexe est explicitement un aide-mémoire : « This chapter summarizes its features and shows some examples of how to use them » (p. 335), avec renvoi à www.jmock.org pour la documentation complète, et un cadre JUnit 4.6 (JUnit 3 restant supporté). Elle suit l'ordre de construction d'un test : le `Mockery` et son champ unique imposé par `@RunWith(JMock.class)` (p. 336) ; la création des mocks et la nomination obligatoire des doublons de même type, pour la lisibilité des rapports d'échec (p. 336) ; les blocs d'attentes, leur cumul et leur entrelacement avec l'appel au code testé (p. 337) ; la structure d'une attente — compte d'invocation obligatoire, puis `inSequence`, `when`, `will`, `then` facultatifs (p. 338) ; les comptes (`exactly`, `oneOf`, `atLeast`, `atMost`, `between`, `allowing`, `ignoring`, `never`, et leur application à l'objet entier) ; la distinction entre valeurs et matchers d'arguments, avec l'obligation d'homogénéité (p. 339-340) ; les actions standard et les actions personnalisées via l'interface `Action` (p. 341) ; les `Sequence` pour l'ordre (p. 341-342) ; les `States` pour les conditions, avec `when`, `when(...isNot(...))`, `then` (p. 342).

Deux remarques de fond y sont glissées, qui valent plus que la syntaxe. D'une part, la double accolade est assumée comme « a hack, but with a purpose » (p. 337) : sous-classe anonyme plus bloc d'initialisation d'instance, afin de donner une portée à la construction des attentes et de resserrer la complétion IDE ; le texte la rattache explicitement au pattern Builder et au chapitre « Building Up to Higher-Level Programming » (p. 65). D'autre part, `allowing` et `ignoring` sont recommandés pour signaler qu'une attente est un bouchon destiné à « get the test through to the interesting part of the behavior » (p. 339) : la distinction bouchon/attente est donc portée par le choix du verbe, pas par un type différent.

### Ce qu'elle ne couvre pas

Aucune théorie des doubles : pas de taxonomie, pas de critère pour choisir entre mock, stub et fake, pas de discussion du coût de couplage aux attentes. Rien sur les limites de la méthode `Proxy` de Java — donc rien sur les types finaux, les méthodes statiques ou les constructeurs, ce qui s'explique par le style du livre (on mocke des interfaces qu'on possède) mais n'est jamais dit dans l'annexe. Rien sur les tests asynchrones ou multi-threads. Rien sur les outils concurrents : EasyMock est cité en note (p. 331) mais jamais comparé. Rien sur JUnit 3 malgré sa mention. Les exemples sont volontairement minimaux : un `TurtleDriver`, pas un cas réel.

Deux coquilles à signaler, car elles gênent la lecture du seul exemple complet : p. 335, `new TurtleDriver(turtle1, turtle2)` utilise un `turtle1` qui n'est jamais déclaré (le champ s'appelle `turtle`) ; p. 342, `one (turtle).turn(90)` emploie `one`, alors que la forme documentée est `oneOf`. Le reste du texte est cohérent.

### À quoi elle sert dans la démarche du livre

Elle donne le vocabulaire mécanique de la démarche du livre : un `Mockery` représente « its context—the neighboring objects it will communicate with » (p. 336), ce qui recoupe la notion de contexte développée dans les chapitres de conception. L'annexe convertit en gestes les idées de la postface : compter les invocations, ordonner, conditionner par état, décrire les arguments par contraintes. Elle sert à lire et à relire du code de test jMock, et à vérifier qu'une attente dit bien ce qu'elle prétend dire — pas à apprendre quand mocker.

## Annexe B — Écrire un matcher Hamcrest (p. 343-345)

### Ce qu'elle couvre

Le point de départ est un manque : la bibliothèque de matchers de Hamcrest 1.2 ne permet pas toujours d'exprimer précisément ce qu'on veut, et il faut alors écrire le sien. L'annexe définit le contrat — `Matcher` étend `SelfDescribing`, avec `matches()` et `describeMismatch()` — et énonce les deux fonctions d'un matcher : dire si la valeur satisfait la contrainte, et produire une description lisible pour le message d'échec (p. 343).

L'exemple est un `StringStartsWithMatcher`, utilisable comme `assertThat(someString, startsWith("Cheese"))`, avec l'argument de transparence : « there is no visible difference between built-in and third-party matchers at the point of use » (p. 343). La recette tient en quatre points. Étendre `TypeSafeMatcher<String>` plutôt qu'implémenter l'interface, pour bénéficier du contrôle de nullité, du typage et des méthodes template [Gamma94] (p. 344, n. 1 : la classe de base permet d'ajouter des méthodes sans casser les implémentations). Implémenter `matchesSafely`, `describeTo` et `describeMismatchSafely`. Respecter la grammaire commune aux messages de JUnit et jMock : une description qui complète la phrase « expected *description* but it *mismatch-description* » fonctionne dans les deux, par exemple « expected a string starting with "Cheese" but it started with "Bananas" » (p. 345). Ajouter une méthode fabrique (`aStringStartingWith`) pour que le test se lise bien (p. 345).

La contrainte la plus importante est énoncée sans nuance : les matchers doivent être sans état, car « jMock gives no guarantees of when and how many times it will call the matchers », y compris après qu'une attente a déjà été satisfaite (p. 344). Pour maintenir un état en réaction à une invocation, il faut écrire une `Action`, pas un `Matcher`. C'est un piège réel, et l'annexe le désigne clairement.

### Ce qu'elle ne couvre pas

Un seul type de matcher, sur des chaînes. Rien sur les matchers composites, les collections, les tableaux, les types génériques autres que `String`. Rien sur la manière de tester le matcher lui-même. Rien sur la combinaison avec les `Sequence`/`States`, ni sur les performances, ni sur l'emplacement du code (quel paquet, quelle visibilité). Rien sur Hamcrest au-delà de 1.2 : noms de paquets et classes de base ont pu changer, il ne faut pas prendre l'annexe pour une référence à jour. On note aussi une hésitation de rédaction : le texte annonce une fonction fabrique `startsWith()` puis la nomme `aStringStartingWith()` (p. 344-345).

### À quoi elle sert dans la démarche

Elle complète l'annexe A sur le point exact où les attentes deviennent illisibles : quand un argument ne peut pas être décrit par une valeur ni par un matcher standard. Elle matérialise aussi une conviction du livre — un test doit expliquer son échec — en montrant que cette exigence s'étend au-delà des assertions fournies. C'est de la mécanique, mais au service d'un argument de conception : un message clair vaut un débogage.

## La bibliographie comme carte d'influences (p. 347-348)

Trente-quatre entrées, sans annotation ni commentaire : des références bibliographiques au sens strict, avec ISBN ou URL, de [Abelson96] à [Yourdon79]. Le lecteur doit donc reconstituer les filiations à partir des titres et des renvois du texte. Trois familles se dessinent.

**Le test et l'agilité.** Beck99 (*Extreme Programming Explained*) et Beck02 (*Test Driven Development: By Example*) pour le socle ; Meszaros07 (*xUnit Test Patterns*) pour le vocabulaire des doubles et des fixtures ; Feathers04 pour le code legacy ; les papiers fondateurs [Mackinnon00], [Freeman04], [Freeman06] pour l'histoire racontée en postface. Côté processus : Cockburn04 (*Crystal Clear*), Cohn05, Schwaber01, Shore07, Hunt99.

**La conception objet.** Gamma94 pour les patterns, Martin02 et Meyer91 pour les principes, Wirfs-Brock03 pour les rôles et responsabilités — le titre le plus proche de « Mock Roles not Objects » —, Evans03 pour le modèle de domaine, Fowler99 et Kerievsky04 pour le refactoring, Woolf98 pour le Null Object, Lieberherr88 pour la loi de Déméter, arrière-plan théorique le plus proche du « no getters ».

**Les sources plus lointaines.** Abelson96 et Graham93 pour la programmation comme expression, Kernighan76 pour l'outillage, Kay98 (un message à la liste Squeak) pour la conception objet comme échange de messages, Yourdon79 pour la conception structurée, Gall03 (*The Systems Bible*) pour l'humour systémique, Magee06 pour la concurrence, Cockburn08 pour l'architecture hexagonale, Demeyer03 pour la réingénierie. Deux entrées techniques de test complètent : Mugridge05 et [LIFT] pour Fit, Schuh01 pour le pattern ObjectMother. Enfin [Begel08], étude SIGCSE sur les difficultés des jeunes diplômés, est la seule étude empirique au sens académique de la liste.

Ce que cette carte dit : le livre se situe au croisement du TDD, des patterns et du design par responsabilités, avec une culture de langages (Lisp, Smalltalk, Eiffel) qui explique l'insistance sur les messages et sur l'expressivité. Ce qu'elle ne dit pas : aucune entrée ne renvoie à une critique des mocks, ni au débat « mockist » contre « classicist », ni à la documentation de jMock ou Hamcrest. La bibliographie est donc celle d'un accord, pas d'une controverse.

## Ce que le livre affirme sans le prouver

**La datation et la paternité.** Le récit repose sur la mémoire d'un participant : pas d'archives, pas de courriels, pas de versions datées du code Connextra. « Late 1999 » et le rond-point d'Archway sont des repères vraisemblables, pas des pièces. Les attributions sont elles-mêmes partielles : le nom vient de Peter Marks, `ExpectationCounter` de Tung Mac, « Only mock types you own » de Joe Walnes, mais l'essentiel est noyé dans un « we » collectif. La note 6 sur Java 1.1 contredit la chronologie du texte, ce qui confirme que les dates ne sont pas fiables au détail près.

**La réception.** « For some it was revolutionary, for others it was unnecessary overhead » (p. 331) n'est étayé par aucune citation, aucun compte rendu, aucune mesure. Le désaccord est évoqué puis refermé par une explication technique (la réflexion Java), qui est plausible mais non démontrée.

**L'effet sur la qualité.** Que la technique ait « helped our junior developers write better object-oriented code » (p. 331) est une impression d'auteur. Aucune comparaison, aucun indicateur, aucune étude. La postface elle-même ne prétend pas mesurer, mais elle laisse entendre une causalité : getters retirés, donc meilleur design.

**La supériorité de l'approche.** Ni la postface ni les annexes ne comparent les mocks à une alternative sérieusement caractérisée. « Unnecessary overhead » est mentionné comme une opinion d'autrui, jamais discutée sur le fond : ni le coût de maintenance des attentes, ni la fragilité des tests couplés à l'implémentation, ni le débat sur le lieu de l'assertion ne sont traités dans ces pages. La postface raconte une adoption, pas une validation.

**Le choix de l'outil.** L'annexe A affirme que jMock2 est le framework du livre sans justifier ce choix face à EasyMock, pourtant cité en note (p. 331). C'est un choix d'auteur présenté comme une évidence.

**La carte des influences.** La bibliographie n'est pas annotée : affirmer que tel ouvrage a influencé tel chapitre est une inférence du lecteur. La présence de [Kay98] ou de [Lieberherr88] signale une proximité intellectuelle, pas une filiation démontrée.

**L'universalité des heuristiques.** « Only mock types you own » et « no getters » sont des règles pratiques, énoncées comme des principes. Elles fonctionnent dans un contexte — interfaces possédées, injection de dépendances, Java — que la postface ne discute pas.

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

**Peut conclure.** Que la distinction entre les deux usages des mocks est le point de tri le plus utile de ces pages : accélérer un test (remplacer un serveur, une base) n'est pas la même chose que piloter un design (choisir les rôles et les interfaces). Si, dans un codebase, les mocks ne servent qu'à éviter une dépendance externe et que les tests n'assertent que des valeurs de retour, alors c'est le premier usage, et les arguments de conception du livre ne s'appliquent pas. La postface fournit ce diagnostic en une phrase : beaucoup ne voyaient là qu'« a technique for speeding up unit tests » (p. 332).

**Peut conclure** que « only mock types you own » est une règle de revue immédiatement applicable : un mock sur un type tiers signale une frontière mal placée, et l'adaptateur manque. **Peut conclure** qu'un message d'échec de test incompréhensible est un indice de responsabilités trop nombreuses (p. 332), ce qui se vérifie en revue. **Peut conclure**, pour l'outillage : la sémantique de `allowing`/`ignoring` comme bouchons, l'obligation d'homogénéité valeurs/matchers, la distinction `Sequence` (ordre) contre `States` (condition), et la contrainte absolue de statelessness des matchers jMock (p. 344). **Peut conclure** qu'un matcher doit compléter la phrase « expected … but it … » pour fonctionner dans JUnit comme dans jMock (p. 345). **Peut situer** le livre dans une tradition — TDD, patterns, rôles, messages — à partir de la bibliographie, à condition de présenter cela comme un voisinage déclaré.

**Ne peut pas conclure** que les mocks produisent de meilleurs designs : aucune preuve n'est fournie, et le livre lui-même n'en produit pas ici. **Ne peut pas** reconstituer la paternité exacte ni les dates : le récit est un témoignage, avec au moins une incohérence de datation. **Ne peut pas** traiter la postface comme un compte rendu du débat : les critiques ne sont ni nommées ni citées, et le désaccord est refermé trop vite. **Ne peut pas** déduire de la bibliographie qu'un ouvrage a été lu, utilisé ou déterminant — l'absence d'annotations interdit ce passage. **Ne peut pas** utiliser l'annexe A comme référence d'API : elle est partielle, datée (JUnit 4.6, `Rule` annoncé comme à venir, p. 336), et contient au moins deux coquilles dans son exemple principal ; l'API actuelle de jMock peut différer. **Ne peut pas** utiliser l'annexe B comme guide Hamcrest moderne : elle documente Hamcrest 1.2, un seul type de matcher, et ne dit rien des versions ultérieures ni des paquets actuels. **Ne peut pas** affirmer que les exemples compilent.

**Enfin, une règle de prudence pour la citation.** Ces pages se citent bien pour l'histoire et pour les maximes (« No Getters! Period! », « Only mock types you own », « Mock Roles not Objects »), mal pour les dates et les chiffres. Un rapport qui reprend « fin 1999 » ou « Java 1.1 » sans réserve transforme un souvenir en fait ; il vaut mieux écrire « selon le récit de Mackinnon » et renvoyer à la page.
