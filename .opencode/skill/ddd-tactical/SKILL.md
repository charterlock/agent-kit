---
name: ddd-tactical
description: Patterns tactiques d'Eric Evans — ENTITY, VALUE OBJECT, SERVICE, MODULES, AGGREGATE (frontière et invariants), FACTORY, REPOSITORY, SPECIFICATION, et architecture en couches. Use when deciding what an object is, which invariants an aggregate carries, how to create or retrieve domain objects, or when reviewing domain code for broken invariants and leaked persistence. Pour la découpe et la persistance dans du code réel, ddd-implementing ; pour le modèle profond, ddd-deep-modeling.
---

# DDD tactic — les building blocks

Référence complète : `docs/agent-kit/ddd/02-building-blocks.md` et `docs/agent-kit/ddd/03-deep-modeling.md` (§ SPECIFICATION).

**Périmètre** : ce skill possède les **définitions et invariants** des patterns d'Evans. La découpe dans le code réel et l'identité sont dans `ddd-implementing` ; les mécanismes de persistance (Data Mapper, Unit of Work, Identity Map, Lazy Load) et la concurrence hors ligne sont dans `enterprise-persistence`. La SPECIFICATION détaillée est dans `ddd-deep-modeling` (ici, seulement le renvoi). Les relations entre contextes sont dans `ddd-strategic`. Les couches sont décrites au niveau DDD ; la direction des dépendances est dans `clean-architecture`.

**Règle de lecture** : ces patterns règlent des problèmes **mécaniques et coûteux**. Un agrégat mal découpé produit des incohérences silencieuses ; un VALUE OBJECT muté produit des bugs irreproductibles. Ce sont les deux erreurs les plus chères du livre.

## 1. Choisir la nature d'un objet

| Question | Réponse | Piège |
|---|---|---|
| Faut-il suivre cet objet dans le temps, même si tous ses attributs changent ? | **ENTITY** | L'identité n'est pas intrinsèque : c'est une signification superposée parce qu'utile (p. 67) |
| Deux instances interchangeables sont-elles équivalentes ? | **VALUE OBJECT** | Peut être complexe et référencer des ENTITIES (un itinéraire référence des villes) (p. 71) |
| L'opération ne va naturellement ni à l'un ni à l'autre, et elle est sans état ? | **SERVICE** | Trois critères cumulatifs exigés (p. 76) |
| Ce concept ne sert qu'à regrouper du code ? | **MODULE**, pas un objet du domaine | Un module nommé par une technologie est une erreur de modèle (p. 80) |
| La création est complexe, conditionnelle, ou cache une hiérarchie ? | **FACTORY** | Un constructeur public suit **les mêmes règles** qu'une factory (p. 102) |
| Il faut retrouver un objet sans traverser tout le graphe ? | **REPOSITORY**, sur racine uniquement | Un repository par entité est une erreur (p. 108) |

**Le test décisif pour ENTITY vs VALUE OBJECT** : « Address est-il un VALUE OBJECT ? **Qui demande ?** » (p. 72). Une adresse est une valeur pour un site de vente par correspondance, une ENTITY pour un opérateur postal.

### VALUE OBJECT — contraintes non négociables

- **Immuable** après création. Pas de setter, pas de `update()`, pas de méthode qui modifie `this`.
- Ses attributs forment **un tout conceptuel** : rue + ville + code postal ensemble, pas trois champs de `Person`.
- Une opération qui « modifie » renvoie **une nouvelle instance** : `withAmount(x)`, `mixedWith(other)`, `plus(pie)`.
- Le partage n'est sûr que si l'objet est strictement immuable (p. 72-73).

**Signal de revue** : un VALUE OBJECT partagé avec une méthode qui mute son état. Bug non reproductible, invisible en test unitaire.

### SERVICE — trois critères cumulatifs (p. 76)

1. L'opération concerne un concept du domaine qui n'appartient naturellement ni à une ENTITY ni à un VALUE OBJECT.
2. L'interface est définie en termes d'éléments du modèle.
3. L'opération est **sans état** : aucun état privé n'affecte son comportement.

