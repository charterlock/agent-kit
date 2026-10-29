---
name: refactoring
description: Modifier du code existant sans changer son comportement observable — choix du refactoring, smells de Fowler, mechanics, préservation du comportement, tests avant et après, limite entre refactoring et ajout de fonctionnalité, revue d'une proposition de refactoring. Use when restructuring working code, when a Fowler smell blocks a feature, when renaming or moving methods and classes, when replacing conditionals with polymorphism, when deciding whether to refactor or rewrite, or when reviewing a diff that claims to be a refactoring. Pour les 66 heuristiques de Martin et la qualité unitaire, clean-code ; pour le cycle test-first, tdd-by-example.
---

# Refactoring — la méthode de Martin Fowler

Référence complète : `agent-kit/docs/refactoring/` (`01-principles.md` pour les règles, `03-smells.md` pour le diagnostic, `04` à `06` pour le catalogue, `07` pour les grands chantiers et les outils).

**Périmètre** : ce skill possède la **transformation qui préserve le comportement** et le catalogue de Fowler (22 smells, mechanics nommées). Les 66 heuristiques de Martin et la qualité unitaire sont dans `clean-code` ; le cycle test-first est dans `tdd-by-example` ; les frontières de composants sont dans `clean-architecture`. Le Boy Scout Rule de `clean-code` ne dispense pas du filet de tests : voir `agent-kit/docs/skills-map.md`.

**Postulat de lecture** : le refactoring n'est pas du nettoyage esthétique. C'est une technique qui exige un **filet de tests**, un **comportement observable inchangé** et un **rythme** de petits pas. Un agent qui restructure sans pouvoir prouver la préservation du comportement ne refactore pas : il réécrit, ou il improvise.

**Deux catalogues, deux usages.** Ce skill emploie les **22 smells de Fowler** et leurs mechanics. Les **66 heuristiques de Martin** (ch. 17 de *Clean Code*) servent à nommer un symptôme de revue, pas à choisir une transformation : elles sont dans `clean-code`. Le Boy Scout Rule de `clean-code` ne dispense pas du filet de tests décrit ci-dessous.

## 1. Les règles dures

1. **Aucun refactoring sans tests.** « If you want to refactor, the essential precondition is having solid tests » (p. 73). Si les tests manquent, on les écrit d'abord — ou on refuse.
2. **Le comportement observable ne change pas.** Ni résultat, ni API publique, ni effet de bord visible. « Any user, whether an end user or another programmer, cannot tell that things have changed » (p. 47).
3. **Un seul chapeau à la fois.** Ajouter une fonctionnalité **ou** refactorer, jamais les deux dans le même pas. « You should always be aware of which hat you're wearing » (p. 47).
4. **Petits pas, compilés et testés.** « Refactoring changes the programs in small steps » (p. 21). Si un pas casse, le repli est immédiat.
5. **S'arrêter quand on ne peut plus prouver.** « Stopping is the strongest move in the refactorer's repertoire » (p. 333). Un refactoring inachevé mais vert se livre ; un refactoring dont on n'est plus sûr se jette.
6. **Nommer le refactoring.** « The name is important to building a vocabulary of refactorings » (p. 85). Un diff qui ne porte pas de nom est suspect.
7. **Refactorer d'abord, ajouter ensuite.** « First refactor the program to make it easy to add the feature, then add the feature » (p. 17).

## 2. Avant de commencer : quatre questions

| Question | Si la réponse est non |
|---|---|
| Ai-je un test qui échoue si je casse ce comportement ? | Écrire le test, ou refuser. |
| Puis-je nommer le refactoring que je vais appliquer ? | Lire `03-smells.md` et la fiche correspondante, ou ne pas toucher. |
| Le code fonctionne-t-il déjà correctement ? | Ne pas refactorer : « code has to work mostly correctly before you refactor » (p. 56). |
| Suis-je en train d'ajouter du comportement ? | Enlever le chapeau refactoring, ou sortir le changement de comportement du diff. |

