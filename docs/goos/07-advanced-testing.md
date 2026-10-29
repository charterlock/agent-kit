# Persistance, threads et asynchronisme — chapitres 25-27

La cinquième partie de *Growing Object-Oriented Software* traite de ce que Freeman et Pryce appellent les sujets qui « regularly cause teams to struggle with test-driven development » (p. 287). Leur point commun, écrivent-ils, est qu'ils « cross the boundary between feature-level and system-level design » : pour le multithread, il faut tester à la fois le comportement qui s'exécute dans un thread et la manière dont les threads interagissent. D'où le diagnostic qui structure les trois chapitres : « such code is difficult to test when we're not clear about which aspect we're addressing. Lumping everything together produces tests that are confusing, brittle, and sometimes misleading » (p. 287). La réponse est partout la même — découper le problème en deux, tester chaque moitié avec un dispositif adapté, puis vérifier l'assemblage. Le chapitre 25 découpe persistance et logique métier ; le chapitre 26 découpe fonctionnalité et politique de concurrence ; le chapitre 27 découpe le déclenchement d'une activité asynchrone et l'observation de son effet.

## Repères

| Pages | Contenu |
|---|---|
| 287 | Ouverture de la partie V ; frontière feature-level / system-level |
| 289-291 | Ouverture du ch. 25 ; ce qu'un ORM cache ; isoler l'état persistant ; `DatabaseCleaner` |
| 292-294 | Frontières transactionnelles explicites ; TRANSACTOR ; transactions « container-managed » |
| 294-297 | Tester un objet qui persiste ; `CustomerBase` ; matchers ; nommage des types |
| 297-300 | Tester qu'un objet peut être persisté ; ROUND-TRIP ; réflexion ; entités liées |
| 300 | Coût des tests de base ; chaîne unitaires / intégration / bout-en-bout |
| 301-302 | Ouverture du ch. 26 ; cadres de concurrence imposés ; responsabilités de synchronisation |
| 302-305 | Séparer fonctionnalité et politique ; `Executor` ; `DeterministicExecutor` |
| 306 | Tester la synchronisation ; invariants observables ; « Safety First » |
| 307-310 | Stress test d'`AuctionSearch` ; le faire échouer ; deux corrections |
| 311-314 | Objets passifs ; `MultithreadedStressTester` ; limites des stress tests |
| 315-318 | Ouverture du ch. 27 ; synchrone vs asynchrone ; échantillonner ou écouter ; clignotement |
| 318-322 | `NotificationTrace`, `Poller`, `Probe`, `Timeout` ; `assertEventually` |
| 322-325 | Tests qui s'emballent ; retour au même état ; mises à jour perdues |
| 325-327 | Action sans effet ; synchronisation vs assertion ; sources d'événements externalisées |

Les pages 288 et 328 sont blanches. Les figures 27.1 à 27.3 (p. 323-324) ne sont présentes que par leur légende ; le texte ne les décrit pas assez pour qu'on les reconstitue, et rien ici ne le prétend. Les listings Java sont abondants mais l'extraction est localement fautive : l'interface déclare `customersWithExpiredCreditCardsAt(Date)` (p. 294) alors que le test appelle `customersWithExpiredCreditCardsAsOf(date)` (p. 295) ; le nom `auctionSearchFinshed` apparaît sans `i` dans le commentaire de la page 310 ; `MultiThreadedStressTester` et `MultithreadedStressTester` coexistent (p. 311). Aucun de ces écarts ne change l'argument, mais ils interdisent de recopier le code tel quel comme référence de compilation.

---

## Chapitre 25 — Testing Persistence (p. 289-300)

### 25.1 Ce qu'un ORM déplace dans le test (p. 289)

Le chapitre part du principe déjà posé au chapitre 8 : quand une abstraction est définie au-dessus d'une API tierce, on peut tester qu'elle se comporte comme attendu une fois intégrée, mais on ne peut plus s'en servir pour recevoir du feedback sur sa conception. Un ORM est le cas d'école : « ORM hides a lot of sophisticated functionality behind a simple API » (p. 289). La liste de ce qu'il faut alors vérifier est longue et hétérogène — requêtes correctes, mappings correctement configurés, dialecte SQL compatible, mises à jour et suppressions compatibles avec les contraintes d'intégrité, interaction correcte avec le gestionnaire de transactions, libération rapide des ressources externes, bugs du pilote contournés.

À cette difficulté technique s'ajoute une difficulté de **qualité du test** : « There are components running in the background that the test must set up correctly. Those components have persistent state that could make tests interfere with each other » (p. 289). Il faut donc plus d'effort pour garder les tests lisibles et pour produire des diagnostics qui disent dans quel composant et pourquoi le test a échoué. Tout le chapitre est un traitement de cette complexité additionnelle.

Le scénario fil rouge est un service d'*auction sniping* : un client se connecte à plusieurs sites d'enchères, possède une ou plusieurs méthodes de paiement (carte de crédit ou service en ligne « PayMate »), une adresse de contact, et une adresse de facturation pour la carte. Les entités persistantes correspondantes ne sont données que par une figure (25.1, p. 290), sans liste de champs : le texte précise seulement qu'elle « only includes the fields that show what the purpose of the entity is ».

### 25.2 Isoler les tests qui touchent l'état persistant (p. 290-291)

Le constat de départ est une asymétrie d'outillage : « Since persistent data hangs around from one test to the next, we have to take extra care to ensure that persistence tests are isolated from one another. JUnit cannot do this for us, so the test fixture must ensure that the test starts with its persistent resources in a known state » (p. 290). Concrètement, pour une base : supprimer les lignes des tables avant le test. Mais l'opération dépend des contraintes d'intégrité — il peut falloir un ordre strict, et les suppressions en cascade peuvent nettoyer plusieurs tables d'un coup.

La règle de placement est nette et contre-intuitive : **nettoyer au début, pas à la fin**. « Each test should initialize the persistent store to a known state when it starts » (p. 291). Le bénéfice est double. Un test lancé isolément laisse derrière lui les données qui ont provoqué l'échec, ce qui aide au diagnostic ; lancé en suite, c'est le test suivant qui nettoie d'abord, donc l'isolation tient quand même. Le livre rapproche ce choix de la technique de « Recording the Failure » (p. 221) où le journal était vidé avant de démarrer l'application.

Le savoir sur l'ordre de nettoyage est un savoir qui périme avec le schéma : « The order in which tables must be cleaned up should be captured in one place because it must be kept up-to-date as the database schema evolves » (p. 291). D'où l'extraction en objet subordonné, `DatabaseCleaner`, construit sur un `EntityManager`, qui ouvre une transaction, boucle sur un tableau `ENTITY_TYPES` dans l'ordre voulu, exécute un `delete from` par type, et commite. Le tableau est la seule copie de l'ordre ; il est appelé depuis une méthode `@Before` du test.

Le livre ne dit pas comment garantir que ce tableau reste complet. C'est une liste tenue à la main, et une entité oubliée produira une contamination silencieuse — exactement le genre de défaut que le chapitre cherche à rendre visible. Le point est repris plus bas, dans la section des affirmations non démontrées.

### 25.3 Rendre explicites les frontières transactionnelles (p. 292-293)

La technique répandue consiste à exécuter chaque test dans une transaction annulée à la fin : l'état persistant est identique avant et après. Le livre l'écarte pour trois raisons, dont la première est la plus forte :

> « The problem with this technique is that it doesn't test what happens on commit, which is a significant event. » (p. 292)

