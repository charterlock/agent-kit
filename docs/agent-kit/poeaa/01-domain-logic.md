# Où vit la logique métier — couches et styles

Ce fichier couvre les chapitres 1, 2 et 9 de Fowler : les trois couches, le choix entre les styles de logique métier, et les quatre patterns qui les portent. Il répond à une seule question : **faut-il un modèle objet, et à partir de quand ?**

## 1. Les trois couches (ch. 1, PDF 30-38)

Trois couches de **responsabilité**, pas d'exécution :

| Couche | Responsabilité | Citation |
|---|---|---|
| **Presentation** | Afficher, interpréter les commandes de l'utilisateur | « display information… interpret commands » (p. 34) |
| **Domain** | « the real point of the system » (p. 34) : calculs, validation, décision | c'est la logique qui justifie l'application |
| **Data Source** | Communiquer avec la base, les files, les autres systèmes | « communication with databases, messaging systems… » (p. 34) |

**Ce que le layering achète** (p. 30) : comprendre une couche sans connaître les autres, substituer une implémentation, minimiser les dépendances, standardiser les interfaces, réutiliser une couche basse pour plusieurs usages.

**Ce qu'il coûte** (p. 30) : les couches n'encapsulent pas tout — ajouter un champ qui va de l'UI à la base traverse toutes les couches ; chaque traversée transforme une représentation et coûte en performance.

**La règle de dépendance** : « The domain and data source should never be dependent on the presentation » (p. 35). Aucun appel du domaine ou de la source de données vers la présentation. C'est ce qui permet de changer la présentation sans toucher au reste.

Nuance utile : Fowler **n'exige pas** que la présentation passe par le domaine. Elle peut lire la base directement, puis laisser le domaine manipuler les données avant affichage (p. 34). C'est moins pur et souvent plus pratique — à condition de ne pas y mettre la logique métier.

**Séparer, oui ; distribuer, non.** La séparation peut être de simples sous-routines, puis des classes, puis des packages, selon la complexité (p. 35). En revanche, Fowler range la distribution, le multithreading explicite, le fossé objet-relationnel, le multiplateforme et les exigences de performance extrêmes parmi les *complexity boosters* (p. 38) : chacun a un coût de développement et de maintenance. Ne pas séparer les couches en processus distincts sans nécessité absolue.

**Conséquence pour ce kit** : la couche est un **lieu conceptuel**. Trois dossiers, trois responsabilités, une seule machine — c'est déjà du layering. `clean-architecture` possède la direction des dépendances ; ce fichier ne fait que nommer les trois lieux.

## 2. Choisir un style de logique métier (ch. 2, PDF 39-46)

Trois styles, un seul critère : **la complexité de la logique métier**. Fowler refuse de la mesurer : « you should use a Domain Model whenever the complexity of your domain logic is greater than 7.42 » (p. 43) — la blague dit exactement ce qu'elle veut dire. En pratique, on demande à des gens expérimentés de juger sur les exigences (p. 43).

### Les trois styles en une table

| Style | Forme | Une instance représente | Point fort | Point de rupture |
|---|---|---|---|---|
| **Transaction Script** | une procédure par transaction | rien : la procédure | simplicité, frontière transactionnelle évidente | duplication entre transactions dès que les règles se ressemblent |
| **Domain Model** | un objet par entité du domaine | une entité | structure la logique complexe, polymorphisme, stratégies | coût d'apprentissage et mapping objet-relationnel |
| **Table Module** | une classe par table, **une seule instance** | la table entière | encapsulation sur un `Record Set`, intégration GUI | pas d'identité d'objet, pas de relation instance-à-instance, polymorphisme faible |

### Transaction Script (ch. 9, PDF 122-127)

« Organizes business logic by procedures where each procedure handles a single request from the presentation » (p. 122). Une transaction, une procédure : lire l'entrée, valider, calculer, écrire, répondre.

**Quand** (p. 123) : peu de logique, équipe qui débute, besoin d'aller vite. L'organisation naturelle est une procédure par action — pas une classe fourre-tout.

**Le signal de sortie** : la duplication entre transactions. « Since the whole point is to handle one transaction, any common code tends to be duplicated » (p. 123). Le factoring retarde le problème ; il ne le supprime pas quand les règles divergent.

