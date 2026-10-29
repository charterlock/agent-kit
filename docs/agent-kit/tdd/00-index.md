# TDD — carte de lecture

Référence de travail pour les agents qui écrivent du code piloté par les tests.

**Source** : Kent Beck, *Test-Driven Development: By Example*, manuscrit de révision daté du 8 mars 2002 (« Copyright © 2002 Kent Beck, All Rights Reserved 3/8/02 »). Le fichier utilisé fait **137 pages** et se présente comme un manuscrit non finalisé : notes aux relecteurs, listes de travail de l'auteur, placeholders (« Help!!! », « Add a picture here », « Replace these with the real numbers »), sections annoncées mais absentes, et doublons de mots introduits par la numérisation (`public public`, `int int`, `return return`).

**Conséquences de lecture, à ne jamais oublier** :

1. Les numéros de page cités (`p. 43`) renvoient à **ce** fichier, pas à l'édition Addison-Wesley. En édition reliée, la pagination diffère : se fier aux **titres de chapitre**.
2. Les en-têtes internes du fichier (« 2 of 132 », « 3 of 133 ») sont incohérents entre eux : ne pas s'en servir comme référence.
3. Certaines sections sont **absentes ou tronquées**. Elles sont signalées dans ce kit par `[texte illisible]` ou « contenu manquant ». Ne jamais combler un trou par déduction : le livre imprimé contient peut-être le texte, ce manuscrit non.
4. Beck lui-même signale des erreurs et des impasses. Elles sont conservées : ce sont des données de méthode, pas des scories à nettoyer.

## Ce que ce kit contient

| Fichier | Contenu | Pages principales |
|---|---|---|
| `01-rules-and-rhythm.md` | Peur, les deux règles, red/green/refactor, les deux cycles, dependency/duplication, les trois stratégies, la taille des pas, le coût | 9-30, 42-43, 68, 73-75 |
| `02-money-example.md` | L'exemple Money de bout en bout : ce que chaque test révèle, les impasses, la trajectoire du design | 15-72 |
| `03-xunit-example.md` | L'exemple xUnit : les qualités exigées d'un test, le bootstrap, fixture, `TestResult`, `TestSuite` | 76-94 |
| `04-patterns.md` | Catalogue : patterns de test, stratégies, process, techniques, xUnit, design patterns, refactorings | 95-128 |
| `05-mastering-and-limits.md` | Questions ouvertes de Beck, coût mesuré, diagrammes d'influence, limites revendiquées | 129-137 |
| `06-glossary.md` | Lexique anglais → français, avec la page où le terme est défini | — |

Le kit opérationnel correspondant est le skill `tdd-by-example` (`.opencode/skill/tdd-by-example/SKILL.md`).

## La structure du livre

| Partie | Contenu | Pages | À quoi elle sert |
|---|---|---|---|
| Préface et introduction | Fear, Story Time (WyCash) | 9-14 | Comprendre **pourquoi** des pas minuscules : la peur, pas la rigueur |
| I — Money Example | Un modèle multi-devises piloté par les tests | 15-75 | Voir la méthode à l'œuvre, y compris ses erreurs |
| II — xUnit Example | Un framework de test écrit avec lui-même | 76-94 | Voir la méthode sur de la logique, des exceptions et de la composition |
| III — Patterns | « Greatest hits » de TDD | 95-128 | Disposer d'un vocabulaire pour choisir le prochain pas |
| Mastering TDD | Questions sans réponses | 129-134 | Savoir ce que la méthode ne tranche pas |
| Annexes | Glossaire, diagrammes d'influence | 135-137 | Vocabulaire et outil de modélisation systémique |

## Où chercher quoi

| Question concrète | Fichier |
|---|---|
| « Par quel test je commence ? » | `01` (§ taille des pas), `04` (§ Starter Test, One Step Test) |
| « Mon test est trop gros, que faire ? » | `04` (§ Child Test) |
| « Je ne sais pas comment implémenter : fake, obvious ou triangulate ? » | `01` (§ trois stratégies), `04` (§ Implementation Strategies) |
| « Quand ai-je le droit d'écrire du code sans test ? » | `01` (§ les règles dures et leurs exceptions) |
| « Mon test dépend d'une base, d'un service, d'une horloge » | `04` (§ Mock Object, Self Shunt, Crash Test Dummy) |
| « Comment vérifier un **ordre** d'appels ? » | `04` (§ Log String) |
| « Ce test est-il encore utile ? » | `01` (§ supprimer un test), `04` (§ Regression Test) |
| « Comment refactorer sans casser ? » | `04` (§ Reconcile Differences, Isolate Change, Migrate Data, Method Object) |
| « Pourquoi mon design reste bancal ? » | `05` (§ ce que TDD ne promet pas) |
| « Combien de tests pour cette fonction ? » | `05` (§ MTBF, triangle à 6 tests) |

## Trois parcours de lecture

**Agent qui doit écrire un comportement nouveau** — `01` en entier, puis `04` § Implementation Strategies et § patterns de test. L'exemple Money (`02`) à lire une fois pour voir le rythme.

**Agent qui reprend du code mal testé** — `04` § Child Test, § Regression Test, § Refactorings ; `01` § « écrire les tests qu'on aurait dû avoir ».

**Agent qui relit une suite de tests** — `03` (les onze qualités d'un test), `04` § Isolated Test, Fixture, Assertion, Test Data ; `05` § combien de tests.

## Les cinq idées que le livre répète

1. **Deux règles suffisent** : aucun code de production sans test rouge, et éliminer la duplication (p. 9, p. 14).
2. **La duplication est un symptôme, la dépendance est le problème** : « If dependency is the problem, duplication is the symptom » (p. 20).
3. **Il n'y a pas de bonne taille de pas** : « There is no right step size, now and forever » ; « TDD is a steering process—a little this way, a little that way » (p. 43).
4. **Le vert est un état, pas une récompense** : le refactoring n'est possible que sur une barre verte ; un test cassé rend l'état du programme **visible**, pas moins fini (p. 116).
5. **Le design reste imparfait et on livre** : « there is no such thing as perfect understanding. We still have to ship » (p. 70).

## Ce que le livre ne donne pas

- **Aucune recette de design.** « There is no formula for flashes of design insight » (p. 52). TDD prépare l'intuition et permet de l'appliquer vite ; il ne la produit pas.
- **Aucune réponse sur la bonne taille des pas.** Beck donne des questions et des signaux de réglage, pas un nombre (p. 129).
- **Aucune couverture de la sécurité ni de la concurrence.** « Security software and concurrency […] are two topics where TDD has no obvious application » (p. 11). Un test non déterministe donne de l'**information négative** (p. 76).
- **Aucune méthode pour les tests au niveau application.** Le chapitre `Can you drive development with application-level tests?` (p. 133) pose trois difficultés — fixturing, responsabilité des utilisateurs, longueur du cycle — sans solution générale.
- **Aucun catalogue exhaustif de patterns.** Le livre assume ne donner que des « greatest hits » et renvoie ailleurs pour le refactoring et les design patterns (p. 95).
- **Aucune définition de glossaire dans ce fichier** : la page 135 s'arrête sur la liste des termes.

Un agent qui applique ce livre doit donc **choisir et justifier la taille de son pas**, pas dérouler une procédure. Quand il ne peut pas écrire un test concret, déterministe et automatisé, il doit le dire : TDD ne s'applique pas (p. 11).
