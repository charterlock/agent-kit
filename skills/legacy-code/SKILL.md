---
name: legacy-code
description: Modifier du code existant sans tests — définition du legacy code, Edit and Pray contre Cover and Modify, sensing et separation, seams et enabling points, Sprout Method/Class, Wrap Method/Class, Preserve Signatures, characterization tests, effect sketches, pinch points, et les 24 techniques du catalogue de cassage de dépendance. Use when changing code that has no tests, when a class cannot be instantiated in a test harness, when a private or hidden method must be exercised, when the constructor has side effects, when a singleton or global blocks testing, when choosing where to write the first test in tangled code, or when deciding between Sprout, Wrap and a dependency-breaking refactoring. Pour la transformation qui préserve le comportement avec un filet déjà en place, refactoring ; pour choisir le prochain test unitaire, tdd-by-example ; pour entrer dans une fonctionnalité en test-first, outside-in-tdd.
---

# Legacy Code — la méthode de Michael Feathers

Référence complète : `docs/agent-kit/legacy-code/` (`01-changing-software.md` pour le cadre et l'algorithme, `02-sensing-separation-seams.md` pour les seams, `03-sprout-wrap-safe-editing.md` pour ajouter du code testé et éditer sans filet, `04-getting-into-harness.md` pour les cas d'instanciation, `05-effects-and-characterization.md` pour choisir où et quoi tester, `06-dependency-breaking-catalog.md` pour les 24 techniques).

**Périmètre** : ce skill possède le **changement de code sans tests** — comment poser un filet quand il n'y en a pas, comment casser une dépendance pour rendre le code testable, et comment ajouter du comportement sans mettre en danger l'existant. La transformation qui préserve le comportement **avec** un filet est dans `refactoring` ; le choix du prochain test unitaire est dans `tdd-by-example` ; l'entrée en test-first d'une fonctionnalité est dans `outside-in-tdd`.

**Postulat de lecture** : « To me, legacy code is simply code without tests » (p. xvi). Ce n'est pas une définition par l'âge, l'auteur ou la laideur. Un code propre et bien structuré reste du legacy s'il n'a pas de tests. Le corollaire est opératoire : **tant qu'on ne peut pas prouver la préservation du comportement, on ne change pas — on parie.**

**Le dilemme fondateur** : « When we change code, we should have tests in place. To put tests in place, we often have to change code » (p. 16). Ce skill ne le résout pas par un principe, mais par des techniques conservatrices, faites sans tests, dont le risque est borné.

## 1. Les règles dures

1. **Sans test, on ne sait pas qu'on a préservé le comportement.** « Preserving existing behavior is one of the largest challenges in software development » (p. 7). Un diff non couvert est une hypothèse, pas une preuve.
2. **Trois questions, pas une.** Quels changements ? Comment savoir qu'ils sont corrects ? Comment savoir qu'on n'a rien cassé d'autre ? (p. 8). Un agent qui ne répond qu'à la première improvise.
3. **Le feedback local bat le feedback système.** « Do you want your feedback in a minute or overnight? » (p. 11). Un test qui prend la nuit ne sert pas à éditer.
4. **Un test unitaire tourne vite et localise.** « A unit test that takes 1/10th of a second to run is a slow unit test » (p. 13). S'il touche la base, le réseau, le disque ou la configuration, ce n'est pas un test unitaire (p. 14).
5. **Casser une dépendance est une incision, pas un péché.** « They are like the incision points in surgery » (p. 18). Le premier pas peut être laid ; il ne doit pas être faux.
6. **Une chose à la fois.** « Programming is the art of doing one thing at a time » (p. 312). Un diff qui renomme, déplace et ajoute n'est pas relisible.
7. **Les techniques du catalogue rendent testable, pas beau.** « These techniques do not immediately make your design better » (p. 325). Le design vient après, sous les tests.
8. **On ne teste pas le comportement souhaité, on caractérise le comportement réel.** Un characterization test « doesn't have any moral authority » (p. 188).
9. **On vérifie que le test exerce vraiment le chemin.** « Ask yourself whether there is any other way that the test could pass » (p. 192).
10. **On nomme l'enabling point.** Un seam sans enabling point n'est pas exploitable (p. 36).

## 2. Avant de toucher : quatre questions

| Question | Si la réponse est non |
|---|---|
| Puis-je nommer ce qui est **préservé** par mon changement ? | Lire `01-changing-software.md` § 2 ; sans cela, le risque est maximal. |
| Ai-je un **point d'interception** où l'effet est détectable ? | Faire un croquis d'effets (`05` § 1) ou chercher un pinch point (`05` § 5). |
| Puis-je **instancier** la classe et **exécuter** la méthode dans un harnais ? | Passer par `04` (cas) puis `06` (technique). |
| Suis-je en train d'**ajouter** du comportement ou d'en **changer** ? | Si les deux : séparer. Un ajout se fait en code neuf testé (`03`). |

