# Chapitres 5 et 6 — Entities et Value Objects (p. 171-264)

Deux chapitres, une seule question posée deux fois : **ce concept a-t-il une individualité ?** Si oui, il faut lui donner une identité, décider qui la produit, quand, et la protéger. Si non, il faut le rendre immuable, remplaçable, et le persister sans laisser la base dicter sa forme.

Vernon ajoute à Evans quatre choses que le livre bleu laisse implicites : les **quatre stratégies d'identité** et leur coût (p. 173-183) ; le **moment** de génération et le bug qu'il provoque dans un `Set` (p. 180, 184-185) ; l'**identité surrogate** imposée par l'ORM et la manière de la cacher (p. 186-188) ; les **six caractéristiques** du VALUE OBJECT, puis leur test, leur implémentation et cinq stratégies de persistance (p. 221-263).

Fil rouge : « les développeurs ont tendance à se concentrer sur les données plutôt que sur le domaine » (p. 171). Le chapitre 5 défait cette habitude ; le chapitre 6 en tire les conséquences.

---

## 1. Pourquoi une ENTITY (p. 171-173)

On modélise en ENTITY quand l'**individualité** compte : distinguer l'objet de tous les autres est une contrainte obligatoire. Une ENTITY est « une chose unique, capable de changer continuellement sur une longue période » (p. 172). Les changements peuvent être si étendus que l'objet paraît méconnaissable ; il reste le même **par identité**. Ce qui la sépare du VALUE OBJECT tient en deux traits : « l'identité unique et la mutabilité » (p. 172).

Trois conséquences :

- **Le suivi des changements n'est pas obligatoire.** On peut juger que la forme actuelle implique assez des états antérieurs et renoncer à tracer chaque détail (p. 172).
- **L'usage détourné est fréquent.** « L'usage inapproprié arrive bien plus souvent qu'on ne le croit » (p. 172) : beaucoup de concepts devraient être des Values.
- **Le CRUD est une branche assumée.** Si modéliser en Value est désagréable, DDD n'est peut-être pas adapté et un système CRUD fera gagner temps et argent (p. 172). Le vrai coût est ailleurs : trop d'entreprises développent « des éditeurs de tables de base de données glorifiés ».

La règle d'Evans citée p. 173 :

> Faire de l'identité la définition première de la classe. […] Le modèle doit définir ce que signifie être la même chose.

**À retenir** : avant de créer une classe, demander si l'on doit pouvoir dire « c'est le même » à travers des changements. Sinon, l'identité ajoutée est un mensonge coûteux.

---

## 2. Les quatre stratégies d'identité (p. 173-183)

Vernon les énumère de la plus simple en apparence à la plus complexe (p. 173-174). Un VALUE OBJECT peut servir de **porteur d'identité** : immuable, donc identité stable, et le comportement propre à ce type d'identité est centralisé au lieu de fuir dans le modèle et chez les clients (p. 173).

### 2.1 L'utilisateur fournit l'identité (p. 174-175)

Deux complications : **l'identité peut être unique et incorrecte** (le titre d'un `Forum` mal orthographié puis corrigé : quel coût du changement ?), et **l'immuabilité entre en conflit avec la correction**. L'**approbation par workflow** convient mal aux domaines à haut débit, mais se justifie quand l'identité lisible servira « pendant des années dans toute l'entreprise » (p. 175).

Échappatoire : garder les valeurs saisies comme **propriétés de matching**, sans en faire l'identité. Elles se modifient alors dans le cours normal de la vie de l'ENTITY (p. 175).

### 2.2 L'application génère l'identité (p. 175-178)

Le procédé décrit concatène temps en millisecondes, adresse IP, identité de la fabrique dans la JVM et nombre aléatoire : 128 bits, 32 ou 36 caractères hexadécimaux (p. 175). En Java, `java.util.UUID` le remplace ; le type 4 s'appuie sur `SecureRandom`, le type 3 sur un condensé de nom (p. 176).

- **Rapide, sans interaction extérieure** : « l'UUID est une identité relativement rapide à générer, sans interaction avec l'extérieur » (p. 176).
- **Cache possible** : une perte au redémarrage ne crée pas de trous, les valeurs sont manufacturées (p. 176).
- **Coût mémoire possible** : un `long` de 8 octets, voire un entier de 4 octets, suffit alors (p. 177).
- **Ne pas l'afficher** : « nous ne voulons normalement pas afficher un UUID dans nos vues » (p. 177).

Deux raffinements : un ou quelques segments d'UUID suffisent pour l'identité **locale** d'une ENTITY interne à un AGGREGATE, la racine exigeant une identité globale (p. 177) ; et une identité composite lisible (`APM-P-08-14-2012-F36AB21C`) encode contexte, type, date et segment d'UUID (p. 177).

Cette chaîne ne reste pas un `String` : un VALUE OBJECT d'identité (`ProductId`) cache le format et expose `creationDate()` sans que le client connaisse le format brut (p. 177-178). Pour la racine d'agrégat, Vernon place la génération dans le **Repository**, via `nextIdentity()` (p. 178).

### 2.3 La persistance génère l'identité (p. 179-182)

Une séquence ou une colonne auto-incrémentée produit toujours une valeur unique, sur 2, 4 ou 8 octets — 32 767, 2 147 483 647 et 9 223 372 036 854 775 807 valeurs (p. 179).

