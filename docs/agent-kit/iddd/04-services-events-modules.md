# Chapitres 7 à 9 — Services, Domain Events, Modules (p. 265-346)

Trois chapitres qui traitent de ce qui **n'est pas un objet** : une opération qui ne va ni à une ENTITY ni à un VALUE OBJECT (SERVICE), un fait passé qui n'a pas de porteur naturel (DOMAIN EVENT), un contenant qui n'est pas un concept du domaine (MODULE). Vernon y transforme des patterns d'Evans en décisions opératoires.

Ce que ces chapitres ajoutent à Evans :

- **SERVICE** : Evans donnait trois critères ; Vernon ajoute le **test de refus** (quand ne pas en faire), le traitement de la *Separated Interface*, la place de l'implémentation, et la mise en garde contre la mini-couche qui produit un **Anemic Domain Model**.
- **DOMAIN EVENT** : « aucune définition formelle des Domain Events » chez Evans (p. 285). Le pattern est détaillé après la publication du livre (p. 285), et Vernon l'installe comme **building block à part entière** : nom au passé, horodatage, immuabilité, publication, store, transport, déduplication. C'est le seul des trois sans pattern nommé correspondant chez Evans.
- **MODULE** : Evans posait la cohésion conceptuelle ; Vernon descend au **nommage physique** (`com.org.context.domain.model.aggregate`) et pose une règle d'arbitrage : **MODULE avant BOUNDED CONTEXT** quand la linguistique est floue.

Fil conducteur : les DOMAIN EVENTS rendent la règle « un seul AGGREGATE modifié par transaction » tenable à l'échelle (p. 287). Sans eux, SERVICE et MODULE restent des questions de style ; avec eux, ils deviennent une architecture.

> **Note sur la source.** Les pages de fin de chapitre sont présentes dans le fichier de référence (p. 284, 332 et 346) : leurs *Wrap-Up* sont résumés ci-dessous. La page 346 est blanche dans l'édition (« This page intentionally left blank »), il n'y a rien à en tirer.

---

## 1. SERVICE — l'opération qui n'a pas de porteur

**Définition opératoire** : « une opération sans état qui accomplit une tâche propre au domaine » (p. 265).

**Signal d'apparition** : l'opération « semble déplacée » comme méthode d'un AGGREGATE ou d'un VALUE OBJECT (p. 265). Le réflexe courant — une méthode `static` sur la racine d'agrégat — est traité comme un **code smell** : il indique généralement qu'il faut un SERVICE (p. 265).

### 1.1 Ce qu'un SERVICE n'est pas

| Ce n'est pas | Pourquoi | Page |
|---|---|---|
| Un service SOA | Grain grossier, RPC ou middleware, accessible à distance, transactionnel lourd. « Aucun de ceux-là n'est un Domain Service » | 267 |
| Un Application Service | L'Application Service ne porte pas la logique métier ; il est le **client naturel** du Domain Service | 267 |
| Une opération forcément distante | Un Domain Service peut être **client** d'un RPC d'un autre contexte, mais ne fournit pas l'interface RPC | 267 n.1 |
| Un substitut à un comportement d'ENTITÉ | Si l'opération peut vivre sur l'objet sans gêne, le SERVICE est un détour | 265, 268 |

### 1.2 Le test « avez-vous vraiment besoin d'un service ? »

Trois usages légitimes, énoncés par Vernon (p. 268) :

1. **Accomplir un processus métier significatif.**
2. **Transformer un objet du domaine** d'une composition en une autre.
3. **Calculer une Value** exigeant l'entrée de plus d'un objet du domaine.

Le troisième cas est très fréquent : l'opération « devient simplement maladroite » sur une ENTITY ou un VALUE donnée (p. 268). Conditions cumulatives : **sans état**, interface exprimée dans l'**UBIQUITOUS LANGUAGE** du BOUNDED CONTEXT (p. 268).

**Le contre-test, par l'exemple.** Authentifier un utilisateur : l'opération exige que le tenant soit actif, que le mot de passe soit chiffré, et que l'utilisateur soit activé (p. 268-270). Si le client doit :

- trouver le `User`,
- appeler `isAuthentic()`,
- charger le `Tenant`,
- tester `isActive()`,
- faire chiffrer le mot de passe,

alors le client comprend le domaine à la place du modèle (p. 269-271). « La connaissance purement métier ne doit jamais fuir vers les clients » (p. 271).

**Test de décision** :

| Question | Réponse | Page |
|---|---|---|
| L'opération tient-elle dans une méthode d'ENTITÉ sans devenir bizarre ? | Garder la méthode | 265 |
| Faut-il coordonner plusieurs AGGREGATES ou plusieurs VALUE OBJECTS ? | SERVICE | 268 |
| Le client doit-il ordonner des vérifications métier pour réussir ? | SERVICE : le modèle est incomplet | 269-271 |
| Le SERVICE ne ferait que déléguer à une seule ENTITY ? | Pas de SERVICE | 267-268 |
| Toute la logique du domaine part en SERVICES ? | Anemic Domain Model : arrêter | 268 |

**Garde-fou** : ne pas faire du SERVICE la « silver bullet ». L'usage excessif produit un **Anemic Domain Model**, où la logique vit dans les services au lieu d'être répartie dans les ENTITIES et VALUE OBJECTS (p. 268).

### 1.3 Modélisation : l'exemple d'authentification

- **Une seule opération** : `authenticate(tenantId, username, password)` (p. 272).
- **Retour** : `UserDescriptor`, VALUE OBJECT petit et sûr, sérialisable, adapté à une session web ; il ne porte que l'email, le tenant et le username (p. 272).
- **Place de l'interface** : dans le même MODULE que les AGGREGATES d'identité (`Tenant`, `User`, `Group`), parce que le service **est un concept d'identité** (p. 272-273).
- **Place de l'implémentation** : peut vivre dans la couche Infrastructure (`DefaultEncryptionAuthenticationService`) sous Dependency Inversion ou Hexagonal (p. 273).

