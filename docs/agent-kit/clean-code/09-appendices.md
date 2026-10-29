# Annexes A à C et épilogue — Concurrence, code source, renvois (p. 317-412)

Les annexes ne sont pas des restes : l'annexe A est un traité autonome de concurrence qui prolonge le chapitre 13 et le dépasse en précision technique ; l'annexe B est le dossier source complet de `SerialDate`, matière première du refactoring du chapitre 16 ; l'annexe C est un index de renvois vers les smells et heuristics ; l'épilogue déplace enfin le propos de la technique vers l'éthique professionnelle. Ce fichier documente les quatre ensembles dans l'ordre du volume, en restituant les raisonnements et les chiffres, en signalant les figures absentes et les défauts d'impression, et sans recopier les listings. L'annexe A, la plus technique, est traitée par tableaux (modèle / problème / remède / page) et par explications ciblées ; les annexes B et C sont décrites dans leur usage plutôt que ligne à ligne.

## Repères

| Ensemble | Contenu | Pages |
|---|---|---|
| Annexe A | *Concurrency II*, par Brett L. Schuchert | 317-348 |
| Annexe B | `org.jfree.date.SerialDate`, listings B-1 à B-16 | 349-408 |
| Annexe C | *Cross References of Heuristics* | 409-410 |
| Épilogue | le bracelet « Test Obsessed » | 411-412 |

Les pages 348, 408 et 412 sont blanches, avec la mention habituelle d'une page laissée vide. L'annexe A ne comporte que trois figures (A-1, A-2, A-3), dont la source textuelle ne restitue que les légendes ; l'annexe B ne comporte aucun commentaire éditorial, seulement des listings ; l'annexe C tient en deux pages de tableaux.

## Annexe A — Concurrency II (p. 317-348)

L'annexe est signée Brett L. Schuchert et se présente comme un complément au chapitre 13 : « This appendix supports and amplifies the Concurrency chapter on page 177. » (p. 317). Elle est écrite comme une série de sujets indépendants (p. 317), avec des redites assumées entre sections pour permettre une lecture dans n'importe quel ordre. Cette autonomie a un coût : les mêmes exemples de verrouillage reviennent plusieurs fois, et le fil argumentatif global doit être reconstitué par le lecteur.

### A.1 Client/serveur : mesurer avant de paralléliser (p. 317-321)

**The Server.** Le serveur initial ouvre un `ServerSocket(8009)`, boucle sur `accept()`, puis appelle `process(socket)` de façon séquentielle. Le client se connecte, envoie un message, lit la réponse, ferme. La performance est validée par un test JUnit `@Test(timeout = 10000)` qui lance un lot de threads clients et attend leur fin ; le montage est renvoyé au `ClientTest.java` (p. 344). Le test mesure donc un **débit** — une série de requêtes doit tenir en dix secondes — et non la latence d'une requête isolée.

Le diagnostic préalable est la distinction entre deux goulots :

| Origine | Exemples | Effet des threads | Page |
|---|---|---|---|
| I/O bound | socket, base de données, swapping | un thread attend pendant qu'un autre calcule : gain réel | 318 |
| Processor bound | calcul numérique, regex, GC | les cycles CPU sont finis : pas de gain, voire dégradation | 318 |

D'où la formule à retenir : « adding threads to a processor-bound problem will not make it go faster » (p. 318). Le texte ne donne aucune méthode de mesure pour trancher entre les deux : il faut profiler ou estimer, et l'annexe ne fournit ni seuil ni outil.

**Adding Threading.** La version threadée consiste à envelopper le traitement dans un `Runnable` et à démarrer un `new Thread` par connexion. Le test passe alors en un peu plus d'une seconde (p. 319).

