# Annexe A — Aggregates et Event Sourcing (A+ES) (p. 539-584)

Thèse de l'annexe : un agrégat n'a pas besoin d'être stocké comme un **état** ; on peut le stocker comme la **suite des événements** qui l'ont fait devenir ce qu'il est, et le reconstituer en les rejouant. C'est tout A+ES. L'annexe défend que cette bascule simplifie la persistance, préserve la raison de chaque changement et rend les agrégats plus faciles à redessiner.

Mais c'est une **annexe**, et Vernon le dit sans détour : « A+ES is not a silver bullet » (p. 541). Le texte est contribué par Rinat Abdullin, adossé à un exemple C#/.NET, et daté de 2013 — l'auteur lui-même signale un « manque d'outillage et de corpus de connaissances » (p. 541). Il ne demande pas de remplacer le chapitre 10 par ce qui suit : il décrit **une** stratégie de persistance pour agrégats, avec ses coûts, ses conditions et ses dépendances (CQRS, event store à consistance forte, équipe expérimentée). Les sections 1 à 11 exposent le mécanisme ; les tableaux et listes de fin servent à décider si le contexte s'y prête.

Repère de lecture : la pagination imprimée de l'annexe va de 539 à 583 ; les renvois `(4)`, `(8)`, `(10)` sont des renvois de chapitre du livre, pas des notes de bas de page.

---

## 1. Ce qu'est un agrégat event-sourcé (p. 539-540)

**Définition** : l'event sourcing représente « l'état entier d'un agrégat comme une séquence d'événements survenus depuis sa création » (p. 539). Les événements sont rejoués **dans l'ordre d'occurrence** pour reconstruire l'état. A+ES désigne conjointement ce mode de maintien d'état et ce mode de persistance : les événements d'un agrégat forment un **Event Stream**, append-only, identifié ordinairement par l'identité de l'ENTITY racine (p. 539).

Deux conséquences structurelles, à retenir avant tout le reste :

1. **L'état est dérivé, pas stocké.** La vérité est le flux ; l'objet en mémoire n'est qu'un cache reconstruit. Toute opération ajoute des événements à la fin du flux (p. 539, Figure A.1).
2. **Le flux est la frontière de persistance.** Un agrégat = un flux = une unité d'append. On ne sauvegarde pas « l'agrégat » ; on sauvegarde les événements produits par son comportement.

**Pourquoi le faire** (p. 539-540) :

- la raison de chaque changement n'est jamais perdue. En persistance classique, « nous écrasons toujours l'état sérialisé précédent, sans jamais pouvoir le récupérer » (p. 540) ; en A+ES, l'historique complet subsiste, avec les bénéfices listés par le chapitre Architecture : fiabilité, business intelligence de court et long terme, découvertes analytiques, piste d'audit complète, retour arrière pour déboguer ;
- l'append-only « se comporte remarquablement bien » et supporte plusieurs options de réplication — l'exemple cité est LMAX et le trading d'actions à très faible latence (p. 540) ;
- l'approche par événements concentre l'attention sur les **comportements exprimés dans l'Ubiquitous Language** et évite le décalage objet-relationnel (p. 540).

**Ce que ça coûte** (p. 541) — la liste est explicite et doit être lue comme un préalable, pas comme une réserve de politesse :

- définir les événements exige une **compréhension profonde du domaine** ; cet effort « n'est généralement justifiable que pour des modèles complexes dont l'organisation tire un avantage concurrentiel » (p. 541) ;
- outillage et savoir-faire manquent, ce qui augmente coûts et risques pour une équipe inexpérimentée ;
- le nombre de développeurs expérimentés est limité ;
- « implémenter A+ES exige presque certainement une forme de CQRS », les flux d'événements étant difficiles à interroger — d'où une charge cognitive et une courbe d'apprentissage supplémentaires (p. 541).

Autrement dit : A+ES déplace la complexité. Il supprime le mapping objet-relationnel et la mise à jour destructive, il ajoute un modèle d'événements à concevoir, un store à opérer, des projections à maintenir et un contrôle de concurrence à comprendre.

---

## 2. Le service applicatif et les command handlers (p. 541-554)

### 2.1 La boucle de base (p. 541-547)

Les agrégats vivent derrière des **Application Services**, « clients directs du modèle de domaine » (p. 541). La séquence de la Figure A.2 tient en cinq temps :

1. un client appelle le service applicatif ;
2. le service **charge l'état** de l'agrégat depuis son flux d'événements ;
3. il appelle la méthode métier de l'agrégat, en lui passant les paramètres et, au besoin, des **Domain Services** ;
4. il **commite** les événements publiés, en unité de travail, vers l'event store — c'est cela qui persiste l'état ;
5. les nouveaux événements sont publiés depuis l'event store vers tous les abonnés (p. 541).

L'exemple C# (`CustomerApplicationService`) injecte par constructeur `IEventStore` et `IPricingService` ; chaque opération charge le flux, construit le `Customer` à partir des événements, appelle la méthode métier, puis appende les changements avec la version du flux lu (p. 542). Le choix d'injection (constructeur, Service Factory, conteneur) est laissé aux standards d'équipe (p. 543).

