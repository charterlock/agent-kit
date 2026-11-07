---
name: enterprise-persistence
description: Logique métier et persistance sans couplage à l'ORM — Transaction Script, Domain Model, Data Mapper, Unit of Work. Quand on choisit un style de domaine ou que la persistance fuit dans le domaine.
---

# Persistance d'entreprise — choisir le style, tenir les mécanismes

Référence complète : `docs/agent-kit/poeaa/` (ch. 1-3, 5, 9-12, 16 ; pages du **PDF**, voir `00-index.md`). **Détail à la demande** : `docs/agent-kit/poeaa/09-quick-reference.md` (§ 3 coût des styles, § 4 mécanismes, § 5 concurrence, § 6 identité, associations, objets possédés, héritage, § 7 signaux, § 8 checklist, § 10 refus complets).

**Périmètre** : le choix du **style de logique métier** (Transaction Script, Domain Model, Table Module, Service Layer), les **mécanismes** (Data Mapper, Unit of Work, Identity Map, Lazy Load), le **mapping structurel** et la **concurrence hors ligne**. Hors périmètre : invariants et agrégat (`ddd-tactical`, `ddd-implementing`), REPOSITORY (`ddd-tactical`), direction des dépendances (`clean-architecture`), qualité du code (`clean-code`). Les patterns sont **conceptuels** : aucune règle ne nomme un langage ni un ORM. Un mécanisme sans son coût est une recette ; ce skill n'en donne pas.

## 1. Règles dures

1. **Le style se choisit sur la complexité de la logique métier**, pas sur la mode ni la bibliothèque (p. 43).
2. **Aucune règle ne nomme un framework** : « unité de travail », pas « session Hibernate ».
3. **Un gateway n'est pas un Repository, un Data Mapper non plus.** Le Repository est une abstraction de collection orientée agrégat.
4. **La frontière transactionnelle est un agrégat**, décidée par le service applicatif. L'unité de travail l'exécute, elle ne la définit pas.
5. **Une seule instance par enregistrement dans une unité de travail** (p. 196).
6. **Le chargement paresseux est une décision** ; sans stratégie de chargement, le N+1 est certain (p. 202).
7. **La concurrence hors ligne se règle par détection ou prévention**, jamais par un verrou par entité : il contredit la frontière d'agrégat (p. 421).
8. **Tout mécanisme vient avec son prix.** Pas de prix nommé, pas de recommandation.
9. **Une clé est non signifiante et immuable** (p. 215) ; la clé métier devient un attribut. Génération : séquence ou réservation par blocs ; l'auto-incrément empêche d'insérer des objets liés dans la même transaction (p. 217).
10. **L'héritage se mappe par un choix de schéma** (Single, Class, Concrete Table), mesuré en jointures, clés et refactorings (p. 272, 280, 289). Mixer est permis.

## 2. Arbre de décision — quel style ?

```
Des règles qui varient, se ramifient ou se répètent ?
├─ non (CRUD, procédures stables)
│   ├─ Record Sets fournis par l'environnement → Table Module + Table Data Gateway
│   └─ sinon → Transaction Script + gateway
└─ oui (invariants, calculs qui changent)
    ├─ schéma proche du modèle, domaine simple → Domain Model simple + Active Record
    └─ domaine riche, schéma qui varie → Domain Model riche + Data Mapper (+ REPOSITORY)
Plusieurs types de clients, ou plusieurs ressources par cas d'usage → Service Layer.
Un client, une ressource → ne pas l'ajouter.
```

Le point de bascule n'est pas un chiffre : duplication entre transactions, cascade de `if` sur un type, règles volatiles (p. 43-44, 123). **Service Layer** : le calcul et les invariants vont dans le modèle ; notifier, publier, orchestrer, transactionner vont dans le service (p. 144). Prix des styles : `09-quick-reference.md` § 3.

## 3. Les mécanismes et leur prix

- **Unit of Work** : qui suit les changements et commit ? Sans elle, écritures partielles et `save()` oubliés. Prix : portée, enregistrement, ordre des écritures. Une par transaction métier, jamais partagée entre threads (p. 191).
- **Identity Map** : deux lectures, une instance. Sans elle, modifications qui s'écrasent. Prix : cache à invalider, portée = transaction (p. 197).
- **Lazy Load** : quand arrive la donnée ? Prix : proxies, identité, ripple loading (p. 200-210).
- **Data Mapper** : isole le domaine du schéma. Prix : couche complexe, à acheter plutôt qu'à construire.

## 4. Concurrence hors ligne

```
La transaction métier tient-elle dans une requête ? oui → transaction système.
non → concurrence faible, non-scalabilité acceptable → transaction longue assumée
    → sinon : conflit rare → Optimistic Offline Lock (version au commit, p. 82)
              conflit fréquent ou coûteux → Pessimistic Offline Lock (verrou immédiat)
              plusieurs objets forment un tout → Coarse-Grained Lock sur la racine (p. 420-421)
```

Le verrou doit être **implicite** (framework, layer supertype) : un oubli le rend inutile (p. 429-430).

## 5. Mapping structurel

```
Retrouvé seul (identité) ? oui : association simple → Foreign Key Mapping (clé côté enfant) ;
  plusieurs-à-plusieurs → Association Table Mapping ; hiérarchie → Single / Class / Concrete Table.
non (vit dans un propriétaire) : valeur interrogeable en SQL → Embedded Value ;
  possédé, référence externe nulle → Dependent Mapping (incompatible avec Unit of Work) ;
  graphe isolé, jamais interrogé en SQL → Serialized LOB.
```

## 6. Format de réponse

1. **Style** et le signal qui le justifie. 2. **Persistance** : gateway, Active Record ou Data Mapper. 3. **Mécanismes** nécessaires, chacun avec son prix. 4. **Frontière transactionnelle** : quel agrégat, qui commit. 5. **Mapping** : identité, côté de la clé étrangère, objets possédés, héritage, avec leur coût. 6. **Concurrence** : lequel, sur quoi. 7. **Le test qui prouve le choix** : deux lectures, deux sessions, un commit.

## 7. Refus

- « Verrouille toutes les entités » : contention et contradiction avec l'agrégat (p. 412, 421).
- « Utilise le numéro client comme clé » : clé signifiante, donc mutable (p. 215).
- « C'est un Repository » (d'un gateway) : un gateway traduit des données.
- « Ajoute un `save()` après chaque modification » : c'est l'absence d'unité de travail.
- « Quel ORM choisir ? » : hors périmètre, le choix d'outil appartient au projet.
- « On verra la concurrence en production » : elle est difficile à tester (p. 78).

Liste complète : `09-quick-reference.md` § 10.
