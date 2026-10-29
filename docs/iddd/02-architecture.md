# Chapitre 4 — Architecture (p. 113-170)

L'architecture n'est pas un catalogue de styles à la mode : c'est un **moyen de réduire un risque**, jamais d'en ajouter un. Le chapitre part d'une phrase de Gehry — « Architecture should speak of its time and place, but yearn for timelessness » (p. 113) — et en tire une règle : tout style doit être justifié par une exigence de qualité réelle, sinon il est retiré. « we must be able to justify every architectural influence in use, or we eliminate it » (p. 113).

Le cœur du chapitre est un renversement : **le modèle reste au centre, l'architecture tourne autour**. Vernon refuse deux erreurs symétriques : croire que le DDD exige LAYERS (erreur initiale des équipes SaaSOvation) et empiler les styles « au cas où ». « not a grab bag of cool tools we should apply everywhere possible » (p. 114). L'architecture est *risk-driven* : elle atténue la probabilité d'échec, elle ne la fabrique pas.

> Note d'extraction : la page imprimée 170 n'est pas couverte par le fichier, qui s'arrête en p. 169. Aucun contenu essentiel ne manque dans le corps du chapitre.

---

## 1. La thèse : pas d'architecture sans exigence (p. 113-114)

1. **Le DDD n'impose aucune architecture.** Le CORE DOMAIN vit au cœur d'un BOUNDED CONTEXT ; une ou plusieurs influences architecturales peuvent l'entourer, les unes globales, les autres ciblées (p. 113).
2. **Ce sont les exigences de qualité qui choisissent.** Sans exigences fonctionnelles — cas d'usage, user stories, scénarios du modèle — aucun choix n'est fondé. D'où : « employing a use-case-driven architecture approach […] is still applicable today » (p. 113).
3. **L'abus de style est un risque.** Un style mal justifié ajoute de la complexité, donc de la probabilité d'échec (p. 113).

Le vocabulaire est posé en note : un **style** décrit comment implémenter une architecture ; un **architecture pattern** traite une préoccupation particulière, plus large qu'un design pattern (p. 113, n. 1). Distinction secondaire : l'essentiel est que le DDD réside sous plusieurs influences à la fois. Le chapitre ne prétend pas à l'exhaustivité — Map-Reduce est explicitement laissé de côté (p. 168).

---

## 2. L'interview du CIO : la chronologie comme argument (p. 115-119)

Le procédé est narratif et assumé : saut d'une décennie, émission satirique, « Ka-ching ». L'auteur le dit — « That was a bit quirky, but helpful » (p. 119). Il ne faut pas y chercher des chiffres, mais une **séquence** : chaque style arrive quand une contrainte le rend nécessaire.

| Étape | Contrainte | Réponse architecturale | Page |
|---|---|---|---|
| Départ | Desktop, un seul tier applicatif + base centrale | LAYERS | 115 |
| Pivot SaaS | Abonnement, outils collaboratifs, besoin de tests | DIP, REPOSITORY derrière interfaces, persistance en mémoire | 115-116 |
| Mobile | Explosion du mobile | REST | 116 |
| Diversification | Identité fédérée, sécurité, BI, nouveaux clients, NoSQL, messaging, cloud | HEXAGONAL / PORTS AND ADAPTERS | 116 |
| Migration | Rapatriement d'outils legacy | SERVICE-ORIENTED, agrégateur au bord du service, hexagone conservé | 117 |
| Tableaux de bord | Vues Scrum multi-tenant, mises à jour à chaque commande et événement | CQRS | 117 |
| Traitement distribué | Tâches longues, risque de timeout | EVENT-DRIVEN, PIPES AND FILTERS | 117 |
| Croissance | La base d'utilisateurs sature l'infrastructure | LONG-RUNNING PROCESSES (Sagas), parallélisation | 118 |
| Régulation | Obligation de tracer chaque changement de projet | EVENT SOURCING | 118 |

**Ce que l'interview démontre, et ce qu'elle ne démontre pas.** Elle ne chiffre nulle part le coût d'une mauvaise architecture. Elle montre le coût d'une architecture **non révisée** : le desktop pensé pour un seul tier, puis le virage SaaS, le mobile qui « got all over us », le risque de « drowning in complexity » si le distribué est mal traité (p. 115-117). Le remède est constant : introduire **un** style au moment où il règle la contrainte. La conclusion du CIO — « It was our blueprint for success » (p. 117) — est un argument de compatibilité, pas une preuve empirique.

---

## 3. LAYERS et la règle de dépendance (p. 119-123)

Pattern considéré par beaucoup comme l'ancêtre de tous, il structure les systèmes N-tiers web, entreprise et desktop. Quatre couches : **User Interface**, **Application**, **Domain**, **Infrastructure** (p. 119). La règle est sans ambiguïté : « each layer may couple only to itself and below » (p. 120).

| Variante | Autorise | Conséquence |
|---|---|---|
| **strict** | couplage uniquement à la couche immédiatement inférieure | pureté maximale, peu pratiqué |
| **relaxed** | toute couche supérieure vers toute couche inférieure | la norme, car UI et Application Services ont besoin de l'infrastructure (p. 120) |

Une couche basse peut remonter, mais **jamais par référence directe** : par OBSERVER ou MEDIATOR seulement. La couche haute implémente une interface définie par la basse et la passe en argument ; la basse ignore où réside l'implémentation (p. 120).

