# Chapitres 9 et 10 — Tests et classes (p. 121-152)

Le chapitre 9 (*Unit Tests*) défend une thèse unique : le code de test n'est pas du code de seconde classe, et des tests sales détruisent plus de valeur qu'ils n'en créent. Le chapitre 10 (*Classes*, avec Jeff Langr) transporte la question *how small?* des lignes vers les **responsabilités**, et fait de la cohésion le mécanisme concret qui produit plusieurs petites classes. Les deux chapitres partagent un raisonnement économique : ce qui rend le changement risqué, c'est le couplage ; les tests réduisent le risque de changer, les petites classes réduisent la surface d'un changement. Martin ne donne ni métrique ni seuil, mais des heuristiques de nommage, de description et d'axe de changement, à trancher au moment où le code doit bouger.

## Repères

| Section | Pages |
|---|---|
| Ch. 9 : ouverture, `Timer` jetable, Three Laws of TDD | 121-123 |
| Keeping Tests Clean ; Tests Enable the -ilities | 123-124 |
| Clean Tests ; Domain-Specific Testing Language (Listings 9-1, 9-2) | 124-127 |
| A Dual Standard (Listings 9-3 à 9-6) | 127-130 |
| One Assert per Test ; Single Concept per Test (Listings 9-7, 9-8) | 130-132 |
| F.I.R.S.T. ; conclusion ; bibliographie | 132-133 |
| Ch. 10 : Class Organization ; Encapsulation ; Classes Should Be Small! | 135-138 |
| The Single Responsibility Principle (Listing 10-3) | 138-140 |
| Cohesion (Listing 10-4) | 140-141 |
| Maintaining Cohesion… (Listings 10-5 à 10-8) | 141-146 |
| Organizing for Change (Listings 10-9, 10-10) | 147-149 |
| Isolating from Change ; bibliographie | 149-151 |

Les pages 134 et 152 sont blanches. Ces chapitres ne contiennent **aucune figure** : uniquement des listings, tous présents (9-1 à 9-8, 10-1 à 10-10). Deux réserves : le Listing 10-1 est abrégé par l'éditeur (`// ... many non-public methods follow ...`, p. 138), et le Listing 10-10 arrive dans la source avec des accolades manquantes ou décalées (`FindByKeySql extends Sql` sans `{`, `generate() {` dans `PreparedInsertSql`, p. 148) — artefacts d'impression, non des choix de l'auteur.

---

## Chapitre 9 — Unit Tests (p. 121-133)

### 9.1 Le test jetable (p. 121-122)

Martin ouvre par un aveu. Au milieu des années 90, pour un `Timer::ScheduleCommand(Command*, int milliseconds)` embarqué temps réel, il écrit un pilote qui écoute le clavier et rejoue chaque caractère cinq secondes plus tard ; il chante une mélodie en tapant, la réentend à l'écran, et jette le code après démonstration.

Le contre-exemple moderne porte sur la **maîtrise du temps** : isoler le code du système, mocker les fonctions de timing, programmer des commandes qui lèvent des booléens, avancer l'horloge et vérifier le passage de `false` à `true` au bon instant. Deux exigences s'ajoutent : la suite doit être commode à exécuter pour quiconque touche le code, et tests et code doivent être versionnés ensemble, dans le même paquet source.

Le diagnostic de transition est nuancé : beaucoup de programmeurs ont adopté les tests automatisés en manquant les points les plus subtils et les plus importants de l'écriture de bons tests. Le chapitre est donc un traité de qualité des tests, pas une apologie du test.

### 9.2 The Three Laws of TDD (p. 122-123)

Les trois lois viennent d'un article de Martin, *Professionalism and Test-Driven Development* (IEEE Software, 2007, note 1, p. 122).

| Loi | Énoncé | Ce qu'elle interdit en pratique |
|---|---|---|
| **First** | « You may not write production code until you have written a failing unit test. » (p. 122) | Tout code de production sans test rouge préalable, y compris le petit ajout évident. |
| **Second** | « You may not write more of a unit test than is sufficient to fail, and not compiling is failing. » (p. 122) | Écrire un test complet d'un coup ; une erreur de compilation suffit à constituer l'échec. |
| **Third** | « You may not write more production code than is sufficient to pass the currently failing test. » (p. 122) | Anticiper des cas non demandés par le test courant, généraliser par avance. |

Conséquences que Martin tire explicitement (p. 123) : le cycle dure une trentaine de secondes ; tests et code sont écrits ensemble, les tests quelques secondes en avance ; on produit des dizaines de tests par jour, des centaines par mois, des milliers par an ; ces tests couvrent la quasi-totalité du code ; leur volume peut rivaliser avec celui du code de production, ce qui pose un problème de gestion — d'où la section suivante.

Deux remarques que le texte n'explicite pas. La seconde loi fait de l'échec de compilation un échec légitime : le test peut donc s'écrire en plusieurs compilations, ce qui autorise un pas très petit. Et Martin ne discute aucune exception — ni code généré, ni spike, ni legacy : les lois décrivent un rythme idéal, pas un règlement avec dérogations.

### 9.3 Keeping Tests Clean (p. 123-124)

Une équipe coachée par Martin décide explicitement que le code de test n'a pas à respecter les mêmes standards : *quick and dirty* comme mot d'ordre, variables mal nommées, fonctions de test ni courtes ni descriptives, aucune partition réfléchie. Seul critère : que le test marche et couvre le code. Martin concède la sympathie que cela inspire, puis renverse la proposition : des tests sales valent, au mieux, pas de tests du tout.

La chaîne causale est le cœur de l'argument :

1. les tests doivent changer quand le code de production évolue ;
2. plus ils sont sales, plus ils sont difficiles à changer ;
3. le temps passé à caser de nouveaux tests dépasse alors celui du code neuf ;
4. les anciens tests échouent et la bouillie empêche de les remettre au vert ;
5. la suite devient un passif croissant, cité comme premier motif d'estimation ;
6. la suite est abandonnée ;
7. le taux de défauts monte, faute de garde-fou ;
8. la peur s'installe, on cesse de nettoyer le code, celui-ci pourrit.