Le prix : **performance** (aller chercher chaque valeur peut être nettement plus lent que générer en application), **cache et trous** (un redémarrage perd des valeurs ; si les trous sont inacceptables, le cache n'est pas praticable), et **préallocation seulement si la génération tardive suffit** (p. 179). Vernon montre l'émulation d'une séquence portable sur MySQL avec `product_seq` et `LAST_INSERT_ID()`, puis `nextIdentity()` en JDBC pour générer **avant insertion** (p. 180-182).

### 2.4 Un autre BOUNDED CONTEXT assigne l'identité (p. 183)

L'**appariement exact** est préférable (compte, nom d'utilisateur, e-mail, symbole unique). L'appariement **flou** renvoie zéro, un ou plusieurs résultats, et l'utilisateur choisit ; l'identité retenue devient locale, quelques propriétés pouvant être copiées (p. 183).

La maintenance de l'ENTITY dépend alors de systèmes externes. La synchronisation passe par des **Domain Events** : le contexte local s'abonne et traduit. L'autonomie gagnée restreint les recherches aux objets locaux — ce n'est pas du cache, c'est une **traduction** (p. 183). Verdict : « la plus complexe des stratégies de création d'identité », à utiliser « aussi prudemment que possible ».

---

## 3. Le moment de génération (p. 180, 184-185)

Deux définitions : **tôt**, avant la persistance ; **tard**, au moment de la persistance (p. 180).

Le cas tard est le plus simple : le client instancie, ajoute au Repository, l'identité n'existe qu'après l'insertion (p. 184). Deux problèmes :

**Le Domain Event part sans identité.** Publié à la fin de l'instanciation, avant l'ajout au Repository, il « ne contiendrait pas l'identité valide du nouveau Produit » (p. 184). Il faut générer tôt : le client demande `nextIdentity()` et le passe au constructeur.

**Le `Set` avale les nouvelles ENTITIES.** Deux ENTITIES neuves ont la même identité provisoire (`null`, `0`, `-1`). Si `equals()` compare l'identité, elles paraissent identiques : seule la première est conservée. C'est « un bug douteux dont la cause première est d'abord difficile à comprendre et à corriger » (p. 185).

Deux issues : générer **tôt**, ou refactorer `equals()` sur d'autres attributs, « comme pour un VALUE OBJECT », avec un `hashCode()` cohérent. En multi-tenant, `tenantId` fait partie de l'identité (p. 185). Préférence explicite : l'assignation précoce, pour que `equals()` et `hashCode()` restent fondés sur l'identité unique.

---

## 4. Identité surrogate (p. 186-188)

Hibernate veut le type natif de la base, souvent une séquence numérique. La solution est d'avoir **deux identités** : celle du domaine, et la **surrogate**, créée pour l'ORM seule (p. 186).

Mise en œuvre : un attribut (`long` ou `int`), une colonne avec contrainte de clé primaire, un élément `<id>`. « Cela n'a rien à voir avec l'identité spécifique au domaine » (p. 186).

**Il faut cacher le surrogate** : sa visibilité « constitue une fuite de persistance » (p. 186-187). Le mécanisme est un **Layer Supertype**, `IdentifiedDomainObject`, avec `id()` et `setId()` en `protected`, donc invisibles hors du MODULE ; on peut descendre à `private`, Hibernate utilise la réflexion sur tout niveau de visibilité (p. 187).

Point clé : **l'identité de domaine n'a pas à être la clé primaire**. Sur `tbl_user`, la clé primaire est le surrogate, tandis que `tenant_id_id` et `username` forment une clé unique de domaine (p. 188). Le surrogate sert de clé étrangère, préserve l'intégrité référentielle et facilite les jointures de lecture d'agrégats.

---

## 5. Stabilité de l'identité (p. 188-190)

« Dans la plupart des cas, l'identité unique doit être protégée de la modification et rester stable pendant toute la vie de l'ENTITY » (p. 188).

Mesures : cacher les setters aux clients, poser des **gardes** contre l'ENTITY elle-même. `setUsername()` est un invariant **modify-once** : si la valeur est déjà non nulle, `IllegalStateException` ; si l'argument est nul, `IllegalArgumentException` (p. 189). Le setter est `protected`, auto-encapsulé, appelé une fois par le constructeur.

Détail ORM : le constructeur sans argument laisse l'attribut à `null`, ce qui permet à Hibernate de réhydrater proprement ; l'accès **par champ** contourne complètement les accesseurs (p. 190). Le test `testUsernameImmutable()` vérifie que le garde tient : un garde non testé est une intention, pas une contrainte.

---

## 6. Découvrir les entités et leur comportement (p. 191-200)

L'équipe CollabOvation a d'abord fait de la modélisation entité-relation **en Java** : trop de colonnes, trop de tables, un « Anemic Domain Model » de getters et setters (p. 191). Le corrigé n'est pas technique : recentrer sur l'UBIQUITOUS LANGUAGE.

### 6.1 Deux signaux de langage

Le mot **« change »** revient sous plusieurs formes : on tient probablement une ENTITY — mais « change » peut aussi vouloir dire « remplacer la Value » (p. 192). Le mot **« authenticated »** tranche : il implique une résolution de recherche. « Si une chose doit être trouvée parmi beaucoup, vous avez besoin d'une identité unique » (p. 192).

L'affinage des exigences fait le reste. « Les utilisateurs existent sous le contrôle d'une location » devient : les locations permettent l'enregistrement **par invitation** ; elles peuvent être actives ou désactivées ; un utilisateur ne s'authentifie que si sa location est active (p. 193).

### 6.2 Identité et attributs

- `Tenant` reçoit un **UUID complet** généré par l'application, justifié par l'unicité et par la sécurité : difficile à reproduire au hasard (p. 194).
- L'identité de location devient un VALUE OBJECT `TenantId`, utilisé pour « strier » les ENTITIES de chaque abonné ; le typage fort évite la mauvaise valeur (p. 194).
- `Tenant.name` reste un `String` : pas de comportement propre, sert à la résolution de requêtes (p. 194-195).
- `User.username` est unique **dans la location**, pas entre locations (p. 195).
- Le mot de passe n'est jamais stocké en clair ; un service d'encryption est anticipé (p. 195).
- **Le mot de passe n'est pas une identité** : il peut changer, et certains services doivent trouver un `User` sans mot de passe pour vérifier un rôle. L'idée d'un `SecurityPrincipal` est notée, pas retenue (p. 195-196).

