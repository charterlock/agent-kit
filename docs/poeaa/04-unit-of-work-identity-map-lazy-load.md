# Identité, unité de travail, chargement

Ce fichier couvre le chapitre 11 (PDF 186-213). Trois mécanismes qui ne se voient pas dans un diagramme de classes mais dont l'absence se paie en production : **qui suit les changements, quelle instance représente quelle ligne, et quand les données arrivent en mémoire**.

## 1. Unit of Work (PDF 187-192)

« Maintains a list of objects affected by a business transaction and coordinates the writing out of changes and the resolution of concurrency problems » (p. 187).

**Le problème** (p. 187) : écrire à chaque modification produit beaucoup de petits appels, lents ; et cela impose une transaction ouverte pendant toute l'interaction, impossible quand une transaction métier s'étale sur plusieurs requêtes. Il faut donc **accumuler** les changements et les écrire ensemble, à la fin.

**Deux façons d'enregistrer un objet** :

| Enregistrement | Qui déclare le changement | Risque |
|---|---|---|
| **Par l'appelant** | le code qui modifie l'objet | un objet oublié n'est jamais écrit (p. 188) |
| **Par l'objet** | l'objet lui-même, dans ses setters ; chargé = propre, modifié = sale | nécessite que l'objet connaisse son Unit of Work (p. 188) |

Fowler préfère l'enregistrement par l'objet : laisser l'appelant responsable produit « far more confusion than would be worthwhile » (p. 188).

**Ce que le commit doit faire** : déterminer l'ordre des écritures (les inserts peuvent produire des clés dont les updates dépendent), grouper les commandes, et échouer ensemble. L'Unit of Work est aussi le lieu naturel pour fixer un **ordre de tables constant** et réduire les deadlocks (p. 191).

**Portée** : une Unit of Work par transaction métier, jamais partagée entre threads — un registre lié au thread ou un passage explicite, mais « make sure that more than one thread can't get access… there lies the way to madness » (p. 191).

**Quand** (p. 191) : dès qu'on modifie plusieurs objets dans une transaction, et surtout quand la transaction métier dépasse une requête. Sans Unit of Work, il faut écrire chaque objet au bon moment — ce qui devient faux dès qu'un ordre change.

## 2. Identity Map (PDF 196-199)

« Ensures that each object gets loaded only once by keeping every loaded object in a map » (p. 196).

**Deux problèmes, une réponse** :

1. **Correction** : deux objets en mémoire pour une même ligne, modifiés différemment, produisent des écritures incohérentes (p. 196).
2. **Performance** : recharger la même donnée coûte des appels inutiles (p. 196).

**La clé** : la clé primaire de la table, de préférence une clé de substitution, simple et immuable (p. 197). Une carte par table dans le cas isomorphe.

**Explicite ou générique** (p. 197) : une méthode par type (`findPerson(1)`) donne le contrôle de typage et la lisibilité ; une méthode générique (`find("Person", 1)`) est réutilisable mais moins vérifiable. Fowler préfère l'explicite.

**Portée** : une seule transaction métier. Une Identity Map qui survit à la session devient un cache, avec ses problèmes de fraîcheur — ce n'est plus le même objet.

**Quand** (p. 198) : dès qu'on charge et modifie des objets. C'est aussi un cache de lecture, mais son rôle premier est l'unicité d'instance. On peut séparer une carte en lecture seule et une carte modifiable (p. 198).

**Le lien avec Unit of Work** : « A common practice is to place an Identity Map within a Unit of Work » (p. 193). L'unité de travail suit les objets ; l'identité garantit qu'il n'y en a qu'un par ligne. Les deux se complètent, mais restent deux responsabilités.

## 3. Lazy Load (PDF 200-213)

« An object that doesn't contain all of the data you need but knows how to get it » (p. 200).

**Le problème** : charger un objet et tout son voisinage peut tirer une grande partie du graphe pour n'en utiliser qu'une fraction (p. 200). Le chargement paresseux place un marqueur et ne charge qu'à l'usage.

**Quatre implémentations** (p. 200-210) :

| Implémentation | Principe | Coût |
|---|---|---|
| **Lazy initialization** | le getter teste `null` et charge | simple, mais couple l'objet à la base (p. 201) |
| **Virtual proxy** | un objet qui ressemble à la cible et charge à la première méthode | transparent, mais **problème d'identité** : le proxy n'est pas l'objet (p. 201) |
| **Value holder** | un conteneur générique avec un loader | le type du champ trahit le mécanisme (p. 204-205) |
| **Ghost** | l'objet existe avec son identité, ses champs se chargent à l'accès | le plus transparent, le plus complexe (p. 207-210) |

**Le piège** : le **ripple loading**. Charger une collection d'objets paresseux puis les parcourir un par un déclenche une requête par élément — le contraire du but recherché (p. 202).

**Quand** (p. 202) : uniquement quand le coût de chargement est réel. Charger un champ de la même ligne n'a aucun intérêt : il arrive avec le reste. Le choix se fait entre **combien** charger et **combien d'appels** cela coûte.

**La règle d'identité** : un proxy ou un ghost doit rester compatible avec l'Identity Map. Deux proxies pour le même objet réel recréent le problème que l'Identity Map résout (p. 201).

## 4. Les trois ensemble

| Mécanisme | Question | Mauvaise réponse observable |
|---|---|---|
| **Unit of Work** | qui commit, et dans quel ordre ? | des écritures partielles, des `save()` oubliés, un ordre qui casse les clés étrangères |
| **Identity Map** | deux lectures, un ou deux objets ? | deux instances, des modifications qui s'écrasent |
| **Lazy Load** | quand la donnée arrive-t-elle ? | N+1 requêtes, ou un objet détaché qui explose à l'affichage |

**Ce qu'un ORM fait à ta place** — et ce qu'il ne fait pas :

- beaucoup fournissent une unité de travail et une identité par session ; encore faut-il **savoir où la session commence et finit** ;
- tous ne fournissent pas d'Identity Map : sans elle, deux lectures rendent deux objets ;
- le chargement paresseux est souvent disponible, rarement gratuit : la stratégie de chargement (eager, batch, jointure) reste une décision de conception.

**Ce que ces mécanismes ne font pas** :

- ils ne définissent pas la **frontière transactionnelle** : un agrégat par transaction, décidé par le service applicatif (`ddd-implementing`) ;
- ils ne remplacent pas un **Repository** : l'abstraction de collection et l'orientation agrégat restent chez `ddd-tactical` ;
- ils ne règlent pas la **concurrence hors ligne** : deux sessions, deux transactions longues, c'est `05-offline-concurrency.md`.