**Server Observations.** Le remède crée des problèmes : nombre de threads non borné (risque d'atteindre la limite JVM), et `process` cumule quatre responsabilités — gestion des connexions, traitement du client, politique de threading, politique d'arrêt — avec des niveaux d'abstraction mêlés. Le diagnostic est un verdict SRP : la fonction a plusieurs raisons de changer.

La restructuration isole chaque responsabilité : `connectionManager.awaitClient()`, `ClientRequestProcessor`, `clientScheduler.schedule(...)`. L'interface `ClientScheduler` ne contient qu'une méthode ; `ThreadPerRequestScheduler` en est l'implémentation immédiate ; `ExecutorClientScheduler` (Listing A-1, p. 321) la remplace par un pool fixe. Le principe énoncé vaut comme règle de revue : « any code that manages threads should do nothing other than thread management » (p. 320).

| Modèle | Problème | Remède | Page |
|---|---|---|---|
| Serveur séquentiel | une requête bloque les suivantes | thread par requête | 317-319 |
| Thread par requête | threads non bornés ; quatre responsabilités dans `process` | extraire `ClientScheduler` ; pool via Executor | 319-321 |
| `ThreadPerRequestScheduler` | politique codée en dur, difficile à substituer | interface + implémentation interchangeable | 320-321 |

La conclusion de la section (p. 321) ne revendique que deux acquis : un meilleur débit, validé par le test, et un code de concurrence concentré en peu de classes, au nom du SRP.

### A.2 Deux threads, combien de chemins ? (p. 321-326)

`IdGenerator.incrementValue()` tient en `return ++lastIdUsed;`. Avec un seul thread, un seul chemin et un seul résultat. Avec deux threads qui appellent une fois chacun, en partant de 93, trois issues sont possibles :

| Thread 1 reçoit | Thread 2 reçoit | `lastIdUsed` final |
|---|---|---|
| 94 | 95 | 95 |
| 95 | 94 | 95 |
| 94 | 94 | 94 |

La troisième issue est la perte d'un incrément. Pour l'expliquer, l'annexe passe par le byte-code : la ligne Java devient huit instructions, et deux threads peuvent les entrelacer comme un donneur mélange deux jeux de cartes.

**Number of Paths.** Le nombre de chemins pour `N` instructions et `T` threads est :

```
(N × T)! / (N!)^T
```

La formule est typographiée de façon corrompue dans la source (p. 322), mais la dérivation du sidebar *Calculating the Possible Orderings* (p. 322-323) est cohérente : `(N*T)!` permutations totales, divisées par les `N!` permutations internes de chacun des `T` threads. Le sidebar est un courriel de « Uncle Bob » à Brett, et non du corps de texte.

| Cas | N (instructions) | T (threads) | Chemins |
|---|---|---|---|
| Deux threads, deux étapes | 2 | 2 | 6 |
| Deux étapes, trois threads | 2 | 3 | 90 |
| Trois étapes, trois threads | 3 | 3 | 1 680 |
| `incrementValue`, byte-code | 8 | 2 | 12 870 |
| Idem avec `long` | 8, accès 64 bits doublés | 2 | 2 704 156 (imprimé) |
| Trois instructions, dix threads | 3 | 10 | 4,38679733629e+24 |

Le chiffre de 2 704 156 correspond, dans la formule, à 12 instructions par thread : `C(24,12) = 2 704 156`. L'annexe ne détaille pas comment les huit instructions initiales deviennent douze avec les accès 64 bits ; elle donne le résultat sans le calcul. C'est une raison de plus pour lire ces nombres comme des ordres de grandeur, pas comme un attendu de test de non-régression.

**Digging Deeper.** Le passage à `long` est décisif : l'affectation d'une valeur 32 bits est atomique selon le Java Memory Model, mais une valeur 64 bits exige deux affectations 32 bits, entre lesquelles un autre thread peut s'insérer (p. 324). Le texte sépare trois notions utiles : la **frame** (adresse de retour, paramètres, variables locales), la **variable locale** (dont `this` pour toute méthode d'instance) et l'**operand stack** (pile LIFO des paramètres d'instruction).

La leçon de ce calcul est moins le chiffre que sa croissance. Deux threads sur trois instructions donnent 90 chemins ; dix threads sur les mêmes trois instructions donnent 4,38 × 10²⁴. L'explosion combinatoire rend le test exhaustif impossible et déplace l'effort vers trois disciplines : réduire l'état partagé, rendre atomiques les opérations qui le modifient, et ordonner explicitement les accès. C'est le programme des sections suivantes.

`resetId()` se compile en `ALOAD 0`, `ICONST_0`, `PUTFIELD` : trois instructions interruptibles, mais dont les opérandes sont locales à la frame, donc sans interférence ; dix threads produisent malgré tout un seul résultat. `getNextId()` se compile en `ALOAD 0`, `DUP`, `GETFIELD`, `ICONST_1`, `IADD`, `DUP_X1`, `PUTFIELD`, `IRETURN` : la valeur lue peut vieillir entre `GETFIELD` et `PUTFIELD`.

Le scénario de perte est précis : le thread 1 lit 42 puis est préempté ; le thread 2 exécute tout et écrit 43 ; le thread 1 reprend avec 42 sur sa pile, ajoute 1 et écrit 43. Les deux appels rendent 43 et un incrément disparaît. `synchronized` corrige le problème ; le texte annonce alors deux chemins pour deux threads et le factoriel du nombre de threads dans le cas général (p. 323), la notation `N` étant réutilisée de façon relâchée pour désigner les threads.

**Conclusion.** La conclusion relativise l'expertise byte-code : une compréhension intime n'est pas nécessaire (p. 326) ; l'essentiel est de savoir repérer les lectures-écritures partagées et de savoir les garder.

Deux réserves de fidélité. D'abord, le tableau de byte-code de la p. 325 est imprimé en vrac : les mnémoriques `ICONST_1 IADD DUP_X1 PUTFIELD value IRETURN` sont regroupés dans une seule cellule, alors que la séquence réelle est celle ci-dessus. Ensuite, le listing `Example` (p. 323-324) déclare `int lastId` mais ses méthodes utilisent `value` ; c'est une incohérence de l'exemplier, pas un point de langage.

### A.3 Connaître sa bibliothèque (p. 326-329)

**Executor Framework.** Le framework `java.util.concurrent`, introduit avec Java 5, gère un pool de threads, le redimensionne et recrée les threads si nécessaire. Il accepte des `Runnable` et des `Callable` ; un `Callable` peut retourner un résultat. L'exemple `processRequest` soumet un appel externe, effectue un calcul local, puis appelle `result.get()`, qui bloque jusqu'à la fin du future. Le conseil est net : si l'on crée des threads sans pool, utiliser l'Executor rend le code plus propre, plus lisible et plus court (p. 326). Aucune formule de dimensionnement du pool n'est donnée.

**Nonblocking Solutions.** Le verrou `synchronized` est pessimiste : il acquiert toujours le lock, même sans contention. Les classes `AtomicBoolean`, `AtomicInteger`, `AtomicReference` reposent sur une opération **Compare and Swap** (CAS), atomique, analogue à un verrouillage optimiste de base de données : on vérifie que la valeur n'a pas changé, sinon on réessaie. Le pseudo-code de `simulateNonBlockingSet` (p. 328) montre la boucle `do / while` ; le CAS lui-même est présenté comme `synchronized`. Le gain est présenté comme quasi systématique, sans benchmark : la performance dépasse presque toujours la version synchronisée (p. 327), avec des cas seulement légèrement meilleurs et des cas plus lents pratiquement inexistants.