Le commit est le moment où l'ORM vide en base l'état des objets qu'il gère en mémoire et où la base vérifie ses contraintes d'intégrité. « A test that never commits does not fully exercise how the code under test interacts with the database » (p. 292). S'y ajoutent l'impossibilité de tester les interactions entre transactions distinctes et la perte des données utiles au diagnostic.

La prescription est donc : « Tests should explicitly delineate transactions », et les frontières doivent **ressortir à la lecture**. Le dispositif est le TRANSACTOR, objet subordonné qui exécute une unité de travail dans une transaction. `UnitOfWork` est une interface à une méthode `work()` ; `JPATransactor.perform(UnitOfWork)` ouvre la transaction, exécute, commite, et annule sur exception. Le code d'appel passe une classe anonyme, ce qui rend le travail visible au point d'appel.

Un détail du listing mérite d'être signalé parce que le livre ne le commente pas : le `catch (PersistenceException e) { throw e; }` précède le `catch (Exception e)` qui, lui, appelle `rollback()`. Une `PersistenceException` est donc relayée **sans annulation explicite** dans ce transactor. On peut supposer que le fournisseur JPA a déjà marqué la transaction comme *rollback-only*, mais le texte ne le dit pas et ne le justifie pas.

Le patron est revendiqué au-delà des tests : « This pattern is so useful that we regularly use it in our production code as well » (p. 293).

### 25.4 Le cas des transactions gérées par conteneur (p. 293-294)

Objection prévisible : beaucoup d'applications Java délèguent les frontières transactionnelles au framework — Java EE, Spring — qui ouvre la transaction à l'entrée d'un composant et la valide ou l'annule selon le résultat de la requête. Le livre répond que la technique reste compatible : dans le code applicatif, rien ne marque les frontières, mais « The tests for those objects, however, need to manage transactions explicitly—which is what a transactor is for » (p. 294).

La condition de validité est que le transactor de test utilise **le même gestionnaire de transactions, configuré de la même façon**, que l'application. L'argument est alors normatif plus qu'empirique : « It should make no difference whether a transaction is controlled by a block wrapped around our code by the framework, or by a transactor in our tests. But if we've made a mistake and it does make a difference, our end-to-end tests should catch such failures by exercising the application code in the container » (p. 294). Autrement dit, l'équivalence est postulée, et le filet est ailleurs.

### 25.5 Tester un objet qui persiste (p. 294-296)

Le domaine expose `CustomerBase`, avec `addCustomer(Customer)` et une recherche de clients dont la carte arrive à expiration. Pour le code qui *consomme* cette interface, on peut la mocker. Mais l'implémentation `PersistentCustomerBase`, adossée à JPA, doit être testée pour elle-même : « that the queries it makes and the object/relational mappings are correct » (p. 294).

Le test procède par deux helpers qui encapsulent chacun une transaction : `addCustomers(...)` pour l'état initial, `assertCustomersExpiringOn(...)` pour la requête et l'assertion. Les clients sont construits par des BUILDERS de test, avec quatre dates autour d'une échéance : 1er janvier, 5 juin, exactement le 6 juin (l'échéance), et le 7 juin. Le cas « exactement à l'échéance » est celui qui distingue `<` de `<=` : l'implémentation utilise `d.expiryDate < :deadline`, et le test attend deux résultats seulement, ce qui épingle la borne.

Les noms des clients sont auto-descriptifs — « Alice (Expired) », « Bob (Expired) », « Carol (Valid) », « Dave (Valid) » — précisément pour que le rapport d'échec soit lisible. L'alternative, dit le livre, aurait été de faire porter l'assertion sur l'identifiant de persistance assigné par JPA ; c'est plus complexe (l'identifiant n'est pas exposé sur `Customer`) et moins parlant.

Deux remarques de méthode, importantes pour un agent qui lit ce chapitre comme une recette :

- `addCustomer()` n'est pas testé isolément. Le test s'en sert pour mettre la base en état, et c'est la **relation** entre l'ajout et la requête ultérieure qui est vérifiée : « what we actually care about is the relationship between the result of calling addCustomer() and subsequent queries, so we probably won't test addCustomer() independently » (p. 296). Et si un effet de `addCustomer()` n'était visible par aucune fonctionnalité du système, il faudrait « ask some hard questions about its purpose before writing a special test query to cover it » (p. 296).
- La séparation est nette entre ce qui sait **quoi** attendre (le corps du test, qui construit un matcher Hamcrest) et ce qui sait **comment** interroger (le helper réutilisable). C'est ce que le livre appelle « Better Test Structure with Matchers » : `containsInAnyOrder(...)` compose des sous-matchers, `customerNamed(...)` est un matcher maison, et l'assertion finale se lit comme une phrase.

L'implémentation qui passe tient en deux méthodes et quatre lignes utiles. Le livre prévient contre la tentation de la trouver triviale : elle « relies on a lot of XML configuration that we haven't included and on a third-party framework that implements the EntityManager's simple API » (p. 297). La difficulté a été déplacée dans la configuration, donc dans les tests.

### 25.6 Pourquoi ni « Repository » ni « DAO » (p. 297)

Le couple `CustomerBase` / `PersistentCustomerBase` *est* un REPOSITORY / DATA ACCESS OBJECT, mais le livre refuse les trois noms dans le code, pour trois raisons distinctes :

1. « Using such terms leaks knowledge about the underlying technology layers (persistence) into the application domain, and so breaks the "ports and adapters" architecture » (p. 297). Les objets qui utilisent `CustomerBase` sont indifférents à la persistance ; les `Customer` aussi — un programme doit pouvoir créer et utiliser un `Customer` sans base. Seul `PersistentCustomerBase` connaît le mapping.
2. « We prefer not to name classes or interfaces after patterns » : ce qui compte est la relation aux autres classes, pas le motif. Si l'implémentation change de mécanisme, le nom devient mensonger.
3. Éviter les mots génériques — « data », « object », « access » — et nommer un concept du domaine ou une façon de relier domaine et technique.

C'est une règle de nommage vérifiable en revue, et une thèse d'architecture : le nom du type est l'endroit où fuite l'ignorance de la couche technique.

### 25.7 Tester qu'un objet *peut* être persisté (p. 297-299)

Un échec de `PersistentCustomerBaseTest` est difficile à localiser : « A test failure could be caused by a defect in a query, the mapping of the Customer class, the mapping of any of the classes that it uses, the configuration of the ORM, invalid database connection parameters, or a misconfiguration of the database itself » (p. 297). D'où un test supplémentaire, de granularité plus fine, dont le seul rôle est de réduire l'espace des causes possibles :

> « A useful test is to "round-trip" instances of all persistent entity types through the database to check that the mappings are configured correctly for each class. » (p. 297)

Le ROUND-TRIP est présenté comme un patron générique, valable pour toute traduction réflexive d'objets vers une autre forme — sérialisation, mapping XML, ORM : « The mapping can be defined by compact, declarative code or configuration, but misconfiguration creates defects that are difficult to diagnose » (p. 298).

Le test `roundTripsPersistentObjects` boucle sur une liste de BUILDERS, un par type d'entité. Pour chacun : construire et persister dans une transaction (`persistedObjectFrom`), puis recharger et comparer dans une **autre** transaction (`assertReloadsWithSameStateAs`). La séparation entre les deux transactions n'est pas cosmétique : c'est elle qui garantit que la relecture passe par la base et non par l'état déjà chargé en mémoire. L'échec est enveloppé pour nommer le type fautif : `"could not round-trip " + typeNameFor(builder)`, où `typeNameFor` retire le suffixe `Builder` du nom de classe.

La comparaison elle-même est doublement indirecte : l'identifiant est extrait par réflexion, `entityManager.find(type, id)` recharge une copie, et un matcher maison `hasSamePersistentFieldsAs` compare par réflexion les champs persistants. Le livre justifie explicitement cette entorse au « tester par l'API publique » :

