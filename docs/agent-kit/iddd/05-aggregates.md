# Chapitre 10 — Aggregates (p. 347-388)

Un agrégat n'est pas un graphe d'objets réunis sous un parent commun. C'est une **frontière de consistance transactionnelle** : tout ce qu'elle contient doit être cohérent au commit, rien au-dehors ne l'est. Evans avait posé la frontière et l'unité de transaction ; Vernon en tire quatre règles de pouce, un critère d'arbitrage — « à qui revient la cohérence ? » —, quatre raisons documentées d'y déroger et une méthode pour chiffrer le coût d'un agrégat. Le chapitre est un cas d'école : une équipe se trompe, paie l'erreur en échecs de commit, puis refait le modèle. « Parmi tous les conseils tactiques du DDD, ce pattern est l'un des moins bien compris » (p. 347).

> Note d'extraction : la page 388 (*Wrap-Up*) est présente dans le fichier de référence et résumée en fin de fichier ; rien ne manque.

---

## 1. L'échec du large-cluster aggregate (p. 348-351)

**Contexte.** ProjectOvation, contexte Agile Project Management, modèle Scrum, application SaaS multi-tenant (p. 348). L'équipe connaît Scrum, pas le DDD. Le chapitre annonce d'emblée les deux erreurs symétriques : concevoir pour la **commodité de composition** et faire des agrégats trop gros, ou les dépouiller au point de **ne plus protéger les vrais invariants** (p. 348).

**Le raisonnement fautif.** Cinq phrases du langage commun décrivent le domaine (p. 348-349). La première — « Products have backlog items, releases, and sprints » — est lue comme une composition. Le verbe « have » devient une frontière de transaction. Quatre règles de cohérence sont ajoutées à la spécification (p. 349) :

- un backlog item engagé dans un sprint ne peut plus être supprimé ;
- un sprint qui porte des backlog items engagés ne peut plus être supprimé ;
- une release qui porte des backlog items planifiés ne peut plus être supprimée ;
- un backlog item planifié pour une release ne peut plus être supprimé.

**Le modèle produit.** `Product` devient une racine à trois collections : `BacklogItem`, `Release`, `Sprint` (p. 349-350). L'interface protège toutes les parties contre la suppression accidentelle. L'intention est bonne ; le mécanisme est faux.

**La panne.** La concurrence optimiste fait échouer les commits (p. 350) :

1. Bill et Joe lisent le même `Product` en version 1.
2. Bill planifie un `BacklogItem` ; la version passe à 2.
3. Joe planifie une `Release` et son commit échoue : il travaillait sur la version 1.

**Diagnostic.** « Rien dans la planification d'un backlog item ne devrait logiquement interférer avec la planification d'une release » (p. 351). La frontière a été construite sur des **faux invariants**, « des contraintes artificielles imposées par les développeurs », et non sur des règles métier (p. 351). Il existe d'autres moyens d'empêcher une suppression abusive sans être arbitrairement restrictif (p. 351).

| Croyance de l'équipe | Ce que le livre répond | Page |
|---|---|---|
| « Products have » implique une composition | un mot du langage ne fonde pas une frontière de transaction | 349 |
| Interdire la suppression impose de tout mettre dans un agrégat | d'autres mécanismes existent, sans restriction arbitraire | 351 |
| Le mécanisme de persistance gère les commits atomiques, donc la consistance | c'est le malentendu central qui a fait régresser l'équipe | 348 |

---

## 2. La découpe en agrégats multiples (p. 351-353)

Quatre agrégats distincts remplacent le cluster : `Product`, `BacklogItem`, `Release`, `Sprint`. Les dépendances sont **inférées** par un `ProductId` commun, identité du parent supposé des trois autres (p. 351).

**Le contrat change.** Avec le gros agrégat, `planBacklogItem`, `scheduleRelease` et `scheduleSprint` étaient des commandes CQS : elles modifiaient la collection interne et renvoyaient `void`. Avec quatre agrégats, elles respectent un contrat de requête CQS et **agissent comme des FACTORIES** : chacune crée un agrégat et renvoie sa référence (p. 352).

**La transaction change.** Le service applicatif transactionnel charge le `Product`, appelle la commande, puis ajoute le nouvel agrégat à son propre repository (p. 353). « Nous avons résolu le problème de transaction en le faisant disparaître par le modèle » (p. 353).