**Nonthread-Safe Classes.** La liste est courte et hétérogène :

| Classe / famille | Nature du danger | Remède |
|---|---|---|
| `SimpleDateFormat` | état interne mutable pendant le formatage | instance par thread ou synchronisation |
| Connexions à la base | session et transactions partagées | pool, une connexion par unité de travail |
| Conteneurs `java.util` | méthodes atomiques, séquences non atomiques | `ConcurrentHashMap`, copie, verrou |
| Servlets | instance partagée entre requêtes | pas d'état d'instance mutable |

Le cas des conteneurs est le plus instructif : `containsKey` puis `put` sont chacun thread-safe, mais la paire ne l'est pas ; un thread peut insérer entre les deux. Le texte propose trois remèdes : verrou client, *adapter* avec verrou serveur, ou collections concurrentes avec `putIfAbsent`. Attention : le listing `WrappedHashtable` (p. 329) imprime `if (map.containsKey(key)) map.put(...)`, condition inversée par rapport à l'intention ; le code correct utilise `!containsKey`. Le même passage contient la coquille `conainsKey`. Ce sont des défauts d'impression, pas des choix pédagogiques.

### A.4 Dépendances entre méthodes et verrouillage (p. 329-333)

`IntegerIterator` synchronise `hasNext()`, `next()` et `getNextValue()`. Un client fait `while (iterator.hasNext()) { int v = iterator.next(); ... }`. Avec deux threads, le bug n'apparaît qu'à la dernière itération : T1 voit `hasNext() == true`, est préempté ; T2 consomme le dernier élément, ce qui rend `hasNext()` faux ; T1 reprend et appelle `next()`, qui lève `IteratorPastEndException`. Chaque méthode est correcte ; c'est la **composition** qui ne l'est pas. Le défaut est d'autant plus vicieux qu'il est rare et qu'il se manifeste bien après la mise en production (p. 330).

| Option | Principe | Coût | Page |
|---|---|---|---|
| Tolerate the failure | attraper l'exception et nettoyer | jugé un peu négligé, comparé à un reboot nocturne | 330 |
| Client-based locking | chaque client entoure `hasNext`/`next` d'un `synchronized` | duplication, DRY violé, un oubli suffit | 330-332 |
| Server-based locking | le serveur expose une opération atomique `getNextOrNull()` | change l'API et le client | 332-333 |

**Tolerate the Failure.** L'option consistant à attraper l'exception est écartée comme un pansement : elle ne corrige pas la course, elle en masque l'effet.

**Client-Based Locking.** Le verrouillage client est illustré par `synchronized (iterator) { if (!iterator.hasNext()) break; nextValue = iterator.next(); }`. Le récit de la p. 331-332 est un argument d'expérience : système de comptabilité multi-terminaux pour la Local 705, lignes téléphoniques dédiées et modems 600 bps half-duplex, un terminal qui se bloque environ une fois par jour, un compteur de ring buffer désynchronisé de son pointeur, des redémarrages difficiles à coordonner puis un *trap* sur les boutons frontaux, enfin des semaines de lecture d'assembleur pour trouver l'unique usage non protégé. La conclusion est une sentence : « Client-based locking really blows. » (p. 332). C'est une anecdote datée (hiver 1971 à Chicago), pas une mesure.

**Server-Based Locking.** Le verrouillage serveur remplace l'interface par `getNextOrNull()` et déplace la logique de fin dans le serveur ; le client teste `null`. Cinq raisons sont alignées (p. 332-333) : moins de code répété, meilleure performance (on peut substituer une version non thread-safe en déploiement mono-thread), moins d'erreurs possibles, politique unique, portée réduite des variables partagées. Si l'on ne possède pas le serveur, un **ADAPTER** (`ThreadSafeIntegerIterator`) ajoute le verrou ; les collections de `java.util.concurrent` avec `putIfAbsent` sont présentées comme meilleures encore.

### A.5 Augmenter le débit (p. 333-335)

Le cas d'école est un lecteur de pages web : `PageReader.getPageFor(url)` fait un `GetMethod`, lit la réponse, libère la connexion ; `PageIterator` distribue les URL et ne synchronise qu'une petite section critique. La règle est explicite : « It is always better to synchronize as little as possible as opposed to synchronizing as much as possible. » (p. 334). Le verrou protège l'avancement de l'itérateur, pas le parsing, qui est local à chaque thread.

**Single-Thread Calculation.** Les hypothèses de calcul sont posées : 1 seconde d'I/O par page, 0,5 seconde de parsing, I/O à 0 % du CPU, parsing à 100 %.

| Configuration | Coût par page | Débit | 13 pages |
|---|---|---|---|
| Un seul thread | 1,5 s (1 s + 0,5 s) | 0,67 page/s | 19,5 s |

**Multithread Calculation.** Avec trois threads, l'I/O d'une page (1 s) recouvre deux parsings (2 × 0,5 s), soit deux pages par seconde.

| Configuration | Coût par page | Débit | 13 pages |
|---|---|---|---|
| Trois threads | 1 s d'I/O recouvre 2 × 0,5 s de parsing | 2 pages/s | 6,5 s (calculé) |
| Gain | — | ×3 | — |