> « We're using these round-trip tests to test-drive the configuration of the ORM, as it maps our objects into the database. We're not test-driving the design of the objects themselves. » (p. 299)

L'argument est que l'ORM lui-même utilise la réflexion pour sauver et relire cet état ; le test emploie donc la même technique que le code testé pour vérifier son comportement. C'est cohérent, mais cela signifie aussi que le test ne vérifie pas un *comportement* : il vérifie une **configuration**, et il est aussi fragile que la configuration qu'il couvre.

### 25.8 Entités liées et builders décorés (p. 299-300)

La liste de builders se complique dès qu'il y a des relations et que la sauvegarde n'est pas en cascade. Le cas donné est celui des données de référence : le système connaît un nombre limité de sites d'enchères ; un `Customer` a des `AuctionSiteCredentials` qui pointent vers ces sites. Sauver le client sauve ses identifiants, mais pas les sites référencés, qui doivent déjà exister. Et si l'identifiant est associé à un site absent, la contrainte d'intégrité est violée.

La solution est un DECORATOR sur le builder : `persisted(new AuctionSiteBuilder())` renvoie un builder qui construit puis persiste immédiatement l'entité, avant qu'elle soit associée. Conséquence directe sur le contrat de la liste : le builder doit être appelé **dans une transaction**, puisque certains builders liés exécutent des opérations qui exigent une transaction active. Le livre signale ce couplage sans le déplorer — c'est le prix de builders qui savent créer un graphe d'entités valide.

Le test de persistance est donc devenu, en pratique, un test de **schéma et de mapping** : chaque builder est un cas, chaque type est couvert, et un échec pointe un type. C'est un investissement de maintenance réel, que le livre assume par le bénéfice de diagnostic.

### 25.9 Le coût des tests de base (p. 300)

Le titre de la section est une concession : « But Database Tests Are S-l-o-w! ». Les tests qui tournent contre une infrastructure réaliste sont beaucoup plus lents que des tests tout en mémoire. La réponse n'est pas de renoncer, mais de **stratifier** :

1. des tests unitaires très rapides, en mémoire, sur une interface propre définie dans les termes du domaine, avec une implémentation de persistance mockée — le livre renvoie à « Only Mock Types That You Own » (p. 69) ;
2. des tests d'intégration plus lents, qui sortent du processus, généralement par des API tierces, et dépendent de la configuration de services externes (bases, brokers) ;
3. des tests bout-en-bout contre un système packagé et déployé dans un environnement de production-like.

« This lets us organize our tests into a chain of phases » (p. 300) : feedback rapide si la logique applicative casse, feedback incrémental sur l'intégration à des granularités de plus en plus grossières. Le chapitre ne donne aucune mesure de durée ni de proportion entre les étages ; il donne un critère d'ordre, pas un budget.

---

## Chapitre 26 — Unit Testing and Threads (p. 301-314)

### 26.1 Pourquoi la concurrence résiste au TDD (p. 301-302)

L'épigraphe de Conan Doyle — « It is decreed by a merciful Nature that the human brain cannot think of two things simultaneously » — annonce la thèse : le problème n'est pas seulement le code, c'est ce qu'on demande au testeur de tenir en tête en même temps. Le constat est sans concession : « Unit tests cannot give you as much confidence in system quality because concurrency and synchronization are system-wide concerns » (p. 301). Trois symptômes : il faut réussir la synchronisation *dans* le système **et** entre le test et le système ; les échecs sont difficiles à diagnostiquer ; « exceptions may be swallowed by background threads or tests may just time out with no clear explanation » (p. 301).

D'où une prescription d'ordre architectural, faite avant le code : « it's worth thinking about the system's concurrency architecture ahead of time. You don't need to design it in great detail, just decide on a broad-brush architecture and principles by which the system will cope with concurrency » (p. 301). Le livre observe que cette architecture est le plus souvent **prescrite par le cadre** :

| Cadre | Politique imposée | Conséquence pour le code |
|---|---|---|
| Swing | un thread de dispatch des événements | un handler long gèle l'interface ; les traitements longs doivent spawner des *worker threads*, qui doivent se resynchroniser avec l'EDT pour mettre à jour l'UI |
| Conteneur de servlets | un pool de threads | plusieurs threads actifs simultanément dans la même instance de servlet |
| Java EE | le conteneur gère tout | un seul thread entre dans un composant à la fois ; un composant ne crée pas ses propres threads |
| Smack (Auction Sniper) | un thread daemon pour XMPP | les messages arrivent sur un thread unique ; l'application doit synchroniser Smack et Swing pour ne pas corrompre l'UI |

Quand il faut concevoir de zéro, le livre mentionne les outils de modélisation formelle — deadlock, livelock, starvation — et renvoie à Magee, *Concurrency: State Models & Java Programs*, et à l'outil LTSA. Mais la modélisation ne franchit pas le fossé entre design et implémentation : « Even with a proven design, however, we have to cross the chasm between design and implementation » (p. 302). D'où la répartition des rôles : « Once we've designed how the system will manage concurrency, we can test-drive the objects that will fit into that architecture. Unit tests give us confidence that an object performs its synchronization responsibilities [...] Coarser-grained tests, such as system tests, give us confidence that the entire system manages concurrency correctly » (p. 302).

### 26.2 Séparer fonctionnalité et politique de concurrence (p. 302-303)

Le problème est posé en termes de **diagnostic**, pas d'élégance. Un objet qui mélange les deux préoccupations rend chaque échec ambigu : est-ce la logique ou la synchronisation ? Et le test lui-même doit se synchroniser avec les threads de fond, sous peine d'assertions prématurées ou de threads survivants qui polluent les tests suivants. « Worse, in the presence of threads, unit tests do not usually report failures well » (p. 302).

L'exemple est une recherche d'enchères concurrente. `AuctionSearch` envoie les mots-clés à chaque `AuctionHouse` et annonce les résultats à un `AuctionSearchConsumer`. Si l'objet crée lui-même ses threads, « we will have to implement the searching and notification functionality and the synchronization at the same time » (p. 303) — et, en cas d'échec, démêler les deux.

La décision de conception est l'injection d'un **TASK RUNNER**, avec une formule qui vaut d'être retenue : « We want to separate the logic that splits a request into multiple tasks from the technical details of how those tasks are executed concurrently » (p. 303). En test, on injecte un runner qui exécute les tâches directement ; en production, un runner qui crée des threads.

### 26.3 L'EXECUTOR et le DETERMINISTIC EXECUTOR (p. 303-305)

L'interface choisie est celle du JDK, `java.util.concurrent.Executor`, à une méthode `execute(Runnable)`. Pour le test, il faut exécuter les tâches **sur le thread de test**, après le retour de l'appel. Le livre écarte le mock jMock avec action personnalisée — « that sounds too complicated » — au profit d'une petite classe, `DeterministicExecutor`, fournie par jMock, qui met les tâches en file et les exécute sur demande.

Le test `searchesAllAuctionHouses` se lit en trois temps :

1. les `StubAuctionHouse` sont configurés pour rendre des résultats connus sur les mots-clés ;
2. les attentes du mock `consumer` sont posées avec une **machine à états** jMock : les deux notifications de résultats, dans n'importe quel ordre, uniquement tant que l'état `searching` n'est pas `done`, puis exactement une notification de fin, qui fait passer à `done` ;
3. `search.search(keywords)` remplit la file, puis `executor.runUntilIdle()` vide la file — donc tout s'exécute sur le thread de test.

