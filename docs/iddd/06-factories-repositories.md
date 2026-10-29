# Chapitres 11 et 12 — Factories et Repositories (p. 389-448)

Vernon ne réécrit pas Evans : il montre où les deux patterns se cassent en pratique. Sur la factory, il ajoute un site que le livre bleu laissait ouvert — la **factory method sur la racine d'agrégat** — et une justification que Evans n'avait pas développée : la **multi-tenance**. Créer un `CalendarEntry` sous le mauvais `TenantId` est une faute de sécurité, pas une maladresse de construction (p. 390). La factory devient donc un point de contrôle d'identité. Quand il n'y a pas d'hôte naturel, c'est un **service** qui devient factory, pour traduire les objets d'un autre contexte (p. 397-399).

Sur le repository, il ajoute une distinction que le livre bleu ne fait pas : **orienté collection** (on ajoute une fois, le suivi des changements est implicite) vs **orienté persistance** (on `save()` à chaque création et à chaque modification) (p. 402, 418). Il en tire des conséquences concrètes : le repository n'est pas une abstraction de la base, c'est un **mensonge utile** — une collection en mémoire — dont le prix se paie en performance, en sérialisation et en transactions. Et deux avertissements que le pattern seul ne donne pas : les transactions multi-agrégats qui passent en test peuvent échouer en production (p. 437), et les hiérarchies de types produisent des clients qui connaissent les sous-classes (p. 438-439).

---

## 1. Factory : ce que Vernon cherche à corriger (p. 389-391)

Le chapitre part de la motivation d'Evans — déplacer la création complexe, cacher les classes concrètes, créer l'agrégat entier en respectant ses invariants (p. 389) — puis introduit une nuance de statut :

> Un objet qui n'a que ce rôle « will not even be considered a first-class citizen of the model. It is only a Factory » (p. 390)

Trois situations, trois rôles :

| Situation | Ce qu'est la factory | Statut dans le modèle |
|---|---|---|
| Objet dédié à instancier un type d'agrégat | Factory autonome | Pas un citoyen de première classe (p. 390) |
| Racine qui produit un autre agrégat, ou ses parties internes | Factory method parmi les comportements de la racine | Le comportement principal reste celui de l'agrégat (p. 390) |
| Service qui traduit des objets d'un autre contexte | Factory sur service | Interface côté domaine, implémentation en infrastructure (p. 398) |

Vernon précise que ses agrégats ont « mostly non-complex construction » (p. 390). La factory n'est donc pas là pour simplifier un assemblage technique, mais pour **protéger un état correct** : la multi-tenance, l'association à la bonne racine, l'invariant « un forum fermé n'accueille pas de discussion ».

Sur l'Abstract Factory, il est délibérément sec : aucun exemple de hiérarchie de classes dans son domaine, et un renvoi au chapitre 12 — « be prepared for the potential for pain that could result » (p. 391). La factory de hiérarchie n'est pas interdite ; elle est signalée comme un engagement coûteux.

---

## 2. `Calendar.scheduleCalendarEntry()` — la factory qui garantit le tenant (p. 391-395)

Tableau 11.1 (p. 391) recense les sites : `Tenant.offerRegistrationInvitation()`, `provisionGroup()`, `provisionRole()`, `registerUser()` (Identity and Access) ; `Calendar.scheduleCalendarEntry()`, `Forum.startDiscussion()`, `Discussion.post()` (Collaboration) ; `Product.planBacklogItem()`, `scheduleRelease()`, `scheduleSprint()` (Agile PM).

### Le protocole client

Le client détient le `Calendar` (donc son `TenantId` et son `CalendarId`), demande un identifiant neuf au repository, et appelle la factory avec neuf paramètres :

```java
calendarEntry = calendar.scheduleCalendarEntry(
        calendarEntryRepository.nextIdentity(),
        new Owner("jdoe", "John Doe", "jdoe@lastnamedoe.org"),
        "Sprint Planning", "Plan sprint for first half of April 2012.",
        timeSpan, alarm, repetition, "Team Room", invitees);
calendarEntryRepository.add(calendarEntry);
```

Deux points de conception visibles dans le test (p. 392-393) : **l'identifiant vient du repository** (`nextIdentity()`, voir § 8), pas de la factory ; et **le client doit ajouter l'instance au repository** — « Failing to do so will release the new instance to be swept by the garbage collector » (p. 393). Une factory qui rend un agrégat non enregistré rend un objet condamné.

### Ce que la méthode garantit