| Aspect | Agrégat unique | Quatre agrégats | Page |
|---|---|---|---|
| Contrat de `planBacklogItem` | commande, retour `void` | requête, retour du nouvel agrégat | 352 |
| Écriture | la racine ajoute à sa collection | le service ajoute au repository | 353 |
| Concurrence | une seule version de `Product` pour tous | versions indépendantes | 350, 353 |
| Confort du client | traversée directe | deux objets à manipuler, une écriture explicite | 353 |

**Le prix.** La découpe est moins commode pour le client (p. 353). La tentation est alors de désactiver le verrou optimiste Hibernate (`optimistic-lock = false`) pour supprimer l'effet domino. Elle ne règle rien : les collections grossissent sans borne et l'agrégat « pourrait sortir de contrôle » (p. 353).

---

## 3. Les quatre règles

Vernon les énonce dans l'ordre où elles se corrigent : le vrai invariant, la petite taille, la référence par identité, la cohérence éventuelle hors frontière.

### 3.1 Règle 1 — Model True Invariants in Consistency Boundaries (p. 353-355)

- **Invariant** : « une règle métier qui doit toujours être cohérente » (p. 353).
- **Deux consistances** : transactionnelle (immédiate, atomique) et éventuelle. Quand le livre parle d'invariant, il parle de la première (p. 353-354).
- **Test minimal** : si `c = a + b`, alors avec `a = 2` et `b = 3`, `c` doit valoir 5. La frontière entoure `a`, `b` et `c` (p. 354).
- **Définition opératoire** : « la frontière de consistance affirme que tout ce qui est dedans adhère aux règles, quelles que soient les opérations effectuées » (p. 354). La consistance du dehors est sans rapport avec l'agrégat.
- **Équation à retenir** : « Aggregate est synonyme de frontière de consistance transactionnelle » (p. 354).
- **Un agrégat par transaction** : « un Bounded Context bien conçu ne modifie qu'une seule instance d'agrégat par transaction, dans tous les cas » (p. 354). C'est une règle de pouce, mais elle « va au cœur de la raison d'être des agrégats » (p. 354).
- **Pas d'analyse sans transaction** : « on ne peut pas raisonner correctement sur le design d'agrégats sans appliquer l'analyse transactionnelle » (p. 354).
- **Conséquence sur l'UI** : chaque requête utilisateur doit exécuter une commande sur un seul agrégat ; une requête qui veut trop faire force la modification de plusieurs instances (p. 355).
- **Formule** : « les agrégats sont d'abord des frontières de consistance, et non le produit d'un désir de dessiner des graphes d'objets » (p. 355).

**Exercice de tableau blanc (p. 355)** : lister les agrégats « large cluster » ; noter pour chacun pourquoi il est gros et quels problèmes sa taille pose ; lister les agrégats modifiés dans la même transaction que d'autres ; noter si ce sont de vrais ou de faux invariants qui ont produit ces frontières.

### 3.2 Règle 2 — Design Small Aggregates (p. 355-358)

Même si **tous** les commits réussissaient, un gros cluster limite la performance et la scalabilité (p. 355). Le scénario canonique : ajouter un seul backlog item à un produit vieux de plusieurs années, qui en contient déjà des milliers. Avec le chargement paresseux, des milliers d'objets sont tout de même chargés en mémoire pour un ajout (p. 355-356). Sans chargement paresseux, c'est pire. Planifier un item pour une release charge en plus toutes les releases ou tous les sprints (p. 356).

« Ne vous laissez pas tromper par le `0..*` » : le nombre d'associations n'est presque jamais nul et il croît (p. 356).

> « Ce large-cluster aggregate ne sera jamais performant ni scalable. Il deviendra plus probablement un cauchemar menant à l'échec. » (p. 356)

**Ce que « petit » veut dire.** Ni « identité + un attribut » (caricature), ni le minimum arbitraire : la racine, un nombre minimal d'attributs et de propriétés typées VALUE. « Le minimum correct est tout ce qui est nécessaire, et rien de plus » (p. 357).