Le bénéfice est énoncé sans détour : « The tasks run on the test thread, so any assertion failures will be caught and reported by JUnit, and we don't have to worry about synchronizing the test thread with background threads » (p. 304). L'état `searching` n'est pas décoratif : il encode l'**ordre** partiel (« les résultats, puis la fin ») sans imposer d'ordre entre les résultats, ce qui est exactement l'invariant fonctionnel.

Le livre note aussi un choix de stub plutôt que de mock : un `StubAuctionHouse` écrit à la main, et non une `allowance` jMock, pour « reduce the "noise" in the failure reports » (p. 303). Ce détail revient plus loin, quand les rapports d'échec deviennent le principal outil de diagnostic.

L'implémentation initiale compte les recherches en cours dans un `int runningSearchCount`, incrémenté avant de soumettre la tâche, décrémenté à la fin, la décrémentation à zéro déclenchant la notification de fin. Le livre signale immédiatement que c'est **non sûr** : « Different threads may overwrite each other when they decrement the field » (p. 305). Mais il souligne deux gains déjà acquis : la fonctionnalité est testable sans bruit de threads, et « the object's API no longer hides its concurrency policy » (p. 305).

C'est là que se noue l'argument architectural : « Concurrency is a system-wide concern that should be controlled outside the objects that need to run concurrent tasks » (p. 305). En injectant un `Executor` au constructeur, on applique le principe de *context independence* : l'application peut adapter l'objet à sa politique de threads — par exemple un pool borné — sans toucher à l'implémentation.

### 26.4 Comment tester la synchronisation (p. 306)

Le passage du fonctionnel au synchronisé change de nature : on ne peut plus écrire un test déterministe. « Without precise control over the thread scheduler, we can't guarantee that our tests will find synchronization errors. The best we can do is run the same code enough times on enough threads to give our tests a reasonable likelihood of detecting the errors » (p. 306). C'est un aveu de probabilité, pas de certitude, et il structure toute la section.

La méthode s'appuie sur une notion précise, distinguée des invariants du *design by contract* (note 1, p. 306) : les **invariants observables vis-à-vis de la concurrence**, c'est-à-dire les aspects du comportement observable qui ne dépendent pas du nombre de threads appelants. Leur intérêt pratique est qu'on peut faire varier le nombre de threads sans réécrire les assertions. D'où une procédure en quatre temps : énoncer un invariant observable ; écrire un stress test qui exerce l'objet plusieurs fois depuis plusieurs threads ; **regarder le test échouer et le régler jusqu'à ce qu'il échoue de façon fiable à chaque exécution** ; le faire passer en ajoutant la synchronisation.

Le point le plus contre-intuitif est là : un stress test qui n'a jamais échoué ne prouve rien. Le livre ajoute une variante de pratique, « Safety First » : dans la vraie vie, il écrit souvent le test fonctionnel **et** le stress test avant tout code, vérifie que les deux échouent, puis les fait passer ensemble — « This helps us avoid checking in code that passes its tests but contains concurrency errors » (p. 306).

### 26.5 Le stress test d'AuctionSearch (p. 307-308)

L'invariant choisi : « it notifies the consumer just once when the search has finished, no matter how many AuctionHouses it searches—that is, no matter how many threads its starts » (p. 307). Noter la formulation : l'invariant porte sur le nombre de notifications, pas sur l'ordre ni sur le contenu.

Le dispositif : un `ExecutorService` réel (`Executors.newCachedThreadPool()`, donc de vrais threads de fond) ; un `Mockery` configuré avec un `Synchroniser` via `setThreadingPolicy`, car jMock n'est pas *thread-safe* par défaut ; des constantes de « degré de stress » en tête de classe — `NUMBER_OF_AUCTION_HOUSES = 4`, `NUMBER_OF_SEARCHES = 8` — pour rendre le réglage visible et modifiable ; `@Test(timeout=500)` sur la méthode, et un `@After` qui fait `shutdown()` puis `awaitTermination(1, SECONDS)`.

Le corps du test ignore les notifications de résultats — `ignoring(consumer).auctionSearchFound(...)` — parce que l'objet du test est la terminaison propre, pas le contenu. Puis il répète `completeASearch()` huit fois. Chaque appel remet la machine à états à `in progress`, pose l'attente `exactly(1).of(consumer).auctionSearchFinished(); then(searching.is("done"))`, déclenche la recherche, et **attend** : `synchroniser.waitUntil(searching.is("done"))`.

Le livre justifie le recours à jMock pour ce test tout en le relativisant : « We don't always use jMock for stress tests because expectation failures interfere with the threads of the object under test. On the other hand, jMock reports the actual sequence of calls to its mock objects when there is a failure, which helps diagnose defects » (p. 307). C'est un compromis explicite entre perturbation et diagnostic.

### 26.6 Faire échouer le test, et lire l'échec (p. 308-309)

La règle est énoncée comme un impératif méthodologique :

> « It's important to watch a stress test fail. It's too easy to write a test that passes even though the tested object has a synchronization hole. So, we "test the test" by making it fail before we've synchronized the code, and checking that we get the failure report we expected. » (p. 308)

Si le rapport n'est pas celui attendu, il faut augmenter threads ou itérations « until we can trust the test to reveal the error ». La note 2 concède que ces paramètres peuvent différer selon l'environnement — développement ou build — et qu'il « needs addressing » sans que le chapitre le traite.

Le rapport d'échec effectivement obtenu est reproduit (p. 309). Il dit `unexpected invocation: consumer.auctionSearchFinished()`, rappelle les attentes (`allowed, already invoked 5 times` pour les résultats ; deux attentes `expected once, already invoked 1 time` pour la fin), l'état (`searching is done`), puis déroule la séquence réelle des appels. La conclusion est immédiate : « This says that AuctionSearch has called auctionFinished() once too often » (p. 309). Un tel rapport n'est possible que parce que le mock enregistre et restitue la séquence — d'où l'insistance du chapitre sur la qualité des messages.

### 26.7 Corriger deux fois (p. 309-310)

Première correction, celle que tout le monde tente : remplacer l'`int` par un `AtomicInteger` et utiliser `incrementAndGet()` / `decrementAndGet()`. Le test **échoue encore**. C'est le moment le plus instructif du chapitre.

Le diagnostic s'appuie sur un renversement de symptôme : avant, l'accès non sûr faisait **perdre des mises à jour** et produisait *moins* de notifications que prévu ; maintenant, il y en a *trop*. Donc le compteur n'est pas le seul problème. La course restante est décrite précisément (p. 310) : le thread principal incrémente avant de créer chaque thread de tâche ; une fois qu'il a commencé à en créer, l'ordonnanceur peut le préempter et laisser les tâches déjà lancées s'exécuter. Si toutes se terminent avant qu'il reprenne, elles décrémentent jusqu'à zéro et la dernière émet la notification de fin. Quand le thread principal reprend, il lance les recherches restantes, qui déclencheront une **seconde** notification.

Le commentaire du livre sur ce moment vaut comme thèse de méthode :

> « This sort of error shows why we need to write stress tests, to make sure that we see them fail, and to understand the failure messages—it's also a good motivation for us to write comprehensible failure reports. This example also highlights the benefits of splitting tests of "raw" functionality from threaded tests. » (p. 310)

La correction consiste à **fixer le compte au nombre attendu avant de lancer quoi que ce soit** : `runningSearchCount.set(auctionHouses.size())` en tête de `search()`, et suppression de l'incrément dans `startSearching()`. L'invariant devient vrai par construction : le compteur ne dépend plus de l'ordonnancement des créations.

Le patron réutilisable ici est un patron de **course à l'initialisation** : compter les tâches *avant* de les créer, jamais au fil de leur création. Un agent qui relit ce passage doit en tirer une règle de revue : chercher tout compteur de travail en cours dont l'incrément est adjacent à la soumission d'une tâche.