Le constructeur de `CalendarEntry` exige 11 paramètres ; le client n'en fournit que 9 (p. 393, 395). Les deux paramètres soustraits — `Tenant` et `CalendarId` — sont injectés par la racine :

> « This is where we guarantee that CalendarEntry instances are created only for the correct Tenant and in association with the correct Calendar. » (p. 395)

C'est l'apport propre de Vernon : la factory sur racine est un **contrôle de cohérence référentielle**, pas une commodité d'écriture.

### Ce qu'elle coûte

Deux coûts nommés, pas cachés :

1. **Un aller-retour de persistance.** La factory étant une méthode d'instance, il faut d'abord charger le `Calendar` : « the Calendar will have to be acquired from its persistence store before it can be used » (p. 395). Le test le fait explicitement via `DomainRegistry.calendarRepository().add(calendar)`, puis la factory travaille sur l'instance.
2. **Un constructeur protégé.** `CalendarEntry` déclare son constructeur `protected` (p. 395), ce qui **force** le passage par la factory. C'est un choix de modèle : sans cela, un client pourrait contourner la garantie de tenant.

### Les gardes

La factory ne valide pas ses arguments : les value objects et le constructeur de `CalendarEntry` (et les setters qu'il auto-délègue) portent déjà les gardes (p. 394). Vernon ajoute qu'on *peut* en remettre une couche « if you'd like to be doubly cautious » (p. 394). La garde n'est donc pas déplacée : elle est **déléguée**, et la factory reste mince.

Le nom lui-même est un acte de modélisation. Les experts du domaine ont énoncé « Calendars schedule calendar entries » (p. 394) ; un constructeur public `new CalendarEntry(...)` n'aurait pas pu porter cette phrase.

---

## 3. `Forum.startDiscussion()` — la factory qui refuse (p. 395-397)

Même mécanique, un bénéfice supplémentaire : la factory **peut refuser**.

```java
public Discussion startDiscussion(
        DiscussionId aDiscussionId, Author anAuthor, String aSubject) {
    if (this.isClosed()) {
        throw new IllegalStateException("Forum is closed.");
    }
    Discussion discussion = new Discussion(
            this.tenant(), this.forumId(), aDiscussionId, anAuthor, aSubject);
    // publication de DiscussionStarted, puis retour
    return discussion;
}
```

Trois différences avec `Calendar` (p. 396) :

- **Une règle métier dans la factory** : un forum fermé ne crée pas de discussion. Ce n'est pas une garde technique, c'est une règle du domaine, et elle s'exprime au bon endroit.
- **Un invariant exprimé par le langage** : « Authors start discussions on forums » (p. 396). Le client écrit `agilePmForum.startDiscussion(...)`, pas `new Discussion(forum, ...)`.
- **Un ratio de paramètres plus favorable** : 3 fournis sur 5, le `Tenant` et le `ForumId` venant de la racine (p. 396).

Le motif est cumulatif : charger la racine, laisser la racine injecter son identité et son tenant, publier l'événement, rendre l'agrégat, laisser le client l'enregistrer.

---

## 4. Factory sur service : traduire, pas assembler (p. 397-400)

Cas différent : il n'y a pas d'hôte naturel dans le modèle local. `CollaboratorService` produit des `Author`, `Creator`, `Moderator`, `Owner`, `Participant` à partir d'un `Tenant` et d'une identité d'utilisateur (p. 397) :

```java
public interface CollaboratorService {
    public Author authorFrom(Tenant aTenant, String anIdentity);
    public Creator creatorFrom(Tenant aTenant, String anIdentity);
}
```

L'implémentation `UserRoleToCollaboratorService` vit dans la couche **infrastructure** (p. 398). Elle s'appuie sur `UserInRoleAdapter`, qui interroge l'Open Host Service du contexte Identity and Access et vérifie que l'utilisateur a bien le rôle demandé, puis sur `CollaboratorTranslator`, qui traduit la réponse de Published Language en objet local (p. 398-399).

Quatre apports, selon Vernon : un **changement de vocabulaire** — Collaboration ne parle pas d'« utilisateurs » mais d'auteurs, créateurs, modérateurs, propriétaires, participants (p. 398) ; une **séparation des cycles de vie** — « We've managed to separate the life cycles and conceptual terminologies from the two Bounded Contexts by means of a Service-Based Factory » (p. 399) ; une **frontière de complexité** — l'adaptateur communique, le traducteur traduit, la factory ne mélange ni les deux ni le modèle local (p. 399-400) ; et des **collaborateurs simples** — `Author` étend `Collaborator`, qui n'a que `emailAddress`, `identity`, `name`, et les sous-classes n'ajoutent que `equals`, `hashCode`, `toString` (p. 399).

Le service est donc une factory *de traduction*, et son lieu est l'infrastructure — pas le modèle. C'est le seul cas du chapitre où une factory n'est pas sur une racine.

---

## 5. Tableau — Factory : où la placer

| Situation | Emplacement | Page |
|---|---|---|
| Ajouter un `CalendarEntry` à un `Calendar` existant | Factory method sur la racine `Calendar`, constructeur de l'agrégat en `protected` | p. 391-395 |
| Ouvrir une `Discussion` dans un `Forum` | Factory method sur la racine `Forum`, avec règle « forum fermé » | p. 395-396 |
| Ajouter un `BacklogItem`, planifier une release ou un sprint | Factory method sur la racine `Product` | p. 391 |
| Créer un tenant, un groupe, un rôle, un utilisateur | Factory methods sur la racine `Tenant` | p. 391 |
| Produire un collaborateur à partir d'un utilisateur d'un autre contexte | Domain Service déclaré côté domaine, implémenté en infrastructure | p. 397-398 |
| Fournir commodément un `Set<Invitee>` complexe | Factory dédiée suggérée par Vernon, pas encore conçue par l'équipe | p. 395 |
| Créer des types concrets d'une hiérarchie selon des paramètres | Abstract Factory — aucun exemple dans le livre, avertissement explicite | p. 390-391 |
| Instancier un type d'agrégat, sans autre responsabilité | Factory autonome, hors du modèle au sens fort | p. 390 |

Règle de lecture : dès qu'un paramètre peut être **déduit de la racine** (tenant, identifiant parent), il ne doit pas être laissé au client.

---

## 6. Repository : définition et portée (p. 401-402)

Vernon reprend la définition d'Evans — « the illusion of an in-memory collection of all objects of that type », avec ajout, suppression et sélection par critères (p. 401) — puis pose la phrase qui commande tout le chapitre :

> « These collection-like objects are all about persistence. » (p. 401)

Et la portée, aussi stricte que chez Evans :

> « Strictly speaking, only Aggregates have Repositories. » (p. 402)

Conséquences immédiates :

- Un agrégat persistant a **un** repository ; la relation est généralement un-à-un (p. 401).
- Des types d'agrégats qui partagent une hiérarchie peuvent partager un repository : c'est l'exception, traitée au § 12 (p. 401).
- Si le contexte n'utilise pas d'agrégats, ou récupère les entités de façon ad hoc, le pattern est « less useful » — Vernon va jusqu'à écrire qu'on peut préférer s'en passer (p. 402). Ce n'est pas une obligation rituelle.
- Ceux qui n'utilisent que quelques patterns DDD « in a technical way » peuvent préférer un repository à un DAO ; d'autres préféreront la `Session` ou l'`Unit of Work` directement (p. 402). Le repository est un choix, pas un dogme.

Deux designs, et c'est la vraie contribution du chapitre :

| Design | Interface | Prérequis | Quand |
|---|---|---|---|
| Orienté collection | `add`, `addAll`, `remove`, `removeAll` — aucun `save` | Le mécanisme doit suivre implicitement les changements | ORM avec copy-on-read / copy-on-write (Hibernate, TopLink) |
| Orienté persistance | `save`, `saveAll`, `remove`, `removeAll` | Aucun suivi de changement | Data grid en mémoire, NoSQL clé-valeur |

---

## 7. Repository orienté collection (p. 402-407)

### Ce que « imiter une collection » veut dire

L'interface ne doit « hint in any way that there is an underlying persistence mechanism » (p. 402) : pas de `save`, `flush` ou `commit`. Le modèle à imiter n'est pas `Collection` mais **`Set`** (p. 403-404) : ajouter deux fois le même agrégat est un no-op — l'identité globale de la racine garantit l'unicité ; « you don't need to "re-save" modified objects already held by the Repository » (p. 404) ; on modifie en demandant à l'objet de changer d'état. L'exemple `CalendarRepository extends HashSet` (p. 404-405) est pédagogique : `rename()` modifie l'objet, une lecture ultérieure rend le nom changé, sans `save()`.

### Le prérequis technique

Le mécanisme doit **détecter les changements tout seul** (p. 406), par **copy-on-read** (copie au chargement, comparaison au commit) ou **copy-on-write** (proxy qui copie à la première invocation, suit les changements, marque *dirty*). TopLink fait variante de **copie explicite avant écriture** : le client signale son intention (`registerObject`), le clone n'est créé qu'alors (p. 407). Pour retrouver ce clone sans nommer la persistance, Vernon propose `editingCopy(Calendar)` ou `useEditingMode()` (p. 417) ; la seconde verrouille le repository en modification, ce qui correspond à l'usage réel : « either read-only or read for modification » (p. 417).

### Le prix

La copie implicite ajoute « gratuitous overhead, in both memory and execution » (p. 407). Sur un domaine à très haute performance avec beaucoup d'objets en mémoire, ce n'est pas neutre : mesurer, pas choisir par habitude.

---

## 8. Mise en œuvre Hibernate (p. 407-415)

### Où vivent l'interface et l'implémentation

L'**interface** va dans le même module (paquetage Java) que le type d'agrégat : `CalendarEntryRepository` avec `CalendarEntry` (p. 408). L'**implémentation** va ailleurs : sous-paquetage `impl` du module domaine, ou couche infrastructure — `com.saasovation.collaboration.infrastructure.persistence` (p. 410-411). Le second applique le Dependency Inversion Principle. C'est un bean Spring sans constructeur argumenté, avec un `SpringHibernateSessionProvider` injecté ; chaque méthode appelle `session()` pour obtenir la `Session` liée au thread (p. 411, 435-436).

### Ajouts et suppressions

`add()` et `addAll()` utilisent `session().saveOrUpdate()` : ajouter deux fois est un no-op, ce qui prolonge la sémantique `Set` (p. 413). `remove()` et `removeAll()` utilisent `delete()`.

Sur le type de retour, Vernon prend position : pas de `boolean`.

> « in some cases answering true to an add-type operation does not guarantee success » (p. 408)

Le `true` peut encore dépendre du commit. `void` est plus honnête.

`addAll()` / `removeAll()` sont une commodité, pas une politique. Les retirer ne peut pas empêcher un client de boucler sur `add()` ; l'interdire vraiment exigerait un repository par transaction, « a potentially costly proposal » (p. 408).

### Suppression physique ou logique

Certains agrégats ne doivent jamais être supprimés : raisons référentielles, historiques, légales (p. 408-409). Dans ce cas, soit on n'expose aucune méthode de suppression, soit on implémente `remove()` comme un passage à l'état *disabled* / *logically removed*. La règle implicite : une méthode publique sera utilisée ; si la suppression physique est interdite, ne l'exposez pas.

### Finders et identité

Trois finders typiques (p. 409) : par identité (`calendarEntryOfId`), par agrégat parent (`calendarEntriesOfCalendar`), par critère métier (`overlappingCalendarEntries`, sur un `TimeSpan`). Les implémentations Hibernate utilisent HQL et rendent un résultat unique ou une liste (p. 414-415).

`nextIdentity()` appartient au repository (p. 410) : c'est lui qui sait générer un identifiant unique — ici un `UUID` en majuscules (p. 415), parfois un `ObjectId` MongoDB (p. 427).

### Exceptions

Les exceptions Hibernate ne doivent pas fuir — « we want to insulate clients from all such details, including exceptions » (p. 413) :

```java
try { this.session().saveOrUpdate(aCalendarEntry); }
catch (ConstraintViolationException e) {
    throw new IllegalStateException("CalendarEntry is not unique.", e);
}
```

### Le cas un-à-un

`User` contient un `Person` en un-à-un. Hibernate ne cascade pas la suppression : il faut supprimer `Person` **puis** `User`, sinon la ligne `Person` est orpheline (p. 413-414). Vernon assume ce mapping pénible, implémenté exprès, et recommande en général « a constrained singular many-to-one unidirectional association » (p. 414). Il refuse les *ORM life cycle events* pour cascader : « I am a strong opponent of Aggregate-managed persistence » (p. 414). La persistance appartient au repository, pas à l'agrégat.

---

## 9. Repository orienté persistance (p. 418-430)

### Pourquoi basculer

Trois déclencheurs (p. 418) :

1. Le mécanisme ne détecte pas les changements — data fabric en mémoire, NoSQL clé-valeur. Il faut `save()` à chaque création **et** à chaque modification.
2. On prévoit de changer de mécanisme. Passer d'un ORM à un magasin clé-valeur obligerait à réécrire toute la couche application pour insérer des `save()` ; autant concevoir l'interface flexible tout de suite.
3. Le compromis inverse : avec un ORM, on risque d'**omettre** des `save()` nécessaires, et de ne le découvrir qu'après la disparition de l'`Unit of Work` (p. 418).

Le prix de la flexibilité est explicite : une interface orientée persistance expose `save`, donc la persistance, donc une partie du mensonge de la collection s'effondre.

### Coherence

`ProductRepository` gagne `save` / `saveAll` (p. 420). L'implémentation `CoherenceProductRepository` obtient un `NamedCache` par tenant, avec un namespace à trois niveaux — `agilepm` (contexte), `Product` (agrégat), `TenantId` (locataire) (p. 421-422) ; `save()` fait un `put(clé, produit)` et `saveAll()` regroupe dans un `HashMap` local puis un seul `putAll()`, parce que chaque `put()` est une requête réseau (p. 424) ; `removeAll()` boucle sur `remove()`, faute de suppression en lot dans `java.util.Map`, ce qui peut laisser la collection partiellement supprimée en cas de panne (p. 424) ; et `allProductsOfTenant()` n'a **aucune requête** à formuler, le cache étant déjà découpé par tenant (p. 425).

Avertissement de fond : un data fabric introduit la **distribution** dans le système, donc la sérialisation comme nouvelle force de conception (p. 419). La sérialisation Java standard est coûteuse en octets et lente ; elle limite aussi les clients à Java. Un format comme POF évite ces deux défauts (p. 419-420).

### MongoDB

Quatre besoins (p. 425-426) : un sérialiseur BSON, une identité générée par MongoDB, une référence au nœud/cluster, une collection par type d'agrégat.

`MongoProductRepository` étend `MongoRepository<Product>` et délègue à `BSONSerializer` (p. 426). Deux choix intéressants :

- **Accès direct aux champs**, sans getters/setters JavaBean — ce qui évite de pousser vers un *Anemic Domain Model* (p. 426).
- **Migration paresseuse** : un champ renommé (`description` → `summary`) est résolu par une table d'overrides à la désérialisation ; les documents jamais relus gardent l'ancien nom (p. 427). C'est un compromis assumé, pas une migration complète.

L'identité est un `ObjectId` converti en `ProductId`, puis remappé sur la clé `_id` à la sérialisation (p. 427-428). La collection est nommée `product` + identité du tenant, dans la base `agilepm` (p. 429).

---

## 10. Comportement additionnel : `size`, parties, *use case optimal query* (p. 430-432)

Trois ajouts légitimes, avec des limites nettes.

### `size()`

Compter les agrégats est un besoin courant. Plutôt que `count()`, Vernon conseille `size()`, qui imite `java.util.Collection` (p. 431) — une méthode triviale qui rend un entier.

### Requêtes sur les parties internes

On peut vouloir interroger les éléments internes d'un agrégat sans charger la racine — utile quand la collection interne est grande (p. 431) — mais « You wouldn't design a Repository to provide access to parts that the Aggregate Root would not otherwise allow access to » (p. 431). Donc : uniquement ce que la racine laisse déjà traverser, jamais comme raccourci de commodité, et seulement pour un problème de performance où la traversée serait un goulot. « Use with caution » (p. 432).

### *Use case optimal query*

Un cas d'usage peut composer des morceaux de plusieurs agrégats pour un écran. Plutôt que charger N agrégats et les assembler, on interroge la persistance et on remplit un **value object** dédié (p. 432). Un repository qui rend un value object n'est pas incongru : `size()` rend déjà un entier.

Le signal d'alarme est statistique : beaucoup de ces finders sur plusieurs repositories —

> « Repository masks Aggregate mis-design » (p. 432)

Soit les frontières d'agrégats sont mal jugées, soit il faut du CQRS (p. 432).

---

## 11. Transactions : où elles vivent (p. 432-437)

### La règle

> « The domain model and its encompassing Domain Layer is never the correct place to manage transactions. » (p. 432)

Raison : les opérations du modèle sont trop fines pour porter une transaction, et le modèle ne doit pas savoir qu'une transaction existe (p. 432-433).

### Le lieu

La couche **application**, via une Facade par grand groupe de cas d'usage, avec des méthodes grossières — une par flux (p. 433). La façade ouvre la transaction, agit comme client du modèle, commit ; en cas d'exception, rollback (p. 433). Déclaratif ou explicite, le schéma logique est le même.

Le point de câblage critique : les implémentations de repository doivent partager la **même** `Session` / `Unit of Work` que la transaction ouverte par l'application (p. 434). Sinon les modifications du domaine ne sont ni commitées ni annulées ensemble. Spring le fait par injection et par `ThreadLocal` (`SpringHibernateSessionProvider`, p. 435-436) ; les mêmes principes valent pour TopLink et JPA (p. 437).

### L'avertissement

> « what works well in development and test can fail severely in production because of concurrency issues » (p. 437)

Le péché n'est pas d'utiliser une transaction multi-agrégats : c'est de la **valider parce qu'elle passe en test**. Un test mono-thread ne prouve rien sur les frontières de consistance. Si l'on commence à committer plusieurs agrégats ensemble « parce que ça marche », il faut revenir à la conception des agrégats.

Note : pour Coherence et beaucoup de NoSQL, la gestion de transaction est absente ou non-ACID ; cet avertissement ne s'y applique pas tel quel (p. 432, note 5).

---

## 12. Hiérarchies de types (p. 437-440)

Vernon distingue deux usages de l'héritage, et n'en traite qu'un : le **Layer Supertype** pour tout le modèle (état et comportement communs) reste hors sujet (p. 438, note 7) ; seule compte la **hiérarchie métier** de peu de types, interchangeables, avec polymorphisme.

Pour une hiérarchie `ServiceProvider` → `WarbleServiceProvider`, `WonkleServiceProvider`, un **repository unique** est cohérent avec la substitution de Liskov : le client manipule `serviceProviderRepository.providerOf(id).scheduleService(...)` sans connaître la sous-classe (p. 438).

Mais le pattern se dégrade vite :

- Les finders rendent la **superclasse**. Si on les spécialise par type, le client doit savoir quel identifiant mène à quelle classe — sinon `ClassCastException` (p. 438-439).
- Encoder le type dans l'identité (discriminateur) déplace la résolution chez le client et le couple aux opérations distinctes : `if (id.identifiesWarble()) ... else if (id.identifiesWonkle()) ...` (p. 439). Si c'est la norme et non l'exception, c'est un code smell.
- Arbitrage : **peu** de sous-classes → repositories séparés ; **beaucoup** réellement interchangeables → repository commun (p. 439).
- Meilleure sortie : un **Standard Type** porté comme propriété de l'agrégat, pas dans l'identité, avec un `scheduleService()` qui dispatche en interne (p. 439-440). Le type peut lui-même être un State. Une alternative : des interfaces de rôle (`SchedulableService`) implémentées par plusieurs agrégats (p. 440).

La leçon est la même que pour la factory de hiérarchie (p. 391) : l'héritage est un engagement, et le repository en révèle le coût côté client.

---

## 13. Repository vs DAO — la distinction que Vernon énonce (p. 440-441)

Le point de départ est une réfutation : un ORM est lui aussi une abstraction sur la persistance, et pourtant —

> « an object-relational mapping tool also provides an abstraction over a persistence mechanism, but it is neither a Repository nor a DAO » (p. 440)

Donc « abstraction sur la persistance » ne suffit pas à définir le pattern. Il faut regarder **ce que l'interface exprime**.

La différence tient en une phrase :

> « a DAO is expressed in terms of database tables, providing CRUD interfaces to them » (p. 441)

Le repository, lui, s'exprime en termes d'**agrégats** et se comporte comme une **collection d'objets**. Le contraste, ligne à ligne :

| | DAO | Repository |
|---|---|---|
| Unité de l'interface | Table, ligne, colonne | Agrégat, racine |
| Vocabulaire | CRUD (`create`, `read`, `update`, `delete`) | Collection (`add`, `remove`, `find`) ou persistance (`save`) |
| Granularité | Fine, peut atteindre les parties d'un agrégat | Grossière, une racine à la fois |
| Patterns associés (Fowler) | Table Module, Table Data Gateway, Active Record — plutôt Transaction Script | Repository, Data Mapper — plutôt domaine riche |
| Effet sur le modèle | Risque d'anémie, logique qui migre dans les requêtes | Garde le modèle comme modèle |

Vernon en tire une conséquence pratique : un DAO permet du CRUD fin sur ce qui devrait être interne à un agrégat, et c'est précisément ce qu'il faut éviter — « you want the Aggregate itself to manage its business logic and other internals and keep everyone else out » (p. 441).

Sur les stored procedures, il est nuancé : une Function/Entry Processor de data grid écrite en Java, dans l'Ubiquitous Language, n'est pas disruptive — seule change la localisation d'exécution ; l'usage prolifique de procédures stockées l'est, parce que le langage est mal compris par l'équipe et que le code est « safely » caché — l'inverse du but du DDD (p. 441).

Conclusion opérationnelle :

> « design your Repositories with a collection orientation rather than a data access orientation » (p. 441)

C'est-à-dire : partir du modèle et de ses agrégats, pas des tables. Un repository orienté persistance reste un repository s'il expose des agrégats, pas des lignes.

---

## 14. Tester un repository (p. 441-447)

Deux tests différents, deux stratégies différentes (p. 441-442) :

| Ce qu'on teste | Implémentation à utiliser |
|---|---|
| Le repository lui-même (le mapping, les finders) | L'implémentation de production, obligatoirement |
| Le code client qui utilise le repository | Production **ou** en mémoire |

« For the first kind of test you must use the full production-quality implementations. Otherwise you won't know if your production code will work » (p. 442).

### Tester l'implémentation de production

Le test Coherence (p. 442-443) :

- `setUp()` crée le repository et un `TenantId` factice ;
- `tearDown()` supprime **tous** les produits du cache — étape critique : sans elle, les instances persistent entre tests et faussent les comptages (p. 443) ;
- un test sauvegarde un produit, le relit par `productOfId`, et compare tenant, identifiant, nom, description ;
- un test sauvegarde trois produits via `saveAll`, les relit un par un, puis vérifie que `allProductsOfTenant` en rend trois (p. 443-445). Une collection rendue n'est jamais `null`, même vide.

### Tester avec une implémentation en mémoire

Quand l'infrastructure est lente, indisponible, ou que le schéma n'existe pas encore (p. 445). Le principe est simple : un `HashMap` avec l'identité globale en clé, l'agrégat en valeur. `InMemoryProductRepository` fait cela en quelques lignes (p. 445-446).

Le seul cas non trivial est le finder par identité : après `get(productId)`, il faut vérifier que le `TenantId` du produit correspond au tenant demandé, sinon rendre `null` (p. 446). C'est le rappel que la multi-tenance fait partie du contrat, pas seulement du stockage.

Le test en mémoire est une copie quasi identique du test Coherence : seule la ligne `setUp()` change (p. 447). C'est un signe de bonne interface — le test client ne dépend pas du mécanisme.

Deux usages avancés : **finders complexes**, en pré-remplissant le repository dans `setUp()` avec les instances qui satisferont la recherche et en faisant rendre au finder exactement ces instances ; et **comptage des `save()`**, en implémentant `save()` comme un compteur d'invocations, puis en vérifiant après le test que le client a sauvegardé le nombre de fois requis (p. 447). C'est un moyen direct de tester l'exhaustivité des `save()` d'une interface orientée persistance — et cela répond au risque d'omission signalé p. 418.

---

## 15. Tableau — Repository : ce qu'il fait / ne fait pas

| Fait | Page | Ne fait pas | Page |
|---|---|---|---|
| Donne l'illusion d'une collection en mémoire d'agrégats | p. 401 | N'expose le stockage, le SQL ou le mapping | p. 402 |
| Ajoute, retire, retrouve par identité | p. 403-404 | N'ajoute deux fois le même agrégat (sémantique `Set`) | p. 404 |
| Suit les modifications sans `save` (orienté collection) | p. 404 | N'exige de `save` que si le mécanisme ne suit rien (orienté persistance) | p. 418 |
| Exige `save()` à chaque création et modification (orienté persistance) | p. 418 | Ne devine pas les changements quand le store ne les suit pas | p. 418 |
| Génère un identifiant via `nextIdentity()` | p. 410 | Ne laisse pas le client fabriquer l'identité d'un agrégat persisté | p. 410 |
| Rend des agrégats pleinement instanciés | p. 401 | Ne rend pas les parties internes que la racine interdit | p. 431 |
| Peut rendre un value object (`size()`, *use case optimal query*) | p. 431-432 | Ne devient pas un assembleur de vues à finders multiples | p. 432 |
| Partage un repository pour des types interchangeables (LSP) | p. 438 | N'impose un repository par sous-classe quand l'échange est réel | p. 439 |
| S'insère dans une transaction ouverte par l'application | p. 434 | Ne gère pas la transaction lui-même | p. 432 |

---

## 16. Tableau — Avertissements de persistance

| Avertissement | Conséquence | Page |
|---|---|---|
| Créer un agrégat sans l'ajouter au repository | L'instance est ramassée par le GC, jamais persistée | p. 393 |
| `add()` retournant `boolean` | Le `true` ne garantit pas le commit ; `void` est plus honnête | p. 408 |
| `addAll`/`removeAll` comme politique | La règle n'est pas applicative : un client peut boucler sur `add()` | p. 408 |
| Suppression physique alors que la suppression est interdite | Perte de données référentielles, historiques ou légales | p. 409 |
| Un-à-un bidirectionnel sans cascade explicite | Ligne interne orpheline en base | p. 413-414 |
| Cascade par *ORM life cycle events* | Persistance pilotée par l'agrégat ; pratique que Vernon refuse | p. 414 |
| Data fabric sans sérialisation compacte | Coût en octets, lenteur, clients limités à Java | p. 419-420 |
| `removeAll` sur Coherence en cas de panne | Suppression partielle de la collection | p. 424 |
| Migration de champ BSON non relue | Les documents jamais réécrits gardent l'ancien nom de champ | p. 427 |
| Finder spécialisé par sous-classe | `ClassCastException` ou finder sans résultat | p. 438-439 |
| Type encodé dans l'identité | Le client résout le type et se couple aux opérations distinctes | p. 439 |
| Nombre élevé de *use case optimal queries* | « Repository masks Aggregate mis-design » ; envisager CQRS | p. 432 |
| Finder sur parties internes par commodité | Violation du contrat d'agrégat | p. 431 |
| Logique métier en procédure stockée | Code hors du Ubiquitous Language et hors de la vue de l'équipe | p. 441 |
| Transaction multi-agrégats validée en test | Échec sévère en production sous concurrence | p. 437 |

---

## Signaux d'alerte

- Un agrégat créé par `new` directement dans la couche application, avec un `TenantId` fourni à la main.
- Un constructeur d'agrégat public alors qu'une factory sur la racine existe.
- Une factory qui rend un agrégat sans que personne ne l'ajoute au repository.
- Une factory sur racine appelée dans une boucle, sans cache de la racine : un chargement par élément.
- Un repository avec `save()` **et** une interface qui se dit « collection » : le mensonge n'est plus tenu.
- Un `save()` après chaque setter, ou un `save()` dans une boucle sur des agrégats différents.
- Un `boolean` retourné par `add()`, ou un `Optional` qui masque l'absence de commit.
- Une méthode de repository qui rend une entité **interne** à un agrégat.
- Un finder `warbleOf(id)` / `wonkleOf(id)` : la hiérarchie fuit dans l'interface.
- Un `count()` sur chaque repository, ou des finders « pour l'écran » disséminés.
- Une transaction ouverte dans un agrégat, un `@Transactional` sur une entité, un `commit()` dans un domaine.
- Un test de repository qui ne nettoie pas le store entre deux exécutions : les comptages deviennent faux.
- Une implémentation en mémoire qui ne vérifie pas le tenant dans `productOfId()`.

## Ce que le livre interdit

- **Gérer les transactions dans le domaine.** « The domain model and its encompassing Domain Layer is never the correct place to manage transactions » (p. 432). La transaction appartient à la façade applicative.
- **Un repository pour autre chose qu'un agrégat.** « Strictly speaking, only Aggregates have Repositories » (p. 402). Les entités internes s'atteignent par traversée.
- **Exposer les parties internes d'un agrégat par le repository.** Si la racine ne l'autorise pas en navigation, le repository ne doit pas le permettre (p. 431).
- **Laisser un agrégat piloter sa persistance.** « DDD experts avoid Aggregate-managed persistence as a rule of thumb » (p. 414). Pas de cascade par événements de cycle de vie ORM.
- **Accepter deux fois le même agrégat dans un repository orienté collection.** La sémantique est celle d'un `Set` : le second ajout est un no-op (p. 404).
- **« Re-sauver » un objet modifié déjà détenu par un repository orienté collection.** C'est le mécanisme qui suit les changements (p. 404).
- **Exposer des exceptions du framework de persistance.** Elles sont traduites à la frontière du repository (p. 413).
- **Faire du CRUD fin sur les parties d'un agrégat.** C'est le propre du DAO, et c'est à éviter dans un modèle riche (p. 441).
- **Mettre la logique métier dans une procédure stockée** quand aucune exigence non fonctionnelle ne l'impose (p. 441).
- **Valider une frontière de transaction multi-agrégats sur la seule foi d'un test.** Le test ne reproduit pas la concurrence de production (p. 437).

Ce que le livre n'interdit pas, et qu'il faut lire comme une nuance : un repository orienté persistance reste légitime ; un repository peut rendre un value object ; une fonction de data grid exécutée dans le store n'est pas une trahison ; et si le contexte n'utilise pas d'agrégats, on peut se passer de repositories (p. 402, 418, 431-432, 441).
