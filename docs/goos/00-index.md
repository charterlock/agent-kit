# Growing Object-Oriented Software — carte de lecture

Référence de travail pour les agents qui **codent de l'extérieur vers l'intérieur** : un test d'acceptation rouge par fonctionnalité, un WALKING SKELETON pour le premier incrément, puis une boucle unitaire qui fait émerger le design. Ce livre possède la question que `tdd/` laisse ouverte : *d'où vient le premier test d'une fonctionnalité, et quand la fonctionnalité est-elle finie ?*

**Source** : Steve Freeman et Nat Pryce, *Growing Object-Oriented Software, Guided by Tests*, Addison-Wesley, 2010. PDF de **385 pages**, texte extractible.

**Pagination** : la page imprimée 1 est la page PDF 26. La correspondance est **page imprimée = page PDF − 25**. Les pages liminaires sont en chiffres romains (imprimé romain = PDF − 1 ; la page `ix` est la PDF 10). Toutes les références (`p. 39`) renvoient à la **page imprimée**, jamais à la page PDF. Le livre imprimé compte 360 pages.

## Ce que ce kit contient

| Fichier | Chapitres | Contenu | Pages |
|---|---|---|---|
| `01-feedback-and-tdd.md` | 1-3 | Développement comme apprentissage, feedback, boucles imbriquées, TDD en bref, objets et messages, outillage | 1-29 |
| `02-walking-skeleton.md` | 4-5 | Démarrage du cycle, WALKING SKELETON, test d'acceptation par fonctionnalité, écouter les tests | 31-45 |
| `03-object-oriented-style.md` | 6-8 | Style objet, stéréotypes de pairs, design émergent, code tiers | 47-73 |
| `04-worked-example-1.md` | 9-13 | Exemple fil rouge : commission, squelette, premier test, premier pari | 75-138 |
| `05-worked-example-2.md` | 14-19 | Victoire, vraie interface, plusieurs articles, séparation de `Main`, échec | 139-225 |
| `06-listen-to-the-tests.md` | 20-24 | Smells révélés par les tests, lisibilité, données de test, diagnostics, flexibilité | 229-285 |
| `07-advanced-testing.md` | 25-27 | Persistance, threads, asynchronisme | 289-327 |
| `08-afterword-and-appendices.md` | Postface, A-B | Histoire des mock objects, aide-mémoire jMock2, matcher Hamcrest | 329-348 |
| `09-glossary.md` | — | Vocabulaire du livre, page d'origine | — |

## Les chapitres et ce qu'ils règlent

| Ch. | Titre | Question à laquelle il répond | Page |
|---|---|---|---|
| 1 | What Is the Point of TDD? | Pourquoi écrire les tests d'abord change-t-il le développement ? | 3 |
| 2 | TDD with Objects | Qu'est-ce qu'un objet, et qu'est-ce qu'un message ? | 13 |
| 3 | An Introduction to the Tools | Quels outils, et pour quoi faire ? | 21 |
| 4 | Kick-Starting the TDD Cycle | Par quoi commence un projet qui n'a encore rien ? | 31 |
| 5 | Maintaining the TDD Cycle | Comment une fonctionnalité entre-t-elle dans le cycle ? | 39 |
| 6 | Object-Oriented Style | À quoi ressemble un design objet maintenable ? | 47 |
| 7 | Achieving Object-Oriented Design | Comment le test d'abord produit-il le design ? | 57 |
| 8 | Building on Third-Party Code | Que fait-on du code qu'on ne possède pas ? | 69 |
| 9 | Commissioning an Auction Sniper | Comment démarre un vrai projet ? | 75 |
| 10 | The Walking Skeleton | À quoi ressemble la plus fine tranche de bout en bout ? | 83 |
| 11 | Passing the First Test | Comment le premier test d'acceptation devient-il vert ? | 89 |
| 12 | Getting Ready to Bid | Comment le système découvre-t-il le marché ? | 105 |
| 13 | The Sniper Makes a Bid | Comment une intention devient-elle un message sortant ? | 123 |
| 14 | The Sniper Wins the Auction | Comment modéliser un état qui change sous l'effet d'événements ? | 139 |
| 15 | Towards a Real User Interface | Comment une vraie UI entre-t-elle dans la boucle ? | 149 |
| 16 | Sniping for Multiple Items | Comment passer d'un objet à une collection d'objets ? | 175 |
| 17 | Teasing Apart Main | Comment démêler un point d'entrée qui fait tout ? | 191 |
| 18 | Filling In the Details | Quand une fonctionnalité est-elle finie ? | 205 |
| 19 | Handling Failure | Comment traiter l'échec sans salir le flux normal ? | 215 |
| 20 | Listening to the Tests | Que disent les tests difficiles à écrire sur le design ? | 229 |
| 21 | Test Readability | À quoi ressemble un test qu'on peut relire dans six mois ? | 247 |
| 22 | Constructing Complex Test Data | Comment construire des données de test sans dupliquer ? | 257 |
| 23 | Test Diagnostics | Comment un échec peut-il dire quoi faire ? | 267 |
| 24 | Test Flexibility | Comment un test survit-il à un changement de représentation ? | 273 |
| 25 | Testing Persistence | Comment tester ce qui touche l'état durable ? | 289 |
| 26 | Unit Testing and Threads | Comment tester la concurrence sans test instable ? | 301 |
| 27 | Testing Asynchronous Code | Comment tester ce qui arrive plus tard ? | 315 |
| — | Afterword | D'où viennent les mock objects, et quelles controverses ? | 329 |
| A | jMock2 Cheat Sheet | De quoi ai-je besoin pour écrire un mock ? | 335 |
| B | Writing a Hamcrest Matcher | Comment écrire une assertion lisible ? | 343 |

