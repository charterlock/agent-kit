# Legacy Code — carte de lecture

Référence de travail pour les agents qui doivent **modifier du code existant sans tests** : comprendre ce qu'on risque, poser un filet, casser une dépendance, écrire le test qui manque, puis changer.

**Source** : Michael C. Feathers, *Working Effectively with Legacy Code*, Prentice Hall, 2004. PDF de **458 pages**, texte extractible. Les numéros cités (`p. 18`) renvoient à la **page imprimée** ; **la page imprimée vaut la page PDF moins 23** (PDF 26 = p. 3). La pagination imprimée est présente dans les en-têtes courants.

**Thèse du livre** : « To me, legacy code is simply code without tests » (p. xvi). Ce n'est pas une définition par l'âge, l'auteur ou la laideur : c'est une définition par ce qui manque pour changer sans peur. Le corollaire est inconfortable — un code propre et bien structuré reste du legacy s'il n'a pas de tests (p. xvi).

## Ce que ce kit contient

| Fichier | Chapitres | Contenu | Pages |
|---|---|---|---|
| `01-changing-software.md` | 1-2 | Les quatre raisons de changer, ce qui change et ce qui est préservé, Edit and Pray vs Cover and Modify, ce qu'est un test unitaire, le Legacy Code Change Algorithm | 3-20 |
| `02-sensing-separation-seams.md` | 3-4 | Sensing et separation, fake objects, définition d'un seam, enabling point, seams de prétraitement, de link et d'objet | 21-44 |
| `03-sprout-wrap-safe-editing.md` | 6, 23 | Sprout Method/Class, Wrap Method/Class, hyperaware editing, single-goal editing, Preserve Signatures, Lean on the Compiler | 57-76, 309-318 |
| `04-getting-into-harness.md` | 9-10 | Sept cas de classe impossible à instancier, trois cas de méthode impossible à exécuter, et la technique de sortie pour chacun | 105-150 |
| `05-effects-and-characterization.md` | 11-13 | Effect sketches, propagation des effets, interception points, pinch points, characterization tests, targeted testing | 151-196 |
| `06-dependency-breaking-catalog.md` | 25 | Les 24 techniques du catalogue, classées par problème, avec leur mécanisme, leur enabling point et leur risque | 325-414 |
| `07-quick-reference.md` | 1-25 | Synthèse écrite par le kit, **pas un chapitre** : questions avant de toucher, choix Sprout/Wrap, édition sans filet, catalogue en un coup d'œil, refus, checklist, limites. Chargée à la demande par le skill `legacy-code` | — |

## Les chapitres non distillés, et pourquoi

Le livre compte 24 chapitres. Cette tranche en couvre douze, plus le catalogue. Les autres ne sont pas perdus : ils sont **hors du périmètre opérationnel** de ce skill, et voici la raison de chacun.

| Chapitres | Pages | Pourquoi ils ne sont pas ici |
|---|---|---|
| 5. Tools | 45-54 | Outillage de 2004 : IDE, JUnit, FIT, outils de refactoring par langage. Tout a changé ; les principes sont dans `01` et `03`. |
| 7. It Takes Forever to Make a Change | 77-86 | Lag time de build, découpage des dépendances de compilation. Utile mais très lié aux builds C++ de l'époque. |
| 8. How Do I Add a Feature? | 87-104 | TDD et *programming by difference*. Renvoyé à `tdd-by-example` et `outside-in-tdd`, qui couvrent le cycle mieux que ce chapitre. |
| 14-15. Libraries, API calls | 197-208 | Deux chapitres courts : wrapper fin autour d'une API tierce, *Skin and Wrap the API*. Résumés dans `04` (§ 11). |
| 16-18. Comprendre, structurer, tests | 209-214, 215-226, 227-230 | Notes, sketching, naked CRC, conversation scrutiny, rangement des tests. Ce sont des techniques de découverte, pas de changement sûr. |
| 19. My Project Is Not Object Oriented | 231-244 | Procédural vers objet, cas C. Recoupe le catalogue de `06` pour les langages sans objet. |
| 20-22. Grosses classes, méthodes monstres | 245-308 | Extract Class, méthodes de 500 lignes, refactoring manuel. Renvoyé à `refactoring`, qui possède les mechanics. |
| 24. We Feel Overwhelmed | 319-322 | Chapitre de motivation. Rien d'opératoire, et le ton ne survit pas à un digest. |
| Appendice. Refactoring | 415-420 | `Extract Method` pas à pas, déjà couvert par `refactoring`. |
| Glossaire | 421 | Définitions courtes, redonnées ici quand elles servent. |

## Où chercher quoi

