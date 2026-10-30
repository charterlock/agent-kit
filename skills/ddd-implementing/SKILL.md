---
name: ddd-implementing
description: Implémentation DDD selon Vaughn Vernon — les quatre règles d'agrégat et leurs dérogations documentées, choix et moment de l'identité, VALUE OBJECTS et leur persistance, repository orienté collection, factories, services applicatifs. Use when cutting an aggregate boundary in real code, deciding where identity is generated, persisting value objects through an ORM, reviewing a codebase for consistency-boundary violations, or when Evans' guidance is too abstract to implement. Pour la définition des patterns, ddd-tactical ; pour le câblage entre contextes, ddd-integrating.
---

# DDD implémenté — les règles que Vernon ajoute

Référence complète : `docs/agent-kit/iddd/` (ch. 5-6, 10-12, 14).

**Périmètre** : ce skill ne répète pas `ddd-tactical`. `ddd-tactical` dit **ce qu'est** un pattern (Evans) ; celui-ci dit **comment on le tient dans du code réel** et **quand on a le droit d'y déroger** (Vernon). En cas de désaccord, Evans définit, Vernon opérationnalise — et le dit. L'intégration entre contextes est dans `ddd-integrating` ; la direction des dépendances entre couches est dans `clean-architecture` ; les mécanismes de persistance (unité de travail, identité, chargement paresseux, verrous hors ligne) sont dans `enterprise-persistence`.

## 1. Les quatre règles — non négociables par défaut

Les **sept règles d'Evans** (racine, identités locales, références internes, requêtes, suppression, invariants) sont dans `ddd-tactical` § 2. Les quatre règles ci-dessous sont leur version **transactionnelle** chez Vernon : elles ne les remplacent pas, elles disent où couper dans le code.

| # | Règle | Interdit | Page |
|---|---|---|---|
| R1 | **Modéliser les vrais invariants dans les frontières de consistance** | Grouper selon la composition, un mot du langage, ou « ce qui va ensemble » | 353-355 |
| R2 | **Concevoir des agrégats petits** | Faire porter des collections non bornées à la racine | 355-358 |
| R3 | **Référencer les autres agrégats par identité** | Détenir un pointeur objet vers un autre agrégat | 359-364 |
| R4 | **Utiliser la cohérence éventuelle hors de la frontière** | Exiger l'immédiateté d'une règle qui traverse plusieurs agrégats | 364-366 |

**L'équation à retenir** : « Aggregate is synonymous with transactional consistency boundary » (p. 354). Un agrégat n'est pas un graphe d'objets.

**La règle qui rend les autres utilisables** : « un Bounded Context bien conçu ne modifie qu'une seule instance d'agrégat par transaction, dans tous les cas » (p. 354). C'est une règle de pouce, mais elle « va au cœur de la raison d'être des agrégats ».

**Test de l'invariant** : si la règle s'écrit `c = a + b`, alors `a`, `b` et `c` sont dans la même frontière — sinon `c` peut être faux au commit (p. 354).

## 2. Arbre de décision — où couper

```
1. Lister les règles métier qui doivent être vraies IMMÉDIATEMENT.
2. Pour chacune, demander : « à qui revient le travail de la rendre vraie ? »
   ├─ à l'utilisateur qui exécute ce cas d'usage  → transactionnel (R1)
   └─ à un autre utilisateur, au système, au temps → cohérence éventuelle (R4)
3. Grouper ce qui doit être modifié ensemble pour tenir les règles transactionnelles.
4. Vérifier la contention : combien d'acteurs se bloqueraient mutuellement ?
5. Desserrer tout ce qui est fortement contesté ou change indépendamment.
6. Chiffrer : combien d'objets une opération courante charge-t-elle ? (p. 372-375)
7. Si la frontière obtenue est un gros cluster → revenir à 2, la règle est probablement fausse.
```

**Le critère qui tranche les débats** (p. 366-367) : le choix transactionnel/éventuel n'est ni technique ni idéologique. « Ni l'une ni l'autre de ces tendances ne donne une réponse propre au domaine, seulement une préférence technique » (p. 366).

**Signal d'alarme sur un cas d'usage** : un cas d'usage qui exige de modifier plusieurs agrégats dans une transaction est « à recevoir avec scepticisme » (p. 358). Il révèle soit un invariant manqué, soit un concept manquant — et si ce concept mène à un gros cluster, la réponse est R4.

## 3. Les quatre dérogations autorisées — et leur prix

« Un praticien DDD expérimenté peut décider de persister les changements de plusieurs agrégats dans une transaction, mais seulement avec une bonne raison » (p. 367).

| Dérogation | Quand elle est défendable | Ce qui se dégrade | Page |
|---|---|---|---|
| **Confort de l'interface** | Créer un lot d'agrégats, sémantiquement identique à des créations successives | La transaction s'allonge, les créations sont couplées | 367-368 |
| **Absence de mécanisme technique** | Pas de messaging, pas de timer, pas de thread d'arrière-plan | Performance, scalabilité, retour au gros cluster | 368-369 |
| **Transactions globales imposées** | 2PC imposé par la politique d'entreprise | La scalabilité : le système ne « passera probablement jamais à l'échelle » | 369 |
| **Performance des requêtes** | Le repository est trop lent et un pointeur direct accélère la lecture | La taille de l'agrégat ; c'est un équilibre, pas un acquis | 369-370 |

