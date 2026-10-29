# User Stories Applied — carte de lecture

Référence de travail pour les agents qui **préparent une US avant le dev** : ce qu'est une story, ce qu'elle n'est pas, comment l'écrire, quand la découper, et ce qui la rend prête. C'est le livre qui manquait en amont de `tdd-pair` et de `outside-in-tdd` : eux savent quoi faire d'un scénario validé, pas comment le produire ni ce qui doit figurer dans la story.

**Source** : Mike Cohn, *User Stories Applied for Agile Software Development*, Addison-Wesley, 2004. PDF de **291 pages**, texte extractible.

**Pagination** : la page imprimée 1 est la page PDF 24. La correspondance est **page imprimée = page PDF − 23**. Les pages liminaires sont en chiffres romains (imprimé romain = PDF − 1 ; `vii` = PDF 8). Toutes les références (`p. 75`) renvoient à la **page imprimée**, jamais à la page PDF. Le livre imprimé compte 268 pages.

## Ce que ce kit contient

| Fichier | Chapitres | Contenu | Pages |
|---|---|---|---|
| `01-what-is-a-story.md` | 1-2 | Trois aspects d'une story, où sont les détails, **INVEST** | 1-30 |
| `02-roles-and-gathering.md` | 3-4 | Modélisation des rôles, collecte, ateliers | 31-54 |
| `03-acceptance-testing.md` | 5-6 | Proxies du client, tests d'acceptation | 55-74 |
| `04-guidelines-and-splitting.md` | 7-8 | Bonnes stories, **slice the cake**, estimation | 75-96 |
| `05-estimating-and-planning.md` | 9-11 | Release, itération, vélocité | 97-132 |
| `06-what-stories-are-not.md` | 12-13 | Ni IEEE 830, ni cas d'usage, **ni scénarios** | 133-156 |
| `07-story-smells.md` | 14-16 | Catalogue des smells, Scrum, sujets divers | 157-188 |
| `08-worked-example-roles-and-stories.md` | 17-18 | Exemple fil rouge : rôles et stories | 189-208 |
| `09-worked-example-tests.md` | 19-21 | Estimation, plan de release, tests d'acceptation | 209-230 |
| `10-appendices.md` | A-B | XP en bref, réponses aux questions | 231-262 |

## Les chapitres et ce qu'ils règlent

| Ch. | Titre | Question à laquelle il répond | Page |
|---|---|---|---|
| 1 | An Overview | Qu'est-ce qu'une story, et pourquoi trois aspects ? | 3 |
| 2 | Writing Stories | Qu'est-ce qu'une **bonne** story ? | 17 |
| 3 | User Role Modeling | Pour qui écrit-on, quand on ne connaît pas les utilisateurs ? | 31 |
| 4 | Gathering Stories | Comment les trouver sans les inventer ? | 43 |
| 5 | Working with User Proxies | Qui tient le rôle du client quand il est absent ? | 55 |
| 6 | Acceptance Testing | Qui écrit les tests, et quand ? | 67 |
| 7 | Guidelines for Good Stories | Comment découper, fermer, dimensionner ? | 75 |
| 8 | Estimating User Stories | Comment estimer sans découper en tâches ? | 87 |
| 9 | Planning a Release | Comment choisir ce qui entre dans une release ? | 97 |
| 10 | Planning an Iteration | Comment une story devient-elle des tâches ? | 109 |
| 11 | Measuring Velocity | Comment savoir si on avance ? | 117 |
| 12 | What Stories Are Not | En quoi ce n'est ni une spec, ni un cas d'usage, ni un scénario ? | 133 |
| 13 | Why User Stories? | Quels arguments, et quelles objections ? | 145 |
| 14 | A Catalog of Story Smells | À quoi reconnaît-on une mauvaise story ? | 157 |
| 15 | Using Stories with Scrum | Comment ça s'insère dans Scrum ? | 165 |
| 16 | Additional Topics | Exigences non fonctionnelles, UI, bugs | 177 |
| 17 | The User Roles | Comment l'exemple démarre-t-il ? | 191 |
| 18 | The Stories | À quoi ressemblent les stories réelles ? | 199 |
| 19 | Estimating the Stories | Comment estime-t-on dans l'exemple ? | 209 |
| 20 | The Release Plan | Quel plan en sort ? | 219 |
| 21 | The Acceptance Tests | À quoi ressemblent les tests d'acceptation ? | 223 |
| A | An Overview of XP | Quel est le cadre d'origine ? | 233 |
| B | Answers to Questions | Que répond Cohn aux objections courantes ? | 245 |