**Séquence d'implémentation** (p. 273-274) :

1. gardes sur les paramètres nuls ;
2. chargement du `Tenant`, arrêt s'il n'existe pas ou n'est pas actif ;
3. chiffrement du mot de passe clair ;
4. chargement du `User` par tenant + username + mot de passe chiffré (le repository filtre sur les trois) ;
5. vérification que l'utilisateur est activé, dérivation du `UserDescriptor`, retour `null` en cas d'échec **normal** (pas d'exception métier).

Le service absorbe donc quatre règles que le client aurait dû connaître. C'est le critère : **ce que le client n'a plus besoin de savoir**.

### 1.4 Une Separated Interface est-elle nécessaire ?

| Situation | Verdict | Page |
|---|---|---|
| Une seule implémentation, aucun besoin technique | **Non** — une classe simple suffit | 275 |
| Plusieurs implémentations prévues (standards de sécurité par tenant) | Oui, mais pas encore | 275 |
| Implémentation technique (chiffrement, intégration) | Oui : interface au domaine, classe en infrastructure | 276 |
| Service de calcul pur, toujours exécuté pareil | Non : « les calculs sont toujours effectués de la même façon » | 277 |
| Objectif de découplage du client | DI, factory ou paramètres suffisent | 276-277 |

**Le nom de l'implémentation est un diagnostic** : `AuthenticationServiceImpl` est « un très bon indice que vous n'avez pas besoin d'une Separated Interface », ou que le nom est à revoir (p. 276). Nommer par **spécialité**, pas par suffixe : la spécialité prouve qu'elle existe dans le domaine (p. 276).

**Conséquences de la séparation** :

- Interface et implémentation dans le même paquet fabriquent de gros paquets, mal découpés au regard des objectifs des MODULES (p. 276).
- La testabilité ne dépend pas de l'interface : injection, **Service Factory**, ou passage en paramètres (p. 276-277). `DomainRegistry` sert de factory dans les exemples, « sans indiquer de préférence » ; le code publié privilégie les constructeurs ou les paramètres de méthode (p. 277).

### 1.5 Processus de calcul

`BusinessPriorityCalculator` (p. 277-279) :

- reçoit un `Tenant` et un `ProductId` ;
- demande au repository les **backlog items ouverts** — statut `Planned`, `Scheduled` ou `Committed`, jamais `Done` ni `Removed` (p. 279) ;
- itère sur les `BusinessPriorityRatings` (bénéfice, pénalité, coût, risque) ;
- construit un `BusinessPriorityTotals`, dont `totalValue` **dérive** de `benefit + penalty`.

Deux règles nettes :

- Un SERVICE du domaine peut utiliser les REPOSITORIES ; un AGGREGATE, non (p. 279).
- Le calcul, même trivial, reste de la **logique métier** : il ne migre pas dans l'Application Service (p. 279). L'Application Service (`ProductService`) n'est que le **client** du calculateur (p. 280).

### 1.6 Services de transformation

Les implémentations les plus techniques — intégration, adaptation, traduction entre contextes — vivent en **Infrastructure** (p. 280). Vernon renvoie les interfaces, classes, Adapters et traducteurs au chapitre 13. Retenir : un service de transformation n'est pas un service de domaine par nature ; c'est son **interface** qui l'est.

### 1.7 La mini-couche de services de domaine

- Créer une couche de services au-dessus des ENTITIES et VALUE OBJECTS suit « le chemin précaire du Anemic Domain Model » (p. 281).
- Ce n'est pourtant pas interdit : dans **Identity and Access**, la mini-couche aide réellement (p. 281).
- Frontière à ne jamais franchir : **transactions et sécurité** sont des préoccupations applicatives, traitées dans les Application Services (p. 281).

### 1.8 Tests

- Les tests de service doivent refléter **l'usage du modèle par un client**, pas seulement la correction informatique (p. 281).
- Quatre scénarios (p. 281-283) : succès → `UserDescriptor` non nul et champs conformes ; tenant inconnu, username invalide, mauvais mot de passe → `null`.
- Le repository de test peut être complet, en mémoire ou mocké ; s'il est complet, la transaction doit être annulée en fin de test (p. 282).
- Aveu méthodologique : « le test-first n'est pas une nécessité absolue », même s'il limite la qualité du travail de modélisation (p. 281).

### 1.9 L'échec est-il une exception ? (p. 284)

Le détail qui tranche : dans tous les scénarios d'échec, le `UserDescriptor` revient à `null`. Ce n'est pas une négligence — c'est un **contrat rendu visible au client**, qui sait exactement quoi attendre quand l'utilisateur n'est pas authentifié.

La règle derrière : **échouer l'authentification n'est pas une erreur exceptionnelle, c'est une possibilité normale du domaine** (p. 284). Si elle était tenue pour exceptionnelle, le Service lèverait une `AuthenticationFailedException`. Choisir `null` ou une exception, c'est décider si l'échec appartient au flot normal ou au flot dégradé — et cette décision se documente dans le test.

Vernon laisse deux scénarios explicitement non écrits : le `Tenant` inactif et l'`User` désactivé (p. 284).

### 1.10 Wrap-Up du chapitre (p. 284)

Six acquis, dans l'ordre où ils se tiennent :

1. **Reconnaître un besoin légitime de Service** est la condition pour ne pas les suremployer — la compétence est dans le refus, pas dans la création.
2. **L'abus de Domain Services produit un Anemic Domain Model**, anti-pattern nommé.
3. Les **étapes de mise en œuvre** d'un Service suivent une pratique générale, pas une intuition.
4. La *Separated Interface* a des **plus et des moins** : elle isole, elle ajoute aussi une indirection à maintenir.
5. Un **calcul complet** du contexte *Agile Project Management* sert d'exemple filé.
6. Les **tests** montrent l'usage du modèle par un client, pas seulement sa correction.

L'annonce du chapitre suivant nomme le DOMAIN EVENT comme « l'un des outils tactiques les plus récents » du DDD (p. 284) — c'est la charnière du livre.

---

## 2. DOMAIN EVENT — le fait passé comme objet

**Définition contemporaine** : « quelque chose est arrivé dont les experts du domaine se soucient » (p. 286). L'événement est un **objet du domaine à part entière**, représentation de ce qui s'est produit (p. 286).

### 2.1 Quand et pourquoi

**Écouter les phrases** des experts (p. 286) :

- « Quand… »
- « Si cela arrive… »
- « Informez-moi si… », « Notifiez-moi si… »
- « Une occurrence de… »

Ce n'est pas la notification qui constitue l'événement : c'est le **fait** dont quelqu'un veut être informé (p. 286). Les experts peuvent aussi hiérarchiser : « si ceci arrive, ce n'est pas important ; si cela arrive, ça l'est » (p. 286).

**Quatre motivations** :

| Motivation | Effet | Page |
|---|---|---|
| Consistance éventuelle | Supprime le besoin de transactions globales (2PC) et respecte la règle d'un seul AGGREGATE par transaction | 287 |
| Intégration entre contextes | Les événements traversent les BOUNDED CONTEXTS, pas seulement le modèle local | 302 |
| Remplacement des batchs | Chaque occurrence capturée évite les requêtes complexes de rattrapage ; le traitement s'étale en courtes séquences | 288 |
| Traçabilité et analyse | L'historique des commandes devient exploitable | 307-308 |

**Limite** : tous les résultats de commande ne méritent pas un événement. Savoir **ignorer** les faits sans importance est aussi important que savoir les nommer (p. 288). L'Event Sourcing rend légitimement les événements plus prolifiques que ce que les experts exigent (p. 288).

### 2.2 Modélisation : le nom au passé

Le nom dérive de la **commande** qui a réussi (p. 289) :

| Commande | Événement |
|---|---|
| `BacklogItem#commitTo(Sprint)` | `BacklogItemCommitted` |
| — | `BacklogItemCommittedToSprint` (acceptable, plus verbeux) |

Pourquoi le nom court suffit : dans l'UBIQUITOUS LANGUAGE de Scrum, un backlog item n'est jamais « commité » ailleurs que dans un sprint (p. 289). Le nom doit dire le passé : « il n'a pas lieu maintenant : il a eu lieu auparavant » (p. 289).

**Propriétés** (p. 289-291) :

- `occurredOn` : horodatage obligatoire, imposé par l'interface `DomainEvent` (p. 290) ;
- l'identité de l'AGGREGATE sur lequel l'événement a eu lieu, et les identités des agrégats impliqués — ici `SprintId`, parce que l'exigence dit que le sprint doit être notifié (p. 291) ;
- les paramètres de la commande utiles et l'état résultant, s'il aide les abonnés ;
- `TenantId`, même s'il n'était pas un paramètre de commande, parce que la multitenance l'exige localement **et** à distance (p. 291).

**Comportement** : un événement est **immuable** ; constructeur à initialisation complète, accesseurs en lecture seule (p. 291). Toute opération supplémentaire doit être **sans effet de bord**, pour protéger cette immuabilité (p. 294).

### 2.3 Caractéristiques empruntées à l'AGGREGATE

Un événement peut être créé **à la demande directe d'un client**, sans résulter d'un comportement d'agrégat (p. 294). Il est alors modélisé comme un AGGREGATE :

| Emprunt | Conséquence | Page |
|---|---|---|
| Frontière et REPOSITORY propre | L'événement est retrouvé par requête, comme une racine | 294 |
| Interdiction de suppression | Il représente un fait passé : le repository refuse le retrait | 294 |
| Identité générée | Recommandée pour survivre aux changements de forme | 295 |
| `equals()` / `hashCode()` | Requis quand il est un AGGREGATE persisté | 296 |

**Identité : deux régimes.**

- *Event_value* : l'identité peut être portée par les propriétés — type, identités d'agrégats, horodatage (p. 295).
- *Event_aggregate* : identité unique générée, ou identité nécessaire à la comparaison, ou publication hors du contexte local (p. 295-296).

**Pourquoi une identité unique hors du contexte local** : un message peut être livré plusieurs fois si l'émetteur tombe avant confirmation (p. 296). L'identité permet aux abonnés distants de **dédupliquer** (p. 296). Le middleware peut fournir cet identifiant dans l'en-tête ; sinon l'émetteur l'assigne (p. 296).

### 2.4 Publication depuis le modèle

**Interdit fondateur** : ne jamais exposer le modèle à une infrastructure de messaging ; elle vit en Infrastructure et le modèle ne s'y couple pas (p. 296).

**Mécanisme retenu** : un Observer léger, appelé **Publish-Subscribe** (p. 296). Propriétés :

- pas de réseau ; abonnés et éditeur dans le **même processus**, sur le **même thread** ;
- notification **synchrone**, un abonné après l'autre, tous dans la **même transaction**, contrôlée par l'Application Service (p. 296).

**Publisher** (p. 297-299) :

| Élément | Rôle |
|---|---|
| `DomainEventPublisher` | Vit dans un MODULE du modèle sans modéliser le domaine ; simple service rendu aux AGGREGATES |
| Liste d'abonnés `ThreadLocal` | Un jeu d'abonnés par thread de requête |
| Indicateur `publishing` | Empêche la publication imbriquée et l'ajout d'abonnés pendant la diffusion |
| `reset()` | Purge les abonnés d'une requête précédente sur un thread recyclé |
| Filtre `subscribedToEventType()` | Un abonné qui répond `DomainEvent.class` reçoit **tous** les événements |
| `handleEvent()` | Remise effective |

`reset()` est appelé par un filtre web à l'entrée de chaque requête (p. 299). Sans lui, un thread de pool conserverait les abonnés de la requête précédente.

**Subscribers** (p. 300-302) :

- Ce sont **généralement les Application Services**, parfois les Domain Services (p. 300). Ils s'inscrivent avant d'exécuter le comportement qui publie, sur le même thread (p. 300-301).
- Un abonné peut envoyer un email, stocker l'événement, ou le transmettre au messaging (p. 301).
- Pour le stockage et la transmission, préférer **un seul composant spécialisé** plutôt qu'un Application Service par cas d'usage (p. 301).

**Règle d'or du handler** : l'Application Service contrôle la transaction ; la notification ne doit pas servir à modifier un **second** AGGREGATE (p. 302). La consistance des autres agrégats passe par l'asynchrone (p. 302).

**Portée** : un événement est un concept **domain-wide**, pas limité à un BOUNDED CONTEXT ; le contrat de publication doit pouvoir couvrir l'entreprise entière (p. 302).

#### Parcours complet d'un Domain Event

1. Un AGGREGATE exécute une commande et **crée** l'événement (nom au passé, `occurredOn`, immuable).
2. Il **publie** via `DomainEventPublisher` ; les abonnés locaux sont notifiés **synchroniquement**, dans la même transaction.
3. Un abonné (souvent un aspect sur les Application Services) **stocke** l'événement dans l'**Event Store**, dans la même transaction locale que le modèle.
4. Un **forwarder** lit les événements non publiés et fabrique des `Notification` / `NotificationLog`.
5. **Deux voies** : ressource REST interrogée par polling, ou message poussé sur un exchange de middleware.
6. L'abonné distant **déduplique** (identité de message ou dernière notification appliquée) et exécute un comportement **idempotent** sur son propre modèle, dans sa propre transaction.
7. L'Event Store peut ensuite servir à reconstituer les agrégats (Event Sourcing), à analyser, ou à annuler des blocs de changements.

### 2.5 Diffusion vers les contextes distants

Le mécanisme léger s'arrête à la frontière du processus. Au-delà, il faut un **mécanisme d'entreprise** : ActiveMQ, RabbitMQ, Akka, NServiceBus, MassTransit, produits commerciaux, ou des ressources REST maison (p. 303). Tous relèvent du Publish-Subscribe, avec des compromis différents selon budget, goût, exigences fonctionnelles et non fonctionnelles (p. 303).

**Consistance de l'infrastructure de messaging.** Deux magasins doivent rester **toujours** cohérents : celui du modèle et celui du messaging (p. 303). Trois façons (p. 304) :

| Mécanisme | Avantage | Coût | Page |
|---|---|---|---|
| Magasin partagé | Transaction locale unique, bonnes performances | Les tables du messaging vivent dans la même base/schéma que le modèle ; parfois impossible | 304 |
| Transaction globale XA / 2PC | Sépare les deux magasins | Support spécial, coût et performances médiocres, compatibilité incertaine | 304 |
| **Event Store** dans le magasin du modèle | Cohérence modèle/événements garantie en transaction locale ; flux REST possible ; store du messaging privé | Forwarder à développer ; clients tenus de dédupliquer | 304 |

Vernon choisit la troisième, sans nier la valeur des autres (p. 304).

**Autonomie des services.** Un *autonomous service* est un service métier à gros grain, largement indépendant, avec éventuellement plusieurs points d'entrée techniques (p. 305). L'indépendance s'obtient en **évitant les RPC in-band** : un RPC indisponible ou lent fait échouer l'appelant, et le risque se multiplie avec le nombre de dépendances (p. 305).

- Le messaging asynchrone remplace l'appel direct (p. 305).
- On n'exécute pas une copie de l'objet distant : on exécute un comportement qui donne **son sens local** à l'événement (p. 305).
- Les données copiées se limitent à quelques identités ; « bien conçus, les Events ne transportent presque jamais des objets entiers » (p. 305).
- Si l'événement ne porte pas assez d'information pour un abonné, il faut **changer le contrat** : nouvelle version ou événement différent (p. 305).

**Quand le RPC reste nécessaire** : système legacy qui n'expose que cela ; traduction de concepts étrangers si difficile que l'extrapolation depuis plusieurs événements devient plus complexe que l'appel (p. 305-306). « Ne pas céder au RPC trop facilement » ; sinon, assumer le RPC ou faire simplifier le modèle distant (p. 306).

**Tolérance à la latence** (p. 306-307) :

- La question n'est pas « est-ce cohérent ? » mais « **combien de temps** l'incohérence est-elle acceptable ? ».
- Les experts du domaine sont les mieux placés pour répondre (p. 306).
- « Plusieurs secondes, minutes, heures ou même jours entre états cohérents sont souvent tolérables » (p. 306).
- Test utile : comment le métier fonctionnait-il **avant l'informatique** ? Le papier n'est jamais immédiatement cohérent (p. 306).
- Exemple `TeamActivityApproved` : l'activité est approuvée des semaines avant son début ; un délai de quelques heures, ou de quelques secondes en régime normal, est acceptable (p. 306-307).
- Certains services exigent un débit élevé : les tolérances maximales doivent être **connues**, et l'architecture doit les tenir, voire les dépasser ; haute disponibilité et scalabilité se conçoivent (p. 307).

### 2.6 Event Store

Six bénéfices (p. 307-308) :

1. **File de publication** vers le messaging : usage principal du livre.
2. **Flux REST** de notifications pour clients à polling.
3. **Historique** de chaque commande exécutée : aide au diagnostic. « Un Event Store n'est pas qu'un journal d'audit » — un audit log ne porte pas le résultat complet de chaque commande (p. 307).
4. **Tendances, prévisions, analytique** : sans store dès le départ, l'historique manque quand le besoin apparaît.
5. **Reconstitution d'agrégat** (Event Sourcing) : appliquer les événements en ordre chronologique, avec snapshots par blocs (par exemple 100).
6. **Annulation de blocs** de changements : retirer, marquer obsolète, patcher ou insérer des événements.

**Implémentation** (p. 308-310) :

- Un **aspect** intercepte toutes les méthodes des Application Services et s'abonne à **tous** les événements (`DomainEvent.class`).
- `EventStore.append()` sérialise l'événement, crée un `StoredEvent`, et le sauvegarde.
- `StoredEvent` porte : corps sérialisé, identifiant séquentiel auto-généré, horodatage, nom du type concret.
- La sérialisation d'exemple est du JSON ; la table réserve beaucoup de place au corps.

L'Event Store ne remplace ni le modèle ni le messaging : il **découple** la durabilité du fait et sa diffusion.

### 2.7 Styles de transfert

Deux styles pour rendre les événements stockés disponibles (p. 312) :

**A. Ressources REST de notification** (pull) :

- Le producteur ne maintient **aucun abonné** ; rien n'est poussé (p. 313).
- Le client fait `GET` sur une URI connue et récupère le **current log**, plafonné à 20 notifications (p. 313).
- Le client interprète chaque événement selon son type, le traduit dans son contexte, charge ses agrégats et exécute ses commandes (p. 313).
- **Ordre chronologique obligatoire** : appliquer un événement récent avant un ancien produit des bugs (p. 313).
- Le current log contient au plus 19 notifications ; à 20, il est archivé (p. 313).
- Un **archived log** est immuable : même contenu à chaque requête ; les événements déjà ajoutés ne changent jamais (p. 313-314).
- Le client suit lui-même la **dernière notification appliquée** ; la responsabilité est chez le client, pas chez le serveur (p. 314).
- Navigation par liens hypermédia `rel=self`, `rel=previous`, `rel=next` (p. 314-315).
- L'URI du current log couvre la plage **complète** (61-80) même s'il ne contient que 61-65 : la ressource doit rester stable pour le cache (p. 315).
- Cache : current log `max-age=60`, archived `max-age=3600` ; le client peut utiliser le `max-age` comme seuil de sommeil (p. 316).

**Quand REST convient** : beaucoup de consommateurs intéressés par les mêmes événements d'un producteur unique — c'est du Publish-Subscribe en modèle *pull* (p. 312).

**Quand REST échoue** : un ou quelques consommateurs doivent tirer de plusieurs producteurs une séquence ordonnée de tâches. C'est une **Queue** ; le polling n'y est pas adapté (p. 312-313).

**B. Middleware de messaging** (push) :

- RabbitMQ, exchange de type *fanout* (p. 317).
- Séquence exigée (p. 317) :
  1. requêter les événements non publiés sur cet exchange, triés par identité croissante ;
  2. les envoyer un par un ;
  3. quand le middleware confirme, marquer l'événement comme publié sur cet exchange.
- On n'attend **pas** l'accusé de réception des abonnés : ils peuvent être arrêtés ; chacun traite dans son propre temps (p. 317).
- Le middleware garantit la livraison, pas l'unicité (p. 317, 329).

### 2.8 Implémentation

**NotificationService** est un **Application Service** (p. 318-319) :

- il gère la portée transactionnelle dans sa propre source de données ;
- il affirme que la notification est une **préoccupation applicative**, même si les événements naissent dans le modèle ;
- une seule implémentation, donc pas de Separated Interface (p. 318).

| Méthode | Rôle | Page |
|---|---|---|
| `currentNotificationLog()` | Calcule l'identifiant du log courant, puis le construit | 319-320 |
| `notificationLog(id)` | Reconstruit un log archivé à partir de sa plage | 319-320 |
| `publishNotifications()` | Publie les notifications non encore émises | 319, 324 |

**NotificationLogId et calcul du courant** (p. 320-321) :

- l'identifiant encode une plage `low,high`, par exemple `21,40` ;
- le courant se calcule par `count % 20` ; un reste nul vaut 20 ;
- `low = count - reste + 1`, `high = low + 19` : on génère un identifiant complet même si le log n'est pas plein ;
- un log est archivé si `high < count`.

**Construction** : `findNotificationLog()` lit les `StoredEvent` entre les bornes, fabrique les `Notification` (type simple, identifiant, horodatage, événement désérialisé), et renseigne les liens self/next/previous ainsi que l'indicateur d'archive (p. 321-322). Aucune `Notification` ni aucun log n'est persisté : ils sont **fabriqués à la demande**, d'où l'importance du cache (p. 322).

**Publication par messages** (p. 324-328) :

| Composant | Rôle |
|---|---|
| `PublishedMessageTracker` | Application, pas domaine : identité, type de topic/exchange, dernier `StoredEvent` publié |
| `listUnpublishedNotifications()` | `allStoredEventsSince(dernierId)` → événements d'identifiant supérieur |
| `MessageParameters` | Type, identifiant de notification utilisé comme ID de message, horodatage |
| `MessageProducer` | Envoi sur l'exchange fanout |
| `TimerMBean` + `NotificationListener` | Déclenchement récurrent de `publishNotifications()` |

Détails qui comptent :

- Les paramètres du message permettent à l'abonné de connaître type, identifiant et date **sans parser** le corps JSON (p. 327).
- Le producteur n'est pas conservé ouvert : la connexion est rétablie à chaque publication pour éviter un éditeur définitivement inopérant ; surveiller le coût si la reconnexion devient un goulot (p. 327-328).
- Le timer survit aux exceptions : l'administration corrige l'infrastructure, la publication reprend (p. 328).

**Déduplication** (p. 329-331) :

- Causes : abonné qui tombe avant acquittement ; publication depuis l'Event Store sans magasin partagé ni XA (p. 329).
- Scénario type : trois notifications envoyées, le broker les reçoit, le service tombe avant de committer le tracker, la reprise renvoie les trois (p. 329-330).
- Solution 1 : rendre l'**opération du modèle** idempotente. Souvent difficile, impraticable ou impossible ; faire porter l'idempotence par l'événement est aussi risqué (p. 330).
- Solution 2 : rendre le **récepteur** idempotent — il refuse un message déjà traité (p. 330).
- Vérifier d'abord si le middleware fournit la fonction ; sinon, tracer le topic et l'identifiant unique de chaque message traité (p. 330).
- Ce tracking n'appartient **pas** au modèle : c'est un contournement technique (p. 330-331).
- Ne pas se contenter de stocker le dernier identifiant : les messages peuvent arriver **hors ordre** ; une requête « id inférieur au dernier » ignorerait des messages valides, et les entrées obsolètes doivent être nettoyées (p. 331).
- En REST, la déduplication est simple : retenir la dernière notification appliquée, les logs étant en ordre décroissant (p. 331).
- Dans les deux cas, le tracking doit être **committé avec** les changements du modèle local (p. 331).

### 2.9 Tableau — un DOMAIN EVENT bien formé

| Caractéristique | Règle | Page |
|---|---|---|
| Nom | Au **passé**, dérivé de la commande qui a réussi | 289 |
| Langage | Termes de l'UBIQUITOUS LANGUAGE du contexte d'origine | 289 |
| Horodatage | `occurredOn()` obligatoire, contrat de l'interface `DomainEvent` | 290 |
| Propriétés | Identités des agrégats concernés + paramètres utiles + état résultant utile | 290-291 |
| Multitenance | `TenantId` présent même hors paramètres de commande | 291 |
| Immuabilité | Constructeur à état complet, accesseurs en lecture seule | 291 |
| Comportements | Sans effet de bord, jamais de mutation | 294 |
| Enrichissement | État supplémentaire si l'abonné en a besoin, pour éviter la requête retour | 293-294 |
| Identité | Par propriétés par défaut ; générée si AGGREGATE ou comparaison | 295 |
| Égalité | `equals()` / `hashCode()` si le contexte local les utilise, ou si AGGREGATE persisté | 296 |
| Publication distante | Identité unique de message pour la déduplication | 296 |
| Portée | Concept **domain-wide**, pas seulement local | 302 |
| Charge utile | État limité, jamais l'objet entier | 305 |
| Suppression | Un Event-AGGREGATE ne peut être supprimé de son repository | 294 |

### 2.10 Tableau — les deux voies de publication distante

| Mécanisme | Garantie | Coût | Page |
|---|---|---|---|
| **Ressources REST de notification** (pull) | Logs archivés immuables ; ordre décroissant par identité ; le client applique dans l'ordre chronologique et reprend à la dernière notification appliquée | Trafic de polling (mitigé par cache), navigation entre logs, suivi de la dernière notification appliquée côté client | 312-316 |
| **Middleware de messaging** (push, exchange fanout) | Livraison garantie par le broker ; publication triée par identité croissante ; pas d'attente d'accusé | Middleware à exploiter, tracker de publication, déduplication côté abonné, reconnexions, messages hors ordre | 317, 324-331 |
| *RPC synchrone* (voie refusée par défaut) | Réponse immédiate ou échec de l'appelant | Couplage temporel ; le risque se multiplie avec chaque dépendance ; réservé au legacy ou aux traductions impossibles | 305-306 |

### 2.12 Wrap-Up du chapitre (p. 332)

Quatre acquis, qui recouvrent exactement les décisions du chapitre :

1. **Qui publie, qui s'abonne** — la carte des composants se dessine avant le code.
2. **Pourquoi et comment développer un Event Store**, et comment il s'utilise (p. 316-323).
3. **Deux voies de publication hors du Bounded Context** : notification REST et middleware de messaging — la seconde étant celle qui porte les garanties (p. 324-331).
4. **Dédupliquer les messages** dans les systèmes abonnés : la livraison est au moins une fois, l'idempotence est le prix (p. 329-331).

---

## 3. MODULE — le contenant nommé

**Définition** : « conteneurs nommés de classes fortement cohésives » (p. 333). Java les appelle paquetages, C# namespaces, Ruby modules (p. 333).

### 3.1 Concevoir avec des modules

- Le but est un **faible couplage entre classes de modules différents** (p. 333).
- Le nom est une **facette de l'UBIQUITOUS LANGUAGE** : « Choisissez des MODULES qui racontent l'histoire du système » (p. 334).
- Les MODULES sont des « citoyens de première classe du modèle », à nommer avec autant de soin que les ENTITIES, VALUE OBJECTS, SERVICES et EVENTS (p. 335).
- Renommer hardiment ; placer les concepts neufs dans le module que l'insight contemporain appelle (p. 335).

**Règles du tableau 9.1** (p. 334-335) :

| Règle | Justification |
|---|---|
| Concevoir selon les concepts, pas selon les types | Un module pour un ou quelques AGGREGATES cohésifs, ne serait-ce que par référence |
| Nommer selon l'UBIQUITOUS LANGUAGE | Objectif de base du DDD, et conséquence naturelle d'une pensée par concepts |
| **Ne pas** découper mécaniquement par pattern | Tous les AGGREGATES ici, tous les SERVICES là, toutes les FACTORIES ailleurs : cela rate le point du DDD et bride la créativité |
| Couplage faible | Mêmes bénéfices que pour les classes ; facilite le refactoring et le découpage OSGi/Jigsaw |
| Dépendances **acycliques** entre modules pairs | Rendre la dépendance unidirectionnelle : `product` dépend de `team`, l'inverse est faux |
| Assouplir entre parent et enfant | La circularité est tolérable quand le parent crée l'enfant et que l'enfant référence le parent, ne serait-ce que par identité |

**Métaphore de la cuisine** (p. 335) : un tiroir où couteaux, tournevis et marteaux sont mêlés est inutilisable ; on organise par usage — couverts ensemble, outils ensemble — jamais par propriété mécanique (« tout ce qui est solide ici, tout ce qui est fragile là »). Un module `placesettings` contient `Fork`, `Spoon`, `Knife` et même `Serviette` ; des modules `pronged`, `scooping`, `blunt` n'aideraient personne (p. 336).

**Ne pas figer** : un MODULE n'est pas un concept statique ; si les concepts changent de forme ou de nom, les modules doivent être créés, renommés, supprimés (p. 335). La douleur du refactoring est moindre que celle des modules mal nommés (p. 335).

**Modularité de déploiement** : les bundles OSGi et les modules Jigsaw sont un autre niveau — emballer des segments cohésifs en unités versionnées. Ils complètent les MODULES DDD : ce sont les modules DDD bien découplés qui rendent l'emballage possible (p. 336).

### 3.2 Conventions de nommage de base

- Hiérarchie séparée par des points (p. 336-337).
- Racine = organisation + nom de domaine Internet **inversé** : `com.saasovation` en Java, `SaaSOvation` en C# (p. 337).
- Une racine unique évite les collisions avec les modules tiers (p. 337).
- Rester cohérent avec la convention déjà adoptée par l'organisation (p. 337).

### 3.3 Conventions pour le modèle

| Niveau | Forme | Commentaire | Page |
|---|---|---|---|
| Contexte | `com.saasovation.identityaccess` | Nom du BOUNDED CONTEXT, pas le nom exact complet | 337 |
| Couche | `...identityaccess.domain` | Compatible Layers et Hexagonal | 337-338 |
| Modèle | `...domain.model` | Interfaces réutilisables et classes abstraites | 338 |
| Agrégat | `...domain.model.product.backlogitem` | Un module par agrégat ou groupe cohésif | 340-341 |
| Services (option) | `...domain.service` | Pair de `domain.model` ; risque d'Anemic Domain Model | 339 |

**Noms rejetés** :

- `identityandaccess`, `agileprojectmanagement` : exacts, mais bruit inutile (p. 337).
- `idovation`, `collabovation`, `projectovation` : noms de marque, sans corrélation avec le contexte, et obsolètes au premier changement marketing (p. 337-338).

**Pourquoi `domain.model` plutôt que `domain.<concept>`** : nous ne développons pas un domaine — c'est un savoir-faire métier — mais un **modèle** de ce domaine (p. 340). Supprimer le niveau `model` économise une ligne, mais interdit proprement un `domain.service` plus tard (p. 339).

Contenu typique de `domain.model` (p. 338) : `ConcurrencySafeEntity`, `DomainEvent`, `DomainEventPublisher`, `DomainEventSubscriber`, `DomainRegistry`, `Entity`, `IdentifiedDomainObject`, `IdentifiedValueObject`.

### 3.4 Modules du contexte Agile Project Management

Trois modules de premier niveau : `tenant`, `team`, `product` (p. 340-341).

| Module | Contenu | Dépendances | Page |
|---|---|---|---|
| `tenant` | `TenantId` (VALUE OBJECT) | Aucune : tous dépendent de lui, il ne dépend de personne | 340 |
| `team` | `MemberService` + `ProductOwner`, `Team`, `TeamMember` | `TenantId` ; `MemberService` est la façade d'une ACL vers Identity and Access | 340-341 |
| `product` | `Product` + enfants `backlogitem`, `release`, `sprint` | `TenantId`, `TeamId` ; `ProductId` en relation bidirectionnelle avec les enfants | 341-342 |

**Détails qui décident du découpage** :

- `Team` détient un `ProductOwner` et une collection de `TeamMember`, tous créés par `MemberService` (p. 340).
- `MemberService` synchronise en arrière-plan, hors requête utilisateur, de façon proactive et finalement cohérente ; il met à jour noms et emails (p. 340-341).
- Les quatre agrégats Scrum — `Product`, `BacklogItem`, `Release`, `Sprint` — auraient pu tenir dans `product`. Non : avec les entités internes (`ProductBacklogItem`, `Task`, `ScheduledBacklogItem`, `CommittedBacklogItem`), les VALUE OBJECTS et les événements, on approche **60 classes et interfaces** (p. 341).
- Choix assumé : « l'organisation plutôt que le couplage entre MODULES » (p. 341).
- La dépendance `BacklogItem → ProductId` semble acyclique, mais `Product` est la **FACTORY** de `BacklogItem`, `Release` et `Sprint` : la dépendance est bidirectionnelle. Comme ce sont des modules **enfants** de `product`, la règle est assouplie (p. 341-342).
- Alternative écartée : un type `Identity` générique pour tout découpler. Le gain de couplage ouvrirait des bugs d'indistinction entre identités (p. 342).

### 3.5 Modules des autres couches

| Couche | Modules | Règle | Page |
|---|---|---|---|
| Interface (REST) | `...resources`, `...resources.view` | Les ressources ne produisent que des représentations neutres (XML, JSON, HTML) ; la mise en page vient d'un autre canal | 343 |
| Application | `...application.team`, `.product`, `.tenant` | Un module par type de service **si cela aide** ; sinon tout dans `application` | 344 |
| Domaine | `...domain.model.*` | Voir ci-dessus | 338-341 |
| Infrastructure | Non détaillé ici | Services techniques, adapters, messaging | 273, 280 |

- Un fournisseur de ressources peut servir plusieurs URI : le sous-découpage attend l'inventaire réel (p. 344).
- Identity and Access laisse ses quelques Application Services dans le module principal ; au-delà d'une demi-douzaine, modulariser (p. 344).

### 3.6 Module avant Bounded Context

- Quand la terminologie est **floue** et qu'on ne sait pas si une frontière contextuelle s'impose, garder ensemble et séparer par le **MODULE**, frontière plus fine (p. 344).
- Cela ne signifie pas renoncer aux BOUNDED CONTEXTS : les frontières sont justifiées quand la linguistique l'exige (p. 344).
- « Un BOUNDED CONTEXT n'est pas un substitut aux MODULES » (p. 344).
- Usage : modulariser les objets cohésifs, séparer les autres (p. 344).

### 3.7 Tableau — conventions de nommage

| Règle | Contre-exemple | Page |
|---|---|---|
| Racine = organisation + domaine inversé | Pas de racine propre : collisions avec les modules tiers | 337 |
| Segment 2 = nom du BOUNDED CONTEXT | `identityandaccess` : exact mais bruyant | 337 |
| Jamais un nom de marque | `idovation`, `collabovation`, `projectovation` | 337-338 |
| Qualifier de couche explicite | `com.saasovation.agilepm.product` : couche invisible | 337-338 |
| `domain.model` comme module terminal du modèle | `domain.product` : niveau perdu, `domain.service` impossible plus tard | 339-340 |
| Un module par agrégat ou groupe cohésif | 60 classes dans `product` : désorganisation perçue | 341 |
| Découper par concept, pas par pattern | `model.aggregates`, `model.services`, `model.factories` | 334 |
| Dépendances acycliques entre pairs | `team` qui dépendrait de `product` en retour | 334, 340 |
| Circularité tolérée parent/enfant | Interdire `product` ↔ `backlogitem` alors que `Product` fabrique `BacklogItem` | 341-342 |
| `domain.service` seulement si justifié | Mini-couche systématique : Anemic Domain Model | 339 |
| UI : ressources et vue séparées | Mise en page dans les ressources REST | 343 |
| Application : module par type de service si utile | Un module par classe, ou tout en vrac quand ils sont nombreux | 344 |

---

## Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| Une méthode métier « ne sait pas où aller » | Indice d'un SERVICE, surtout si on la rend `static` sur l'agrégat | 265 |
| Un AGGREGATE appelle un REPOSITORY | Pratique non recommandée ; le service, lui, peut le faire | 266, 279 |
| Tous les calculs vivent dans des services | Anemic Domain Model | 268 |
| Le client enchaîne les vérifications métier | Connaissance métier qui fuit hors du modèle | 270-271 |
| Une implémentation nommée `XxxImpl` | Soit la Separated Interface est inutile, soit le nom est mauvais | 276 |
| Un Domain Service gère transactions ou sécurité | Mauvais étage : ce sont des préoccupations applicatives | 281 |
| Un événement nommé au présent ou comme une commande | Le nom doit dire le fait accompli | 289 |
| Un événement transporte l'objet entier | Erreur de modélisation ; les contextes se recopient au lieu de se traduire | 305 |
| Un handler modifie un second AGGREGATE | Viole la règle d'un agrégat par transaction | 302 |
| Un abonné recharge l'agrégat source pour tout savoir | Enrichir l'événement | 293-294 |
| Modèle et messaging sans cohérence garantie | États incorrects dans un ou plusieurs modèles | 303 |
| Publication sans déduplication | Doublons dès qu'un acquittement échoue | 329-331 |
| L'Event Store sert seulement d'audit log | Il manque le résultat complet de chaque commande et les usages analytiques | 307 |
| Modules découpés par type de pattern | La créativité de modélisation s'éteint | 334 |
| Un module nommé d'après la marque | Nom sans lien avec le contexte, obsolète au premier changement | 337 |
| Un BOUNDED CONTEXT créé parce que le vocabulaire est flou | Essayer d'abord un MODULE | 344 |
| Le dernier message traité suffit à dédupliquer | Faux : les messages peuvent arriver hors ordre | 331 |

## Ce que le livre interdit

- **Faire d'un SERVICE la solution par défaut** : l'usage excessif produit un Anemic Domain Model (p. 268).
- **Mettre la logique métier dans un Application Service** : elle appartient au Domain Service ou au modèle (p. 267, 279).
- **Appeler un REPOSITORY depuis un AGGREGATE** : le service peut, l'agrégat non (p. 266, 279).
- **Laisser le client orchestrer les règles** : charger le tenant, tester son état, chiffrer le mot de passe (p. 271).
- **Nommer une implémentation par suffixe `Impl`** par réflexe (p. 276).
- **Exposer le modèle à un middleware** : il ne s'y couple jamais explicitement (p. 296).
- **Modifier un second AGGREGATE dans le handler d'un événement** (p. 302).
- **Publier sans garantie de cohérence** entre le magasin du modèle et celui du messaging (p. 303-304).
- **Faire porter l'objet entier par un événement** : le contrat doit porter du sens, pas une copie (p. 305).
- **Confondre Event Store et journal d'audit** (p. 307).
- **Traiter le polling REST comme une file** : il ne tient pas l'ordre d'une Queue (p. 312-313).
- **Ne tracer que le dernier message traité** en messaging (p. 331).
- **Découper les modules par type de composant** : tous les agrégats ici, tous les services là (p. 334).
- **Figer les modules** : ils se renomment et se suppriment avec les concepts (p. 335).
- **Utiliser un BOUNDED CONTEXT comme substitut aux MODULES** (p. 344).
