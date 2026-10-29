# Partie II — Building blocks of a model-driven design (p. 49-114)

Objectif de la partie : « le point principal […] porte sur le type de décisions qui maintiennent le modèle et l'implémentation alignés » (p. 49). Les erreurs ici sont mécaniques et coûteuses : un agrégat mal découpé produit des incohérences silencieuses, un value object muté produit des bugs impossibles à reproduire.

---

## 1. LAYERED ARCHITECTURE (p. 52)

**Problème** : « l'interface, la base de données et les autres codes de support sont souvent écrits directement dans les objets métier » (p. 52). Le code du domaine devient invisible, un changement d'écran change une règle, les tests deviennent impraticables.

**Règle** : un élément d'une couche ne dépend que de sa couche ou des couches **en dessous** ; la communication vers le haut passe par un mécanisme indirect (callbacks, observateurs).

| Couche | Responsabilité |
|---|---|
| Interface | Montrer l'information, interpréter les commandes |
| Application | Diriger les tâches ; **mince** : pas de règles métier, pas d'état métier |
| Domaine | Concepts, règles, invariants ; cœur du logiciel |
| Infrastructure | Technique générique : persistance, messagerie, email (aucune connaissance du domaine) |

**Therefore (p. 53-54)** : isoler le code du modèle dans une seule couche, ne dépendant que des couches inférieures, et concentrer là tout le code lié au domaine.

**Signaux de violation** : une entité qui connaît HTTP, un repository qui construit du JSON, une règle `if` dans un composant, des tests qui ont besoin d'une base pour vérifier une règle.

**SMART UI ANTI-PATTERN (p. 57)** — assumé comme une branche **mutuellement exclusive** : logique métier dans l'interface, base relationnelle partagée, outils 4GL. Acceptable si le projet est simple, dominé par la saisie/affichage, avec peu de règles et une équipe non formée à l'objet. « Si cette route est prise, l'essentiel de ce livre n'est pas applicable » (p. 57). Trajectoire : « la complexité vous enterre vite » (p. 58).

---

## 2. Associations (p. 61)

« Une association bidirectionnelle est difficile à implémenter et implique que les deux objets ne peuvent être compris qu'ensemble » (p. 61).

**Trois leviers, dans l'ordre** :
1. imposer une **direction de traversée** ;
2. ajouter un **qualifieur** (réduit la multiplicité, inscrit une règle dans le modèle) ;
3. **éliminer** les associations non essentielles.

Une association contrainte devient plus communicative : elle dit quelque chose du domaine. Exemple pays → présidents : on ne remonte jamais du président vers le pays ; l'association unidirectionnelle garde `Person` indépendante du concept accessoire « President ».

**Règle sur les VALUE OBJECTS** : « les associations bidirectionnelles entre deux VALUE OBJECTS n'ont tout simplement aucun sens » (p. 74). Si l'on en ressent le besoin, c'est souvent que l'objet a une identité non reconnue.

---

## 3. ENTITY (p. 65)

**Définition** : objet défini par un **fil d'identité** qui traverse le temps, et non par ses attributs. Deux objets aux attributs identiques restent distincts ; une identité erronée corrompt les données.

**Therefore (p. 67)** :
> Faire de l'identité la définition première de la classe. Garder la définition simple, centrée sur le cycle de vie et l'identité. Définir un moyen de distinguer chaque objet indépendamment de sa forme ou de son histoire. Définir une opération garantissant un résultat unique par objet — identifiant externe ou symbole arbitraire — qui corresponde aux distinctions du modèle. **Le modèle doit définir ce que signifie « être la même chose ».**

**Distinctions à ne pas rater** :
- L'identité **n'est pas intrinsèque** : c'est une signification superposée parce qu'elle est utile. Un siège de stade est une ENTITY en placement numéroté, pas en « general admission » (p. 67).
- Deux dépôts du même montant le même jour sur le même compte sont deux ENTITIES ; les montants sont des VALUE OBJECTS (p. 66).
- L'identité survit au changement de classe (rapprochement bancaire : apparier des transactions dont les dates diffèrent).
- L'identité technique (référence mémoire) est « si fragile » qu'elle est perdue au rechargement et à la sérialisation (p. 68).

**Règles de conception** :
- Réduire l'ENTITY à ses caractéristiques intrinsèques ; sortir les autres dans des objets associés (p. 67).
- Clé naturelle si elle est réellement garantie unique ; sinon **symbole attribué**, déclaré **immuable**, préservé à l'aplatissement en base (p. 68-69).
- Un identifiant qui ne correspond à aucune distinction significative du domaine ne fait qu'embrouiller : c'est pourquoi l'attribution d'identité implique souvent une décision humaine (p. 69).

