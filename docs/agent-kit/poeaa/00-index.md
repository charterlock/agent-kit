# PoEAA — carte de lecture (tranche persistance)

Référence de travail pour **choisir où vit la logique métier et comment la persister**, sans supposer un langage ni un ORM.

**Source** : Martin Fowler, avec David Rice, Matthew Foemmel, Edward Hieatt, Robert Mee et Randy Stafford, *Patterns of Enterprise Application Architecture*, Addison-Wesley, 2002. Le fichier utilisé est un PDF de **487 pages**, édition électronique sans folio imprimé, provenant du dépôt de sources du kit ; l'édition imprimée en compte 560.

**Ce digest est une tranche, pas le livre.** Il couvre les chapitres 1, 2, 3, 5, 9, 10, 11, 12 et 16 — PDF 30-213, 214-298 et 399-432, soit 268 pages. Les chapitres hors périmètre sont listés plus bas avec la raison de leur exclusion.

**Conséquences de lecture, à ne jamais oublier** :

1. Les pages citées sont celles du **PDF** (`p. 187` désigne la page 187 du fichier). Les renvois internes du livre (« Unit of Work (184) ») utilisent la pagination imprimée et **ne se convertissent pas par un décalage fixe** : Transaction Script est en PDF 122 pour une référence à 110 ; Unit of Work en PDF 187 pour une référence à 184. Se fier au titre, pas au renvoi.
2. Les exemples sont écrits en **Java et C#**, en 2002. Le raisonnement se transpose ; le code, non. Ce digest ne recopie pas les listings et ne les traduit pas : il nomme le mécanisme et son prix.
3. Les patterns sont **conceptuels par construction** : ils décrivent une répartition de responsabilités, pas une API. Aucune règle de ce dossier ne dépend d'un framework ; les équivalents concrets appartiennent au projet qui les emploie.

## Le plan de lecture

| Thème | Chapitres | Pages PDF | Question à laquelle il répond |
|---|---|---|---|
| Les couches et le choix de style | 1-2, 9 | 30-46, 121-149 | Où mettre la logique métier, et faut-il un modèle objet ? |
| Le problème du mapping | 3 | 47-69 | Pourquoi un objet et une table ne se ressemblent pas, et ce que ça coûte |
| Les patterns de source de données | 10 | 150-185 | Qui traduit entre objets et lignes : gateway, record, mapper ? |
| Identité, unité de travail, chargement | 11 | 186-213 | Pourquoi deux lectures rendent la même instance, qui commit, quand charger |
| Identité relationnelle et liens | 12 | 214-257 | Comment une clé, une référence et une collection traversent la frontière |
| Objets possédés, valeurs, LOB | 12 | 258-270 | Quand un objet n'a pas de table à lui |
| Héritage | 12 | 271-298 | Une hiérarchie de classes dans un schéma sans héritage |
| La concurrence hors ligne | 5, 16 | 78-93, 399-432 | Deux utilisateurs, deux transactions longues, un agrégat |

Les fichiers thématiques de la tranche :

## Les fichiers

| Fichier | Contenu | Pages PDF |
|---|---|---|
| `01-domain-logic.md` | Les trois couches, le choix de style (Transaction Script, Domain Model, Table Module), Service Layer, et le point de bascule | 30-46, 121-149 |
| `02-mapping-to-relational.md` | Le problème du mapping : SQL hors du domaine, problème comportemental, mapping structurel en carte, connexions | 47-69 |
| `03-data-source-patterns.md` | Table Data Gateway, Row Data Gateway, Active Record, Data Mapper, et l'échelle de choix | 150-185 |
| `04-unit-of-work-identity-map-lazy-load.md` | Les trois mécanismes comportementaux et leur prix | 186-213 |
| `05-offline-concurrency.md` | Optimistic, Pessimistic, Coarse-Grained et Implicit Lock | 78-93, 399-432 |
| `06-identity-and-links.md` | Identity Field, Foreign Key Mapping, Association Table Mapping | 214-257 |
| `07-owned-objects-and-lob.md` | Dependent Mapping, Embedded Value, Serialized LOB | 258-270 |
| `08-inheritance-mapping.md` | Single, Class et Concrete Table Inheritance, Inheritance Mappers | 271-298 |
| `09-quick-reference.md` | Synthèse écrite par le kit, **pas un chapitre** : coût des styles, mécanismes, concurrence, mapping, signaux d'alerte, checklist, refus. Chargée à la demande par le skill `enterprise-persistence` | — |