**Ce qui est nécessaire.** Ce qui doit rester cohérent avec le reste, **même si les experts métier ne l'énoncent pas comme une règle**. Exemple : `name` et `description` de `Product` ne peuvent pas être incohérents ; c'est un invariant implicite (p. 357).

**VALUE plutôt qu'ENTITY à l'intérieur.** Poser la question : la partie doit-elle changer dans le temps, ou peut-elle être entièrement remplacée ? Si elle est remplaçable, c'est une VALUE (p. 357). Avantages : sérialisée avec la racine, pas de stockage séparé ni de jointure, objets plus petits, plus sûrs, plus faciles à tester ; l'immuabilité facilite la preuve de correction (p. 357). Une VALUE interne ne rend pas l'agrégat immuable : la racine mute quand elle remplace la valeur (p. 357).

**Ordre de grandeur.** Niclas Hedhman rapporte environ **70 %** d'agrégats réduits à une racine avec des propriétés VALUE ; les 30 % restants tenaient en deux ou trois entités au total (p. 357). Ce n'est pas une loi de répartition, seulement l'indication qu'une forte proportion d'agrégats peut se limiter à la racine (p. 357).

**L'exception d'Evans.** Le bon de commande avec plafond et lignes est cité comme cas où plusieurs entités se justifient (p. 358). « La plupart du temps, les invariants des modèles métier sont plus simples à gérer que cet exemple » (p. 358). Il faut ajouter des entités ou une collection seulement quand une vraie règle de consistance l'exige, et continuer à pousser la taille vers le bas (p. 358).

**Bénéfice transactionnel.** Les petits agrégats sont « biaisés vers le succès transactionnel » : les conflits qui empêchent un commit sont rares, donc le système est plus utilisable (p. 358).

| Coût d'un gros agrégat | Mécanisme | Page |
|---|---|---|
| Chargement | ajouter un élément charge des milliers d'objets | 355-356 |
| Mémoire | plusieurs collections chargées pour une opération | 356 |
| Contention | chaque écriture concurrence toutes les autres sur la même version | 350-351 |
| Croissance | `0..*` ne veut pas dire « rarement vide » | 356 |

### 3.3 Règle 3 — Reference Other Aggregates by Identity (p. 359-364)

La motivation du pattern n'est pas de permettre une traversée profonde du graphe (p. 359). Evans autorise un agrégat à détenir une référence vers la **racine** d'un autre ; cela ne place pas l'agrégat référencé dans la frontière du référençant. « La référence ne forme pas un seul agrégat entier. Il y en a toujours deux (ou plus) » (p. 360).

**Trois implications** (p. 360-361) :

1. Le référençant et le référencé ne doivent pas être modifiés dans la même transaction ; un seul ou l'autre.
2. Modifier plusieurs instances dans une transaction est un « signe fort » que les frontières sont fausses — souvent un concept manquant du langage commun, « qui agite les mains et crie ».
3. Si l'application de ce point 2 mène à un large-cluster aggregate, c'est probablement qu'il faut de la cohérence éventuelle.

**La règle.** « Préférer les références aux agrégats externes uniquement par leur identité globale, jamais par une référence objet directe (ou “pointeur”) » (p. 361). Dans le code, `private Product product` devient `private ProductId productId` (p. 362).

**Effet mécanique.** Les références inférées ne sont jamais chargées avec impatience : l'agrégat est plus petit, se charge plus vite, consomme moins de mémoire, et pèse moins sur l'allocation et le ramasse-miettes (p. 362).

**Navigation.** Trois voies, dans cet ordre de préférence (p. 362-363) :

| Voie | Description | Verdict |
|---|---|---|
| Disconnected Domain Model | un Repository appelé depuis l'intérieur de l'agrégat | chargement paresseux déguisé, « généralement moins favorable » (p. 362, 387) |
| Résolution avant l'appel | le service applicatif charge les dépendances puis les passe à la commande | recommandé (p. 362) |
| Domain Service passé à la commande | double dispatch pour les résolutions très complexes | possible, mais à distinguer d'une injection permanente (p. 363, 387) |

« Référencer plusieurs agrégats dans une requête ne donne pas le droit d'en modifier deux ou plus » (p. 363).

**Prix côté lecture.** Les vues UI peuvent exiger plusieurs repositories, des theta joins ou du CQRS ; si ce n'est pas possible, il faut trouver un équilibre entre référence inférée et référence directe (p. 363).

