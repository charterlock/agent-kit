# Écouter les tests — chapitres 20-24

Digest de *Growing Object-Oriented Software, Guided by Tests* (Freeman & Pryce), Partie IV « Sustainable Test-Driven Development », p. 227-286.

## Cadre : la partie IV (p. 227)

La partie IV s'ouvre sur une thèse qui commande tout le reste : il faut appliquer aux tests autant de soin qu'au code de production, « although the coding styles may differ » (p. 227). Les qualités visées — expressivité, diagnostic, robustesse au changement — sont présentées comme interdépendantes ; les auteurs avouent d'ailleurs avoir eu du mal à découper la matière en chapitres cohérents, preuve que le découpage est pédagogique et non ontologique.

Le point le plus utile pour un agent est l'avertissement central : une difficulté à tester n'est pas d'abord un problème de test. « often it's a hint that our design ideas are wrong and that we ought to change the production code » (p. 227). Autrement dit, le test est un capteur de conception, pas seulement un filet de sécurité.

## Chapitre 20 — Listening to the Tests

### Introduction (p. 229)

Le chapitre part d'une expérience concrète : quand écrire un test est pénible, c'est généralement que la classe est trop couplée à son environnement ou n'a pas de responsabilité claire. La démarche prescrite est séquentielle : d'abord se demander si c'est une occasion d'améliorer le code, ensuite seulement contourner par un test plus compliqué ou un outil plus sophistiqué. La formule à retenir : « the qualities that make an object easy to test also make our code responsive to change » (p. 229).

Deux catégories de smells de test sont distinguées. La première, celle de Meszaros, concerne le test mal écrit (confus, fragile) : elle n'est pas traitée ici. La seconde — celle du chapitre — est celle où « a test is highlighting that the target code is the problem » (p. 229), variante du « Hard-to-Test Code » de Meszaros. La question opératoire n'est donc pas « comment tester ? » mais « pourquoi est-ce difficile à tester ? ».

### I Need to Mock an Object I Can't Replace (without Magic)

#### Singletons Are Dependencies (p. 229-231)

Exemple canonique : `new Date()` va chercher l'heure via `System.currentTimeMillis()`. Le test qui veut vérifier un délai d'expiration doit soit attendre une nuit, soit intercepter le constructeur par aspects ou manipulation de bytecode. Le smell est nommé : dépendance à un singleton global.

La correction consiste à introduire une abstraction `Clock` passée au constructeur. L'argument des auteurs contre l'objection « ça casse l'encapsulation » est net : « we've seen so many systems that are impossible to test because the developers did not isolate the concept of time » (p. 231). Rendre la dépendance visible est présenté comme un gain, pas une perte — surtout quand le service est déployé dans plusieurs fuseaux.

#### From Procedures to Objects (p. 231-232)

Une fois `Clock` introduit, les auteurs poussent plus loin : le fait que `Receiver` doive appeler `firstDateIsDifferentFrom(now)` révèle que du code de calendrier a atterri dans le mauvais objet. « It's the wrong object; that kind of work should be done in Clock » (p. 231). Le test est réécrit pour attendre `clock.dayHasChangedFrom(date)`.

Puis troisième itération : `Receiver` ne conserve une date que pour détecter un changement de jour ; on délègue tout à un `SameDayChecker` avec `hasExpired()`. Le `Receiver` final ne connaît plus rien aux dates. La leçon méthodologique est que chaque fois que le test devient plus simple, un concept du domaine apparaît : `Clock`, puis `SameDayChecker`. Le test n'a pas seulement validé, il a *extrait* des objets.

#### Implicit Dependencies Are Still Dependencies (p. 232-233)

Une valeur globale ne supprime pas une dépendance, elle la rend inaccessible. Illustration vécue : une bibliothèque .NET qui exigeait ActiveDirectory pour se charger, alors que la fonctionnalité visée n'en avait pas besoin, et que l'installation était impossible sur la machine. Le développeur voulait que « ça marche tout seul » ; résultat, rien ne marchait.

Le principe énoncé : une frontière d'objet doit être visible ; un objet ne traite que des valeurs locales ou explicitement passées, en écho à la « Context Independence » (p. 54). Bénéfice secondaire souligné : rendre le temps testable a forcé à expliciter les besoins du `Receiver` et à clarifier le domaine.

#### Use the Same Techniques to Break Dependencies in Unit Tests as in Production Code (p. 233)

Les frameworks qui manipulent class loaders ou bytecode pour casser des dépendances sans toucher au code cible sont classés « advanced techniques », à coût caché. La critique est sévère : ces outils « waste a valuable source of feedback » (p. 233). Le raisonnement est temporel — le développeur devra de toute façon corriger la structure pour livrer une urgence, mais entre-temps la mauvaise structure aura contaminé les voisins et l'intention d'origine sera perdue. Métaphore retenue : la graisse s'enlève mieux avant qu'elle ne soit incrustée.

### Logging Is a Feature (p. 233-235)

Le cas du logging est annoncé comme « more contentious ». La distinction fondatrice oppose deux lignes qui se ressemblent :

- le *support logging* (error, info) fait partie de l'interface utilisateur du système ; il est lu par le support, les administrateurs, les opérateurs ;
- le *diagnostic logging* (debug, trace) est de l'infrastructure pour programmeurs, et ne devrait pas être activé en production.

Conséquence méthodologique : le premier doit être piloté par des exigences (audit, reprise sur incident) et testé ; le second est de l'échafaudage, probablement pas test-driven, et peut être moins cohérent. « After all, didn't we just agree that these messages are not to be used in production? » (p. 234).

#### Notification Rather Than Logging (p. 234)

Le problème pratique du logging statique est décrit avec précision : il faut lire le système de fichiers ou gérer un appender de test, nettoyer après soi, régler le bon niveau sur le bon logger. Le bruit dans le test signale que le code travaille à deux niveaux à la fois — le domaine et l'infrastructure.

L'exemple montre un `if (logger.isInfoEnabled())` inséré dans une boucle de sélection de filtres : le vocabulaire et le style changent brutalement entre la partie fonctionnelle et la partie rapport. Le remplacement proposé est `support.notifyFiltering(tracker, location, filter)`, où `support` peut être un logger, un bus de messages ou des pop-ups — détail non pertinent à ce niveau. Deux gains : le test peut passer un mock local, et l'on teste « objects, rather than formatted contents of a string » (p. 234).

#### But That's Crazy Talk… (p. 235)

Anticipation de l'objection « sur-design ». La réponse énumère quatre bénéfices : écrire en termes d'intention (aider le support) plutôt que d'implémentation (logger) ; centraliser le reporting en peu d'endroits pour la cohérence et la réutilisation ; structurer le reporting selon le domaine et non selon les packages Java ; et, en écrivant un test par rapport, éviter le syndrome « I don't know what to do with this exception, so I'll log it and carry on » (p. 235), source de gonflement des logs et de pannes.

L'objection « je ne peux pas passer un logger, j'en ai partout » est requalifiée en smell : le design n'est pas assez clarifié, une partie du support logging est en réalité du diagnostic, ou il reste trop de duplication et les « choke points » n'ont pas été trouvés. Le chapitre refuse de trancher sur le sort du diagnostic logging (échafaudage à démonter ou infrastructure à maintenir) : il affirme que la distinction elle-même donne la liberté de choisir. Anecdote finale : un système dont les logs devaient être effacés au bout d'une semaine pour tenir sur disque, si bien que les logs utiles avaient disparu au moment du diagnostic — « If they'd logged nothing at all, the system would have run faster with no loss of useful information » (p. 235).

### Mocking Concrete Classes (p. 235-237)