### 6.3 Le comportement plutôt que l'état

Un booléen `active` n'apprend rien, et `setActive(boolean)` ne dit pas le langage du domaine. Les setters publics ne sont acceptables que si le langage les autorise et « habituellement seulement quand il ne faut pas plusieurs setters pour satisfaire une seule requête » (p. 197) : les setters multiples rendent l'intention ambiguë et compliquent la publication d'un Domain Event unique.

La réponse est une interface révélant l'intention : `activate()`, `deactivate()`, puis `isActive()` — découvert en écrivant le test avant l'implémentation (p. 197-198). Le test a payé deux fois : il a validé l'interface et révélé un `AuthenticationService`, coordinateur qui vérifie d'abord que la location est active (p. 198).

### 6.4 Séparer les responsabilités

`Person` est une classe distincte pour ne pas surcharger `User` ; `Name` et `ContactInformation` sont des Values (p. 199). Faut-il exposer `Person` aux clients ? Un `User` pourrait être un système externe. La réponse retenue est de porter le comportement personnel sur `User`, plus général, pour éviter un refactoring client plus tard — après des tests d'exploration (p. 199-200).

Le mot de passe chiffré n'est **jamais** exposé hors de la frontière d'agrégat ; seul `AuthenticationService` y accède (p. 200). Toute modification réussie publie un Domain Event, pour le suivi des changements et la synchronisation des abonnés externes (p. 200).

---

## 7. Rôles et responsabilités (p. 200-205)

« Les interfaces déterminent les rôles d'une classe qui les implémente » (p. 200) ; sans interface explicite, la classe a le rôle implicite de ses méthodes publiques.

Faire porter plusieurs rôles à un objet est possible (`HumanUser implements User, Person`), mais se complique si `User` peut aussi être un `System`. Généraliser en `Principal` puis déléguer par forwarding produit l'**object schizophrenia** : les délégués ne connaissent pas l'identité de l'objet d'origine. « La délégation est un bon choix de design seulement quand elle simplifie plus qu'elle ne complique » (p. 203).

Deux issues : des **interfaces de rôle à grain fin**, une opération chacune, façon Udi Dahan (`IAddOrdersToCustomer`, `IMakeCustomerPreferred`), ou des interfaces qui **cachent l'implémentation** en n'exposant que ce que le client doit utiliser (p. 203-205).

Le grain fin a un bénéfice technique : la stratégie de chargement peut dépendre du rôle (`session.Get<IMakeCustomerPreferred>(id)`), et une validation spécifique peut être accrochée au rôle (p. 204). Il évite la schizophrénie, la classe implémentant elle-même le comportement. Mais Vernon ne vend pas la solution : « il est juste de demander s'il existe un avantage de modélisation distinct » (p. 204). Règle finale : « l'UBIQUITOUS LANGUAGE doit l'emporter sur toute préférence technique » (p. 205).

---

## 8. Construction (p. 205-207)

Le constructeur doit capturer **assez d'état pour identifier l'objet et permettre de le retrouver**. Identité générée tôt → paramètre. ENTITY requêtée par nom → ces valeurs aussi (p. 205).

Si l'ENTITY porte un invariant — un état qui doit rester transactionnellement cohérent —, l'état qui le satisfait vient du constructeur (p. 205). Chez `User`, `tenantId`, `username`, `password` et `person` ne peuvent jamais être nuls : le constructeur délègue à des setters internes qui lèvent une exception (p. 206). C'est l'**auto-encapsulation**, et ces assertions sont des **gardes** (p. 207).

Pour les instanciations complexes, une FACTORY s'impose : le constructeur de `User` est `protected`, donc seul le MODULE le voit, et `Tenant.registerUser()` garantit que le `tenantId` du `User` et celui du `Person` sont cohérents (p. 207).

---

## 9. Validation (p. 208-216)

Trois niveaux, parce que trois échecs distincts : tous les attributs valides ne font pas un objet valide ; un objet valide ne fait pas une composition valide (p. 208).

### 9.1 Attributs : gardes et design par contrat

L'auto-encapsulation permet un contrôle simple. Vernon précise qu'il parle d'**assertions** suivant le design par contrat — préconditions, postconditions, invariants —, pas d'une classe de validation séparée (p. 208).

`EmailAddress` illustre quatre préconditions : non nul, non vide, 100 caractères maximum, format conforme (p. 209). Le débat sur le « defensive programming » est tranché pragmatiquement : laisser la taille à la base peut produire `ORA-01401: inserted value too large for column`, message inexploitable où l'on ne sait même pas quelle colonne a débordé (p. 211) ; et le domaine peut lui-même contraindre une longueur, à cause d'un legacy intégré.

Quand un Whole Value est assigné à une propriété d'ENTITY, « il n'y a aucun moyen de se garder contre un état insensé si les petits attributs du Value ne sont pas gardés » (p. 210).

### 9.2 Objet entier : validation différée et Specification

Valider un objet entier exige tout son état, plus une **Specification** (Evans & Fowler) ou une **Strategy** (Gamma) (p. 211). Le pattern utile est la **Deferred Validation** de Ward Cunningham : « une classe de vérification qui doit être différée jusqu'au dernier moment possible » (p. 211).

Deux avertissements : **ne pas enfouir la validation dans l'ENTITY** (elle change souvent plus vite que l'objet, qui a déjà la responsabilité de son comportement) ; **ne pas s'arrêter à la première erreur** (le processus doit collecter un ensemble complet de résultats) (p. 211).