**Dérives à refuser** :
- les objets « doers » (`-Manager`, `-Helper`, `-Processor`) ;
- le service qui dépouille les ENTITIES de leur comportement ;
- le glissement procédural : on abandonne l'idée de mettre le comportement dans un objet.

**Bénéfice de granularité** : des services de **grain moyen** évitent que la coordination remonte dans la couche application, « permettant à la connaissance du domaine de s'infiltrer dans le code applicatif » (p. 77).

## 2. AGGREGATE — la partie la plus opérationnelle du livre

### Définition

> « Un amas d'objets associés traités comme une unité pour les changements de données. Chaque AGGREGATE a une racine et une frontière. La racine est une ENTITY unique ; c'est le seul membre auquel l'extérieur peut se référer. » (p. 90)

### Les sept règles (p. 92)

1. La racine porte l'identité globale et **répond des invariants**.
2. Les entités internes ont une identité **locale** ; ne pas leur générer d'identifiant global.
3. Rien d'extérieur ne peut détenir de référence vers l'intérieur, sauf la racine. La racine peut prêter une référence interne **de façon transitoire**, ou remettre une **copie** d'une valeur.
4. Corollaire : **seules les racines sont accessibles par requête**.
5. Les objets internes **peuvent** référencer d'autres racines : la frontière bloque la sortie, pas l'entrée.
6. Une suppression emporte tout le contenu de la frontière.
7. **Tout changement interne validé doit laisser tous les invariants de l'agrégat satisfaits.**

### La règle qui tranche tout débat

> « Les invariants appliqués à l'intérieur d'un AGGREGATE seront appliqués à l'achèvement de chaque transaction. » (p. 91)

**Conséquence** : une règle qui traverse deux agrégats **n'est pas** censée être toujours à jour. Traitement par événements, par lots, ou avec un délai spécifié. Consistance éventuelle entre agrégats = légitime ; à l'intérieur = jamais.

### Procédure de découpe — renvoi

La procédure pas à pas — lister les invariants immédiats, grouper, mesurer la contention, desserrer, sortir, écrire les assertions — est dans `ddd-implementing` § 2, avec le chiffrage des objets chargés. Ici, retenir le critère : la frontière est celle de **l'invariant et de la contention**, pas de la composition physique.

### L'étude de cas du bon de commande (p. 93-97) — à connaître par cœur

Situation : `Purchase Order` avec une limite d'approbation, des lignes, et des `Part` partagées.

| Tentative | Résultat |
|---|---|
| Verrou par ligne | George édite la ligne 1 (500), Amanda la ligne 2 (600) ; chacun valide contre sa vision du total ; le P.O. vaut 1 100 pour une limite de 1 000. **Invariant cassé, personne ne le sait.** |
| Verrouiller tout le P.O. | Correct, mais bloque le travail parallèle |
| Verrouiller aussi les `Part` | Propage la contention en cascade |
| **La ligne porte son propre prix** | Le changement de prix d'une `Part` ne modifie plus les lignes ; une file des lignes à prix périmé est présentée, à mettre à jour ou à exempter |

**Leçon** : la frontière est une frontière **d'invariant et de contention**, pas de composition. On a desserré ligne → part et serré P.O. → lignes.

### Signaux de revue

| Odeur | Ce qui est probablement cassé |
|---|---|
| Un repository renvoie une entité interne | Règle 4 violée |
| Deux agrégats modifiés dans la même transaction avec un invariant commun | Frontière trop étroite, ou invariant mal identifié |
| Un `save()` par ligne dans une boucle | Frontière trop large, ou transaction mal placée |
| Un identifiant public sur une entité interne | Règle 2 violée |
| Un invariant vérifié « plus tard, par un batch » à l'intérieur d'un agrégat | Règle 7 violée |
| Une entité interne exposée dans une API | Règle 3 violée |
| Un `@Transactional` sur un service applicatif qui touche trois racines | À documenter : soit cohérence éventuelle, soit frontière à revoir |

