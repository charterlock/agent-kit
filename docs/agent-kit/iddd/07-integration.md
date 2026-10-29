# Chapitre 13 — Intégrer des Bounded Contexts (p. 449-508)

Un contexte ne s'intègre pas parce que deux systèmes doivent « se parler ». Il s'intègre parce qu'une équipe a choisi une **relation** sur la carte, un **medium** pour l'échange, et un **porteur** pour la responsabilité des données dupliquées. Evans avait nommé les patterns ; Vernon descend d'un cran et montre le code, les contrats et les pannes. Le chapitre tranche trois choses : le mode d'intégration est une décision de conception, l'autonomie se paie, et toute information étrangère conservée localement crée une dette de synchronisation.

> Note d'extraction : le fichier fourni s'arrête à la page imprimée 507, au milieu d'une phrase ; la fin de la page 508 est absente.

---

## 1. Trois voies, et deux seulement sont retenues (p. 449-451)

Le chapitre part d'un constat simple : « il y a toujours plusieurs BOUNDED CONTEXTS dans un projet d'importance » (p. 449). La carte des contextes a deux formes — le dessin et **le code qui implémente les relations**. C'est la seconde que le chapitre traite.

**Les trois voies envisagées (p. 450)** :

1. **API distante en RPC** — SOAP, XML sur HTTP (ce n'est pas REST), ou tout autre style procédural. Facile à comprendre pour qui appelle des méthodes.
2. **Messaging** — file de messages ou publish-subscribe. Les passerelles de messaging peuvent être vues comme une API, mais mieux vaut les appeler « service interfaces » (p. 450).
3. **RESTful HTTP** — échange et modification de ressources identifiées par une URI. GET, PUT, POST, DELETE. Ce n'est pas du RPC : on n'appelle pas une procédure avec des paramètres.

Deux autres voies existent — fichiers et base de données partagée — et le livre les écarte d'une formule : elles peuvent « vous faire vieillir avant l'âge » (p. 450).

**Ce qui est retenu** : messaging surtout, REST ensuite. Le RPC est écarté pour une raison de conception : il offre « moins de résilience quand l'objectif est de supporter des services autonomes » (p. 451). Un système qui tombe et qui fournissait une API RPC empêche ses dépendants de réussir leurs propres opérations.

| Voie | Ce qu'elle donne | Ce qu'elle coûte | Page |
|---|---|---|---|
| RPC | style procédural familier, contrat explicite | couplage temporel fort ; panne en cascade | 450-451 |
| Messaging | autonomie tant que le broker vit ; livraison différée | ordre non garanti, livraison au moins une fois, idempotence à construire | 469, 477, 501-502 |
| RESTful | protocole ouvert, ressources illimitées, OHS naturel | pas d'autonomie : le fournisseur doit être joignable | 458 |
| Fichiers / base partagée | simplicité apparente | couplage et vieillissement prématuré | 450 |

---

## 2. Les systèmes distribués sont fondamentalement différents (p. 451)

Le diagnostic est comportemental avant d'être technique : les problèmes surviennent quand des développeurs « peu familiers des principes des systèmes distribués » font abstraction de leur complexité (p. 451). Le cas typique est le RPC, où l'on imagine qu'« un appel distant vaut un appel local » (p. 451). Cette hypothèse produit des défaillances en cascade depuis un seul composant indisponible, même temporairement.

Vernon reformule les « fallacies of distributed computing » en **principes**, pour insister sur ce qu'il faut contourner et planifier, non sur les erreurs des naïfs (p. 451) :

- le réseau n'est pas fiable ;
- il y a toujours de la latence, parfois beaucoup ;
- la bande passante n'est pas infinie ;
- ne pas supposer le réseau sûr ;
- la topologie change ;
- connaissance et politiques sont réparties entre plusieurs administrateurs ;
- le transport a un coût ;
- le réseau est hétérogène.

**Conséquence de conception** : aucune intégration ne peut être jugée sur le seul chemin heureux. Il faut décider ce qui se passe quand le pair est lent, absent, ou répond deux fois. C'est le fil rouge du chapitre.

---

## 3. Échanger de l'information à travers les frontières (p. 452-458)

Les données échangées sont des « structures machine-readable » ; il faut un contrat et, éventuellement, des mécanismes pour les interpréter (p. 452).

### 3.1 Deux stratégies de structure

**Sérialisation native** : on sérialise des objets dans un format binaire et on les désérialise chez le consommateur. Cela suppose les mêmes facilités de langage, des architectures compatibles, et le déploiement des interfaces et classes sur **chaque** système consommateur (p. 452).

**Format intermédiaire** : XML, JSON ou Protocol Buffers. Chaque option arbitre richesse, compacité, coût de conversion, tolérance aux versions et facilité d'usage ; certains choix pèsent lourd au regard du principe « le transport a un coût » (p. 452).

Le second peut rester couplé si l'on déploie malgré tout les classes et qu'on y injecte les données. L'avantage est de manipuler les objets comme dans le système source ; le prix est de recompiler le consommateur à chaque version, et surtout de **laisser entrer le modèle étranger** (p. 452-453).

> « La commodité d'objets partagés entre systèmes peut vous entraîner sur une pente glissante. » (p. 453)

Déclarer la relation SHARED KERNEL ne prémunit de rien : c'est une étiquette, pas une dispense de concevoir la frontière (p. 453).

### 3.2 Le contrat par type de média : une PUBLISHED LANGUAGE

La troisième voie consiste à définir un contrat de média (type de média personnalisé, spécification RFC 4288 ou équivalent) qui forme une **PUBLISHED LANGUAGE** (p. 453). La spécification lie producteurs et consommateurs sans partager les binaires d'interfaces et de classes.

Ce qui se perd, et ce qui est gagné :

| Perdu | Gagné |
|---|---|
| navigation par accesseurs, sûreté de type sur les propriétés | aucun binaire étranger à déployer |
| complétion IDE | pas de recompilation du consommateur à chaque version |
| fonctions/méthodes portées par la classe `Event` | impossibilité d'appeler la fonctionnalité d'un autre modèle |

Vernon assume le dernier point : ne pas avoir les méthodes de l'`Event` étranger est « non pas un désavantage, mais une protection » (p. 453). Le consommateur ne doit s'intéresser qu'aux **propriétés de données** ; ses Port Adapters les passent à son modèle avec ses propres types, et tout calcul appartient au contexte producteur, qui enrichit l'événement en conséquence (p. 453).

### 3.3 La structure `Notification`

SaaSOvation encapsule chaque événement dans une `Notification` (p. 453-454) :

- `notificationId` — identité unique ;
- `typeName` — nom de classe pleinement qualifié, package inclus ;
- `version` — version de la notification ;
- `occurredOn` — date/heure de l'événement contenu ;
- `event` — charge JSON propre au type.

Le nom pleinement qualifié évite toute collision entre événements homonymes de contextes différents (p. 454, 474). Chaque type d'événement a sa spécification : `eventVersion`, `occurredOn`, identités (`backlogItemId`, `committedToSprintId`, `tenantId`), puis les détails.

**Lecture sans désérialisation typée.** Un `NotificationReader` lit les parties standard de façon typée et les attributs spécifiques par navigation `XPath`-like, propriétés séparées par des points ou varargs (p. 455-456). On lit chaque attribut comme `String` ou comme son type primitif.

**Versionnement.** La version de la notification et celle de l'événement coïncident. Un consommateur peut traiter toute notification comme si elle était en version 1 ; il ne change alors jamais quand l'événement évolue. Cela demande de « penser en termes de compatibilité de versions » et de planifier des modifications intelligentes (p. 456). Parfois impossible, souvent possible.

**VALUE OBJECTS dans les événements.** Les événements peuvent porter des VALUE OBJECTS stables (`BacklogItemId`, `SprintId`, `TenantId`). Les valeurs sont figées dans la structure : les événements sont immuables et « éternellement fixés », et une nouvelle version d'un type de VALUE n'empêche pas de relire les anciennes notifications (p. 457). Protocol Buffers est plus confortable quand les versions changent souvent et de façon lourde.

**Arbitrage honnête.** Déployer les classes partout et définir un contrat de média sont deux options défendables à des stades différents. Le livre suggère qu'on peut partager au démarrage et passer à un contrat découplé en production ; en pratique, beaucoup ne font jamais le virage à 180 degrés (p. 457-458).

---

## 4. Intégration par ressources REST (p. 458-462)

Un contexte qui expose un ensemble riche de ressources REST est « une sorte d'OPEN HOST SERVICE » (p. 458). Les méthodes HTTP combinées aux ressources forment un protocole ouvert, et le nombre quasi illimité de ressources à URI unique permet d'étendre le protocole aux nouveaux besoins.

**La limite, dite sans détour** : le fournisseur devant être joint à chaque opération, ce style « ne permet pas aux clients d'être complètement autonomes » (p. 458). Si le contexte REST tombe, ses clients ne peuvent plus intégrer pendant la panne.

**La parade partielle** : créer « l'illusion d'un découplage temporel » avec des timers ou du messaging local (p. 458-459). Le système ne sollicite le distant qu'à l'expiration d'un timer ou à réception d'un message ; en cas d'indisponibilité, on recule le seuil du timer, ou on NAK le message pour qu'il soit redistribué. Cela reporte sur l'équipe la charge de rendre les systèmes faiblement couplés, « mais c'est un prix à payer pour l'autonomie » (p. 459).

### 4.1 Implémenter la ressource (p. 459-462)

**Le piège initial** : exposer le modèle de domaine comme un graphe de ressources liées — un tenant, puis ses users, groups, roles. Cela semble naturel et offre au client une flexibilité maximale.

**Le diagnostic de context mapping** : ce n'est pas un OPEN HOST SERVICE. Selon la taille du modèle partagé, c'est « un SHARED KERNEL ou un CONFORMIST » (p. 460). Ces relations lient étroitement le consommateur au modèle consommé et « vont à l'encontre des objectifs les plus fondamentaux du DDD » (p. 460).

**La correction** : penser aux cas d'usage des intégrateurs. La définition de l'OHS dit « améliorer et étendre le protocole pour traiter les nouveaux besoins d'intégration » — donc fournir **seulement ce dont les intégrateurs ont besoin maintenant**, et le comprendre en parcourant des scénarios (p. 460).

Le cas retenu : savoir si un utilisateur joue un rôle donné. D'où une ressource `GET /tenants/{tenantId}/users/{username}/inRole/{role}` :

- `200` avec représentation si l'utilisateur existe et joue le rôle ;
- `204 No Content` s'il n'existe pas ou ne joue pas le rôle ;
- le type de média `application/vnd.saasovation.idovation+json`.

**La chaîne d'implémentation** (p. 461-462) :

1. `UserResource` est un **Adapter** du port HTTP fourni par JAX-RS, dans l'architecture Hexagonale.
2. Il délègue à `AccessService`, Application Service, client direct du modèle, qui porte la tâche et la transaction.
3. `AccessService.userInRole()` charge `User` et `Role` par leurs repositories, puis appelle `role.isInRole(user, groupMemberService)`.
4. `GroupMemberService` est un **Domain Service** : il rend au `Role` des vérifications qu'il ne doit pas porter lui-même.
5. La réponse est construite à partir de l'utilisateur résolu et du nom de rôle, avec un type de média maison.

Rien du graphe interne n'est publié : seulement une réponse à une question d'intégration.

### 4.2 Implémenter le client avec un ANTICORRUPTION LAYER (p. 463-469)

La représentation JSON est utile, mais elle ne sera pas consommée telle quelle. Dans le Collaboration Context, on ne s'intéresse pas à des « users primitifs et leurs rôles » : on s'intéresse à des rôles métier. Le fait qu'un autre modèle ait `User` et `Role` « n'est vraiment pas dans le sweet spot de la collaboration » (p. 463).

**La triade de l'ACL** (p. 464) :

| Élément | Rôle | Emplacement |
|---|---|---|
| `CollaboratorService` | interface séparée, opérations `authorFrom`, `creatorFrom`, `moderatorFrom`, `ownerFrom`, `participantFrom` | inner hexagon, domaine |
| `TranslatingCollaboratorService` | implémentation technique, crée les VALUE OBJECTS | Infrastructure |
| `UserInRoleAdapter` | Adapter spécialisé : appelle la ressource distante | Infrastructure |
| `CollaboratorTranslator` | traducteur : représentation → `Collaborator` | Infrastructure |
| `HttpClient` | fourni par JAX-RS (`ClientRequest`, `ClientResponse`) | Infrastructure |

L'interface `CollaboratorService` « abstrait complètement la complexité de l'accès distant et des traductions » (p. 464). On utilise une Separated Interface et une classe d'implémentation parce que l'implémentation est technique et ne doit pas résider dans la couche Domaine.

**Le flux** :

1. `ForumService.startDiscussion()` demande `authorFrom(tenant, identity)`.
2. `TranslatingCollaboratorService` délègue à `UserInRoleAdapter.toCollaborator(tenant, identity, "Author", Author.class)`.
3. L'Adapter construit la requête, obtient un `200`, ou accepte un `204` comme absence ; tout autre statut lève une `IllegalStateException`.
4. `CollaboratorTranslator` lit `username`, `firstName`, `lastName`, `emailAddress` avec `RepresentationReader`, puis instancie le sous-type de `Collaborator` par réflexion.
5. `Author` est un VALUE OBJECT immuable : `identity`, `name`, `emailAddress`.

**Le choix de synchronisation** : aucun effort n'est fait pour garder les `Collaborator` synchronisés avec Identity and Access. Ils sont immuables et ne peuvent être remplacés qu'en bloc (p. 468). Un changement de nom ou d'e-mail dans l'amont ne se propage pas. Ces changements étant rares, l'équipe a choisi la simplicité. Le contexte Agile PM fera le choix inverse et assumera la charge de synchronisation (voir §6).

**Variante** : une ACL peut être implémentée par un REPOSITORY. Mais les REPOSITORIES servent normalement à persister et reconstituer des AGGREGATES ; créer des VALUE OBJECTS ainsi « semble mal placé » (p. 469). Pour produire un AGGREGATE, un REPOSITORY peut en revanche être une source naturelle.

---

## 5. Intégration par messaging : rester informé (p. 469-476)

Le messaging permet un degré d'autonomie supérieur : « tant que l'infrastructure de messaging reste opérationnelle, les messages peuvent être envoyés et livrés même quand un système est indisponible » (p. 469). Le medium porte la livraison ; les participants n'ont pas à être simultanément disponibles.

**Le cas** : Agile Project Management doit gérer un pool de product owners et de team members par tenant. Il ne va pas le faire seul. Identity and Access crée deux `Role` — `ScrumProductOwner`, `ScrumTeamMember` — et y assigne les `User`.

**La publication** : `Role.assignUser()` vérifie la non-nullité, l'appartenance au même tenant, ajoute l'utilisateur au groupe, puis publie `UserAssignedToRole`, enrichi du prénom, du nom et de l'e-mail (p. 470-471). Tout événement est ajouté à l'Event Store du contexte avant d'être transmis aux intéressés par RabbitMQ (p. 485).

**Le socle d'écoute** : `ExchangeListener` est une classe abstraite qui attache une queue à un exchange fan-out et enregistre un consumer. Une sous-classe implémente trois méthodes (p. 472-473) :

- `exchangeName()` — l'exchange à écouter ;
- `listensToEvents()` — les types de notification voulus, en noms pleinement qualifiés ;
- `filteredDispatch(type, textMessage)` — le traitement, avec filtrage éventuel avant dispatch.

`TeamMemberEnablerListener` ne retient que les événements dont `roleName` vaut `ScrumProductOwner` ou `ScrumTeamMember`, extrait les attributs et appelle `TeamService.enableProductOwner()` ou `enableTeamMember()` avec une commande (p. 474-475).

**Le détail qui compte** : `enableProductOwner()` cherche d'abord le `ProductOwner`. S'il existe, il l'active ; sinon, il le crée et l'ajoute au repository (p. 475-476). Un utilisateur peut être assigné, désassigné, réassigné : la création ne peut pas être supposée unique.

---

## 6. « Pouvez-vous en assumer la responsabilité ? » (p. 476-481)

C'est le pivot du chapitre. En modélisant `ProductOwner` et `TeamMember` comme des AGGREGATES qui **conservent** des informations du `User` étranger, l'équipe a assumé une charge qu'elle mesure mal : « avez-vous réalisé combien de responsabilité nous venons de prendre ? » (p. 476).

Le contraste avec le Collaboration Context est explicite : là, des VALUE OBJECTS immuables, jamais à mettre à jour, mais jamais mis à jour non plus. Ici, l'équipe a choisi le trade-off inverse : les AGGREGATES doivent rester à jour (p. 476).

### 6.1 Le désordre n'est pas une hypothèse théorique

Scénario (p. 476-477) : un manager désassigne Joe Johnson par erreur, le réassigne, puis désassigne Joe Jones. Si les notifications arrivent dans l'ordre `UserAssignedToRole` puis `UserUnassignedFromRole`, le `TeamMember` de Joe Johnson reste **bloqué en état désactivé**. Il faut corriger la base ou bricoler pour le réactiver.

La cause : on suppose que l'ordre d'arrivée est l'ordre des faits. Ce n'est pas garanti.

### 6.2 La parade : le temps dans la commande

Chaque commande porte `occurredOn`. `TeamMember.disable(asOfDate)` et `enable(asOfDate)` consultent un `MemberChangeTracker` (p. 478) :

- `canToggleEnabling(asOfDate)` n'autorise l'opération que si le dernier basculement est **antérieur** à la date demandée ;
- si l'opération passe, un nouveau tracker est créé avec `enablingOn(asOfDate)` ;
- le même mécanisme existe pour `PersonNameChanged` et `PersonContactInformationChanged` (`nameChangedOn`, `emailAddressChangedOn`).

Un détail supplémentaire pour l'e-mail : on vérifie aussi que l'adresse a réellement changé. Sinon, un événement hors ordre portant un vrai changement serait ignoré (p. 479).

**Deux bénéfices en un** : le tracker rend les opérations **idempotentes** ; les livraisons redondantes sont ignorées (p. 479). Il reste un détail d'implémentation caché dans la frontière de l'AGGREGATE : le client ne connaît que l'obligation de fournir `occurredOn` (p. 480).

**Justification externe** : Vernon rattache ce choix à Pat Helland, « Activities: Coping with Messy Messages », section 5 (p. 480).

### 6.3 Ce que la duplication impose de surveiller

Pour les seuls attributs conservés dans `Member`, il faut déjà réagir à (p. 480) :

- `PersonContactInformationChanged`
- `PersonNameChanged`
- `UserAssignedToRole`
- `UserUnassignedFromRole`

Et il en existe d'autres tout aussi importants :

- `UserEnablementChanged`
- `TenantActivated`
- `TenantDeactivated`

D'où la règle : « il est préférable de minimiser, voire d'éliminer complètement, la duplication d'information entre BOUNDED CONTEXTS » (p. 480). Les SLA peuvent rendre la lecture distante à chaque besoin impraticable — c'est une motivation légitime pour garder localement le nom et l'e-mail. Mais l'objectif reste de réduire le périmètre étranger dont on devient responsable : « c'est intégrer avec un état d'esprit minimaliste » (p. 481).

**Ce qui peut être dupliqué sans remords** : l'identité de tenant et d'utilisateur. Elle est nécessaire à toute intégration, et « l'identité peut être partagée sans risque parce qu'elle est immuable » (p. 481). Le soft delete et la désactivation d'AGGREGATE garantissent que les objets référencés ne disparaissent jamais.

**Nuance importante** : enrichir les événements n'est pas interdit. Ils doivent porter assez d'information pour que le consommateur sache quoi faire. La distinction est entre **calculer un état à partir de l'événement** et **conserver cet état en le synchronisant** avec le system of record (p. 481).

---

## 7. Processus longs et évitement de responsabilité (p. 481-493)

La métaphore est celle de l'adolescent : il veut la voiture des parents, mais refuse l'assurance, l'essence et le garagiste. Ici, on s'amuse avec un **Long-Running Process** en refusant « les responsabilités douloureuses » de la duplication : « laissons le system of record gérer ses propres informations » (p. 481).

### 7.1 Le cas « Create a Product »

Précondition : la collaboration est activée. L'utilisateur saisit les informations du produit, demande une discussion, puis la création. Le système crée le Product avec un Forum et une Discussion (p. 481-482).

Le chapitre note que le concept `Discussion` a été affiné en deux VALUE OBJECTS — `ProductDiscussion` et `BacklogItemDiscussion` — pour la sûreté de type locale. Ce n'est **pas** pour distinguer l'agrégat homonyme du Collaboration Context : le contexte suffisait. La décision vient des besoins du modèle local isolé (p. 482).

### 7.2 Les états de disponibilité

`DiscussionAvailability` vaut (p. 484) :

- `ADD_ON_NOT_ENABLED` ;
- `NOT_REQUESTED` ;
- `REQUESTED` ;
- `READY` — état de completion, interdit à la construction.

`ProductDiscussion.fromAvailability()` refuse `READY` et crée un `DiscussionDescriptor` indéfini. Si l'état est `REQUESTED`, le `ProductDiscussion` naît en `PENDING_SETUP` (p. 484).

Le constructeur de `Product` publie `ProductCreated` avec un booléen `isRequested()`. `requestDiscussion()` publie `ProductDiscussionRequested`, de mêmes propriétés, ce qui permet au même listener de traiter les deux (p. 485-486).

**Pourquoi publier même si la demande ne peut être satisfaite ?** Parce que la demande a eu lieu. C'est aux listeners de décider s'il faut agir ; un `isRequestingDiscussion` à `false` peut signaler un problème ou un add-on en cours d'installation, et justifier une intervention, par exemple un e-mail à l'administrateur (p. 487).

### 7.3 Qui écoute quoi

- `ProductDiscussionRequestedListener` écoute `ProductCreated` et `ProductDiscussionRequested` sur l'exchange Agile PM ; il envoie `CreateExclusiveDiscussion` au Collaboration Context (p. 487-489).
- `ExclusiveDiscussionCreationListener` reçoit la commande et appelle `ForumService.startExclusiveForumWithDiscussion()` (p. 489-490).
- `DiscussionStartedListener` écoute `DiscussionStarted` sur l'exchange Collaboration et appelle `ProductService.initiateDiscussion()` (p. 490-491).
- `Product.initiateDiscussion()` ne transitionne que si l'état est `REQUESTED` ; il passe à `READY` avec le `DiscussionDescriptor` (p. 492).

Pas de message de réponse : la réponse est un **événement** (`ForumStarted`, `DiscussionStarted`) publié par le contexte aval. La conversation est asymétrique, portée par des faits.

### 7.4 La question de conception que le livre pose

Pourquoi le contexte Agile PM écoute-t-il un événement **local** plutôt que de laisser le Collaboration Context écouter `ProductCreated` ? Les facteurs (p. 489) :

- un contexte amont doit-il écouter un contexte aval, et ces notions ont-elles un sens en architecture événementielle ?
- `ProductCreated` a-t-il un sens pour Collaboration ?
- combien d'autres contextes voudront le même support avec leurs propres événements ?
- veut-on charger Collaboration de supporter n'importe quel événement étranger comme commande de création ?

La réponse pratique vient plus loin : garder l'écoute locale permet d'**installer la gestion du processus** dans le contexte qui en a besoin, et de découpler `ProductCreated` de `CreateExclusiveDiscussion` (p. 495-496).

### 7.5 L'idempotence avant le raffinement

`initiateDiscussion()` est idempotent par l'état : si la discussion est déjà `READY`, elle n'est plus transitionnée. « Le simple fait que la discussion soit `READY` nous dit tout ce qu'il faut savoir » (p. 493). Pas besoin d'un `ProductChangeTracker` ici. L'hypothèse explicite : une commande répétée est probablement une redélivrance, car le medium livre au moins une fois.

---

## 8. Machines à états de processus et suivi de time-outs (p. 493-503)

Un processus qui dépend d'un medium peut rester inachevé. Le chapitre introduit alors un objet réutilisable : `TimeConstrainedProcessTracker`.

**Sa nature** : il ne fait pas partie du CORE DOMAIN ; c'est un sous-domaine technique réutilisable (p. 493). Il surveille les processus dont le temps alloué expire, autorise des retries à intervalles fixes, et peut finir par un time-out complet après zéro retry ou après un nombre déterminé.

**Sa persistance** : les trackers sont isolés, en relation un-à-un avec leur processus, donc peu sujets aux conflits de concurrence. En cas de conflit, les retries de messaging aident : une exception pendant la livraison provoque un NAK, donc une redélivrance RabbitMQ (p. 493).

**L'événement** : à chaque intervalle de retry ou au time-out complet, le tracker publie un sous-type de `ProcessTimedOut` — ici `ProductDiscussionRequestTimedOut`. Le listener interroge `hasFullyTimedOut()`, `allowsRetries()`, `retryCount()`, `totalRetriesPermitted()`, `totalRetriesReached()` (p. 494).

### 8.1 Le montage

1. `ProductService.startDiscussionInitiation()` crée un `TimeConstrainedProcessTracker` : 5 minutes entre retries, 3 retries, nom de l'événement de time-out (p. 495-496).
2. Le tracker est persisté ; son `processId` est posé sur `Product.discussionInitiationId`.
3. Un timer d'arrière-plan appelle `ProcessService.checkForTimedOutProcesses()`, qui sélectionne `allTimedOut()` et appelle `tracker.informProcessTimedOut()` (p. 496).
4. `ProductDiscussionRetryListener` reçoit l'événement : time-out complet → `timeOutProductDiscussionRequest()` ; sinon → `retryProductDiscussionRequest()` (p. 497).
5. Le retry retrouve le `Product` par `discussionInitiationId` et redemande la discussion (p. 499-500).
6. Au succès, `initiateDiscussion()` retrouve le tracker et appelle `completed()`. Le tracker ne sera plus sélectionné (p. 501).

**La compensation** : au time-out complet, un e-mail part au product owner, puis `Product.failDiscussionInitiation()` remet `discussionInitiationId` à `null` et passe la discussion en `FAILED` — un état ajouté pour l'occasion (p. 498-499).

**Le défaut reconnu** : `failDiscussionInitiation()` ne publie pas de `DiscussionRequestFailed`. L'équipe note que les e-mails devraient peut-être résulter d'un tel événement, surtout si l'envoi d'e-mail échoue à son tour (p. 499).

### 8.2 La faille de conception, en trois points (p. 501-502)

Le livre énumère explicitement trois problèmes :

1. **Les retries dupliquent la commande.** La livraison au moins une fois garantit que `CreateExclusiveDiscussion` arrive ; un seul retry provoque plusieurs envois, donc plusieurs tentatives de création du même Forum et de la même Discussion. Les contraintes d'unicité évitent les doublons réels, mais les erreurs « bénignes » polluent les logs. Faut-il désactiver les retries périodiques tout en gardant le time-out complet ?
2. **Le vrai remède est l'idempotence.** RabbitMQ peut livrer plusieurs fois le même message même s'il a été envoyé une fois. Il faut rendre les opérations du Collaboration Context idempotentes, ce qui supprime les tentatives répétées et le bruit dans les logs.
3. **L'envoi peut échouer.** Si l'envoi de `CreateExclusiveDiscussion` échoue, la création ne sera jamais demandée. Il faut réessayer jusqu'au succès : lever une exception depuis `filteredDispatch()` pour provoquer un NAK et la redélivrance de l'événement, ou réessayer l'envoi — éventuellement avec un « Capped Exponential Back-off ». Un broker hors ligne peut faire échouer longtemps : combiner NAK et retries est probablement le meilleur compromis.

**La correction** : `ForumService.startExclusiveForumWithDiscussion()` cherche d'abord le Forum et la Discussion par leur attribut `exclusiveOwner` unique, et ne les crée que s'ils sont absents (p. 502-503). « Quelques lignes de code » suffisent à rendre le traitement événementiel bien meilleur.

---

## 9. Concevoir un processus plus sophistiqué (p. 503-506)

Quand plusieurs étapes de complétion sont nécessaires, un état plus élaboré s'impose. L'interface `Process` expose (p. 503-504) :

- `ProcessCompletionType` : `NotCompleted`, `CompletedNormally`, `TimedOut` ;
- `allowableDuration()`, `totalAllowableDuration()`, `currentDuration()` ;
- `canTimeout()`, `isCompleted()`, `isTimedOut()`, `didProcessingComplete()` ;
- `informTimeout(Date)`, `processCompletionType()`, `processId()`, `startTime()`, `timedOutDate()` ;
- `timeConstrainedProcessTracker()`, `totalRetriesPermitted()`.

`totalAllowableDuration()` vaut la durée simple si aucun retry n'est permis, sinon la durée multipliée par le nombre de retries (p. 504).

**Le point clé** : un `Process` peut avoir plusieurs étapes. Le test `TestableTimeConstrainedProcess` exige `confirm1()` **et** `confirm2()` avant de marquer la complétion. `completenessVerified()` est la définition locale de « terminé » ; `completeProcess()` ne fait rien tant qu'elle est fausse (p. 505-506).

**Le rôle d'`AbstractProcess`** : il implémente `Process` et sert d'**Adapter**, ce qui rend le développement d'un processus sophistiqué beaucoup plus simple. Comme il étend `Entity`, un AGGREGATE peut être un `Process` — par exemple `Product` pourrait hériter d'`AbstractProcess`, même si le cas présent n'en a pas besoin (p. 506).

**Ce que cela déplace** : la responsabilité de la complétion passe du listener au modèle de processus. Le listener ne décide plus « c'est fini » ; il transmet un fait, et l'objet Process sait si toutes ses étapes sont confirmées.

---

## 10. Quand la messagerie ou votre système est indisponible (p. 507-508)

« Aucune approche n'est une panacée » (p. 507). Le messaging tombe parfois. Trois situations, trois parades.

**Le broker est hors ligne.** Les publishers ne peuvent plus envoyer. Il faut reculer les tentatives jusqu'au retour, en espaçant davantage qu'en marche normale — « jusqu'à 30 secondes ou une minute entre les retries » (p. 507). Si le système possède un Event Store, les événements continuent d'être mis en file et partiront au retour du medium.

**Les consumers ne sont pas ré-enregistrés.** À la reprise, les listeners seront-ils automatiquement réactivés, ou faudra-t-il se réabonner ? Si la reprise automatique n'est pas supportée, il faut réenregistrer les consumers. Sinon, le contexte « ne reçoit plus les notifications nécessaires » et c'est « un type de cohérence à terme qu'il faut éviter » (p. 507).

**Votre système est resté longtemps indisponible.** Les exchanges et queues durables ont accumulé les messages non livrés. Au redémarrage, le traitement du backlog peut prendre beaucoup de temps. Peu de remèdes : viser des objectifs d'indisponibilité limités, un schéma de déploiement « live », et des nœuds redondants en cluster pour qu'une perte de nœud ne rende pas le système indisponible (p. 507).

> Le texte s'interrompt ici dans le fichier fourni (« Still, there… »), page 507. La fin de la page 508 manque.

---

## 11. Tableau de décision — quel mode pour quelle relation de carte

Le chapitre ne prescrit pas un mode par pattern de carte ; il montre le mode **une fois la relation choisie**, et il signale les déguisements. Les lignes ci-dessous ne vont pas au-delà de ce qu'il dit.

| Relation de la carte | Mode d'intégration approprié | Ce que le livre en dit | Page |
|---|---|---|---|
| **OPEN HOST SERVICE** (amont) | Ressources RESTful à URI, opérations dérivées de GET/PUT/POST/DELETE | « Un ensemble riche de ressources REST est une sorte d'OPEN HOST SERVICE » ; protocole ouvert et extensible | 458 |
| **OPEN HOST SERVICE** (amont) | Notifications d'événements sur exchange, abonnement par type | Chaque événement est publié aux intéressés par messaging ; le type pleinement qualifié évite les collisions | 469, 474 |
| **ANTICORRUPTION LAYER** (aval, source REST) | Client HTTP + ACL : Separated Interface, Adapter, Translator | La triade `CollaboratorService` / `UserInRoleAdapter` / `CollaboratorTranslator` traduit la représentation en VALUE OBJECTS locaux | 463-467 |
| **ANTICORRUPTION LAYER** (aval, source messaging) | Listener + `NotificationReader` + Application Service local | Le listener filtre, extrait les attributs, dispatche une commande au modèle local | 473-476 |
| **PUBLISHED LANGUAGE** | Type de média personnalisé + spécification de `Notification` et des événements | Le contrat lie producteurs et consommateurs sans partager les binaires | 453-455 |
| **SHARED KERNEL** | Classes et interfaces déployées dans chaque système | Possible, mais « pente glissante » ; l'étiquette ne prémunit pas du modèle étranger | 453 |
| **CONFORMIST / SHARED KERNEL** (subis) | Exposition directe du modèle de domaine en ressources liées | Ce n'est pas un OHS : c'est un SHARED KERNEL ou un CONFORMIST, à éviter si possible | 460 |
| **CUSTOMER/SUPPLIER, PARTNERSHIP, SEPARATE WAYS** | Non traité par ce chapitre | Le chapitre traite le « comment » technique, pas la négociation ni l'absence de relation | — |

**Règle de lecture** : un OHS expose des **cas d'usage d'intégration**, pas un graphe de modèle. Un client REST sans ACL consomme une représentation, pas un modèle. Un listener sans idempotence suppose un medium idéal.

Note de vocabulaire : Vernon qualifie explicitement de « sorte d'OPEN HOST SERVICE » l'exposition REST (p. 458). Pour le messaging, il décrit le même rôle amont — publier des faits aux intéressés — sans employer le terme ; la ligne correspondante est donc une lecture, pas une citation.

---

## 12. Tableau des responsabilités dans un processus long

| Responsabilité | Porteur dans le livre | Ce qu'il tient | Page |
|---|---|---|---|
| Décider qu'une discussion est demandée | `Product` (constructeur ou `requestDiscussion()`) | publie `ProductCreated` / `ProductDiscussionRequested` avec `isRequested()` | 484-486 |
| Démarrer le suivi et fixer les paramètres | `ProductService.startDiscussionInitiation()` | crée et persiste le tracker, pose `discussionInitiationId` | 495-496 |
| Exécuter la création distante | `ForumService.startExclusiveForumWithDiscussion()` | crée Forum et Discussion si absents (idempotence) | 490, 502-503 |
| Suivre l'état du processus | `Product` + `TimeConstrainedProcessTracker` | état `DiscussionAvailability`, `processId`, échéances | 493-496 |
| Décider retry ou abandon | tracker (`informProcessTimedOut()`), listener (`hasFullyTimedOut()`) | nombre de retries, time-out complet | 494, 496-497 |
| Relancer la demande | `ProductService.retryProductDiscussionRequest()` | retrouve le `Product` par `discussionInitiationId` | 499-500 |
| Compenser l'échec | `Product.failDiscussionInitiation()` + e-mail au product owner | `discussionInitiationId = null`, état `FAILED` | 498-499 |
| Déclarer la fin | `ProductService.initiateDiscussion()` | `tracker.completed()` après `DiscussionStarted` | 501 |
| Porter la vérité | system of record de chaque contexte | `User`/`Role` côté Identity, `Discussion` côté Collaboration | 480-481 |
| Décider de conserver une donnée étrangère | l'équipe du contexte aval | assume la synchronisation, ou choisit l'immuable | 468, 476, 480-481 |

**La ligne à retenir** : le contexte aval peut décider de ne pas copier (VALUE OBJECT immuable) ou de copier (AGGREGATE synchronisé). Dans le second cas, il devient responsable de l'ordre, des doublons et de la complétion.

---

## 13. Tableau des défaillances

| Panne | Conséquence | Parade nommée par le livre | Page |
|---|---|---|---|
| Un système RPC tombe | les dépendants ne peuvent plus réussir leurs propres opérations ; cascade | messaging pour l'autonomie ; éviter le RPC entre services autonomes | 451 |
| Le fournisseur REST est indisponible | les clients ne peuvent plus intégrer pendant la panne | timer ou messaging local pour simuler le découplage temporel ; back-off ; NAK | 458-459 |
| Les notifications arrivent dans le désordre | un `TeamMember` reste bloqué dans le mauvais état | `occurredOn` + `MemberChangeTracker` (comparaison temporelle) | 477-479 |
| Le medium livre plusieurs fois | opérations rejouées, doublons ou erreurs bénignes | idempotence ; tracker de changement ; garde d'état `READY` | 479, 493 |
| Les retries du processus dupliquent la commande | plusieurs tentatives de création du même Forum/Discussion | rendre l'opération idempotente (`startExclusiveForumWithDiscussion`) | 501-503 |
| L'envoi de la commande échoue | la création n'est jamais demandée | exception dans `filteredDispatch()` → NAK → redélivrance ; retry ; Capped Exponential Back-off | 502 |
| Le processus reste inachevé | produit sans discussion, silence | tracker, retries à intervalle fixe, time-out complet | 493-497 |
| Le time-out complet survient | le produit resterait en attente indéfiniment | e-mail au product owner + `failDiscussionInitiation()` → `FAILED` | 498-499 |
| Le broker est hors ligne | publishers bloqués | back-off jusqu'à 30 s ou 1 min ; Event Store conserve la file | 507 |
| Les consumers ne se réenregistrent pas | le contexte ne reçoit plus rien, cohérence à terme subie | réenregistrement explicite des consumers au retour | 507 |
| Le système a été longtemps arrêté | backlog de messages durable à traiter | objectifs de downtime limités, déploiement « live », cluster redondant | 507 |

**Ce que le tableau ne dit pas** : il n'existe pas de parade unique. Le NAK, le retry et le back-off déplacent la pression ; ils ne suppriment ni la duplication ni le besoin d'idempotence.

---

## Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| Un appel distant est traité comme un appel local | hypothèse de base des défaillances en cascade | 451 |
| Deux services autonomes s'intègrent en RPC | « moins de résilience » ; une panne bloque les dépendants | 451 |
| Les classes et interfaces de l'autre contexte sont déployées partout | recompilation à chaque version et « pente glissante » du modèle étranger | 452-453 |
| Le partage de classes est justifié par l'étiquette SHARED KERNEL | l'étiquette n'indemnise pas ; c'est le design qui compte | 453 |
| Une API REST expose le graphe du modèle (tenant → users → groups → roles) | ce n'est pas un OHS : c'est un SHARED KERNEL ou un CONFORMIST | 460 |
| Le client REST consomme la représentation telle quelle | le modèle étranger entre sans traduction ; pas d'ACL | 463 |
| Le client REST suppose que le fournisseur sera toujours là | pas d'autonomie ; prévoir timer, back-off ou messaging | 458-459 |
| Un AGGREGATE local conserve des attributs étrangers « au cas où » | charge de synchronisation assumée ; « intégrer avec un état d'esprit minimaliste » | 476, 480-481 |
| Un listener suppose l'ordre d'arrivée des notifications | un utilisateur peut rester bloqué dans le mauvais état | 477 |
| Un listener n'est pas idempotent | les redélivrances produisent des erreurs, même « bénignes » | 479, 502 |
| Un processus long n'a ni tracker ni time-out | il peut ne jamais finir, sans que personne le sache | 493 |
| Un time-out ne compense rien | l'objet reste en attente d'une discussion qui n'arrivera pas | 498-499 |
| L'échec d'envoi d'une commande n'est pas réessayé | la demande distante n'est jamais faite | 502 |
| Après une panne du broker, personne ne vérifie les consumers | le contexte devient sourd à ses dépendances | 507 |
| On suppose qu'un redémarrage suffit après un long arrêt | backlog durable à consommer, délai non maîtrisé | 507 |

---

## Ce que le livre interdit

- **Exposer son modèle de domaine comme API d'intégration.** Une ressource REST qui publie le graphe du modèle est un SHARED KERNEL ou un CONFORMIST déguisé, « à éviter si possible » (p. 460).
- **Confondre appel distant et appel local.** C'est l'illusion qui produit les cascades de panne (p. 451).
- **Choisir le RPC comme medium par défaut de services censés être autonomes.** Il offre « moins de résilience » et un système mort bloque ses dépendants (p. 451).
- **Croire qu'une étiquette SHARED KERNEL rend le partage de classes sûr.** « La commodité… peut vous entraîner sur une pente glissante » (p. 453).
- **Appeler les méthodes des objets étrangers.** Le consommateur ne doit s'intéresser qu'aux propriétés de données ; les fonctions du modèle étranger sont un danger, pas un service (p. 453).
- **Supposer que les messages arrivent dans l'ordre.** Le cas Joe Johnson est la démonstration ; il faut `occurredOn` et un tracker (p. 477-479).
- **Supposer une livraison unique.** Le medium livre au moins une fois ; toute opération derrière un listener doit être idempotente (p. 479, 501-502).
- **Laisser une opération non idempotente dans le contexte aval.** Les retries du processus la rejoueront ; c'est la « faille de conception » que le livre corrige dans `ForumService` (p. 501-503).
- **Copier des informations étrangères sans accepter leur synchronisation.** La duplication d'identité est nécessaire et sûre ; la duplication d'attributs est une responsabilité (p. 480-481).
- **Compter sur la réapparition automatique des consumers.** Sans réenregistrement, le contexte cesse de recevoir ses notifications (p. 507).
- **Croire qu'un processus long se termine parce que le message est parti.** Sans tracker, ni retry ni time-out, la complétion n'est pas garantie (p. 493).

---

## Ce que le chapitre ajoute à la lecture d'Evans

Evans donnait les patterns et la carte. Vernon ajoute trois choses opérationnelles :

1. **Le medium est un choix de relation.** OHS ne veut pas dire « exposer le modèle » ; ACL ne veut pas dire « wrapper un appel » ; PUBLISHED LANGUAGE ne veut pas dire « schéma XML ».
2. **La responsabilité est le critère de la duplication.** Identité : partageable car immuable. Attributs : copiables seulement si l'on accepte ordre, doublons et synchronisation.
3. **L'autonomie se construit, elle ne se déclare pas.** Timer, NAK, retry, tracker, idempotence, réenregistrement : ce sont des mécanismes nommés, chacun avec sa page et son coût.

La phrase qui résume le chapitre n'est pas une définition de pattern : « c'est intégrer avec un état d'esprit minimaliste » (p. 481).
