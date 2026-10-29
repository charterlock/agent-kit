# Identité et liens

Ce fichier couvre le début du chapitre 12 (PDF 214-257) : `Identity Field`, `Foreign Key Mapping`, `Association Table Mapping`. Il complète le chapitre 3 (`02-mapping-to-relational.md`), qui posait le problème sans catalogue.

## `Identity Field`

> Saves a database ID field in an object to maintain identity between an in-memory object and a database row. (p. 215)

Un objet mémoire n'a pas besoin de clé : le langage garantit l'identité. Une ligne de table en a besoin. Pour réécrire les données, il faut relier les deux. Le pattern est trivial dans son principe et rempli de décisions dans les détails (p. 215).

### Choisir la clé

| Décision | Recommandation du livre | Raison |
|---|---|---|
| clé signifiante ou non | **non signifiante** | une clé doit être unique et **immuable** ; l'erreur humaine casse les deux (p. 215) |
| simple ou composée | **simple** par défaut | même code de manipulation partout ; une composée demande un traitement spécial (p. 215) |
| type | **entier long** | l'égalité est l'opération principale, l'incrément doit être simple (p. 216) |
| dates ou heures | **à éviter** | signifiantes, portabilité, précision fractionnaire → collisions d'identité (p. 216) |
| unicité table ou base | table par défaut ; **base** simplifie un `Identity Map` unique | (p. 216) |
| hiérarchie d'héritage | **unicité sur toute la hiérarchie** | indispensable pour `Concrete` et `Class Table Inheritance` (p. 216) |

### Représenter la clé

Une clé composée mérite une **classe de clé** dont l'égalité est le comportement central (p. 216). Le comportement commun peut vivre dans une `Layer Supertype` (p. 216).

### Obtenir une nouvelle clé

| Mécanisme | Coût |
|---|---|
| auto-génération par la base | souvent inutilisable : la clé n'est pas connue avant le commit, donc on ne peut pas insérer des objets liés dans la même transaction (p. 217) |
| séquence / compteur (Oracle) | parfait pour le besoin, mais non standard (p. 217) |
| GUID | unique partout, mais long : difficiles à saisir, coûteux en index (p. 217) |
| `max + 1` | verrouille toute la table ; acceptable seulement si les insertions sont rares (p. 217) |
| table de clés, réservation par blocs | standard et performant, à condition de séparer la transaction (p. 217-218) |

La table de clés se lit et s'incrémente dans une **transaction séparée** : le verrou dure alors le temps de la réservation, pas toute la transaction métier. Contrepartie : une annulation perd les numéros réservés — sans importance, « numbers are cheap » (p. 217).

Isoler la génération de clés dans sa propre classe facilite aussi la substitution en test (p. 218).

### Quand l'utiliser

- avec un `Domain Model` ou un `Row Data Gateway` (p. 218) ;
- **pas** avec `Transaction Script`, `Table Module` ou `Table Data Gateway` (p. 218) ;
- pour un petit objet-valeur sans table, préférer `Embedded Value` ;
- pour un graphe non interrogé en SQL, préférer `Serialized LOB` (p. 218).

## `Foreign Key Mapping`

> Maps an association between objects to a foreign key reference between tables. (p. 233)

Une référence d'objet devient une clé étrangère. C'est le cas de base de toute association (p. 233).

### Collection : inverser la direction

On ne stocke pas une collection dans une colonne. La clé étrangère passe donc **du côté enfant** : le morceau porte la clé de l'album, pas l'inverse (p. 234).

Trois façons de traiter les mises à jour d'une collection (p. 234-235) :

| Stratégie | Condition | Coût |
|---|---|---|
| supprimer puis réinsérer | seulement si les enfants sont des `Dependent Mapping` | simple, brutal |
| ajouter un pointeur retour | modifie le modèle objet | l'association devient bidirectionnelle |
| différencier la collection | garder l'état lu, ou relire la base | plus fin, plus de code |

Le `Unit of Work` facilite la différenciation : un objet neuf est inséré avant d'être référencé (p. 235).

### Traiter les retraits

Trois cas (p. 235-236) :

- l'enfant a **changé de parent** → il sera mis à jour avec le nouveau parent ;
- l'enfant n'a **plus de parent** → mettre la clé étrangère à null ;
- l'enfant est **supprimé** → le supprimer.

Un lien **immuable** simplifie tout : ajouter = insérer, retirer = supprimer (p. 236).

### Cycles

Un chargement peut boucler : commande → client → paiements → commandes → … (p. 236). Deux issues :

1. `Lazy Load` aux bons endroits pour casser le cycle ;
2. créer l'objet vide et l'inscrire immédiatement dans l'`Identity Map`, pour que le retour de cycle le retrouve (p. 236).

### Quand l'utiliser

Presque toutes les associations, **sauf** plusieurs-à-plusieurs (p. 236). Si la cible est un objet-valeur, utiliser `Embedded Value` (p. 236).

### Optimisation : la requête multitable

Une requête par table est conceptuellement propre mais coûteuse en appels distants. Fowler montre une jointure qui charge l'album et l'artiste en un seul appel, au prix d'un mapper qui connaît la structure du résultat (p. 240-241).

## `Association Table Mapping`

> Saves an association as a table with foreign keys to the tables that are linked by the association. (p. 245)

Une association plusieurs-à-plusieurs n'a pas de côté mono-valué pour porter la clé : on crée une **table de lien** (p. 245).

### Fonctionnement

- la table de lien n'a **pas d'objet mémoire**, donc **pas d'identité** ;
- sa clé primaire est la composition des deux clés étrangères (p. 245) ;
- le chargement se fait en deux requêtes : le lien, puis l'objet lié — ou une jointure pour tout ramener d'un coup (p. 245).

La table de lien se traite comme un `Dependent Mapping` : aucune autre table ne la référence, donc on peut créer et détruire les liens librement (p. 245). L'exemple du livre supprime tous les liens puis les réinsère, ce qui évite de calculer les ajouts et retraits (p. 249).

### Le coût en requêtes

Charger 100 employés avec leurs compétences prend **101 requêtes** dans la version naïve (p. 252). La version optimisée joint les trois tables et reconstruit les objets en une passe, avec un objet de chargement dédié (p. 252-257). Fowler le dit explicitement : à réserver aux endroits lents, pas par défaut (p. 252).

### Quand l'utiliser

- cas canonique : plusieurs-à-plusieurs, sans alternative réelle (p. 246) ;
- aussi quand on **ne peut pas modifier** les tables existantes, ou quand le schéma impose déjà une table d'association (p. 246) ;
- une table d'association qui porte des données (emploi d'une personne dans une entreprise) n'est plus un simple lien : c'est un **objet de domaine** (p. 246).

## Ce que ces trois patterns imposent au modèle

1. **L'identité est une décision de conception**, pas un détail d'ORM : type, unicité, génération pèsent sur la transaction et les performances (p. 215-218).
2. **Une collection persistée inverse la direction de la référence** (p. 234).
3. **Le coût en requêtes est un choix de mapper**, pas une fatalité : la jointure optimisée existe, mais elle se paie en complexité (p. 252-257).
4. **Aucun de ces patterns ne dispense d'un `Unit of Work`** dès qu'il y a plusieurs objets liés à écrire ensemble (p. 235).
