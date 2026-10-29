# Refactoring — carte de lecture

Référence de travail pour les agents qui doivent **modifier du code existant sans en changer le comportement observable**.

**Source** : Martin Fowler, avec Kent Beck, John Brant, William Opdyke et Don Roberts, *Refactoring: Improving the Design of Existing Code*, Addison-Wesley, 1999. Le fichier utilisé est un PDF de **337 pages**, numérisé et non paginé comme l'édition imprimée (page de garde : « Another stupid release 2002J »).

**Conséquences de lecture, à ne jamais oublier** :

1. Les numéros de page cités (`p. 90`) renvoient à **ce** fichier, pas à l'édition Addison-Wesley. Les renvois internes du livre (« see page 61 ») utilisent la pagination imprimée et sont donc **décalés** ; se fier aux titres.
2. Les **listings Java sont dégradés par l'OCR** : accolades manquantes, concaténations coupées, fragments déplacés, lignes dupliquées. La prose, les noms de méthodes et les mechanics sont lisibles ; le code n'est **pas recopiable tel quel**. Les passages irrécupérables sont signalés `[texte illisible]`.
3. Le livre contient de **vraies erreurs de code** (voir `01-principles.md` § errata) : `setCustomer` utilisant le champ au lieu du paramètre (p. 143), `int` au lieu de `double` dans l'exemple d'ouverture (p. 20), etc. Ne pas les reproduire.
4. Les erreurs, impasses et désaccords entre auteurs sont **conservés** : ce sont des données de méthode. Le chapitre 13 (Opdyke) et le chapitre 14 (Roberts & Brant) se contredisent explicitement sur le degré de sûreté requis.

## Ce que ce kit contient

| Fichier | Contenu | Pages |
|---|---|---|
| `01-principles.md` | Définitions, deux chapeaux, pourquoi/quand refactorer, Rule of Three, indirection, limites, design, performance, histoire | 46-62 |
| `02-first-example.md` | L'exemple du vidéo-club pas à pas : les 16 refactorings appliqués, l'échec de l'héritage, le passage à State | 13-45 |
| `03-smells.md` | Les 22 bad smells : définition, ce qu'ils signalent, refactorings associés, tableau de triage | 63-72 |
| `04-catalog-composing-moving.md` | Ch. 6-7 : méthodes, déplacement de responsabilités (17 refactorings) | 89-137 |
| `05-catalog-data-conditions.md` | Ch. 8-9 : organisation des données, conditionnelles (24 refactorings) | 138-219 |
| `06-catalog-calls-generalization.md` | Ch. 10-11 : appels de méthodes, généralisation (27 refactorings) | 220-292 |
| `07-big-refactorings-and-tools.md` | Ch. 12-15 : grands refactorings, réalité industrielle, outils, rythme | 293-337 |
| `08-glossary.md` | Lexique anglais → français, avec la page de définition | — |

Le kit opérationnel correspondant est le skill `refactoring` (`.opencode/skill/refactoring/SKILL.md`).

## La structure du livre

| Partie | Contenu | Pages | À quoi elle sert |
|---|---|---|---|
| Ch. 1 | Un exemple complet, puis les principes | 13-45 | Voir le **rythme** avant la théorie |
| Ch. 2 | Principles in Refactoring | 46-62 | Savoir pourquoi, quand, et surtout quand **ne pas** |
| Ch. 3 | Bad Smells in Code | 63-72 | Diagnostiquer avant d'opérer |
| Ch. 4 | Building Tests | 73-84 | Construire le filet de sécurité |
| Ch. 5 | Toward a Catalog | 85-88 | Lire une fiche de refactoring |
| Ch. 6-11 | Le catalogue | 89-292 | Appliquer un refactoring nommé |
| Ch. 12 | Big Refactorings | 293-310 | Conduire un chantier de plusieurs semaines |
| Ch. 13 | Refactoring, Reuse, and Reality (Opdyke) | 311-327 | Comprendre les résistances et le coût réel |
| Ch. 14 | Refactoring Tools (Roberts & Brant) | 328-332 | Savoir ce qu'un outil peut et ne peut pas garantir |
| Ch. 15 | Putting It All Together (Beck) | 333-335 | Apprendre le **rythme**, pas seulement les notes |

## Où chercher quoi