**Quand ne pas refactorer** (p. 56-57) : quand il faut réécrire, près d'une échéance, ou quand le code ne fonctionne pas. Mais : « Not having enough time usually is a sign that you need to do some refactoring » (p. 57).

**Déclencheur GOOS — le test difficile.** Un test **difficile à écrire** est un signal sur le design du code de production, pas une raison de compliquer le test : « When we find a feature that's difficult to test, we don't just ask ourselves how to test it, but also why is it difficult to test » (GOOS, p. 44). Le refactor se fait **avant** de poursuivre la fonctionnalité, pendant que le problème est frais. Cela ne dispense pas des quatre questions ci-dessus : il faut un test vert qui protège le comportement avant de toucher la structure.

## 3. Diagnostiquer avant d'opérer

Le smell est une **hypothèse**, pas un verdict : « no set of metrics rivals informed human intuition » (p. 63). Ne jamais refactorer sur la seule base d'un compteur.

### Arbre de décision

```
Le code gêne un changement précis ?
├─ Non → ne pas refactorer. Pas de créneau dédié.
└─ Oui → quel est le symptôme dominant ?
   ├─ Une méthode trop longue / un commentaire explique un bloc
   │  → Extract Method, puis Replace Temp with Query si les temporaires gênent
   ├─ Le comportement est ailleurs que dans les données qu'il utilise
   │  → Move Method (ou Move Field d'abord)
   ├─ Une classe change pour plusieurs raisons / trop de champs
   │  → Extract Class ; si elle ne sert plus → Inline Class
   ├─ Un changement touche dix classes
   │  → Move Method / Move Field pour regrouper, puis Inline Class si utile
   ├─ Un switch sur un type
   │  → Replace Type Code with Subclasses (ou State/Strategy si le code change)
   │     puis Replace Conditional with Polymorphism
   ├─ Les mêmes 3-4 données voyagent ensemble
   │  → Extract Class, Introduce Parameter Object, Preserve Whole Object
   ├─ Une signature à rallonge
   │  → Preserve Whole Object / Replace Parameter with Method / Introduce Parameter Object
   ├─ Deux hiérarchies grandissent ensemble
   │  → Tease Apart Inheritance (grand refactoring) ou Move Method/Move Field
   ├─ Héritage refusé (sous-classe utilise une partie seulement)
   │  → Push Down Method/Field ; si c'est l'interface qui est refusée →
   │     Replace Inheritance with Delegation
   ├─ Délégation excessive / chaîne de getters
   │  → Remove Middle Man ou Hide Delegate, selon le dosage voulu
   └─ Un `null` testé partout
      → Introduce Null Object
```

**Règle de tri** : traiter d'abord le smell qui **bloque le changement demandé**, pas le plus visible. « You don't decide to refactor, you refactor because you want to do something else » (p. 49).

### Tableau de triage rapide

| Smell observé | Premier geste |
|---|---|
| Code dupliqué | Localiser la duplication exacte → `Extract Method`, `Pull Up Method` |
| Méthode longue | Nommer l'intention → `Extract Method` |
| Classe trop grosse | Chercher les groupes de champs → `Extract Class` |
| Paramètres trop nombreux | Vérifier si la donnée existe déjà → `Preserve Whole Object` |
| Changement divergent | Séparer les causes → `Extract Class` |
| Chirurgie au fusil | Regrouper → `Move Method`, `Move Field` |
| Feature Envy | Déplacer → `Move Method` |
| Data clumps | Créer l'objet manquant → `Introduce Parameter Object` |
| Primitive obsession | Enrichir le type → `Replace Data Value with Object` |
| `switch` sur un type | Construire la hiérarchie → `Replace Type Code with…` |
| Hiérarchies parallèles | Casser le parallélisme → `Tease Apart Inheritance` |
| Classe paresseuse | `Collapse Hierarchy`, `Inline Class` |
| Généralité spéculative | Vérifier l'usage réel → `Collapse Hierarchy`, `Remove Parameter` |
| Champ temporaire | Isoler l'algorithme → `Extract Class` |
| Chaîne de messages | Cacher le délégué, ou déplacer le comportement |
| Middle Man | `Remove Middle Man` |
| Intimité inconvenante | `Move Method`, `Move Field`, `Change Bidirectional…` |
| Interfaces divergentes | `Rename Method`, `Extract Superclass` |
| Bibliothèque incomplète | `Introduce Foreign Method`, `Introduce Local Extension` |
| Data class | Lui donner des responsabilités → `Move Method` |
| Héritage refusé | `Push Down…`, `Replace Inheritance with Delegation` |
| Commentaire explicatif | Le remplacer par du code → `Extract Method`, `Rename Method` |