**Le sens du changement** : on peut refactorer un Transaction Script vers un Domain Model, l'inverse est rarement rentable (p. 44). Fowler conseille donc de viser juste tôt, tout en rappelant : « don't rule out Transaction Script » (p. 123).

**Exemple** (p. 123-127) : la *revenue recognition*. Trois types de produits, trois règles de comptabilisation. Le script choisit la règle par une cascade de `if` sur le type de produit, et délègue le SQL à un `Table Data Gateway`. Le listing est Java ; la structure — un aiguillage conditionnel au centre — est le vrai contenu.

### Domain Model (ch. 9, PDF 128-135)

« An object model of the domain that incorporates both behavior and data » (p. 128). Le modèle mélange données et comportement, utilise des attributs multivalués, des associations et de l'héritage.

**Deux degrés, pas un** (p. 128-129) :

| | Simple Domain Model | Rich Domain Model |
|---|---|---|
| Rapport à la base | un objet par table | indépendant du schéma |
| Techniques | peu ou pas d'héritage | héritage, stratégies, patterns GoF |
| Mapping | `Active Record` suffit | `Data Mapper` requis |

**Le coût** : l'apprentissage (« several months… before their paradigms are shifted », p. 41) et le mapping. « The richer your Domain Model, the more complex your mapping » (p. 41). La couche de mapping est un coût fixe : chère à construire, rentable ensuite.

**POJO plutôt qu'entity beans** (p. 130) : Fowler recommande des objets ordinaires, testables hors conteneur, plutôt que des entity beans qui imposent le conteneur, une base connectée et un débogage difficile. La leçon transposée : **le modèle ne doit pas dépendre du runtime de persistance**.

**L'exemple** (p. 131-135) : les mêmes règles de revenue recognition, mais réparties. `Contract` connaît ses `RevenueRecognition` ; `Product` porte une `RecognitionStrategy` ; chaque stratégie sait calculer. Les `if` sur le type de produit ont disparu — la décision est prise à la construction, pas à chaque calcul (p. 134-135). C'est le gain structurel du modèle riche : **le conditionnel devient une relation entre objets**.

Fowler assume une limite de méthode : il ne montre pas le mapping dans l'exemple (p. 135). « The whole point of a Domain Model is to hide the database » — le cacher dans l'exemple reflète l'usage réel.

### Table Module (ch. 9, PDF 136-142)

« A single instance that handles the business logic for all rows in a database table or view » (p. 136). Un `Employee` de Domain Model = un employé ; un Table Module = la table des employés, et toute opération sur un employé passe son identifiant (p. 137).

**Sans identité d'objet** : c'est la différence décisive. Pas de relation instance-à-instance, pas de polymorphisme fin (p. 138). Le pattern vit sur un `Record Set` — une représentation tabulaire en mémoire (p. 137).

**Quand** (p. 138-139) : l'environnement fournit un `Record Set` de première classe et des outils qui travaillent dessus (COM, .NET/ADO). Fowler est net : dans un tel environnement, il ne voit pas de raison d'utiliser un Transaction Script ; sans cet outillage, il ne voit pas de raison d'utiliser Table Module (p. 44).

**La leçon transposable** : le Table Module n'est pas un « mauvais Domain Model ». C'est un choix d'épouser la structure tabulaire quand l'écosystème la met au centre. Si l'écosystème ne le fait pas, le pattern n'apporte rien.

### Le point de bascule, en signaux

| Signal observé | Ce qu'il indique | Style |
|---|---|---|
| Règles stables, peu nombreuses, une procédure par action | pas de structure à porter | Transaction Script |
| Duplication entre transactions, cascade de `if` sur un type | la logique se répète et se ramifie | Domain Model |
| Environnement centré sur des `Record Set`, outils tabulaires | la structure de données est déjà la table | Table Module |
| Règles volatiles, plusieurs algorithmes pour un même calcul | le polymorphisme paie | Domain Model riche |
| Équipe qui connaît les modèles objets | coût d'entrée amorti | Domain Model plus tôt |
| Équipe qui ne les connaît pas | le coût d'entrée n'est pas amorti | commencer simple, refactorer |

Les styles **ne sont pas exclusifs** : « it's quite common to use Transaction Script for some of the domain logic and Table Module or Domain Model for the rest » (p. 44).

## 3. Service Layer (ch. 2 PDF 45, ch. 9 PDF 143-149)