**Contrats** (p. 543) : `IEventStore` expose deux lectures — tout le flux, ou une tranche `(skipEvents, maxCount)` — et un append `(id, expectedVersion, events)`. `EventStream` porte `Version` et la liste des événements. L'identité est typée par une interface `IIdentity` (ici `CustomerId`) pour l'expressivité.

**Reconstitution** (p. 544) : le constructeur de l'agrégat rejoue tous les événements via `Mutate()`, qui aiguille vers le handler `When(...)` correspondant au type d'événement. Après le rejeu, l'instance a « un état complètement reconstitué » (p. 545). Une opération de chargement réutilisable (`LoadCustomerById`) tient en trois lignes.

**Exécution d'un comportement** (p. 545-546) : la méthode métier décide, puis appelle `Apply(event)`. `Apply` fait deux choses dans cet ordre : ajouter l'événement à `Changes` (pour la persistance) et appeler `Mutate` (pour mettre l'état à jour immédiatement). L'ordre compte : si le comportement a plusieurs étapes, chaque étape suivante travaille sur un état à jour (p. 546).

**Variante recommandée** (p. 547) : séparer **deux classes**, l'une pour l'état, l'autre pour le comportement, la seconde détenant la première, et ne collaborer **que** par `Apply()`. Cela garantit que l'état n'est muté que par des événements. C'est une option de clarté, pas une obligation.

### 2.2 Commit et publication (p. 547-549)

Une fois les comportements terminés, on appende `Changes` au store en passant la version lue au chargement : c'est ce couple `Load`/`Append` qui détecte les conflits (p. 547). L'implémentation la plus simple confie la publication à un **processeur d'arrière-plan** qui rattrape les événements appendés et les pousse vers une infrastructure de messagerie (RabbitMQ, JMS, MSMQ, files cloud) (p. 547).

Deux stratégies de réplication vers un clone (p. 548) :

- **write-through** : le master ne considère un événement sauvé qu'après réplication réussie vers le clone — plus sûr, plus coûteux en latence ;
- **write-behind** : réplication par un thread séparé après sauvegarde ; le clone peut être incohérent, surtout en cas de crash ou de latence réseau.

La séquence complète en huit étapes est récapitulée p. 548-549 : appel du service, obtention des Domain Services, récupération du flux, reconstitution, exécution du comportement, double dispatch éventuel vers des services ou d'autres agrégats, append avec la version du flux comme garde, publication. Le recours à un REPOSITORY pour encapsuler le store et la reconstitution est présenté comme une **amélioration optionnelle** (p. 549).

### 2.3 Command handlers (p. 549-553)

Un **Command** est la représentation sérialisable du nom d'une opération applicative et de ses paramètres : une classe nommée pour l'opération, des propriétés qui reprennent les paramètres (p. 549-550). Les contrats de commande suivent la même sémantique que les événements et peuvent circuler entre systèmes.

Un **Command Handler** est le handler de message qui reçoit la commande ; il « remplace effectivement la méthode du service applicatif » (p. 550), tout en restant à peu près équivalent.

Ce que la messagerie achète, selon le texte (p. 550-553) :

| Bénéfice | Mécanisme |
|---|---|
| Répartition de charge | plusieurs handlers identiques sur N serveurs, distribution par la file (round-robin ou plus fin) |
| Consommateurs concurrents, partitionnement | la file distribue les commandes à un des handlers à l'écoute |
| Découplage temporel | le client n'est plus bloqué si le service est indisponible ; les commandes attendent dans une file persistante |
| Aspects transverses | audit, logging, autorisation, validation greffés avant le dispatch |
| Reprise uniforme | les erreurs de contention sont traitées en un seul endroit, par retry avec back-off exponentiel plafonné |

Le prix est nommé : la commande est un objet sérialisé, le handler doit être découvert et routé, et l'on introduit une file là où un appel de méthode suffisait. L'interface standard `IApplicationService.Execute(ICommand)` et le `LoggingWrapper` sont des illustrations de décoration (p. 552-553) — noter que `Execute` ressemble à `Mutate`, l'aiguillage par type étant la mécanique commune.

### 2.4 Sucre syntaxique : lambdas (p. 553-554)

Une méthode `Update(id, Action<Customer>)` factorise le chargement, l'exécution et l'append ; le handler devient `Update(c.Id, customer => customer.LockCustomer(c.Reason))` (p. 553-554). L'intérêt réel n'est pas la concision : la fonction anonyme peut être **capturée et rejouée sur d'autres instances**, ce qui prépare la ré-exécution en cas de conflit (§ 3) et les spécifications exécutables (§ 11).

---

## 3. Contrôle de concurrence (p. 554-558)

**Problème** : plusieurs threads peuvent lire le même flux simultanément. Sans garde, « un nombre aléatoire d'états d'agrégat invalides » devient possible (p. 554-555). La Figure A.10 montre deux threads chargeant les événements 1-3 ; le premier appende 4-5 après 3 ; le second tente la même chose et doit échouer.

**Mécanisme** : la version attendue est transportée du `Load` à l'`Append`. Si le store a avancé, il lève `EventStoreConcurrencyException`, qui porte les événements réellement présents (`StoreEvents`) et la version réelle (`StoreVersion`) (p. 555).

**Trois réponses, de la plus simple à la plus fine** :

1. **Propager** l'exception jusqu'au client final, qui relance manuellement l'opération (p. 555). Acceptable, mais met la charge sur l'utilisateur.
2. **Réessayer automatiquement** : boucle `while(true)` qui recharge le flux, reconstruit l'agrégat, ré-exécute le délégué, puis appende ; en cas de conflit, on reboucle avec un délai bref optionnel (p. 555-556). Le thread 2 recharge alors 1-5 et produit 6-7, appendés après 5.
3. **Résoudre le conflit sans ré-exécuter** : si la ré-exécution est trop coûteuse ou impossible — l'exemple donné est un appel à un système tiers pour passer commande ou débiter une carte (p. 556) —, on compare chaque événement produit avec chaque événement concurrent via `ConflictsWith`. En cas de conflit réel, on lève une `RealConcurrencyException` ; sinon, on appende à la version réellement présente dans le store (p. 556-557).

La règle par défaut, valable pour « la majorité des agrégats » (p. 557) : **deux événements de même type entrent toujours en conflit ; deux événements de types différents n'entrent jamais en conflit** (p. 558). C'est une politique par racine d'agrégat, à définir selon les comportements réellement supportés.

**Point de conception** : la ré-exécution n'est sûre que si le comportement est **déterministe** et sans effet de bord déjà consommé. C'est précisément pourquoi les Domain Services coûteux sont mentionnés comme obstruction : un paiement ne se rejoue pas. Le choix entre retry et résolution de conflit est donc un arbitrage métier, pas un réglage d'infrastructure.

---

## 4. Liberté structurelle (p. 558)

Argument central de l'annexe : « quelle que soit la complexité de la structure d'un agrégat, il peut toujours être représenté par une séquence d'événements sérialisés » (p. 558). Un flux n'est qu'une **liste append-only de messages sérialisés en blocs d'octets**, avec le sérialiseur de son choix ; il se persiste aussi bien en relationnel, en NoSQL, sur système de fichiers ou en stockage cloud — **à condition que le store offre des garanties de consistance forte** (p. 558).

Trois avantages, présentés comme décisifs pour les Bounded Contexts à longue vie (p. 558) :

1. **Adapter l'implémentation interne** de l'agrégat à toute représentation nécessaire aux nouveaux comportements découverts par les experts ;
2. **Déplacer l'infrastructure** entre hébergeurs, pour absorber les pannes cloud et offrir un fail-over crédible ;
3. **Télécharger le flux** d'une instance sur un poste de développement et le rejouer pour reproduire un bug.

C'est ici que se joue la différence avec le mapping objet-relationnel : ajouter un concept ne demande pas une nouvelle table, un schéma de mapping et des méthodes de repository ; cela demande un événement et un comportement. Le schéma de persistance ne bouge plus quand le modèle bouge. En contrepartie, **le schéma des événements devient le contrat stable** : c'est lui qu'il faudra versionner, sérialiser et comprendre dans dix ans (§ 11).

---

## 5. Performance (p. 558-561)

Le problème est nommé sans détour : charger un agrégat depuis un flux très long peut coûter cher, « surtout quand un flux dépasse des centaines de milliers d'événements » (p. 558-559). Trois remèdes, cumulables :

**a. Cache des flux en mémoire** (p. 559). Les événements étant immuables une fois écrits, on peut garder les flux en mémoire et ne demander au store que les événements postérieurs à la dernière version connue. Gain de performance, coût en mémoire.

**b. Snapshots** (p. 559-560). Un snapshot est une **copie sérialisée de l'état complet** de l'agrégat à un instant donné, enregistrée comme une version particulière du flux. Au chargement : retrouver le dernier snapshot, puis rejouer uniquement les événements postérieurs. Il faut **enregistrer la version du flux avec le snapshot** ; c'est elle qui borne le rejeu. Un `ISnapshotRepository` minimal suffit (`TryGetSnapshotById`, `SaveSnapshot`).

Piège explicite, à retenir comme un interdit : on ne peut pas réutiliser `Apply()` pour rejouer depuis un snapshot, car `Apply` ajoute aussi l'événement à `Changes` ; ré-appendre des événements déjà présents « causerait de sérieux bugs » (p. 560). Il faut une méthode dédiée `ReplayEvents()` qui n'appelle que `Mutate`.

La génération de snapshots peut être déléguée à un thread d'arrière-plan, déclenchée tous les N événements depuis le dernier snapshot ; le seuil se règle **par type d'agrégat**, leurs caractéristiques différant (p. 561).

**c. Partitionnement par identité** (p. 561). Répartir les agrégats entre processus ou machines par hachage d'identité, combinable avec cache et snapshots.

**Ce que la section ne dit pas** : aucun chiffre de latence, aucun benchmark, aucune comparaison de coût entre les trois options. Le lecteur doit mesurer dans son contexte ; l'affirmation « se comporte remarquablement bien » (p. 540) renvoie à LMAX, pas à une mesure reproductible.

---

## 6. Implémenter un event store (p. 561-569)

### 6.1 Deux niveaux de contrat (p. 561-563)

Les implémentations varient, les contrats non. `IEventStore` reste de haut niveau : lecture totale ou partielle d'un flux, append avec version attendue. En dessous, `IAppendOnlyStore` est **générique et réutilisable** : il manipule des `byte[]` et des noms de flux (chaînes), pas des événements typés ni des identités. La classe `EventStore` fait la conversion entre les deux mondes : sérialisation, typage fort, traduction des exceptions de concurrence (p. 561-563).

`IAppendOnlyStore` expose `Append(name, data, expectedVersion)`, deux `ReadRecords` — l'un filtré par nom de flux, l'autre sur tout le store — et `Close()`. Les deux lectures doivent **toujours rendre les événements dans l'ordre de persistance** (p. 563). Le second `ReadRecords` sert à la réplication, à la publication **sans commit en deux phases**, et à la reconstruction des read models persistants (p. 563).

**Sérialisation** : l'exemple utilise `BinaryFormatter` .NET pour convertir un tableau d'événements en octets et inversement (p. 563-564). L'append réel délègue au store bas niveau ; en cas de `AppendOnlyStoreConcurrencyException`, on recharge le flux serveur et on relance une `OptimisticConcurrencyException` enrichie de la version serveur, de la version attendue, de l'identité et des événements présents (p. 565).

### 6.2 Persistance relationnelle (p. 565-567)

C'est l'option la moins coûteuse pour une entreprise déjà équipée : consistance forte et compétences disponibles, « peu ou pas de coût ni de courbe d'apprentissage » (p. 565). L'exemple MySQL crée une table `ES_Events` avec un identifiant auto-incrémenté, le **nom du flux**, la **version** (entier incrémental) et la **charge binaire** (`LONGBLOB`) (p. 565-566).

L'append est transactionnel en quatre temps (p. 566) :

1. ouvrir une transaction ;
2. lire `MAX(Version)` pour le flux et comparer à la version attendue ; si différent, lever l'exception de concurrence ;
3. sinon, insérer l'événement à `version + 1` ;
4. commiter.

La lecture d'un flux est une requête simple filtrée par nom, `Version > afterVersion`, ordonnée par version, limitée (p. 567). Une implémentation équivalente est fournie pour SQL Server.

**Ce que ce choix achète et ce qu'il coûte** : la base règle la concurrence, la fragmentation, le cache et la cohérence ; en échange, on reste dépendant d'un schéma fixe (une table, quatre colonnes) et d'un moteur relationnel. Le texte ne discute ni index, ni partitionnement de table, ni purge — la table croît indéfiniment, ce qui est cohérent avec l'append-only mais doit être opéré.

### 6.3 Persistance BLOB (p. 568-569)

Sans base, il faut reprendre à son compte « la gestion de la concurrence, la fragmentation de fichiers, le cache et la cohérence des données » (p. 568). Azure Blob et le système de fichiers sont cités, avec implémentations dans le projet d'exemple.

Six règles de conception (p. 568-569) :

1. le stockage est un ensemble de fichiers BLOB append-only ; l'écrivain **verrouille exclusivement** pendant l'append mais autorise les lectures concurrentes ;
2. trois stratégies possibles : un store pour tout le Bounded Context, un store par type d'agrégat, ou un store par instance (le flux d'une instance dans son propre fichier) ;
3. à l'append, l'écrivain ouvre le store approprié, écrit, et **maintient un index** ;
4. les nouveaux événements vont toujours à la fin ; chaque enregistrement porte nom, version et données binaires. Comme les champs sont de longueur variable, il faut **préfixer par la longueur en octets** et **ajouter un hash ou un CRC** pour vérifier l'intégrité à la lecture ;
5. l'énumération de tous les flux se fait en parcourant tous les fichiers ; pour accélérer les accès à un flux, maintenir un **index mémoire** et/ou cacher les flux — chaque append impose de rafraîchir le cache ; snapshots et défragmentation aident ;
6. préallouer de grandes régions de fichier à la création de chaque flux pour limiter la fragmentation.