### 26.8 Stress-tester un objet passif (p. 311-312)

`AuctionSearch` est actif : il appelle un executor. Le cas plus fréquent est l'objet **passif** : « Most objects that are concerned with threading, however, don't start threads themselves but have multiple threads "pass through" them and alter their state » (p. 311). Les servlets en sont l'exemple canonique : ils doivent supporter plusieurs threads sur la même instance.

Le critère de correction est énoncé comme une équivalence : « When all the threads have finished, the state of the object should be the same as if those calls had happened in sequence » (p. 311). C'est la définition testable de la linéarisabilité, même si le mot n'est pas employé.

L'exemple est minimal : `AtomicBigCounter`, avec un `BigInteger count`, une méthode `count()` et une méthode `inc()` qui fait `count = count.add(BigInteger.ONE)`. Non synchronisé, il perd des mises à jour dès que plusieurs threads appellent `inc()`. Le test attend que le compte final soit égal au nombre d'appels — ce qui est précisément l'invariant « comme si les appels étaient séquentiels ».

La mécanique de threads est extraite dans un objet subordonné, `MultithreadedStressTester`, construit avec un nombre d'itérations (25 000 dans l'exemple), doté de `stress(Runnable)`, `shutdown()` et `totalActionCount()`. Le corps du test tient en cinq lignes et se lit sans bruit : lancer, arrêter, comparer. Le livre justifie l'extraction par la lisibilité — « the mess of detail for launching and synchronizing threads would get in the way of understanding the intent » (p. 311).

L'échec est reproduit : `Expected: <50000> got: <36933>` (p. 312). Le nombre exact n'a pas de valeur en soi ; ce qui compte est qu'il soit **inférieur** au total, signature d'une mise à jour perdue. La correction est `synchronized` sur `inc()` et `count()`.

### 26.9 Synchroniser le thread de test avec les threads de fond (p. 312-313)

Un test qui lance des threads ne peut rien affirmer avant d'avoir synchronisé son thread avec eux. La solution la plus simple est le sommeil fixe — `Thread.sleep(250)` dans une méthode `waitForSearchToFinish()`. Le livre la tolère puis l'écarte : « This works for occasional use—a sub-second delay in a few tests won't be noticeable—but it doesn't scale » (p. 312). Deux objections, de nature différente :

1. **Cumul** : à mesure que les tests à délai se multiplient, la suite ralentit au point de devenir une gêne. D'où la norme : « We must be able to run all the unit tests so quickly as to not even think about whether we should » (p. 312).
2. **Portabilité** : un délai calibré pour une machine faible ralentit partout ailleurs, et un nouvel environnement impose un nouveau réglage.

L'alternative montrée est le `Synchroniser` de jMock, qui attend sur une machine à états : `waitUntil(searching.is("finished"))` ou `waitUntil(searching.isNot("in progress"))`. Deux propriétés à retenir : ces méthodes **bloquent indéfiniment** si la condition n'arrive jamais, d'où l'obligation d'un timeout de test, `@Test(timeout=500)` ; et l'implémentation repose sur des moniteurs Java, donc un test réussi avance aussitôt — « A test will run as fast as possible if successful [...] and only wait the entire 500 ms for failures. So, most of the time, the synchronization will not slow down the test suite » (p. 313).

Le livre mentionne qu'on peut écrire un utilitaire équivalent si l'on n'utilise pas jMock, et renvoie au chapitre 27 pour d'autres techniques.

### 26.10 Les limites des stress tests unitaires (p. 313-314)

La section est un exercice d'honnêteté, et c'est probablement ce qu'un agent doit retenir le plus fermement.

**Ce que le découpage apporte.** Un jeu de tests séparé pour la synchronisation localise le défaut. Le diagnostic au débogueur est explicitement disqualifié : « It is very difficult to diagnose race conditions with a debugger, as stepping through code (or even adding print statements) will alter the thread scheduling that's causing the clash » (p. 313) — ce sont les *Heisenbugs*. Si un stress test casse alors que les tests fonctionnels passent, on sait que la logique est intacte et que la synchronisation a été atteinte ; et réciproquement.

**Ce qu'il ne peut pas apporter.** « Obviously, stress tests offer only a degree of reassurance that code is thread-safe, not a guarantee » (p. 313). Les raisons sont cumulatives : différences d'ordonnancement entre systèmes d'exploitation, entre versions d'un même système, entre combinaisons de processeurs ; présence d'autres processus sur la machine qui perturbent l'ordonnancement pendant le test. La seule réponse est processuelle : exécuter les tests souvent, dans une gamme d'environnements — localement avant commit, sur plusieurs serveurs de build après commit — et régler volume de travail et nombre de threads jusqu'à une fiabilité « enough », dont le livre précise que c'est « an engineering decision for the team » (p. 313).

**Le filet.** Le livre assume une approche « belt and braces » (p. 313) à quatre étages : stress tests unitaires pour synchroniser et localiser ; tests bout-en-bout pour vérifier que les politiques de synchronisation s'intègrent à l'échelle du système ; modélisation formelle (LTSA) quand l'architecture n'est pas imposée par un cadre ; analyse statique dans le build, avec Findbugs en exemple. Aucun étage n'est présenté comme suffisant, et le chapitre renvoie explicitement au suivant pour l'échelle supérieure : code réparti sur plusieurs processus, impossibilité de contrôler la création des threads par un executor, événements de synchronisation difficiles à détecter, erreurs avalées avant d'être rapportées (p. 314).

---

## Chapitre 27 — Testing Asynchronous Code (p. 315-327)

### 27.1 Le problème : le contrôle revient trop tôt (p. 315-316)

La différence décisive avec un test ordinaire est énoncée en une phrase : « control returns to the test before the tested activity is complete—returning from the call to the target code does not mean that it's ready to be checked » (p. 315).

Le contraste est donné par deux tests. Le premier est synchrone : ajouter deux fois la même chaîne dans un `HashSet` et vérifier que la taille vaut 1 teste réellement l'unicité, parce que `add()` a fini son travail au retour. Le second est asynchrone : envoyer un achat puis une vente du même titre le même jour, et vérifier que la position nette est nulle. Le message est transmis et traité concurremment au test, donc l'assertion peut tomber après les deux messages (le test passe correctement), après un seul (il échoue à tort), ou avant les deux — et alors « passing, but testing nothing at all » (p. 316). La formule est le cœur du chapitre : un test asynchrone mal synchronisé n'est pas seulement instable, il peut être **vert et vide**.

Le livre ajoute que les frameworks de test offrent peu d'aide : « They mostly assume that the tests run in a single thread of control, leaving the programmer to build the scaffolding needed to test concurrent behavior » (p. 316). D'où l'objet du chapitre : des pratiques pour des tests fiables et réactifs.

### 27.2 Échantillonner ou écouter (p. 316-317)

Le principe fondateur est double, et le second membre est le plus souvent oublié :

> « An asynchronous test must wait for success and use timeouts to detect failure. This implies that every tested activity must have an observable effect » (p. 316).

Corollaire : « If an activity has no observable effect, there is nothing the test can wait for, and therefore no way for the test to synchronize with the system it is testing » (p. 316). C'est un critère de testabilité qui remonte à la conception : une activité sans effet observable n'est pas testable de façon asynchrone, point.

Deux façons d'observer : **échantillonner** l'état observable, ou **écouter** les événements émis. « Sampling is often the only option because many systems don't send any monitoring events » (p. 316), mais les deux se combinent fréquemment sur les deux extrémités d'un même système. L'exemple est celui d'Auction Sniper : les tests bout-en-bout échantillonnent l'interface via WindowLicker, mais écoutent les événements de chat dans le faux serveur d'enchères.