## Où chercher quoi

| Question concrète | Fichier | Page |
|---|---|---|
| « Par quoi je commence ce projet ? » | `02` | 31-37 |
| « Qu'est-ce qu'un WALKING SKELETON, exactement ? » | `02` | 32 |
| « Comment une fonctionnalité entre-t-elle dans le cycle ? » | `02` | 39-40 |
| « Test d'acceptation ou test unitaire : lequel écrit d'abord ? » | `02` | 39-40 |
| « Pourquoi mon test est-il si difficile à écrire ? » | `02`, `06` | 44, 229-245 |
| « Par où commence-t-on à coder : domaine ou frontière ? » | `02` | 43 |
| « Comment nommer un test ? » | `06` | 248-251 |
| « Comment construire des données de test complexes ? » | `06` | 257-265 |
| « Comment un échec peut-il être lisible ? » | `06` | 267-271 |
| « Comment tester une base de données ? » | `07` | 289-300 |
| « Comment tester du code concurrent ? » | `07` | 301-314 |
| « Comment tester de l'asynchrone ? » | `07` | 315-327 |
| « Qu'est-ce qu'un pair, une dépendance, une notification ? » | `03` | 50-53 |
| « Faut-il mocker une classe tierce ? » | `03` | 69-72 |
| « Que révèle un constructeur gonflé ? » | `06` | 238-240 |

## Quatre parcours de lecture

**Agent qui démarre une fonctionnalité** — `02` (ch. 5), puis le chapitre de `04` ou `05` qui ressemble le plus au cas. Terminer par `06` ch. 20-21 comme grille de relecture des tests.

**Agent qui démarre un projet** — `02` (ch. 4) d'abord, puis `04` ch. 9-11 pour voir le squelette se construire. Le reste attend.

**Agent qui relit une suite de tests** — `06` en entier, puis `02` p. 44 (écouter les tests) pour la règle de décision.

**Agent qui doit tester de l'infrastructure** — `07` en entier. Ne pas s'arrêter au chapitre 25 : les chapitres 26-27 traitent les deux causes d'instabilité les plus fréquentes (threads, asynchrone).

## Ce que le livre répète

1. **Le feedback est l'outil fondamental** : des boucles imbriquées, de la seconde au mois, et chaque boucle doit être automatique pour être crue.
2. **Un test d'acceptation par fonctionnalité, écrit d'abord.** C'est le seul objet qui dise si la fonctionnalité est finie.
3. **Le test d'acceptation parle le langage du domaine** ; il ne connaît ni la base, ni le serveur web (p. 39).
4. **Le test unitaire fait le design, le test d'acceptation fait avancer le projet** (p. 40). Aucun ne remplace l'autre.
5. **Un test difficile à écrire est un défaut de design**, pas un défaut de test (p. 44).
6. **On développe des entrées vers les sorties**, pas du modèle vers la frontière (p. 43).
7. **Le WALKING SKELETON est la première preuve que le système peut exister** : construit, déployé, testé automatiquement (p. 32).

## Ce que ce livre ne donne pas

- **Aucune méthode de découpe d'US.** Le livre présuppose une fonctionnalité bornée ; le découpage et le cadrage sont explicitement hors périmètre (p. 34). Pour cette question, le kit n'a aucune source.
- **Aucune mesure.** Les affirmations sur le coût de l'intégration tardive, sur le temps du squelette ou sur la valeur des tests d'acceptation sont des observations d'expérience, pas des études.
- **Aucune réponse unique sur le grain des tests.** Les auteurs le disent eux-mêmes : « We don't think there's a single answer to this question » (p. 45).
- **Un contexte technique daté** : Java, JUnit 4, Hamcrest, jMock2, Swing. Les techniques se transposent, les API non. Les listings ont parfois perdu leur indentation à l'extraction.
- **Rien sur le produit, l'estimation, l'organisation d'équipe** au-delà de remarques dispersées. Ce n'est pas un livre de méthode agile.
- **Rien sur les systèmes distribués, la sécurité, les performances.** Le chapitre 26 traite des threads dans un processus, pas de la concurrence distribuée.

## GOOS et *TDD by Example* : deux boucles différentes

Les deux livres sont dans le kit et ne se contredisent pas : ils traitent deux échelles.

| | Beck, *TDD by Example* | Freeman & Pryce, *GOOS* |
|---|---|---|
| Point de départ | un test unitaire, choisi par One Step Test | un test d'acceptation de bout en bout, en langage métier |
| Boucle | une seule, interne | deux, imbriquées : acceptation puis unitaire |
| Rôle des doubles | rare, remplacés par du code réel quand possible | central : mocks aux frontières pour découvrir les collaborations |
| Critère de fin | la Test List est vide | les tests d'acceptation de la fonctionnalité passent |
| Ce que ça produit | du code sans duplication, testé | un système intégré, déployable, dont le design émerge des messages |

Un agent qui applique Beck sans GOOS produit des unités propres et un système jamais testé de bout en bout. Un agent qui applique GOOS sans Beck produit des tests d'acceptation et pas de design fin. Les deux skills doivent être chargés ensemble pour une fonctionnalité complète.

## Provenance

PDF de 385 pages, texte extractible, avec filigrane d'export (« From the Library of Lee Bogdanoff / Download at WoweBook.Com ») retiré des citations. Les figures sont des images et n'apparaissent pas dans l'extraction : les digests ne décrivent que ce que la prose en dit. Les listings Java sont parfois dégradés (indentation perdue, lignes coupées) ; chaque fichier signale les cas rencontrés.

Aucun texte intégral n'est reproduit. Les citations sont courtes, attribuées et paginées. La source reste hors du dépôt.