Le modèle est inspiré de **Riak Bitcask** (p. 569). C'est le passage le plus « infrastructure » de l'annexe : il n'est pas nécessaire pour adopter A+ES, seulement pour s'affranchir d'une base.

---

## 7. Agrégats focalisés (p. 569-570)

**Problème** : avec la persistance classique, introduire une entité ou enrichir un agrégat coûte cher — nouvelle table, nouveau mapping, nouvelles méthodes de repository. Si l'équipe résiste à ce coût, elle **grossit** l'agrégat existant plutôt que d'en créer un : « il peut être bien plus facile d'ajouter à un agrégat existant que d'en créer un » (p. 569).

**Effet d'A+ES** : la friction baisse, donc le biais s'inverse. « Les agrégats conçus avec A+ES tendent à être plus petits », ce qui est l'une des principales règles empiriques du livre (p. 569). L'exemple SaaS découpe un même client réel en trois agrégats : `Customer` (facturation, factures, compte), `Security-Account` (utilisateurs et permissions), `Consumer` (consommation réelle) — possiblement dans des Bounded Contexts différents, avec des technologies et des exigences de scalabilité différentes (p. 570).

**Garde-fou immédiat** : « les agrégats ne doivent jamais être conçus arbitrairement petits » (p. 570). On les dimensionne pour **protéger de vrais invariants métier**, ce qui peut légitimement les composer de plusieurs entités et value objects. A+ES donne l'occasion de viser simple et efficace, pas la permission de fragmenter.