| Question concrète | Fichier | Page |
|---|---|---|
| « Ce code est-il du legacy ? » | `00` | xvi |
| « Qu'est-ce que je risque en changeant ça ? » | `01` | 7-8 |
| « Comment savoir que je n'ai rien cassé ? » | `01`, `05` | 10-14, 185-196 |
| « Par où commencer une modification ? » | `01` | 18-20 |
| « Je ne peux pas instancier cette classe dans un test » | `02`, `04` | 21-25, 105-136 |
| « Je ne peux pas exécuter cette méthode dans un test » | `04` | 137-150 |
| « Où est la couture que je peux exploiter ? » | `02` | 29-44 |
| « Qu'est-ce qu'un enabling point ? » | `02` | 36 |
| « Je dois livrer aujourd'hui, je n'ai pas le temps » | `03` | 57-76 |
| « Comment ajouter du code testé dans une méthode non testée ? » | `03` | 59-75 |
| « Quels tests écrire quand je ne sais pas quoi tester ? » | `05` | 185-196 |
| « Quelles méthodes dois-je tester ? » | `05` | 151-171 |
| « Plusieurs classes changent ensemble, dois-je toutes les mettre sous test ? » | `05` | 173-184 |
| « Comment casser cette dépendance précise ? » | `06` | 325-414 |
| « Comment faire un changement sans rien casser du tout ? » | `03` | 309-318 |

## Quatre parcours de lecture

**Agent qui doit livrer un correctif dans l'heure** — `03` (Sprout/Wrap, Preserve Signatures, Lean on the Compiler) puis `06` (la technique qui correspond à la dépendance bloquante). C'est le parcours d'urgence : il ajoute du code testé, il ne prétend pas sauver l'existant.

**Agent qui doit poser un filet avant de toucher** — `01` (l'algorithme en cinq étapes), `05` (effects, characterization), puis `04` si la classe résiste. C'est le parcours propre.

**Agent qui relit du code legacy** — `01` (la définition, les trois questions), `05` (§ 5-7 : pinch points et characterization), `02` (§ 3-4 : seams et enabling points). Il ne refactore pas : il nomme ce qui manque.

**Agent qui doit choisir une technique** — `06` seul. Le catalogue est autonome, avec un guide de sélection en tête.

## Ce que le livre répète

1. **Sans test, on ne sait pas qu'on a préservé le comportement.** « Preserving existing behavior is one of the largest challenges in software development » (p. 7). Le livre entier est une réponse à cette phrase.
2. **Il faut trois choses, pas une** : savoir ce qu'on change, savoir qu'on l'a bien changé, savoir qu'on n'a rien cassé d'autre (p. 8). Un agent qui ne répond qu'à la première question improvise.
3. **Le test local bat le test système.** « Do you want your feedback in a minute or overnight? » (p. 11). Un test qui prend une nuit ne sert pas à changer.
4. **Une dépendance est le plus souvent ce qui empêche de tester** (p. 16). Casser une dépendance n'est pas un péché de design : c'est une incision, et la cicatrice se referme quand les tests sont là (p. 18).
5. **Il y a un seam partout où le comportement peut changer sans éditer l'endroit** (p. 31). Trouver le seam, c'est trouver l'enabling point — l'endroit où l'on décide quelle implémentation tourne (p. 36).
6. **Le changement se fait par petits pas prouvés.** « Programming is the art of doing one thing at a time » (p. 312). Un diff qui fait trois choses n'est pas relisible.
7. **Les techniques du catalogue ne rendent pas le design meilleur** (p. 325). Elles rendent le code testable. Le design vient après, avec des tests.

## Ce que le livre ne donne pas

- **Aucune stratégie de migration.** Le livre traite le changement local, pas la sortie d'un système. Rien sur le strangler pattern, les feature flags, la coexistence de deux systèmes.
- **Aucune métrique.** Pas de couverture cible, pas de seuil, pas de tableau de bord. Feathers raisonne en minutes de feedback, pas en pourcentage.
- **Aucun code réutilisable.** Les exemples sont Java, C++ et C# de 2004, avec des APIs qui n'existent plus. Ils illustrent un raisonnement ; ils ne se copient pas.
- **Aucune réponse sur les tests de bout en bout.** Le livre recommande les tests locaux et laisse les tests système à d'autres. Le compromis est explicite (p. 14), pas résolu.
- **Aucune méthode pour comprendre un domaine.** Comprendre le code est traité comme un préalable (ch. 16-17), pas comme un savoir-faire guidé.
- **Aucune garantie.** Feathers répète que les techniques du catalogue sont des refactorings **faits sans tests** : « This doesn't mean that they are completely safe » (p. 325).

## Provenance

PDF de 458 pages, texte extractible, pagination imprimée présente dans les en-têtes. **Page imprimée = page PDF − 23**, contrôlé sur dix repères : p. 3 (ch. 1), 21 (ch. 3), 29 (ch. 4), 57 (ch. 6), 105 (ch. 9), 137 (ch. 10), 151 (ch. 11), 185 (ch. 13), 309 (ch. 23), 325 (ch. 25) — tous concordants.

Deux particularités du fichier : la page 318 est blanche dans l'édition (« This page intentionally left blank »), et la couverture porte un ex-libris numérisé (« From the Library of Brian Watterson ») retiré à l'extraction. Aucune lacune de texte détectée sur les chapitres distillés.

Le fichier conservé est la version de 3,3 Mo : deux autres dépôts hébergent le même livre, avec des octets différents mais un texte identique au caractère près (voir `README.md`, § « Dépôts de sources explorés »).
