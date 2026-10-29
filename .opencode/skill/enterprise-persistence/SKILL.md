---
name: enterprise-persistence
description: Choisir où vit la logique métier et comment la persister sans coupler le domaine à un ORM — styles de domaine (Transaction Script, Domain Model, Table Module), mécanismes de mapping (Data Mapper, Unit of Work, Identity Map, Lazy Load), mapping structurel (clés, associations, LOB, héritage) et concurrence hors ligne. Use when deciding whether a domain needs a rich model, when two reads must return one instance, when a transaction spans several requests, when mapping inheritance or many-to-many associations, or when persistence code leaks into the domain. Pour les invariants d'agrégat, ddd-implementing ; pour la direction des dépendances, clean-architecture.
---

# Persistance d'entreprise — choisir le style, tenir les mécanismes

Référence complète : `docs/agent-kit/poeaa/` (tranche : ch. 1-3, 5, 9-12, 16). Les pages citées sont celles du **PDF** de travail, pas de l'édition imprimée ; voir `docs/agent-kit/poeaa/00-index.md`.

**Périmètre** : ce skill possède **le choix du style de logique métier** (Transaction Script, Domain Model, Table Module, Service Layer), **les mécanismes de persistance** (Data Mapper, Unit of Work, Identity Map, Lazy Load), **le mapping structurel** (identité, associations, objets possédés, LOB, héritage) et **la concurrence hors ligne** (verrous optimiste et pessimiste). Il ne possède pas : les invariants et la frontière d'agrégat (`ddd-tactical`, `ddd-implementing`), le pattern REPOSITORY (`ddd-tactical`), la direction des dépendances (`clean-architecture`), la qualité du code (`clean-code`). En cas de désaccord, voir `docs/agent-kit/skills-map.md`.

**Postulat de lecture** : les patterns de Fowler sont **conceptuels**. Aucune règle de ce skill ne nomme un langage, un ORM ou une bibliothèque. Un mécanisme sans son coût explicite est une recette ; ce skill n'en donne pas.

## 1. Règles dures

1. **Le style se choisit sur la complexité de la logique métier**, pas sur la mode, l'équipe ou la bibliothèque. Fowler refuse de la mesurer : « greater than 7.42 » est une plaisanterie (p. 43).
2. **Aucune règle ne nomme un framework.** Le skill dit « unité de travail », pas « session Hibernate » ; « chargement paresseux », pas « lazy loading de Prisma ». Les équivalents concrets appartiennent au projet.
3. **Un gateway n'est pas un Repository, un Data Mapper n'est pas un Repository.** Le premier traduit des données ; le second est une abstraction de collection orientée agrégat (`ddd-tactical`).
4. **La frontière transactionnelle est un agrégat**, décidée par le service applicatif (`ddd-implementing`). L'unité de travail l'exécute, elle ne la définit pas.
5. **Une seule instance par enregistrement dans une unité de travail.** Deux objets pour la même ligne produisent des écritures incohérentes (p. 196).
6. **Le chargement paresseux est une décision**, pas un défaut. Sans stratégie de chargement, le N+1 est certain (p. 202).
7. **La concurrence hors ligne se règle par détection ou prévention**, jamais par un verrou global. Un verrou par entité contredit la frontière d'agrégat (p. 421).
8. **Tout mécanisme vient avec son prix.** Pas de prix nommé, pas de recommandation.
9. **Une clé est non signifiante et immuable.** Une clé qui porte du sens finit par être fausse (p. 215).
10. **L'héritage se mappe par un choix de schéma**, pas par une propriété du langage : le choix se mesure en jointures, clés et refactorings (p. 272, 280, 289).

## 2. Arbre de décision — quel style ?

```
La logique métier a-t-elle des règles qui varient, se ramifient ou se répètent ?
├─ non — CRUD, peu de règles, procédures stables
│   ├─ l'environnement fournit des Record Sets et des outils tabulaires
│   │     → Table Module + Table Data Gateway
│   └─ sinon
│         → Transaction Script + un gateway (Row ou Table)
└─ oui — invariants, calculs, algorithmes qui changent
    ├─ le schéma est proche du modèle et le domaine reste simple
    │     → Domain Model simple + Active Record
    └─ le domaine est riche, le schéma doit pouvoir varier
          → Domain Model riche + Data Mapper (+ REPOSITORY, ddd-tactical)

Dans tous les cas :
  plusieurs types de clients, ou réponses qui touchent plusieurs ressources
      → ajouter une Service Layer (frontière applicative)
  un seul client, une seule ressource par cas d'usage
      → ne pas l'ajouter
```