Structure : un `Validator` abstrait, un `ValidationNotificationHandler`, des sous-classes concrètes (`WarbleValidator`). Le handler peut avoir une méthode par condition (`handleWarpedWarble()`), ce qui découple les messages ; encore mieux, placer le traitement **dans la méthode de vérification** (p. 212-214).

Déclenchement : un `validate()` sur un Layer Supertype `Entity`, avec implémentation par défaut vide, si bien que toute sous-classe peut être validée sans risque (p. 214-215). L'ENTITY ne valide pas elle-même : elle **décide qui la valide**, ce qui soulage les clients et permet à la validation de changer à son propre rythme.

### 9.3 Composition : Domain Service et bon moment

Pour un cluster d'ENTITIES ou plusieurs AGGREGATES, la validation différée passe par un **Domain Service**, qui utilise des Repositories pour lire les agrégats nécessaires (p. 215). Un agrégat peut être dans un état intermédiaire : le modèle porte alors un statut qui empêche la validation, puis publie un Domain Event (`WarbleTransitioned`) pour signaler qu'elle est désormais appropriée (p. 215-216).

---

## 10. Change tracking (p. 216-217)

Par définition, une ENTITY **n'exige pas** le suivi de ses changements : il suffit de supporter son état changeant (p. 216). Mais les experts métier peuvent tenir à certains événements.

La méthode la plus praticable est **Domain Events + Event Store** : un type d'événement par commande importante qui altère l'état, publié à la fin de la commande, enregistré par un abonné (p. 216). Les experts ne se soucient pas de tout ; l'équipe technique peut tout tracer pour des raisons techniques : c'est l'**Event Sourcing** (p. 217).

---

## 11. VALUE OBJECT : définition et caractéristiques (p. 219-221)

Exemples : nombres, chaînes, dates, heures, nom complet composé, devise, couleur, téléphone, adresse postale (p. 219).

Thèse contre-intuitive, énoncée sans détour : « nous devrions nous efforcer de modéliser avec des VALUE OBJECTS plutôt qu'avec des ENTITIES partout où c'est possible » (p. 220). Mieux : même quand un concept doit être une ENTITY, son design devrait pencher vers le **conteneur de Values** plutôt que vers le conteneur d'ENTITIES enfants.

Raison : « les types qui mesurent, quantifient ou décrivent des choses sont plus faciles à créer, tester, utiliser, optimiser et maintenir » (p. 220). Le coût de l'entity-think est documenté : les équipes SaaSOvation ont suivi « le mode de pensée populaire selon lequel chaque élément du modèle devait correspondre à sa propre table » ; chaque objet avait une clé primaire, le modèle est devenu un grand graphe coûteux (p. 220).

La définition d'Evans est citée (p. 220) :

> Quand seuls les attributs importent, classifiez l'élément comme VALUE OBJECT. […] Traitez-le comme immuable. Ne lui donnez aucune identité.

Vernon ajoute : « même les designers expérimentés butent sur ce choix de temps en temps » (p. 220).

### Les six caractéristiques (p. 221)

Un concept est candidat s'il possède **la plupart** de ces traits : il **mesure, quantifie ou décrit** ; il peut être **immuable** ; il forme un **tout conceptuel** ; il est **complètement remplaçable** ; il se compare par **égalité de valeur** ; il fournit un **comportement sans effet de bord**.

---

## 12. Mesure, quantifie, décrit (p. 221)

Un vrai VALUE OBJECT « n'est pas une chose du domaine » : c'est un concept qui mesure, quantifie ou décrit une chose. Une personne a un âge ; l'âge n'est pas une chose, il quantifie des années vécues. Une personne a un nom ; le nom dit comment on l'appelle (p. 221). Ce trait est lié au tout conceptuel : la description n'a de sens que comme unité.

---

## 13. Immuabilité (p. 221-223)

« Un objet qui est une Value est inchangé après sa création » (p. 221). On passe au constructeur tous les objets dont l'état dépend — directement les attributs, ou des objets servant à les dériver (p. 222).

Nuance capitale : **l'instanciation seule ne garantit pas l'immuabilité**. Après construction, aucune méthode, publique ou cachée, ne doit modifier l'état. Dans `BusinessPriority`, seuls `setRatings()` et `initialize()` peuvent muter, parce qu'ils ne servent que dans la portée de construction ; le setter est privé (p. 222).

Des références à des ENTITIES sont parfois portées, avec prudence : si l'ENTITY change, le Value change, ce qui viole l'immuabilité. Elles doivent servir la **composition, l'expressivité et la commodité**, jamais le projet de muter l'ENTITY à travers le Value (p. 222). Test de décision : « si vous pensez que l'objet doit être muté par son comportement, demandez-vous pourquoi c'est nécessaire » (p. 223). Si l'immuabilité n'a pas de sens, c'est une ENTITY.

---

## 14. Tout conceptuel (p. 223-226)

Un Value peut avoir un, quelques ou plusieurs attributs. Chacun contribue à un tout ; séparé, il ne dit plus rien. Ce n'est pas un regroupement : « le regroupement en soi n'accomplit pas grand-chose si le tout ne décrit pas adéquatement une autre chose du modèle » (p. 223).

Exemple de Ward Cunningham : `{50 000 000 dollars}` a deux attributs qui, séparés, décrivent autre chose ou rien. Le modèle incorrect expose `amount` et `currency` indépendamment ; le client doit savoir les utiliser ensemble. Le modèle correct expose une propriété `worth` de type `MonetaryValue` (p. 223-224). Deux raffinements : `currency` en `String` devrait devenir `Currency`, et `name` en `String` devrait devenir `ThingName`, sinon la logique de capitalisation fuit chez le client, qui fait `substring` et `toUpperCase` (p. 224-225).