### 27.3 Tests qui clignotent (p. 317)

Placée avant la mise en œuvre des deux stratégies, cette mise en garde est un argument culturel autant que technique. Un test clignote si son timeout est trop proche du temps normal d'exécution, ou s'il ne se synchronise pas correctement. Sur un petit système, cela peut sembler tolérable ; ça ne l'est pas, pour trois raisons : à mesure que la suite grandit, il devient de plus en plus difficile d'obtenir une exécution sans aucun clignotement ; « Flickering tests can mask real defects » (p. 317), car si le système échoue parfois, les tests qui le détectent **correctement** ressemblent à des tests instables et un échec intermittent détecté par un test fiable finit ignoré ; enfin « Allowing flickering tests is bad for the team. It breaks the culture of quality where things should "just work", and even a few flickering tests can make a team stop paying attention to broken builds » (p. 317).

La conclusion est nuancée mais ferme : un compromis est parfois nécessaire, « but this should be done reluctantly and include a plan for when it will be fixed » (p. 317).

### 27.4 Réussir vite (p. 317-318)

Le sommeil fixe est écarté pour la même raison qu'au chapitre 26, avec une formulation qui fixe la règle d'or : « We know we'll have to wait for failing tests to time out, but succeeding tests should be able to finish as soon as there's a response from the code » (p. 317).

D'où la comparaison des deux stratégies d'observation, qui est le tableau à retenir du chapitre :

| | Écouter (notifications) | Échantillonner (polling) |
|---|---|---|
| Mécanisme | le thread de test se bloque sur un moniteur jusqu'à notification ou timeout | appels répétés à une sonde, avec un délai court entre échantillons |
| Latence en cas de succès | immédiate au signal | jusqu'à un intervalle de polling |
| Coût | quasi nul | charge imposée au système, proportionnelle à la fréquence |
| Risque principal | notification arrivée avant l'attente (course) | mise à jour perdue, état intermédiaire manqué |
| Disponibilité | exige que le système émette des événements | fonctionne sur tout état observable |

Le livre tranche : « Of the two observation strategies we outlined in the previous section, listening for events is the quickest » (p. 317). Mais il ajoute le revers : la fréquence de polling « has to be tuned to the system under test, to balance the need for a fast response against the load it imposes » et, « In the worst case, fast polling might slow the system enough to make the tests unreliable » (p. 317) — le remède qui produit la maladie.

### 27.5 Un seul endroit pour les timeouts (p. 318)

Les deux stratégies ont besoin d'un timeout pour détecter l'échec. Le réglage est un compromis : trop court, les tests deviennent instables ; trop long, les échecs coûtent cher. Ce compromis varie selon l'environnement et change à mesure que le système grandit. D'où : « When the timeout duration is defined in one place, it's easy to find and change » (p. 318). Un seul paramètre, trouvable, que l'équipe ajuste.

La justification du découpage est double, et elle vise directement les tests écrits à la main :

> « Scattering ad hoc sleeps and timeouts throughout the tests makes them difficult to understand, because it leaves too much implementation detail in the tests themselves. » (p. 318)

Et : « Synchronization and assertion is just the sort of behavior that's suitable for factoring out into subordinate objects [...] It's also just the sort of tricky code that we want to get right once and not have to change again » (p. 318). C'est le même geste que le transactor au chapitre 25 et le stress tester au chapitre 26 : extraire un objet subordonné, une fois, bien.

### 27.6 Écouter : NotificationTrace (p. 318-320)

Une assertion par événement bloque sur un moniteur jusqu'à notification ou timeout ; au réveil, elle vérifie si l'événement attendu est arrivé, sinon elle se rebloque. Si le timeout tombe, elle échoue.

`NotificationTrace<T>` stocke les notifications dans une liste `trace`, protégée par un verrou `traceLock`. Deux méthodes seulement comptent : `append(T)`, appelée depuis un thread de travail, ajoute la notification puis `notifyAll()` sur le verrou ; `containsNotification(Matcher<? super T>)`, appelée depuis le thread de test, cherche dans les notifications déjà reçues, et si aucune ne correspond, attend puis revérifie jusqu'au timeout — lequel produit une `AssertionError` dont la description inclut le matcher et **toutes les notifications reçues**.

Deux détails portent l'essentiel de la conception. D'abord, la liste est conservée et pas seulement consommée, pour deux raisons explicites (note 1, p. 319) : permettre d'autres requêtes sur l'historique, et pouvoir inclure les messages reçus dans le message d'échec — la même préoccupation de diagnostic que dans tout le livre. Ensuite, la classe évite une course précise : « it does avoid a possible race condition where a background thread delivers a notification before the test thread has started waiting » (p. 320) ; l'historique est consulté *avant* d'attendre, donc un événement déjà arrivé n'est pas perdu.

`NotificationStream` est la sous-classe imbriquée qui matérialise le curseur : un index `next`, une méthode `hasMatched()` qui avance tant que l'index est dans la liste et s'arrête au premier élément qui satisfait le matcher. La liste peut grandir entre deux appels ; la recherche reprend là où elle s'était arrêtée. Le livre signale l'alternative — ne chercher que dans les messages reçus depuis l'appel précédent — et tranche par le contexte : « What is appropriate depends on the context of the test » (p. 320).

L'usage se lit : `trace.containsNotification(startsWith("WANTED"))` attend une notification commençant par `WANTED`.

### 27.7 Échantillonner : Poller, Probe, Timeout (p. 320-322)

Le polling est décomposé en deux responsabilités, et c'est ce qui rend le dispositif réutilisable : « There are two aspects to the process of sampling: polling the system and failure reporting, and probing the system for a given state. Separating the two helps us think clearly about the behavior, and different tests can reuse the polling with different probes » (p. 320).

L'interface `Probe` a trois méthodes : `sample()` prend un instantané de l'état qui intéresse le test ; `isSatisfied()` dit si cet instantané satisfait le critère ; `describeFailureTo(Description)` produit le message d'échec. Une tolérance de conception est explicitement autorisée : `isSatisfied()` peut être appelé **avant** `sample()` — ce qui simplifie la boucle du poller.

`Poller` détient un timeout et un délai de polling. Sa boucle est d'une simplicité instructive : tant que `!probe.isSatisfied()`, si le timeout est dépassé, lever une `AssertionError` décrite par la sonde ; sinon dormir `pollDelayMillis` et appeler `sample()`. Autrement dit, **la synchronisation avec le système est déléguée à la sonde** ; le livre note qu'une version plus sophistiquée pourrait la remonter dans le poller pour la partager entre sondes.

L'usage est enveloppé dans une assertion expressive : `assertEventually(fileLength("data.txt", is(greaterThan(2000))))`, avec `assertEventually(Probe)` construisant un `new Poller(1000L, 100L)`. La sonde `fileLength` mémorise la dernière longueur observée et la restitue dans le message d'échec — « length was ... » — ce qui est exactement le bénéfice annoncé : garder l'échantillon permet de dire *ce qu'on a vu* quand le critère n'était pas satisfait.

`Timeout` est la classe partagée par les deux dispositifs : elle fige une `endTime` à la construction, expose `hasTimedOut()` et `waitOn(lock)`, qui n'attend que le temps restant s'il est positif. C'est le genre de code « à écrire une fois » dont parlait la section 27.5.

### 27.8 Rééquiper le test, puis les tests qui s'emballent (p. 322-323)

