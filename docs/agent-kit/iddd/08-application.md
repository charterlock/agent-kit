# Chapitre 14 — Application (p. 509-538)

Un modèle de domaine vit au cœur d'une application, mais il n'est pas toute l'application. Autour de lui : une interface qui donne à voir et à agir, des services applicatifs qui coordonnent des cas d'usage, une infrastructure qui fournit les capacités techniques. Le chapitre tranche la frontière entre ces compartiments — et cette frontière n'est pas une frontière de couches au sens strict, encore moins un choix d'architecture. C'est une frontière de **responsabilité** : ce qui décide appartient au domaine ; ce qui orchestre, autorise et découple appartient à l'application ; ce qui affiche et capture le geste appartient à l'interface ; ce qui parle à la base, à la file ou au serveur de mail appartient à l'infrastructure.

> « A domain model often lives at the heart of an application. » (p. 509)

Vernon refuse d'imposer une architecture. La figure 14.1 « purposely adheres to no typical architecture » (p. 510) : elle montre seulement quatre zones de préoccupation et un principe de dépendance — l'infrastructure implémente les abstractions de l'interface, des services applicatifs et du modèle, jamais l'inverse. Le terme *layer* est conservé comme **lieu conceptuel**, pas comme engagement architectural : « It is difficult not to use the term layer » (p. 511), mais les services applicatifs peuvent tout aussi bien être un anneau, un hexagone ou une capsule sur un bus.

Le chapitre répond à cinq questions pratiques : comment rendre les objets du domaine sans livrer leur structure ; comment écrire un service applicatif qui ne vole pas la logique du modèle ; comment découpler la sortie et servir des clients hétérogènes ; comment composer plusieurs modèles ; comment brancher l'infrastructure. Il ne traite pas le modèle lui-même, renvoyé au reste du livre (p. 511).

> Note d'extraction : la page 538 (*Wrap-Up*) est présente dans le fichier de référence et résumée en fin de chapitre ; aucune lacune de texte.

---

## 1. Ce que le chapitre appelle « application » (p. 509-511)

**Définition opératoire** : « the finest set of components that are assembled to interact with and support a Core Domain model » (p. 510). Quatre compartiments, variables selon l'architecture :

| Compartiment | Rôle dans la définition | Page |
|---|---|---|
| Modèle de domaine | Cœur métier, invariants, concepts | 510 |
| Interface utilisateur | Présente le modèle, capture les gestes | 510 |
| Services applicatifs | Coordonnent les tâches des cas d'usage, les transactions, la sécurité | 509-510 |
| Infrastructure | Fournit les capacités techniques (conteneur, persistance, messagerie, base) | 509 |

**Application, système, service métier.** Vernon emploie les trois termes « somewhat interchangeably » (p. 510) et refuse de théoriser le moment où une application devient un système. Une application qui dépend d'autres applications ou services par intégration peut être appelée système ; un service métier à de nombreux points d'entrée techniques aussi. L'intérêt de ce flou assumé : parler des responsabilités communes sans décréter une ontologie inutile. À retenir pour la revue : ne pas fonder une décision de découpage sur cette distinction lexicale, qui n'est pas normative.

**Une API est une interface utilisateur.** Quand une application ouvre ses services par programme, l'interface s'élargit à une API ; elle n'est pas destinée à l'humain et relève du chapitre 13 sur l'intégration. Le chapitre 14 traite des interfaces humaines, généralement graphiques (p. 510).

**La règle qui structure tout le chapitre** est énoncée au moment des services applicatifs, mais vaut pour chaque section :

> « Keep Application Services thin, using them only to coordinate tasks on the model. » (p. 521)

Autrement dit : le chapitre ne dit pas « mettez le code ailleurs » ; il dit **quel ailleurs**. Toute logique métier — décision, invariant, processus significatif — reste dans les agrégats, les Value Objects ou les Domain Services. L'application orchestre ; elle ne décide pas.

---

## 2. Interface utilisateur : rendre le domaine sans le livrer (p. 512-521)

Vernon range les interfaces humaines en trois catégories, « in order of heaviness factors, not popularity » (p. 512) : Web request-response (Struts, Spring MVC, ASP.NET), RIA Web (DHTML/Ajax, GWT, YUI, Ext JS, Flex, Silverlight), clients natifs (Swing, SWT, WPF), ces derniers pouvant n'être qu'un client HTTP. Les frameworks n'ont pas d'intérêt théorique ici. Deux questions prioritaires les traversent toutes : « How do we render domain objects onto the glass? And how do we communicate user gestures back to the model? » (p. 512).

### 2.1 Le problème réel : une vue, plusieurs agrégats, une seule mutation (p. 512-513)