**Le point de bascule n'est pas un chiffre** : duplication entre transactions, cascade de `if` sur un type, règles volatiles, ou équipe à l'aise avec les modèles objets (p. 43-44, 123).

## 3. Choisir le style — ce que chaque option coûte

| Style | Choisir si | Prix | Signal de sortie |
|---|---|---|---|
| **Transaction Script** | peu de logique, une procédure par action | duplication entre transactions, cascade de conditions | les règles se ressemblent et divergent |
| **Domain Model simple** | schéma proche du modèle, logique modérée | mapping limité, mais couplage au schéma | le un-à-un classe/table casse |
| **Domain Model riche** | règles complexes, plusieurs algorithmes | apprentissage, mapping complet | l'inverse (revenir au script) est rarement rentable |
| **Table Module** | `Record Set` au centre de l'écosystème | pas d'identité d'objet, polymorphisme faible | hors `Record Set`, le pattern n'apporte rien |
| **Service Layer** | plusieurs clients, plusieurs ressources par cas d'usage | une couche de plus | un seul client, une seule ressource : inutile |

**Service Layer — la règle de partage** : la logique de domaine (calculs, invariants) va dans le modèle ; la logique applicative (notifier, publier, orchestrer, transactionner) va dans le service (p. 144). Un service applicatif qui contient une règle métier vide le domaine.

## 4. Les mécanismes et leur prix

| Mécanisme | Question | Sans lui | Prix |
|---|---|---|---|
| **Unit of Work** | qui suit les changements et commit ? | écritures partielles, `save()` oubliés, ordre cassé | portée à gérer, enregistrement des objets, ordre des écritures |
| **Identity Map** | deux lectures, un ou deux objets ? | deux instances, modifications qui s'écrasent | cache à invalider, clé à choisir, portée = transaction |
| **Lazy Load** | quand la donnée arrive-t-elle ? | graphe entier chargé, ou N+1 | proxies, identité, ripple loading, dépendance à la base |
| **Data Mapper** | qui isole le domaine du schéma ? | domaine couplé au schéma, tests lents | couche complexe, à acheter plutôt qu'à construire |

**Unit of Work** : une par transaction métier, jamais partagée entre threads (p. 191). Enregistrement par l'objet plutôt que par l'appelant : un oubli silencieux coûte plus cher que la mécanique (p. 188). Le commit ordonne les écritures et peut fixer un ordre de tables constant pour réduire les deadlocks (p. 191).

**Identity Map** : clé = clé primaire stable, une carte par type (p. 197). Portée = transaction ; au-delà, c'est un cache avec ses problèmes de fraîcheur. Elle peut être placée **dans** l'unité de travail (p. 193).

**Lazy Load** : quatre formes — lazy initialization, virtual proxy, value holder, ghost (p. 200-210). Le proxy doit rester compatible avec l'Identity Map, sinon deux proxies recréent le problème d'identité (p. 201). Ne pas charger paresseusement un champ de la même ligne : il arrive avec le reste (p. 202).

## 5. Concurrence hors ligne

```
La transaction métier tient-elle dans une requête ?
├─ oui → transaction système, rien de plus
└─ non
    ├─ la concurrence est faible et la non-scalabilité est acceptable
    │     → transaction longue, assumée
    └─ sinon
        ├─ conflit rare → Optimistic Offline Lock (version au commit)
        └─ conflit fréquent ou coûteux → Pessimistic Offline Lock (verrou immédiat)
              └─ plusieurs objets forment un tout → Coarse-Grained Lock (racine d'agrégat)
```

- **Optimiste** = détection au commit ; **pessimiste** = prévention (p. 82).
- Le verrou optimiste détecte aussi les **incohérences de lecture** si les objets lus dont dépend la décision sont versionnés (p. 402).
- Le verrou pessimiste **lève immédiatement** quand il est indisponible : attendre vingt minutes n'a pas de sens (p. 412).
- Le verrou **gros grain** suit la frontière d'agrégat ; verrouiller chaque entité la contredit (p. 420-421).
- Le verrou doit être **implicite** (framework, layer supertype) : un oubli rend le schéma inutile (p. 429-430).

## 6. Mapping structurel — identité, liens, objets possédés, héritage

```
L'objet a-t-il besoin d'être retrouvé seul (identité) ?
├─ oui
│   ├─ association simple            → Foreign Key Mapping (clé côté enfant)
│   ├─ plusieurs-à-plusieurs         → Association Table Mapping (table de lien)
│   └─ hiérarchie d'héritage         → Single / Class / Concrete Table Inheritance
└─ non — il vit dans un propriétaire
    ├─ valeur simple, interrogeable en SQL   → Embedded Value
    ├─ objet possédé, référence externe nulle → Dependent Mapping
    └─ graphe isolé, jamais interrogé en SQL  → Serialized LOB
```