**Les constructeurs font partie du pattern.** « Vous ne devez pas permettre que les attributs d'un Value soient peuplés après construction, comme pour construire le tout pièce par pièce » (p. 225) : l'état final est garanti atomiquement.

Dernier argument contre les types de base : patcher `Double` avec `convertToCurrency()` est un triple échec — le comportement se perd dans les responsabilités génériques du flottant, `Double` n'a aucune compréhension des devises, et la classe ne dit rien du domaine (p. 226).

---

## 15. Remplaçabilité (p. 226-227)

Un Value immuable est détenu par une ENTITY **tant que son état constant décrit le tout correct**. Sinon, on remplace le Value entier (p. 226).

L'analogie avec les entiers est volontaire : on ne transforme pas `3` en `4`, on affecte `4` à `total`. C'est exactement ce que fait le remplacement pour un Value complexe : `FullName("Vaughn", "Vernon")` devient `FullName("Vaughn", "L", "Vernon")` par affectation d'une nouvelle instance (p. 226-227). Corollaire de revue : si l'on crée une ENTITY **parce que** les attributs doivent changer, l'hypothèse doit être challengée.

---

## 16. Égalité par valeur (p. 227-228)

Deux Values sont égaux si leurs **types** et leurs **attributs** sont égaux (p. 227). Conséquence puissante : parmi plusieurs instances égales, n'importe laquelle peut être assignée à une propriété sans changer sa valeur.

`equals()` compare donc la classe exacte, puis chaque attribut via ses accesseurs — ce qui autorise les attributs dérivés et suppose un `hashCode()` cohérent (p. 227-228).

Cas utile : l'identité d'une racine d'AGGREGATE est un Value. Elle a besoin de l'égalité de valeur et de l'immuabilité, bénéficie du tout conceptuel, et n'a pas besoin d'être remplaçable — une identité de racine ne change jamais — ce qui ne la disqualifie pas (p. 228).

---

## 17. Comportement sans effet de bord (p. 228-231)

Une méthode peut être une **Side-Effect-Free Function** : elle produit un résultat sans modifier son propre état (p. 228). Toutes les méthodes d'un Value immuable doivent l'être. C'est la catégorie des **query methods** de la Command-Query Separation : « demander une question à un objet ne doit pas changer la réponse » (p. 229).

L'exemple expressif est `withMiddleInitial("L")`, qui renvoie un nouveau `FullName` composé des parties existantes et de l'initiale fournie (p. 229) : même résultat que le remplacement manuel, mais la logique métier reste dans le modèle au lieu de fuir chez le client (p. 230).

### Quand un Value référence une ENTITY (p. 230-231)

Faut-il autoriser une méthode de Value à modifier une ENTITY passée en paramètre ? Si elle le fait, est-elle encore sans effet de bord ? « Je dis que non, ou moins facilement » (p. 230).

`businessPriority.priorityOf(product)` est condamné pour trois raisons : le Value dépend de la forme d'une ENTITY alors qu'il devrait ne dépendre que de son type et de ceux de ses attributs ; le lecteur ne sait pas quelles parties du `Product` sont utilisées, donc le modèle perd en clarté ; personne ne peut prouver facilement que l'ENTITY n'a pas été modifiée, donc le test devient difficile (p. 230).

Correction : passer uniquement des Values, par exemple `priority(product.businessPriorityTotals())` (p. 231). Et si un type de base (`float`) sert encore à exprimer un concept du langage, c'est qu'un Value dédié manque.

---

## 18. Intégration minimaliste (p. 232-233)

« Là où c'est possible, utiliser des VALUE OBJECTS pour modéliser les concepts du contexte aval quand des objets du contexte amont y circulent » (p. 232). Le critère est le **nombre de propriétés dont on assume la responsabilité** : moins on en gère, mieux on se porte.

`Moderator` est le cas net. En amont, `User` et `Role` sont deux AGGREGATES riches ; en aval, `Moderator` est un Value qui ne contient **aucun attribut** de `Role` : le nom de la classe capture le rôle joué (p. 233). Il est créé statiquement, sans objectif de synchronisation avec le contexte distant. Ce contrat de qualité « soulage le contexte consommateur d'un fardeau potentiellement lourd » (p. 233).

Exception explicite : si l'objet aval doit être **finalement cohérent** avec l'état partiel d'un agrégat distant, il faut un AGGREGATE en aval. « Mais nous devrions nous efforcer d'éviter ce choix de modélisation là où c'est possible » (p. 233).

---

## 19. Types standard (p. 234-239)

Les **Standard Types** sont des objets descriptifs qui indiquent le type des choses : type de téléphone (`Home`, `Mobile`, `Work`, `Other`), devise d'un `MonetaryValue` (`AUD`, `CAD`, `EUR`, `USD`…), voie d'administration d'un médicament (`IV`, `Oral`, `Topical`) (p. 234).

Bénéfice immédiat : une devise **inexistante** ne peut pas être assignée. Avec un `String`, le modèle peut basculer dans un état invalide — l'exemple est la faute `doolars` (p. 234).

Règle de contexte : un Standard Type peut être une ENTITY dans son contexte natif (corps de normalisation, base corporate). « Si possible, nous devrions nous efforcer de les traiter comme des Values dans notre contexte consommateur » (p. 235). Ils mesurent et décrivent, et une instance de `{IV}` vaut n'importe quelle autre instance de `{IV}` : interchangeables, remplaçables, comparables par valeur.

### Enum plutôt que hiérarchie

Un enum Java est « une façon très simple de supporter un Standard Type » : nombre fini de valeurs, léger, sans effet de bord par convention (p. 236). `GroupMemberType` (`GROUP`, `USER`) en est l'exemple.

Description textuelle dans le modèle ? Souvent non : les descriptions « ne sont généralement valides que dans la couche Interface » et peuvent venir d'une propriété de vue (p. 236) — propriété souvent localisée, donc hors du modèle.