Le raisonnement est un recouvrement parfait : pendant qu'un thread attend le réseau, les deux autres parsent. Il suppose que les pages sont indépendantes, que l'ordre n'importe pas et que le CPU n'est pas déjà saturé. L'annexe parle d'un monde idéal (p. 335) et ne donne aucune mesure réelle. Les figures A-1 (« Single thread », p. 334) et A-2 (« Three concurrent threads », p. 335) sont des figures de timing ; dans la source textuelle il ne reste que les légendes, donc la répartition exacte des barres et les temps visuels ne sont pas restituables. Les valeurs ci-dessus viennent uniquement de la prose.

### A.6 Deadlock (p. 335-339)

Le scénario oppose deux pools de taille 10 : connexions à la base pour le travail local, connexions MQ vers le dépôt maître. Le récit du blocage fait prendre la base puis le maître à `create`, et le maître puis la base à `update`. Si dix `create` prennent toutes les bases et dix `update` tous les maîtres, chaque camp attend une ressource détenue par l'autre : le système ne se débloque jamais. Le texte souligne l'aspect non reproductible et le faux remède du debug : les traces changent le timing, le deadlock disparaît, et le code de debug reste en place (note 4, p. 336).

L'ordre exact est d'ailleurs flottant dans la source : la puce de présentation de `update` donne l'ordre base puis maître (p. 336), alors que le scénario le décrit prenant le maître avant la base ; la puce de `create` est, elle, muette sur l'ordre. Seule l'opposition des deux ordres compte pour produire le cycle, mais la contradiction typographique mérite d'être signalée : elle montre combien un énoncé de deadlock dépend du détail d'ordonnancement.

Les quatre conditions nécessaires :

| Condition | Définition | Dans le scénario |
|---|---|---|
| **Mutual exclusion** | la ressource ne peut être utilisée par plusieurs threads et son nombre est limité | une connexion base ou MQ est exclusive |
| **Lock & wait** | un thread conserve ce qu'il tient jusqu'à avoir tout obtenu et terminé | `create` garde la base en attendant le maître |
| **No preemption** | aucun thread ne peut reprendre une ressource à un autre | seul le détenteur peut libérer |
| **Circular wait** | cycle d'attente entre threads et ressources | `create` attend le maître détenu par `update`, qui attend la base détenue par `create` |

Le théorème pratique est énoncé sans démonstration formelle : « Break any one of these conditions and deadlock is not possible. » (p. 337). Quatre familles de remèdes en découlent :

| Condition brisée | Stratégie | Risque / limite | Page |
|---|---|---|---|
| Mutual exclusion | ressources partageables (`AtomicInteger`), pool ≥ nombre de threads, vérifier que tout est libre avant de saisir | peu applicable : ressources rares, identité de la seconde souvent dépendante de la première | 337 |
| Lock & wait | essayer, tout relâcher et recommencer si une ressource est occupée | **starvation** (combinaison rare), **livelock** (les threads se synchronisent dans un cycle de prise/release), débit faible ou CPU gaspillé | 338 |
| No preemption | demander au détenteur de libérer ; s'il attend aussi, il relâche tout et recommence | gestion des requêtes complexe ; le thread peut attendre, ce qui réduit les redémarrages | 338-339 |
| Circular wait | ordre global d'acquisition identique pour tous | l'ordre d'acquisition ne suit pas l'ordre d'usage ; ressources tenues plus longtemps ; impossible si l'ordre dépend du résultat d'une opération | 338-339 |

L'ordre global est présenté comme l'approche la plus répandue (p. 338) et la plus simple à mettre en œuvre : une convention suffit souvent. Mais l'annexe prévient que tout remède a un prix : starvation d'un côté, CPU gaspillé de l'autre, et conclut qu'il n'y a pas de repas gratuit (p. 339). La recommandation organisationnelle finale est d'isoler la partie thread pour pouvoir expérimenter et régler.

### A.7 Tester du code multithread (p. 339-342)

Le cobaye est `ClassWithThreadingProblem.takeNextId()`, qui fait `return nextId++`. Le test (Listing A-2, p. 339-341) mémorise la valeur de départ, lance deux threads qui appellent la méthode, attend `join()`, puis vérifie que la valeur finale a augmenté de deux. S'il observe un écart, il `return` : le test **passe** parce qu'il a prouvé le bug. S'il boucle 50 000 fois sans jamais voir l'écart, il appelle `fail(...)`. La sémantique est donc inversée par rapport à un test ordinaire : un échec signifie « je n'ai pas réussi à démontrer le défaut », pas « le code est correct ».

Le résultat empirique est le cœur de la section : 50 000 itérations ne suffisent presque jamais ; il faut plus d'un million pour espérer une occurrence, et sur dix exécutions à un million de tours le problème n'est apparu qu'une fois (p. 341). Pour une fiabilité raisonnable, il faudrait bien plus de cent millions d'itérations. Le nombre dépend de la machine, de l'OS et de la version de la JVM : un test calibré ici ne l'est pas ailleurs. D'où la formule : « the vast majority of times this test won’t detect it » (p. 341).

Trois stratégies d'atténuation sont proposées, auxquelles s'ajoute l'instrumentation :

| Stratégie | Ce qu'elle fait | Ce qu'elle ne prouve pas |
|---|---|---|
| **Monte Carlo testing** | paramètres variables, exécution en boucle, journalisation des conditions d'échec | l'absence de bug |
| Multi-plateforme | rejoue le test sur chaque OS/JVM cible | la couverture de tous les environnements |
| Charge variable | approche les conditions de production | la reproductibilité |
| **ConTest** | instrumente les classes pour favoriser les entrelacements défavorables | la correction du code |