Le verdict est sans concession : l'effort de test n'a pas échoué, c'est la décision d'accepter des tests sales qui en est la graine (p. 124). La morale est citée telle quelle :

> « Test code is just as important as production code. It is not a second-class citizen. » (p. 124)

Il exige donc réflexion, conception et soin. À noter : la certitude de Martin vient de son expérience de coach, pas de données — argument d'autorité assumé, et le chapitre ne prétend pas à autre chose.

### 9.4 Tests Enable the -ilities (p. 124)

Le raisonnement est une économie de la peur. Sans tests, tout changement est un bug potentiel ; l'architecture la plus souple ne protège pas de la crainte d'introduire un défaut non détecté. Avec les tests, cette peur disparaît pratiquement, et plus la couverture est élevée, moins elle pèse : on peut alors modifier du code à l'architecture médiocre, et donc **améliorer** cette architecture. D'où la formule qui justifie tout le chapitre :

> « Tests enable all the -ilities, because tests enable change. » (p. 124)

Corollaire négatif en trois temps : tests sales → capacité de changement entravée → perte de la capacité à améliorer la structure → le code se salit à son tour → on perd les tests, et le code pourrit. Noter que la couverture n'est jamais quantifiée : pas de seuil, pas d'outil, pas de métrique.

### 9.5 Clean Tests (p. 124-127)

Le critère tient en une ligne :

> « Readability, readability, and readability. » (p. 124)

La lisibilité compte peut-être plus dans les tests que dans le code de production, et sa recette est la même partout : clarté, simplicité, densité d'expression — dire beaucoup avec peu d'expressions. C'est le seul critère du chapitre, et il est qualitatif.

#### Le contre-exemple : Listing 9-1 (p. 125-126)

`SerializedPageResponderTest.java` contient trois tests corrects mais noyés dans le détail.

| Défaut | Manifestation dans 9-1 |
|---|---|
| Duplication | appels répétés à `addPage` et `assertSubString` (renvoi `[G5]`, p. 124) |
| Détail non pertinent | `PathParser.parse(...)` transforme des chaînes en `PagePath`, sans rapport avec l'intention |
| Bruit de construction | création du `Responder`, collecte et cast de la `SimpleResponse` |
| Bruit de requête | construction maladroite de l'URL à partir d'une ressource et d'un argument |
| Nom | `testGetPageHieratchyAsXml` — orthographe fautive de *hierarchy* |

Le verdict : ce code n'était pas conçu pour être lu ; le lecteur doit digérer une nuée de détails avant que le test ait un sens (p. 126).

#### Le remède : Listing 9-2 (p. 126-127)

La version refactorée introduit des fonctions nommées (`makePages`, `submitRequest`, `assertResponseIsXML`, `assertResponseContains`, `assertResponseDoesNotContain`) et supprime le détail. Le motif **BUILD-OPERATE-CHECK** devient visible : construire les données, opérer dessus, vérifier le résultat (p. 127).

| Avant (9-1) | Après (9-2) |
|---|---|
| `crawler.addPage(root, PathParser.parse("PageOne"))` | `makePages("PageOne", ...)` |
| `request.setResource(...)` + `request.addInput(...)` | `submitRequest("root", "type:pages")` |
| `assertEquals("text/xml", response.getContentType())` | `assertResponseIsXML()` |
| trois `assertSubString` séparés | `assertResponseContains(...)` variadique |
| `assertEquals` + `assertNotSubString` | `assertResponseDoesNotContain("SymPage")` |

Deux détails de fidélité : la refactorisation corrige aussi les noms (`Hieratchy` → `Hierarchy`), et le troisième test passe de `testGetDataAsHtml` à `testGetDataAsXml` — le nom d'origine était faux, le contenu assertant déjà du XML.

### 9.6 Domain-Specific Testing Language (p. 127)

La technique derrière 9-2 est nommée : construire un **langage de test spécifique au domaine**. Plutôt que d'appeler les API que les programmeurs utilisent pour manipuler le système, on bâtit des fonctions et utilitaires qui s'appuient sur elles et rendent les tests plus commodes à écrire et plus faciles à lire. Cet ensemble devient une API spécialisée, un langage que les programmeurs se donnent à eux-mêmes et à ceux qui liront les tests.

Le point le plus important est génétique :

> « This testing API is not designed up front; rather it evolves from the continued refactoring of test code » (p. 127)

Le DSL de test est un **produit du refactoring**, pas un investissement initial. Martin ne donne ni catalogue, ni convention de nommage, ni critère d'arrêt : il montre un avant/après et fait confiance au lecteur pour reproduire le geste.

### 9.7 A Dual Standard (p. 127-130)

La section corrige une lecture possible de 9.3 : l'équipe avait **en partie** raison, le code de l'API de test relève de standards différents. Il doit rester simple, succinct et expressif, mais

> « it need not be as efficient as production code » (p. 127)

car il tourne dans un environnement de test. Martin est précis sur la frontière :

> « But they never involve issues of cleanliness. » (p. 130)

Les écarts tolérés portent sur la mémoire et le CPU, jamais sur la propreté : **standard dual sur la performance, standard unique sur la lisibilité**.

#### Listings 9-3 à 9-6 (p. 128-129)

`EnvironmentControllerTest` version initiale (9-3) enchaîne `assertTrue(hw.heaterState())`, `assertTrue(hw.blowerState())`, `assertFalse(hw.coolerState())`, `assertFalse(hw.hiTempAlarm())`, `assertTrue(hw.loTempAlarm())`. Le problème n'est pas la correction mais la lecture : l'œil alterne entre le nom de l'état et le sens de l'assertion — `heaterState` renvoie à `assertTrue`, `coolerState` à `assertFalse`. Martin qualifie ce va-et-vient de fastidieux et peu fiable (p. 128).