L'interface a besoin de **plus de données que la tâche immédiate** : informations de contexte pour décider, options de sélection. Elle rend donc souvent les propriétés de plusieurs instances d'agrégats. Pourtant, dans la majorité des cas, l'utilisateur accomplit une tâche qui modifie **un seul** agrégat d'un seul type (p. 512-513, figure 14.2).

Ce déséquilibre entre lecture large et écriture étroite est la source de toutes les options qui suivent. Il ne faut pas le confondre avec une invitation à élargir les agrégats : la frontière transactionnelle reste celle du chapitre 10. L'interface lit large ; la transaction écrit étroit.

### 2.2 Data Transfer Object (p. 513-514)

**Mécanisme.** Le DTO contient « the entire number of attributes that need to be displayed in a view » (p. 513). Le service applicatif lit les agrégats via les repositories, puis délègue à un **DTO Assembler** le soin de mapper les attributs. L'interface lit chaque attribut du DTO et le rend. Lectures et écritures passent par les repositories.

**Avantages.** Le DTO résout les collections lazily-loaded, parce que l'assembleur accède directement à toutes les parties des agrégats nécessaires. Il résout aussi la séparation physique : on sérialise le DTO sur le tier métier, on le transmet, on le désérialise sur le tier de présentation (p. 513).

**Piège.** Le pattern est né pour une présentation **distante**. Si le tier de présentation ne l'est pas, il produit souvent de la complexité accidentelle — YAGNI —, des classes qui ressemblent aux objets du domaine sans être eux, et des objets supplémentaires potentiellement gros, gérés par la JVM (p. 514).

> « If your presentation tier is not remote, this pattern many times leads to accidental complexity » (p. 514)

**Conséquence pour le modèle.** Les agrégats doivent être conçus pour que les assembleurs puissent interroger les données nécessaires, sans révéler leur forme interne. Laisser un client naviguer profondément dans un agrégat le couple à une implémentation précise (p. 514). C'est exactement le problème que la section suivante attaque.

### 2.3 Mediator : publier l'état interne sans publier la structure (p. 514-515)

**Mécanisme.** L'agrégat publie son état via une interface **Mediator** (double-dispatch, callback). Le client implémente l'interface et passe sa référence à l'agrégat en argument ; l'agrégat fait un double-dispatch vers le médiateur. Exemple : `provideBacklogItemInterest(BacklogItemInterest)` informe identifiant de tenant, de produit, de backlog item, story, summary, type ; `provideTasksInterest(TasksInterest)` publie le nombre de tâches et leur détail (p. 514-515).

**Règle de conception.** « The trick is to not wed the Mediator's interface to any sort of view specification » (p. 514) : l'interface reste centrée sur les **états de l'agrégat** qui intéressent le rendu, pas sur un écran particulier. Les divers *interest providers* peuvent être des classes séparées, comme les validateurs d'entités.

**Controverse assumée.** « Some will consider this approach completely outside the responsibility of an Aggregate » (p. 515) ; d'autres y voient une extension naturelle d'un modèle bien conçu. Vernon ne tranche pas : c'est un trade-off d'équipe. Le risque est la dérive : si l'interface Mediator se met à suivre les maquettes, l'agrégat devient un composant de présentation.

### 2.4 Domain Payload Object (p. 515-516)

**Mécanisme.** Le DPO est l'alternative quand les DTO sont inutiles. Il contient des **références à des agrégats entiers**, pas des attributs. Le service applicatif lit les agrégats via les repositories, instancie le DPO, y place les références ; la présentation demande au DPO les références, puis demande aux agrégats leurs attributs affichables (p. 515). Il tire parti d'une architecture mono-JVM, où les agrégats déjà chargés peuvent être réutilisés.

**Avantages.** Le DPO est plus simple à concevoir, a une empreinte mémoire plus faible, et exploite des agrégats déjà chargés en mémoire. Il déplace des clusters d'agrégats entre tiers ou couches logiques via un simple conteneur (p. 515).

**Pièges.** Deux, tous deux structurels :

1. Le DPO exige quand même de lire l'état des agrégats. Pour éviter de coupler l'interface au modèle, réutiliser le Mediator, le double-dispatch ou une interface de requête sur la racine (p. 516).
2. Les objets et collections lazily-loaded ne sont **pas** résolus par la simple collecte de références. Or la transaction, même en lecture seule, est généralement validée à la fin de la méthode du service applicatif : « any presentation component that references unresolved lazy-loaded objects will cause an exception » (p. 516).