## Où chercher quoi

| Question concrète | Fichier | Page |
|---|---|---|
| « Qu'est-ce qu'une story, exactement ? » | `01` | 3-16 |
| « Quels sont les critères d'une bonne story ? » | `01` | 17-30 |
| « Combien de détails mettre dans une story ? » | `01` | 5-7 |
| « Qui est le client quand l'utilisateur est absent ? » | `02`, `03` | 31-41, 55-66 |
| « Qui écrit les tests d'acceptation ? » | `03` | 67-74 |
| « Comment découper une story trop grosse ? » | `04` | 75-79 |
| « Une story peut-elle être un scénario ? » | `06` | 141-143 |
| « Quels sont les smells d'une story ? » | `07` | 157-165 |
| « Que faire des exigences non fonctionnelles ? » | `07` | 177-179 |
| « À quoi ressemblent des tests d'acceptation réels ? » | `09` | 223-230 |
| « Comment estimer sans se tromper ? » | `05`, `08` | 87-96, 209-218 |
| « Pourquoi les stories plutôt qu'une spec ? » | `06` | 145-156 |

## Quatre parcours de lecture

**Agent qui prépare une US** — `01` (ch. 2, INVEST), `06` (ch. 12, ce qu'elle n'est pas), `07` (ch. 14, les smells). C'est le socle de `/refine-us`.

**Agent qui doit découper** — `04` (ch. 7) d'abord, puis `08` et `09` pour voir la découpe en actes. Ne pas s'attendre à un catalogue : le livre donne un principe et des critères.

**Agent qui doute du niveau de détail** — `01` p. 5-7, puis `06` ch. 12, puis `03` ch. 6 sur les tests. C'est la même question vue trois fois.

**Agent qui doit brancher la story sur le dev** — `03` (tests d'acceptation), puis `04` (critères), puis `tdd-pair` et `outside-in-tdd`.

## Ce que le livre répète

1. **Une story n'est pas un document** : description pour planifier, conversations pour les détails, tests pour savoir quand c'est fini (p. 4).
2. **Les détails arrivent juste à temps**, pas à la rédaction (p. 5-7).
3. **Une story doit être testable**, sinon ce n'est pas une story (p. 27).
4. **Le client écrit, ou au moins valide** ; les tests d'acceptation sont sa responsabilité (p. 69).
5. **La découpe est verticale** : « slice the cake », pas une couche technique (p. 75).
6. **Une story parle à un seul utilisateur**, à la voix active, avec son but (p. 80-82).

## Ce que ce livre ne donne pas

- **Aucun catalogue de patterns de découpe.** Le principe (« slice the cake »), les critères (INVEST) et les smells sont là ; les vingt recettes ne le sont pas. Un agent ne doit pas prétendre le contraire.
- **Rien sur BDD au sens moderne.** Le livre précède Given/When/Then tel qu'il s'est standardisé, ne parle pas des *three amigos*, et s'appuie sur FIT. Les scénarios existent, le rituel non.
- **Rien sur le design ni sur le code.** L'estimation et la planification occupent une partie du livre ; le TDD et l'architecture sont ailleurs dans le kit.
- **Un contexte daté** : cartes papier, client sur site, équipes colocalisées, Scrum d'avant 2010. Les principes survivent, les rituels non.
- **Aucune mesure.** Les affirmations sur le coût du détail prématuré et sur la valeur de la conversation sont argumentées, pas mesurées.

## Place dans le kit

| Question | Skill |
|---|---|
| Cette story est-elle prête à entrer en dev ? | `user-stories` (§ readiness) |
| Comment la découper ? | `user-stories` (§ découpe), avec le critère de validité de `outside-in-tdd` |
| Quel test d'acceptation, et quand est-ce fini ? | `outside-in-tdd` |
| Comment coder, test par test ? | `tdd-by-example` |

Cohn fournit l'entrée ; GOOS et Beck fournissent la suite. Aucun des trois ne remplace les autres.

## Provenance

PDF de 291 pages, texte extractible, filigrane d'export (`ptg`, « From the Library of www.wowebook.com ») retiré des citations. Les figures sont des images et n'apparaissent pas dans l'extraction ; les digests ne décrivent que ce que la prose en dit. Les tableaux sont parfois dégradés (colonnes aplaties, puces perdues) ; chaque fichier signale les cas rencontrés.

Aucun texte intégral n'est reproduit. Les citations sont courtes, attribuées et paginées. La source reste hors du dépôt.
