# Clean Code — carte de lecture

Référence de travail pour les agents qui **écrivent ou relisent du code au niveau de l'unité** : noms, fonctions, commentaires, formatage, classes, tests, gestion d'erreurs, concurrence. L'architecture et les frontières entre composants relèvent de `docs/agent-kit/clean-architecture/` ; la mécanique des transformations relève de `docs/agent-kit/refactoring/`.

**Source** : Robert C. Martin, *Clean Code: A Handbook of Agile Software Craftsmanship*, Prentice Hall, 2008. PDF de **462 pages**, texte extractible.

**Pagination** : le PDF n'affiche pas de folio imprimé continu, mais chaque page du corps porte son numéro. La correspondance est **page imprimée = page PDF − 31** (la page imprimée 1 est la page PDF 32). Les pages liminaires sont en chiffres romains. Toutes les références (`p. 34`) renvoient à la **page imprimée**, jamais à la page PDF.

## Ce que ce kit contient

| Fichier | Chapitres | Contenu | Pages |
|---|---|---|---|
| `01-clean-code.md` | 1 | Pourquoi le code ne disparaît pas, coût du désordre, définitions du code propre, Boy Scout Rule | 1-16 |
| `02-names-and-functions.md` | 2-3 | Nommage, fonctions petites, niveau d'abstraction, arguments, effets de bord, exceptions | 17-52 |
| `03-comments-and-formatting.md` | 4-5 | Bons et mauvais commentaires, formatage vertical et horizontal, règles d'équipe | 53-92 |
| `04-objects-errors-boundaries.md` | 6-8 | Objets vs structures de données, Demeter, exceptions, `null`, frontières tierces | 93-120 |
| `05-tests-and-classes.md` | 9-10 | Trois lois du TDD, F.I.R.S.T., tests propres, classes petites, cohésion, SRP | 121-152 |
| `06-systems-emergence-concurrency.md` | 11-13 | Construction vs usage, DI, AOP, design émergent, concurrence | 153-192 |
| `07-case-studies.md` | 14-16 | `Args`, JUnit, `SerialDate` : trois raffinements successifs | 193-284 |
| `08-smells-and-heuristics.md` | 17 | Catalogue complet des 66 smells et heuristiques (C, E, F, G, J, N, T) | 285-316 |
| `09-appendices.md` | A-C, épilogue | Concurrence avancée, listing `SerialDate`, table de renvois, professionnalisme | 317-412 |
| `10-quick-reference.md` | 2-17 | Synthèse écrite par le kit, **pas un chapitre** : tables de noms, commentaires, tests et classes, checklist, refus et limites. Chargée à la demande par le skill `clean-code` | — |

## Les chapitres et ce qu'ils règlent

| Ch. | Titre | Question à laquelle il répond | Page |
|---|---|---|---|
| 1 | Clean Code | Pourquoi le désordre coûte-t-il plus cher que le bug ? | 1 |
| 2 | Meaningful Names | Que doit dire un nom, et à qui ? | 17 |
| 3 | Functions | Quand une fonction en fait-elle trop ? | 31 |
| 4 | Comments | Quand un commentaire est-il un aveu d'échec ? | 53 |
| 5 | Formatting | Le style est-il une affaire personnelle ou d'équipe ? | 75 |
| 6 | Objects and Data Structures | Faut-il exposer des données ou des comportements ? | 93 |
| 7 | Error Handling | Où placer le traitement d'erreur sans noyer le flux normal ? | 103 |
| 8 | Boundaries | Comment isoler le code tiers et le code qui n'existe pas encore ? | 113 |
| 9 | Unit Tests | Pourquoi les tests sales sont-ils pires que pas de tests ? | 121 |
| 10 | Classes | Qu'est-ce qu'une classe « petite » ? | 135 |
| 11 | Systems | Où construire le système, et où l'utiliser ? | 153 |
| 12 | Emergence | Quelles quatre règles suffisent à faire émerger un bon design ? | 171 |
| 13 | Concurrency | Pourquoi la concurrence est-elle un sujet séparé, et si difficile ? | 177 |
| 14 | Successive Refinement | Comment raffiner un programme sale, étape par étape ? | 193 |
| 15 | JUnit Internals | Que révèle la relecture d'un code de qualité ? | 251 |
| 16 | Refactoring SerialDate | Comment nettoyer une bibliothèque existante sans la réécrire ? | 267 |
| 17 | Smells and Heuristics | À quoi ressemble un catalogue de signaux de revue ? | 285 |
| A | Concurrency II | Comment raisonner sur les chemins d'exécution et le deadlock ? | 317 |
| B | `org.jfree.date.SerialDate` | À quoi ressemble le listing complet d'une classe révisée ? | 349 |
| C | Cross References of Heuristics | Où chaque heuristique est-elle démontrée dans le livre ? | 409 |
| — | Epilogue | Que reste-t-il quand les techniques sont oubliées ? | 411 |