**ENTITIES imbriquées** : une entité interne n'a qu'une **identité locale**, unique dans son AGGREGATE (voir § 7).

---

## 4. VALUE OBJECT (p. 70)

**Définition** : objet qui décrit un aspect du domaine **sans identité conceptuelle**. On s'intéresse à ce qu'il est, pas à qui il est.

**Therefore (p. 71)** : modéliser en VALUE OBJECT ce dont seuls les attributs comptent ; lui donner la fonctionnalité associée à ces attributs ; le traiter comme **immuable** ; ne lui donner aucune identité.

**Points souvent manqués** :
- Un VALUE OBJECT peut être **complexe** (mélange de couleurs, adresse, plage de dates) et **référencer des ENTITIES** : un itinéraire San Francisco → Los Angeles est une valeur, bien que villes et autoroute soient des entités (p. 71).
- Ses attributs doivent former **un tout conceptuel** : rue, ville et code postal ensemble, pas trois champs de `Person` (p. 71).
- La classification dépend **de l'usage**, pas du réel : « Address est-il un VALUE OBJECT ? Qui demande ? » — VALUE pour un site de vente par correspondance, ENTITY pour une poste ou un fournisseur d'électricité (p. 72).
- **Immuabilité = sûreté** : partage sans copie possible, pas d'effets de bord, testabilité maximale. Si un VALUE doit être mutable, il **ne doit pas être partagé** (p. 73).
- Le partage n'est utile que sous trois conditions cumulatives : gain d'espace critique, communication peu coûteuse, objet strictement immuable (p. 72).
- Bénéfice de modélisation : quand tous les objets sont des ENTITIES, « on ajoute des identités artificielles trompeuses » et on paie un suivi inutile (p. 70).

**Erreur fréquente à corriger en revue** : un VALUE OBJECT avec un setter, ou une méthode `update()` qui modifie l'instance partagée.

---

## 5. SERVICE (p. 75)

**Définition** : « une opération offerte comme une interface qui se tient seule dans le modèle, sans encapsuler d'état » (p. 75). Un verbe, pas un nom.

**Trois critères cumulatifs pour créer un SERVICE** (p. 76) :
1. l'opération concerne un concept du domaine qui n'appartient naturellement ni à une ENTITY ni à un VALUE OBJECT ;
2. l'interface est définie en termes d'éléments du modèle ;
3. l'opération est **sans état** (aucun état privé n'affecte son comportement ; des effets de bord globaux restent possibles).

**Therefore (p. 76)** : ajouter l'opération comme interface autonome, la nommer dans le langage du domaine, la rendre sans état.

**Dérives nommées** :
- Les « doers » : objets sans autre sens que de faire une opération, souvent nommés `-Manager` (p. 75). Tolérables comme foyer, jamais comme modèle.
- Le glissement procédural : abandonner l'idée de mettre le comportement dans un objet.
- Le service qui dépouille les ENTITIES de leur comportement (p. 76).

**Bénéfice de granularité** : des services de **grain moyen** évitent que la coordination fine remonte dans la couche application, « permettant à la connaissance du domaine de s'infiltrer dans le code applicatif » (p. 77).

**Distinction des couches** : service d'infrastructure (email) / d'application (export tableur) / de domaine (virement : deux comptes, règles globales). « Un `transfer` sur `Account` est awkward, puisqu'elle implique deux comptes et des règles globales » (p. 77).

---

## 6. MODULES (p. 79)

**Problème** : la modularité est partout, mais rarement traitée comme partie du modèle. « Ce n'est pas seulement du code qui est divisé en modules, mais des concepts » (p. 79).

**Therefore (p. 80)** : choisir les MODULES sur la **cohésion conceptuelle** et sur l'histoire que raconte le système ; chercher un faible couplage au sens de « concepts raisonnables indépendamment » ; nommer les modules avec des termes qui entrent dans l'UBIQUITOUS LANGUAGE.

**Arbitrage explicite** : « quand il faut arbitrer, il vaut mieux choisir la clarté conceptuelle, même si cela signifie plus de références entre MODULES » (p. 80).

**Coût** : refactoriser des modules est plus perturbant que refactoriser des classes — d'où l'importance de ne pas figer des modules « techniques » trop tôt.

Métaphore utile : « Si votre modèle raconte une histoire, les MODULES en sont les chapitres » (p. 79).

---

## 7. AGGREGATE (p. 89) — la partie la plus opérationnelle du livre

### Problème