Technique : hériter de la classe à mocker et redéfinir les méthodes appelées, à la main ou via un framework. Verdict : « a technique that should be used only when you really have no other options » (p. 235-236).

L'exemple manuel (un `MusicCentre` qui doit démarrer un `CdPlayer` à l'heure demandée, avec un `MutableTime` capturé par une sous-classe anonyme) fonctionne mais laisse la relation implicite. L'argument central : le mock object sert à faire apparaître une relation entre objets ; en sous-classant, rien dans le code de domaine ne rend cette relation visible. On perd la possibilité de repérer que le service rendu pourrait servir ailleurs.

La démonstration est frappante : `CdPlayer` expose aussi `stop()`, `gotoTrack()`, `spinUpDisk()`, `eject()`, alors que `MusicCentre` n'utilise que le démarrage et l'arrêt. Exiger un `CdPlayer` est donc une sur-spécification ; le besoin réel est un `ScheduledDevice`. Les auteurs rattachent cela à l'Interface Segregation Principle de Robert Martin (1996) : « Clients should not be forced to depend upon interfaces that they do not use » (p. 236) — exactement ce que fait le mock de classe concrète.

Second argument, qualifié de « more subtle but powerful » : extraire une interface oblige à *nommer* la relation découverte. « Once something has a name, we can talk about it » (p. 236). Le nommage est présenté comme un outil de pensée, pas une formalité.

#### Break Glass in Case of Emergency (p. 237)

Trois tolérances : legacy que l'on contrôle mais ne peut pas changer d'un coup ; code tiers immuable (renvoi au chapitre 8) ; et le cas où écrire un vernis sur la bibliothèque externe coûte plus qu'il ne rapporte. Les auteurs assument avoir enfreint la règle pour `Logger` au chapitre 19, en s'en excusant. Ils ajoutent une règle dure, valable même en cas d'urgence : ne jamais redéfinir des mécanismes internes d'une classe, seulement des méthodes visibles — sinon le test se verrouille sur les quirks de l'implémentation. Corollaire : exposer une méthode interne pour la redéfinir en test est également interdit. Si la structure manque, c'est que le test demande de découper la classe en fonctionnalités composables.

### Don't Mock Values (p. 237-238)

Règle sèche : « There's no point in writing mocks for values (which should be immutable anyway). Just create an instance and use it » (p. 237). L'exemple mocke deux `Video` pour renvoyer 40 et 23 minutes et vérifier une somme — absurdité signalée par un commentaire dans le code lui-même : `// Don't do this`.