**Scalabilité.** Parce que l'état est référencé par identité, il peut être repartitionné en continu — la « scalabilité presque infinie » décrite par Pat Helland (p. 363-364). Les contextes distribués s'associent « de loin » par des Domain Events portant des identités ; les transactions distribuées ne sont pas atomiques (p. 364).

### 3.4 Règle 4 — Use Eventual Consistency Outside the Boundary (p. 364-366)

Vernon cite la phrase d'Evans qu'il juge la plus négligée : « toute règle qui traverse des AGGREGATES ne sera pas nécessairement à jour à tout moment » ; le traitement d'événements, le batch ou d'autres mécanismes résolvent les dépendances dans un délai donné (p. 364, citant Evans p. 128).

**Quand l'appliquer.** Dès qu'une commande sur un agrégat exige l'exécution de règles sur un ou plusieurs autres agrégats (p. 364).

**L'argument à opposer aux développeurs.** Les experts métier sont souvent plus à l'aise avec le délai que les développeurs, « imprégnés d'une mentalité de changement atomique ». Ils acceptent des délais de quelques secondes, minutes, heures ou jours (p. 364-365).

**Le mécanisme.** La méthode de commande publie un Domain Event ; un ou plusieurs abonnés asynchrones le reçoivent, chargent chacun l'agrégat correspondant et exécutent leur comportement, **chacun dans sa propre transaction**, un seul agrégat modifié (p. 365).