**Ce que chaque couche doit faire.**

- **User Interface** : vue et traitement de requête uniquement, pas de logique métier. La validation d'interface n'est pas la validation profonde : les règles qui expriment une connaissance métier restent dans le modèle (p. 120). Un PRESENTATION MODEL évite que la vue connaisse les objets du domaine ; un utilisateur peut être un autre système, d'où l'OPEN HOST SERVICE (p. 120).
- **Application** : APPLICATION SERVICES, distincts des DOMAIN SERVICES et **dépourvus de logique métier**. Transactions, sécurité, notifications, e-mails, coordination des AGGREGATES ; lieu d'expression des cas d'usage (p. 120-121).
- **Domain** : le modèle, toute la logique métier. **Infrastructure** : persistance, messaging, SMTP, SMS, frameworks (p. 122).

**Le test de minceur** : charger un AGGREGATE par son REPOSITORY, appeler une commande, éventuellement créer via FACTORY et persister. Plus complexe, c'est un symptôme : « domain logic is leaking into the Application Services, and […] the model is becoming anemic » (p. 121).

**Le point de friction assumé.** Une implémentation de REPOSITORY vit dans l'Infrastructure, *sous* le Domaine : la référence montante viole LAYERS. Trois issues : cacher les classes techniques dans un module d'implémentation du domaine (p. 122) ; implémenter les interfaces dans la couche Application — conforme mais « may seem a bit distasteful » (p. 122) ; inverser les dépendances. C'est ce conflit, non un débat d'élégance, qui pousse SaaSOvation hors de LAYERS : le code était « difficult to test » (p. 123).

**Sur les DOMAIN EVENTS** : la couche Application enregistre les abonnés, stocke et relaie. Le modèle ne connaît que ses soucis ; le publisher reste léger, sans dépendance à l'infrastructure de messaging (p. 121).

---

## 4. DEPENDENCY INVERSION PRINCIPLE (p. 123-125)

> « High-level modules should not depend on low-level modules. Both should depend on abstractions. » (p. 123)

Corollaire : « Abstractions should not depend upon details. Details should depend upon abstractions. » (p. 123)

**Traduction opérationnelle** : l'Infrastructure, qui fournit les services bas niveau, dépend des interfaces définies par les composants hauts (UI, Application, Domain). Elle **remonte au-dessus** des autres sur le schéma et implémente des interfaces définies en dessous d'elle (p. 123-124). Domaine et Infrastructure dépendent alors des abstractions du modèle ; l'Application, client direct du Domaine, accède indirectement aux implémentations techniques (p. 125). L'acquisition se fait par **Dependency Injection**, **Service Factory** ou **Plug In** — le livre utilise Spring et `DomainRegistry` (p. 125).

**Le constat qui prépare la suite** : si tout dépend d'abstractions, la pile s'effondre — « there are actually no longer any layers at all » (p. 125). Un encadré désamorce la querelle : certains ne voient dans DIP que deux couches, l'infrastructure en haut et tout le reste en bas. « Don't worry » : HEXAGONAL est la destination (p. 123).

---

## 5. HEXAGONAL ou PORTS AND ADAPTERS (p. 125-130)

Cockburn codifie un style dont le but est la **symétrie** : « allowing many disparate clients to interact with the system on equal footing » (p. 125). Nouveau client ? Un ADAPTER traduit son entrée vers l'API interne. Nouveau mécanisme de sortie ? Un ADAPTER traduit les résultats vers ce mécanisme. Le pattern s'appelle désormais PORTS AND ADAPTERS ; ONION ARCHITECTURE est un « unfortunate alternate name » du même pattern (p. 125, n. 2).

**Le renversement spatial** : plus de *front end* / *back end*, mais **outside** et **inside** (p. 126). L'extérieur regroupe clients et mécanismes de sortie ; l'intérieur, l'application et le modèle. Chaque côté est un PORT, en entrée ou en sortie : trois clients peuvent partager HTTP, un quatrième utiliser AMQP (p. 127). Le port n'a **pas de définition stricte** — concept souple, et c'est voulu. En pratique on ne l'implémente presque jamais : le port est HTTP, l'adapter est un servlet ou une classe JAX-RS ; ou le port est le messaging, l'adapter est le message listener qui traduit vers l'API (p. 127).

**La règle de dimensionnement, la plus utile du chapitre** :

> « The application boundary, or inner hexagon, is also the use case (or user story) boundary. » (p. 127)

On découpe l'intérieur selon les exigences fonctionnelles, **jamais selon le nombre de clients ou de sorties**. L'API publiée est un ensemble d'APPLICATION SERVICES, clients directs du modèle (p. 127). Côté sortie, les REPOSITORIES sont des adapters de persistance — relationnel, document, cache, mémoire — et les DOMAIN EVENTS passent par un adapter de messaging, sur un port distinct (p. 128-129).

**L'argument décisif : la testabilité.** On conçoit et teste le cœur **avant** que clients et stockages existent : clients de test avant les wireframes, REPOSITORIES en mémoire avant le choix de persistance (p. 129). « Significant progress can be made on the core without the need for supplementary technical components » (p. 129). L'intérieur ne fuit pas vers l'extérieur (p. 129).

