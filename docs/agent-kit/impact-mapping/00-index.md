# Impact Mapping — carte de lecture

Référence de travail pour les agents qui doivent **relier un objectif business à des livrables** : pourquoi on construit, qui doit changer de comportement, comment on le saura, et quand arrêter. Le livre est court (133 pages imprimées) et volontairement opérationnel : c'est un manuel de facilitation, pas une théorie de la décision.

**Source** : Gojko Adzic, *Impact Mapping: Making a big impact with software products and projects*, Provoking Thoughts, publié le 1<sup>er</sup> octobre 2012 (ISBN 978-0-9556836-4-0). Version Leanpub du 4 décembre 2014. PDF de **140 pages**, texte extractible sans figures.

**Pagination** : la page imprimée 1 est la page PDF 8. Correspondance **page imprimée = page PDF − 7**. Toutes les références (`p. 29`) renvoient à la page imprimée, jamais à la page PDF. Le livre compte 133 pages imprimées ; les pages 34 et 91 ne portent pas de texte courant (planche de figure ou page blanche).

**Nature du texte** : les cartes d'impact sont des **mind-maps dessinées**. L'extraction du PDF perd les figures : les branches ne sont connues que par les exemples décrits dans le texte. Ce digest ne reconstitue donc aucune carte image par image ; il rapporte la structure que le texte énonce et signale les exemples dont seuls les nœuds sont cités.

**Public visé** (p. 6-7) : les responsables seniors qui construisent des produits ou livrent des projets, côté métier comme côté livraison — sponsors, product ownership, pilotage de projet ou de portefeuille, architecture, analyse métier, qualité. Adzic écrit depuis l'expérience de la livraison itérative et prévient que les idées profitent surtout à un contexte similaire.

**Ce que le livre est, et n'est pas** : Adzic relie quatre héritages — l'*effect mapping* d'InUse (Balic et Domingues/Ottersten), les cartes d'impact de Brinkerhoff, la *feature injection* de Chris Matts et la mesurabilité de Tom Gilb — et le dit explicitement (p. 8-10). Il a renommé sa méthode « impact maps » pour ne plus la confondre avec l'*effect mapping* d'InUse (p. 9-10). Le livre ne prétend pas inventer la méthode ; il prétend l'assembler pour la livraison logicielle.

## Ce que ce kit contient

| Fichier | Sections | Contenu | Pages |
|---|---|---|---|
| `01-la-carte-et-ses-quatre-questions.md` | Why should you care?, What is an impact map?, Why?, Who?, How?, What?, exemples | La structure à quatre niveaux, les critères de chaque niveau, deux cartes complètes | 13-34 |
| `02-objectifs-et-mesures.md` | Delivering business goals, Setting measurable objectives, Adaptive planning | Objectif SMART, métriques actionnables, deux niveaux de mesure, plan adaptatif | 47-58 |
| `03-roles-et-problemes.md` | The role of impact maps, Three key roles, Impact maps solve common problems | Planification stratégique, définition de la qualité, gestion de roadmap ; cinq maux qu'une carte dissout | 35-46 |
| `04-livraison-iterative.md` | Iterative delivery, User stories, Design thinking, Effective meetings, Switch from cost to investment | Ce que la carte change dans un flux itératif, dans le backlog, dans l'atelier et dans la négociation budgétaire | 59-76 |
| `05-construire-la-carte.md` | Creating an impact map, préparation 1-3, mapping 1-4, measurements, Rinse and repeat | Le déroulé complet en deux séances et sept étapes, la place des mesures, la boucle de révision | 77-108 |
| `06-erreurs-typiques.md` | Typical organisational, facilitation, mapping mistakes | Huit figures d'erreur nommées, avec le symptôme et le correctif | 109-123 |
| `07-limites-et-place.md` | Where next?, bibliographie, hors texte | Ce que le livre ne donne pas, les collisions avec les autres skills, la provenance | 124-133 |

## Les niveaux de la carte

| Niveau | Question | Ce qu'on y écrit | Critère de réussite | Page |
|---|---|---|---|---|
| Centre | **Why?** | l'objectif business du jalon | SMART, orienté problème, relié à l'argent | 18-20 |
| 1 | **Who?** | les acteurs qui peuvent produire, bloquer ou subir l'effet | un rôle précis, jamais « les utilisateurs » | 21-23 |
| 2 | **How?** | les changements de comportement attendus | un changement par rapport à aujourd'hui, pas une fonctionnalité | 24-26 |
| 3 | **What?** | les livrables, fonctionnalités et activités organisationnelles | des options de haut niveau, jamais une liste complète | 27-29 |

Les niveaux 4 et suivants existent : un livrable de haut niveau se décompose plus tard en user stories, *spine stories*, cas d'usage de base ou d'extension (p. 28). Le livre ne les décrit pas ; il les renvoie aux méthodes citées.

## Les sept étapes