La version refactorée (9-4) tient en deux lignes :

```java
wayTooCold();
assertEquals("HBchL", hw.getState());
```

L'encodage de `getState()` (Listing 9-6) est : majuscule = allumé, minuscule = éteint, ordre fixe `{heater, blower, cooler, hi-temp-alarm, lo-temp-alarm}` (p. 128).

| Chaîne | heater | blower | cooler | hi-temp | lo-temp | Situation |
|---|---|---|---|---|---|---|
| `HBchL` | on | on | off | off | on | way too cold |
| `hBChl` | off | on | on | off | off | too hot |
| `HBchl` | on | on | off | off | off | too cold |
| `hBCHl` | off | on | on | on | off | way too hot |

Martin reconnaît que c'est proche d'une violation de la règle *Avoid Mental Mapping* (renvoi p. 25, note 3 p. 128), mais juge l'encodage approprié : une fois la convention connue, l'œil glisse sur la chaîne et l'interprète d'un coup. Le Listing 9-5 (p. 129) montre quatre tests de ce format, une assertion chacun.

Le Listing 9-6 est le cas d'école du double standard : `getState()` concatène des chaînes là où un `StringBuffer` serait plus efficace. Martin assume — les `StringBuffer` sont un peu laids, il les évite même en production quand le coût est faible ; ici l'application est embarquée temps réel et probablement contrainte, alors que l'environnement de test ne l'est pas (p. 129).

### 9.8 One Assert per Test (p. 130-131)

Une école — celle de Dave Astels (note 4, p. 130) — veut qu'une fonction de test JUnit contienne une et une seule assertion. Martin en voit l'avantage dans 9-5 : ces tests aboutissent à une conclusion unique, rapide à comprendre. Mais 9-2 résiste : il paraît déraisonnable de fusionner une assertion sur le type de sortie (XML) et une assertion sur les sous-chaînes contenues. Le Listing 9-7 découpe donc en deux tests nommés en `given/when/then`. Le premier :

```java
givenPages("PageOne", "PageOne.ChildOne", "PageTwo");
whenRequestIsIssued("root", "type:pages");
thenResponseShouldBeXML();
```

Le second reprend les deux mêmes étapes et termine par `thenResponseShouldContain("<name>PageOne</name>", ...)`.

Le coût est immédiat : duplication du `given` et du `when`. Martin envisage deux remèdes — **TEMPLATE METHOD** avec `given`/`when` dans la classe de base et `then` dans les dérivées (renvoi `[GOF]`), ou `@Before` pour `given`/`when` — puis les écarte : ce serait trop de mécanique pour un problème si mineur (p. 130). Sa conclusion : il préfère les assertions multiples de 9-2.

Puis la position de principe :

> « I think the single assert rule is a good guideline. » (p. 131)

Il dit essayer de construire un DSL de test qui la rende possible (comme 9-5), mais ne pas craindre plusieurs assertions. D'où la reformulation : le nombre d'assertions doit être minimisé (p. 131).

### 9.9 Single Concept per Test (p. 131-132)

Meilleure règle selon Martin : **un seul concept par fonction de test**. Le contre-exemple, Listing 9-8, `testAddMonths()` enchaîne neuf assertions sur trois dates dérivées du 31 mai 2004.

| Bloc | Entrée | Attendu |
|---|---|---|
| 1 | +1 mois sur 31 mai 2004 | 30 juin 2004 |
| 2 | +2 mois sur 31 mai 2004 | 31 juillet 2004 |
| 3 | +1 mois, deux fois | 30 juillet 2004 |

Ce test doit être découpé en trois tests indépendants, car il teste trois choses indépendantes ; mêlés, ils forcent le lecteur à reconstituer pourquoi chaque section existe (p. 131). Martin reformule alors les deux concepts en règles métier : sur un mois de 31 jours (mai), +1 mois donne le 30, +2 mois donne le 31 ; sur un mois de 30 jours (juin), +1 mois donne le 30, pas le 31.

La reformulation révèle une règle générale cachée — en incrémentant le mois, la date ne peut dépasser le dernier jour du mois — et donc un test manquant : le 28 février doit donner le 28 mars (p. 132). C'est l'argument le plus fort de la section : **c'est le regroupement qui masquait le cas limite**.

La conclusion déplace le critère : ce ne sont pas les assertions multiples qui posent problème, mais le fait qu'il y a plus d'un concept testé. D'où la règle finale :

> « minimize the number of asserts per concept and test just one concept per test function » (p. 132)

### 9.10 La tension entre les deux règles

Martin présente les deux règles comme une progression, mais ne les réconcilie jamais formellement : elles ne mesurent pas la même chose.

| | One Assert per Test | Single Concept per Test |
|---|---|---|
| Axe | comptage mécanique des assertions | unité sémantique de l'intention |
| Optimise | diagnostic local, nom du test = conclusion | coût de lecture, révélation des cas limites |
| Coût | duplication du `given`/`when`, mécanique de factorisation | tentation du test fourre-tout |
| Statut | une bonne ligne directrice (p. 131) | la meilleure règle, selon lui (p. 132) |

Trois cas d'école :

- **9-5** : les deux règles s'accordent — une assertion, un concept. Cas idéal, obtenu par un DSL de test.
- **9-8** : les deux règles s'accordent contre le test — neuf assertions, trois concepts.
- **9-2** : les règles divergent. Un concept (la hiérarchie est rendue en XML), plusieurs assertions. Martin tranche pour le concept et garde quatre assertions réparties sur deux appels (`assertResponseIsXML`, puis `assertResponseContains` avec trois valeurs).

Une observation sur 9-7 : le découpage *single assert* laisse `thenResponseShouldContain` avec trois valeurs, donc trois assertions si l'on compte les arguments. La règle appliquée à la lettre ne survit pas à une assertion variadique ; Martin ne relève pas la difficulté, ce qui confirme que son critère réel est le **concept**, l'assertion n'étant qu'un indicateur de coût.