**Conseil de modelage** (p. 570) : commencer par le cœur de l'Ubiquitous Language — commandes entrantes, événements sortants, comportements — puis regrouper les concepts en agrégats selon leur similarité, leur pertinence et les règles métier. Même comme spike temporaire, l'exercice approfondit la compréhension du domaine.

---

## 8. Projections de read model (p. 570-572)

**Problème** : A+ES ne sait pas répondre simplement à « quel est le montant total des commandes clients du dernier mois ? ». Il faudrait charger chaque `Customer`, énumérer ses `Order` du mois et additionner — « extrêmement inefficace » (p. 570).

**Solution** : des **abonnés aux Domain Events** qui projettent les événements dans un **read model persistant**. À chaque événement reçu, ils calculent un résultat de requête et le stockent pour consommation ultérieure (p. 570-571).

Une projection ressemble à un agrégat : elle accumule de l'état à partir d'événements. Elle s'en distingue sur trois points (p. 571) :

| | Agrégat A+ES | Projection |
|---|---|---|
| Entrée | Commandes | Événements |
| Écriture | `AppendToStream` sur un flux | `IDocumentWriter` sur un document |
| État | reconstitué pour décider | persisté après chaque mise à jour, lu par de nombreux lecteurs |

L'exemple `CustomerTransactionsProjection` traite `CustomerCreated`, `CustomerChargeAdded`, `CustomerPaymentAdded` et met à jour un document `CustomerTransactions` (p. 571). Le read model sous-jacent est un simple **DTO sérialisable** (p. 572) ; il se stocke en base documentaire, mais aussi en cache mémoire, en CDN, ou en tables relationnelles (p. 572).