**Quand ne pas toucher** : quand on ne peut pas nommer l'effet, quand aucun test ne peut être écrit dans le temps disponible, et qu'aucune technique du catalogue ne s'applique sans risque. Dans ce cas, le livrable est un **rapport de blocage**, pas un pari silencieux.

## 3. L'algorithme en cinq étapes

Le cœur du livre (p. 18) :

1. **Identifier les points de changement.** Où le code doit-il être modifié ?
2. **Trouver les points de test.** Où l'effet est-il détectable ?
3. **Casser les dépendances.** Que faut-il découpler pour pouvoir tester ?
4. **Écrire les tests.** Quels tests caractérisent le comportement actuel ?
5. **Changer et refactorer.** Modifier, puis nettoyer sous la protection des tests.

Ce n'est pas une recette linéaire : c'est un **ordre de priorité**. On part du point de changement, on cherche où l'effet est visible, et on ne casse que ce qui bloque.

> « The day-to-day goal in legacy code is to make changes, but not just any changes. We want to make functional changes that deliver value while bringing more of the system under test. » (p. 18)

Chaque épisode doit laisser **deux choses** : la fonctionnalité et ses tests.

## 4. Arbre de décision — où est le blocage ?

```
Je dois changer ce code, et je n'ai pas de test.
├─ Puis-je instancier la classe dans un harnais ?
│  ├─ Non → quel est le problème ? (ch. 9)
│  │  ├─ un paramètre difficile à construire     → 04 § 2, 7, 8
│  │  ├─ le constructeur crée sa dépendance      → 04 § 3
│  │  ├─ le constructeur fait un travail à observer → 04 § 4
│  │  ├─ un singleton / global                   → 04 § 5
│  │  ├─ un include C++ tire tout                → 04 § 6
│  │  └─ un paramètre en oignon                  → 04 § 7
│  └─ Oui → puis-je exécuter la méthode ? (ch. 10)
│     ├─ elle est privée                         → 04 § 10
│     ├─ elle utilise une classe scellée          → 04 § 11
│     └─ son effet est indétectable (GUI, I/O)   → 04 § 12
├─ Je ne sais pas où écrire le test (ch. 11-12)
│  ├─ tracer les effets depuis le changement      → 05 § 1
│  ├─ choisir le point d'interception le plus proche → 05 § 4
│  └─ plusieurs classes changent ensemble         → 05 § 5 (pinch point)
├─ Je ne sais pas quel test écrire (ch. 13)
│  ├─ caractériser le comportement réel           → 05 § 6
│  └─ vérifier que la branche est exercée         → 05 § 7
└─ Je dois livrer aujourd'hui (ch. 6, 23)
   ├─ ajouter du code testé sans toucher l'existant → 03 § 2-6
   └─ éditer sans filet                            → 03 § 7
```

## 5. Choisir entre Sprout, Wrap et cassage de dépendance

| Situation | Technique | Page |
|---|---|---|
| Le changement tient en une **séquence neuve**, appelée depuis la méthode existante | **`Sprout Method`** | 59 |
| La responsabilité est **nouvelle**, ou la classe source est impossible à instancier | **`Sprout Class`** | 63 |
| Le nouveau comportement est **aussi important** que l'ancien, et doit passer avant/après | **`Wrap Method`** | 67 |
| Le comportement ajouté est **indépendant** et on ne veut pas polluer la classe | **`Wrap Class`** | 71 |
| La classe est devenue **trop grosse** : on veut planter un pieu | **`Wrap Class`** (cas 2) | 75 |
| Il faut **instancier** ou **exécuter** le code dans un test | catalogue `06` | 325-414 |

**Règle de choix Sprout/Wrap** : si la méthode existante **communique un algorithme clair**, Sprout ; si la nouvelle fonctionnalité est **aussi importante** que l'ancienne, Wrap (p. 75).

**Avertissement constant** : ces techniques ajoutent du code **testé**, mais pas **son usage**. « Unless you cover the code that calls it, you aren't testing its use » (p. 59).

## 6. Écrire les tests : la characterization

### L'algorithme (p. 186)

1. Mettre le code dans un harnais.
2. Écrire une assertion **dont on sait qu'elle échouera**.
3. Laisser l'échec dire quel est le comportement.
4. Changer le test pour attendre le comportement observé.
5. Répéter.

### Les règles de contenu