Supprimer une personne emporte son adresse : que faire si d'autres la partagent ? Et surtout, « le réseau de relations ne donne aucune limite claire à l'effet d'un changement » (p. 89). Avec des accès concurrents, verrouiller trop large rend le système inutilisable ; verrouiller trop fin casse les invariants sans que personne ne le sache.

### Définition (p. 90)

> Un amas d'objets associés traités comme une **unité** pour les changements de données. Chaque AGGREGATE a une **racine** et une **frontière**. La racine est une ENTITY unique ; c'est le seul membre auquel l'extérieur peut se référer. Les objets internes peuvent se référencer entre eux.

Les entités internes ont une **identité locale** : unique seulement dans l'agrégat.

### Exemple de la voiture (p. 90)

La voiture a une identité globale (VIN). Les pneus sont des entités (usure, position, kilométrage) mais personne ne les identifie hors de la voiture : ils sont internes. Les blocs moteur, en revanche, ont des numéros de série suivis indépendamment : ils peuvent être leur propre agrégat. **La frontière dépend de l'accès et du sens dans l'application, pas de la composition physique.**

### Les sept règles (p. 92)

1. La racine porte l'identité globale et **répond des invariants**.
2. Les entités internes ont une identité locale ; ne pas leur générer d'identifiant global.
3. Rien d'extérieur ne peut détenir de référence vers l'intérieur, sauf la racine. Celle-ci peut prêter une référence interne **de façon transitoire**, ou remettre une **copie** d'une valeur.
4. Corollaire : **seules les racines sont accessibles par requête** ; le reste s'atteint par traversée.
5. Les objets internes **peuvent** référencer d'autres racines (la frontière bloque la sortie, pas l'entrée).
6. Une suppression emporte tout le contenu de la frontière.
7. **Tout changement interne validé doit laisser tous les invariants de l'agrégat satisfaits.**

### Therefore (p. 93)

> Regrouper ENTITIES et VALUE OBJECTS en AGGREGATES, définir une frontière, choisir une ENTITY racine, contrôler tout accès à l'intérieur via la racine. Les objets extérieurs ne détiennent que des références à la racine ; des références transitoires aux membres internes sont permises pour la durée d'une opération.

### Consistance : la règle qui tranche

> « Les invariants appliqués à l'intérieur d'un AGGREGATE seront appliqués à l'achèvement de chaque transaction » (p. 91). Les règles qui traversent des agrégats ne sont **pas** censées être toujours à jour : traitement d'événements, lots, délai spécifié.

Autrement dit : **consistance éventuelle entre agrégats = légitime ; à l'intérieur = jamais.**

### Critères de découpe

- Serrer ce qui porte un invariant réel et peu contesté ; desserrer ce qui est fortement contesté ou change indépendamment (p. 90).
- N'inclure que ce qui n'a pas besoin d'accès global et dont l'identité dérive de la racine.
- Un objet qui a un sens propre hors de la racine, ou dont la création est un point de contention, est candidat à être sa propre racine.

### Étude de cas : le bon de commande (p. 93-97)

Modèle initial : `Purchase Order` avec la limite d'approbation, des lignes, et des `Part` partagées.

- **Verrou par ligne** : George édite la ligne 1 (500), Amanda la ligne 2 (600), chacun valide contre sa vision du total ; à l'enregistrement le P.O. vaut 1 100 pour une limite de 1 000. **L'invariant est cassé et personne ne le sait.**
- **Verrouiller tout le P.O.** corrige le cas mais bloque le travail parallèle.
- **Verrouiller aussi les `Part`** propage la contention en cascade.
- **Solution** : la ligne **porte son propre prix**. Le changement de prix d'une `Part` ne modifie plus les lignes ; le système présente une file des lignes à prix périmé, à mettre à jour ou à exempter. On desserre ligne → part et on serre P.O. → lignes.

Leçon : la frontière est une frontière **d'invariant et de contention**, pas de composition.

### Ce qui doit alerter un relecteur

| Odeur | Ce qui est probablement cassé |
|---|---|
| Un repository renvoie une entité interne | Règle 4 violée |
| Deux agrégats modifiés dans la même transaction avec un invariant commun | Frontière trop étroite, ou invariant mal identifié |
| Un `save()` par ligne dans une boucle | Frontière trop large ou transaction mal placée |
| Une entité interne avec un `id` public exposé dans l'API | Règle 2 violée |
| Un invariant vérifié « plus tard, par un batch » à l'intérieur d'un agrégat | Règle 7 violée |

---

## 8. FACTORY (p. 98)