**Correctifs.** Chargement eager, ou **Domain Dependency Resolver** : une Strategy par flux de cas d'usage, qui force l'accès à toutes les propriétés lazily-loaded consommées par ce flux, **avant** le commit et le retour du DPO. La Strategy peut être codée à la main ou utiliser un petit langage d'expression pour naviguer par introspection/réflexion — la réflexion atteint les attributs cachés, mais personnaliser les requêtes en eager reste souvent préférable (p. 516).

**Note d'exploitation.** Le recours à Open Session In View pour garder la session ouverte jusqu'à la vue est explicitement écarté : « I consider OSIV harmful » (p. 516, note 3), avec la réserve YMMV.

### 2.5 Représentations d'état pour les clients REST (p. 516-517)

Si l'application expose des ressources REST, elle doit produire des représentations d'état. La règle est nette : « It is very important to create representations that are based on use case, not on Aggregate instances » (p. 516). Motivation proche des DTO — eux aussi ajustés au cas d'usage —, mais il faut peut-être voir l'ensemble des ressources comme un **modèle à part** : View Model ou Presentation Model (p. 516-517).

> « Resist the temptation to produce representations that are a one-to-one reflection of your domain model Aggregate states » (p. 517)

Le reflet un-pour-un, éventuellement avec des liens vers l'état plus profond, oblige les clients à comprendre le modèle de domaine et les subtilités de ses transitions ; l'abstraction est perdue. La représentation doit dire ce que le cas d'usage a besoin de savoir, pas ce que l'agrégat contient.

### 2.6 Use case optimal repository queries (p. 517)

**Mécanisme.** Au lieu de lire plusieurs agrégats entiers puis de les composer en DTO ou DPO, le repository expose des *finders* qui composent un objet sur mesure, superset d'un ou plusieurs agrégats. La requête place dynamiquement les résultats dans un **Value Object** conçu pour le cas d'usage ; la vue le consomme directement (p. 517).

**Pourquoi un Value Object et pas un DTO.** « You design a Value Object, not a DTO, because the query is domain specific, not application specific » (p. 517). Le critère n'est pas le transport, c'est la nature de la connaissance : la requête exprime une question du domaine.

**Rapport à CQRS.** Motivations similaires, mais le finder interroge le store unifié via le Repository, pas une base de lecture séparée en SQL brut. Les trade-offs sont renvoyés au chapitre 12. Avertissement : « once you start to go down this use case optimal query path, you are so close to CQRS » (p. 517) — il peut alors être plus simple d'aller jusqu'à CQRS.

### 2.7 Clients multiples et disparates (p. 517-518)

RIA, client graphique épais, services REST, messagerie, pilotes de test : les types de clients diffèrent, et chacun veut un format différent. La réponse montrée est le **Data Transformer** passé en paramètre au service applicatif ; le service fait un double-dispatch sur le transformer, qui produit le format requis (p. 517-518).

Exemple : `calendarWeek(date, new CalendarWeekXMLDataTransformer())` renvoie un `CalendarWeekData` dont `value()` donne le type préféré du format — ici une `String` XML. Les implémentations citées couvrent CSV, DPO, DTO, JSON, texte et XML (p. 518). Le texte reconnaît que l'instance devrait être injectée plutôt que codée en dur ; l'exemple la code en dur pour la lisibilité. Une autre approche, le port de sortie, est annoncée puis traitée avec les services applicatifs.

### 2.8 Rendition Adapters : Presentation Model et édition utilisateur (p. 518-521)