### Chapitres signés

Martin n'écrit pas seul. Les chapitres attribués changent de ton et de méthode ; il faut le savoir avant de généraliser une règle.

| Ch. | Auteur | Page |
|---|---|---|
| 2 | Tim Ottinger | 17 |
| 7 | Michael Feathers | 103 |
| 8 | James Grenning | 113 |
| 10 | Robert C. Martin, avec Jeff Langr | 135 |
| 11 | Kevin Dean Wampler | 153 |
| 12 | Jeff Langr | 171 |
| 13 | Brett L. Schuchert | 177 |
| A | Brett L. Schuchert | 317 |

## Où chercher quoi

| Question concrète | Fichier | Page |
|---|---|---|
| « Pourquoi ce code est-il devenu impossible à modifier ? » | `01` | 3-6 |
| « Qu'est-ce que du code propre, au fond ? » | `01` | 7-12 |
| « Quel nom donner à cette variable, cette classe, cette fonction ? » | `02` | 17-30 |
| « Cette fonction est-elle trop longue ? Combien d'arguments ? » | `02` | 31-52 |
| « Ce commentaire est-il utile ou nuisible ? » | `03` | 53-74 |
| « Comment formater un fichier, une classe, une ligne ? » | `03` | 75-92 |
| « Données ou objets ? Pourquoi `getB().getC()` est-il suspect ? » | `04` | 93-102 |
| « Exception, code d'erreur, `null` : que renvoyer ? » | `04` | 103-112 |
| « Comment isoler une API tierce ou du code non écrit ? » | `04` | 113-120 |
| « Quelles sont les trois lois du TDD ? » | `05` | 121-133 |
| « Cette classe est-elle trop grosse ? Comment la découper ? » | `05` | 135-152 |
| « Où mettre le `main`, les factories, l'injection de dépendances ? » | `06` | 153-170 |
| « Quelles sont les quatre règles du design simple ? » | `06` | 171-176 |
| « Comment écrire et tester du code concurrent ? » | `06`, `09` | 177-192, 317-348 |
| « Comment raffiner un code sale sans le réécrire ? » | `07` | 193-284 |
| « Quel est le nom de ce smell ? Que dit la règle ? » | `08` | 285-316 |
| « Où cette heuristique est-elle expliquée ? » | `09` | 409-410 |

## Quatre parcours de lecture

**Agent qui écrit du code neuf** — `02` (noms et fonctions), `03` (commentaires et formatage), `04` (objets et erreurs), `05` (classes), puis `06` ch. 12 (émergence). Terminer par `08` comme grille de relecture.

**Agent qui relit ou refactore du code existant** — `08` d'abord, pour nommer le symptôme ; puis le chapitre du `01` à `06` qui le traite ; puis `07` pour la méthode de raffinement. La mécanique des transformations est dans `docs/agent-kit/refactoring/`.