La hiérarchie implicite, formulable sans trahir le texte : le concept est l'unité de découpage ; le nombre d'assertions est un signal de surcharge, à minimiser *par concept*. 9-8 est mauvais parce qu'il teste trois choses, pas parce qu'il contient neuf `assertEquals` ; un test qui vérifierait neuf facettes d'une même décision resterait acceptable si la décision est unique et nommable.

### 9.11 F.I.R.S.T. (p. 132-133)

Cinq règles supplémentaires, en acronyme (note 8 : *Object Mentor Training Materials*, p. 132). La colonne du milieu décrit le mode d'échec tel que le livre l'expose — ce qu'on observe quand le critère n'est pas respecté.

| Critère | Test qui échoue (symptôme décrit) | Page |
|---|---|---|
| **Fast** | Tests lents → on ne les lance pas souvent → problèmes trouvés trop tard → on ne se sent plus libre de nettoyer → le code pourrit. | 132 |
| **Independent** | Un test prépare les conditions du suivant : le premier échec provoque une cascade en aval, diagnostic difficile, défauts aval masqués. | 132 |
| **Repeatable** | Non reproductible partout (prod, QA, laptop sans réseau) : on a toujours une excuse pour l'échec et on ne peut rien lancer quand l'environnement manque. | 132 |
| **Self-Validating** | Sortie non booléenne : il faut lire un journal ou comparer deux fichiers à la main, l'échec devient subjectif et l'exécution exige une longue évaluation manuelle. | 132 |
| **Timely** | Tests écrits après le code : le code peut se révéler difficile à tester, on peut décider qu'il l'est trop, on ne l'a pas conçu pour être testable. | 133 |

Notes : **Fast** est le seul critère dont Martin déroule toute la chaîne causale jusqu'à la pourriture du code. **Independent** est une règle de diagnostic autant que d'hygiène : elle sert à localiser la faute. **Repeatable** vise explicitement les dépendances à l'environnement (réseau, base, heure) et justifie plus tard les doublures et l'injection de dépendances du chapitre 10. **Self-Validating** exclut deux pratiques précises : lire un journal, comparer deux fichiers texte. **Timely** est la seule règle qui regarde le *moment* d'écriture, et la seule qui parle de la conception induite. Aucun des cinq critères n'est chiffré : ni durée pour *Fast*, ni définition de ce qu'est un environnement identique pour *Repeatable*.

### 9.12 Conclusion et bibliographie (p. 133)

Martin reconnaît avoir à peine effleuré le sujet et qu'un livre entier pourrait y être consacré. Puis la thèse finale, plus forte que celle du début : les tests sont aussi importants pour la santé d'un projet que le code de production, peut-être davantage, parce qu'ils préservent et améliorent la flexibilité, la maintenabilité et la réutilisabilité de ce code.

Trois injonctions : garder les tests constamment propres ; les rendre expressifs et succincts ; inventer des API de test qui fonctionnent comme un langage spécifique au domaine. Et la menace en une phrase : si l'on laisse les tests pourrir, le code pourrira aussi.

| Référence | Ouvrage |
|---|---|
| `[RSpec]` | *RSpec: Behavior Driven Development for Ruby Programmers*, Hellesøy & Chelimsky, Pragmatic Bookshelf, 2008 |
| `[GOF]` | *Design Patterns*, Gamma et al., Addison-Wesley, 1996 |

Autres renvois : l'article IEEE Software de Martin (note 1, p. 122), les *FitNesse Acceptance Test Patterns* (note 2, p. 127), le blog de Dave Astels sur l'assertion unique (note 4, p. 130), *Avoid Mental Mapping* (note 3, p. 128, renvoi p. 25). Aucun ouvrage cité sur les doubles de test, le coverage ou les tests de propriété.

---

## Chapitre 10 — Classes (p. 135-152)

### 10.1 Class Organization (p. 136)

L'ordre prescrit suit la convention Java : constantes publiques statiques, variables statiques privées, variables d'instance privées, fonctions publiques, puis utilitaires privés **immédiatement après** la fonction publique qui les appelle. Deux principes justifient cet ordre : il y a rarement une bonne raison d'exposer une variable, et placer l'utilitaire privé juste après son appelant suit la **stepdown rule** et fait lire le programme comme un article de journal — titre, chapô, puis détail croissant.

#### Encapsulation (p. 136)

Privé par défaut, avec une souplesse assumée : on n'est pas fanatique. Une variable ou une fonction peut devenir `protected` ou *package scope* pour être accessible à un test — chez Martin, les tests priment. Mais la formule est immédiatement bornée : on cherche d'abord un moyen de préserver la confidentialité, et l'assouplissement reste le dernier recours.

> « Loosening encapsulation is always a last resort. » (p. 136)

Position remarquable : elle subordonne un principe de conception à un besoin de vérification, tout en refusant d'en faire la solution par défaut. L'asymétrie — le test est dans le même paquet, donc la brèche reste locale — n'est pas commentée.

### 10.2 Classes Should Be Small! (p. 136-138)

La formule reprend celle du chapitre 3 — petites, puis plus petites encore — mais la mesure change, et c'est tout l'intérêt :

> « With classes we use a different measure. We count responsibilities. » (p. 136)

| | Fonctions (ch. 3) | Classes (ch. 10) |
|---|---|---|
| Unité de mesure | lignes physiques | responsabilités |
| Signal de classe trop grosse | longueur, imbrication, niveau d'abstraction | nom, conjonction *and* dans la description, raisons de changer |
| Remède | extraction de fonction | extraction de classe |