Deux heuristiques pour reconnaître une valeur : elle est immuable (avec la réserve qu'il peut s'agir d'un *adjustment object*, cf. « Object Peer Stereotypes », p. 52) ; et l'on ne trouve pas de nom significatif pour la classe qui implémenterait l'interface — si `Video` était une interface, que serait l'implémentation, sinon `VideoImpl` ? Renvoi à « Impl Classes Are Meaningless » (p. 63). Si la valeur est trop compliquée à instancier, la réponse est le builder du chapitre 22, pas le mock.

### Bloated Constructor (p. 238-240)

Diagnostic d'un constructeur à rallonge : on y est arrivé en ajoutant les dépendances une à une. Ce n'est « not dreadful » — le processus a servi à trier le design — mais il faut nettoyer. La piste principale : chercher une structure implicite, c'est-à-dire des arguments qui forment ensemble un concept.

Cas étudié : `MessageProcessor` reçoit unpacker, auditor, counterpartyFinder, locationFinder, domesticNotifier, importedNotifier. Le simple fait d'imaginer écrire les attentes pour tous ces objets « makes us wilt » (p. 239) — l'effort de test est ici utilisé comme mesure de complexité. Deux extractions successives : `counterpartyFinder` poussé dans l'unpacker (toujours utilisés ensemble, l'un appelle l'autre) ; puis le trio locationFinder + deux notifiers regroupé en `MessageDispatcher`. Le constructeur final tient en trois arguments et le processor expose les trois étapes canoniques : recevoir, traiter, transmettre.

Deux conditions de détection sont explicitées : arguments toujours utilisés ensemble dans la classe, et arguments de même durée de vie. Une fois la coïncidence repérée, « we have the harder task of finding a good name that explains the concept » (p. 239). Signe d'un design sain : le changement s'intègre facilement, il suffit de retrouver les points de création. Les auteurs notent qu'on peut ensuite extraire la création du dispatcher pour réduire le bruit syntaxique.

### Confused Object (p. 240-241)

Autre diagnostic du même symptôme : l'objet est trop gros, il a trop de responsabilités. `Handset` (network, camera, display, dataNetwork, addressBook, storage, tuner…) est comparé au téléphone mobile : on accepte la confusion matérielle faute de poches, « but that doesn't apply to code » (p. 241). Renvoi à Feathers (2004, ch. 20) pour les techniques de découpage.

Le signal côté tests est remarquable : le test suite paraît confus aussi, les tests des différentes fonctionnalités n'ont aucun rapport entre eux, on peut modifier une zone sans toucher les autres. Test opérationnel proposé : si l'on peut découper la classe de test en tranches qui ne partagent rien, il faut probablement découper l'objet de la même façon.

### Too Many Dependencies (p. 241-242)

Troisième diagnostic : tous les arguments ne sont pas des dépendances. Rappel de la typologie des peers (p. 52) : les dépendances sont passées au constructeur ; les *notifications* et les *adjustments* peuvent avoir des défauts et être reconfigurés plus tard.

Exemple `RacingCar` avec huit paramètres. L'indice décisif est syntaxique mais signifiant : « it's the only field that's final » (p. 242) — seul `track` est une vraie dépendance. `listener` est une notification, le reste (pneus, suspension, ailerons, carburant, stratégie) des adjustments modifiables par l'utilisateur avant ou pendant la course. Le constructeur est réduit à `Track`, chaque autre peer recevant une valeur par défaut nommée (`TyreTypes.mediumSlicks()`, `WingTypes.mediumDownforce()`, `fuelLoad = 0.5`), et le listener un null object (`CarListener.NONE`). Note : `final` comme marqueur de dépendance est un indice de langage, pas une règle universelle — le livre ne discute pas les langages sans `final`.

### Too Many Expectations (p. 242-243)

Un test où tout est attente rend tout également important : « we can't tell what's significant and what's just there to get through the test » (p. 243). Le diagnostic se fait en classant les méthodes appelées : seules `thirdParty.proceedWith()` et `thirdParty.adjourn()` ont des effets hors de la classe, et les appeler plus d'une fois serait une erreur ; les autres sont des requêtes, répétables sans conséquence.

D'où la distinction opératoire : les *stubs* simulent un comportement réel pour faire passer le test ; les *expectations* sont des assertions sur la façon dont l'objet interagit avec ses voisins. Réécriture : `allowing(...)` pour les requêtes, `one(...)` pour la commande. Le test devient explicite sur « how we expect the object to change the world around it » (p. 243). Renvoi à « Allowances and Expectations » (p. 277).

#### Write Few Expectations (p. 243)

Règle calibrée par l'expérience d'un collègue, Romilly Cocking, surpris du petit nombre d'attentes habituelles. Le parallèle est explicite avec la règle « pas trop d'assertions » : trop d'attentes signifie soit une unité de test trop grosse, soit un verrouillage excessif des interactions.

#### Special Bonus Prize (p. 244)

Amélioration supplémentaire, présentée avec humour (« Moment of Smugness™ ») : le test révélait une chaîne d'objets traversée pour atteindre le `case`, donc des dépendances non pertinentes. Mieux vaut dire au voisin le plus proche de faire le travail (`organization.adjudicateBetween(...)` ou `thirdParty.startAdjudication(...)`), ce qui donne en plus un code plus équilibré. C'est une application de « Tell, Don't Ask » au niveau de la conception, découverte par le test.

### What the Tests Will Tell Us (If We're Listening) (p. 244-246)

Quatre bénéfices généralisent le chapitre :

- **Garder le savoir local** — les smells du type « magie pour créer un mock » signalent une fuite de connaissance entre composants ; si la connaissance reste interne ou passée, l'implémentation est indépendante de son contexte et l'objet est déplaçable.
- **Si c'est explicite, on peut le nommer** — le refus du mock de classe concrète vise à nommer les *relations* autant que les objets ; « if we have something's true name, we can control it » (p. 244).
- **Plus de noms, plus d'information de domaine** — mettre l'accent sur la communication plutôt que sur l'être produit des types définis en termes de domaine, donc plus de vocabulaire métier dans le code.
- **Passer du comportement plutôt que des données** — appliquer « Tell, Don't Ask » conduit à passer des callbacks (exemple du `SniperCollector`, ch. 17) plutôt qu'à exposer une collection à remplir.

Le chapitre se termine sur un témoignage posté sur la liste jMock : tests illisibles, classes de test de 500 lignes héritant d'une classe abstraite de 500 lignes, refactorings provoquant des changements massifs dans les tests. Commentaire des auteurs : « A unit test shouldn't be 1000 lines long! » (p. 245). Un test doit se concentrer sur quelques classes et ne pas exiger une grande fixture ni beaucoup de préparation. Le diagnostic final est circulaire et assumé : la mauvaise qualité interne du système produit de mauvais tests, et de mauvais tests ralentissent le développement jusqu'au point où l'équipe bricole. D'où l'intérêt d'être attentif tôt, « long before our unit tests approach 1000 lines of code » (p. 246).

## Chapitre 21 — Test Readability

### Introduction (p. 247)

Constat de trajectoire : les équipes qui adoptent TDD gagnent d'abord en productivité, puis le rythme retombe quand les tests deviennent une charge de maintenance. La lisibilité est posée comme condition de durabilité, avec un argument économique simple : chaque fois qu'un développeur s'arrête pour déchiffrer un test, il ne produit pas de fonctionnalité.

La dissymétrie code de test / code de production est énoncée avec précision : le test doit être *concret sur les valeurs* et *abstrait sur le mécanisme* ; la production est l'inverse — abstraite sur les valeurs, concrète sur la manière. Autre dissymétrie : le test est en bout de chaîne de dépendances, donc il n'a pas à s'insérer dans un graphe d'objets ; il doit exprimer l'intention du code cible. Objectif affiché : « a declarative description of what is being tested » (p. 247).

### Could Do Better (p. 248)

Cinq problèmes de lisibilité sont listés, et cette liste sert de sommaire au chapitre :

1. noms de tests qui ne décrivent ni le propos du cas ni sa différence avec les autres ;
2. cas de test uniques qui semblent exercer plusieurs fonctionnalités ;
3. structures de tests différentes d'un test à l'autre, empêchant la lecture en diagonale ;
4. tests envahis par le code de mise en place et de gestion d'exceptions, qui enterre la logique essentielle ;
5. valeurs littérales (« magic numbers ») dont on ne sait pas si elles sont significatives.

Le titre de section vient d'une expression de bulletins scolaires britanniques, signalée en note.

### Test Names Describe Features (p. 248-250)

Trois générations de nommage sont passées en revue. `test1`, `test2`, `test3` : « naive », presque disparu. Nommer d'après la méthode exercée (`isReady`, `choose`, `choose1`) : mieux, mais au mieux une duplication de l'information déjà lisible dans la classe cible, donc une violation de DRY (Hunt 1999). « We don't need to know that TargetObject has a choose() method — we need to know what the object does in different situations » (p. 249).

La bonne pratique est la convention TestDox (attribuée à Chris Stevenson) : chaque nom de test se lit comme une phrase dont la classe cible est le sujet implicite. Les exemples donnés sont des phrases sur `List` : garde l'ordre d'insertion, accepte plusieurs références au même item, lève une exception quand on retire un item absent. La traduction en noms de méthodes donne `holdsItemsInTheOrderTheyWereAdded()`, `canHoldMultipleReferencesToTheSameItem()`, `throwsAnExceptionWhenRemovingAnItemItDoesntHold()`. Les noms peuvent être longs puisqu'ils ne sont appelés que par réflexion.

Le point de la convention est de forcer à penser en termes de *ce que fait* l'objet, pas de *ce qu'il est*, et de fournir un style continu des user stories aux tests unitaires en passant par les tâches et les tests d'acceptation.

Règle de style complémentaire : un nom doit dire le résultat attendu, l'action et la motivation du scénario. `pollsTheServersMonitoringPort()` est jugé insuffisant — pourquoi, et que se passe-t-il ensuite ? Le contre-exemple positif est `notifiesListenersThatServerIsUnavailableWhenCannotConnectToItsMonitoringPort()`.

#### Test Name First or Last? (p. 250)

Deux pratiques coexistent : nom provisoire puis corps du test puis nom définitif ; ou nom d'abord (préférence de Steve) pour clarifier l'intention. Le livre ne tranche pas, seule compte la cohérence finale.

#### Regularly Read Documentation Generated from Tests (p. 250)

Le format TestDox réalise la promesse documentaire du TDD ; des outils (plug-in IntelliJ) déplient le camel case et le lient à la classe testée. La recommandation opérationnelle est de relire régulièrement la documentation générée : elle donne une perspective neuve. Exemple vécu : en générant une capture pour la figure 21.1, Nat s'aperçoit qu'un nom de test est obscur et le renomme en « translates numbers to key strokes in all known layouts ».

### Canonical Test Structure (p. 251-252)

La structure standard est en quatre temps : Setup (contexte), Execute (déclenchement), Verify (effet visible attendu), Teardown (nettoyage). « Arrange, Act, Assert » est cité comme variante qui fusionne certaines étapes. L'argument est cognitif : la forme standard permet de repérer vite attentes et assertions et de les relier au code testé. Et, comme ailleurs dans le livre, l'échec de forme est un signal : si écrire le test au format standard est difficile, « that's often a hint that the code is too complicated or that we haven't quite clarified our ideas » (p. 251).

Variante pour les mocks : certaines assertions (les attentes) sont déclarées avant l'exécution et vérifiées implicitement après ; l'exemple du chapitre 19 (`LoggingXMPPFailureReporterTest`) est annoté Setup / Expect / Execute / Assert / Teardown.

#### Write Tests Backwards (p. 252)

L'ordre d'écriture n'est pas l'ordre de lecture : nom d'abord (pour décider de l'objectif), puis appel au code cible (point d'entrée), puis attentes et assertions (pour savoir quels effets sont attendus), puis setup et teardown (pour définir le contexte). Quelques ajustements pour satisfaire le compilateur sont admis. Puis on lance le test et on le regarde échouer — lien explicite avec « Watch the Test Fail » (p. 42).

#### How Many Assertions in a Test Method? (p. 252)

La règle « une seule assertion par test » est reconnue utile comme *règle d'entraînement* pour débutants, mais jugée non praticable. Règle de remplacement : une fonctionnalité cohérente par test, représentable par une poignée d'assertions. Si le test assert des choses sur des fonctionnalités différentes, le découper. Critère final : « as a reader of this test, can I figure out what's significant? » (p. 252).

### Streamline the Test Code (p. 252)

Principe : tout code doit privilégier le « quoi » sur le « comment », tests compris ; plus il y a de détail d'implémentation dans la méthode de test, moins le lecteur voit ce qui compte. Il faut sortir de la méthode tout ce qui ne contribue pas à la description en termes de domaine — parfois en restructurant, parfois en ignorant le bruit syntaxique.

#### Use Structure to Explain (p. 253)

Le livre assume d'écrire de minuscules méthodes comme `translatorFor()` uniquement pour réduire le bruit Java. L'exemple central est un matcher composé : `assertThat(instruments, hasItem(instrumentWithPrice(greaterThan(81))))`, dont la ligne exprime l'intention tandis qu'un `FeatureMatcher` implémente la vérification. Verdict assumé : « This may create more program text in the end, but we're prioritizing expressiveness over minimizing the source lines » (p. 253). Ce matcher produira plus tard le message de diagnostic cité au chapitre 23.

#### Use Structure to Share (p. 253)

Extraction de méthodes communes pour le setup, le teardown, les assertions, et parfois le déclenchement d'événement ; exemple de `expectSniperToFailWhenItIs()` au chapitre 19. La mise en garde est importante et nuancée : ne pas abstraire au point de ne plus voir ce que fait le test. « We refactor enough to be able to see its flow, but we don't always refactor as hard as we would for production code » (p. 253). C'est une exception explicite au dogme du refactoring uniforme.

#### Accentuate the Positive (p. 253-254)

Règle : on n'attrape une exception dans un test que si l'on veut affirmer quelque chose à son sujet. Le contre-exemple attrape `TemplateFormatException` pour appeler `fail()` avec un message concaténé, ce qui détruit l'information de stack trace. Solution : laisser propager, en ajoutant `throws Exception` à la signature — possible parce que la méthode n'est appelée que par réflexion. Le test final tient en une assertion. Bénéfice annexe : « which tells us just what is supposed to happen and ignores everything else » (p. 254).

#### Delegate to Subordinate Objects (p. 254)

Quand les méthodes ne suffisent plus, il faut des objets auxiliaires : le test rig du chapitre 11 (`ApplicationRunner`, `AuctionSniperDriver`, `FakeAuctionServer`) permet d'écrire en termes d'enchères et de Snipers plutôt qu'en Swing et messaging. Le test data builder (ch. 22) est la variante la plus courante pour les structures de données.

Deux méthodes de fabrication de ces objets sont opposées : écrire d'abord le test rêvé puis remplir les objets de support (approche du ch. 11) ; ou écrire le code directement dans les tests puis extraire les clusters de comportement — origine de WindowLicker, né comme code auxiliaire dans des tests JUnit pour dialoguer avec l'event dispatcher Swing.

### Assertions and Expectations (p. 254-255)

Les assertions et attentes doivent dire précisément ce qui compte. Le défaut fréquent est l'excès de détail, qui rend le test illisible et fragile (renvoi à « Too Many Expectations », p. 242). La règle est de définir au plus étroit : dans l'assertion sur l'instrument, seul le strike price est vérifié ; dans une attente du chapitre 19, seuls l'identifiant et le message comptent, le troisième argument acceptant n'importe quel `RuntimeException`. Clin d'œil aux pré/postconditions apprises en cours.

Mise en garde spécifique sur `assertFalse()` : la combinaison du message et de la négation rend la lecture ambiguë. `assertThat("end date", first.endDate(), not(equalTo(second.endDate())))` est préféré, avec l'avantage de montrer la valeur reçue dans le rapport d'échec.

### Literals and Variables (p. 255-256)

Le test est plus concret que la production, donc plus riche en littéraux. Le problème est sémantique : un littéral ne dit pas s'il est significatif (juste hors de la plage autorisée) ou arbitraire (une valeur à tracer et transmettre). Solution : allouer les littéraux à des variables et constantes dont le nom décrit la fonction. Exemples : `UNUSED_CHAT = null` au chapitre 12, pour dire qu'un argument n'est pas utilisé par le code cible ; conventions d'équipe comme `INVALID_ID = 666`. « We name variables to show the roles these values or objects play in the test » (p. 256). Le chapitre renvoie au chapitre 23 pour les techniques qui font parler la valeur elle-même.

## Chapitre 22 — Constructing Complex Test Data

### Introduction et Object Mother (p. 257-258)

Le problème naît d'une bonne pratique : si l'on est strict sur les constructeurs et les value objects immuables, chaque création en test exige tous les arguments. En production, ces objets sont construits en peu d'endroits, avec des valeurs disponibles (saisie, base, message reçu) ; en test, il faut tout fournir à la main. L'exemple `new Order(new Customer("Sherlock Holmes", new Address("221b Baker Street", "London", new PostCode("NW1", "3RX"))))` noie le test dans de l'information qui ne contribue pas au comportement testé.

Double conséquence : lisibilité dégradée, et fragilité — un changement de constructeur casse de nombreux tests.

Le patron *object mother* (Schuh 2001) répond par une classe de méthodes fabriques : `ExampleOrders.newDeerstalkerAndCapeOrder()`. Bénéfices : lisibilité par nommage, réutilisation pour la maintenance. Limite structurelle : toute variation exige une nouvelle fabrique (`newDeerstalkerAndCapeAndSwordstickOrder()`, `newDeerstalkerAndBootsOrder()`), et la classe finit soit dupliquée, soit éclatée en une infinité de méthodes fines. Le livre ne condamne pas le patron, il en montre le point de rupture : la variation.

### Test Data Builders (p. 258-259)

Un builder de données de test a un champ par paramètre de constructeur, initialisé à une valeur sûre ; des méthodes publiques chaînables pour écraser ces valeurs ; et, par convention, un `build()` appelé en dernier. Raffinement optionnel : une fabrique statique pour le builder lui-même, afin de rendre le test plus clair (`anOrder()`). L'exemple `OrderBuilder` inclut un `CustomerBuilder().build()` comme défaut, une liste de lignes vide et une remise à zéro. Note de bas de page : le patron est essentiellement une cascade Smalltalk.

Trois propriétés revendiquées, plus une :

1. il enveloppe le bruit syntaxique de la création d'objets ;
2. le cas par défaut est simple (`new OrderBuilder().build()`), le cas spécial à peine plus compliqué ;
3. il protège le test contre les changements de structure — ajouter un argument au constructeur ne demande de changer que le builder et les tests qui ont motivé l'argument ;
4. il rend les erreurs visibles, parce que chaque méthode nomme l'intention de son paramètre.

Le quatrième point est illustré par un bug de lecture : `TestAddresses.newAddress("221b Baker Street", "London", "NW1 6XE")` ne dit pas que « London » est passé en deuxième ligne d'adresse plutôt qu'en ville ; la version builder, avec `withStreet` / `withStreet2` / `withPostCode`, rend l'erreur évidente.

### Creating Similar Objects (p. 259-260)

Pour plusieurs objets proches, créer un builder par objet produit de la duplication et masque la différence (deux orders identiques sauf la remise). Meilleure approche : initialiser un builder avec l'état commun, puis, pour chaque objet, ne définir que ce qui diffère et appeler `build()`. « We can name the builder after the features that are common, and the domain objects after their differences » (p. 260).

Limite importante : cela ne fonctionne bien que si les objets diffèrent par les *mêmes* champs. Si les champs diffèrent, chaque `build()` hérite des modifications précédentes — l'exemple montre un `orderWithGiftVoucher` qui porte silencieusement la remise de 10% appliquée avant. Trois remèdes : constructeur de copie du builder (`new OrderBuilder(hatAndCape)`), méthode `but()` renvoyant une copie, ou — le plus sûr pour les setups complexes — des méthodes `with` fonctionnelles qui renvoient une nouvelle copie au lieu de muter. Ce dernier choix transforme le builder en valeur immuable, au prix d'allocations.

### Combining Builders (p. 261)

Quand un builder en utilise d'autres, passer les *builders* plutôt que les objets construits supprime des `build()` imbriqués et met en avant ce qui est construit plutôt que la mécanique de construction. Le résultat est plus lisible, avec une nuance de syntaxe dans le listing (parenthèses) qu'il ne faut pas surinterpréter.

### Emphasizing the Domain Model with Factory Methods (p. 261-262)

Des fabriques (`anOrder()`, `aCustomer()`, `anAddress()`) compriment encore l'expression jusqu'à une phrase : `anOrder().fromCustomer(aCustomer().withAddress(anAddress().withNoPostcode())).build()`.

La compression rend visible une duplication : le nom du type apparaît à la fois dans le nom de la méthode `with` et dans celui du builder. D'où l'usage de la surcharge — un unique `with(...)` laissant le système de types choisir le champ. Cela ne marche que s'il existe un seul argument de chaque type ; avec des `String`, il faut des noms explicites. Le livre retourne cette contrainte en argument : « This should encourage us to introduce domain types » (p. 262), renvoi à « Domain Types Are Better Than Strings » (p. 213). Un `PostCode` permet `with(postCode("NW1", "3RX"))` là où le reste demande `withStreet` / `withCity`.

### Removing Duplication at the Point of Use (p. 262-264)

#### First, Remove Duplication (p. 262-263)

Contexte : un système de traitement asynchrone de commandes, avec `requestSender`, `progressMonitor`, `gui`. Le test initial répète création, envoi et attente pour deux commandes. Le premier réflexe — une méthode `submitOrderFor(String... products)` — fonctionne pour un cas mais ne passe pas l'échelle : les variantes (remise, bon cadeau, annulation, amendement) produisent une famille de surcharges (`submitOrderFor(String product, int count, String otherProduct, int otherCount)`…). C'est exactement la limite de l'object mother, retrouvée au niveau de la méthode auxiliaire.

La correction consiste à passer le *builder* à travers la méthode auxiliaire, pas ses arguments : `sendAndProcess(anOrder().withLine("Deerstalker Hat", 1))`. La méthode ajoute les détails de support (`withDefaultCustomersReference(nextCustomerReference())`), construit, envoie et attend. Le nom `withDefault...` marque explicitement que le test peut écraser la valeur.

#### Then, Raise the Game (p. 264)

Le test reste un script. Renommer `sendAndProcess` en `havingReceived` et `checkDisplayedTotalSalesFor` en `displaysTotalSalesFor` déplace l'accent du mécanisme vers le comportement attendu. Le second test montré (`takesAmendmentsIntoAccountWhenCalculatingTotalSales`) introduit `anOrderAmendment()` et un client partagé, ce qui montre que le dispositif tient quand le scénario se complexifie.

Le bilan est une trajectoire : d'un test procédural, on extrait du comportement dans des builders, et l'on aboutit à une description déclarative de la fonctionnalité, « the sort of language we could use when discussing the feature with someone else, even someone non-technical » (p. 264).

### Communication First (p. 264-265)

Les builders sont rattachés à une obsession plus large : le langage du code, avec le principe que le code est fait pour être lu. Combinés aux fabriques et au test scaffolding, ils produisent des tests lettrés et déclaratifs qui décrivent l'intention, pas une séquence d'étapes.

Conséquence revendiquée : ces tests peuvent servir à communiquer avec des parties prenantes non techniques, « if they're willing to ignore the obscure punctuation » (p. 265). FIT (Mugridge 2005) est cité comme outil dédié à cette collaboration ; l'équipe LiFT est citée comme preuve qu'on peut obtenir l'essentiel en restant dans l'outillage de développement — et, de toute façon, écrire de meilleurs tests pour soi.

## Chapitre 23 — Test Diagnostics

### Design to Fail (p. 267)

Renversement fondateur : « The point of a test is not to pass but to fail » (p. 267). Un test qui échoue a réussi son travail. Même un échec inattendu, dans une zone sans rapport, est valuable : il révèle des relations implicites non repérées.

Le cas à éviter absolument est le test qu'on ne sait pas diagnostiquer. Devoir ouvrir le debugger pour trouver le point de désaccord signale au minimum que le test n'exprime pas assez clairement les exigences ; au pire, on entre en « debug hell » avec des délais à tenir et aucune idée du temps de correction — moment où la tentation de supprimer le test devient forte, avec perte du filet de sécurité.

Encadré « Stay Close to Home » : synchroniser fréquemment avec le dépôt, jusqu'à toutes les quelques minutes, pour que revenir en arrière coûte peu ; et ne pas hésiter à jeter du code pour repartir tête reposée. Le lien avec le chapitre 21 est explicite : là la lisibilité statique, ici l'information au moment de l'exécution.

### Small, Focused, Well-Named Tests (p. 268)

Le meilleur diagnostic est structurel : garder chaque test petit, focalisé, et bien nommé (ch. 21). Si le test est petit, son nom dit l'essentiel de ce qui a échoué. Aucun outil ne remplace cette discipline.

### Explanatory Assertion Messages (p. 268)

JUnit offre une surcharge dont le premier paramètre est un message d'échec ; les auteurs constatent qu'elle est sous-utilisée. Sans message, l'échec affiche `ComparisonFailure: expected:<[16301]> but was:<[16103]>`, qui décrit le symptôme (le solde vaut 16103) et non la cause (le calcul du solde est faux). Avec un message, on lit `outstanding balance expected:<[16301]> but was:<[16103]>`. Point de doctrine : le message doit nommer *ce qui est asserté*, pas répéter la valeur.

### Highlight Detail with Matchers (p. 268)

`assertThat()` avec les matchers Hamcrest ajoute un niveau de détail : l'API Matcher sait décrire la valeur qui a échoué. L'exemple du strike price produit `Expected: a collection containing instrument at price a value greater than <81>` puis `but: price was <50>, price was <72>, price was <31>` — on voit quelles valeurs sont en cause, pas seulement qu'il manque un élément. Le mécanisme repose sur le `FeatureMatcher` dont le test avait été extrait au chapitre 21 : les deux chapitres se tiennent.

### Self-Describing Value (p. 269)

Alternative au message : mettre le détail dans la valeur elle-même. L'idée est mise « in the same spirit as the idea that comments are a hint that the code needs to be improved » : si l'on doit expliquer l'assertion, c'est que l'échec pourrait être rendu plus évident.

Exemple : donner au compte client la valeur `"a customer account id"` produit `expected:<[a customer account id]> but was:<[id not set]>` ; plus besoin de message, la valeur dit son rôle et l'échec dit ce qui manque.

Pour les types référence, le livre va plus loin avec des dates : `new Date(1000)` et `new Date(2000)` produisent un échec en heure GMT illisible et sans indication d'origine. Une fabrique `namedDate(1000, "startDate")` retournant une sous-classe anonyme de `Date` dont `toString()` renvoie le nom donne `Expected: <startDate> got: <endDate>` — l'échec dit qu'on a assigné le mauvais champ. La note de bas de page relie cela à « Domain Types Are Better Than Strings » (p. 213) : les types de domaine donnent un endroit où accrocher ce comportement.

### Obviously Canned Value (p. 270)

Quand une valeur ne peut pas s'auto-décrire (un `char`, un `int`), on utilise des valeurs invraisemblables, impossibles à confondre avec une valeur de production : un négatif (si le code le supporte), `Integer.MAX_VALUE` (si hors plage), ou une date de 1970 pour un système qui ne remonte pas jusque-là. Les conventions d'équipe renforcent l'effet : `INVALID_ID` sur trois chiffres là où les identifiants réels en comptent cinq ou plus est immédiatement repérable.

### Tracer Object (p. 270-271)

Besoin : vérifier qu'un objet est bien transporté par le code testé et routé au bon collaborateur. Le *tracer object* est un cas particulier d'Obviously Canned Value : un objet factice sans comportement propre, dont la seule fonction est de décrire son rôle en cas d'échec.

L'exemple utilise des mocks nommés : `context.mock(LineItem.class, "item1")`, `"item2"`. Le rapport d'échec devient lisible : `expected once, already invoked 1 time: billing.add(<item1>)`, puis `! expected once, never invoked: billing.add(<item2>)`, avec l'historique `what happened before this`. Le livre note que jMock accepte un nom à la création du mock et l'*impose* quand plusieurs mocks ont le même type.

Le tracer object est aussi présenté comme outil de conception : une interface vide peut marquer et nommer un concept du domaine et montrer son rôle dans une collaboration ; on la remplit ensuite de méthodes à mesure que le code grandit.

### Explicitly Assert That Expectations Were Satisfied (p. 271)

Un test mêlant attentes et assertions peut produire un échec trompeur : les attentes sont vérifiées après le corps du test, donc une assertion peut échouer avant, masquant la collaboration manquante qui est la cause réelle. Dans quelques cas, il faut appeler `context.assertIsSatisfied()` avant les assertions pour obtenir le bon rapport.

Le lien avec la discipline générale est explicite : c'est une raison de « Watch the Test Fail » (p. 42). Si l'on attend un échec d'attente non satisfaite et que c'est une postcondition qui échoue, on découvre qu'il faut l'appel explicite.

### Diagnostics Are a First-Class Feature (p. 271-272)

Le cycle TDD passe de trois à quatre temps : *fail, report, pass, refactor*. L'étape « report » — vérifier que l'échec est compréhensible — est présentée comme la preuve qu'on a compris la fonctionnalité, et comme un cadeau à celui qui la modifiera dans un mois. La figure 23.1 (p. 272) place l'amélioration du diagnostic à l'intérieur du cycle, au même titre que la propreté du code.

## Chapitre 24 — Test Flexibility

### Introduction (p. 273-274)

Cadre : à mesure que le système grandit, la maintenance des tests devient une charge si les tests sont mal écrits. La lisibilité et le diagnostic réduisent ce coût ; il reste à garantir qu'un test n'échoue que quand *son* code est cassé, sinon on obtient des tests fragiles qui freinent le développement et inhibent le refactoring.

Trois causes de fragilité sont nommées :

- couplage trop fort à des parties ou comportements sans rapport avec ce qui est testé ;
- sur-spécification du comportement attendu ;
- duplication quand plusieurs tests exercent le même comportement de production.

Point crucial : la fragilité n'est pas qu'une propriété de l'écriture des tests, elle est aussi une propriété du design. Un objet aux nombreuses dépendances, ou aux dépendances cachées, verra ses tests casser quand des parties distantes changent. « We can use test brittleness as a valuable source of feedback about design quality » (p. 273).

Relation vertueuse posée entre lisibilité et résilience : un test focalisé, avec un setup propre et peu de duplication, est plus facile à nommer et plus évident quant à son but. Le chapitre entier se résume ensuite en une règle.

### Specify Precisely What Should Happen and No More (p. 274)

La règle unique : JUnit, Hamcrest et jMock permettent de spécifier exactement ce qu'on veut du code cible. Plus on est précis, plus le code peut varier dans les dimensions non concernées sans casser faussement un test. Bénéfice secondaire : la précision rend le test plus clair sur ce qui est important et ce qui ne l'est pas.

### Test for Information, Not Representation (p. 274-275)

Un test doit parfois fournir une valeur pour déclencher le comportement (paramètre, ou retour d'une requête stubbée). S'il est structuré selon la *représentation* de cette valeur par d'autres parties du système, il dépend de ces parties et cassera à leur changement.

Cas d'école : `CustomerBase.findCustomerWithEmailAddress` retourne `null` si aucun client. Le test stubbe `will(returnValue(null))`. Deux problèmes : le test n'est pas auto-explicatif (que signifie `null` ici ?), et la maintenance est coûteuse. Plus tard, une `NullPointerException` en production fait changer l'API pour un type `Maybe<Customer>`. Le compilateur ne peut pas avertir, car `null` est aussi une valeur valide de `Maybe<Customer>` : il faut regarder tous les tests échouer et les corriger un par un.

Avec une constante bien nommée, `NO_CUSTOMER_FOUND`, une seule ligne change (`null` → `Maybe.nothing()`) et les tests restent intacts. Règle : « Tests should be written in terms of the information passed between objects, not of how that information is represented » (p. 275). Corollaire : les valeurs significatives sont définies en un seul endroit (`UNUSED_CHAT` au ch. 12 est l'autre exemple). Pour les structures complexes, les builders du chapitre 22 jouent le même rôle d'écran.

### Precise Assertions (p. 275-276)

Les assertions doivent se concentrer sur ce qui est pertinent pour le scénario : ne pas asserter des valeurs que les entrées du test ne déterminent pas, ni ré-assertir un comportement couvert ailleurs. Bénéfices attendus : un test par aspect unique du comportement, robustesse accrue, moins de duplication.

L'égalité simple ne passe pas l'échelle quand le résultat se complexifie : comparer tout le résultat à chaque scénario est trompeur et crée une dépendance implicite au comportement global de l'objet testé. Deux sources de complexité sont distinguées.

**Les value types structurés** : on peut asserter directement un attribut — `assertEquals("strike price", 92, instrument.getStrikePrice())` sans comparer l'instrument entier. Les matchers affinent encore : `assertThat(instrument.getTransactionId(), largerThan(PREVIOUS_TRANSACTION_ID))` dit que seul le fait d'être plus grand compte, pas la valeur exacte, et produit un bon message d'échec.

**Les chaînes de texte**, complexité implicite et très fréquente. Parfois on connaît le texte exact (le `FakeAuctionServer` du ch. 8 cherche des messages précis) ; souvent on veut seulement vérifier la présence de certaines valeurs. L'exemple est la génération d'un message d'échec : on ne veut pas verrouiller le formatage courant (espaces, timestamps), donc on compose des `containsString` sur les informations critiques. Si le formatage importe, un autre test le couvre.

Observation de conception, importante : l'effort pour écrire des assertions précises sur du texte suggère souvent qu'il manque un objet intermédiaire — ici un `InstrumentFailure`, valeur structurée portant les champs pertinents, convertie en chaîne au dernier moment, la conversion étant testée isolément.

### Precise Expectations (p. 277)

Le même principe s'étend aux attentes : chaque test de mock ne spécifie que les détails pertinents des interactions entre l'objet testé et ses voisins. L'ensemble des tests unitaires d'un objet décrit son protocole de communication avec le reste du système. jMock est présenté comme conçu pour cela ; l'API demande parfois plus de code que les alternatives, mais « the extra rigor keeps the tests clear » (p. 277).

#### Precise Parameter Matching (p. 277)

Autant de précision sur les arguments que sur la valeur de retour. Deux cas : accepter n'importe quel `RuntimeException` quand la classe exacte n'importe pas ; ou un matcher dédié, `sniperForItem(itemId)`, qui ne vérifie que l'identifiant d'un `AuctionSniper` et ignore le prix courant ou le dernier prix — précisément pour ne pas rendre le test fragile. Le même traitement s'applique aux entrées de type chaîne : une attente d'audit composée de `containsString` sur les fragments significatifs.

#### Allowances and Expectations (p. 277-278)

jMock exige que toutes les attentes soient satisfaites ; les allowances peuvent être satisfaites ou non. La distinction sert à mettre en évidence ce qui compte : les attentes décrivent les interactions essentielles au protocole testé ; les allowances supportent l'interaction testée. Elles servent de stubs pour amener l'objet dans l'état voulu, ou pour ignorer des interactions non pertinentes.

Deux usages montrés : `ignoring(auction)` pour dire qu'on ne s'intéresse pas aux messages envoyés à l'enchère (couverts ailleurs) ; `allowing(sniperListener).sniperStateChanged(with(aSniperThatIs(BIDDING)))` pour enregistrer ce que le Sniper a annoncé, sans exiger que l'appel ait lieu. On peut aussi accrocher des clauses d'action (`will(returnValue(...))`) pour stuber un retour.

Règle mémorisable : **Allow Queries; Expect Commands** (p. 278). Une commande est un appel susceptible d'effet de bord ; le nombre d'appels change l'état du système. Une requête ne change rien et peut être appelée zéro, une ou plusieurs fois. Le bénéfice est le découplage : si l'implémentation ajoute un cache ou change d'algorithme, le test reste valide. Exception explicite : si l'on teste un cache, on veut savoir exactement combien de fois la requête est faite.

Les cardinalités de jMock vont au-delà de `allowing()` et `oneOf()` : `atLeast(1).of(...)` dit qu'on tient à l'appel mais pas au nombre. L'annexe A liste les autres clauses ; le chapitre n'en fait pas l'inventaire.

#### Ignoring Irrelevant Objects (p. 279)

`ignoring()` simplifie le test en neutralisant les collaborateurs non pertinents : aucun appel n'est vérifié. jMock fournit des résultats « zéro » pour les méthodes ignorées qui retournent une valeur : `false`, `0`, chaîne vide, tableau vide, mock ignoré pour un type mockable, `null` sinon.

L'exemple JPA montre la portée : ignorer un `EntityManagerFactory` rend un `EntityManager` ignoré, qui rend un `EntityTransaction` ignoré sur lequel `commit()` et `rollback()` sont ignorés. Une seule clause permet de désactiver toute la transaction et de se concentrer sur le domaine.

Mise en garde : « Like all 'power tools,' ignoring() should be used with care » (p. 279). Une chaîne d'objets ignorés peut signaler qu'il faut extraire un nouveau collaborateur ; il faut vérifier que les fonctionnalités ignorées sont testées ailleurs et que des tests de niveau supérieur couvrent l'intégration. En pratique, `ignoring()` n'arrive qu'une fois les bases en place, dans des tests spécialisés.

#### Invocation Order (p. 280-282)

Par défaut, jMock n'impose aucun ordre : les attentes n'ont pas à suivre la séquence des appels. « The less we say in the tests about the order of interactions, the more flexibility we have with the implementation » (p. 280). Bénéfice secondaire : on peut regrouper les attentes dans des méthodes auxiliaires pour la lisibilité. Une note corrige une idée reçue : les frameworks « record/playback » stricts ont disparu, mais la croyance persiste.

**Only Enforce Invocation Order When It Matters.** Quand l'ordre est significatif, on ajoute des contraintes explicites, en nombre minimal : cela évite de verrouiller la production et rend chaque contrainte visible — « ordered constraints are so uncommon that each use stands out » (p. 280).

Deux mécanismes : les *sequences* (liste ordonnée d'invocations) et les *state machines* (contraintes plus sophistiquées). Les séquences sont plus simples à comprendre, mais leur restrictivité peut rendre les tests fragiles si elles sont mal employées.

Cas d'usage canonique des séquences : confirmer qu'un objet notifie ses voisins dans le bon ordre. L'exemple `AuctionSearcher` doit appeler `searchMatched()` pour chaque enchère trouvée puis `searchFinished()`. Le premier test ne l'empêche pas : l'interface existe mais son protocole n'est pas décrit. Ajouter une `Sequence` et `inSequence(events)` fait échouer le test si `searchFinished()` arrive trop tôt.

Avec deux enchères, la séquence impose aussi l'ordre des matches — ce qui amène la question : est-ce de la sur-contrainte ? Peut-être ne veut-on que « les bons matches avant la clôture ». Un `States` nommé (`searching`) permet de relâcher : chaque match est attendu `when(searching.isNot("finished"))`, et `searchFinished()` déclenche `then(searching.is("finished"))`, ce qui bloque tout match ultérieur. L'état initial est indéfini (défaut). États et séquences se combinent si le protocole l'exige ; le livre précise que c'est rare, typiquement pour des flux d'événements externes dont on ne maîtrise pas le protocole, et que c'est toujours un signe qu'il faudrait découper en pièces plus simples.

**When Expectation Order Matters** (p. 282) : l'ordre de *déclaration* des attentes est parfois significatif, mais pas parce qu'il devrait refléter l'ordre d'invocation. Les attentes sont ajoutées à une liste et les invocations sont appariées en parcourant cette liste ; si deux attentes peuvent correspondre, la première déclarée gagne. Si cette première est en réalité une allowance, la seconde ne verra jamais l'appel et le test échouera. C'est un piège d'implémentation de l'outil, à connaître pour diagnostiquer.

#### The Power of jMock States (p. 283)

Les `States` servent à modéliser trois types de participants :

- **l'objet testé** : le test écoute les événements émis vers les peers et s'en sert pour déclencher des transitions et rejeter les événements qui violeraient le protocole. C'est une représentation *logique* de l'état (cf. « Representing Object State », p. 146), pas de sa structure interne — l'objectif est de ne pas contraindre l'implémentation.
- **un peer** : on peut exiger qu'il soit prêt avant de recevoir des résultats, avec un `States` `listenerState` et un `when(listenerState.is("ready"))`.
- **le test lui-même** : par exemple ignorer certaines interactions pendant la phase de mise en place, avec `ignoring(auction); when(testState.isNot("running"))` puis `testState.become("running")` avant les attentes actives.

#### Even More Liberal Expectations (p. 283)

jMock expose des points d'extension pour des attentes arbitraires : accepter n'importe quel getter (`method(startsWith("get")).withNoArguments()`), ou un appel à l'un d'un ensemble d'objets (`oneOf(anyOf(same(o1), same(o2), same(o3)))`). Le commentaire est sans ambiguïté : on passe d'un monde typé statiquement à un monde dynamique, avec le pouvoir et le risque associés. Ce sont « our strongest 'power tool' features », à utiliser avec précaution.

### "Guinea Pig" Objects (p. 284-285)

Contexte : dans l'architecture ports and adapters (p. 47), les adapters projettent les objets du domaine applicatif sur l'infrastructure technique. La plupart sont génériques — souvent par réflexion — donc applicables à n'importe quel type, ce qui autorise à changer le modèle de domaine sans toucher au mapping.

Tentation naturelle : tester l'adapter avec les types du domaine applicatif. C'est un couplage indu : le test lie le domaine applicatif et le domaine de l'adapter, et casse faussement quand le modèle applicatif change. Exemple : `XmlMarshallerTest` fait un aller-retour sur `AuctionClosedEvent`, un type réellement envoyé en production. Le jour où le système cesse d'envoyer cet événement et où l'on veut supprimer la classe, le refactoring échoue : la classe est encore utilisée par le test, pour de mauvaises raisons.

Le second problème est plus subtil et plus grave : le couplage empêche de voir que les hypothèses du test sont devenues fausses. Le même test vérifiait les champs transients et non transients parce que `AuctionClosedEvent` en contenait des deux sortes. Après suppression des champs transients du type applicatif, les tests correspondants ne sont plus significatifs — mais ils passent toujours. « Nothing is alerting us that we have tests that have stopped working » (p. 284).

Solution : des types dédiés au test, explicites sur les caractéristiques qu'ils représentent, sans lien avec le système réel. `MarshalledObject` porte un champ privé, un champ public final, un champ primitif ; `WithTransient` en hérite et ajoute un champ transient. Ces classes sont des « guinea pigs » : elles permettent d'exercer exhaustivement le marshaller avant de le lâcher sur le modèle de production. Elles améliorent aussi la lisibilité, car les noms de classe et de champs sont des Self-Describing Values (p. 269) qui disent leur rôle.

Une coquille typographique apparaît dans le listing final (le type déclaré de `unmarshalled` reste `AuctionClosedEvent` alors que l'original est un `WithTransient`) : elle n'est pas signalée dans le texte et n'affecte pas l'argument.

## Ce que le livre affirme sans le prouver

- **La causalité test difficile → design mauvais.** Le livre l'affirme comme une expérience accumulée (« our experience »), avec des exemples choisis pour illustrer, jamais de mesure. Le contre-exemple réel — un domaine intrinsèquement complexe, ou une dépendance externe non négociable — est traité par la clause « break glass » plutôt qu'analysé.
- **La supériorité du builder sur l'object mother.** L'argument est qualitatif : variation, duplication, éclatement en méthodes fines. Aucune comparaison chiffrée, aucun cas où l'object mother resterait préférable n'est examiné.
- **Le coût de maintenance des tests mal écrits.** L'anecdote de la liste jMock (classes de 500 lignes, refactorings massifs) est un témoignage non vérifiable, pas une étude.
- **La valeur du Support logging testé.** L'affirmation « support logging is part of the user interface » est une décision de conception présentée comme un fait, avec des conséquences méthodologiques fortes (le tester, le typer par objet). Le cas où le volume de rapports rendrait un objet de support ingérable n'est pas discuté.
- **Les bénéfices généraux de la lisibilité.** L'argument est économique et plausible (temps de lecture), mais aucune donnée n'est produite ; le lien entre lisibilité et vélocité d'équipe reste une inférence.
- **Les outils de rupture de dépendances comme gaspillage de feedback.** Le jugement « waste a valuable source of feedback » est catégorique, sans examen des cas où l'outil permet de tester du legacy non modifiable — pourtant admis ailleurs comme légitime.
- **L'efficacité des noms TestDox sur la compréhension.** L'affirmation que les noms-phrases forcent à penser en termes de comportement est une thèse pédagogique, appuyée sur une anecdote de relecture de documentation générée.
- **La supériorité diagnostique des `States` sur les `Sequence`.** Présentée comme un équilibre entre contrainte et flexibilité, sans critère objectif de « sur-contrainte » : c'est un jugement de conception.
- **Le caractère exhaustif des guinea pig objects.** Le livre dit qu'ils permettent d'exercer « exhaustively » le marshaller, mais l'exhaustivité dépend des types écrits à la main ; rien ne garantit la couverture de tous les cas de réflexion.
- **La valeur communicationnelle des tests avec des non-techniciens.** Nuancée par « if they're willing to ignore the obscure punctuation », donc déjà tempérée par les auteurs eux-mêmes.

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

### Ce qu'un agent peut conclure

- **Un test difficile à écrire est un signal de conception exploitable.** Face à un test qui exige des mocks impossibles, de la magie, ou une fixture énorme, la première action est d'examiner la dépendance (globale ? implicite ? mal placée ?) avant d'ajouter un outil. C'est une heuristique applicable telle quelle dans une revue de code.
- **Les smells de test ont des contre-mesures nommées et convergentes.** Singleton global → injecter une abstraction (`Clock`) ; classe concrète mockée → extraire et nommer une interface ; constructeur gonflé → chercher les arguments co-utilisés ou de même durée de vie et extraire un concept ; trop d'attentes → distinguer allowances et expectations. Chaque contre-mesure produit aussi un gain de nommage.
- **La structure canonique Setup / Execute / Verify / Teardown est un critère de revue mécanisable.** Un test qui ne s'y plie pas sans effort signale un problème de code ou d'idée, pas un problème de style.
- **La lisibilité a des règles concrètes :** nom-phrase orienté fonctionnalité, une fonctionnalité cohérente par test (pas une assertion), pas de capture d'exception non assertée, pas de littéral non nommé, structure partagée mais pas au point d'occulter le flux.
- **Le diagnostic se conçoit.** Message d'assertion nommant ce qui est asserté, matchers composés, valeurs auto-descriptives, valeurs invraisemblables, tracer objects nommés, `assertIsSatisfied()` explicite quand attentes et assertions coexistent. Le cycle en quatre temps (fail, report, pass, refactor) est directement transposable en checklist.
- **La flexibilité se résume à « spécifier précisément, et rien de plus ».** Cela se décline en trois gestes : tester l'information et non sa représentation (constante `NO_CUSTOMER_FOUND`), asserter seulement ce que les entrées déterminent, n'imposer l'ordre des invocations que lorsqu'il est significatif.
- **Les test data builders sont préférables aux fabriques figées dès qu'il y a variation.** Le mécanisme clé est le *défaut sûr + override ciblé*, et le passage du builder (et non de ses arguments) aux méthodes auxiliaires. Le piège de la mutation partagée entre deux `build()` est documenté, avec trois remèdes.
- **Le couplage des tests à des types de production peut rendre des tests silencieusement obsolètes**, pas seulement fragiles. C'est un argument fort pour des types dédiés au test quand l'unité testée est générique.

### Ce qu'un agent ne peut pas conclure

- **Qu'un test « moche » prouve un design mauvais.** Le livre lui-même réserve des cas (legacy, tiers, domaine complexe) et parle de compromis. Un agent ne peut pas déduire d'un test pénible que la production doit être refactorée : il peut seulement proposer l'hypothèse et la faire valider.
- **Qu'il existe un seuil quantitatif.** « Plus de quelques attentes », « une poignée d'assertions », « pas 1000 lignes » : ce sont des ordres de grandeur rhétoriques, pas des règles mesurables. Aucun chiffre ne doit être présenté comme normatif au nom du livre.
- **Que la règle « Allow Queries; Expect Commands » soit universelle.** Elle est explicitement relative (le test d'un cache est l'exception donnée) et formulée comme une aide, pas comme une loi.
- **Que les outils de mock soient interchangeables.** Toutes les mécaniques décrites (allowances, `ignoring()`, cardinalités, `Sequence`, `States`, `assertIsSatisfied()`, noms de mocks obligatoires, valeurs « zéro ») sont des fonctionnalités jMock. Le livre ne prétend pas qu'elles existent ailleurs ; un agent doit les présenter comme jMock-spécifiques.
- **Que les guinea pig objects garantissent la couverture.** Ils garantissent l'indépendance vis-à-vis du domaine applicatif ; ils ne garantissent pas que tous les cas du mécanisme générique sont exercés.
- **Que les builders soient toujours la bonne réponse.** Le livre les recommande pour les valeurs à setup complexe et les structures de données ; il ne traite pas des cas où la construction elle-même est le sujet du test, ni des coûts de maintenance d'une hiérarchie de builders.
- **Que le style de nommage soit transposable tel quel.** La convention TestDox repose sur la réflexion Java et le camel case ; le livre ne discute pas les langages où les noms de test sont des chaînes ou des identifiants contraints.
- **Que les exemples de code soient exacts.** Plusieurs listings comportent des artefacts (méthode `fromCustomer` utilisée là où le builder déclare `withCustomer`, accolades déséquilibrées, type erroné dans le test du marshaller). Ce sont des erreurs d'édition, non des prescriptions ; un agent ne doit pas les ériger en API.
- **Ce que le livre ne dit pas sur la mesure.** Aucune métrique n'est proposée pour évaluer la lisibilité, la flexibilité ou la qualité du diagnostic d'une suite de tests. Un agent qui voudrait instrumenter ces propriétés devra sortir du texte.