### Identité

| Décision | Règle | Page |
|---|---|---|
| clé signifiante ou non | non signifiante : l'erreur humaine casse l'unicité et l'immuabilité | 215 |
| clé simple ou composée | simple par défaut ; composée seulement si le modèle l'impose | 215 |
| type | entier long ; éviter les dates | 216 |
| portée d'unicité | base entière, ou **toute la hiérarchie** en cas d'héritage | 216 |
| génération | séquence ou réservation par blocs ; l'auto-incrément empêche d'insérer des objets liés dans la même transaction | 217 |

La table de clés se lit dans une **transaction séparée** : le verrou dure le temps de la réservation, pas toute la transaction métier (p. 217).

### Associations

- Une collection inverse la direction : la clé étrangère est **côté enfant** (p. 234).
- Mettre à jour une collection : supprimer/réinsérer (seulement si les enfants sont possédés), pointeur retour, ou différenciation (p. 234-235).
- Plusieurs-à-plusieurs : table de lien sans identité, clé primaire composée (p. 245). Charger 100 parents coûte 101 requêtes sans jointure (p. 252).
- Un lien immuable simplifie tout : ajouter = insérer, retirer = supprimer (p. 236).
- Cycle de chargement : `Lazy Load` ciblé, ou objet vide inscrit immédiatement dans l'`Identity Map` (p. 236).

### Objets possédés

| Pattern | Condition | Piège |
|---|---|---|
| `Dependent Mapping` | un seul propriétaire, aucune référence externe | incompatible avec un `Unit of Work` : les dépendants échappent à son contrôle (p. 259) |
| `Embedded Value` | objet-valeur, ou dépendant simple | un dépendant multiple donne des colonnes numérotées illisibles (p. 264) |
| `Serialized LOB` | graphe isolé, jamais interrogé en SQL | version des classes, données dupliquées, XML édité à la main (p. 267, 270) |

Une modification d'un dépendant doit **marquer le propriétaire comme modifié** (p. 259). Rendre le dépendant immuable simplifie le mapping.

### Héritage

| Forme | Forces | Faiblesses |
|---|---|---|
| `Single Table` | aucune jointure, refactoring gratuit | colonnes vides, table large, un seul espace de noms (p. 272) |
| `Class Table` | schéma propre, lien direct | jointure ou requêtes multiples, refactoring coûteux (p. 280) |
| `Concrete Table` | tables autonomes, aucune jointure | clés uniques sur la hiérarchie, pas d'intégrité vers l'abstrait, `find` sur toutes les tables (p. 287-289) |

**Ne pas choisir une seule forme pour toute la hiérarchie** : mixer est explicitement permis (p. 272, 280, 289).

`Inheritance Mappers` organise le code, quel que soit le schéma : un mapper par classe, hooks `load`/`save` en chaîne, et un mapper de façade pour les `find` au niveau abstrait (p. 296-297). Dupliquer le mapping de la superclasse est « a heinous crime » (p. 297).

## 7. Signaux d'alerte

| Signal observé | Diagnostic | Action |
|---|---|---|
| Des `save()` dispersés dans le code applicatif | pas d'unité de travail | centraliser le commit, une portée par transaction |
| Deux objets modifiés pour la même ligne | pas d'Identity Map | carte par type, clé primaire, portée transaction |
| Des requêtes SQL dans une boucle | pas de stratégie de chargement | eager/batch explicite, ou Lazy Load avec mesure |
| Un modèle qui importe l'ORM | Data Mapper manquant, ou Active Record sur un domaine riche | sortir la persistance derrière une interface |
| Une Service Layer qui calcule des règles | modèle anémique | déplacer la logique dans le domaine |
| Un verrou posé par entité sur un agrégat | frontière contredite | Coarse-Grained Lock sur la racine |
| « Optimiste partout » alors que les conflits sont fréquents | mauvais choix de verrou | Pessimistic Offline Lock, ou revoir la durée de la transaction |
| Un `Transaction Script` de 800 lignes avec des `if` par type | domaine riche déguisé | refactorer vers un Domain Model (p. 44) |
| Une clé métier (numéro de sécurité sociale, code client) | clé signifiante : non unique et mutable tôt ou tard | clé technique, la clé métier devient un attribut (p. 215) |
| Un auto-incrément sur une table d'objets liés insérés dans la même transaction | la clé n'est pas connue avant le commit | séquence ou réservation par blocs (p. 217) |
| Une collection mise à jour par suppression/réinsertion sans propriétaire unique | `Dependent Mapping` appliqué hors de ses conditions | `Foreign Key Mapping` avec différenciation (p. 234, 259) |
| Une table par classe concrète, clés non uniques sur la hiérarchie | collision d'identité entre sous-classes | clé globale, ou clé composée avec l'identifiant de table (p. 287) |
| Un `find` sur la classe mère qui interroge toutes les tables | `Concrete Table Inheritance` sans mesure | accepter le coût, ou passer en `Single Table`/`Class Table` (p. 288) |
| Un LOB référencé depuis l'extérieur | structure non isolée | `Foreign Key Mapping`, ou schéma de références explicite (p. 267) |