**La preuve par l'exemple.** Le Listing 10-1, `SuperDashboard`, expose environ 70 méthodes publiques (listing abrégé) ; Martin note qu'on parlerait de *God class*. Le Listing 10-2 réduit la classe à cinq méthodes — `getLastFocusedComponent`, `setLastFocused`, `getMajorVersionNumber`, `getMinorVersionNumber`, `getBuildNumber` — et la conclusion tombe : cinq méthodes, c'est encore trop, car la classe a trop de responsabilités (p. 138). C'est la démonstration que la taille en lignes ne dit rien de la taille en responsabilités.

**Trois heuristiques qualitatives**, utilisables en revue :

1. **Le nom** doit décrire la responsabilité remplie ; le nommage est le premier moyen de déterminer la taille : si l'on ne peut dériver un nom concis, la classe est probablement trop grande (p. 138).
2. **Les mots-indicateurs** — `Processor`, `Manager`, `Super` — trahissent souvent une agrégation malheureuse de responsabilités.
3. **La description en 25 mots**, sans `if`, `and`, `or`, ni `but`. La description de `SuperDashboard` — accès au dernier composant focalisé *et* suivi des numéros de version — contient un *and* : c'est le signal.

Le test du *and* est le plus opérationnel et le plus fragile : il repose sur la formulation, pas sur le code.

### 10.3 The Single Responsibility Principle (p. 138-140)

> « a class or module should have one, and only one, reason to change » (p. 138)

SRP donne à la fois une définition de la responsabilité et une règle de taille. La suite du livre fera de la raison de changer une question d'acteur ; ici, le critère reste l'axe de changement observé.

**Application.** La classe allégée de 10-2 a deux raisons de changer : elle suit l'information de version, à mettre à jour à chaque livraison ; elle manipule des composants Swing (elle dérive de `JFrame`). Martin nuance : on mettra sans doute à jour la version quand on change du code Swing, mais la réciproque est fausse — on peut changer la version pour d'autre code. Deux axes indépendants, donc deux responsabilités. L'extraction (Listing 10-3) donne `Version` et ses trois accesseurs, avec un bénéfice secondaire : fort potentiel de réutilisation (p. 139).

La forme du raisonnement compte plus que l'exemple : ce n'est ni le nombre de méthodes ni leur taille qui décide, c'est l'existence de **deux causes de modification indépendantes**. Un `Version` à trois getters est petit et réutilisable ; un `SuperDashboard` à cinq méthodes reste gros.

**Pourquoi SRP est si souvent violé** (p. 139) : faire fonctionner le logiciel et le rendre propre sont deux activités très différentes ; la place mentale est limitée, on se concentre sur le fonctionnement, ce qui est légitime ; le problème est de croire le travail fini quand le programme marche. On passe au problème suivant au lieu de découper les classes trop pleines.

**La peur symétrique** — beaucoup de petites classes rendraient le tableau d'ensemble incompréhensible — reçoit une réponse quantitative : un système à nombreuses petites classes n'a pas plus de pièces mobiles qu'un système à quelques grosses, et il y a autant à apprendre dans l'un que dans l'autre. D'où l'analogie : préférez-vous des boîtes à outils avec beaucoup de petits tiroirs bien étiquetés, ou quelques tiroirs où l'on jette tout ?

Le but est de savoir **où regarder** et de n'avoir à comprendre que la complexité directement concernée ; une grande classe multifonction oblige au contraire à patauger dans ce dont on n'a pas besoin maintenant (p. 140). Le credo : des systèmes composés de nombreuses petites classes, chacune encapsulant une responsabilité, ayant une seule raison de changer, et collaborant avec quelques autres.

### 10.4 Cohesion (p. 140-141)

La cohésion est définie par l'usage des variables d'instance : une classe doit avoir peu de variables ; chaque méthode doit en manipuler une ou plusieurs ; plus une méthode en manipule, plus elle est cohésive ; une classe où **chaque** variable est utilisée par **chaque** méthode est *maximally cohesive*. Martin ajoute aussitôt que ce maximum n'est ni conseillable ni possible : on vise une cohésion élevée, des méthodes et variables codépendantes qui tiennent ensemble comme un tout logique.

**Le `Stack` (Listing 10-4, p. 140)** sert de contre-exemple positif : deux champs (`topOfStack`, `elements`), trois méthodes, et seule `size()` n'utilise pas les deux variables.

```java
private int topOfStack = 0;
List<Integer> elements = new LinkedList<Integer>();
public int size() { return topOfStack; }
public void push(int element) { topOfStack++; elements.add(element); }
public int pop() throws PoppedWhenEmpty { /* corps abrégé ici */ }
```

**Le signal de découpage** est un effet de bord indésirable : garder des fonctions courtes et des listes de paramètres courtes conduit parfois à multiplier les variables d'instance utilisées par un sous-ensemble de méthodes. Quand cela arrive, c'est presque toujours qu'une autre classe cherche à sortir de la classe trop grande (p. 140-141), et il faut séparer variables et méthodes en deux classes ou plus. La cohésion fonctionne donc comme un **détecteur de classes latentes** : une variable partagée par deux ou trois méthodes dessine le contour d'une classe qui n'existe pas encore.

### 10.5 Maintaining Cohesion Results in Many Small Classes (p. 141-146)

#### Le mécanisme

1. On extrait une petite partie d'une grande fonction ; le code extrait utilise quatre variables locales.
2. Faut-il les passer en arguments ? Non : on les promeut en variables d'instance, et l'extraction ne prend plus aucun paramètre.
3. Mais la classe perd de la cohésion, puisqu'elle accumule des variables qui n'existent que pour permettre à quelques fonctions de les partager.
4. Or des fonctions qui veulent partager certaines variables forment une classe en soi.

D'où la phrase clé de la section :

> « When classes lose cohesion, split them! » (p. 141)

Conséquence : découper une grande fonction en beaucoup de petites fonctions donne souvent l'occasion d'extraire aussi plusieurs petites classes, et le programme y gagne une organisation et une structure plus transparentes.

#### L'exemple `PrintPrimes` (p. 141-146)