Aucune ne prouve l'absence de bug ; elles augmentent seulement la probabilité de rencontre. Le texte le dit sans détour : « Such problems are the terror of complex systems. » (p. 342).

**Tool Support for Testing Thread-Based Code.** ConTest (IBM) instrumente les classes pour rendre les entrelacements défavorables plus probables. Le mode d'emploi tient en trois étapes : écrire des tests simulant plusieurs utilisateurs sous charge, instrumenter tests et code de production, exécuter. Le gain rapporté est spectaculaire : d'environ un échec pour dix millions d'itérations à environ un échec pour trente. Les valeurs de boucle des runs instrumentés sont imprimées telles quelles : `13, 23, 0, 54, 16, 14, 6, 69, 107, 49, 2` (p. 342) ; le `0` suggère un échec immédiat. L'annexe précise n'avoir aucun lien avec IBM : l'outil lui a été signalé par un collègue.

### A.8 Conclusion et code complet (p. 342-347)

La conclusion revendique quatre apports : les disciplines de synchronisation et de verrouillage contre la mise à jour concurrente, le recouvrement I/O/CPU pour le débit, les disciplines anti-deadlock, et les stratégies d'exposition des défauts par instrumentation. Elle reconnaît la limite : « We barely scratched the surface. » (p. 342), et renvoie à Doug Lea, *Concurrent Programming in Java: Design Principles and Patterns* (note 7).

Le tutoriel final (p. 343-347) donne le code complet ; le tableau recense les cinq listings numérotés A-1 à A-5, dont A-1 et A-2 sont antérieurs au tutoriel :

| Listing | Fichier | Pages | État dans la source |
|---|---|---|---|
| A-1 | `ExecutorClientScheduler.java` | 321 | présent |
| A-2 | `ClassWithThreadingProblemTest.java` | 339-341 | présent ; numérotation 18 → 20 dans la source ; le test utilise `lastId` alors que la classe déclare `nextId` |
| A-3 | `Server.java` | 343-344 | présent |
| A-4 | `ClientTest.java` | 344-346 | **anomalie** : le corps présenté est celui de `Server.java`, dupliqué ; le vrai test client est absent de la source |
| A-5 | `MessageUtils.java` | 346 | présent |
| — | serveur threadé (`process` avec `Runnable`) | 346-347 | présent, sans numéro de listing |

Le code threadé ne diffère du code séquentiel que par `process` : création d'un `Runnable` anonyme, `new Thread(clientHandler)`, `start()`. Le `Thread.sleep(1000)` du serveur introduit une attente d'une seconde qui rend le recouvrement observable. Le fait que le Listing A-4 soit annoncé comme `ClientTest.java` mais présente `Server.java` est un défaut d'édition à signaler : on ne peut pas reconstituer le test client à partir de l'annexe seule.

### A.9 Synthèse transversale

| Modèle | Problème | Remède | Page |
|---|---|---|---|
| Serveur séquentiel | débit plafonné par le traitement d'une requête | thread par requête | 317-319 |
| Thread par requête | threads non bornés, quatre responsabilités mêlées | SRP, `ClientScheduler`, pool Executor | 319-321 |
| `++lastIdUsed` | lecture-modification-écriture non atomique | `synchronized`, `AtomicInteger`, CAS | 321-328 |
| `containsKey` + `put` | action composée non atomique | verrou, adapter, `ConcurrentHashMap` | 328-329 |
| `hasNext` + `next` | dépendance entre deux méthodes synchronisées | verrouillage client ou serveur | 329-333 |
| `PageIterator` | tentation de synchroniser aussi le parsing | garder le verrou sur l'avancement de l'itérateur | 333-334 |
| Pools `create` / `update` | attente circulaire | ordre global d'acquisition | 335-339 |
| Test à 50 000 itérations | bug trop rare pour être observé | instrumentation ConTest, tests répétés | 339-342 |

## Annexe B — `org.jfree.date.SerialDate` (p. 349-408)

L'annexe B est un **fac-similé de code** : soixante pages de listings Java, sans une ligne de prose éditoriale. Elle s'ouvre directement par le titre de l'annexe, le nom du paquet et le Listing B-1 (p. 349), et se termine sur la dernière ligne de `SpreadsheetDate.java` (p. 407), suivie d'une page blanche. Elle ne s'explique pas elle-même : son mode d'emploi est dans le chapitre 16, *Refactoring SerialDate*, dont elle fournit le dossier source.

### B.1 Nature et structure

Le corpus est double. Les six premiers listings donnent le matériau d'origine ; les dix derniers donnent les versions **finales**, marquées `(Final)` dans leur titre, issues du refactoring.

| Listing | Fichier | Pages | Rôle |
|---|---|---|---|
| B-1 | `SerialDate.java` | 349-365 | classe abstraite d'origine, 1 034 lignes |
| B-2 | `SerialDateTest.java` | 366-371 | tests JUnit 3 d'origine |
| B-3 | `MonthConstants.java` | 372-373 | interface de constantes de mois |
| B-4 | `BobsSerialDateTest.java` | 374-381 | tests de caractérisation de Bob, nombreuses assertions commentées |
| B-5 | `SpreadsheetDate.java` | 382-389 | implémentation d'origine par numéro de série |
| B-6 | `RelativeDayOfWeekRule.java` | 390-393 | règle de calcul du jour relatif |
| B-7 | `DayDate.java (Final)` | 394-396 | classe abstraite cible |
| B-8 | `Month.java (Final)` | 397 | `enum` des mois |
| B-9 | `Day.java (Final)` | 398 | `enum` des jours |
| B-10 | `DateInterval.java (Final)` | 399 | `enum` des intervalles (ouvert, fermé, etc.) |
| B-11 | `WeekInMonth.java (Final)` | 400 | `enum` des semaines du mois |
| B-12 | `WeekdayRange.java (Final)` | 401 | `enum` `LAST`, `NEAREST`, `NEXT` |
| B-13 | `DateUtil.java (Final)` | 402 | utilitaires (année bissextile, dernier jour, compte) |
| B-14 | `DayDateFactory.java (Final)` | 403 | fabrique abstraite |
| B-15 | `SpreadsheetDateFactory.java (Final)` | 404 | fabrique concrète |
| B-16 | `SpreadsheetDate.java (Final)` | 405-407 | implémentation cible |