## 3. FACTORY et REPOSITORY

### FACTORY (p. 98-105)

Deux exigences : chaque méthode de création est **atomique** et applique **tous** les invariants ; la factory est abstraite vers le **type** désiré, pas vers les classes concrètes.

- Sur la **racine** pour ajouter un élément à un agrégat existant.
- Sur un objet étroitement impliqué dans l'engendrement.
- Autonome quand il n'y a pas d'hôte naturel.
- « Une FACTORY ne doit être attachée qu'à un objet qui a une relation naturelle étroite avec le produit » (p. 101).

**Reconstitution ≠ création** (p. 103-104) : pas de nouvel identifiant, et prévoir une stratégie de réparation si les données stockées violent un invariant. La reconstitution peut être plus difficile que la création.

### REPOSITORY (p. 106-113)

> « Ne fournir des repositories que pour les racines d'agrégat qui ont réellement besoin d'un accès direct. » (p. 109)

**Un repository n'est pas** :
- un accès libre au SQL ou une passerelle de requêtes arbitraires ;
- un accès aux objets internes ;
- un gestionnaire de transactions — « le client a vraisemblablement le contexte pour initier et valider correctement les unités de travail » (p. 111) ;
- une factory déguisée : pas de `findOrCreate` ;
- un repository par entité.

**VALUE OBJECTS** : en général pas d'accès global. Si l'on veut requêter une valeur existante, « il vaut la peine de considérer qu'il s'agit en réalité d'une ENTITY dont vous n'avez pas reconnu l'identité » (p. 108).

**Performance** : le client ignore l'implémentation, le développeur non. Contre-exemple documenté : une requête « tous les objets » instanciait l'usine entière en mémoire, crash en production, invisible en test (p. 110).

## 4. SPECIFICATION — renvoi

Une SPECIFICATION énonce une contrainte sur l'état d'un **autre** objet ; elle **constate**, elle ne garantit pas. Le détail — trois usages (validation, sélection, construction), distinction avec l'invariant, coût d'une implémentation trop fine — est dans `ddd-deep-modeling` § 5.

Ici, retenir seulement la frontière avec l'AGGREGATE : un invariant est garanti **au commit** par la racine ; une SPECIFICATION est évaluée à la demande, sur un objet qu'elle ne possède pas. Ne jamais présenter l'une comme l'autre.

## 5. Couches

| Couche | Responsabilité | Interdit |
|---|---|---|
| Interface | Montrer, interpréter les commandes | Règle métier |
| Application | Diriger les tâches, transaction, orchestration | **État métier**, règles métier |
| Domaine | Concepts, règles, invariants | HTTP, SQL, framework, JSON |
| Infrastructure | Technique générique | Connaissance du domaine |

Un élément ne dépend que de sa couche ou des couches **en dessous**. La communication vers le haut passe par un mécanisme indirect. Cette table décrit les **responsabilités** DDD ; la règle de dépendance qui les relie — et le sens dans lequel les flèches pointent — est dans `clean-architecture` § 1.

**Tests de violation** : une entité qui connaît HTTP ; un repository qui construit du JSON ; un `if` métier dans un composant ; un test de règle qui exige une base de données.

## Checklist de revue tactique

- [ ] Chaque invariant est-il identifiable, nommé, et vrai au commit ?
- [ ] La frontière d'agrégat correspond-elle à la contention réelle, ou à la composition physique ?
- [ ] Aucune référence sortante ne pointe vers l'intérieur d'un autre agrégat ?
- [ ] Les VALUE OBJECTS sont-ils immuables et sans setter ?
- [ ] Aucun repository ne rend d'entité interne, ni de `findOrCreate` ?
- [ ] Les services sont-ils sans état, nommés dans le langage du domaine, et non des `-Manager` ?
- [ ] Les règles de sélection et de validation identiques sont-elles exprimées **une seule fois** ?
- [ ] La couche application est-elle mince — orchestration, pas décision ?