**Ce qui n'est pas une dérogation** : « c'est plus simple à coder », « l'ORM le permet », « on verra plus tard ». Le livre rappelle : « Nous ne cherchons certainement pas des excuses pour casser les règles de pouce » (p. 370).

## 4. Référence par identité — comment naviguer sans pointeur

`private Product product` devient `private ProductId productId` (p. 362).

| Besoin | Voie | Verdict |
|---|---|---|
| Charger un dépendant pour une commande | le service applicatif le charge **avant** l'appel et le passe en paramètre | recommandé (p. 362) |
| Résolution complexe, plusieurs dépendants | Domain Service passé à la commande (double dispatch) | possible, à ne pas confondre avec une injection permanente (p. 363, 387) |
| Chargement paresseux depuis l'intérieur de l'agrégat | Disconnected Domain Model | « généralement moins favorable » (p. 362, 387) |

**Interdit de lecture erronée** : référencer plusieurs agrégats dans une requête ne donne pas le droit d'en modifier deux ou plus (p. 363).

**Interdit d'injection** : « L'injection d'un Repository ou d'un Domain Service dans un agrégat doit généralement être considérée comme nuisible » (p. 387). L'injection reste correcte dans les **services applicatifs**.

## 5. Identité — quatre stratégies, un moment

| Qui génère l'identité | Quand c'est le bon choix | Coût | Page |
|---|---|---|---|
| L'utilisateur | l'identité a un sens métier (numéro de compte, code produit) | saisie, unicité à vérifier, changement coûteux | 174-175 |
| L'application (UUID/GUID) | création distribuée, pas d'aller-retour avec la base | identifiants illisibles, volume d'index | 175-178 |
| La persistance (séquence) | un seul magasin, création centralisée | oblige à persister pour connaître l'identité ; couplage au stockage | 179-182 |
| Un autre BOUNDED CONTEXT | l'objet est défini ailleurs (tenant, client) | dépendance à un système tiers | 183 |

**Le moment compte** : une identité générée par la persistance n'existe pas avant le `save()`. Si un événement, un message ou une clé doivent porter l'identité, il faut la générer **avant** — donc côté application (p. 184-185).

**Identité de substitution** : une clé technique (séquence) peut coexister avec une identité de domaine (UUID), à condition que la première reste interne et que la seconde porte les références (p. 186-188). Ne jamais exposer la clé technique dans le langage commun.

## 6. VALUE OBJECTS — les règles de code

- Immuable : pas de setter, pas d'`update()`. Une « modification » renvoie une nouvelle instance (p. 221-223).
- Un tout conceptuel : la valeur est complète ou n'existe pas (p. 223-226).
- Égalité par valeur, pas par référence (p. 227-228).
- Comportement sans effet de bord : une opération ne mute ni `this`, ni ses arguments (p. 228-231).
- Un VALUE peut référencer une ENTITY sans en prendre l'identité (p. 230-231).

**Persistance — choisir en connaissance de cause** (p. 249-263) :

| Stratégie | Quand | Ce qu'elle coûte au modèle |
|---|---|---|
| Une colonne par attribut (valeur unique) | la valeur est simple et stable | aucun coût si le mapping reste dans l'infrastructure |
| Valeurs multiples sérialisées en une colonne | collection de valeurs, pas d'interrogation par élément | perte de requêtabilité |
| Table dédiée traitée comme une entité | volume, intégrité référentielle nécessaire | réintroduit une ENTITY technique (p. 255-259) |
| Table de jointure | relation many-to-many de valeurs | complexité de mapping (p. 260) |
| Enum-as-state | états à comportement | le mapping doit préserver la valeur, pas l'ordinal (p. 261-263) |

**Interdit** : laisser le modèle de données dicter la forme du VALUE OBJECT. « Rejeter l'influence indue de la fuite du modèle de données » (p. 249-251).

## 7. REPOSITORY — une illusion de collection, pas une abstraction de base

« Concevoir avec une orientation collection plutôt qu'une orientation accès aux données » (p. 441). Un DAO s'exprime en tables ; un repository s'exprime en agrégats.

| Le repository fait | Le repository ne fait pas |
|---|---|
| rendre des **racines** d'agrégat complètes | rendre des entités internes |
| se comporter comme une collection en mémoire (`add`, `remove`, `findById`) | exposer du SQL, un `Query`, un `Criteria` générique |
| cacher la reconstitution (mapping, chargement) | gérer les transactions à la place du client |
| accepter des requêtes **orientées cas d'usage** | devenir un `findOrCreate`, une factory déguisée |

**Deux avertissements que le pattern seul ne donne pas** :

