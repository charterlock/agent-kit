# Legacy Code — référence rapide

Synthèse écrite par le kit à partir du livre de Feathers. **Ce n'est pas un chapitre du livre** : les pages citées (`p. 59`) suivent la pagination des autres fichiers de ce dossier (voir `00-index.md`).

Le skill `legacy-code` charge ce fichier à la demande : il porte le détail (quatre questions avant de toucher, choix Sprout/Wrap, éditer sans filet, catalogue des 24 techniques, refus complets, checklist, limites). La numérotation des sections est celle de l'ancien `SKILL.md` (le skill actuel est renuméroté) ; les règles dures, l'algorithme, l'arbre de décision, la caractérisation et le format de réponse restent dans le skill, sous forme condensée.

## 2. Avant de toucher : quatre questions

| Question | Si la réponse est non |
|---|---|
| Puis-je nommer ce qui est **préservé** par mon changement ? | Lire `01-changing-software.md` § 2 ; sans cela, le risque est maximal. |
| Ai-je un **point d'interception** où l'effet est détectable ? | Faire un croquis d'effets (`05` § 1) ou chercher un pinch point (`05` § 5). |
| Puis-je **instancier** la classe et **exécuter** la méthode dans un harnais ? | Passer par `04` (cas) puis `06` (technique). |
| Suis-je en train d'**ajouter** du comportement ou d'en **changer** ? | Si les deux : séparer. Un ajout se fait en code neuf testé (`03`). |

**Quand ne pas toucher** : quand on ne peut pas nommer l'effet, quand aucun test ne peut être écrit dans le temps disponible, et qu'aucune technique du catalogue ne s'applique sans risque. Dans ce cas, le livrable est un **rapport de blocage**, pas un pari silencieux.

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

## 13. Limites à énoncer

| Limite | Conséquence pratique |
|---|---|
| **Pas de stratégie de migration** | Le livre traite le changement local, pas la sortie d'un système : rien sur le strangler pattern ni les feature flags. |
| **Pas de métrique** | Pas de couverture cible ni de seuil ; Feathers raisonne en minutes de feedback (p. 11-13). |
| **Exemples datés** | Java, C++ et C# de 2004, APIs disparues. Ils illustrent un raisonnement, ils ne se copient pas. |
| **Pas de réponse sur l'E2E** | Les tests système sont laissés à d'autres ; le compromis est explicite (p. 14), pas résolu. |
| **Pas de méthode pour comprendre le domaine** | Comprendre le code est un préalable (ch. 16-17), pas un savoir-faire guidé. |
| **Aucune garantie** | Les techniques du catalogue sont des refactorings **faits sans tests** (p. 325). |
| **Pas de mutation testing** | La vérification de couverture sert à trouver du code non exercé (p. 11-13), pas à mesurer la sensibilité des assertions ; c'est le rôle de `mutation-testing`. |