## 4. Conduire un refactoring

1. **Écrire ou vérifier le test** qui couvre la zone. S'il n'existe pas, le premier pas est d'en écrire un — et c'est un changement de chapeau.
2. **Nommer** le refactoring et sa fiche.
3. **Appliquer les mechanics** une étape à la fois. Les mechanics sont un aide-mémoire : « if I run into a bug, I back out the step and take the smaller steps » (p. 85).
4. **Compiler et tester après chaque étape** qui le permet.
5. **Supprimer les restes** : délégation temporaire, paramètre factice, ancienne méthode `deprecated`.
6. **Relire le diff** : aucune ligne ne doit ajouter de comportement.
7. **S'arrêter** dès que l'objectif fonctionnel est atteint.

**Rythme** : « test, small change, test, small change, test, small change » (p. 45). « It is the rhythm that makes for refactoring, not the individual notes » (p. 333).

**Si un test casse** : ne pas déboguer en avant. « Go back to your last known good configuration. Replay your changes one by one. Run the tests after each one » (p. 334).

## 5. Refactoring ou fonctionnalité : la frontière

| Situation | Verdict |
|---|---|
| Renommer, déplacer, extraire, inline | Refactoring |
| Ajouter une méthode, un paramètre, un cas | Fonctionnalité — autre chapeau |
| Remplacer un `switch` par du polymorphisme **sans changer les résultats** | Refactoring |
| Changer une règle métier « pendant qu'on y est » | Fonctionnalité — à sortir du diff |
| Transformer `Employee`/`Department` en composite | « not strictly a refactoring » (p. 276) |
| Corriger un bug découvert en route | Fonctionnalité — noter sur une liste, finir le refactoring |
| Adapter un test parce qu'une interface a changé | Autorisé, et expliqué |
| Adapter un test pour qu'il passe | Interdit |

Dispositif du livre : une liste à côté de l'écran — « I always have an index card beside my computer » — des bugs et idées à traiter après (p. 335).

## 6. Ce qu'un refactoring n'est pas

- **Pas une optimisation.** L'optimisation change la structure pour la performance, souvent au prix de la lisibilité (p. 47). Mesurer d'abord : « measure performance, don't speculate » (p. 59).
- **Pas une réécriture.** La réécriture repart de zéro et laisse deux questions sans réponse : « Who will foot the bill? How can you be sure that the new system does everything the old system used to do? » (p. 313).
- **Pas un substitut au design.** « Refactoring is a complement to design » (p. 57) ; il autorise un design initial simple, pas un design absent.
- **Pas une garantie.** « Refactoring is a means rather than an end » (p. 320).
- **Pas un chantier décrété.** « A big refactoring is a recipe for disaster » (p. 335). Un grand refactoring se grignote, guidé par un besoin.

## 7. Limites à énoncer, jamais à masquer