## 8. Checklist de revue

- [ ] Le style est nommé et justifié par la complexité de la logique, pas par l'outillage.
- [ ] Aucune règle du code de persistance ne dépend d'un framework nommé.
- [ ] La frontière transactionnelle est nommée : un agrégat par transaction, ou dérogation explicite.
- [ ] Une unité de travail par transaction métier ; aucune portée globale mutable.
- [ ] Une seule instance par enregistrement dans la transaction.
- [ ] La stratégie de chargement est explicite (eager, batch, paresseux) et mesurée.
- [ ] Le repository, s'il existe, est une abstraction de collection — pas un gateway renommé.
- [ ] Le verrou hors ligne est choisi (optimiste/pessimiste) et sa portée suit l'agrégat.
- [ ] La clé est technique, non signifiante, et unique à l'échelle requise (table, base ou hiérarchie).
- [ ] La génération de clé permet d'insérer des objets liés dans la même transaction.
- [ ] Le côté qui porte la clé étrangère est celui de l'enfant, pas du parent.
- [ ] Chaque objet possédé remplit ses conditions : un propriétaire, aucune référence externe.
- [ ] Un `Dependent Mapping` n'est pas combiné avec un `Unit of Work`.
- [ ] La forme d'héritage est nommée, justifiée, et peut varier dans la hiérarchie.
- [ ] Chaque mécanisme a son coût écrit : ordre des écritures, cache, requêtes, contention.

## 9. Format de réponse attendu

1. **Style proposé** — Transaction Script, Domain Model (simple/riche) ou Table Module, avec le signal qui le justifie.
2. **Ce que ça implique pour la persistance** — gateway, Active Record ou Data Mapper, et pourquoi.
3. **Mécanismes nécessaires** — unité de travail, identité, chargement ; chacun avec son prix.
4. **Frontière transactionnelle** — quel agrégat, qui commit, quelle dérogation éventuelle.
5. **Schéma de mapping** — identité, côté de la clé étrangère, objets possédés, forme d'héritage ; chacun avec son coût en jointures et en requêtes.
6. **Concurrence** — transaction courte, longue assumée, ou verrou (lequel, sur quoi).
7. **Le test qui prouve le choix** — un scénario concret (deux lectures, deux sessions, un commit), pas une intention.

## 10. Refus explicites

| Demande | Réponse |
|---|---|
| « Quel ORM choisir ? » | Hors périmètre : ce skill décide du mécanisme, pas de la bibliothèque. Le choix d'outil appartient au projet. |
| « Mets un Unit of Work partout, c'est plus propre » | Refuser : sans transaction multi-objets, c'est une couche de plus sans bénéfice. |
| « Verrouille toutes les entités » | Refuser : contention massive, et contradiction avec la frontière d'agrégat (p. 412, 421). |
| « C'est un Repository » (à propos d'un gateway) | Refuser : un gateway traduit des données ; un Repository est une abstraction de collection orientée agrégat. |
| « Ajoute un `save()` après chaque modification » | Refuser : c'est l'absence d'unité de travail, pas une solution. |
| « Charge tout en eager pour éviter le N+1 » | Vérifier le coût : le remède peut être pire que le mal (p. 202). |
| « Utilise Active Record, c'est plus simple » | Acceptable si le domaine est simple et le schéma isomorphe ; refuser si le domaine est riche (p. 50, 174). |
| « On verra la concurrence en production » | Refuser : la concurrence est difficile à tester (p. 78) ; l'absence de choix est un choix implicite. |
| « Utilise le numéro client comme clé primaire » | Refuser : clé signifiante, donc mutable ; garder une clé technique (p. 215). |
| « Une table par classe, c'est plus propre » | Vérifier : jointure au chargement, refactoring coûteux ; `Single Table` peut suffire (p. 272, 280). |
| « Sérialise tout le graphe dans une colonne » | Vérifier : le graphe est-il interrogé en SQL, ou référencé depuis l'extérieur ? (p. 267) |
| « Mets les enfants en `Dependent Mapping` » | Vérifier les deux conditions : un propriétaire, aucune référence externe ; sinon `Foreign Key Mapping` (p. 259). |
