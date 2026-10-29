# Mapper une hiérarchie d'héritage

Ce fichier couvre la fin du chapitre 12 (PDF 271-298) : `Single Table Inheritance`, `Class Table Inheritance`, `Concrete Table Inheritance` et `Inheritance Mappers`.

Le problème est posé au chapitre 3 (p. 60-62) : une base relationnelle n'a pas d'héritage. Trois formes répondent, aucune ne gagne partout, et **elles se mélangent dans une même hiérarchie** (p. 272, 280, 289).

## `Single Table Inheritance`

> Represents an inheritance hierarchy of classes as a single table that has columns for all the fields of the various classes. (p. 271)

Une table, toutes les colonnes, des trous selon la sous-classe. Une **colonne de type** dit quelle classe instancier : nom de classe ou code (p. 271).

| Forces | Faiblesses |
|---|---|
| une seule table, **aucune jointure** | colonnes inutilisées, espace perdu (p. 272) |
| refactoring de champs sans changer le schéma | table large, index nombreux, verrous fréquents (p. 272) |
| | un seul espace de noms : préfixer les colonnes par la classe (p. 272) |

Fowler note qu'Oracle compresse bien les colonnes vides, surtout placées à droite (p. 272).

## `Class Table Inheritance`

> Represents an inheritance hierarchy of classes with one table for each class. (p. 279)

Une table par classe, y compris abstraites. Les champs correspondent directement (p. 279).

### Relier les lignes

Deux options (p. 279) :

- **clé primaire commune** : la ligne 101 de `footballers` et la ligne 101 de `players` désignent le même objet ;
- **clé propre + clé étrangère** vers la table mère.

### Le coût de chargement

C'est le point dur (p. 279-280) :

- un appel par table : trop d'allers-retours ;
- une jointure : au-delà de trois ou quatre tables, les optimiseurs deviennent mauvais ;
- une jointure externe : nécessaire quand on ne sait pas quelles tables sont concernées, mais non standard et lente ;
- lire la table racine puis décider : plusieurs requêtes.

| Forces | Faiblesses |
|---|---|
| chaque colonne est utile, schéma lisible | chargement multi-tables (jointure ou requêtes) (p. 280) |
| lien modèle/base très direct | tout refactoring de champ change la base |
| | tables mères potentiellement goulot |
| | normalisation qui complique les requêtes ad hoc |

## `Concrete Table Inheritance`

> Represents an inheritance hierarchy of classes with one table per concrete class in the hierarchy. (p. 287)

Une table par classe concrète ; **les champs de la superclasse sont dupliqués** dans chaque table (p. 287).

### Le piège des clés

Les clés doivent être uniques **sur toute la hiérarchie**, pas seulement par table. Sinon, un même identifiant peut exister dans deux tables et produire deux lignes pour une clé (p. 287). On ne peut donc pas s'appuyer sur la contrainte de clé primaire de la base. Solutions : un allocateur de clés global, ou une clé composée incluant l'identifiant de table (p. 288).

### Intégrité référentielle

Une table de lien ne peut pas référencer une classe abstraite : il n'y a pas de table pour elle. Choix : renoncer à l'intégrité référentielle, ou multiplier les tables de lien (p. 288).

### Recherche

Un `find` sur la superclasse doit interroger **toutes** les tables : plusieurs requêtes ou une jointure externe (p. 288). Connaître la classe concrète évite ce coût (p. 288).

| Forces | Faiblesses |
|---|---|
| chaque table est autonome, sans colonnes inutiles | clés difficiles (p. 289) |
| aucune jointure en lecture | pas de relation vers une classe abstraite |
| charge répartie entre tables | refactoring de champ à répercuter partout |
| | `find` sur la superclasse = toutes les tables |

## `Inheritance Mappers`

> A structure to organize database mappers that handle inheritance hierarchies. (p. 296)

La structure est la même pour les trois formes (p. 296).

### Principe

- **un mapper par classe de domaine**, qui charge et sauve ses propres données ;
- les hooks `load` et `save` remontent la chaîne : chaque classe traite ses champs puis appelle sa superclasse (p. 297) ;
- `insert` et `update` vivent sur la superclasse : créer la ligne, puis sauver par hooks (p. 297).

### Le `find` ne s'hérite pas

`find` est déclaré sur chaque mapper concret, parce qu'il renvoie le type concret : un langage à typage statique ne permet pas de changer le type de retour d'une méthode héritée. Renvoyer le type abstrait forcerait un transtypage, à éviter (p. 297).

### Charger au niveau abstrait

Pour un `find` sur la classe mère (par exemple `Player`), Fowler sépare deux classes (p. 297) :

- un **mapper abstrait** qui sait charger la partie commune ;
- un **mapper de façade** qui choisit le mapper concret et lui délègue `find`, `insert`, `update`.

### Alternatives

Le livre en voit deux, toutes deux mauvaises (p. 297-298) : dupliquer le mapping de la superclasse dans chaque mapper concret — « a heinous crime » — ou fondre l'interface dans le mapper abstrait, ce qui donne une classe confuse. Conclusion : « it's hard to think of a good alternative to this pattern » (p. 298).

## Choisir — sans chercher un gagnant

| Critère | `Single Table` | `Class Table` | `Concrete Table` |
|---|---|---|---|
| lecture | aucune jointure | jointure ou requêtes | aucune jointure |
| schéma | large, troué | propre, normalisé | dupliqué |
| clés | simples | simples | **uniques sur la hiérarchie** |
| refactoring de champs | gratuit | coûteux | coûteux et répété |
| requête sur la superclasse | naturelle | jointure | toutes les tables |
| intégrité vers l'abstrait | possible | possible | **impossible** |

Le livre répète qu'il ne faut **pas** choisir une seule forme pour toute la hiérarchie : quelques classes proches dans une table unique, et `Concrete Table` pour celles qui ont beaucoup de données propres (p. 272, 280, 289).

## Ce que ce chapitre ajoute au kit

1. **L'héritage est un choix de schéma**, pas une propriété du langage : les trois formes ont un coût mesurable en jointures, clés et refactorings.
2. **La clé doit être pensée à l'échelle de la hiérarchie** dès qu'on quitte `Single Table`.
3. **`Inheritance Mappers` est une structure, pas un pattern de plus** : elle décrit comment organiser le code de mapping, quel que soit le schéma choisi.
4. **Aucune de ces décisions n'appartient au domaine** : elles appartiennent à la couche de mapping, et le modèle doit rester inchangé quand on en change (p. 297-298).