La classe d'origine `SerialDate` implémente `Comparable`, `Serializable` et `MonthConstants`. Elle concentre des dizaines de constantes `public static final int` : jours de la semaine recopiés de `Calendar`, mois, semaines du mois, codes d'inclusion de bornes, codes relatifs (`PRECEDING`, `NEAREST`, `FOLLOWING`), bornes de dates. Suivent un constructeur protégé, des fabriques `createInstance`, des accesseurs abstraits (`toSerial`, `toDate`, `getYYYY`, `getMonth`, `getDayOfMonth`, `getDayOfWeek`), des comparaisons (`compare`, `isOn`, `isBefore`, `isAfter`, `isInRange`), des calculs de dates (`addDays`, `addMonths`, `addYears`, `getPreviousDayOfWeek`, `getFollowingDayOfWeek`, `getNearestDayOfWeek`, `getEndOfCurrentMonth`) et des conversions de chaînes (`stringToWeekdayCode`, `weekdayCodeToString`, `monthCodeToString`, `stringToMonthCode`). Le Javadoc est abondant, parfois plus long que le code qu'il décrit.

### B.2 Pourquoi ce listing est fourni

Le chapitre 16 ne peut pas expliquer un refactoring de plusieurs centaines de lignes sans montrer le patient. L'annexe B fournit ce patient en entier, et permet trois lectures que le chapitre seul ne permet pas :

1. **Vérifier les transformations.** Les versions `(Final)` montrent l'état d'arrivée : constantes remplacées par des `enum`, primitives remplacées par des types, méthodes déplacées vers `DateUtil`, fabrication déléguée à une fabrique, `SerialDate` devenue `DayDate`. Le lecteur peut comparer B-1/B-5 à B-7/B-16 et reconstituer les étapes.
2. **Voir les tests de caractérisation.** `BobsSerialDateTest` (B-4) est une suite écrite contre l'API d'origine, avec de très nombreuses assertions commentées (`// assertEquals(...)`) : c'est probablement la trace d'un travail progressif, où les cas ne passent pas encore ou documentent un comportement à préserver. Le listing ne dit pas lesquels échouent, ni pourquoi ; il faut le déduire.
3. **Juger sur pièces.** Le code d'origine viole de nombreux principes défendus ailleurs dans le livre : constantes dupliquées, `int` nus pour les mois et les jours, classe abstraite surchargée, méthodes longues, Javadoc envahissant, API à base de codes numériques. C'est précisément l'intérêt : l'annexe B est le « avant », pas un modèle de propreté.

Le lien avec le chapitre 16 est donc structurel, pas décoratif. Le chapitre raconte les décisions ; l'annexe donne le texte intégral pour que ces décisions soient vérifiables. Elle ne contient ni diff, ni historique de commits, ni explication des étapes : elle ne remplace pas le chapitre, elle l'archive.

Les fichiers `(Final)` permettent de reconstituer la carte des transformations :

| Avant (B-1, B-3, B-5) | Après (B-7 à B-16) |
|---|---|
| `SerialDate` abstraite, codes `int` | `DayDate` abstraite, types dédiés |
| constantes `MONDAY`…`SUNDAY` | `enum Day` |
| constantes `JANUARY`…`DECEMBER` + `MonthConstants` | `enum Month` |
| `FIRST_WEEK_IN_MONTH`…`LAST_WEEK_IN_MONTH` | `enum WeekInMonth` |
| `INCLUDE_NONE`, `INCLUDE_FIRST`, `INCLUDE_SECOND`, `INCLUDE_BOTH` | `enum DateInterval` |
| `PRECEDING`, `NEAREST`, `FOLLOWING` | `enum WeekdayRange` |
| méthodes statiques de calcul de dates | `DateUtil` |
| `createInstance(...)` | `DayDateFactory` / `SpreadsheetDateFactory` |

Cette carte est une lecture des titres et des déclarations, pas une revendication d'exhaustivité : certaines méthodes ont pu être déplacées, renommées ou supprimées sans laisser de trace dans les seuls listings.

### B.3 Réserves de fidélité

- Aucun texte d'accompagnement : il n'y a pas de légende expliquant que B-1 à B-6 sont l'original et B-7 à B-16 le résultat. Cette partition se déduit des titres `(Final)` et du chapitre 16.
- Les listings sont imprimés avec leurs numéros de ligne d'origine ; certains en-têtes de continuation sont collés au code (par exemple `SerialDateTest.java125 */`, p. 368), ce qui rend la lecture mécanique difficile.
- B-4 contient des blocs entiers d'assertions commentées, sans explication ; on ne peut pas savoir si elles ont été désactivées pour cause d'échec, de changement d'API ou de choix de Bob.
- Les tests sont en JUnit 3 (`extends TestCase`), pas en JUnit 4 : ils ne se compilent pas tels quels avec les annotations du Listing A-2.
- Le listing B-1 fait 1 034 lignes ; le résumer ne dispense pas de le consulter pour un audit précis, mais le documenter ligne à ligne n'aurait pas de sens ici.

