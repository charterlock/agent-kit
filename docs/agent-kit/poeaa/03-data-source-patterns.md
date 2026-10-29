# Les patterns de source de données

Ce fichier couvre le chapitre 10 (PDF 150-185). Une seule question : **qui traduit entre les objets et la base ?** Quatre réponses, du plus proche du SQL au plus isolé du domaine.

## 1. Table Data Gateway (PDF 151-157)

« An object that acts as a Gateway to a database table. One instance handles all the rows in the table » (p. 151).

- Tout le SQL d'une table — `select`, `insert`, `update`, `delete` — vit dans une classe.
- Généralement **sans état** : elle pousse les données dans les deux sens.
- Elle rend un `Record Set`, ce qui la marie naturellement avec un `Table Module` (p. 49).
- Une par table, mais aussi une par vue ou par requête nommée (p. 152).

**Quand** : domaine simple, `Table Module`, ou besoin de concentrer le SQL pour les DBA. C'est le choix par défaut de Fowler pour un script simple : « A glance at my Ruby and Python scripts will confirm this » (p. 49).

**Le piège** : faire rendre des objets du domaine au gateway. Cela crée une dépendance bidirectionnelle entre le domaine et le gateway, « something I'm always reluctant to do » (p. 152).

## 2. Row Data Gateway (PDF 158-164)

« An object that acts as a Gateway to a single record in a data source. There is one instance per row » (p. 158).

- Une instance par ligne, un champ par colonne.
- **Aucune logique métier** : uniquement l'accès aux données (p. 159).
- La différence avec `Active Record` est exactement là : « if there's any domain logic present, you have an Active Record » (p. 159).
- Peut servir de **support de données** à un objet du domaine, sans copier les champs (p. 163-164).

**Quand** : on veut des objets-lignes utilisables dans le langage, sans que le domaine connaisse le SQL. C'est fastidieux à écrire, et un bon candidat à la génération à partir de métadonnées (p. 159).

## 3. Active Record (PDF 165-169)

« An object that wraps a row in a database table or view, encapsulates the database access, and adds domain logic on that data » (p. 165).

- La classe correspond étroitement à la table : un champ par colonne.
- Elle porte **à la fois** l'accès aux données et la logique métier.
- Elle ne cache pas la présence de la base : « they don't hide the fact that a relational database is present » (p. 166).
- Conséquence : peu d'autres patterns de mapping sont nécessaires, mais les tests deviennent plus lents et plus couplés.

**Quand** : `Domain Model` simple, schéma isomorphe au modèle, base sous contrôle de l'équipe (p. 174). Dès que la logique se complexifie, l'Active Record casse : le un-à-un classe/table ne tient plus, l'héritage relationnel résiste, et tester sans base devient nécessaire (p. 50).

## 4. Data Mapper (PDF 170-185)

« A layer of Mappers that moves data between objects and a database while keeping them independent of each other and the mapper itself » (p. 170).

- Le domaine **ne sait pas** qu'une base existe : ni SQL, ni schéma (p. 170).
- Toute la couche peut être substituée, pour les tests ou pour changer de base (p. 171).
- C'est l'architecture la plus complexe, et celle qui isole le mieux.
- Un mapper simple fait du champ-à-champ ; un mapper réel gère les classes éclatées en plusieurs tables, l'héritage et la reconstitution des liens (p. 171).

**Quand** : `Domain Model` riche, règles complexes, besoin de tester le domaine sans base. Fowler ne choisirait pas `Data Mapper` sans `Domain Model`, mais admet un `Domain Model` simple avec `Active Record` (p. 174).

**Le conseil économique** : « For most cases I recommend buying a database-mapping layer rather than building one yourself » (p. 174). Construire un mapper complet est un chantier ; l'acheter ou l'adopter est souvent rationnel.

## 5. La échelle de choix

| Signal | Pattern | Pourquoi |
|---|---|---|
| Le SQL doit être concentré, le domaine reste procédural | `Table Data Gateway` | une classe par table, SQL localisé |
| On veut des objets-lignes sans logique métier | `Row Data Gateway` | une instance par ligne, accès typé |
| Domaine simple, schéma proche du modèle | `Active Record` | une classe = une table, logique incluse |
| Domaine riche, schéma indépendant | `Data Mapper` | isolation complète, coût maximal |
| Le domaine est un `Table Module` | `Table Data Gateway` | les deux travaillent sur un `Record Set` |

**La règle de lecture** : plus le domaine est riche, plus l'indirection est nécessaire — et plus elle coûte. Choisir un `Data Mapper` pour un CRUD, c'est payer une couche de mapping pour un problème qui n'en a pas besoin. Choisir un `Active Record` pour un domaine à stratégies, c'est coupler le modèle au schéma au moment où il en a le plus besoin de s'en libérer.

## 6. Ce que ces patterns ne font pas

- **Ils ne suivent pas les changements.** Un `Active Record` sait se sauver, mais personne ne coordonne l'ensemble des objets modifiés : c'est `Unit of Work` (`04-…`).
- **Ils ne garantissent pas l'identité.** Deux `find` peuvent rendre deux objets pour la même ligne : c'est `Identity Map`.
- **Ils ne décident pas quand charger.** C'est `Lazy Load`.
- **Ils ne définissent pas la frontière transactionnelle.** Elle appartient au service applicatif (`ddd-implementing`).
- **Ils ne remplacent pas un Repository.** Le Repository est une abstraction de collection orientée agrégat ; un gateway ou un mapper est une mécanique d'accès. Confondre les deux est la collision que `skills-map.md` arbitre.