**Agent qui diagnostique un dépôt inconnu** — `01` (coût et attitude), `08` (catalogue), `05` (tests), puis `09` annexe C pour retrouver la démonstration d'une heuristique.

**Agent qui touche à la concurrence** — `06` ch. 13 pour les principes, `09` annexe A pour les chemins d'exécution, le verrouillage et le deadlock. Ne pas s'arrêter au chapitre 13 : il annonce explicitement que l'annexe contient le traitement technique.

## Ce que le livre répète

1. **Le code est le détail des exigences** : « code represents the details of the requirements » (p. 2). Les modèles et les DSL ne le suppriment pas ; ils le déplacent.
2. **La loi de LeBlanc** : « Later equals never » (p. 4). Le nettoyage différé n'a pas de date.
3. **La propreté est une affaire de soin et de lecteur** : le code est lu dix fois plus qu'il n'est écrit (p. 13-14) ; le Boy Scout Rule demande de laisser le module plus propre qu'on ne l'a trouvé (p. 14).
4. **Petites unités, un seul niveau d'abstraction** : fonctions courtes (p. 34), classes petites (p. 136), une chose par fonction (p. 35), descente d'un seul niveau (p. 37, 304).
5. **La duplication est l'ennemi principal** : DRY (p. 48), duplication comme smell n° 1 de Fowler (p. 289), et règle d'émergence (p. 173).
6. **Les tests rendent le changement possible** : « Tests enable the -ilities » (p. 124) ; sans tests, pas de refactoring sûr.
7. **Les erreurs sont une partie du design** : exceptions plutôt que codes (p. 46, 104), contexte dans l'exception (p. 107), pas de `null` en retour ni en argument (p. 110-111).
8. **La concurrence n'est pas gratuite** : elle ajoute des chemins d'exécution, des interblocages et des échecs non reproductibles (p. 178-180) ; elle exige des principes et des tests dédiés.

## Ce que le livre ne donne pas

- **Aucune mesure empirique.** Les seuils (taille des fonctions, des classes, des fichiers, largeur des lignes) viennent de l'expérience de l'auteur et de sept projets observés (p. 76), pas d'une étude contrôlée. Le livre le concède pour la figure 5-1.
- **Aucune méthode de migration à grande échelle.** Le chapitre 16 nettoie une bibliothèque de taille moyenne ; rien sur un monolithe, une base de données ou une API publiée.
- **Aucune définition opérationnelle de « assez propre ».** Chaque étude de cas s'arrête par décision de l'auteur, pas par seuil atteint.
- **Des règles qui se contredisent parfois** : « one assert per test » vs « single concept per test » (p. 130-132) ; préférer le polymorphisme au `switch` (p. 37-39, 299) tout en reconnaissant des `switch` légitimes ; les commentaires sont à la fois utiles (p. 55-59) et un aveu (p. 54).
- **Un code daté.** Java 5, JUnit 3/4, log4j 1.x, EJB2, AOP par proxies : les exemples illustrent un raisonnement, ils ne se copient pas. Les listings ont parfois perdu leurs accolades ou leur indentation à l'extraction.
- **Rien sur la sécurité, les performances mesurées, les systèmes distribués, la cohérence des données.** La concurrence est traitée au niveau du thread et du verrou, pas de la transaction distribuée.
- **Un ton prescriptif assumé.** Martin parle de faute professionnelle et de fierté ; le livre ne prétend pas être neutre, et certaines affirmations relèvent de la conviction.

## Provenance

PDF de 462 pages, texte extractible, sans folio imprimé continu. Les figures sont des images et n'apparaissent pas dans l'extraction : les digests le signalent et ne décrivent que ce que la prose en dit. Les listings de code sont parfois dégradés (accolades déplacées, indentation perdue, lignes coupées) ; chaque fichier signale les cas rencontrés.

Aucun texte intégral n'est reproduit. Les citations sont courtes, attribuées et paginées. La source reste hors du dépôt.