Le cas vient de Knuth, *Literate Programming* (note 3 : `[Knuth92]`). Martin précise honnêtement qu'il ne s'agit pas du programme tel que Knuth l'a écrit, mais de la sortie de son outil WEB (p. 141).

**État initial (Listing 10-5, p. 141-142)** : tout est dans `main`. Constantes `M`, `RR`, `CC`, `WW`, `ORDMAX` ; variables `P[]`, `PAGENUMBER`, `PAGEOFFSET`, `ROWOFFSET`, `C`, `J`, `K`, `JPRIME`, `ORD`, `SQUARE`, `N`, `MULT[]` ; deux blocs successifs, l'un pour le crible, l'autre pour la pagination. Diagnostic : structure profondément indentée, pléthore de variables bizarres, couplage serré (p. 143).

**État final (Listings 10-6 à 10-8)** : trois classes, trois axes de changement.

| Classe | Responsabilité | Ce qui la ferait changer |
|---|---|---|
| `PrimePrinter` (10-6) | Environnement d'exécution : constantes nommées (`NUMBER_OF_PRIMES`, `ROWS_PER_PAGE`, `COLUMNS_PER_PAGE`), appel du générateur, passage à l'imprimante. | Le mode d'invocation — une conversion en service SOAP affecterait cette classe (p. 146). |
| `RowColumnPagePrinter` (10-7) | Mise en page : découper une liste en pages de `rowsPerPage` × `columnsPerPage`, en-tête, sauts de ligne et de page, flux de sortie injectable. | Le format de sortie (p. 146). |
| `PrimeGenerator` (10-8) | Génération des nombres premiers ; `generate(n)` statique, état en portée de classe. | L'algorithme de calcul (p. 146). |

Détails utiles : `PrimeGenerator` n'est pas destiné à être instancié — c'est seulement une portée commode où déclarer et cacher ses variables (p. 146) ; `RowColumnPagePrinter` expose `print(int[])` et `setOutput(PrintStream)`, ce qui la rend testable ; `PrimePrinter` ne garde que le `main` et trois constantes locales.

#### Le coût, assumé

Le programme refactoré est **plus long** : d'un peu plus d'une page à presque trois (p. 146). Trois raisons données : noms plus longs et descriptifs ; déclarations de fonctions et de classes utilisées comme commentaire ; espaces et formatage pour la lisibilité. Martin ne cache donc pas le compromis — les petites classes coûtent des lignes et des fichiers — et ne donne aucun seuil où le découpage cesserait d'être rentable.

#### This was not a rewrite

> « This was not a rewrite! » (p. 146)

Les deux versions utilisent le même algorithme et la même mécanique. La transformation s'est faite en écrivant d'abord une suite de tests vérifiant le comportement précis du premier programme, puis en appliquant une myriade de minuscules changements, un à la fois, avec réexécution après chaque pas. C'est la définition du refactoring : petits pas, comportement constant, tests comme filet.

Manque à signaler : le livre **ne montre aucun** de ces tests. Il affirme qu'une suite a été écrite, mais aucun listing de test de `PrintPrimes` n'apparaît — alors que le chapitre 9 vient de faire de la testabilité l'argument central. Le lecteur doit croire l'auteur sur parole.

### 10.6 Organizing for Change (p. 147-149)

Dans la plupart des systèmes, le changement est continuel ; chaque changement risque de casser le reste ; dans un système propre, on organise les classes pour **réduire le risque de changement**.

Le cas d'école est `Sql` (Listing 10-9, p. 147), qui génère des chaînes SQL correctement formées à partir de métadonnées. C'est un travail en cours, sans support des `update`. Ajouter cette fonctionnalité exigera d'ouvrir la classe — or ouvrir une classe introduit un risque : toute modification peut casser d'autre code de la classe, qui doit être entièrement retesté.

**Diagnostic SRP.** `Sql` a deux raisons de changer : l'ajout d'un nouveau type d'instruction, et la modification du détail d'un type existant (par exemple le support des sous-requêtes dans `select`). Deux raisons, donc violation de SRP (p. 147). Indice structurel : des méthodes privées comme `selectWithCriteria` ne concernent qu'un sous-ensemble de la classe — un comportement privé lié à un petit sous-ensemble est une heuristique utile pour repérer les zones à améliorer.

**Le critère décisif** est le passage le plus souvent oublié du chapitre : le déclencheur d'action est le changement réel du système, pas l'élégance théorique. Si `Sql` est jugée logiquement complète, il n'y a pas à séparer les responsabilités ; si l'on n'a pas besoin d'`update` dans un futur prévisible, il faut la laisser tranquille ; mais dès qu'on se surprend à ouvrir une classe, il faut considérer une correction du design (p. 147). Un indice de violation ne déclenche donc pas un refactoring : c'est **l'axe de changement probable** qui le déclenche.

**La solution (Listing 10-10, p. 148-149).** Chaque méthode publique de l'ancienne `Sql` devient un sous-type : `Sql` abstraite (`generate()`), puis `CreateSql`, `SelectSql`, `InsertSql`, `SelectWithCriteriaSql`, `SelectWithMatchSql`, `FindByKeySql`, `PreparedInsertSql`. Deux utilitaires recueillent le comportement commun : `Where` (critère) et `ColumnList` (colonnes). Les méthodes privées suivent leur usage — `valuesList` dans `InsertSql`, `placeholderList` dans `PreparedInsertSql`.

| Bénéfice | Formulation du livre |
|---|---|
| Simplicité locale | le code de chaque classe devient *excruciatingly simple* |
| Compréhension | temps de compréhension réduit à presque rien |
| Risque interne | quasi nul qu'une fonction en casse une autre |
| Testabilité | plus facile de prouver toute la logique, classes isolées |
| Extension | ajouter `update` = créer `UpdateSql`, aucune classe existante ne change |

D'où l'OCP (renvoi `[PPP]`, note 4, p. 149) :