## La structure du livre

Fowler sépare le livre en deux parties, et la tranche emprunte aux deux.

| Partie | Contenu | Pages PDF |
|---|---|---|
| Narratives (ch. 1-8) | Les problèmes : couches, logique métier, mapping, web, concurrence, session, distribution | 30-120 |
| Patterns (ch. 9-18) | Le catalogue, classé par couche | 121-486 |

La partie « Narratives » donne les **forces** ; la partie « Patterns » donne les **formes**. Un pattern lu sans son chapitre narratif devient une recette — c'est pourquoi la tranche garde les chapitres 1, 2, 3 et 5 avec les patterns correspondants.

## Ce que ce digest ne couvre pas, et pourquoi

| Chapitres | Sujet | Raison de l'exclusion |
|---|---|---|
| 4, 14 | Présentation web (MVC, Page Controller, Template View…) | Hors du code de domaine qu'un agent écrit ; la couche web n'est pas le sujet du kit |
| 6, 17 | État de session (Client, Server, Database Session State) | Suppose un serveur web avec session ; sans rapport avec la persistance du modèle |
| 7, 15 | Distribution (Remote Facade, DTO) | Déjà couvert par `iddd/08` sous le vocabulaire de Vernon ; rien à ajouter ici |
| 13 | Metadata Mapping, Query Object, Repository | REPOSITORY appartient à `ddd-tactical` et `ddd-implementing` ; le dupliquer créerait la collision que `skills-map.md` arbitre |
| 18 | Base patterns (Gateway, Registry, Money…) | Vocabulaire de soutien, sans décision propre dans le périmètre |

Ces exclusions sont **assumées** : le kit préfère un trou nommé à une couverture factice. Un projet qui a besoin d'un chapitre exclu le dit, et la tranche s'étend.

## Ce que le livre ne donne pas

- **Aucun exemple Node.js, TypeScript, Python ni Go.** Les mécanismes se transposent ; les noms d'API, non.
- **Aucune comparaison d'ORM modernes.** Le livre précède Prisma, TypeORM, MikroORM, Sequelize et les migrations déclaratives. Chercher dans ce dossier « quel ORM choisir » est une erreur de lecture : il répond « quel mécanisme est en jeu », pas « quelle bibliothèque ».
- **Aucune stratégie de test de la persistance.** Les tests d'intégration de repository sont traités par `ddd-implementing` (in-memory puis réel), pas ici.
- **Aucune règle d'agrégat.** La frontière transactionnelle et les invariants appartiennent à `ddd-tactical` et `ddd-implementing` ; cette tranche explique seulement qui commit et quand.

## Articulation avec les skills existants

| Sujet | Propriétaire | Ce que cette tranche ajoute |
|---|---|---|
| Invariants, AGGREGATE, frontière de consistance | `ddd-tactical`, `ddd-implementing` | rien : elle délègue |
| REPOSITORY : interface orientée collection ou persistance | `ddd-tactical`, `ddd-implementing` | rien : elle délègue, et ne redéfinit pas le pattern |
| Direction des dépendances, base comme détail | `clean-architecture` | le vocabulaire des mécanismes qui rendent ce détail remplaçable |
| Qualité du code de persistance | `clean-code` | rien |
| **Choix du style de logique métier** | cette tranche | Transaction Script, Table Module, Active Record, et le point de bascule vers Domain Model |
| **Unité de travail, identité, chargement paresseux** | cette tranche | ce que l'ORM fait à ta place, et ce qu'il ne fait pas |
| **Concurrence hors ligne** | cette tranche | verrou optimiste et pessimiste entre deux requêtes |

Le kit opérationnel correspondant est le skill `enterprise-persistence`, écrit après les fichiers thématiques.