| Étape | Nom | Ce qu'elle produit | Page |
|---|---|---|---|
| Préparation 1 | Discover real goals | un ou plusieurs objectifs candidats, formulés comme des problèmes | 80-82 |
| Préparation 2 | Define good measurements | les cinq points de mesure de chaque objectif | 83-85 |
| Préparation 3 | Plan your first milestone | un objectif unique pour le jalon, avec ses seuils | 86-88 |
| Mapping 1 | Draw the map skeleton | quelques livrables connus, reliés à des acteurs et des impacts | 89-91 |
| Mapping 2 | Find alternatives | un maximum d'acteurs, d'impacts et de chemins, sans critique | 92-94 |
| Mapping 3 | Identify key priorities | les premiers impacts à soutenir, choisis au niveau 2 | 95-96 |
| Mapping 4 | Earn or learn | les livrables du niveau 3, justifiés ou budgétés pour apprendre | 97-99 |

Puis deux activités de suivi : **placer les mesures dans la carte** (quatre techniques, p. 100-104) et **répéter** — mesurer, réviser les hypothèses, arrêter quand l'objectif est atteint (p. 105-108).

## Où chercher quoi

| Question concrète | Fichier | Page |
|---|---|---|
| « Pourquoi une carte plutôt qu'un backlog ? » | `01-la-carte-et-ses-quatre-questions.md` | 13-15 |
| « Quelles sont les quatre questions ? » | `01-la-carte-et-ses-quatre-questions.md` | 16-17 |
| « Comment écrire l'objectif au centre ? » | `01-la-carte-et-ses-quatre-questions.md` | 18-20 |
| « Qui met-on au niveau 1 ? » | `01-la-carte-et-ses-quatre-questions.md` | 21-23 |
| « Comment reconnaître un impact ? » | `01-la-carte-et-ses-quatre-questions.md` | 24-26 |
| « Quelle différence entre impact et livrable ? » | `01-la-carte-et-ses-quatre-questions.md` | 27-29 |
| « À quoi ressemble une carte complète ? » | `01-la-carte-et-ses-quatre-questions.md` | 30-33 |
| « Un objectif, c'est quoi au juste ? » | `02-objectifs-et-mesures.md` | 47-50 |
| « Comment rendre un objectif mesurable ? » | `02-objectifs-et-mesures.md` | 51-53 |
| « Quelles métriques éviter ? » | `02-objectifs-et-mesures.md` | 52-54 |
| « Comment réagir quand le marché change ? » | `02-objectifs-et-mesures.md` | 55-58 |
| « À quoi sert la carte dans une organisation ? » | `03-roles-et-problemes.md` | 35-41 |
| « La carte peut-elle définir la qualité ? » | `03-roles-et-problemes.md` | 39-40 |
| « Comment tuer le scope creep ? » | `03-roles-et-problemes.md` | 42-46 |
| « La carte remplace-t-elle les user stories ? » | `04-livraison-iterative.md` | 63-66 |
| « Que dire à un sponsor qui demande un devis ? » | `04-livraison-iterative.md` | 74-76 |
| « Comment préparer la séance ? » | `05-construire-la-carte.md` | 77-88 |
| « Comment dessiner l'ossature ? » | `05-construire-la-carte.md` | 89-91 |
| « Comment éviter de critiquer trop tôt ? » | `05-construire-la-carte.md` | 92-94 |
| « Comment choisir par où commencer ? » | `05-construire-la-carte.md` | 95-96 |
| « Quand un livrable est-il justifié ? » | `05-construire-la-carte.md` | 97-99 |
| « Où mettre les chiffres sur la carte ? » | `05-construire-la-carte.md` | 100-104 |
| « Quand arrête-t-on un jalon ? » | `05-construire-la-carte.md` | 105-108 |
| « Combien de personnes dans la salle ? » | `06-erreurs-typiques.md` | 109-112 |
| « Qui sont The Jumper, The Astronaut, The Octopus ? » | `06-erreurs-typiques.md` | 118-123 |
| « Que ne donne pas ce livre ? » | `07-limites-et-place.md` | 124-133 |

## Quatre parcours de lecture

**Agent qui doit transformer une liste de fonctionnalités en plan** — `01-la-carte-et-ses-quatre-questions.md` pour la structure, puis `05-construire-la-carte.md` pour les sept étapes. C'est le parcours du livre : la carte d'abord, la facilitation ensuite.

**Agent qui doit écrire ou réparer un objectif** — `02-objectifs-et-mesures.md` : SMART, les cinq points de mesure, les métriques de vanité, les deux niveaux de mesure.

**Agent qui doit animer une séance** — `05-construire-la-carte.md` (déroulé) puis `06-erreurs-typiques.md` (diagnostic). Le livre est explicite : sans décideurs et sans experts techniques dans la salle, l'exercice est inutile (p. 110-111).

**Agent qui doit situer la carte parmi les autres pratiques** — `03-roles-et-problemes.md` et `04-livraison-iterative.md`. La carte ne remplace ni les user stories, ni les tests, ni le backlog : elle les met en contexte.