**En cas d'échec.** Sans acquittement, le message est redélivré : nouvelle transaction, nouvelle tentative, jusqu'à consistance ou jusqu'à une limite. En cas d'échec complet, il faut compenser ou signaler pour intervention (p. 365). Le livre suggère un back-off exponentiel plafonné (départ à 1 s, doublement jusqu'à un plafond de 32 s) (p. 365, note 6).

**Exemple.** `BacklogItemCommitted` permet de créer plus tard un `CommittedBacklogItem` côté `Sprint`, avec un ordre propre au sprint, distinct de celui du `Product` et de la `Release` (p. 366).

---

## 4. Tableau des quatre règles

| # | Règle | Ce qu'elle interdit | Ce qu'elle permet | Page |
|---|---|---|---|---|
| R1 | **Model True Invariants in Consistency Boundaries** | Grouper selon la composition ou selon un mot du langage ; faire cohabiter plusieurs agrégats dans une transaction | Garantir tous les invariants dans une transaction unique ; nommer la frontière par la règle métier | 353-354 |
| R2 | **Design Small Aggregates** | Faire porter à la racine des collections non bornées ; confondre « petit » avec « identité + un attribut » | Racine + attributs minimaux + propriétés VALUE ; ajouter des entités seulement sur invariant vrai | 355-357 |
| R3 | **Reference Other Aggregates by Identity** | Détenir un pointeur objet vers un autre agrégat ; croire que la référence fusionne les frontières ; modifier les deux dans une transaction | Référence par identité globale ; résolution des dépendances avant l'appel ; distribution et repartitionnement | 359-362 |
| R4 | **Use Eventual Consistency Outside the Boundary** | Exiger la cohérence immédiate d'une règle qui traverse plusieurs agrégats | Domain Events, abonnés asynchrones, reprise sur échec, délai accepté par les experts | 364-365 |

---

## 5. À qui revient la cohérence ? (p. 366-367)

Le débat « transactionnel ou éventuel » se tranche souvent par préférence technique : les classiques penchent transactionnel, les praticiens CQRS penchent éventuel. « Ni l'une ni l'autre de ces tendances ne donne une réponse propre au domaine, seulement une préférence technique » (p. 366).

**Le critère d'Evans, rapporté par Vernon** : demander si c'est le travail de l'utilisateur qui exécute le cas d'usage de rendre les données cohérentes.

- Si oui → transactionnel, « mais seulement en respectant les autres règles des agrégats » (p. 367).
- Si c'est le travail d'un autre utilisateur ou du système → éventuel (p. 367).

Ce critère « expose les vrais invariants du système : ceux qui doivent être maintenus transactionnellement » (p. 367). C'est un raisonnement de modèle, pas d'infrastructure.

**Corollaire sur les cas d'usage.** Un cas d'usage qui modifie plusieurs agrégats dans une transaction doit être reçu avec scepticisme (p. 358). Il peut révéler un invariant manqué, au point de faire naître un nouveau concept — mais si ce concept mène à un large cluster, il faut revenir à la cohérence éventuelle (p. 359). Le cas d'usage peut devoir être réécrit pour spécifier « la cohérence éventuelle et le délai de mise à jour acceptable » (p. 359). Un objectif utilisateur n'est pas synonyme d'une transaction (p. 358, note 5).

---

## 6. Les quatre raisons de casser une règle (p. 367-370)

« Un praticien DDD expérimenté peut décider de persister les changements de plusieurs agrégats dans une transaction, mais seulement avec une bonne raison » (p. 367). Quatre raisons sont documentées.

| Raison | Quand c'est légitime | Ce qui se dégrade | Page |
|---|---|---|---|
| **1. Confort de l'interface** | Créer un lot d'agrégats dont la création en lot est sémantiquement identique à des créations successives ; chaque agrégat garde ses invariants | Rien sur les invariants ; la transaction s'allonge et les créations sont couplées dans le temps | 367-368 |
| **2. Absence de mécanisme technique** | Pas de messagerie, pas de timer, pas de thread d'arrière-plan, et aucun moyen de changer le modèle | Performance et scalabilité ; risque de retomber sur un large cluster ; contention possible, atténuée par l'affinité utilisateur-agrégat | 368-369 |
| **3. Transactions globales** | Politique d'entreprise ou héritage imposant le two-phase commit, impossible à contester à court terme | La scalabilité : le système « ne passera probablement jamais à l'échelle » comme il le pourrait | 369 |
| **4. Performance des requêtes** | Le repository est trop lent et une référence objet directe facilite la lecture ; le compromis taille/performance est pesé | La taille de l'agrégat et la performance globale ; c'est un équilibre, pas un acquis | 369-370 |

**Nuance sur la raison 2 — l'affinité utilisateur-agrégat.** Si les flux de travail font qu'un seul utilisateur se concentre sur un ensemble d'agrégats à un moment donné, modifier plusieurs agrégats dans une transaction est plus défendable : cela réduit les collisions et les violations d'invariants (p. 369). Chaque agrégat reste protégé par sa concurrence optimiste, et un conflit rare se récupère facilement (p. 369).

**Nuance sur la raison 3.** Même sous transaction globale, rien n'oblige à modifier plusieurs agrégats **dans le contexte local** : on peut éviter la contention dans le Core Domain et obéir aux règles « autant que possible » (p. 369).

**Rappel de cadre.** « Nous ne cherchons certainement pas des excuses pour casser les règles de pouce. À long terme, les respecter bénéficiera aux projets » (p. 370).

---

## 7. Étude de cas : le vrai invariant `BacklogItem` / `Task` (p. 370-380)

### 7.1 Le retour au modèle profond (p. 370-372)

Après la découpe, `BacklogItem` est seul, avec une collection de `Task` à l'intérieur. Toutes les associations externes sont inférées : `ProductId`, `ReleaseId`, `SprintId` (p. 370). Une inquiétude subsiste : l'attribut `story` peut peser des milliers d'octets (p. 370).

Le langage commun énonce alors l'invariant (p. 371) :

- quand du progrès est fait sur une tâche, le membre estime les heures restantes ;
- quand l'estimation d'une tâche atteint zéro, le backlog item vérifie toutes ses tâches ; si aucune heure ne reste, son statut passe automatiquement à *done* ;
- si une heure ou plus reste et que le statut est déjà *done*, le statut régresse automatiquement.

Le statut du backlog item dépend donc entièrement du total des heures restantes de ses tâches. « Il semble que la figure 10.7 stipule bien la bonne frontière de consistance » (p. 372).

### 7.2 Estimer le coût avant de trancher (p. 372-375)

Le livre chiffre l'agrégat par un calcul « au dos de l'enveloppe » (BOTE), avant toute décision (p. 372).

| Hypothèse | Valeur retenue | Page |
|---|---|---|
| Durée du sprint | 12 jours (fourchette 10-15) | 372 |
| Heures par tâche | 12 | 372 |
| Réestimations par tâche | 12, une par jour | 372 |
| Tâches par backlog item | 12 | 373 |
| Objets collectés au total | 144 (12 × 12) | 373 |
| Objets chargés au pire, avec lazy loading | 25 (1 backlog item + 12 tâches + 12 logs) | 375 |

**Le calcul ne suffit pas : il faut les scénarios d'usage** (p. 373-374) :

| Scénario | Contention ? | Modification de la racine ? | Page |
|---|---|---|---|
| Création des tâches en sprint planning | oui si deux membres ajoutent en même temps | oui | 373 |
| Réestimation quotidienne | non : un seul membre par tâche | non | 374 |
| Dernière estimation à zéro | non | oui : transition de statut | 374 |

Chaque type d'entité porte sa propre version de concurrence optimiste ; l'invariant de statut est géré sur la racine, dont la version n'est incrémentée que lors d'un changement de statut (p. 373). Les changements de tâches sont donc indépendants. Le livre signale que l'analyse serait à refaire avec un stockage documentaire, où la racine est modifiée à chaque changement de partie (p. 373).

**Mémoire.** Les estimations sont journalisées par date en VALUE OBJECTS ; une réestimation le même jour remplace la précédente (p. 374). Avec le chargement paresseux, un maximum de 25 objets tient en mémoire, et ce maximum n'est atteint qu'au dernier jour du sprint. « Ce n'est pas beaucoup ; c'est un petit agrégat » (p. 375). Coût restant : deux chargements paresseux (tâches, puis logs), à mesurer (p. 375). Le passage aux story points réduit les logs à un seul par tâche et supprime presque la surcharge mémoire (p. 375).

**Verdict.** Les tests de performance sont « peu concluants » : trop de variables pour trancher (p. 375).

### 7.3 L'alternative : `Task` comme agrégat séparé (p. 376-378)

La découpe retire 12 objets de composition et supprime une partie du chargement paresseux ; elle permet même de charger les logs avec impatience (p. 376). En contrepartie, l'invariant de statut ne peut plus être transactionnel : les développeurs acceptent de ne jamais modifier `Task` et `BacklogItem` dans la même transaction, puis interrogent les experts métier. Ceux-ci acceptent un délai entre la dernière estimation à zéro et le passage à *done* (p. 376).

**Mise en œuvre.** `Task` publie un événement `TaskHoursRemainingEstimated` (date, tenant, backlog item, tâche, heures restantes). Un abonné délègue à un Domain Service qui recharge le `BacklogItem`, récupère les `Task` et exécute `estimateTaskHoursRemaining()` (p. 376-377). Optimisation : demander au repository la **somme** des heures en base plutôt que de charger toutes les tâches — 143 fois sur 144, le chargement complet est inutile (p. 377).

**Le prix côté UI.** Le statut peut être périmé. Mettre la logique dans la vue serait un SMART UI anti-pattern. Le polling Ajax est massivement redondant (143 requêtes sur 144 sans changement). Comet est une technologie nouvelle pour l'équipe. La solution la plus simple : un repère visuel « statut incertain », ou l'affichage du statut au prochain rendu (p. 377-378).

### 7.4 La question qui tranche et la décision (p. 378-380)

« À qui revient-il de rendre le statut cohérent avec les heures restantes ? » (p. 378). Si un autre acteur — product owner, intégration continue — valide la complétion, alors ni transactionnel ni éventuel ne sont nécessaires : `Task` peut être détaché. Si ce sont les membres de l'équipe qui provoquent la transition, les tâches doivent rester composées dans le backlog item. « Il n'y a pas de réponse claire ici non plus, ce qui indique probablement que cela devrait être une préférence applicative » (p. 378).

**Conséquence de modélisation.** Garder les tâches dans le backlog item résout le problème de consistance et supporte les deux modes, automatique et manuel (p. 379). L'exercice fait émerger un concept absent : une **préférence de workflow** configurable par équipe (p. 379).

**Décision.** L'équipe ne détache pas `Task` : l'agrégat reste petit (25 objets, 50 au pire), le risque de laisser l'invariant sans protection est réel, et la découpe reste « dans la poche arrière » (p. 379-380). Une séance de découverte de ce type coûte 30 à 60 minutes (p. 380).

---

## 8. Mise en œuvre (p. 380-387)

### 8.1 Une racine avec une identité unique (p. 380-382)

Une seule entité est racine. `Product` étend `ConcurrencySafeEntity`, une *Layer Supertype* qui gère l'identité de substitution et la version de concurrence optimiste (p. 380). La racine porte une identité **globale** modélisée en VALUE : `ProductId`, distincte de l'identité de substitution (p. 381). `ProductRepository.nextIdentity()` génère un UUID ; le service applicatif instancie le `Product` avec cette identité puis le persiste (p. 381-382).

### 8.2 Favoriser les parties VALUE (p. 382)

« Choisir de modéliser une partie d'agrégat comme VALUE OBJECT plutôt que comme ENTITY chaque fois que possible » (p. 382). Le critère : une partie **entièrement remplaçable**, si le remplacement ne coûte pas cher en modèle ou en infrastructure (p. 382).

Le `Product` final a deux attributs simples (`name`, `description`) et trois propriétés VALUE : `productId`, `tenantId`, `productDiscussion` (p. 382). `TenantId` est une identité stable, et le `Tenant` appartient à un autre Bounded Context : référence par identité obligatoire. `ProductDiscussion` est une VALUE à cohérence éventuelle, créée dans le Collaboration Context (p. 382).

`ProductBacklogItem` reste une ENTITY pour une raison infrastructurelle : Hibernate impose de modéliser une collection de VALUES comme des entités en base, et un réordonnancement pourrait supprimer puis recréer un grand nombre d'éléments (p. 382). Avec un stockage clé-valeur, la partie pourrait devenir VALUE (p. 382).

### 8.3 Law of Demeter et Tell, Don't Ask (p. 382-384)

| Principe | Navigation dans les parties | Modification | Portée |
|---|---|---|---|
| **Law of Demeter** | interdite au-delà de la racine : un client ne doit pas atteindre une partie interne pour lui commander quelque chose | portée par la surface de la racine | « beaucoup plus restrictive » (p. 384) |
| **Tell, Don't Ask** | autorisée, mais pour interroger seulement | réservée à l'agrégat, jamais au client | « plus largement applicable » (p. 384) |

La Law of Demeter autorise une méthode à n'appeler que : (1) elle-même, (2) ses paramètres, (3) les objets qu'elle instancie, (4) les parties qu'elle contient directement (p. 383).

Application : `Product.reorderFrom()` délègue à chaque `ProductBacklogItem.reorderFrom()`, déclarée `protected`. Le client peut lire la collection via `backlogItems()`, mais ne peut pas exécuter la commande de réordonnancement : « les clients ne peuvent jamais exécuter de commandes modifiant l'état des instances de `ProductBacklogItem` » (p. 384). La racine limite la connaissance de sa structure, se teste mieux et se maintient mieux (p. 384).

### 8.4 Concurrence optimiste : où mettre la version (p. 385-387)

| Emplacement | Avantage | Problème | Page |
|---|---|---|---|
| Racine seule, incrémentée à chaque commande interne | protection maximale de toute la frontière | Hibernate ne voit pas la modification d'une partie ; l'incrément manuel salit la racine même sans effet et introduit l'infrastructure dans le modèle | 385 |
| Chaque partie ENTITY porte sa version | pas de version racine inutile ; le dernier commit échoue | ne protège pas un invariant porté par la racine | 386 |
| Une propriété légitime de la racine modifiée par la partie | incrément automatique par le mapping | suppose un effet métier réel (ex. changement de statut) | 386 |
| Agrégat persisté comme une seule valeur | la racine est toujours l'objet unique de détection du conflit | dépend du store (MongoDB, Riak, Coherence, GemFire) | 387 |

Deux impasses nommées : salir la racine à la main « toujours, même quand le réordonnancement n'a aucun effet » (p. 385) ; passer par des hooks de persistance, qui exigent des associations bidirectionnelles — qu'Evans décourage, surtout lorsqu'elles n'existent que pour un souci infrastructurel (p. 386).

**Signal de découpe.** Quand modifier la racine devient très difficile et coûteux, « c'est peut-être une indication forte qu'il faut réduire l'agrégat à une racine ne contenant que des attributs simples et des propriétés VALUE » (p. 386). Dans ce cas, la racine est toujours modifiée quand une partie change.

### 8.5 Éviter l'injection de dépendances (p. 387)

« L'injection d'un Repository ou d'un Domain Service dans un agrégat doit généralement être considérée comme nuisible » (p. 387). La motivation est de retrouver un objet dépendant depuis l'intérieur ; la bonne pratique est de le résoudre **avant** l'appel de la commande et de le passer en paramètre (p. 387).

Deux arguments : le Disconnected Domain Model est « généralement moins favorable » (p. 387) ; dans un domaine à fort trafic, chaque référence injectée pèse sur la mémoire et le ramasse-miettes (p. 387).

La portée est limitée : l'injection reste « tout à fait appropriée » ailleurs, notamment pour injecter Repository et Domain Service dans les **services applicatifs** (p. 387).

### 8.6 Wrap-Up du chapitre (p. 388)

La conclusion est un test de cohérence du chapitre entier : si les règles sont tenues, on obtient **la consistance là où elle est nécessaire**, des systèmes **performants et scalables**, et un modèle qui capture le langage commun. Les six acquis, dans l'ordre du chapitre :

1. Les **conséquences négatives** des agrégats en gros cluster, vécues avant d'être corrigées (p. 348-351).
2. Modéliser les **vrais invariants** dans une frontière de consistance (p. 351-353).
3. Les **avantages des petits agrégats** (p. 355-358).
4. Référencer les autres agrégats **par identité** (p. 359-360).
5. La **cohérence éventuelle au-dehors** de la frontière (p. 361-363).
6. Les techniques de mise en œuvre, dont *Tell, Don't Ask* et la Law of Demeter (p. 363-366, 380-387).

---

## Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| Deux utilisateurs modifient le même agrégat pour des raisons sans rapport et le second commit échoue | « Rien […] ne devrait logiquement interférer » : faux invariant | 351 |
| Une commande charge des milliers d'objets pour ajouter un élément | des milliers d'objets chargés « juste pour ajouter un nouvel élément » | 355-356 |
| Une collection `0..*` est supposée rarement peuplée | « Ne vous laissez pas tromper par le `0..*` » | 356 |
| Un cas d'usage exige plusieurs agrégats dans une transaction | mieux vaut être sceptique ; possible invariant manqué | 358-359 |
| Le modèle navigue de racine en racine par pointeur | « ce n'est pas la motivation du pattern » | 359 |
| Un agrégat appelle un Repository pour trouver un dépendant | Disconnected Domain Model, « généralement moins favorable » | 362, 387 |
| La vue calcule le statut ou l'affiche périmé sans repère | SMART UI anti-pattern ; polling redondant 143 fois sur 144 | 377-378 |
| La racine est salie à chaque commande pour forcer la version | « salit toujours le `Product`, même quand le réordonnancement n'a aucun effet » | 385 |
| Une association bidirectionnelle n'existe que pour la concurrence optimiste | Evans décourage les associations bidirectionnelles, surtout pour un souci infrastructurel | 386 |
| Un Repository ou un Domain Service est injecté dans l'agrégat | « doit généralement être considérée comme nuisible » | 387 |
| Le choix transactionnel/éventuel se fait par préférence technique | « seulement une préférence technique » | 366 |
| Un agrégat est réduit à son identité et un attribut | ce n'est pas la recommandation ; le minimum est « tout ce qui est nécessaire » | 357 |

---

## Ce que le chapitre interdit

- **Découper selon la commodité de composition** plutôt que selon l'invariant métier (p. 348, 356).
- **Modifier plusieurs agrégats dans une transaction** sans invoquer l'une des quatre raisons documentées (p. 354, 367-370).
- **Laisser un client détenir une partie interne et lui commander une modification d'état** ; la lecture est permise, la commande ne l'est pas (p. 384).
- **Référencer un autre agrégat par pointeur objet** sans justification de performance de requête (p. 361, 369-370).
- **Injecter un Repository ou un Domain Service dans un agrégat** (p. 387).
- **Placer dans la vue la logique qui compense un statut éventuellement périmé** : c'est le SMART UI anti-pattern (p. 378).
- **Maintenir une association bidirectionnelle pour le seul besoin du versioning** (p. 386).
- **Incrémenter la version de la racine à la main à chaque commande**, alors qu'une partie ENTITY peut porter sa propre version (p. 385-386).