L'enum est aussi un objet **State** élégant : les méthodes par défaut répondent `false`, chaque état les redéfinit pour répondre `true` ; l'état change en remplaçant la valeur (p. 236-237). `BacklogItemStatusType` (`PLANNED`, `SCHEDULED`, `COMMITTED`, `DONE`, `REMOVED`) suit le même procédé (p. 237).

### Alternative : Value partagé immuable

Un Value partagé immuable peut venir d'un stock caché, via un **Standard Type Service** ou une **Factory** — un fournisseur par famille. Le client ignore que les valeurs sont stockées ; l'immuabilité rend le cache sûr (p. 238). Limite : les instances créées statiquement ne se mettent pas à jour quand la base de référence change ; les synchroniser demanderait un mécanisme sur mesure, « ce qui pourrait annuler l'utilité potentielle de cette approche » (p. 239). Décision à prendre dès le départ : ces Values ne seront **jamais** mis à jour dans le contexte consommateur.

Préférence finale : pencher vers l'enum, avec génération de code si la catégorie compte beaucoup d'instances (p. 238-239).

---

## 20. Tester les VALUE OBJECTS (p. 239-243)

Les tests sont présentés **avant** l'implémentation, pour piloter le design et montrer l'usage côté client (p. 239). L'intention n'est pas de prouver que le modèle est blindé, mais de démontrer « comment les objets seront utilisés par les clients et ce que ces clients peuvent attendre » (p. 239).

Formule à retenir : « si nous écrivions un manuel utilisateur du modèle, nous fournirions ces tests comme les exemples de code les plus appropriés » (p. 239).

`BusinessPriority` calcule quatre sorties : coût en pourcentage, valeur totale, pourcentage de valeur, priorité (p. 240). Le protocole de test d'immuabilité est réutilisable : créer l'instance, en faire une **copie par constructeur de copie**, vérifier l'égalité, exécuter le comportement, vérifier que l'instance et sa copie sont **toujours égales** (p. 241-242). La dernière assertion prouve l'absence d'effet de bord ; elle vaut pour `costPercentage()`, `priority()`, `totalValue()`, `valuePercentage()`.

Enfin : « vos tests de modèle devraient avoir du sens pour vos experts du domaine » (p. 243). Des experts non techniques, un peu aidés, doivent comprendre l'usage, les résultats et le respect du langage.

---

## 21. Implémenter (p. 243-249)

Patron d'implémentation de `BusinessPriority` :

- classe **`final`**, `Serializable` — la sérialisation sert aux échanges distants et à certaines stratégies de persistance (p. 244) ;
- **au moins deux constructeurs** : le primaire, avec le complément complet de paramètres, et le **constructeur de copie** (p. 244) ;
- le primaire initialise l'état par des **setters privés** ; lui seul utilise l'auto-délégation (p. 244) ;
- la copie est **superficielle** : elle délègue au primaire. Une copie profonde est rarement nécessaire, et partager des attributs entre Values immuables n'est jamais un problème (p. 244) ;
- un **constructeur sans argument, `protected`**, pour Hibernate (p. 247-248) ;
- `equals()`, `hashCode()`, `toString()` (p. 247) ;
- des **gardes** dans les setters, même s'ils ne servent qu'une fois (p. 248).

Le Value peut porter une **Strategy/Policy** : `costPercentage()`, `priority()`, `riskPercentage()`, `totalValue()`, `valuePercentage()` prennent un `BusinessPriorityTotals` et ne modifient jamais l'instance (p. 245-246). Pas encore de Separated Interface, faute d'une seconde implémentation, mais l'évolution est prévue.

### Nommer fluent

Les méthodes retournent des Values parce que ce sont des query methods, mais **évitent le préfixe `get`** : `valuePercentage()` dit une expression humaine, `getValuePercentage()` une instruction technique (p. 246). Le JavaBean spec a eu « un impact négatif sur le design objet ».

Si un outil exige des getters (EL, OGNL), on passe par un DTO ou un Presentation Model en adaptateur. « Si tout le reste échoue, vous pouvez concevoir vos objets de domaine avec des getters » — mais **jamais** avec des setters publics initialisant l'état : cela violerait l'immuabilité (p. 246).

---

## 22. Persister les VALUE OBJECTS (p. 249-263)

Cadre : on ne persiste pas un Value isolément, mais **avec l'AGGREGATE qui le contient**, à travers son Repository (p. 249). Toutes les stratégies supposent qu'une ENTITY parente détient la référence.

### 22.1 Rejeter la fuite du modèle de données (p. 249-251)

Le cas le plus fréquent est le meilleur : le Value est **dénormalisé dans la ligne de son ENTITY parente**. Stockage et récupération sont propres, optimisés, sans fuite de persistance (p. 249).

Parfois un Value doit être stocké **comme une ENTITY** du point de vue relationnel : sa ligne, sa clé primaire, par exemple pour une collection. Est-ce une raison d'en faire une ENTITY dans le modèle ? Non (p. 249-250).

Les quatre questions qui tranchent (p. 250) : le concept est-il une **chose**, ou mesure-t-il / quantifie-t-il / décrit-il ? Possède-t-il, correctement modélisé, la plupart des caractéristiques du Value ? Envisage-t-on une ENTITY **seulement** parce que la base stocke des lignes ? A-t-on besoin d'une identité unique, de se soucier des instances et d'une continuité de changement ?

Réponse type : « Décrit, Oui, Oui, Non » → VALUE OBJECT. On adapte le stockage, pas le concept.

Règle générale : « concevez votre modèle de données pour votre modèle de domaine, pas votre modèle de domaine pour votre modèle de données » (p. 250). Et : « DDD ne consiste pas à structurer les données de façon normalisée » (p. 251). Intégrité référentielle, index et reporting ont leur place — pas dans la conduite du modèle.