**Propriété décisive** : les projections sont **jetables**. On peut les ajouter, les modifier ou les remplacer à tout moment ; pour reconstruire, on jette les données et on rejoue tout le flux dans les classes de projection — processus automatisable, et « il est même possible d'éviter tout temps d'arrêt » pendant le remplacement complet (p. 572).

C'est le point qui rend CQRS supportable : le modèle d'écriture reste petit et cohérent, le modèle de lecture est optimisé, rejouable et indépendant. Le coût est réel : deux modèles, une infrastructure de publication, et une **cohérence éventuelle** entre écriture et lecture qu'il faut assumer dans l'interface.

---

## 9. Usage avec le design d'agrégats (p. 573)

Les projections ne servent pas qu'aux écrans. Elles permettent à un agrégat d'obtenir d'un autre des informations **sans couplage fort**.

Scénario : un agrégat `Invoice` a besoin du nom, de l'adresse de facturation et du numéro de taxe du client pour établir une facture correcte. Une projection `CustomerBillingProjection` maintient une vue `CustomerBillingView`, exposée à l'agrégat `Invoice` par un **Domain Service** `IProvideCustomerBillingInformation` ; celui-ci interroge simplement le store de documents (p. 573).

Bénéfice : si l'information retournée doit changer, on modifie la **projection** et on reconstruit le read model en rejouant les événements, **sans toucher à l'agrégat `Customer`** (p. 573). C'est une alternative au double dispatch direct entre agrégats et à la copie de données à la création.

**Limite à ne pas manquer** : l'agrégat `Invoice` consomme une vue **éventuellement en retard**. Ce montage convient à des données de référence (nom, adresse, taxe) ; il ne convient pas à un invariant qui exigerait la fraîcheur immédiate. Le texte ne discute pas ce délai — c'est au concepteur de le vérifier.

---

## 10. Enrichissement des événements (p. 573-575)

**Problème** : un événement a deux usages — persister l'agrégat et communiquer un fait métier. Le contrat minimal pour la persistance est souvent **pauvre pour les consommateurs**.

Exemple : `ProjectArchived` ne porte que l'identifiant du projet, l'auteur, la date et un commentaire optionnel. Une projection `ArchivedProjectsPerCustomer` a pourtant besoin du nom du projet, du nom du client et de l'affectation projet-client ; elle doit donc souscrire à `ProjectCreated`, `ProjectRenamed`, `ProjectAssigned`, `ProjectUnassigned`, `ProjectArchived` et recombiner (p. 573-574, Figure A.16).

**Remède** : ajouter au contrat les données utiles aux consommateurs — `ProjectName`, `CustomerId`, `CustomerName` — même si elles ne sont pas nécessaires à la reconstitution (p. 574-575). La projection se réduit alors à un seul événement (Figure A.17).