- **Pas de « ça devrait »**. On documente ce que le code fait (p. 186).
- **Aucune autorité morale**. Si le comportement est faux, on le marque **suspect** et on escalade ; on ne l'efface pas du test (p. 188, 190).
- **Tester les extrêmes et les invariants** (p. 189).
- **Ordonner les tests comme une documentation** : d'abord l'intention, puis les idiosyncrasies (p. 190).
- **Method Use Rule** : avant d'utiliser une méthode non testée, écrire son test (p. 189).

### La vérification de couverture

> « Ask yourself whether there is any other way that the test could pass, aside from executing that branch. » (p. 192)

Si la réponse est oui, le test ne prouve rien. Parades : calcul manuel des valeurs, débogueur, *sensing variable*, ou caractériser un morceau plus petit (p. 194).

## 7. Ajouter du code testé quand on n'a pas le temps

Le calcul honnête (p. 57-58) : le temps passé à tester se rembourse par le débogage évité, la relecture et le **regroupement des changements** — « changes cluster in systems ».

| Technique | Mécanique | Quand |
|---|---|---|
| **`Sprout Method`** | nouvelle méthode développée en TDD, appelée depuis l'ancienne | le changement est une séquence neuve (p. 59) |
| **`Sprout Class`** | nouvelle classe développée en TDD, instanciée depuis l'ancienne | responsabilité nouvelle ou classe non instanciable (p. 63) |
| **`Wrap Method`** | renommer l'ancienne, créer une nouvelle qui fait le neuf puis appelle l'ancienne | le neuf est aussi important que l'ancien (p. 67) |
| **`Wrap Class`** | décorateur ou wrapper qui enveloppe l'instance | comportement indépendant, ou classe trop grosse (p. 71) |

**Le statique comme aire de transit** : quand la classe n'est pas instanciable, une méthode sproutée peut être `public static` (p. 62). C'est laid et temporaire ; on la remet en méthode d'instance quand la classe est sous test.

## 8. Éditer sans filet

Quatre disciplines (ch. 23), à appliquer **avant** toute technique du catalogue.

| Discipline | Règle | Page |
|---|---|---|
| **Hyperaware editing** | savoir ce que chaque frappe change ; viser le flow, pas l'épuisement | 310 |
| **Single-goal editing** | une seule chose à la fois ; noter les autres sur une feuille | 311-312 |
| **Preserve Signatures** | copier-coller la liste d'arguments ; ne pas changer les signatures pendant un cassage de dépendance | 312-314 |
| **Lean on the Compiler** | provoquer des erreurs de compilation pour trouver les usages — **sauf** si l'héritage masque l'oubli | 315-316 |

> « Lean on the Compiler is a powerful technique, but you have to know what its limits are; if you don't, you can end up making some serious mistakes. » (p. 316)

Et une exigence qui n'est pas une préférence : « I insist that you pair when you use the dependency-breaking techniques I've described in this book » (p. 317). Si le binôme n'est pas disponible, l'agent doit le **signaler** et réduire le pas.

## 9. Le catalogue en un coup d'œil

24 techniques, groupées par problème. Le détail (mécanique, enabling point, risque) est dans `06`.

| Problème | Techniques |
|---|---|
| **Paramètres** | `Adapt Parameter` (326), `Primitivize Parameter` (385) |
| **Création d'objets** | `Parameterize Constructor` (379), `Parameterize Method` (383), `Extract and Override Factory Method` (350), `Extract and Override Getter` (352), `Supersede Instance Variable` (404) |
| **Méthodes et classes** | `Extract Interface` (362), `Extract Implementer` (356), `Subclass and Override Method` (401), `Extract and Override Call` (348), `Expose Static Method` (345), `Break Out Method Object` (330), `Pull Up Feature` (388), `Push Down Dependency` (392) |
| **Statiques, globals, singletons** | `Encapsulate Global References` (339), `Replace Global Reference with Getter` (399), `Introduce Static Setter` (372), `Introduce Instance Delegator` (369) |
| **Langages et build** | `Definition Completion` (337), `Link Substitution` (377), `Replace Function with Function Pointer` (396), `Template Redefinition` (408), `Text Redefinition` (412) |

**Ordre de préférence des seams** (p. 44) : seam d'objet d'abord, puis link, puis prétraitement. « Object seams are pretty much the most useful seams available in object-oriented programming languages » (p. 40).

## 10. Ce que le skill refuse