### 22.2 ORM et valeur unique (p. 251-253)

Un seul Value : ses attributs vont dans des **colonnes séparées de la ligne du parent**. Hibernate utilise `<component>`, qui dénormalise tout en gardant le Value interrogeable en SQL (p. 251). Un Value peut en contenir un autre : les `<component>` s'imbriquent, comme `BusinessPriority` qui ne porte qu'un `ratings` de type `BusinessPriorityRatings` (p. 252).

Convention de nommage : le **chemin de navigation** devient le nom de colonne — `businessPriority.ratings.benefit` → `business_priority_ratings_benefit`. Résultat : aucun JOIN pour lire un Value profondément imbriqué, et HQL traduit l'expression objet en colonne (p. 252-253).

### 22.3 Valeurs multiples sérialisées en une colonne (p. 254-255)

On sérialise toute la collection en texte dans une colonne. Trois coûts, énoncés comme critères de refus :

- **Largeur de colonne.** Nombre d'éléments ou taille sérialisée peuvent être indéterminés ; la ligne peut déborder (MySQL InnoDB : 65 535 octets par ligne ; Oracle : 4 000 pour `VARCHAR2`) (p. 254).
- **Interdiction de requêter.** Les attributs ne sont plus utilisables en SQL. Si l'un doit être requêtable, l'option tombe.
- **Type utilisateur Hibernate sur mesure.** Il faut écrire sérialisation et désérialisation — le coût le moins gênant, un seul type bien conçu pouvant servir toutes les collections (p. 254-255).

### 22.4 Valeurs multiples sauvegardées comme entité de base de données (p. 255-259)

Le type Value devient une entité **dans le modèle de données**, avec table et clé primaire. Répétition de l'avertissement : cela ne doit pas en faire une ENTITY dans le domaine (p. 255).

Le surrogate est caché par deux Layer Supertypes : `IdentifiedDomainObject` puis `IdentifiedValueObject`, sous-classe marqueur dont le nom documente le compromis (p. 255-256).

`GroupMember` est un Value collecté par la racine `Group`. Il reçoit un surrogate, est mappé en `<one-to-many>`, et « à tout autre égard nous avons affaire à une entité, mais **seulement du point de vue du modèle de données** » (p. 259).

Fuite résiduelle, assumée : lors d'un remplacement complet de collection, appeler `clear()` avant de réassigner, sinon Hibernate laisse des orphelins (p. 258). En revanche, `remove()` sur un élément unique est couvert automatiquement : aucune fuite dans ce cas.

### 22.5 Table de jointure (p. 260)

Hibernate sait persister une collection dans une table dédiée, avec l'identité du parent en clé étrangère, sans donner de caractéristiques d'entité au Value : `<composite-element>` (p. 260). Trois faiblesses : une **jointure** reste nécessaire ; si la collection est un `Set`, **aucun attribut ne peut être nul**, car ils servent de clé composite pour retrouver et supprimer l'élément ; le Value mappé **ne peut pas lui-même contenir une collection**.

Verdict : « je trouve cette approche de mapping suffisamment limitante pour mériter d'être généralement évitée » (p. 260). Mieux vaut un surrogate bien caché.

### 22.6 Enum-as-state (p. 261-263)

Les enums Java exigent une technique dédiée : « à ce jour, la communauté Hibernate ne supporte pas les enums comme type de propriété prêt à l'emploi » (p. 261). Il faut un **custom user type**. La réponse simple — stocker la représentation textuelle — mène à cette classe `EnumUserType` à écrire (p. 262). Le mapping référence le type par son chemin complet, et la colonne est un `VARCHAR(5)`, assez large pour `GROUP` ou `USER` (p. 262-263).

---

## 23. Tableau de décision ENTITY / VALUE OBJECT

| Situation | Réponse | Page |
|---|---|---|
| Distinguer l'objet de tous les autres est une contrainte obligatoire | ENTITY | 171 |
| L'objet doit changer continuellement, longtemps, en restant « le même » | ENTITY | 172 |
| Le mot « change » revient, et l'on ne veut pas remplacer l'objet entier | ENTITY | 192, 199 |
| Il faut retrouver une instance parmi beaucoup (authentification) | ENTITY | 192 |
| Un agrégat aval doit rester finalement cohérent avec un agrégat distant | ENTITY (AGGREGATE) | 233 |
| Le concept mesure, quantifie ou décrit une chose | VALUE OBJECT | 221 |
| Le concept est remplaçable en bloc quand la description change | VALUE OBJECT | 226 |
| Le concept est un identifiant d'agrégat | VALUE OBJECT | 228 |
| Le concept représente un rôle d'un agrégat amont, sans synchronisation | VALUE OBJECT | 232-233 |
| Le concept est un type descriptif (devise, type de téléphone) | VALUE OBJECT, souvent enum | 234-237 |
| Le seul argument pour une ENTITY est que la base stocke des lignes | VALUE OBJECT | 250 |
| Un booléen ou un nombre simple, auto-suffisant, sans comportement | attribut simple acceptable | 232 |
| Deux attributs décrivent ensemble une mesure (`amount` + `currency`) | VALUE OBJECT (tout conceptuel) | 223-224 |
| Une `String` porte de la logique de domaine | VALUE OBJECT dédié | 225 |
| Un `Double` porte de la logique de devise | VALUE OBJECT dédié | 226 |
| Le concept doit muter par son comportement, sans remplacement possible | ENTITY | 223 |

---

## 24. Tableau des quatre stratégies d'identité