**Définition** : élément de programme dont la responsabilité est la création d'autres objets. « Les FACTORIES n'expriment aucune partie du modèle, mais elles font partie du design du domaine » (p. 105).

**Therefore (p. 99)** : déplacer la création d'objets et d'agrégats complexes vers un objet séparé, fournir une interface qui encapsule l'assemblage et **ne demande pas au client de référencer les classes concrètes**, créer les agrégats entiers d'un seul tenant en faisant respecter leurs invariants.

**Deux exigences** (p. 100) : chaque méthode de création est **atomique** et applique tous les invariants ; la factory est abstraite vers le **type** désiré, pas vers les classes concrètes.

**Où la placer** : sur la racine pour ajouter un élément à un agrégat existant ; sur un objet étroitement impliqué dans l'engendrement ; autonome quand il n'y a pas d'hôte naturel. « Une FACTORY ne doit être attachée qu'à un objet qui a une relation naturelle étroite avec le produit » (p. 101).

**Quand un constructeur suffit** (p. 102) : pas de hiérarchie, le client se soucie de l'implémentation, tous les attributs sont disponibles, construction simple. Un constructeur public suit les **mêmes règles** qu'une factory.

**Reconstitution ≠ création** (p. 103-104) : pas de nouvel identifiant, et une stratégie de réparation si les données stockées violent un invariant — la reconstitution peut être plus difficile que la création.

---

## 9. REPOSITORY (p. 106)

**Problème** : pour agir sur un objet il faut une référence — créer, traverser, ou **requêter**. Vouloir tout faire par traversée produit « la toile sans fin ». Le requêtage brut, lui, fait disparaître le modèle : « la logique du domaine migre dans les requêtes et le code client, et les ENTITIES et VALUE OBJECTS deviennent de simples conteneurs de données » (p. 107).

**Therefore (p. 108-109)** : pour chaque type nécessitant un accès global, créer un objet qui donne l'illusion d'une collection en mémoire, avec une interface globale connue ; fournir ajout/suppression encapsulant le stockage ; fournir des sélections par critères renvoyant des objets pleinement instanciés. **Ne fournir des repositories que pour les racines d'agrégat qui ont réellement besoin d'un accès direct.**

**Ce qu'un repository ne doit pas être** :
- un accès libre au SQL ou une passerelle de requêtes arbitraires (p. 108) ;
- un accès aux objets internes d'un agrégat (p. 121) ;
- un gestionnaire de transactions : « le client a vraisemblablement le contexte pour initier et valider correctement les unités de travail » (p. 111) ;
- une factory déguisée : pas de `find or create` (p. 113) ;
- un repository **par entité** : seulement par racine ayant un besoin d'accès direct.

**Valeurs** : en général pas d'accès global aux VALUE OBJECTS ; on les atteint par traversée depuis la racine. Si l'on veut requêter une valeur existante, « il vaut la peine de considérer qu'il s'agit en réalité d'une ENTITY dont vous n'avez pas reconnu l'identité » (p. 108).

**Performance** : le client ignore l'implémentation, le développeur non. Contre-exemple documenté : une requête « tous les objets » instanciait l'usine entière en mémoire ; crash en production, invisible en test (p. 110).

---

## 10. Mapping relationnel (p. 113)

Position, sans SQL :

- Quand la base est **un magasin d'objets**, « ne laissez pas le modèle de données et le modèle objet diverger fortement » ; sacrifier un peu de richesse relationnelle pour un mapping simple et transparent (p. 114).
- Quand la base a d'autres rôles, **assumer deux modèles** et une frontière explicite (c'est un problème de BOUNDED CONTEXT, p. 238). Ce qui est refusé, c'est la divergence **subie**.
- Les éléments correspondants doivent porter **les mêmes noms** que dans le modèle.
- La complexité va dans l'outil de mapping, le repository et la factory — jamais dans le modèle ni dans le client.

---

## Table de décision rapide

| Question | Réponse |
|---|---|
| Identité suivie dans le temps, même si les attributs changent ? | ENTITY |
| Seuls les attributs comptent, interchangeable ? | VALUE OBJECT |
| Opération sans état qui ne va ni à l'un ni à l'autre ? | SERVICE |
| Objet dont la création est complexe ou cache une hiérarchie ? | FACTORY |
| Besoin de retrouver un objet sans traverser tout le graphe ? | REPOSITORY (racine seulement) |
| Un changement doit être atomique avec d'autres objets ? | Les mettre dans le même AGGREGATE |
| Un changement peut être cohérent « plus tard » ? | Agrégats séparés + consistance éventuelle |
| Un concept qui ne sert qu'à regrouper du code ? | MODULE, pas un objet du domaine |
