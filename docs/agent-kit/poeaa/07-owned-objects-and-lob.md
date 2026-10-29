# Objets possédés et valeurs

Ce fichier couvre la suite du chapitre 12 (PDF 258-270) : `Dependent Mapping`, `Embedded Value`, `Serialized LOB`. Trois façons de ne pas créer une table pour chaque classe.

## `Dependent Mapping`

> Has one class perform the database mapping for a child class. (p. 258)

Un objet qui n'existe que dans le contexte d'un autre — une piste sur un album — n'a pas besoin d'un mapper propre. Le mapper du parent fait tout (p. 258).

### Propriétés

- **un seul propriétaire**, obligatoire (p. 258) ;
- **pas d'`Identity Field`**, donc **pas d'`Identity Map`** et **pas de `find`** : on charge toujours par le parent (p. 258) ;
- la clé primaire est souvent **composite**, incluant celle du propriétaire (p. 259) ;
- aucune autre table ne doit pointer vers le dépendant (p. 259).

### Mises à jour

Comme il n'y a pas de référence externe, on peut **supprimer puis réinsérer** tous les dépendants du propriétaire : pas besoin de calculer les différences (p. 259).

Conséquence à ne pas manquer : toute modification d'un dépendant doit **marquer le propriétaire comme modifié**. Rendre le dépendant immuable — donc remplacer au lieu de modifier — simplifie le mapping, au prix d'un modèle mémoire moins commode (p. 259).

### Préconditions strictes

Le livre les énumère sans ambiguïté (p. 259) :

1. exactement un propriétaire ;
2. aucune référence depuis un autre objet que le propriétaire.

Il déconseille les graphes étendus de dépendants : on ne peut y accéder que par la racine, ce qui mène à des schémas de recherche compliqués (p. 259).

### Ne pas l'utiliser avec un `Unit of Work`

« I don't recommend Dependent Mapping if you're using Unit of Work » (p. 259). La stratégie supprimer/réinsérer n'apporte rien quand un `Unit of Work` suit déjà les changements, et les dépendants échappent à son contrôle. Exemple rapporté : des lignes orphelines laissées par des tests qui croyaient tout nettoyer (p. 260).

## `Embedded Value`

> Maps an object into several fields of another object's table. (p. 263)

Un petit objet-valeur — monnaie, plage de dates — n'a pas de table à lui. Ses champs vont dans la table du propriétaire (p. 263). C'est un cas particulier de `Dependent Mapping`, avec un seul dépendant (p. 263).

### Quand l'utiliser

- **tous les objets-valeurs** devraient être persistés ainsi : personne ne veut une table de montants (p. 263) ;
- zone grise : les objets-références comme une adresse de livraison. Deux questions décident — charge-t-on les données seulement avec le propriétaire ? faut-il les interroger en SQL ? (p. 263-264) ;
- schéma existant : une table peut être découpée en plusieurs objets mémoire, à condition que toute modification marque le propriétaire (p. 264).

### Limites

- convient à un dépendant unique, ou à quelques dépendants séparés (p. 264) ;
- pour plusieurs dépendants, on obtient des champs numérotés : schéma confus et requêtes pénibles ; `Serialized LOB` est alors préférable (p. 264).

### `Embedded Value` ou `Serialized LOB` ?

Le critère décisif : **peut-on avoir besoin d'interroger les valeurs en SQL ?** Si oui, `Embedded Value`. Si le graphe n'est jamais interrogé en dehors de l'application, `Serialized LOB` (p. 264).

## `Serialized LOB`

> Saves a graph of objects by serializing them into a single large object (LOB), which it stores in a database field. (p. 266)

Un graphe d'objets dont l'information est dans les **liens** — une hiérarchie d'organisation, par exemple — se mappe mal en SQL : beaucoup de jointures, lentes et pénibles. On le sérialise dans une colonne (p. 266).

### BLOB ou CLOB

| Format | Avantages | Inconvénients |
|---|---|---|
| **BLOB** binaire | simple si la plateforme sérialise, espace minimal | illisible, et surtout **problème de version** : un changement de classe peut rendre les anciennes données illisibles (p. 267) |
| **CLOB** texte | lisible dans la ligne | plus d'espace, parseur à écrire ou à choisir (p. 267) |
| **XML** | parseur standard, outils | très verbeux ; XML zippé si l'espace compte (p. 267) |

Le problème de version est le plus sérieux : les données vivent longtemps, les classes changent (p. 267).

### Identité et duplication

Ne pas mettre le LOB client dans la table des commandes : il serait copié à chaque commande et les mises à jour deviendraient incohérentes. Sauf si l'on veut précisément un **instantané** du client au moment de la commande — ce qui évite une relation temporelle (p. 267).

En général, surveiller les données dupliquées, y compris les chevauchements partiels entre deux LOB (p. 267).

### Quand l'utiliser

- quand on peut **isoler une partie du modèle** qui ne sera pas interrogée en SQL (p. 267) ;
- mal quand des objets extérieurs référencent des objets internes au LOB : il faut un schéma de références, faisable mais pénible (p. 267) ;
- une base de reporting dénormalisée accepte souvent la même structure (p. 267).

### Risque d'exploitation

Un LOB en texte peut être **édité à la main** dans la base et devenir illisible pour le code de chargement. Une validation par DTD ou schéma XML limite le risque (p. 270).

## Le critère de choix

| Situation | Pattern |
|---|---|
| objet-valeur, valeurs potentiellement interrogées en SQL | `Embedded Value` |
| objet possédé, plusieurs-à-un, identité inutile | `Dependent Mapping` |
| graphe isolé, jamais interrogé par SQL | `Serialized LOB` |
| objet possédé mais référencé ailleurs | `Foreign Key Mapping` |

Le fil conducteur : **l'identité est le critère**. Dès qu'un objet a besoin d'être retrouvé seul, il lui faut une clé et un mapper. Sinon, il se range dans son propriétaire.