> « Classes should be open for extension but closed for modification. » (p. 149)

Et l'idéal : incorporer de nouvelles fonctionnalités en étendant le système, non en modifiant le code existant.

**Ce que la démonstration ne montre pas.** Le nombre de classes passe de 1 à 10, ce qui déplace le coût vers la navigation — précisément la peur analysée p. 139, non réexaminée ici. La duplication éventuelle entre `SelectSql`, `SelectWithCriteriaSql` et `SelectWithMatchSql` n'est pas discutée (le listing est un squelette : les corps de `generate()` sont absents). Le critère de changement probable reste un jugement, sans méthode d'estimation. Rien n'est dit sur la migration des appelants existants ni sur la durée du découpage.

### 10.7 Isolating from Change (p. 149-150)

Le rappel d'OO 101 est bref : les classes concrètes contiennent les détails, les abstraites ne représentent que des concepts ; un client qui dépend de détails concrets est en risque quand ces détails changent, et interfaces et classes abstraites isolent l'impact.

Le lien avec les tests est explicite : si `Portfolio` dépend directement d'une API `TokyoStockExchange`, les tests subissent la volatilité de la cotation — il est difficile d'écrire un test quand la réponse change toutes les cinq minutes (p. 149). D'où une interface à une méthode :

```java
public interface StockExchange {
  Money currentPrice(String symbol);
}
```

`TokyoStockExchange` l'implémente ; le constructeur de `Portfolio` prend une référence `StockExchange`. Le test fournit `FixedStockExchangeStub`, alimentée par `exchange.fix("MSFT", 100)`, ce qui réduit l'implémentation à une table de correspondance. Le test devient : `portfolio.add(5, "MSFT")` puis `assertEquals(500, portfolio.value())`.

Deux propriétés du montage, que le livre emploie sans les théoriser : **déterminisme** — le prix est fixé par le test, donc le résultat est reproductible (lien avec *Repeatable*, p. 132) — et **injection par constructeur** — la dépendance est un paramètre, pas un `new` interne, ce qui rend la substitution possible sans framework.

Les bénéfices énumérés : un système assez découplé pour être testé ainsi est plus flexible, favorise la réutilisation, isole ses éléments du changement et rend chacun plus facile à comprendre. Puis le principe, avec renvoi `[PPP]` (note 5) :

> « our classes should depend upon abstractions, not on concrete details » (p. 150)

C'est le **Dependency Inversion Principle** : `Portfolio` ne dépend plus des détails de `TokyoStockExchange` mais de l'interface `StockExchange`, concept abstrait de la demande du prix courant d'un symbole, qui isole tous les détails d'obtention du prix, y compris sa provenance.

Progression des trois principes dans le chapitre : SRP découpe par raison de changer, OCP protège des axes d'extension, DIP oriente les flèches vers les abstractions. Les trois sont présentés par l'exemple, jamais par une définition formelle complète.

### 10.8 Bibliographie (p. 151)

| Référence | Ouvrage |
|---|---|
| `[RDD]` | *Object Design: Roles, Responsibilities, and Collaborations*, Wirfs-Brock et al., Addison-Wesley, 2002 |
| `[PPP]` | *Agile Software Development: Principles, Patterns, and Practices*, Robert C. Martin, Prentice Hall, 2002 |
| `[Knuth92]` | *Literate Programming*, Donald E. Knuth, CSLI, Stanford, 1992 |

Réserve de fidélité : dans la source, l'ordre des trois entrées est brouillé (l'éditeur de `[PPP]` est détaché de son titre, le bloc `[Knuth92]` s'intercale). Le contenu se reconstitue sans ambiguïté, mais la mise en page de cette page n'est pas fiable.

---

## Ce que les chapitres ne disent pas

**Tests.** Aucune métrique : ni seuil de couverture, ni durée maximale pour *Fast*, ni nombre de tests par classe ; la couverture n'est jamais quantifiée, seulement supposée plus élevée (p. 124). Aucune taxonomie des doubles : *mock* apparaît une fois (p. 122), *stub* une fois (p. 150), sans distinction ni critère de choix. Aucun outillage : pas de framework, de configuration, de CI, de parallélisation — alors que *Fast* en dépendrait largement. Aucune exception aux trois lois (spike, code généré, legacy) : le chapitre affirme un rythme, pas un régime de dérogations. Aucun coût de la propreté des tests : il dit qu'il faut les maintenir propres, jamais combien de temps cela prend ni comment arbitrer face à une échéance. La règle *un concept par test* n'est pas outillée : rien n'indique comment identifier un concept, et le Listing 9-8 est décrit, pas transformé. Enfin, le lien entre les trois lois et F.I.R.S.T. n'est pas fait : les deux listes se succèdent sans articulation.

**Classes.** Aucun seuil : le chapitre dit *small*, puis *smaller than that*, refuse la mesure en lignes, propose la responsabilité — sans jamais donner de borne, même indicative. La raison de changer n'est pas opérationnalisée : le critère dépend d'un jugement sur les changements futurs, et Martin recommande explicitement de ne rien faire tant que le changement n'est pas là (p. 147). La cohésion repose sur un seul indicateur, l'usage des variables d'instance : une classe peut être cohésive autour d'un paquet de données sans cohérence conceptuelle, cas non traité. Le coût des petites classes est reconnu (une page devient presque trois, p. 146) mais jamais arbitré. Le découpage de `Sql` n'est pas montré en entier : corps de `generate()` absents, duplication entre variantes de `select` non traitée, migration des appelants non évoquée. `PrintPrimes` affirme une suite de tests qu'aucun listing ne montre. SRP, OCP et DIP sont illustrés, pas définis : les formulations complètes appartiennent à `[PPP]` et à *Clean Architecture*, renvoyé sans être nommé. Enfin, l'héritage n'est pas traité comme un problème de couplage, alors que le Listing 10-10 en fait un usage intensif (sept sous-classes de `Sql`), et la composition n'est jamais opposée à l'héritage.