- **« Je refactore d'abord, j'écrirai les tests après. »** — En legacy, c'est le dilemme, pas une solution. Si l'on ne peut pas tester, on utilise une technique conservatrice du catalogue, pas un refactoring libre.
- **« J'ai ajouté la méthode testée, donc la fonctionnalité est testée. »** — L'appel n'est pas couvert (p. 59).
- **« Je supprime la ligne pour tester, je la remets après. »** — Le code de test et le code livré doivent être identiques (p. 31).
- **« J'ai trouvé le seam »** (sans enabling point) — Non : il manque l'endroit où l'on choisit le comportement (p. 36).
- **« Je passe `null` en production, ça marche. »** — `Pass Null` est une technique de test (p. 111).
- **« Le compilateur a trouvé tous les usages. »** — Faux avec l'héritage (p. 316).
- **« Ce refactoring de cassage est sûr, il préserve le comportement. »** — Il est fait **sans tests** : « not completely safe » (p. 325).
- **« J'adapte le test pour qu'il passe. »** — Interdit ; un characterization test documente, il ne s'ajuste pas (p. 188).
- **« Je corrige tous les bugs que je trouve en route. »** — « we'll never finish » (p. 186). On note, on marque, on escalade.
- **« Je nettoie le design pendant que je casse la dépendance. »** — C'est l'erreur racontée p. 313 : erreurs trouvées tard, sans tests.
- **« Le test passe, donc la branche est couverte. »** — Il peut passer par un autre chemin (p. 192).

## 11. Checklist de revue d'un changement en legacy

- [ ] Le diff nomme-t-il **ce qui est préservé** et **ce qui change** ?
- [ ] Un test échoue-t-il si l'on casse le comportement prétendument préservé ?
- [ ] Le test exerce-t-il **le chemin** du changement, ou peut-il passer autrement ?
- [ ] Les tests sont-ils **rapides** et **locaux** (pas de base, réseau, disque, configuration) ?
- [ ] Le changement est-il **une seule chose** (pas de renommage + déplacement + ajout) ?
- [ ] Les signatures ont-elles été **préservées** pendant le cassage de dépendance ?
- [ ] Le seam utilisé a-t-il un **enabling point** nommé ?
- [ ] La technique du catalogue est-elle **la plus petite** qui débloque, et non la plus belle ?
- [ ] Les `protected`, setters de test et méthodes statiques sont-ils **justifiés** et **à rembourser** ?
- [ ] Aucun `null` de test n'a-t-il fui en production ?
- [ ] Les bugs découverts sont-ils **notés et escaladés**, pas corrigés en silence ?
- [ ] Le binôme ou la seconde paire a-t-il relu l'édition sans filet (p. 317) ?

## 12. Format de réponse attendu

Quand tu appliques ce skill, montre :

1. **Le point de changement** : fichier, lignes, ce qui doit changer.
2. **Ce qui est préservé** et **comment on le prouve** (test existant, characterization à écrire, ou absence assumée).
3. **Le blocage** : instanciation, exécution, observation, ou absence de point de test — nommé parmi les quatre problèmes de p. 105.
4. **La technique choisie**, nommée, avec sa page et son enabling point, et pourquoi elle plutôt qu'une autre.
5. **Les tests écrits** : comportement réel observé, cas extrêmes, vérification que le chemin est exercé.
6. **Le diff** : une seule chose, signatures préservées, code de test séparé du code de production.
7. **Ce qui reste laid**, et pourquoi c'est acceptable maintenant : `protected` de test, méthode statique de transit, wrapper, build séparé.
8. **Ce qui n'a pas été fait** : bugs notés, refactorings reportés, dépendances non cassées, limites rencontrées.

Si une étape ne peut pas être faite — pas de point d'interception, pas de seam, pas de binôme, technique qui ne préserve pas les signatures —, l'écrire explicitement plutôt que de la sauter.

## 13. Limites à énoncer

| Limite | Conséquence pratique |
|---|---|
| **Pas de stratégie de migration** | Le livre traite le changement local, pas la sortie d'un système : rien sur le strangler pattern ni les feature flags. |
| **Pas de métrique** | Pas de couverture cible ni de seuil ; Feathers raisonne en minutes de feedback (p. 11-13). |
| **Exemples datés** | Java, C++ et C# de 2004, APIs disparues. Ils illustrent un raisonnement, ils ne se copient pas. |
| **Pas de réponse sur l'E2E** | Les tests système sont laissés à d'autres ; le compromis est explicite (p. 14), pas résolu. |
| **Pas de méthode pour comprendre le domaine** | Comprendre le code est un préalable (ch. 16-17), pas un savoir-faire guidé. |
| **Aucune garantie** | Les techniques du catalogue sont des refactorings **faits sans tests** (p. 325). |
| **Pas de mutation testing** | La vérification de couverture sert à trouver du code non exercé (p. 11-13), pas à mesurer la sensibilité des assertions ; le livre ne traite pas les mutants. Trou nommé du kit. |