| Stratégie | Qui la génère | Quand | Coût | Page |
|---|---|---|---|---|
| Fournie par l'utilisateur | L'humain, à la saisie ou par sélection | Avant la création | Identité unique mais incorrecte ; correction coûteuse ; workflow ; convient mal au haut débit | 174-175 |
| Générée par l'application | Un algorithme (UUID/GUID, éventuellement composite lisible) | Tôt, avant persistance | Identifiant long et non lisible ; overhead mémoire possible ; à cacher de l'UI | 175-178 |
| Générée par la persistance | Séquence ou auto-incrément | Tard, à l'insertion (ou tôt via une requête dédiée) | Aller-retour base ; trous si cache perdu ; identité absente avant le `save` | 179-182 |
| Assignée par un autre BOUNDED CONTEXT | Le système amont, avec sélection humaine | Avant la création locale | Appariement flou, copie d'état, synchronisation par événements ; « la plus complexe » | 183 |

Deux règles complètent le tableau : **tôt par défaut** si un Domain Event doit porter l'identité ou si des ENTITIES neuves entrent dans un `Set` (p. 184-185) ; **surrogate séparé** si l'ORM impose son type natif, caché et jamais utilisé comme identité de domaine (p. 186-188).

---

## 25. Tableau des stratégies de persistance des VALUE OBJECTS

| Stratégie | Quand | Ce qu'elle coûte au modèle | Page |
|---|---|---|---|
| Dénormalisée dans la ligne du parent (`<component>`) | Un seul Value, attributs bornés | Rien : mapping optimal, requêtable, sans jointure | 251-253 |
| Sérialisée en une seule colonne | Collection, attributs non requêtés, largeur prévisible | Type utilisateur à écrire ; attributs non interrogeables ; risque de débordement | 254-255 |
| Sauvegardée comme entité de base (surrogate + table) | Collection à requêter, `Set` pouvant contenir des nuls | Identité technique cachée ; `clear()` obligatoire avant remplacement | 255-259 |
| Table de jointure (`<composite-element>`) | Collection sans nul, Value sans collection imbriquée | Jointure systématique ; contraintes fortes ; « généralement à éviter » | 260 |
| Enum-as-state (custom user type) | Standard Type ou State en enum | Type utilisateur Hibernate à écrire ; texte en base | 261-263 |

---

## Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| Chaque concept a sa table et sa clé primaire | Entity-think ; le modèle devient un grand graphe coûteux | 220 |
| Le « modèle de domaine » est surtout des getters et setters | Anemic Domain Model ; on a fait de l'ER en Java | 171, 191 |
| Un concept est une ENTITY uniquement parce que la base stocke plusieurs lignes | Impedance mismatch, pas un principe DDD | 250, 255 |
| `equals()` compare l'identité, mais elle vaut `null`/`0`/`-1` à la création | Des ENTITIES neuves disparaissent d'un `Set` | 185 |
| Un UUID complet est affiché dans une vue | « Nous ne voulons normalement pas » le montrer | 177 |
| Un setter d'identité est public ou modifiable après coup | L'identité doit rester stable toute la vie de l'objet | 188-189 |
| La méthode `validate()` de l'ENTITY contient les règles | La validation change plus vite que l'objet | 211 |
| Le validateur lève une exception à la première erreur | Il faut collecter l'ensemble des résultats | 211 |
| Un VALUE OBJECT possède un setter public ou un `update()` | Violation directe de l'immuabilité | 246 |
| Un client fait `substring` / `toUpperCase` sur un attribut `String` | La logique de domaine a fui hors du modèle | 225 |
| Une méthode de Value prend une ENTITY en paramètre | On ne peut pas prouver l'absence d'effet de bord | 230 |
| Une collection de Values est remplacée sans `clear()` | Éléments orphelins en base | 258 |
| Un Value aval est maintenu synchronisé avec son contexte d'origine | Il fallait un AGGREGATE aval, pas un Value | 233 |
| Un enum est mappé comme propriété Hibernate standard | Aucun support prêt à l'emploi ; custom user type requis | 261 |
| Un `String` porte une devise ou un type de téléphone | Une valeur inexistante (`doolars`) devient représentable | 234 |

---

## Ce que le livre interdit

- **Laisser le modèle de données dicter le modèle de domaine.** « Concevez votre modèle de données pour votre modèle de domaine, pas l'inverse » (p. 250). Créer une ENTITY parce que la table a une clé primaire est un renversement interdit (p. 250, 255).
- **Utiliser une valeur saisie par l'utilisateur comme identité unique sans en mesurer le coût.** Elle peut être unique et fausse ; la correction entre alors en conflit avec l'immuabilité (p. 174-175). Si elle doit rester modifiable, elle est propriété de matching.
- **Générer l'identité tard quand un Domain Event doit la porter.** L'événement partirait sans identité valide (p. 184).
- **Laisser `equals()` comparer une identité non encore assignée.** Les nouvelles ENTITIES deviennent égales et le `Set` en perd (p. 185).
- **Exposer le surrogate d'ORM au modèle ou aux clients.** Sa visibilité « constitue une fuite de persistance » (p. 186-187).
- **Enfouir la validation dans l'ENTITY, ou s'arrêter à la première erreur.** Elle change plus vite que l'objet, lui donne trop de responsabilités, et le processus doit collecter un ensemble complet de résultats (p. 211).
- **Donner des setters publics à un VALUE OBJECT.** « Cela violerait leur caractéristique essentielle d'immuabilité » (p. 246).
- **Faire muter un Value par son comportement.** Si la mutation est réellement nécessaire, c'est une ENTITY (p. 223).
- **Faire prendre une ENTITY en paramètre à une méthode de Value** quand on peut passer des Values : l'absence d'effet de bord devient indémontrable (p. 230-231).
- **Utiliser `<composite-element>` par défaut.** Vernon le juge assez limitant pour mériter « d'être généralement évité » (p. 260).