Sous ce titre, Vernon regroupe la manière de **fournir** les données (DTO, DPO, représentation d'état) et celle de les **éditer**. Le patron central est le **Presentation Model** (Fowler), proche de Model-View-Presenter / Supervising Controller / Passive View. Son but : séparer les responsabilités entre présentation et vue (p. 518). Il peut s'adapter à n'importe laquelle des approches précédentes — DTO, DPO ou Mediator (p. 520).

**Vues passives.** La vue ne gère que l'affichage et les contrôles. Deux façons de rendre : la vue se rend elle-même à partir du Presentation Model — plus naturelle, sans couplage du Presentation Model vers la vue ; ou le Presentation Model rend la vue — plus testable, mais couplé à la vue (p. 519).

**Un Adapter, pas un vernis.** Le Presentation Model masque les détails du domaine derrière des propriétés et comportements conçus pour la vue. Il ne se contente pas de recopier des attributs : il **dérive** des indicateurs à partir de l'état — activer un contrôle peut dépendre de plusieurs propriétés, sans correspondance une-pour-un. La responsabilité de cette dérivation lui revient, pas au modèle (p. 519).

**Le gain concret : l'impédance des getters.** Bon nombre de frameworks Web Java exigent `getSummary()`, `getStory()` ; le modèle favorise des expressions fluides et ubiquistes comme `summary()`, `story()`. Le Presentation Model adapte l'un à l'autre et supprime la tension (p. 519-520). C'est un exemple de couture technique qui ne doit surtout pas contaminer le domaine.

**Éditions.** Le Presentation Model suit aussi les modifications de l'utilisateur, dans les deux sens : modèle vers vue et vue vers modèle. Ce n'est pas une surcharge de responsabilité, c'est sa vocation d'Adapter (p. 520).

**La limite.** Ce n'est pas un Facade lourd autour des services applicatifs ou du domaine. Quand l'utilisateur clique sur « apply », « cancel » ou, préférablement, une commande explicite, le Presentation Model répercute l'action — ce qui représente un **Facade minimal** autour d'un service applicatif, pas une réimplémentation de ce service (p. 520-521).

> « we would not want to see several lines of code in the Presentation Model class manage detailed use of the Application Service » (p. 521)

Encore moins le Presentation Model ne doit-il « itself act as the Application Service to the domain model » (p. 521) : cela dépasserait sa responsabilité. La bonne forme est une délégation simple au Facade qui fait le gros du travail, `BacklogItemApplicationService`.

---

## 3. Services applicatifs (p. 521-528)

### 3.1 Définition et frontière

> « The Application Services are the direct clients of the domain model. » (p. 521)

Leurs responsabilités tiennent en quatre points :

| Responsabilité | Contenu | Page |
|---|---|---|
| Coordination des tâches | Un flux de cas d'usage, **une méthode de service** | 521 |
| Transaction | Contrôle des transactions ACID, persistance atomique des transitions | 521, 525 |
| Sécurité | Autorisation des cas d'usage | 521, 525-526 |
| Délégation | Confier le processus significatif au modèle | 526-527 |

> « It is a mistake to consider Application Services to be the same as Domain Services. » (p. 521)

La différence doit être « stark » (p. 521). Un Domain Service porte de la logique métier significative ; un service applicatif la déclenche et gère l'enveloppe transactionnelle et sécuritaire. La consigne est de pousser toute la logique métier dans les agrégats, les Value Objects ou les Domain Services, et de garder les services applicatifs minces (p. 521).

### 3.2 Exemple : `TenantIdentityService` (p. 522-525)

L'interface d'exemple expose six opérations : provisionner un tenant, l'activer, le désactiver, offrir une invitation limitée ou ouverte, et requêter un tenant (p. 522). Les signatures utilisent des types du modèle (`TenantId`, `FullName`, `EmailAddress`, `PostalAddress`, `Telephone`). Conséquence directe : l'interface utilisateur doit connaître ces types et en dépendre (p. 522).

**Trois styles de contrat**, avec des trade-offs explicites :

| Style | Avantage | Coût | Page |
|---|---|---|---|
| Types du domaine | Typage fort, gardes et validations gratuites des Value Objects | L'UI dépend du modèle | 522-523 |
| Primitives, `String`, DTO | L'UI est aveugle au modèle | Perte de typage et de validations ; DTO supplémentaires, mémoire et GC | 522-523 |
| Command objects | Contrat explicite, nommé par l'opération, sérialisable | Une classe de plus ; ne dispense pas de la validation | 523, 527-528 |

Vernon ne sacralise aucun style : « There is not necessarily a right or wrong way. It mostly depends on your tastes and goals. » (p. 523). Ce qui compte est de voir le coût du couplage et celui des types artificiels.

**Implémentation.** `activateTenant()` et `deactivateTenant()` sont annotées `@Transactional`, `tenant()` en `@Transactional(readOnly=true)`. Un helper `nonNullTenant()` délègue à `tenant()` et lève `IllegalArgumentException` si le tenant n'existe pas ; il sert de garde à toutes les méthodes qui ont besoin d'un tenant existant (p. 524). Le conteneur démarre une transaction à l'invocation, la valide au retour normal, et la fait généralement rollback sur exception selon la configuration (p. 525).

**Sécurité.** `@PreAuthorize("hasRole('SubscriberRepresentative')")` sur les méthodes sensibles : activation, désactivation, provisionnement. C'est de la sécurité déclarative au niveau méthode. L'interface masquerait la navigation à un utilisateur non autorisé, mais « that wouldn't stop a malicious attacker » (p. 526) ; seule la déclaration côté service arrête l'appel. La sécurité d'interface est du confort, pas une frontière.

### 3.3 Ce que le service applicatif ne doit pas faire : la preuve par `provisionTenant()` (p. 526-527)

Le service applicatif délègue à `TenantProvisioningService`, un Domain Service. Ce dernier :

1. instancie un nouvel agrégat `Tenant` et l'ajoute à son repository ;
2. assigne un administrateur au tenant — ce qui inclut le rôle `Administrator` et la publication de `TenantAdministratorRegistered` ;
3. publie `TenantProvisioned` (p. 526).

> « If the Application Service were to do more than step 1, we would be seriously leaking domain logic out of the model. » (p. 526)

Les étapes 2 et 3 ne sont pas de sa responsabilité ; les trois vont donc dans le Domain Service. Le service applicatif applique la définition d'Evans — « significant process . . . in the domain » (p. 527) — et se limite à « managing the transaction, security, and the task of delegating this significant tenant provisioning process to the model » (p. 527).

C'est le test de frontière le plus opérationnel du chapitre : si une méthode de service applicatif contient une règle, une décision ou une étape métier au-delà du simple chargement et de la délégation, la logique fuit.

### 3.4 Command objects (p. 527-528)

Neuf paramètres dans `provisionTenant()` : « probably at least a few too many » (p. 527). La réponse est le **Command** : encapsuler une requête comme un objet, ce qui permet de paramétrer les clients, de mettre en file ou de journaliser. Vernon retient tout sauf l'annulation (*undo*) : un Command est pratiquement une invocation de méthode sérialisée (p. 527).

`ProvisionTenantCommand` n'utilise que des types de base, avec un constructeur multi-arguments et un constructeur sans argument plus des setters publics, pour être peuplé par les mappeurs formulaire-objet des frameworks JavaBean ou CLR (p. 528). Ce n'est pas un DTO : il est nommé d'après l'opération, donc plus explicite. Il peut être passé directement à une méthode de service, ou envoyé à une file pour un **Command Handler**.

> « Consider a Command Handler to be semantically equivalent to an Application Service method, but temporally decoupled. » (p. 528)

Le gain est le débit et la scalabilité du traitement des commandes (p. 528). Le coût est le découplage temporel : pas de retour synchrone, pas de transaction locale au même endroit.

---

## 4. Sortie découplée : le port de sortie (p. 528-530)

Le Data Transformer paramétrise la sortie par client. Une variante plus radicale pose la question : et si les services applicatifs étaient **toujours `void`**, sans retour de données ? La réponse vient de l'architecture hexagonale, style Ports and Adapters : un **port de sortie standard**, avec autant d'adaptateurs que de types de clients (p. 529).

`provisionTenant()` devient une commande pure : elle obtient le `Tenant` du Domain Service et écrit `this.tenantIdentityOutputPort().write(tenant)`. Avec Spring, le port est un bean injecté ; plusieurs lecteurs s'y enregistrent avant d'utiliser le service ; chaque `write()` les signale, et chacun transforme la sortie avec son mécanisme — par exemple un Data Transformer (p. 529-530).

> « Each component only needs to understand the input it reads, its own behavior, and the Port to which it writes output. » (p. 530)

C'est le même bénéfice que dans tout Ports and Adapters, logiciel ou matériel. Le texte rapproche ce mécanisme de deux voisins : une méthode de commande pure d'agrégat qui publie un Domain Event — le publisher est alors un port de sortie de l'agrégat ; et le double-dispatch sur Mediator pour lire l'état (p. 530).

**Le coût.** Nommer les méthodes de requête devient difficile. `tenant()` n'est plus un nom approprié puisqu'elle ne renvoie plus le tenant ; `provisionTenant()` reste correct car elle est devenue une commande pure. `findTenant()` est proposé : trouver n'implique pas nécessairement répondre (p. 530). Conclusion pragmatique : « each architectural decision we make leads to positive and negative consequences » (p. 530).

---

## 5. Composer plusieurs Bounded Contexts (p. 531-532)

Un écran peut devoir composer deux ou plusieurs modèles : Produits, Discussions, Revues. Ce n'est pas la même chose que traduire des concepts amont dans le modèle aval ; c'est réunir plusieurs modèles dans une présentation unifiée (p. 531, figure 14.3).

> « The user interface should not be aware that it is composing multiple models. » (p. 531)

Deux stratégies :

| Stratégie | Fonctionnement | Difficulté | Page |
|---|---|---|---|
| Plusieurs Application Layers | Composants d'UI indépendants par couche, style portail-portlet | Harmoniser les couches et composants le long des flux de cas d'usage | 531 |
| Une seule Application Layer | Elle agrège les objets des modèles en objets cohésifs pour l'UI | Risque de devenir un modèle anémique / Transaction Script | 531-532 |

La seconde est présentée comme la plus simple, parce que la couche application gère déjà les cas d'usage. Ses services sont « devoid of business domain logic » ; elle ne fait qu'agréger « objects from each model into cohesive ones that the user interface needs » (p. 531). Les Modules de présentation et d'application sont nommés selon le **but de la composition**, c'est-à-dire un contexte nommé : `com.consumerhive.productreviews.presentation` et `.application` (p. 532).

**Le diagnostic qui renverse la perspective.** Cette couche applicative est en réalité « a new domain model with a built-in Anticorruption Layer » (p. 532) — un Bounded Context au rabais. Les services applicatifs y fusionnent des DTO qui imitent un modèle anémique ; c'est une approche Transaction Script du cœur de domaine. D'où la vraie question :

> « Where do we draw the line between composing multiple Bounded Contexts into a single user interface… » (p. 532)

…et la création d'un nouveau Bounded Context propre, avec un modèle unifié ? Si l'on choisit le modèle unifié, les Modules deviennent `domain.model.product`, `.discussion`, `.review` (p. 532). Le critère de décision renvoie aux critères des Bounded Contexts et, en dernier ressort, au bénéfice métier ; chaque cas doit être examiné, sans arbitraire (p. 532).

---

## 6. Infrastructure (p. 532-537)

> « The job of the infrastructure is to provide technical capabilities for other parts of your application. » (p. 532)

**Principe de dépendance.** L'infrastructure dépend des abstractions de l'interface, des services applicatifs et du modèle — jamais l'inverse. Quand un service applicatif cherche un Repository, il ne dépend que de l'interface du modèle et utilise l'implémentation de l'infrastructure (p. 533, figure 14.4). La recherche peut être implicite par injection de dépendances ou passer par une Service Factory.

Exemple : `TenantIdentityService.tenant()` appelle `DomainRegistry.tenantRepository().tenantOfId(...)`. Le service ne connaît que `TenantRepository` ; `HibernateTenantRepository` vit dans l'infrastructure (p. 533-534).

**Ce que l'infrastructure doit fournir :**

| Capacité | Pourquoi elle n'est pas dans le modèle | Page |
|---|---|---|
| Implémentations de Repositories | Le stockage n'est pas une responsabilité du modèle | 534 |
| Messagerie, files de messages, e-mail | Technique, pas métier | 534 |
| Composants d'UI spéciaux (graphiques générés, cartes) | Rendu technique, pas modèle | 534 |
| Conteneur de composants, gestion des transactions, injection | Support d'exécution | 534-537 |
| Intégration de sécurité | Mécanisme d'autorisation | 526 |

> « Implementations of Repositories are kept in the infrastructure because they deal with storage » (p. 534)

### 6.1 Conteneurs de composants d'entreprise (p. 534-537)

Les serveurs d'applications sont devenus une commodité ; l'innovation y est faible. On peut utiliser des EJB comme Session Facades ou de simples JavaBeans hébergés par un conteneur d'inversion de contrôle comme Spring pour faciliter l'usage des services applicatifs (p. 534). Les frameworks ont convergé ; certains serveurs JEE sont implémentés avec Spring — un stack trace de WebLogic en témoigne, sans que ces classes fassent partie du déploiement de l'application (p. 534). « There are minimal logical differences among the various containers » (p. 534), et les exemples Spring se transposent.

**Deux fichiers de configuration** : `applicationContext-application.xml` pour les services applicatifs, `applicationContext-domain.xml` pour le modèle. Le bean `tenantIdentityService` peut être injecté dans l'UI ; le bean `applicationServiceRegistry` offre un accès par lookup à tous les services. Le `DomainRegistry` joue le même rôle pour les Repositories et Domain Services (p. 535-537). Les deux voies — Service Factory et injection — sont disponibles ; le choix est renvoyé au chapitre 7 (p. 537).

**Point de vigilance.** Le conteneur ne doit pas dicter le modèle. Les exemples utilisent Spring, mais ils « would easily carry over to other enterprise container platforms » (p. 534) : l'important est la symétrie logique entre conteneurs, pas le choix de l'un d'eux.

### 6.2 Wrap-Up du chapitre (p. 538)

Deux acquis seulement, et ils ferment la boucle ouverte au chapitre 4 :

1. **La DIP appliquée à toute l'application** fait dépendre les clients d'abstractions et non de détails d'implémentation — c'est ce qui rend le modèle indépendant du conteneur, de l'UI et du stockage.
2. **Les serveurs d'application et conteneurs de composants sont devenus des commodités** : ils donnent des jambes à l'application sans imposer sa structure.

La phrase de clôture est la thèse du livre : on doit désormais être « sur un pied solide pour implémenter du DDD depuis le modèle de domaine soigneusement élaboré jusqu'aux composants de l'application entière » (p. 538). Le chapitre 14 est donc la jonction entre le modèle (ch. 1-12) et l'infrastructure (annexe A incluse) : il ne modélise rien, il branche.

---

## 7. Où va ce code ?

| Besoin | Couche | Pourquoi | Page |
|---|---|---|---|
| Changer l'état d'un tenant (activer, désactiver) | Domaine (agrégat) | Transition d'état et invariant | 521, 524 |
| Provisionner un tenant : créer, nommer un admin, publier les événements | Domaine (Domain Service) | Processus significatif, trois étapes métier | 526-527 |
| Ouvrir et valider la transaction d'un cas d'usage | Application | Un flux, une méthode, une transaction | 521, 525 |
| Vérifier le rôle `SubscriberRepresentative` | Application (déclaratif) | Sécurité de méthode ; l'UI ne protège pas | 525-526 |
| Retrouver un agrégat par identité | Domaine (interface) + Infrastructure (impl.) | DIP ; le stockage est technique | 533-534 |
| Construire un DTO d'écran | Application (assembleur appelé par le service) | Le service lit les agrégats et délègue le mapping | 513 |
| Instancier un DPO | Application | Après lecture des agrégats, avant retour | 515 |
| Écrire une requête optimale pour un cas d'usage | Domaine (interface) + Infrastructure | Value Object spécifique à la question métier | 517, 533-534 |
| Adapter `summary()` en `getSummary()` | Interface (Presentation Model) | Impédance framework, pas modèle | 519-520 |
| Suivre les éditions de l'utilisateur | Interface (Presentation Model / tracker) | Aller-retour vue-modèle | 520 |
| Publier `TenantProvisioned` | Domaine | Événement métier | 526 |
| Écrire dans un port de sortie | Application | Découplage de la sortie du client | 529-530 |
| Sérialiser pour un client XML/JSON/CSV | Interface / adaptateur de sortie | Format choisi par le client | 517-518, 528-530 |
| Envoyer un e-mail ou un message | Infrastructure | Capacité technique | 534 |
| Générer un graphique ou une carte | Infrastructure | Composant d'UI technique | 534 |
| Câbler les beans, l'injection, le gestionnaire de transactions | Infrastructure | Conteneur | 535-537 |
| Composer trois modèles pour un écran | Application (une seule couche) | Agrégation sans logique métier | 531-532 |
| Masquer un bouton non autorisé | Interface | Confort seulement, pas sécurité | 526 |

---

## 8. Options de rendu d'un agrégat vers l'UI

| Option | Avantage | Piège | Page |
|---|---|---|---|
| DTO + DTO Assembler | Porte tous les attributs utiles ; résout le lazy loading ; traverse un tier distant | Complexité accidentelle si la présentation n'est pas distante ; classes jumelles du domaine ; mémoire/GC | 513-514 |
| Mediator / double-dispatch | Publie l'état sans révéler la structure ; pas de navigation profonde | L'agrégat porte une responsabilité de publication discutée ; risque de coller aux vues | 514-515 |
| Domain Payload Object | Références d'agrégats entiers ; plus simple, plus léger ; réutilise l'existant | Lazy loads non résolus après le commit ; nécessite quand même une lecture d'état | 515-516 |
| Use case optimal query | Un Value Object unique, ajusté à la question ; pas d'assemblage programmatique | Multiplie les finders ; très proche de CQRS, qui peut devenir le meilleur choix | 517 |
| Représentation d'état REST | Contrat orienté cas d'usage, adapté aux clients | Le reflet 1:1 du modèle force le client à comprendre les agrégats | 516-517 |
| Data Transformer | Un format par client, un seul contrat de service | Double-dispatch à câbler ; injection préférable au codage en dur | 517-518 |
| Presentation Model | Adapte le modèle à la vue, dérive les indicateurs, suit les éditions | Ne doit pas devenir un Facade lourd ni le service applicatif | 518-521 |

**Lecture du tableau.** Aucune option n'est déclarée gagnante. Le choix dépend de trois variables que le texte rend explicites : la présentation est-elle distante ou locale ; la lecture est-elle assez spécifique pour mériter un Value Object ; les clients sont-ils uniques ou hétérogènes. Le DTO reste pertinent pour un tier distant ; c'est pour une application mono-JVM qu'il est le plus discuté. Le DPO suppose une résolution explicite du lazy loading. La requête optimale déplace la complexité du code d'assemblage vers le Repository.

---

## 9. Arbitrages laissés ouverts

Vernon tranche la frontière des responsabilités, pas les choix d'implémentation. Cinq dossiers restent explicitement ouverts :

| Question | Ce qui est dit | Page |
|---|---|---|
| DTO, DPO, requête optimale ou représentation REST ? | Pas de gagnant ; dépend du tier, du cas d'usage, des clients | 513-517 |
| Types du domaine, primitives, DTO ou Command dans les signatures ? | « Not necessarily a right or wrong way » ; goûts et objectifs | 523 |
| Une ou plusieurs Application Layers pour composer ? | Une seule est plus simple, mais peut devenir un modèle anémique | 531-532 |
| Composer ou créer un nouveau Bounded Context ? | Chaque cas est à examiner selon les critères et le bénéfice métier | 532 |
| Spring, EJB, autre conteneur ? | Différences logiques minimes ; les exemples se transposent | 534 |

La cohérence du chapitre est ailleurs : quelle que soit l'option, **le domaine ne doit pas dépendre du rendu, du transport ni du conteneur**. C'est le seul invariant.

---

## 10. Signaux d'alerte

- **Un service applicatif contient un `if` métier, une décision ou une deuxième étape de processus.** Il a cessé de coordonner ; il décide. Test : au-delà du chargement et de la délégation, la logique fuit (p. 526-527).
- **Un service applicatif ressemble à un Domain Service.** La confusion est nommée comme une erreur (p. 521).
- **L'interface navigue en profondeur dans un agrégat** pour construire un DTO ou un écran. Couplage à l'implémentation interne (p. 514).
- **Un DTO reproduit un agrégat champ par champ**, ou existe alors que la présentation est locale. Complexité accidentelle (p. 514).
- **Un DPO est retourné puis la vue touche une collection lazy.** Exception après le commit de la transaction (p. 516).
- **Une représentation REST est un miroir de l'agrégat**, avec des liens vers l'intérieur. Le client doit apprendre le modèle (p. 517).
- **OSIV est utilisé pour « régler » les lazy loads.** Vernon le considère nuisible (p. 516, note 3).
- **Le Presentation Model orchestre plusieurs appels, contient des règles ou remplace le service applicatif.** Il dépasse son rôle d'Adapter et de Facade minimal (p. 520-521).
- **L'interface masque un bouton sans autorisation serveur.** Un attaquant appellera le service directement (p. 526).
- **La couche application de composition se remplit de DTO fusionnés et de logique de transaction script.** Elle est devenue un Bounded Context au rabais, avec un modèle anémique (p. 532).
- **Les implémentations de Repositories, le SQL ou le mapping vivent dans le domaine.** Le stockage n'est pas une responsabilité du modèle (p. 534).
- **Le domaine importe une classe du conteneur, du framework Web ou du client.** La DIP est inversée (p. 533).

---

## 11. Ce que le livre interdit

Le chapitre formule peu d'interdits absolus ; il distingue des interdits nets, des pratiques fortement déconseillées et des choix laissés ouverts. Les confondre serait trahir le texte.

| Verdict | Pratique | Formulation et page |
|---|---|---|
| **Interdit** | Mettre la logique métier dans le service applicatif | « seriously leaking domain logic out of the model » (p. 526) |
| **Interdit** | Confondre Application Service et Domain Service | « It is a mistake » (p. 521) |
| **Interdit** | Compter sur l'UI pour l'autorisation | « wouldn't stop a malicious attacker » (p. 526) |
| **Interdit** | Laisser l'UI savoir qu'elle compose plusieurs modèles | « should not be aware » (p. 531) |
| **Interdit** | Mettre les implémentations de Repositories dans le modèle | « kept in the infrastructure because they deal with storage » (p. 534) |
| **Fortement déconseillé** | OSIV | « I consider OSIV harmful » (p. 516) |
| **Fortement déconseillé** | Représentation REST un-pour-un avec l'agrégat | « Resist the temptation » (p. 517) |
| **Fortement déconseillé** | Faire du Presentation Model un Facade lourd ou le service applicatif | « would go well beyond the responsibility » (p. 521) |
| **Fortement déconseillé** | DTO par défaut en présentation locale | « accidental complexity » (p. 514) |
| **À trancher** | DTO / DPO / requête optimale / représentation | pas de gagnant (p. 513-517) |
| **À trancher** | Une ou plusieurs Application Layers | dépend de l'harmonisation (p. 531) |
| **À trancher** | Composer ou créer un nouveau Bounded Context | bénéfice métier (p. 532) |

**La règle positive qui reste** quand tout le reste est ouvert : le service applicatif est un coordinateur mince, transactionnel et sécurisé ; le domaine porte les décisions ; l'interface adapte ; l'infrastructure implémente derrière des interfaces. C'est cette asymétrie — et non un style d'architecture — que le chapitre demande de tenir.