**Ensemble.** Le lien logique est affirmé — les tests rendent le changement possible (p. 124), le découpage n'est pas une réécriture (p. 146) — mais aucun exemple ne déroule les deux ensemble : on ne voit jamais les tests qui ont permis de découper `Sql` ou `PrintPrimes`. Aucun cas de contradiction entre les conseils n'est examiné, par exemple un test très couplé à la classe concrète qu'on veut découper — situation banale, puisque découper `Sql` casse les tests écrits contre `Sql`. Aucun chiffre économique non plus : les arguments sont des récits et des analogies (boîte à outils, article de journal, mélodie), pas des mesures.

## Lecture d'agent

**Le seul critère dur du chapitre 9 est la lisibilité, et il se teste en lecture.** Un test dont on ne peut pas énoncer l'intention en une phrase, sans ouvrir le code de production, est à refactorer. Les symptômes de 9-1 sont directement détectables : duplication du montage, appels de conversion sans rapport avec l'intention, construction d'objets techniques au milieu du scénario, noms fautifs. Le remède est mécanique : extraire un DSL de test (`makePages`, `submitRequest`, `assertResponseIsXML`), faire apparaître BUILD-OPERATE-CHECK, itérer. Et ne pas concevoir ce DSL à l'avance (p. 127) : il émerge du refactoring des tests existants — ne pas proposer d'abstraction de test avant que trois tests la réclament.

**Le partage assert/concept, en pratique.** Ne pas appliquer la règle de l'assertion unique comme une règle de comptage. Appliquer le test du concept : le nom énonce-t-il une décision unique ? Si oui, plusieurs assertions sont acceptables (9-2), surtout quand le découpage produirait de la duplication de `given`/`when`. Si non, découper (9-8) — et vérifier que le découpage ne révèle pas un cas limite manquant, comme le 28 février de la p. 132. Le coût de la factorisation (`TEMPLATE METHOD`, `@Before`) doit rester inférieur au gain : Martin juge explicitement que ce serait trop de mécanique pour si peu (p. 130).

**Ce qui est autorisé dans un test et ne l'est pas dans le code de production.** On peut sacrifier l'efficacité (concaténations au lieu de `StringBuffer`, p. 129), jamais la propreté (p. 130). Un agent peut donc laisser passer une implémentation de test naïve et lente ; il ne peut pas laisser passer des noms cryptiques, des scénarios dupliqués ou une intention illisible. Attention : inefficace ne veut pas dire non déterministe — *Repeatable* reste exigé.

**Mesurer la taille d'une classe : ne pas compter les méthodes.** Trois passes : le nom décrit-il une responsabilité, sans `Manager`/`Processor`/`Super` ? peut-on décrire la classe en 25 mots sans employer *and* ? combien de raisons de changer indépendantes existe-t-il ? `SuperDashboard`, avec ses cinq méthodes, échoue au test du nom (`Super`) comme à celui du *and* dans sa description (p. 138) ; une classe longue peut passer si elle n'a qu'une raison de changer.

**Détecter une classe latente : regarder l'usage des variables, pas la longueur.** Si un sous-ensemble de méthodes partage un sous-ensemble de variables, il y a probablement une classe à extraire (p. 140-141). Le geste est réversible et bon marché : promouvoir les locales en champs, extraire, constater la perte de cohésion, séparer. C'est un mécanisme de découverte, pas une règle de style.

**Quand découper — et surtout quand ne pas découper.** Le critère est le changement réel (p. 147). Un indice de violation SRP, comme une méthode privée liée à un seul cas d'usage, est une hypothèse, pas un ordre de refactoring. Classe stable et complète : la laisser. Dès qu'on l'ouvre pour la modifier, envisager le découpage — c'est le moment où le risque est déjà payé.

**Le patron de découpage par axe de changement.** Les deux exemples de découpage du chapitre, et le cas d'inversion de dépendance, se lisent de la même façon : nommer les responsabilités, puis vérifier qu'un changement ne touche qu'une classe.

| Exemple | Axes identifiés | Classes obtenues |
|---|---|---|
| `PrintPrimes` (p. 146) | invocation / format de sortie / algorithme | `PrimePrinter`, `RowColumnPagePrinter`, `PrimeGenerator` |
| `Sql` (p. 147-149) | type d'instruction / détail d'une instruction / syntaxe commune | `Sql` abstraite, un sous-type par instruction, `Where`, `ColumnList` |
| `Portfolio` (p. 149-150) | calcul de la valeur / obtention des cours (inversion de dépendance, pas découpage en plusieurs classes) | `Portfolio`, interface `StockExchange`, implémentations concrète et de test |

Chaque ligne se vérifie par une question unique : si X change, combien de classes dois-je rouvrir ? Une seule : l'axe est bon. Toutes : l'axe est mal choisi.

**Garde-fous contre un agent trop zélé.** Trois refus fondés sur le texte : refuser de découper une classe stable au nom de SRP (p. 147) ; refuser d'introduire une abstraction avant que le changement soit réel, tout en orientant vers des abstractions les dépendances déjà identifiées comme volatiles (p. 149-150) ; refuser de réécrire — le modèle est le petit pas testé, pas la réécriture propre (p. 146). Et une séquence : on ne découpe pas `PrintPrimes` sans la suite de tests qui prouve que le comportement ne bouge pas. Tests d'abord, découpage ensuite.

**Le point aveugle à signaler dans un rapport.** Un audit fondé sur ces deux chapitres peut établir la lisibilité des tests, la taille en responsabilités, la cohésion et la direction des dépendances. Il ne peut pas conclure sur la couverture réelle, la vitesse de la suite, la duplication entre sous-classes, ni le coût de migration. Ces chapitres donnent des heuristiques de jugement, pas un tableau de bord : toute conclusion chiffrée doit venir d'une mesure extérieure au livre.