**Coût du passage** : faible. SaaSOvation migre depuis LAYERS : « It wasn't difficult, actually. It just required adopting a slightly different mindset » (p. 129). **Rôle stratégique** : HEXAGONAL est la fondation qui supporte SOA, REST, EDA, CQRS, DATA FABRIC, voire Map-Reduce (p. 129-130). Le reste du chapitre le suppose comme toile de fond (p. 130).

---

## 6. SERVICE-ORIENTED (SOA) : ce qui est SOA, ce qui est un piège (p. 130-133)

SOA « has different meanings to different people » (p. 130) ; Fowler parle de « service-oriented ambiguity » (p. 131). Vernon ne désambiguïse pas, il propose une lecture compatible avec le DDD.

| Principe d'Erl | Énoncé | Page |
|---|---|---|
| Service Contract | but et capacités exprimés par un contrat documenté | 130 |
| Service Loose Coupling | dépendances minimisées, simple connaissance mutuelle | 130 |
| Service Abstraction | seul le contrat est publié, la logique est cachée | 130 |
| Service Reusability | réutilisation pour composer des services plus grossiers | 130 |
| Service Autonomy | le service contrôle son environnement et ses ressources | 130 |
| Service Statelessness | l'état est porté par le consommateur, sauf conflit avec l'autonomie | 130 |
| Service Discoverability | métadonnées permettant découverte et compréhension du contrat | 130 |
| Service Composability | composition dans des services plus grossiers, quelle que soit la taille | 130 |

**Le montage.** Ces principes se combinent avec HEXAGONAL : frontière de service à l'extrême gauche, modèle au centre, consommateurs en REST, SOAP et messaging. **Un** système hexagonal peut servir **plusieurs** endpoints techniques (p. 131) — c'est ce qui intéresse le DDD.

**La distinction qui compte.** Un **business service** peut être rendu par n'importe quel nombre de **technical services** : ressources REST, interfaces SOAP, types de message. Mais « defining a single business service does not equate to defining a single Subdomain or Bounded Context » : un business service en comprend plusieurs (p. 132).

**Le piège, nommé.** Si un endpoint technique — une ressource REST, une interface SOAP, un type de message — dicte la taille du BOUNDED CONTEXT, on obtient des contextes minuscules, souvent une ENTITY racine d'un petit AGGREGATE, et « hundreds of such miniature Bounded Contexts in a single enterprise » (p. 132). Techniquement défendable, stratégiquement désastreux : l'UBIQUITOUS LANGUAGE est fragmenté (p. 132).

Le SOA Manifesto apporte deux valeurs utiles — « Business value over technical strategy », « Strategic goals over project-specific benefits » (p. 133) — tout en étant lui-même très critiqué (p. 131, n. 3). Elles convergent avec le DDD stratégique : les drivers techniques sont **secondaires** dans le découpage des modèles. La leçon de SaaSOvation : écouter les drivers linguistiques (p. 133).

---

## 7. REST (Representational State Transfer) (p. 133-138)

Section confiée à Stefan Tilkov. « REST has become one of the most used, and abused, architecture buzzwords » (p. 133). Trois contresens, tous faux : XML en HTTP sans SOAP ; HTTP + JSON ; arguments en paramètres d'URI. La source faisant autorité est la thèse de Fielding (p. 133).

**7.1 REST comme style architectural.** « An architectural style is to architecture what a design pattern is to a specific design » (p. 133-134). Un style abstrait les aspects communs et **impose des contraintes**. REST est une **extrapolation théorique après coup** de l'architecture du Web (p. 134). L'analogie RDBMS vaut pour toute revue d'API : une table `key`/`value` reste un SGBD, mais on perd requêtes, jointures, tri, groupement — « we ignore the underlying architectural style to our peril » (p. 134). Si l'on n'exploite aucun bénéfice de HTTP, une autre architecture est plus honnête.

**7.2 Côté serveur** (p. 135-136).

| Aspect | Contenu | Page |
|---|---|---|
| Ressources | « things » signifiantes, identité distincte ; une URI par ressource, adressable individuellement | 135 |
| Représentations | XML, JSON, formulaire, binaire — seul medium d'interaction | 135 |
| Sans état | message auto-descriptif, aucun contexte implicite de session ; condition de « massive scalability » | 135 |
| Interface uniforme | jeu de méthodes **fixe** pour tous les objets : GET, PUT, POST, DELETE | 135 |
| Verbes ≠ CRUD | des ressources encapsulent du comportement, pas seulement des entités persistées | 135 |
| GET | opération « safe » : lecture, potentiellement cachable | 135-136 |
| Idempotence | GET, PUT, DELETE rejouables sans dommage | 136 |
| HATEOAS | Hypermedia as the Engine of Application State : liens embarqués, transitions d'état découvertes par le client | 136 |

**7.3 Côté client** (p. 136). Le client se déplace en suivant les liens des représentations, ou en étant redirigé après envoi de données. Serveur et client coopèrent pour influencer dynamiquement la distribution. Une URI contenant hôte et port, il peut atterrir chez une autre application, un autre hôte, une autre entreprise. Modèle idéal : partir d'**une** URI bien connue, puis ne suivre que les contrôles hypermédia — le comportement du navigateur, transposable à un client programmatique (p. 136).

**7.4 REST et DDD** (p. 136-138). Interdit : « it is not advisable to directly expose a domain model via RESTful HTTP » (p. 136) — chaque changement du modèle se répercute dans l'interface, qui devient « more brittle than they need to be » (p. 137).