Le test achat/vente est réécrit : `holdingOfStock(...)` ne renvoie plus une valeur à comparer mais une `Probe`, et l'assertion devient `assertEventually(holdingOfStock("A", tradeDate, equalTo(0)))`. La structure du test ne change pas ; c'est le point d'observation qui devient *attentiste*. Ce qui est instructif, c'est que cette réécriture ne suffit pas.

Le défaut est nommé *runaway* : l'assertion attend que la position devienne nulle, or elle **l'est déjà** au départ. Le test peut donc passer avant que le système ait commencé à traiter quoi que ce soit.

> « The worst aspect of runaway tests is that they give false positive results, so broken code looks like it's working. » (p. 323)

Trois aggravations sont énumérées : on ne relit pas les tests qui passent — « We don't often review tests that pass » ; le défaut peut rester invisible longtemps ; et le code a pu fonctionner à l'écriture, parce que la synchronisation tombait bien pendant le développement, puis casser sans que rien ne le signale.

C'est le symétrique exact du « passing, but testing nothing at all » de l'introduction, et cela devrait suffire à disqualifier toute assertion asynchrone qui n'attend pas un **changement**.

### 27.9 Retour au même état : exiger l'état intermédiaire (p. 323)

La règle est directement dérivée :

> « Be careful when an asynchronous test asserts that the system returns to a previous state. Unless it also asserts that the system enters an intermediate state before asserting the initial state, the test will run ahead of the system. » (p. 323)

La correction consiste à attendre l'effet du **premier** événement avant d'envoyer le second : après l'achat, attendre une position de 10 ; puis envoyer la vente, attendre 0. Le même patron est déjà utilisé dans les tests d'acceptation de l'interface d'Auction Sniper : `reportPrice(...)`, puis vérifier que le sniper est déclaré gagnant, puis `announceClosed()`, puis vérifier qu'il a gagné. On veut s'assurer que le sniper a répondu à chaque message avant de passer au suivant.

Le patron généralisable : **une phase = un stimulus + une attente d'un effet observable nouveau**. Il revient en 27.10 sous une forme plus explicite.

### 27.10 Mises à jour perdues : la différence de fond entre les deux stratégies (p. 323-325)

C'est la section qui justifie le plus clairement le choix « écouter » quand c'est possible.

« A significant difference between tests that sample and those that listen for events is that polling can miss state changes that are later overwritten » (p. 323, figure 27.1). Si le système passe par A puis par B, et que le poller échantillonne après B, A n'a jamais existé pour le test. Un test qui **enregistre** les notifications, au contraire, peut relire son historique et retrouver un événement significatif (figure 27.2). La conséquence pratique est que l'échantillonnage impose une discipline de phases : envoyer un stimulus ; attendre que le changement devienne visible, ou expirer ; seulement alors, déclencher l'interaction suivante.

« To be reliable, a sampling test must make sure that its system is stable before triggering any further interactions » (p. 324). Et la limite est assumée : « All the test can do between "stimulate" and "sample" is wait » (p. 325). On ne peut pas rendre l'échantillonnage plus précis par la seule ingéniosité du test ; on peut seulement éviter de confondre les étapes et de déclencher un changement alors que le précédent n'est pas encore visible.

### 27.11 Tester qu'une action n'a pas d'effet (p. 325-326)

Un test asynchrone cherche un changement ; tester l'absence de changement demande une construction. Un test synchrone n'a pas ce problème : il contrôle l'exécution, donc après l'appel il peut interroger l'état ou vérifier qu'aucun appel inattendu n'a été fait aux voisins.

En asynchrone, « If an asynchronous test waits for something not to happen, it cannot even be sure that the system has started before it checks the result » (p. 325). L'exemple : vérifier qu'une transaction d'une autre région n'est pas comptée. Un `assertEventually(holdingOfStock(... equalTo(0)))` ne distingue pas « correctement ignorée » de « pas encore reçue ».

Le contournement évident — attendre un délai fixe puis vérifier que rien n'est arrivé — est écarté parce qu'il ralentit les tests qui réussissent, donc viole « succeed fast ». La solution retenue :

> « The test should trigger a behavior that is detectable and use that to detect that the system has stabilized. The skill here is in picking a behavior that will not interfere with the test's assertions and that will complete after the tested behavior. » (p. 325)

Concrètement : envoyer la transaction hors région (10), puis une transaction dans la région (66), et attendre que la position vaille 66. La valeur 66 prouve à la fois que le système a traité la seconde et qu'il n'a pas compté la première — l'absence d'effet est **encodée dans un total**, pas observée directement.

Le prix est explicite : le test suppose que les événements sont traités **en séquence**, sinon le second peut dépasser le premier et produire un faux positif. « That's why such tests are not completely "black box" but have to make assumptions about the structure of the system » (p. 325). Ces hypothèses rendent les tests fragiles : ils se tromperaient si le système changeait. Deux réponses proposées : ajouter un test qui confirme l'hypothèse — par exemple un stress test sur l'ordre de traitement, qui alerterait l'équipe si les circonstances changent — ou, plus économiquement, s'appuyer sur des tests existants et **regrouper** les tests concernés dans le même package.

### 27.12 Distinguer synchronisations et assertions (p. 326)

Le chapitre explicite enfin ce que tout le reste supposait : le mécanisme est **unique**. Attendre une condition observable, avec timeout en cas de non-arrivée, sert à la fois à synchroniser le test avec le système et à affirmer quelque chose sur lui. « The only difference between the two activities is our interpretation of what they mean » (p. 326).

D'où un risque de maintenance très concret : un lecteur tardif voit deux attentes qui se ressemblent, en conclut à un doublon, en supprime une — et introduit une course. « As always, we want to make our intentions explicit, but it's especially important here » (p. 326).

Deux conventions sont proposées, au choix : un jeu de noms qui sépare les intentions — `waitUntil(...)` pour synchroniser, `assertEventually(...)` pour affirmer — sur une implémentation commune ; ou bien réserver le mot `assert` aux tests synchrones et employer une autre convention en asynchrone, comme dans l'exemple Auction Sniper (`hasShownSniperIsWinning()`). Le critère n'est pas esthétique : c'est ce qui empêche la suppression accidentelle d'une synchronisation.

### 27.13 Externaliser les sources d'événements (p. 326-327)

Dernière section, et peut-être la plus architecturale. Certains systèmes se déclenchent eux-mêmes, le plus souvent par minuterie : actions répétées fréquentes (regrouper des courriels à transférer) ou actions différées de jours ou de semaines (confirmer une date de livraison).

Le problème est double. « Hidden timers are very difficult to work with because they make it hard to tell when the system is in a stable state for a test to make its assertions » (p. 326). Et attendre une action répétée est trop lent pour « succeed fast », sans parler d'une action planifiée un mois plus tard. S'y ajoute l'interférence : un test peut casser parce qu'une activité planifiée s'est déclenchée au mauvais moment. La sentence est sans appel : « Trying to test a system by coinciding timers is just too brittle » (p. 326).

La solution est unique et radicale : « The only solution is to make the system deterministic by decoupling it from its own scheduling » (p. 326). On extrait la génération d'événements dans un service partagé, piloté de l'extérieur. Deux implémentations sont citées : un ordonnanceur exposé comme service web, où les composants s'enregistrent par requête HTTP et reçoivent des *postbacks* ; ou un ordonnanceur qui publie sur un topic de bus de messages que les composants écoutent.

Le bénéfice pour les tests est direct : le test se fait passer pour l'ordonnanceur et fait avancer le système pas à pas, de façon déterministe. Le livre en tire une thèse plus large :

> « This is a nice example of a testing requirement leading to a better design. » (p. 327)