1. **Transactions** : un test qui passe sur une base locale ne prouve pas le comportement en production (p. 437). Le repository ne décide pas de la frontière transactionnelle ; le service applicatif le fait, et un seul agrégat par transaction.
2. **Hiérarchies de types** : un repository qui rend une hiérarchie force les clients à connaître les sous-classes et casse le polymorphisme (p. 438-439).

**Tests** : une implémentation en mémoire est le moyen de tester le domaine sans base (p. 445-448) ; elle doit être remplacée par un test d'intégration du repository réel, pas par des mocks de repository.

## 8. FACTORY et service applicatif

**FACTORY** : préférer une méthode de fabrique **sur la racine** quand l'objet créé appartient à un agrégat existant (p. 391-396) ; une factory sur **service** quand la création dépend d'un autre contexte ou d'une politique (p. 397-399).

**Service applicatif** : « Keep Application Services thin, using them only to coordinate tasks on the model » (p. 521).

| Il fait | Il ne fait pas |
|---|---|
| ouvre la transaction, la ferme | décider d'une règle métier |
| charge l'agrégat, appelle sa commande | manipuler les attributs internes de l'agrégat |
| publie les Domain Events | contenir un `if` métier |
| applique sécurité et idempotence | servir de couche d'adaptation à l'UI |

**Un cas d'usage = une méthode de service** (p. 521, 526-527). Si une méthode sert plusieurs cas d'usage avec des paramètres optionnels, c'est le symptôme d'anémie décrit p. 16-19.

## 9. Signaux d'alerte

| Signal observé | Ce qui est probablement cassé | Page |
|---|---|---|
| Deux utilisateurs modifient le même agrégat sans rapport et l'un échoue | faux invariant, frontière de composition | 351 |
| Une commande charge des milliers d'objets pour en ajouter un | agrégat trop gros | 355-356 |
| Une collection `0..*` supposée rarement peuplée | illusion sur la cardinalité réelle | 356 |
| La racine est « salie » à chaque commande pour forcer la version | versioning mal placé | 385 |
| Un `@Transactional` couvre plusieurs racines sans justification | R1 ou dérogation non documentée | 354, 367 |
| L'identité est générée par la base alors qu'un événement la porte | mauvais moment de génération | 184-185 |
| Un VALUE OBJECT a un setter « pour l'ORM » | fuite du modèle de données | 249-251 |
| Un repository expose une requête par écran | repository devenu DAO | 441 |
| Un service applicatif contient une règle métier | modèle anémique | 16-19, 521 |

## 10. Checklist de revue

- [ ] Chaque invariant est nommé et vrai **au commit**, pas « après un batch ».
- [ ] Une transaction ne modifie qu'un seul agrégat, ou la dérogation est nommée parmi les quatre (p. 367).
- [ ] Aucune référence objet vers un autre agrégat ; les dépendances sont résolues avant l'appel (p. 362).
- [ ] La frontière n'a pas été dessinée à partir des associations `1..*` du modèle de données.
- [ ] L'identité existe **avant** toute publication d'événement (p. 184-185).
- [ ] Les VALUE OBJECTS n'ont ni setter ni méthode qui mute `this` (p. 221-223).
- [ ] Aucun repository ne rend d'entité interne, ni de `findOrCreate`, ni de requête d'écran (p. 441).
- [ ] Le service applicatif ne contient aucune décision métier (p. 521).
- [ ] Le coût de l'agrégat a été chiffré : objets chargés par opération courante (p. 372-375).

## 11. Format de réponse attendu

1. **Frontière proposée** — quel invariant exact la justifie, en une phrase que l'expert répéterait.
2. **Ce qui sort** — les concepts écartés et la règle qui les écarte.
3. **Conséquence transactionnelle** — une transaction, ou cohérence éventuelle avec le délai accepté.
4. **Coût** — objets chargés, écritures, migrations de données, tests à réécrire.
5. **Dérogation éventuelle** — laquelle des quatre, et pourquoi elle est temporaire ou définitive.
6. **Le test qui prouve la frontière** — un scénario de concurrence concret, pas une intention.

## 12. Refus explicites

| Demande | Réponse |
|---|---|
| « Mets tout dans un agrégat pour garantir la cohérence » | Refuser : gros cluster, faux invariants, échecs de commit en cascade (p. 349-351) |
| « On fera la cohérence en base, avec des contraintes » | La base ne nomme pas les invariants ; le modèle doit les porter (p. 348) |
| « Injecte le repository dans l'entité, c'est plus simple » | « généralement nuisible » (p. 387) |
| « Génère les IDs en base, on s'en occupe après » | Décale le moment de l'identité et casse les événements (p. 184-185) |
| « Ajoute un setter, l'ORM en a besoin » | Fuite du modèle de données (p. 249-251) |
| « Fais un repository générique pour toutes les entités » | Un repository par racine, orienté collection (p. 441) |
| « C'est un cas d'usage, donc une transaction sur trois agrégats » | Vérifier l'invariant et la question « à qui revient ce travail ? » (p. 366-367) |