**Règle empirique** : concevoir les événements avec assez d'information pour satisfaire **80 % des abonnés**, même si beaucoup en reçoivent plus que nécessaire (p. 575). Y inclure typiquement :

- les **identifiants d'entités** propriétaires du fait (`CustomerId` pour `Customer`) ;
- les **noms et propriétés d'affichage** (`ProjectName`, `CustomerName`).

**Statut explicite** : « ce sont des recommandations, pas des règles » (p. 575). Elles servent surtout les entreprises à nombreux Bounded Contexts ; les contextes monolithiques en profitent moins, car ils maintiennent des tables de correspondance et des cartes d'entités. Le concepteur reste juge de ce qui appartient à l'événement.

**Tension à garder en tête** : enrichir fige des données dans le contrat. Un nom voyage dans l'événement et devient un fait historique — c'est souvent voulu (le nom au moment de l'archivage), parfois une erreur (une donnée qu'on croyait vivre ailleurs).

---

## 11. Outils et patterns de support (p. 576-582)

### 11.1 Sérialiseurs (p. 576-577)

« Il est sage de choisir un sérialiseur qui favorise le versionnage et le renommage des événements » (p. 576), surtout en début de projet, quand le modèle évolue vite. L'exemple compare `DataContractSerializer`/`JsonSerializer`, qui cassent au renommage d'une propriété (`Closed` → `ClosedUtc`), à **Protocol Buffers**, qui identifie les membres par **tags entiers** et non par nom : le renommage reste compatible, le binaire est compact et rapide (p. 576-577). Autres options citées : Apache Thrift, Avro, MessagePack (p. 577).

Le critère n'est pas la performance mais la **compatibilité ascendante du contrat** : un événement stocké en 2013 doit rester lisible après trois renommages.

### 11.2 Immuabilité des événements (p. 577)

« Les flux d'événements sont immuables par nature » (p. 577). Les contrats doivent l'être aussi, pour rester cohérents avec le modèle de développement et éviter les effets de bord : champs `readonly`/`private set`, valeurs fixées par le constructeur. L'exemple `ProjectClosed` montre la conversion d'un contrat à setters publics vers un contrat immuable.

C'est un interdit de fait : muter un événement après append contredit la définition même du flux et rend le rejeu non déterministe.

### 11.3 VALUE OBJECTS (p. 577-580)

Rappel du chapitre 6 : composer des primitifs cohésifs en un type nommé, immuable. En A+ES, l'apport est double.

**Expressivité et sécurité de typage** (p. 577-578) : `ProjectId` plutôt que `long` ; `CustomerId`, `ProjectId` plutôt que deux `long` interchangeables. L'exemple montre un constructeur d'événement où l'ordre des paramètres est inversé : avec des `long`, le compilateur ne dit rien ; avec des value objects, l'erreur est détectée à la compilation (p. 578). Le bénéfice croît avec le nombre de champs des contrats plats.

**Refactoring du contrat** (p. 578-579) : un événement `CustomerInvoiceWritten` à douze propriétés est regroupé en `InvoiceHeader`, `InvoiceLine[]`, `InvoiceFooter` ; `CurrencyType` + `decimal` deviennent un `CurrencyAmount`, la TVA un `VatInformation`. Le value object peut alors porter ses contrôles de cohérence (interdire les opérations entre devises) (p. 579).

Règles associées :

- « partout où c'est possible, employer des value objects », pour les commandes, les événements et les parties d'agrégat (p. 579) ;
- pas plus de **cinq à sept propriétés par classe** (p. 579, note 2) ;
- attention au **Shared Kernel** : déployer des value objects riches uniquement pour désérialiser de façon typée « produirait probablement un design fragile » (p. 580). Alternative : deux jeux de classes (cœur de domaine vs contrats), avec conversion ; ou standardiser les événements sérialisés comme **Published Language** et consommer en typage dynamique (p. 580). Chaque option a son compromis.

### 11.4 Génération de contrat (p. 580-581)

« Maintenir des centaines de contrats d'événements et de commandes à la main est fastidieux et propice aux erreurs » (p. 580). Une **DSL compacte** décrit chaque contrat sur une ligne, un générateur produit les classes au build (l'exemple utilise une syntaxe proche de `.proto`). Bénéfices annoncés (p. 581) :

- itérations de modelage plus rapides ;
- moins d'erreurs humaines ;
- tous les événements visibles sur un écran, ce qui sert de **glossaire terse de l'Ubiquitous Language** ;
- contrats versionnables et distribuables comme définitions compactes, ce qui aide la collaboration entre équipes.

Le même outillage s'applique aux commandes (p. 581).

### 11.5 Tests unitaires et SPECIFICATIONS (p. 582)

A+ES offre un format de test naturel, **Given-When-Expect** :

1. **Given** : des événements passés, qui installent l'état de l'agrégat ;
2. **When** : un appel de méthode de l'agrégat, avec arguments et mocks de Domain Services ;
3. **Expect** : les événements attendus, ou une exception.