| Limite | Conséquence pratique |
|---|---|
| Bases de données | Le **comportement** se déplace librement, les **champs** non : passer par des accesseurs et migrer en une fois (p. 54). |
| Interfaces publiées | Garder l'ancienne, la marquer `deprecated`, ne jamais recopier le corps (p. 55). |
| Concurrence | Les mechanics supposent le mono-processus (p. 87) ; les refactorings de listes de paramètres sont risqués (p. 220) ; `Separate Query from Modifier` exige une méthode tierce synchronisée (p. 228). |
| Réflexion / appels dynamiques | Un renommage casse les appels par chaîne sans que le compilateur le voie (p. 87, 331). |
| Temps réel dur | Un refactoring qui change quelques millisecondes peut être incorrect (p. 331). |
| Préservation totale | « Total preservation of behavior is impossible to achieve » (p. 331). |
| Polymorphisme | `Move Method` échoue si le polymorphisme n'est pas exprimable sur la cible (p. 116). |
| Wrapper | `Introduce Local Extension` ne rend pas le wrapper transparent pour les méthodes prenant l'original en argument, ni pour `equals` (p. 136). |

## 8. Checklist de revue d'une proposition de refactoring

- [ ] Le diff ne contient-il **aucun** changement de comportement observable ?
- [ ] Le refactoring est-il **nommé** (dans le commit, la PR ou le commentaire) ?
- [ ] Les tests couvraient-ils la zone **avant** le premier changement ?
- [ ] Les étapes sont-elles petites, compilées et testées ?
- [ ] Les délégations temporaires et paramètres factices ont-ils été supprimés ?
- [ ] Aucune méthode `deprecated` n'a-t-elle été ajoutée sans raison d'interface publiée ?
- [ ] Aucun test n'a-t-il été affaibli, commenté ou supprimé ?
- [ ] Aucune fonctionnalité, aucun correctif de bug ne s'est-il glissé dans le diff ?
- [ ] Le découpage est-il réversible (un seul refactoring par commit) ?
- [ ] Les limites ci-dessus sont-elles respectées (concurrence, API publiée, réflexion, base de données) ?
- [ ] Le refactoring s'arrête-t-il au bon endroit, ou continue-t-il « tant qu'on y est » ?

## 9. Ce que l'agent doit refuser

- **« Je refactore d'abord, j'écrirai les tests après. »** — Non : les tests sont la précondition (p. 73).
- **« Le comportement change un peu, mais c'est mieux. »** — Alors ce n'est pas un refactoring : c'est un changement de fonctionnalité, à annoncer et à tester comme tel.
- **« J'ai renommé, déplacé et ajouté une option dans le même commit. »** — Deux chapeaux : découper.
- **« J'ai adapté le test pour qu'il passe. »** — Interdit. Un test ne change que si l'interface change légitimement, et cela se justifie.
- **« Le code est mauvais, je réécris tout. »** — « I admit that I don't really have good guidelines for it » (p. 56). Le refactoring est le compromis par défaut ; la réécriture se justifie, elle ne se décrète pas.
- **« Je nettoie tout le module tant que j'y suis. »** — « Don't. [...] A big refactoring is a recipe for disaster » (p. 335).
- **« L'outil garantit que le comportement est préservé. »** — Non : « reasonably accurate », pas prouvé (p. 331).
- **« Ce refactoring est sûr, je n'ai pas besoin de relancer les tests. »** — Faux, sauf outil automatique sur un refactoring qu'il sait faire (p. 328). Un agent n'est pas cet outil.

## 10. Format de réponse attendu

Quand tu appliques ce skill, montre :

1. **Le smell observé** et le symptôme concret (fichier, lignes, ce qui bloque le changement).
2. **Le refactoring choisi**, nommé, avec sa fiche de référence et pourquoi lui plutôt qu'un autre.
3. **L'état des tests** avant de commencer : lesquels couvrent la zone, lesquels manquent.
4. **Les étapes** appliquées, chacune petite, avec le résultat de compilation et de test.
5. **Le diff final** : ce qui a été déplacé, renommé, supprimé, et la preuve qu'aucun comportement n'a changé.
6. **Ce qui n'a pas été fait** : refactorings identifiés mais hors périmètre, bugs découverts et notés, limites rencontrées.

Si une étape ne peut pas être faite — pas de test, comportement non observable, polymorphisme non exprimable, dépendance à une API publiée —, l'écrire explicitement plutôt que de la sauter.