| Question concrète | Fichier |
|---|---|
| « Ce code sent mauvais : par où commencer ? » | `03-smells.md` (tableau de triage) |
| « Ai-je le droit de refactorer maintenant ? » | `01-principles.md` § quand refactorer / quand s'abstenir |
| « Comment découper cette méthode trop longue ? » | `04` § Extract Method, `05` § Decompose Conditional |
| « Où doit vivre cette méthode ? » | `04` § Move Method, `03` § Feature Envy |
| « Faut-il un héritage ou une délégation ? » | `06` § Extract Superclass / Replace Inheritance with Delegation |
| « Comment remplacer ce `switch` ? » | `05` § Replace Type Code… et Replace Conditional with Polymorphism |
| « Ce refactoring est-il sûr ? » | `01` § problèmes, `07` § sûreté, skill § règles dures |
| « Combien de temps ça prend ? » | `07` § big refactorings, `01` § dette |
| « Mon collègue ne comprend pas ce que je fais » | `07` § ch. 15 (duets), `01` § revue de code |

## Trois parcours de lecture

**Agent qui doit ajouter une fonctionnalité dans du code existant** — `01` § deux chapeaux et quand refactorer, `03` pour diagnostiquer, puis la fiche du catalogue concerné. Lire `02` une fois pour voir le rythme réel.

**Agent qui doit nettoyer un module sans changer son comportement** — `01` § tests et limites, `03`, puis `04` à `06` selon la zone. Terminer par `07` § ch. 15 (savoir s'arrêter).

**Agent qui relit une proposition de refactoring** — `01` § quand ne pas refactorer et § performance, `03`, `07` § sûreté et outils. Vérifier qu'aucune fonctionnalité n'a été ajoutée sous couvert de refactoring.

## Les cinq idées que le livre répète

1. **Le comportement observable ne change pas.** « Refactoring (noun): a change made to the internal structure of software to make it easier to understand and cheaper to modify without changing its observable behavior » (p. 46). Un refactoring qui change un résultat, une API publique ou un test n'en est plus un.
2. **Le rythme, pas les notes.** « The most important lesson from this example is the rhythm of refactoring: test, small change, test, small change, test, small change » (p. 45). Et : « It is the rhythm that makes for refactoring, not the individual notes » (p. 333).
3. **Refactorer d'abord pour ajouter ensuite.** « When you find you have to add a feature to a program, and the program's code is not structured in a convenient way to add the feature, first refactor the program to make it easy to add the feature, then add the feature » (p. 17).
4. **Pas de créneau dédié.** « Refactoring is something you do all the time in little bursts. You don't decide to refactor, you refactor because you want to do something else » (p. 49). Corollaire : « A big refactoring is a recipe for disaster » (p. 335) — sauf grignotage guidé par un besoin.
5. **Le refactoring n'est pas une garantie.** « Refactoring is a means rather than an end » (p. 320). Il ne remplace ni les tests, ni le design initial, ni la mesure de performance.

## Ce que le livre ne donne pas

- **Aucun seuil objectif pour les smells.** « No set of metrics rivals informed human intuition » (p. 63) ; le lecteur doit calibrer ses propres seuils.
- **Aucune règle pour choisir entre réécrire et refactorer.** « I admit that I don't really have good guidelines for it » (p. 56) ; seul signe net : le code ne fonctionne pas.
- **Aucune procédure pour la concurrence ni le distribué.** Les mechanics sont écrites pour le **mono-processus** ; en distribué, « there are different refactorings for those flavors of programming, but those are topics for another book » (p. 87).
- **Aucune garantie de préservation totale du comportement.** « Total preservation of behavior is impossible to achieve » (p. 331) ; les outils sont « reasonably accurate » (p. 331), pas prouvés.
- **Aucune recette pour les grands refactorings.** « the steps aren't nearly as carefully spelled out » (p. 293) ; les exemples sont des croquis, parfois interrompus.
- **Aucun critère de choix entre State et Strategy.** « State and strategy are very similar, so the refactoring is the same whichever you use, and it doesn't really matter » (p. 184), malgré l'hésitation reconnue du chapitre 1 (p. 38-39).
- **Aucun catalogue exhaustif.** « This catalog is by no means comprehensive or watertight » (p. 85) ; les patterns du Gang of Four ne sont pas tous couverts (p. 88).

Un agent qui applique ce livre doit donc **nommer le refactoring, énoncer pourquoi, vérifier le filet de tests, et s'arrêter** quand il ne peut plus prouver la préservation du comportement. S'il ne peut pas le prouver, il ne refactore pas : il propose, ou il écrit un test d'abord.