« Defines an application's boundary with a layer of services that establishes a set of available operations and coordinates the application's response in each operation » (p. 143, Randy Stafford).

**Deux logiques, pas une** (p. 144) :

| | Domain logic | Application logic |
|---|---|---|
| Objet | le problème métier : calculer une reconnaissance de revenu | la responsabilité applicative : notifier, publier, orchestrer |
| Propriétaire | le Domain Model | la Service Layer |
| Si mélangées | le modèle devient moins réutilisable et plus couplé à l'application | la logique applicative est difficile à remplacer (workflow, messagerie) |

C'est la distinction la plus utile du chapitre, et celle qui manque le plus souvent dans le code réel : **un service applicatif ne contient pas de règle métier** — il coordonne. `ddd-implementing` dit la même chose avec le vocabulaire de Vernon ; ce fichier en donne le critère de partage.

**Trois dosages** (p. 45) :

1. **Facade pure** : toute la logique est dans le domaine, la Service Layer relaie et porte les frontières (transaction, sécurité).
2. **Operation script** : la logique d'application (et parfois la logique métier) est dans les méthodes du service ; le domaine est simple, souvent en `Active Record`.
3. **Controller-entity** : la logique propre à un cas d'usage est dans le service, la logique partagée dans les entités. Fowler avoue ne pas aimer ce dosage : les contrôleurs de cas d'usage, comme tout Transaction Script, encouragent la duplication (p. 45).

**Quand l'omettre** (p. 146) : un seul type de client et pas de réponse impliquant plusieurs ressources transactionnelles. Ajouter la couche « au cas où » est un coût sans bénéfice.

**Ne pas confondre avec Session Facade** (p. 146) : Session Facade est né du besoin de masquer le coût des appels distants sur des entity beans ; Service Layer est une frontière applicative, indépendante de la technologie. La confusion est fréquente et conduit à distribuer ce qui n'a pas besoin de l'être.

## 4. Erreurs et impasses assumées

- **La courbe de complexité n'est pas quantifiée.** Fowler le dit et s'en moque (p. 43). Ne pas transformer « 7.42 » en seuil : c'est une plaisanterie sur l'absence de métrique.
- **Le mythe du choix définitif.** Le changement Transaction Script → Domain Model est faisable ; l'inverse est coûteux (p. 44). Ce n'est pas une raison pour ne pas choisir tôt, mais ce n'est pas une condamnation.
- **EJB et entity beans** (p. 130) : Fowler les juge adaptés à une logique modeste, pas à un modèle riche. Le digest retient le principe — indépendance du modèle vis-à-vis du runtime — pas la conclusion technologique de 2002.
- **Table Module lié au `Record Set`** : le pattern perd sa raison d'être hors d'un écosystème qui fournit cette structure (p. 44, 138-139). Le transposer dans un environnement sans `Record Set` produit une couche d'objets sans identité, sans bénéfice.
- **La Service Layer n'est pas un fourre-tout** : y mettre la logique métier vide le domaine et fabrique un modèle anémique. C'est l'avertissement de Fowler (p. 144) et celui de `ddd-implementing` (service applicatif mince).

## 5. Ce que ce fichier ne donne pas

- **Aucun code transposé.** Les listings Java et C# du livre ne sont pas recopiés : ils illustrent une répartition de responsabilités, pas une API.
- **Aucune recommandation d'ORM ni de framework.** Le choix du style précède l'outil ; `Data Mapper` et `Active Record` sont définis dans le fichier suivant.
- **Aucune règle d'agrégat.** La frontière de consistance appartient à `ddd-tactical` et `ddd-implementing` ; ce fichier parle de couches et de styles, pas d'invariants.
- **Aucune stratégie de test.** Le test qui prouve une frontière transactionnelle est traité par `ddd-implementing` § 9.

## 6. Vocabulaire

| Terme | Sens dans ce fichier |
|---|---|
| **Layer** | responsabilité logique (presentation, domain, data source), pas processus |
| **Transaction Script** | une procédure par transaction |
| **Domain Model** | objets qui portent données et comportement |
| **Table Module** | une instance pour toute une table |
| **Service Layer** | frontière applicative ; coordonne, ne décide pas du métier |
| **Record Set** | représentation tabulaire en mémoire, au centre du Table Module |
| **Complexity booster** | distribution, multithreading, fossé objet-relationnel, multiplateforme, performance extrême |