| Approche | Principe | Coût / limite | Page |
|---|---|---|---|
| Contexte séparé pour l'interface | BOUNDED CONTEXT dédié ; ressources pilotées par les cas d'usage, construites à partir des AGGREGATES du CORE DOMAIN | mapping à maintenir ; approche « classique », préférée | 137 |
| Modèle par média standard | un modèle par type de média (ex. `ical`), réutilisable clients/serveurs | vu par certains comme un anti-pattern ; = SHARED KERNEL ou PUBLISHED LANGUAGE | 137-138 |

Critère de choix : la **réutilisabilité**. Spécialisé → approche 1 ; généralement utile, jusqu'à la standardisation officielle → approche 2 (p. 138).

**7.5 Pourquoi REST** (p. 138). Couplage lâche tenu ; ajout de ressources, liens et formats sans casse ; système moins fragile ; compréhension plus facile car découpé en unités testables, débogables et utilisables séparément ; outillage mûr (réécriture d'URI, cache). Bon choix quand il faut être **à la fois** faiblement couplé et fortement scalable.

---

## 8. CQRS (p. 138-147)

**Le problème.** Les REPOSITORIES peinent à servir l'affichage, surtout quand l'UX crée des vues traversant plusieurs types et instances d'AGGREGATES. « The more sophisticated your domain, the more this situation tends to occur » (p. 138). Trois pis-aller (p. 138-139) : faire assembler un DTO par le client depuis plusieurs REPOSITORIES ; ajouter des finders spécialisés ; **dégrader l'UX** pour respecter les frontières d'AGGREGATES — une interface « mechanical and spartan » que personne n'accepte durablement.

**La définition** : CQRS (Command-Query Responsibility Segregation) est le passage à l'échelle architecturale du principe CQS (command-query separation) de Meyer (p. 139) — « asking a question should not change the answer » (p. 139). Au niveau objet : une méthode qui modifie l'état est une commande et ne renvoie rien ; une méthode qui renvoie une valeur est une requête et ne modifie rien (p. 139).

| Élément | Modèle traditionnel | Modèle de commande (write) | Page |
|---|---|---|---|
| AGGREGATE | commandes **et** requêtes | commandes seules, aucun getter | 139-140 |
| REPOSITORY | nombreux finders, filtres | `add()`/`save()` + un seul `fromId()` | 139 |
| Requêtes d'affichage | via le modèle | modèle de requête (read) dédié | 140 |
| Stockage | un seul | deux stores | 140 |

Le modèle de requête est **dénormalisé**, sans comportement de domaine, uniquement des données pour l'affichage et le reporting (p. 141).

**Client et query processor.** Composants simples exécutant une requête basique, sans couches complexes ; pool de connexions plutôt que licences par client. La question DTO vs result set se tranche au coût : DTO et assembleurs sans nécessité = **complexité accidentelle** (p. 141).

**Modèle de requête.** Une table par type de vue, colonnes éventuellement en sur-ensemble, vues de table par rôle de sécurité (p. 141-142). Mais « Be practical » : 25 traders soumis à des restrictions SEC ne justifient pas 25 vues, un filtre suffit (p. 142). Les vues de table simples ne coûtent rien en écriture ; seules les **materialized views** coûtent (p. 142). Point le plus utile : les vues sont **jetables** — si les événements sont stockés, on les rejoue pour reconstruire une vue, voire changer de technologie de persistance. « both cheap and disposable » (p. 141).

**Le client pilote la commande.** Une commande est un paquet sérialisé : nom du comportement + paramètres, mis en correspondance avec les contrats du modèle (p. 143). L'UX doit collecter les bonnes données et **conduire** vers une commande explicite ; le design inductif orienté tâche est le meilleur (p. 143).

| Style de handler | Forme | Avantage | Coût | Page |
|---|---|---|---|---|
| Catégorisé | plusieurs méthodes dans un APPLICATION SERVICE | simplicité, facile à maintenir | responsabilités mélangées | 143 |
| Dédié | une classe, une méthode | responsabilité unique, redéploiement et scalabilité ciblés | plus de classes | 143 |
| Messaging | commande asynchrone vers un handler dédié | découplage temporel, résilience | conception plus complexe | 143-144 |

Règle explicite : **pas de messaging par défaut**. Commencer synchrone, basculer seulement si la scalabilité l'exige (p. 144). Et **découpler les handlers entre eux**, pour permettre le redéploiement indépendant (p. 144). Le handler reste mince : créer un AGGREGATE et l'ajouter au REPOSITORY, ou charger et appeler une commande (p. 144).

**Le pivot : l'événement de domaine.** Chaque commande s'achève par la publication d'un DOMAIN EVENT, ce qui garantit la mise à jour du modèle de requête ; chaque événement doit être assez riche pour reconstituer l'état (p. 144-145). EVENT SOURCING n'est **pas** obligatoire : un ORM suffit si le métier n'exige pas l'historique, mais l'événement doit être publié dans tous les cas (p. 145). Deux cas sans publication : redélivrance « at-least-once » d'une opération idempotente, message ignoré ; commande invalide ou non autorisée, rejetée (p. 145).

| Synchronisation | Mécanisme | Garantie | Coût | Page |
|---|---|---|---|---|
| Synchrone | même base ou schéma, même transaction | cohérence totale | temps de traitement, SLA (*service-level agreement*) menacée | 145-146 |
| Asynchrone | après commit | cohérence éventuelle | latence imprévisible, UX à adapter | 146 |

**Initialiser une vue** (p. 146) : rejouer l'historique si l'Event Store contient les bons événements ; sinon peupler au fil des commandes ; sinon ETL (*extract, transform, load*) depuis le store de commande.

**La cohérence éventuelle, assumée** : « assume not and design for the worst case, where the user interface is never consistent » (p. 146). Trois réponses : afficher temporairement les paramètres soumis — « a bit of a trick », parfois le seul moyen (p. 146) ; afficher l'horodatage de dernière mise à jour de chaque enregistrement (Dahan), « lauded by some […] heavily criticized by others as a hack or artifice », à valider par tests d'acceptation (p. 147) ; pousser la mise à jour (Comet/Ajax Push, OBSERVER, abonnements de cache) ou annoncer que la requête est acceptée (p. 147).

**Le verdict** :

> « CQRS is the right choice when it removes a risk that has a high probability of causing failure if ignored. » (p. 147)

Si l'UI n'est pas complexe ou ne traverse pas plusieurs AGGREGATES, CQRS introduit de la complexité **accidentelle** (p. 147). Un encadré vise les motivations de carrière : « not to tack on as a cool new style that will strengthen your résumé » (p. 140).

---

## 9. EVENT-DRIVEN ARCHITECTURE (p. 147-163)

Définition retenue : une architecture qui promeut la production, la détection, la consommation et la réaction aux événements (p. 147). HEXAGONAL en est une représentation commode — entrées et sorties par messages — et un choix à considérer sur greenfield (p. 147). Les événements entrent par un PORT distinct de celui des autres clients, sortent par un autre, par exemple AMQP/RabbitMQ plutôt que HTTP (p. 148).

Parmi les événements systèmes, d'entreprise, de supervision ou de logging, ce sont les **DOMAIN EVENTS** qui portent les faits à modéliser (p. 148). Un événement reçu peut avoir un sens précis dans le contexte récepteur, ou aucun ; s'il intéresse, ses propriétés sont adaptées à l'API, une commande est exécutée, le modèle réagit (p. 149). Le découplage est réel, **sauf** la dépendance au mécanisme de messaging et aux types d'événements souscrits (p. 148) : c'est la limite honnête du style.

### 9.1 PIPES AND FILTERS (p. 149-153)

L'analogie vient du shell : `cat | grep | wc -l`. Chaque utilitaire reçoit un jeu de données, le traite, en émet un autre ; l'entrée initiale et la sortie finale n'ont plus rien à voir (p. 149-150).

| Caractéristique | Description | Page |
|---|---|---|
| Les pipes sont des canaux | un FILTER reçoit sur un pipe entrant, émet sur un sortant | 150 |
| Les ports connectent | ce qui fait de HEXAGONAL un style d'accueil naturel | 150 |
| Les filters sont des processeurs | ils peuvent traiter **sans filtrer** | 150 |
| Processeurs séparés | granularité obtenue par design soigné | 150 |
| Faible couplage | composition indépendante, éventuellement par configuration | 151 |
| Interchangeables | ordre réarrangeable selon le cas d'usage | 151 |
| Multi-pipes | lecture/écriture sur plusieurs pipes, donc parallélisme | 151 |
| Filtres identiques en parallèle | dupliquer les filtres lents pour le débit | 151 |

> « an EDA Filter doesn't need to actually filter anything » (p. 150)

**L'exemple synthétique** (p. 151-152) : un publisher émet `AllPhoneNumbersListed` ; un finder filtre sur `303` et émet `PhoneNumbersMatched` ; un compteur émet `MatchedPhoneNumbersCounted` ; un executive journalise. Chaque filtre a une responsabilité unique et ne connaît que les événements qu'il consomme et produit. Vernon assume la faiblesse de l'exemple — « ideally not » (p. 153) : l'usage réel est de découper un gros problème en étapes gérables et de laisser chaque système ne faire que ce qu'il fait bien. En DDD, l'étape 1 publie un événement issu du comportement d'un AGGREGATE ; les étapes suivantes vivent dans d'autres BOUNDED CONTEXTS et modifient leurs propres AGGREGATES (p. 153).

Rappel : les DOMAIN EVENTS ne sont pas de simples notifications. « these are not just paper-thin technical notifications » — ils modélisent des occurrences de processus métier et portent identité et propriétés signifiantes (p. 153). Coût : le pipeline est flexible, mais pas aussi souple qu'une ligne de commande ; en pratique on ne le réordonne pas souvent (p. 153).

### 9.2 LONG-RUNNING PROCESSES, dits SAGAS (p. 153-159)

Le nom « Saga » entre en collision avec un pattern préexistant (Garcia-Molina & Salem) ; Vernon choisit **LONG-RUNNING PROCESS**, abrégé **Process** (p. 153).

**Mécanisme** : ajouter un filtre en parallèle ; un **executive** démarre le processus, suit sa progression et sait quand il est terminé (p. 154). Dans l'exemple, il doit recevoir **deux** événements de complétion avant de fusionner les résultats (p. 155).

**Trois conceptions** (p. 155) : **tâche composite** suivie par un executive qui persiste étapes et complétude (l'approche développée) ; **AGGREGATES partenaires** collaborant, l'un servant d'executive (Helland) ; **process sans état**, chaque handler enrichissant le message, l'état global ne vivant que dans les messages.

**Le problème central.** Si plusieurs Process tournent en parallèle et que les complétions arrivent dans le désordre, l'executive ne sait pas à quoi les rattacher (p. 155-156). Solution : une **identité de Process** unique (UUID) portée par chaque DOMAIN EVENT associé ; il ne conclut que sur des identités égales. L'executive est lui-même un abonné éphémère (p. 156).

**Le tracker.** Un objet d'état est créé au démarrage, portant l'identité et éventuellement un horodatage (p. 157), avec `isCompleted()`, `hasTimedOut()` et les compteurs. Un encadré recommande de **fusionner executive et tracker dans un AGGREGATE** : on évite une machine à états séparée, et le Process le plus simple s'implémente ainsi (p. 156).

**Duplicats** (p. 157-158) : vérifier l'enregistrement de complétion et ignorer en acquittant, ou rendre l'objet d'état idempotent. Les deux soutiennent une messagerie idempotente.

| Time-out | Déclenchement | Avantage | Défaut nommé | Page |
|---|---|---|---|---|
| Passif | vérifié à chaque complétion reçue | aucune ressource dédiée | processus actif bien au-delà du seuil si un événement manque | 158 |
| Actif | minuterie externe (`TimerMBean` JMX) | détection fiable | ressources, **race condition** avec l'événement tardif | 158 |

**La nature du pattern** : il n'a « nothing to do with distributed transactions » (p. 159). Chaque participant reste donc incohérent avec les autres jusqu'à la notification finale :

> « Every system participating in a single instance of a Long-Running Process must be considered inconsistent with all other participants » (p. 159)

La reprise sur erreur est essentielle ; si la compensation est obligatoire, « it could surpass the complexity of designing the success path » (p. 159). D'où l'alternative à envisager : des procédures métier tolérant l'échec, ou un workflow (p. 159). Usage : intégration legacy à forte latence, et plus généralement scalabilité et disponibilité par distribution et parallélisme (p. 159). NServiceBus l'implémente nativement sous le nom de Sagas, MassTransit aussi (p. 159).

### 9.3 EVENT SOURCING (p. 160-163)

**La gradation du besoin** (p. 160) : création / dernière modification / auteur ; puis les opérations et leur durée ; puis un journal d'audit — qui reste limité, car il ne montre pas l'état **avant et après** un changement donné.

**L'analogie porteuse** : un gestionnaire de versions. On remonte à la première révision, puis on avance révision par révision. Appliqué à une ENTITY, puis à un AGGREGATE, puis à tous : on sait ce qui a causé la création d'une instance et tout ce qui lui est arrivé (p. 160).

**Définition** : « every operational command executed on any given Aggregate instance […] will publish at least one Domain Event » décrivant le résultat ; chaque événement est stocké dans un EVENT STORE dans l'ordre ; la reconstitution rejoue du plus ancien au plus récent (p. 161). Vernon signale que la définition est « a moving target », encore débattue (p. 161).

**Performance et snapshots.** Rejouer des centaines de milliers d'événements est intenable. Un processus d'arrière-plan sérialise l'état de l'AGGREGATE à un point de l'historique ; on instancie depuis le snapshot puis on rejoue les événements postérieurs. Le seuil (50, 100) est une heuristique d'équipe (p. 161-162).

**Ce que cela change** (p. 162) : c'est une solution **technique**, pas une obligation du DDD — on peut publier des DOMAIN EVENTS sans EVENT SOURCING ; il **remplace** l'ORM ; les événements, souvent binaires, ne sont pas interrogeables ; le REPOSITORY ne garde qu'une lecture par identité ; les AGGREGATES n'ayant pas de getters, il faut CQRS, « hand-in-glove ». Nuance décisive en note : CQRS est praticable **sans** EVENT SOURCING ; « the opposite is not usually practical » (p. 162).

**Justifications techniques** : débogage par historique explicite ; débit très élevé (ajout à une seule table) ; mise à l'échelle et réplication du modèle de requête (p. 162). **Justifications métier** (p. 163) : **patcher** l'Event Store avec des événements correctifs, piste d'audit intégrée ; **annuler / refaire** en rejouant des jeux d'événements ; répondre à des questions **« what if? »** en rejouant l'historique réel sur des AGGREGATES modifiés — une autre voie vers la BI.

---

## 10. DATA FABRIC et grille distribuée (p. 163-168)

Section confiée à Wes Williams. Les bases relationnelles deviennent des goulots à très grande échelle et pour le « big data » (p. 163). Data Fabric et Grid Computing ne sont pas identiques mais souvent confondus, y compris par le marketing ; le chapitre retient **Data Fabric**, plus riche (p. 163, n. 12).

**Adéquation au modèle.** Les caches distribués accueillent naturellement les objets de domaine et servent d'**AGGREGATE STORES** : clé = identité globale de l'AGGREGATE, valeur = état sérialisé (p. 164). « their distributed caches easily accommodate the persistence of domain objects » (p. 164) — d'où des cycles de développement raccourcis. Certains stores NoSQL jouent le même rôle (p. 164, n. 15).

**Réplication.** Un cache mono-nœud est un point de défaillance unique ; un cache multi-nœuds répliqué est fiable. On choisit la redondance selon la probabilité de défaillance simultanée, et on **arbitre entre redondance et performance** — le nombre de réplicas avant commit complet pèse sur la latence (p. 165). Primaire et secondaires ; panne du primaire → bascule et promotion ; retour → réplication vers l'ancien primaire, redevenu secondaire (p. 165). Les nœuds de fail-over assurent la **livraison garantie** des événements : mises à jour et événements ne sont jamais perdus (p. 165).

**Fabrics événementielles.** Attention : les événements techniques de niveau cache (réinitialisation) ou d'entrée (création, mise à jour) « should not be confused with Domain Events » (p. 165). Pour publier de vrais DOMAIN EVENTS depuis les AGGREGATES, il faut souvent hériter d'un type du framework (`EntryEvent`) — « a small price to pay » (p. 165). Le publisher place les événements dans une région dédiée, livrés en synchrone ou asynchrone ; l'entrée est retirée une fois pleinement acquittée, ce qui suppose publication vers une file/bus et/ou rafraîchissement du modèle CQRS (p. 166). Les abonnés peuvent synchroniser d'autres AGGREGATES : la cohérence éventuelle est alors **garantie par l'architecture** (p. 166).

**Continuous Queries.** Le client enregistre une requête ; la Fabric le notifie des changements qui la satisfont. Usage naturel : des composants d'UI qui écoutent les changements affectant la vue courante (p. 166). Le couplage avec CQRS est direct : si le modèle de requête vit dans la Fabric, les vues n'ont plus à courir après les mises à jour, elles sont rafraîchies juste à temps (p. 166) — une réponse directe au problème de latence laissé ouvert en section 8.

**Traitement distribué.** La Fabric répartit le traitement sur ses caches répliqués et agrège les résultats. L'executive d'un Process peut être une **GemFire Function** ou un **Coherence Entry Processor**, exécutés en parallèle et servant de command handlers, avec un filtre optionnel sur les AGGREGATES ciblés (p. 167). Le client lance l'exécution avec filtre, arguments et collecteur ; l'agrégateur accumule les réponses et renvoie une réponse unique (p. 167-168). Nuance finale : « a Process is not of necessity an Event-Driven concept » — il fonctionne avec d'autres approches concurrentes et distribuées (p. 168).

---

## 11. Tableau comparatif des styles

| Style | Ce qu'il garantit | Ce qu'il coûte | Quand le livre le retient | Page |
|---|---|---|---|---|
| LAYERS | séparation des préoccupations, dépendances descendantes | règle violée dès qu'un REPOSITORY technique est implémenté ; code difficile à tester | systèmes N-tiers simples, un seul tier + base ; point de départ, pas destination | 119-123 |
| DIP | domaine et infrastructure dépendent d'abstractions du domaine | infrastructure *au-dessus* ; injection/factory à câbler ; la notion de couches se dissout | dès qu'il faut tester le cœur sans UI ni persistance | 123-125 |
| HEXAGONAL | symétrie entrées/sorties, intérieur qui ne fuit pas, testabilité avant tout choix technique | discipline de frontière, adapters à écrire, ports au vocabulaire flou | fondation par défaut ; greenfield ; clients variés | 125-130 |
| SOA | services interopérables, contrat, autonomie, composabilité | ambiguïté sémantique ; contextes minuscules si l'endpoint dicte la taille | plusieurs services techniques pour un même business service | 130-133 |
| REST | couplage lâche, scalabilité, ressources adressables, cache, HATEOAS | style à respecter réellement ; interface à découpler du modèle | clients nombreux et hétérogènes ; système exposé durablement | 133-138 |
| CQRS | vues optimisées, écriture épurée, vues jetables | deux modèles, deux stores, cohérence éventuelle, UX à adapter | UI complexe ou vues traversant plusieurs AGGREGATES | 138-147 |
| EDA / PIPES AND FILTERS | découplage par messages, parallélisme, étapes remplaçables | dépendance au bus et aux types d'événements ; pipeline peu souple | traitement distribué, collaboration entre BOUNDED CONTEXTS | 147-153 |
| LONG-RUNNING PROCESS | suivi de complétion, parallélisme distribué, reprise | cohérence éventuelle, compensation, idempotence, time-outs | tâches longues, legacy à forte latence, montée en charge | 153-159 |
| EVENT SOURCING | historique complet, rejeu, audit, débit d'écriture | remplace l'ORM, événements non requêtables, snapshots, CQRS quasi obligatoire | exigence métier ou légale de tracer chaque changement | 160-163 |
| DATA FABRIC | persistance naturelle des AGGREGATES, réplication, événements garantis, calcul distribué | infrastructure spécialisée, arbitrage redondance/performance | très grande échelle, big data, Continuous Queries | 163-168 |

---

## 12. Tableau CQRS / EDA

| Mécanisme | Problème résolu | Piège nommé | Page |
|---|---|---|---|
| Séparation commande / requête | vues traversant plusieurs AGGREGATES | complexité accidentelle si l'UI est simple | 139, 147 |
| Query processor dédié | requêtes d'affichage sans modèle | DTO et assembleurs superflus | 141 |
| Modèle de requête dénormalisé | performance et simplicité d'affichage | une table par vue devient ingérable (25 traders) | 142 |
| Vues de table par rôle | sécurité au niveau des colonnes visibles | `materialized views` coûteuses en écriture | 142 |
| Command handler catégorisé | simplicité | responsabilités mélangées | 143 |
| Command handler dédié | redéploiement et scalabilité ciblés | multiplication des classes | 143 |
| Command handler messaging | découplage temporel, résilience | style asynchrone adopté par défaut | 143-144 |
| DOMAIN EVENT en fin de commande | mise à jour du modèle de requête | événement trop pauvre pour reconstituer l'état | 144-145 |
| Mise à jour synchrone | cohérence totale | temps de traitement, SLA menacée | 145 |
| Mise à jour asynchrone | débit, indépendance des stores | latence imprévisible, UI jamais sûre d'être à jour | 145-146 |
| Rejeu d'événements | nouvelle vue sans ETL | impossible si les événements requis manquent | 146 |
| ETL depuis le store de commande | vue initialisable sans Event Store | décalage et complexité de transformation | 146 |
| Affichage des paramètres soumis | masquer la latence au premier écran | « a bit of a trick », ne vaut que pour l'auteur | 146 |
| Horodatage de fraîcheur | informer les autres utilisateurs | « hack or artifice » pour certains ; tests requis | 147 |
| PIPES AND FILTERS | découper un gros traitement en étapes | pipeline rigide, moins souple qu'un shell | 149-153 |
| Identité de Process | rattacher les complétions au bon processus | événements orphelins si l'identité manque | 156 |
| Executive + tracker en AGGREGATE | éviter une machine à états séparée | le suivi du Process devient une responsabilité du modèle de domaine | 156 |
| Déduplication / état idempotent | livraison multiple | complexité si le bus ne garantit pas l'unicité | 157-158 |
| Time-out passif | simplicité | processus zombie si un événement manque | 158 |
| Time-out actif | détection fiable | ressources, course avec l'événement de complétion | 158 |
| Snapshots d'AGGREGATE | rejeu trop long | seuil à calibrer, stockage supplémentaire | 161-162 |
| Patch / undo / what-if | correction, simulation, BI | implications légales et métier à assumer | 163 |
| Continuous Query + CQRS | vues rafraîchies juste à temps | dépendance à la Fabric | 166 |

---

## 13. Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| Un style est choisi avant les exigences fonctionnelles | sans exigences, aucun choix architectural n'est fondé | 113 |
| Un style est présent « au cas où » | il faut le justifier ou l'éliminer | 113 |
| L'APPLICATION SERVICE contient des décisions métier | la logique fuit, le modèle devient anémique | 121 |
| La couche UI valide des règles métier profondes | ces validations appartiennent au modèle | 120 |
| Un objet du domaine référence une classe d'infrastructure | couplage interdit, même sous LAYERS | 122-123 |
| Un endpoint REST ou un type de message définit un BOUNDED CONTEXT | fragmentation du langage, contextes minuscules | 132 |
| L'API REST expose directement les objets du domaine | interface fragile, chaque changement casse les clients | 136-137 |
| CQRS est adopté pour « moderniser » une UI simple | complexité accidentelle | 140, 147 |
| Les commandes passent en asynchrone dès le départ | à réserver aux besoins de scalabilité | 144 |
| Un handler de commande en appelle un autre | couplage qui bloque le redéploiement indépendant | 144 |
| L'équipe suppose qu'une vue est à jour juste après une commande | il faut concevoir pour le pire cas | 146 |
| Une LONG-RUNNING PROCESS est traitée comme une transaction distribuée | le pattern n'a rien à voir avec elles | 159 |
| La compensation est plus complexe que le chemin de succès | envisager un workflow métier ou la tolérance à l'échec | 159 |
| Les événements de cache sont pris pour des DOMAIN EVENTS | confusion explicite et coûteuse | 165 |
| Un AGGREGATE expose des getters alors qu'EVENT SOURCING est utilisé | il faut requêter autrement, d'où CQRS | 162 |
| On adopte EVENT SOURCING sans besoin de traçage | solution technique lourde, à justifier | 162 |

---

## 14. Ce que le livre interdit

1. **Choisir une architecture sans exigences fonctionnelles.** « you cannot determine the necessary software qualities without functional requirements » (p. 113).
2. **Conserver une influence architecturale injustifiable.** La règle est binaire : justifier ou éliminer (p. 113).
3. **Mettre de la logique métier dans l'UI ou dans l'APPLICATION SERVICE.** L'un comme l'autre signale un modèle anémique (p. 120-121).
4. **Coupler les objets du cœur du domaine à l'infrastructure.** « we should absolutely avoid that altogether » (p. 122).
5. **Laisser un endpoint technique dicter la taille d'un BOUNDED CONTEXT.** Cela fragmente l'UBIQUITOUS LANGUAGE (p. 132).
6. **Exposer le modèle de domaine directement en REST.** L'interface casse à chaque évolution interne (p. 136-137).
7. **Faire de CQRS ou de l'asynchrone un choix par défaut.** CQRS ne se justifie que par la sophistication des vues, le messaging par la scalabilité (p. 140, 144, 147).
8. **Traiter une LONG-RUNNING PROCESS comme une transaction distribuée.** Elle exige cohérence éventuelle, idempotence, time-outs et reprise (p. 159).
9. **Confondre événements techniques de cache et DOMAIN EVENTS** (p. 165).

---

## 15. Décision : trois questions à poser

- **Quel risque ce style réduit-il ?** Sans réponse, il est retiré (p. 113).
- **Quel cas d'usage définit la frontière ?** L'intérieur se découpe par usage, jamais par client (p. 127).
- **Quel besoin métier justifie le coût ?** CQRS et EVENT SOURCING se décident par le besoin, pas par l'attrait technique (p. 147, 162).