L'argument de conception : l'abstraction de l'ordonnancement empêche qu'il existe plusieurs implémentations cachées dans le système ; ce type d'infrastructure d'événements sert ensuite au monitoring et à l'administration. Le compromis est énoncé sans fard : « We've prioritized test speed and reliability over fidelity » (p. 327). Les tests ne couvrent plus le système entier. La compensation est double : garder l'API de l'ordonnanceur aussi simple que possible et la tester rigoureusement — présenté comme un avantage supplémentaire — et écrire quelques tests lents, dans un build séparé, qui exercent le système complet avec le vrai ordonnanceur.

---

## Le fil rouge des trois chapitres

Quand un test devient peu fiable, ce n'est presque jamais le test qu'il faut rendre plus tolérant : c'est une dépendance implicite qu'il faut rendre explicite et injectable — la transaction au chapitre 25, le thread au chapitre 26, l'horloge et le temps au chapitre 27. Les sept gestes qui reviennent (nettoyer avant, expliciter la frontière, réduire l'espace des causes, injecter la politique, séparer puis stresser, attendre un changement, rendre le temps explicite) sont sept applications de cette règle unique.

---

## Ce que le livre affirme sans le prouver

**Les seuils de fiabilité.** La procédure de stress test demande de régler threads et itérations « until we can trust the test to reveal the error » (p. 308), puis de viser une fiabilité « enough » qui est « an engineering decision for the team » (p. 313). Aucune métrique n'est donnée : ni taux de détection, ni nombre d'exécutions, ni budget de temps. Les valeurs concrètes — 25 000 incréments, 4 sites, 8 recherches, `timeout=500` — sont présentées comme réglées, jamais comme justifiées. La note 2 de la page 308 reconnaît elle-même que ces paramètres peuvent différer entre développement et build, et que cela « needs addressing ».

**L'équivalence des transactions.** « It should make no difference whether a transaction is controlled by a block wrapped around our code by the framework, or by a transactor in our tests » (p. 294). C'est un postulat, explicitement adossé à l'espoir que les tests bout-en-bout rattraperont une divergence. Aucun test ne compare les deux modes.

**La complétude du nettoyage.** `DatabaseCleaner` repose sur un tableau `ENTITY_TYPES` maintenu à la main (p. 291). Le livre affirme que l'ordre doit être « kept up-to-date as the database schema evolves » sans proposer de mécanisme qui détecte un type oublié. Une entité ajoutée et non listée contaminera silencieusement les tests suivants.

**Le chemin d'exception du transactor.** Le listing de la page 293 intercepte `PersistenceException` pour la relancer **avant** le `catch` qui annule. Le livre ne commente pas cette asymétrie et ne dit pas si l'annulation est garantie par le fournisseur. C'est une affirmation implicite sur le comportement de JPA, non vérifiée dans le texte.

**L'homogénéité de la collection de paiements.** Le scénario annonce deux méthodes de paiement — carte de crédit et PayMate — mais la requête navigue `d.expiryDate` sur les éléments de `c.paymentMethods` (p. 296), propriété qui n'a de sens que pour la carte. Le texte ne montre pas le mapping qui rend cette requête légale. `[contenu manquant]` sur ce point.

**La valeur du round-trip.** Le test compare les champs persistants par réflexion. Le livre affirme qu'il vérifie « that the mappings are configured correctly for each class » (p. 297). Il ne démontre pas qu'une égalité champ à champ couvre ce qui compte : identité, relations, collections, chargement paresseux, proxys. Un mapping peut être fonctionnellement faux et réflexivement identique.

**La supériorité de l'écoute.** « Listening for events is the quickest » (p. 317) est affirmé sans mesure, et le livre concède aussitôt que beaucoup de systèmes n'émettent aucun événement — ce qui rend le conseil inapplicable là où il serait le plus utile.

**Le coût des tests de base.** La stratification en trois étages (p. 300) est présentée comme la réponse à la lenteur, sans aucun chiffre sur le temps réel des tests d'intégration ni sur le nombre qu'il est raisonnable d'en avoir.

**La fidélité de l'ordonnanceur externalisé.** Le compromis est nommé — « We've prioritized test speed and reliability over fidelity » (p. 327) — et la compensation proposée (API simple, tests rigoureux, quelques tests lents ailleurs) n'est ni quantifiée ni validée.

**Le diagnostic au débogueur.** L'affirmation que pas-à-pas et traces modifient l'ordonnancement (p. 313) est juste en principe, mais elle sert à justifier un investissement lourd sans qu'aucune comparaison de coût soit faite.

---

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

**Ce qu'un agent peut établir en lisant un code et ses tests.**

- Si l'état persistant est remis dans un état connu **au début** de chaque test, et si l'ordre de nettoyage est centralisé en un seul endroit plutôt que dispersé.
- Si les frontières transactionnelles sont explicites dans les tests, ou si elles sont simulées par un *rollback* systématique qui ne teste jamais le commit.
- S'il existe, par type d'entité persistante, un test de ROUND-TRIP distinct des tests de requête, et si son échec nomme le type fautif.
- Si la politique de concurrence est injectée — un `Executor`, un runner, un pool — ou si elle est enterrée dans les constructeurs et les `new Thread`.
- Si les tests fonctionnels et les tests de synchronisation sont **séparés**, et si les seconds échouent de façon reproductible avant correction.
- Si le thread de test se synchronise sur un état ou un événement, ou s'il dort un temps fixe ; et si les timeouts sont définis à un seul endroit.
- Si une assertion asynchrone attend un **changement** ou seulement une valeur, et si le retour à un état antérieur est précédé d'une assertion sur l'état intermédiaire.
- Si les tests qui prétendent à une absence d'effet déclenchent un stimulus de stabilisation, et quelle hypothèse d'ordre ils supposent.
- Si les sources d'événements internes — minuteries, planificateurs — sont externalisées ou cachées.

**Ce qu'un agent ne peut pas conclure.**

- Qu'un objet est thread-safe. Le livre le dit lui-même : un stress test donne « only a degree of reassurance [...] not a guarantee » (p. 313). Un stress test vert est une absence de preuve d'échec dans un environnement donné, pas une preuve.
- Qu'un stress test donné détectera une course donnée. Le paramétrage est empirique et dépend de l'ordonnanceur, du système, du processeur et de la charge de la machine.
- Qu'un test asynchrone vert a testé quelque chose. Le mode d'échec « runaway » (p. 323) produit exactement l'inverse : un test vert sur du code cassé. Sans avoir vu le test échouer au moins une fois, sa valeur est inconnue.
- Que la couverture de persistance est complète : un mapping faux peut être réflexivement identique, et une entité absente de la liste de nettoyage ou de la liste de round-trip ne se signale pas.
- Que l'équivalence test/production des transactions est acquise : elle est postulée, et le seul recours est un test bout-en-bout qu'on n'a pas nécessairement exécuté.
- Que les timeouts conviennent à un autre environnement. Le livre recommande de les centraliser justement parce que la valeur est locale et datée.
- Que l'externalisation de l'ordonnanceur préserve la fidélité du système testé : le livre assume explicitement le contraire et parie sur des tests lents séparés.

**Règle de lecture pour un rapport.** Un agent qui reprend ces chapitres doit citer le livre pour les **gestes** — nettoyer avant, expliciter les transactions, injecter la politique, faire échouer le stress test, attendre un changement, externaliser le temps — et rester muet sur les **garanties**. Les chapitres 25 à 27 sont un catalogue de techniques de réduction d'incertitude, pas un corpus de preuves ; leur force est dans le diagnostic, et leur faiblesse, que le livre nomme lui-même, est de ne jamais pouvoir promettre davantage qu'une probabilité raisonnable.