## Ce que le livre répète

1. **Une carte est une chaîne d'hypothèses, pas un plan de livraison.** Chaque trait relie une cause à un effet supposé : livrable → impact, impact → objectif (p. 40, 105-106). Un livrable qui ne soutient aucun impact est un échec, même s'il fonctionne (p. 39).
2. **Le niveau 3 est le moins important.** Adzic le dit deux fois : ne pas le compléter d'avance, le traiter comme des options (p. 28-29). La valeur de l'exercice est dans les niveaux 1 et 2.
3. **Un objectif par jalon.** Cinq jalons consécutifs à un objectif chacun valent mieux qu'un jalon qui en satisfait cinq partiellement (p. 86). Plusieurs objectifs à la fois tuent la focalisation (p. 123).
4. **Les acteurs sont précis ou n'existent pas.** « Les utilisateurs » est un refus explicite ; on descend jusqu'à l'individu, la persona, le rôle ou le groupe (p. 22-23).
5. **Le comportement se lit comme un changement.** « Vendre des billets » décrit le présent ; « vendre des billets cinq fois plus vite » est un impact (p. 25).
6. **Les impacts négatifs sont obligatoires.** « Who can obstruct us? » est une des quatre questions de divergence (p. 92) ; une carte sans branche bloquante est une erreur nommée, *The Optimist* (p. 121).
7. **La carte se mesure et se révise.** Les connexions sont des hypothèses ; on livre quelques éléments, on mesure, on continue ou on change de branche (p. 105-107).
8. **À objectif atteint, on s'arrête.** Même si le budget n'est pas dépensé — c'est même mieux (p. 107).

## Ce que le livre ne donne pas

- **Aucune technique d'estimation.** Ni coût, ni durée, ni vélocité. Adzic propose au contraire de remplacer la question du coût par celle de la valeur et de l'investissement (p. 74-76).
- **Aucun format de story ni de découpe.** Le livre renvoie à Cohn et à Patton (p. 65, 98). Pour la découpe : `story-slicing` ; pour le format et la readiness : `user-stories`.
- **Aucune méthode de test.** Le livre dit que le rôle des tests est de prouver qu'un livrable soutient un comportement (p. 39), sans décrire comment écrire ce test. Pour le test d'acceptation : `outside-in-tdd` ; pour l'expérience produit : `testing-assumptions`.
- **Aucun modèle de mesure statistique.** Les seuils sont fixés par négociation (constraint et target, p. 84) ; le livre ne dit pas comment échantillonner ni quelle confiance accorder à un écart.
- **Aucune formule de priorisation.** Kano et le *purpose alignment* sont cités comme options pour « plus de structure », sans être développés (p. 96).
- **Aucun déroulé minute par minute.** Les seuls repères temporels sont les regroupements de groupes toutes les 20 minutes (p. 90, 92) et le budget d'apprentissage d'un jour à une semaine (p. 97).
- **Rien pour les projets en maintenance.** Adzic exclut explicitement ce cas : l'impact mapping n'est pas applicable à un projet en mode maintenance (p. 38).
- **Aucun modèle de changement organisationnel.** Les erreurs d'organisation sont listées (p. 109-112), pas traitées.
- **Aucun cadre de mise à l'échelle au-delà de deux niveaux de cartes.** Pour une organisation plus large, le livre propose une carte de vision dont les livrables sont des jalons, chacun avec sa propre carte (p. 107-108).

## Place dans le kit

| Question | Skill |
|---|---|
| Quel résultat poursuivre, et comment le mesurer ? | `framing-outcomes` |
| Quel impact doit changer, chez quel acteur, par quel livrable ? | `impact-mapping` |
| Quelle hypothèse risque le plus, et quel est le plus petit test ? | `testing-assumptions` |
| Cette story est-elle prête, et comment la découper ? | `user-stories` puis `story-slicing` |
| Quel scénario complet, avec quelles branches ? | `use-cases` |
| À qui revient cette décision, et quel artefact la rend inspectable ? | `scrum` |
| Quel test d'acceptation prouve que le livrable soutient l'impact ? | `outside-in-tdd` |
| Quel travail le client cherche-t-il à accomplir ? | `defining-core-functional-jobs` puis `mapping-jobs` |

Le livre fournit le **chaînon manquant entre l'objectif et le backlog** : il ne décide ni quel objectif choisir (`framing-outcomes`), ni comment tester une hypothèse (`testing-assumptions`), ni comment découper un livrable en tranches (`story-slicing`). Il fournit la structure qui rend ces trois décisions possibles et comparables.

## Provenance

PDF Leanpub du 4 décembre 2014, 140 pages, texte extractible, figures absentes de l'extraction. Le livre a été publié en 2012 chez Provoking Thoughts (ISBN 978-0-9556836-4-0, mention p. 132) et cette version électronique date de 2014. Aucun texte intégral n'est reproduit : les citations sont courtes, attribuées et paginées, dans un but de documentation interne. La source reste hors du dépôt.