L'assertion porte sur les **événements produits**, pas sur l'état interne. Conséquence : les tests restent « découplés des internes de l'état de l'agrégat » et deviennent moins fragiles — l'implémentation peut être réécrite tant que le contrat comportemental est tenu (p. 582).

Étape suivante : exprimer le **When** comme une **Command** passée au service applicatif qui héberge l'agrégat. Le test devient une **spécification** entièrement formulée dans l'Ubiquitous Language, en code ou en DSL, et peut être imprimée en cas d'usage lisible par les experts (p. 582). L'exemple imprimé montre un scénario « Add Customer Payment - Unlock On Payment » avec Given, When, Expectations (p. 582-583). C'est le lien le plus direct entre A+ES et le chapitre 10 du livre : la spécification n'est plus un document, c'est un scénario rejouable.

---

## 12. Event sourcing en langages fonctionnels (p. 583)

« L'event sourcing est intrinsèquement fonctionnel par nature » (p. 583) et s'implémente aussi en F# ou Clojure, avec un code potentiellement plus concis et performant. Quatre déplacements (p. 583) :

| Objet | Fonctionnel |
|---|---|
| État d'agrégat mutable | **enregistrement d'état immuable** + collection de fonctions de mutation |
| Mutation | `Func<State, Event, State>` : prend un état et un événement, rend un nouvel état |
| État courant | **fold gauche** de tous les événements passés |
| Méthode d'agrégat | fonction sans état `Func<..., State, Event[]>`, prenant commande, services et état, rendant zéro ou plusieurs événements |
| Snapshots | **mémoïsation** |

L'event store devient alors « une base de données fonctionnelle » : il persiste les **arguments des fonctions** qui transforment l'état (p. 583).

Argument de modelage : un spike A+ES dans un langage fonctionnel accélère l'exploration et « détourne l'attention de la structure de l'agrégat vers le reflet strict de l'Ubiquitous Language exprimé par ses comportements » (p. 583). C'est la formulation la plus nette de l'intention de l'annexe : moins de technologie, plus de cœur de domaine.

---

## 13. Ce que A+ES change

| Aspect | Modèle classique | Modèle event-sourcé | Page |
|---|---|---|---|
| Ce qui est persisté | l'état courant sérialisé | la suite des événements, append-only | 539 |
| Écriture | écrasement de l'état précédent | append ; l'historique reste | 540 |
| Chargement | lire une ligne/un document | rejouer le flux (ou snapshot + rejeu) | 541, 559 |
| Concurrence | verrou ou version sur l'état | `expectedVersion` sur le flux, exception dédiée | 547, 555 |
| Requêtes | SQL ou traversée d'objets | projections / read models (CQRS) | 570-572 |
| Ajout d'un concept | nouvelle table, mapping, repository | nouvel événement + comportement | 558, 569 |
| Couplage modèle/schéma | mapping objet-relationnel, impedance mismatch | aucun mapping d'état ; contrat d'événements à versionner | 540, 558 |
| Débogage | logs, reproduction approximative | télécharger et rejouer le flux | 558 |
| Publication | après commit, avec 2PC possible | depuis le flux, sans 2PC | 563 |
| Taille des agrégats | tendance à grossir (friction) | tendance à rester petits | 569 |
| Tests | assertion sur l'état interne | Given-When-Expect sur les événements | 582 |
| Évolution du modèle | migration de schéma | adaptation interne, rejeu, versionnage des contrats | 558, 576 |

---

## 14. Conditions d'emploi

| Condition | Si vraie | Si fausse | Page |
|---|---|---|---|
| Le domaine est complexe et source d'avantage concurrentiel | l'effort de définition des événements se justifie | A+ES coûte plus qu'il ne rapporte ; rester classique | 541 |
| L'équipe a de l'expérience du domaine et de l'event sourcing | risque maîtrisé | coûts et risques accrus ; formation préalable | 541 |
| Le contexte assume CQRS et sa charge cognitive | les flux restent non interrogés directement | prévoir des projections, sinon le modèle d'écriture sera détourné | 541, 570 |
| Le store offre une consistance forte | le flux est une vérité fiable | le schéma est invalide (NoSQL à cohérence éventuelle exclu) | 558 |
| La traçabilité des changements a une valeur métier | l'historique complet est un actif | le coût de stockage et de conception n'est pas compensé | 540 |
| Le Bounded Context est destiné à durer | les trois avantages (structure, portabilité, debug) se réalisent | l'investissement n'a pas le temps de s'amortir | 558 |
| Les comportements sont rejouables sans effet de bord consommé | retry automatique simple et sûr | prévoir une résolution de conflit par type d'événement | 555-557 |
| Les flux restent de taille raisonnable, ou l'on accepte snapshots/cache/partition | performance tenable | flux de centaines de milliers d'événements à traiter | 558-561 |
| Les événements peuvent être enrichis pour ~80 % des abonnés | projections simples et autonomes | projections combinatories, couplage aux événements amont | 575 |
| Le contrat d'événement peut être versionné et sérialisé stablement | évolution du modèle à faible friction | renommage destructif, rejeu impossible | 576-577 |
| Les agrégats peuvent être découpés sans perdre d'invariant | agrégats focalisés, petits | ne pas fragmenter : garder l'agrégat porteur d'invariant | 569-570 |