## Annexe C — Cross References of Heuristics (p. 409-410)

L'annexe C est une **concordance**, pas un chapitre. Elle tient en deux pages et répond à une seule question : pour chaque smell ou heuristic identifié par un code, dans quels chapitres et à quels repères le livre en parle-t-il ? Son sous-titre, *Cross references of Smells and Heuristics* (p. 409), le dit assez. La phrase qui suit, « All other cross references can be deleted. » (p. 409), est une consigne éditoriale restée dans le fichier ; elle n'a pas de valeur pour le lecteur.

### C.1 Format et couverture

Chaque entrée commence par un code, puis une liste de références au format `chapitre-page` :

```
G4 ................................ 9-31, 16-279, 16-286, 16-291, 17-297
```

Le premier nombre est le chapitre, le second une page de ce chapitre. La convention se vérifie sur la majorité des entrées : `5-86` renvoie au chapitre 5, p. 86 ; `16-279` au chapitre 16, p. 279 ; `17-297` au chapitre 17, p. 297. Aucune légende ne l'explicite, et quelques couples sont faux ou renvoient à une pagination différente : `1-40` (le chapitre 1 s'arrête p. 16), `9-31` (le chapitre 9 commence p. 121), `17-322`, `17-328` et `17-336` (le chapitre 17 s'arrête p. 316). Il faut donc vérifier chaque renvoi avant de l'utiliser ; le couple indique une piste, pas une adresse garantie.

Les codes se répartissent en sept familles, qui correspondent aux sections du chapitre 17 :

| Préfixe | Famille | Codes | Nombre |
|---|---|---|---|
| C | Comments | C1-C5 | 5 |
| E | Environment | E1-E2 | 2 |
| F | Functions | F1-F4 | 4 |
| G | General | G1-G36 | 36 |
| J | Java | J1-J3 | 3 |
| N | Names | N1-N7 | 7 |
| T | Tests | T1-T9 | 9 |

Soit 66 entrées. Les renvois pointent massivement vers les chapitres 16 et 17, mais aussi vers les chapitres 1, 2, 5, 6, 9, 14 et 15. Le tableau sert donc à relier un symptôme repéré dans du code à ses occurrences dans le livre, et non à définir le symptôme : la définition est dans le chapitre 17, l'exemple dans le chapitre indiqué.

### C.2 Usage et limites

L'usage naturel est descendant : on identifie un problème, on cherche son code (par exemple `G30`), puis on ouvre les pages citées pour retrouver le raisonnement et les exemples. L'usage inverse — partir d'un chapitre pour lister tous les heuristiques qu'il illustre — n'est pas outillé : il faudrait parcourir les 66 entrées. Aucune légende n'explique le format, aucune introduction ne dit ce qu'est un « heuristic » ; il faut avoir lu le chapitre 17.

Deux anomalies doivent être signalées. D'abord, l'entrée `G23` renvoie à `??-44`, référence non résolue (p. 410). Ensuite, plusieurs pages dépassent la fin de leur chapitre (`1-40`, `9-31`, `17-322`, `17-328`, `17-336`) : ce sont probablement des coquilles d'édition ou des renvois à un manuscrit, pas des localisations de cette impression. Il ne faut donc pas traiter ces numéros comme une vérité vérifiable ; ils indiquent une proximité, pas une adresse.

## Épilogue (p. 411-412)

L'épilogue est un récit d'une page. En 2005, à la conférence Agile de Denver, Elisabeth Hedrickson offre à Martin un bracelet vert du type de ceux popularisés par Lance Armstrong ; celui-ci porte l'inscription « Test Obsessed ». Il l'enfile et le porte fièrement : depuis qu'il a appris le TDD avec Kent Beck en 1999, il est effectivement obsédé par le développement piloté par les tests. Puis il découvre qu'il ne peut plus le retirer — non parce qu'il est physiquement coincé, mais parce qu'il l'est moralement. Le bracelet est une déclaration publique : « The band made an overt statement about my professional ethics. » (p. 411). Il est la preuve visible d'un engagement à écrire le meilleur code possible ; l'enlever serait une trahison. Il le porte encore, le voit dans sa vision périphérique quand il code, et y voit « a constant reminder of the promise I made to myself to write clean code » (p. 411).

Ce que l'épilogue ajoute au livre est un changement de registre, pas une idée technique. Après dix-sept chapitres de règles, de cas et de listes, il affirme que la propreté n'est pas une préférence esthétique ni un ensemble de techniques : c'est une **obligation personnelle**, visible et assumée. Le bracelet ne dit pas « Clean Code » mais « Test Obsessed » ; le choix est significatif : c'est le test qui rend le changement possible, et donc la propreté tenable. Martin ne donne aucune méthode pour tenir la promesse, aucun indicateur, aucun audit : il montre un objet et une posture. C'est à la fois la force et la limite de la page — une profession se reconnaît à des engagements, mais l'épilogue ne dit pas comment les transmettre à une équipe.

Le contraste avec l'annexe A est net : Schuchert écrit un manuel d'ingénierie, avec des chiffres et des remèdes ; Martin termine par une vignette biographique. Le livre ne choisit pas entre les deux : il fait de la rigueur technique la matière de l'éthique, et de l'éthique la raison de tenir la rigueur.

## Ce que les annexes ne donnent pas

**Annexe A.** Aucune preuve formelle, aucun model checking, aucun traitement systématique du Java Memory Model au-delà de l'atomicité 32/64 bits : `volatile`, `happens-before` et la publication sûre ne sont pas développés. Aucun benchmark : les chiffres de débit et de probabilité de bug sont des ordres de grandeur, dépendants de la machine et de la JVM. Aucune formule de dimensionnement de pool, aucun seuil de contention, aucun critère pour choisir entre `synchronized`, CAS et verrou explicite. Aucun traitement des modèles alternatifs (actors, STM, async/await, file de messages). Aucun outil de détection de deadlock : l'annexe explique les conditions, pas comment les instrumenter. Les figures A-1 à A-3 ne sont pas restituées dans la source textuelle et ne donnent ni les temps exacts ni le cycle des ressources. Le test de concurrence ne prouve jamais l'absence de bug : il ne fait qu'augmenter la probabilité d'en observer un. Enfin, le code est daté Java 5 (Executor, ConTest, `HttpClient` de Commons), et certains listings sont incomplets ou fautifs (A-4 dupliqué, `lastId`/`nextId`, `putIfAbsent` inversé).

**Annexe B.** Aucun commentaire, aucun diff, aucune explication de la partition original/final, aucun script de build, aucune exécution de tests. Les listings ne sont pas nécessairement compilables tels quels (JUnit 3, numéros de ligne collés, coupures d'impression). Les assertions commentées de B-4 ne sont pas expliquées. L'annexe ne permet donc pas de rejouer le refactoring à l'identique : elle donne le texte, pas le geste. Le lien avec le chapitre 16 doit être reconstitué par le lecteur.

**Annexe C.** Aucune définition des heuristiques, aucune légende du format, aucun index inverse, et au moins une référence cassée (`??-44`) ainsi que des cibles de pagination qui ne coïncident pas avec ce volume. C'est un index d'édition, pas une documentation autonome.

**Épilogue.** Aucune méthode de transmission, aucun critère d'évaluation, aucune discussion du coût de l'engagement ni des désaccords d'équipe. Il ne faut pas y chercher un argument : c'est un témoignage.

## Lecture d'agent

**Utiliser l'annexe A comme grille de revue, pas comme cours.** Face à du code concurrent, l'ordre de vérification est celui des sections : (1) le besoin est-il I/O bound ou CPU bound ? (2) combien de threads peuvent être créés, et où est la politique de pool ? (3) quelles lectures-écritures partagées ne sont pas atomiques ? (4) quelles séquences de méthodes forment une action composée ? (5) quelle est la portée du verrou, et les ressources sont-elles acquises dans un ordre global ? (6) comment le défaut est-il testé, et avec quel outil ? Une réponse « le test passe » aux questions 3 à 6 n'est pas une preuve.

**Le remède le moins coûteux est souvent l'ordre d'acquisition.** Avant de toucher aux verrous, vérifier si un ordre global des ressources est possible. C'est la stratégie que l'annexe recommande comme la plus commune, et celle qui demande le moins de code. Si l'ordre dépend d'une valeur calculée sur la première ressource, elle est inapplicable : passer alors à la préemption avec redémarrage, en acceptant starvation ou livelock.

**Préférer le verrouillage serveur, sauf si le serveur n'est pas à soi.** Les cinq raisons de la p. 332-333 sont un bon test de conception : si chaque client doit se souvenir d'entourer deux appels, l'API est piégée. Si le serveur est tiers, un ADAPTER qui expose une opération atomique vaut mieux qu'un verrou client dispersé. Et si une collection concurrente offre déjà l'opération composée, l'utiliser plutôt que la réimplémenter.

**Ne pas confondre « thread-safe » et « composition-safe ».** `hasNext`/`next`, `containsKey`/`put`, `get`/`set` : chaque méthode peut être correcte et la paire ne pas l'être. C'est le point de revue le plus rentable de l'annexe, et celui qui échappe le plus souvent aux tests unitaires mono-thread.

**Traiter un test de concurrence vert comme une absence d'observation, pas comme une preuve.** Le test A-2 est explicitement probabiliste : il passe quand il a trouvé le bug, il échoue quand il ne l'a pas trouvé. Un agent qui rapporte « pas de problème détecté » doit préciser le nombre d'itérations, la machine, la charge et l'outil. Sans instrumentation, un taux d'échec d'un pour dix millions rend le test presque inutile.

**Lire l'annexe B comme un dossier d'archive.** Elle sert à vérifier un refactoring, à retrouver l'API d'origine, à comprendre les tests de caractérisation. Elle ne sert pas de modèle : le code d'origine est précisément celui que le chapitre 16 critique. Pour apprendre le style, lire les fichiers `(Final)` ; pour comprendre le travail, comparer les deux. Ne pas citer B-1 comme exemple de « clean code » sans préciser qu'il est le point de départ.

**Utiliser l'annexe C pour naviguer, pas pour conclure.** Un code de smell renvoie à des pages, pas à une définition ; il faut ouvrir le chapitre 17. Et vérifier la référence avant de l'affirmer : `G23` et les renvois `17-3xx` sont douteux. Dans un rapport, citer le chapitre et la page du livre, pas seulement le code.

**L'épilogue se lit comme un critère de sortie.** La question n'est pas « le code respecte-t-il les règles ? » mais « suis-je prêt à signer ce code ? ». Un agent peut utiliser cette question comme test final de revue : si la réponse demande une justification, le code n'est pas prêt. C'est une posture, pas une métrique — et le livre ne prétend pas la mesurer.