---

## 15. Signaux d'alerte

À utiliser en revue de design ou en revue de code A+ES.

| Signal observé | Ce qui est probablement cassé |
|---|---|
| Un agrégat grossit à chaque nouveau besoin, « pour éviter une nouvelle table » | mauvais réflexe hérité de la persistance classique ; A+ES devrait faciliter un nouvel agrégat (p. 569) |
| Des agrégats minuscules, sans invariant réel à protéger | fragmentation ; « jamais arbitrairement petits » (p. 570) |
| Un event store NoSQL à cohérence éventuelle | la condition de consistance forte est violée (p. 558) |
| Une requête métier qui charge tous les agrégats pour sommer | read model manquant ; CQRS non assumé (p. 570) |
| Un agrégat reconstitué depuis un snapshot via `Apply()` | événements ré-appendés ; utiliser `ReplayEvents()` (p. 560) |
| Des événements avec setters publics ou mutés après coup | immuabilité violée ; rejeu non déterministe (p. 577) |
| Un renommage de propriété d'événement qui casse les consommateurs | sérialiseur lié aux noms, pas aux tags (p. 576-577) |
| Une projection qui doit souscrire à cinq événements pour un seul fait | événement trop pauvre ; enrichir le contrat (p. 573-575) |
| Des échecs de concurrence remontés bruts à l'utilisateur | pas de stratégie de retry ni de résolution (p. 555-557) |
| Un flux de plusieurs centaines de milliers d'événements sans snapshot ni cache | performance non traitée (p. 558-559) |
| Une équipe qui découvre A+ES en même temps que le domaine | risque explicitement signalé (p. 541) |
| Des value objects du cœur déployés en Shared Kernel uniquement pour désérialiser | design fragile ; séparer contrats et modèle (p. 580) |
| Des événements portant des données d'affichage sans intention claire | enrichissement subi, pas décidé ; le nom devient un fait historique (p. 575) |

---

## 16. Ce que le livre interdit

Distinguons ce qui est **interdit** de ce qui est **déconseillé** : Vernon est plus prescriptif sur la mécanique que sur l'opportunité.

**Interdits de mécanique** (violer casse le modèle) :

1. **Ne pas ré-appendre des événements déjà persistés.** Réutiliser `Apply()` pour rejouer depuis un snapshot « causerait de sérieux bugs » ; le rejeu d'état passe par une fonction qui ne touche pas à `Changes` (p. 560).
2. **Ne pas se passer du contrôle de version.** Le couple `Load`/`Append` avec version attendue est ce qui empêche « un nombre aléatoire d'états invalides » (p. 554-555).
3. **Ne pas concevoir d'agrégats arbitrairement petits.** La taille est dictée par les invariants, pas par la facilité de persistance (p. 570).
4. **Ne pas utiliser un store sans garantie de consistance forte.** C'est la condition explicite de validité du schéma append-only (p. 558).
5. **Ne pas muter un événement.** Le flux est immuable par nature ; les contrats doivent l'être (p. 577).

**Déconseillé explicitement** (l'annexe argumente, mais ne l'interdit pas formellement) :

- s'appuyer sur un sérialiseur qui casse au renommage : l'exemple montre qu'un `DataContractSerializer` mal réglé « produirait une erreur confuse ou des données boguées » (p. 576) ;
- placer des value objects riches en Shared Kernel uniquement pour désérialiser de façon typée : « produirait probablement un design fragile » (p. 580) ;
- laisser la publication dépendre d'un commit en deux phases : le second `ReadRecords` existe précisément pour publier sans 2PC (p. 563).

**Ce que l'annexe refuse de prescrire** (et qu'il serait faux de lire comme obligatoire) :

- **A+ES n'est pas la persistance par défaut de DDD.** « A+ES is not a silver bullet » (p. 541) ; l'annexe est un appendix, pas le chapitre 10.
- **Le CQRS n'est pas un choix libre** : il est presque certainement requis (p. 541), mais cela reste une conséquence, pas un dogme.
- **Les deux classes état/comportement, le Repository au-dessus du store, les lambdas, la génération de contrat** sont des **options** de clarté ou de productivité (p. 547, 549, 553, 580).
- **L'enrichissement à 80 %, les identifiants et noms dans les événements, les snapshots, le partitionnement** sont des **recommandations** ou des remèdes conditionnels, pas des règles (p. 561, 575).
- **Les value objects ne sont pas obligatoires partout**, mais « partout où c'est possible » (p. 579) — avec l'avertissement sur le Shared Kernel (p. 580).

**Ce que le livre ne tranche pas** : le coût de stockage d'un flux infini, la purge/archivage, la migration de contrats déjà persistés, la sécurité des flux, et le délai acceptable d'une projection consommée par un agrégat. Ces points sont absents du texte : à traiter comme des décisions d'architecture, pas comme des réponses de l'annexe.
