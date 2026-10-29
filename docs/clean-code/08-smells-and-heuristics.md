# Chapitre 17 — Smells and Heuristics (p. 285-316)

Le chapitre 17 est le catalogue de référence de *Clean Code* : **66 entrées** réparties en sept catégories, qui nomment ce qui « sent mauvais » à la lecture du code. Martin l'a compilé en refactorant plusieurs programmes et en notant, à chaque changement, la raison qui l'avait motivé (p. 286) — c'est donc un condensé de pratique, pas une théorie déduite. Ce n'est ni une checklist ni un ensemble de règles absolues : chaque entrée est une **heuristique**, un signalement à instruire, et le chapitre conclut lui-même que le code propre ne s'écrit pas en suivant une liste (p. 314). Sa valeur est celle d'un vocabulaire partagé et d'un index : une table de renvois (annexe C, p. 409) indique où chaque entrée est reprise dans le reste du livre. Il se lit de deux façons assumées, de haut en bas ou comme dictionnaire (p. 286).

## Repères

| Catégorie | Entrées | Codes | Pages |
|---|---|---|---|
| Comments | 5 | C1-C5 | 286-287 |
| Environment | 2 | E1-E2 | 287 |
| Functions | 4 | F1-F4 | 288 |
| General | 36 | G1-G36 | 288-307 |
| Java | 3 | J1-J3 | 307-309 |
| Names | 7 | N1-N7 | 309-313 |
| Tests | 9 | T1-T9 | 313-314 |
| **Total** | **66** | | **285-314** |

Le corps du chapitre s'achève p. 314 ; la p. 315 est la bibliographie et la p. 316 est blanche. Il n'y a **aucune figure**. Un seul listing numéroté, le **Listing 17-1** (`HourlyReporter.java`, p. 298-299), et il est présent dans la source, en deux fragments avec la mention « continued ». Les autres exemples de code sont des extraits non numérotés, souvent abrégés par l'auteur lui-même. Deux renvois sortent de l'extrait et ne peuvent pas être vérifiés ici : les Listings B-7 à B-14 (annexe B, p. 394) cités par G24, et l'exemple `SerialDate` de la p. 267 cité par T7.

Deux artefacts de mise en page, à ne pas lire comme des choix : p. 287, le titre courant indique « Environment » alors que les entrées C4 et C5 appartiennent encore à **Comments** ; p. 307, le titre courant indique « Java » alors que G36 commence p. 306 et se termine sur cette page. Les numéros de page imprimés font foi.

### Renvois internes explicitement cités

Le catalogue renvoie souvent ailleurs dans le livre. Ces renvois sont peu nombreux et valent d'être relevés, parce qu'ils indiquent où chaque heuristique est démontrée :

| Renvoi | Contexte dans le chapitre | Page |
|---|---|---|
| « Function Arguments » | F1, seuil des arguments | 40 |
| « Flag Arguments » | F3, booléen en argument | 41 |
| « Output Arguments » | F2, arguments de sortie | 45 |
| « Do One Thing » | G30, découpage de `pay()` | 35 |
| Exemple `SerialDate` | T7, motifs d'échec | 267 |
| Listings B-7 à B-14 | G24, conventions de l'auteur | 394 |
| Annexe C | index de toutes les heuristiques | 409 |
| Citation de Ward Cunningham | N1, pouvoir des noms | 11 |

Le reste des références est bibliographique et regroupé p. 315. Le catalogue ne se cite pas lui-même comme un chapitre, mais il emploie des crochets internes — `[G17]` dans G22, par exemple — pour signaler qu'une entrée en éclaire une autre.

## Comment utiliser ce catalogue

**Deux lectures, deux usages.** La lecture de haut en bas (p. 285-314) donne la taxonomie complète et son ordre : commentaires, environnement, fonctions, général, Java, noms, tests. La consultation, elle, part d'un symptôme observé dans un diff ou une revue, cherche l'entrée correspondante, puis remonte au chapitre du livre qui la traite. C'est l'usage prévu par l'annexe C (p. 409) : le catalogue est un index, pas un traité.

**Un statut d'heuristique, pas de règle.** Martin parle de « smells » et de « heuristics », jamais de violations. Le texte contient lui-même ses dérogations : G7 admet les hiérarchies à nombre fixe de dérivées, G14 admet le *feature envy* dans un objet de rapport, G25 admet `5280`, `8` et `2` en clair, G23 nuance explicitement la recommandation du chapitre 6, G18 conseille le non-statique « en cas de doute ». Une entrée déclenche donc une **question**, pas une correction automatique.

**Pas de classement, sauf une exception.** Le catalogue n'est pas ordonné par gravité. La seule hiérarchie explicite est pour G5 (Duplication), qualifiée de l'une des règles les plus importantes du livre (p. 289), avec le rappel que Ron Jeffries la classe juste après « faire passer tous les tests ». Les autres entrées sont présentées à plat, dans un ordre qui suit à peu près celui des chapitres du livre.

**Trois échelles d'application.** Certaines entrées portent sur un **caractère** (`i++` commenté), d'autres sur une **unité** (fonction, classe, module), d'autres sur l'**environnement** (E1-E2). Un audit qui traite E1 comme un défaut de code se trompe d'échelle : le premier geste est de vérifier si le build et les tests tiennent en une commande.

**Ce que le catalogue ne remplace pas.** Il ne dit ni quoi corriger en premier, ni comment mesurer, ni quand s'arrêter. Il fournit des noms pour argumenter : « ceci est G30 » vaut mieux qu'« cette fonction est trop longue », parce que le nom circonscrit le problème et renvoie à une définition partagée.

---

## 1. Comments (C1-C5) — p. 286-287

Cinq entrées, toutes négatives : le chapitre ne dit jamais quel commentaire écrire, seulement lequel supprimer. Le fil commun est que le commentaire ne doit compenser ni un défaut du code ni un défaut d'outillage.

| # | Nom | Règle | Exemple / nuance | p. |
|---|---|---|---|---|
| **C1** | Inappropriate Information | Ne pas stocker dans un commentaire ce qui appartient à un autre système : gestion de versions, suivi de tickets, registre quelconque. | Historiques de modification, auteur, date de dernière modification, numéro de SPR. | 286 |
| **C2** | Obsolete Comment | Un commentaire devenu vieux, hors sujet et faux est à mettre à jour ou à supprimer sans délai. | Mieux vaut ne pas écrire un commentaire destiné à vieillir ; les obsolètes « migrent » loin du code qu'ils décrivaient et deviennent des îlots de désinformation. | 286 |
| **C3** | Redundant Comment | Un commentaire qui décrit ce qui se décrit déjà tout seul est redondant. | `i++; // increment i` ; Javadoc qui répète la signature (`@param sellRequest` sans contenu). | 286 |
| **C4** | Poorly Written Comment | Un commentaire qui vaut la peine d'être écrit vaut la peine d'être bien écrit. | Choisir les mots, grammaire et ponctuation correctes, ne pas divaguer, ne pas énoncer l'évidence, être bref. | 287 |
| **C5** | Commented-Out Code | Supprimer le code commenté ; le système de versions s'en souvient. | Il pourrit, appelle des fonctions disparues, utilise des variables renommées, suit des conventions obsolètes et distrait le lecteur. | 287 |

> « Comments should be reserved for technical notes about the code and design. » (p. 286)

> « Comments should say things that the code cannot say for itself. » (p. 286)

> « Commented-out code is an abomination. » (p. 287)

Nuance de C5 : le texte ne prévoit aucune exception, pas même « au cas où ». La seule réserve est pratique — retrouver la version précédente dans le VCS — et elle règle la question de la récupération, pas celle de la présence.

**Le critère commun.** Un commentaire n'est justifié que s'il dit ce que le code ne peut pas dire : une intention, une contrainte, une raison, un avertissement. Les cinq entrées sont les cinq façons de manquer ce critère — C1 en déplaçant l'information vers un autre système, C2 et C5 en laissant survivre du texte mort, C3 et C4 en écrivant mal ou pour ne rien dire. Le chapitre ne demande jamais d'**ajouter** un commentaire ; il ne fournit aucune recette positive, ce qui le distingue du chapitre 4 et rend le catalogue asymétrique : on y cherche ce qu'il faut retirer, pas ce qu'il faut écrire.

Détail de fidélité : le sigle `SPR` de C1 n'est pas développé dans le texte. Il appartient au vocabulaire des systèmes de suivi de défauts et illustre précisément la thèse de l'entrée — une référence qui n'a de sens que dans l'outil qui la gère n'a rien à faire dans le source.

## 2. Environment (E1-E2) — p. 287

Deux entrées seulement, et ce sont les seules du catalogue qui ne parlent pas de code. Elles fixent une condition de possibilité : si le build ou les tests coûtent plus d'une commande, aucune des autres heuristiques ne sera appliquée assez souvent pour produire un effet.

| # | Nom | Règle | Exemple / nuance | p. |
|---|---|---|---|---|
| **E1** | Build Requires More Than One Step | Le build doit être une opération triviale et unique : un checkout, puis une commande. | `svn get mySystem` / `cd mySystem` / `ant all`. Pas de séquence de commandes obscures, de scripts dépendants du contexte, ni de chasse aux JARs et XML épars. | 287 |
| **E2** | Tests Require More Than One Step | Toute la suite de tests doit tourner en une commande, idéalement un bouton d'IDE. | Le texte exige que ce soit rapide, facile et évident : le caractère fondamental de l'exécution des tests justifie l'exigence d'immédiateté. | 287 |

Le vocabulaire est daté (`svn`, `ant`), l'exigence ne l'est pas. Noter que E1 décrit le *checkout* et le build, pas le déploiement ni l'intégration continue, que le chapitre ne mentionne pas.

**Pourquoi l'exigence est si catégorique.** E1 et E2 ne sont pas de l'ergonomie : elles conditionnent la fréquence des autres pratiques. Un build en cinq étapes décourage l'exécution fréquente ; une suite de tests en plusieurs commandes décourage la vérification avant chaque commit. Martin décrit les symptômes de E1 de façon cumulative — plusieurs checkouts, séquences de commandes obscures, scripts dépendants du contexte, recherche de JARs et de XML épars — et pose le critère minimal : un checkout, puis une commande. E2 ajoute une hiérarchie d'acceptabilité : le bouton d'IDE est le meilleur cas, la commande shell unique le pire cas acceptable. Rien en dessous n'est censé exister.

La transposition hors Java est directe : un `make`, un `npm test`, un script unique. Le chapitre ne traite ni la reproductibilité de l'environnement, ni les dépendances réseau, ni les temps de build — seulement le **nombre d'étapes**.

## 3. Functions (F1-F4) — p. 288

Quatre entrées, toutes renvoyées au chapitre 3 pour le développement : le catalogue ne fait ici que rappeler les seuils et les symptômes.

| # | Nom | Règle | Exemple / nuance | p. |
|---|---|---|---|---|
| **F1** | Too Many Arguments | Peu d'arguments : zéro est le mieux, puis un, deux, trois. | Plus de trois est très douteux et à éviter résolument. Renvoi à « Function Arguments », p. 40. | 288 |
| **F2** | Output Arguments | Les arguments de sortie sont contre-intuitifs : le lecteur attend des entrées. | Si la fonction doit changer un état, qu'elle change celui de l'objet sur lequel elle est appelée. Renvoi p. 45. | 288 |
| **F3** | Flag Arguments | Un booléen en argument annonce que la fonction fait plus d'une chose. | À éliminer ; renvoi à « Flag Arguments », p. 41. C'est le lien direct avec G15 (Selector Arguments). | 288 |
| **F4** | Dead Function | Toute méthode jamais appelée doit être supprimée. | La garder est un gaspillage ; le VCS la retrouvera. Même logique que G9 (Dead Code), à l'échelle de la fonction. | 288 |

**Une échelle explicite, pas de borne dure.** F1 est la seule entrée du catalogue qui donne un ordre de préférence numérique : zéro, puis un, deux, trois ; au-delà, la prudence devient méfiance. Ce n'est pas une borne arithmétique mais une pente : chaque argument supplémentaire ajoute une combinaison à tester et une position à mémoriser. F2 et F3 nomment les deux mauvais arguments : celui qui sort (le lecteur attend une entrée) et celui qui sélectionne (le booléen annonce plusieurs fonctions). F4 ferme la liste : une fonction que personne n'appelle est un coût sans contrepartie.

Le chapitre renvoie au chapitre 3 au lieu de redémontrer. C'est un choix de catalogue : les entrées F ne sont pas des définitions, ce sont des **rappels** pour la revue, et leur brièveté suppose que le lecteur connaisse déjà l'argument.

## 4. General (G1-G36) — p. 288-307

La masse du catalogue : 36 entrées qui vont du fichier source à la navigation entre objets. Le tableau donne la règle et l'exemple ; les entrées les plus riches sont développées ensuite en zooms, parce qu'elles contiennent des exceptions que la ligne de tableau ne peut pas porter.

| # | Nom | Règle | Exemple / nuance | p. |
|---|---|---|---|---|
| **G1** | Multiple Languages in One Source File | Un fichier source devrait contenir un seul langage. | En pratique, réduire le nombre **et l'étendue** des langages annexes : XML, HTML, YAML, JavaDoc, JS dans un `.java` ; Java, taglib, XML, JS dans un JSP. L'idéal est irréaliste, la minimisation ne l'est pas. | 288 |
| **G2** | Obvious Behavior Is Unimplemented | Implémenter les comportements qu'un autre programmeur peut raisonnablement attendre (*Principle of Least Surprise*). | `DayDate.StringToDay("Monday")` doit rendre `Day.MONDAY`, accepter les abréviations usuelles et ignorer la casse. Sinon, l'intuition sur les noms cesse d'être fiable. | 288-289 |
| **G3** | Incorrect Behavior at the Boundaries | Ne pas se fier à l'intuition pour les cas limites : chaque coin, chaque bizarrerie, chaque exception peut défaire un algorithme élégant. | « There is no replacement for due diligence. » Chercher chaque boundary et écrire un test. | 289 |
| **G4** | Overridden Safeties | Ne pas désactiver les garde-fous. | `serialVersionUID` manuel, warnings du compilateur coupés, tests rouges mis de côté. L'analogie avec Tchernobyl est rhétorique, l'avertissement est littéral. | 289 |
| **G5** | Duplication | Toute duplication est une occasion manquée d'abstraction. | DRY (Hunt et Thomas), « Once, and only once » (Beck), classée par Jeffries juste après « tous les tests passent ». Voir le zoom ci-dessous pour les trois formes. | 289-290 |
| **G6** | Code at Wrong Level of Abstraction | Séparer complètement les concepts de haut niveau et ceux de bas niveau. | `Stack.percentFull()` n'a pas sa place dans `Stack` : toutes les piles ne connaissent pas leur remplissage. Voir le zoom. | 290-291 |
| **G7** | Base Classes Depending on Their Derivatives | Une classe de base ne doit rien savoir de ses dérivées. | Exception : nombre de dérivées strictement fixe, avec sélection dans la base (machines à états finis), et déploiement dans le même JAR. Le cas général veut des JARs séparés. | 291 |
| **G8** | Too Much Information | Interfaces étroites et peu profondes : moins de méthodes, moins de variables connues, moins de champs d'instance, moins de `protected`. | Un module bien défini permet beaucoup avec peu ; un module mal défini impose beaucoup de gestes pour peu de résultat. | 291-292 |
| **G9** | Dead Code | Le code qui ne s'exécute pas doit être supprimé. | `if` sur une condition impossible, `catch` d'un `try` qui ne lève jamais, méthode utilitaire jamais appelée, `case` inatteignable. Il compile encore, mais ne suit plus les conventions. | 292 |
| **G10** | Vertical Separation | Déclarer les variables et définir les fonctions près de leur usage. | Locale juste au-dessus de sa première utilisation, portée verticale courte ; fonction privée juste sous son premier appel, pour que la trouver soit une lecture vers le bas. | 292 |
| **G11** | Inconsistency | Faire toutes les choses semblables de la même façon. | `response` pour un `HttpServletResponse` partout ; `processVerificationRequest` et `processDeletionRequest` pour des méthodes jumelles. | 292 |
| **G12** | Clutter | Retirer tout ce qui n'a pas d'usage : constructeur par défaut vide, variables inutilisées, fonctions jamais appelées, commentaires sans information. | Le constructeur par défaut sans implémentation est l'exemple canonique : il n'apporte rien et encombre. | 293 |
| **G13** | Artificial Coupling | Ne pas coupler ce qui ne dépend pas l'un de l'autre. | Une enum générale ne se niche pas dans une classe spécifique ; une fonction statique d'usage général non plus. Le couplage artificiel vient d'un placement « commodément » choisi puis laissé là. | 293 |
| **G14** | Feature Envy | Une méthode doit s'intéresser aux données de sa propre classe, pas à celles d'une autre. | `HourlyPayCalculator.calculateWeeklyPay(HourlyEmployee)` en est le cas typique ; le rapport d'heures est l'exception légitime. Voir le zoom. | 293-294 |
| **G15** | Selector Arguments | Un argument qui sélectionne le comportement est une façon paresseuse d'éviter de découper la fonction. | `calculateWeeklyPay(boolean overtime)` : que signifie `false` au point d'appel ? Découper en `straightPay()`, `overTimePay()`, `overTimeBonus()`. Le sélecteur peut être une enum ou un entier, pas seulement un booléen. | 294-295 |
| **G16** | Obscured Intent | Les expressions à rallonge, la notation hongroise et les nombres magiques masquent l'intention. | `m_otCalc()` avec `iThsWkd * iThsRte + ...` : compact et impénétrable. Prendre le temps de rendre l'intention visible. | 295 |
| **G17** | Misplaced Responsibility | Placer le code là où un lecteur l'attendrait naturellement. | `PI` avec les fonctions trigonométriques, `OVERTIME_RATE` dans `HourlyPayCalculator`. Le nom des fonctions arbitre : `getTotalHours` implique le calcul, `saveTimeCard` non ; si la performance impose un total courant, le nom doit le dire (`computeRunningTotalOfHours`). | 295-296 |
| **G18** | Inappropriate Static | Préférer les méthodes non statiques ; rendre statique seulement si aucun comportement polymorphe n'est envisageable. | `Math.max(double, double)` est un bon statique ; `HourlyPayCalculator.calculatePay(...)` ne l'est pas, car on peut vouloir `OvertimeHourlyPayCalculator` et `StraightTimeHourlyPayCalculator`. En cas de doute : non statique. | 296 |
| **G19** | Use Explanatory Variables | Décomposer les calculs en valeurs intermédiaires aux noms significatifs. | Dans FitNesse, `match.group(1)` et `group(2)` deviennent `key` et `value`. Le texte insiste : il est difficile d'en faire trop, et plus de variables explicatives vaut mieux que moins. | 296-297 |
| **G20** | Function Names Should Say What They Do | Le nom doit dire l'effet et le sens, sans qu'il faille lire l'implémentation. | `date.add(5)` : cinq jours, semaines, heures ? L'instance change-t-elle ? `addDaysTo`/`increaseByDays` si mutation, `daysLater`/`daysSince` si retour d'une nouvelle date. | 297 |
| **G21** | Understand the Algorithm | Faire passer les tests ne suffit pas : il faut savoir que la solution est correcte. | Le « work » entre guillemets obtenu en empilant `if` et flags n'est pas une compréhension. Le meilleur moyen d'y voir clair est de refactorer jusqu'à l'évidence. | 297-298 |
| **G22** | Make Logical Dependencies Physical | Une dépendance doit être explicite, non supposée. | `HourlyReporter` suppose une taille de page de 55 au lieu de demander `getMaxPageSize()` au formateur. Voir le zoom et le Listing 17-1. | 298-299 |
| **G23** | Prefer Polymorphism to If/Else or Switch/Case | Envisager le polymorphisme avant un `switch`. | La règle « ONE SWITCH » : au plus un `switch` par type de sélection, et ses cas doivent créer les objets polymorphes qui remplacent les autres `switch`. Tension assumée avec le chapitre 6. | 299 |
| **G24** | Follow Standard Conventions | Une équipe suit une norme de codage fondée sur les usages de l'industrie. | Emplacement des champs, nommage, accolades ; le code doit être l'exemple, sans document séparé. L'emplacement des accolades n'a aucune importance en soi, dès lors que l'équipe est d'accord. Renvoi aux Listings B-7 à B-14, p. 394. | 299-300 |
| **G25** | Replace Magic Numbers with Named Constants | Cacher derrière des constantes nommées les valeurs brutes qui ne se décrivent pas elles-mêmes. | `86400` → `SECONDS_PER_DAY`, `55` → `LINES_PER_PAGE`. Exceptions : `5280.0`, `* 8`, `* 2`, et `Math.PI` (à cause des variantes fautives). Le terme couvre aussi les tokens : `7777` et `"John Doe"` dans un `assertEquals`. | 300-301 |
| **G26** | Be Precise | Prendre chaque décision de façon précise, en connaissant la raison et le traitement des exceptions. | Premier match ≠ match unique ; flottants pour la monnaie, jugés presque criminels ; verrouillage si concurrence ; `List` plutôt que `ArrayList` ; ni tout `protected` ni tout public ; vérifier les `null`. Entiers ou classe `Money`. | 301 |
| **G27** | Structure over Convention | Faire respecter une décision de conception par la structure plutôt que par la convention. | Une hiérarchie avec méthodes abstraites contraint davantage qu'un `switch` sur une enum bien nommée : personne n'est forcé de réécrire le `switch` de la même façon, la classe de base force l'implémentation. | 301 |
| **G28** | Encapsulate Conditionals | Extraire une fonction qui explique l'intention du conditionnel. | `if (shouldBeDeleted(timer))` plutôt que `if (timer.hasExpired() && !timer.isRecurrent())`. | 301 |
| **G29** | Avoid Negative Conditionals | Exprimer les conditions en positif quand c'est possible. | `if (buffer.shouldCompact())` plutôt que `if (!buffer.shouldNotCompact())`. Le négatif est juste un peu plus difficile à lire. | 302 |
| **G30** | Functions Should Do One Thing | Découper les fonctions à plusieurs sections en fonctions qui font une seule chose. | `pay()` boucle, teste le jour de paie et paie : trois choses. Extraire `payIfNecessary` et `calculateAndDeliverPay`. Renvoi à « Do One Thing », p. 35. | 302 |
| **G31** | Hidden Temporal Couplings | Ne pas cacher l'ordre obligatoire des appels ; le rendre visible par les arguments. | `MoogDiver` : saturer le gradient, réticuler les splines, plonger. La version corrigée fait circuler les résultats de l'un à l'autre. Voir le zoom. | 302-303 |
| **G32** | Don't Be Arbitrary | Avoir une raison pour chaque structure, et que la structure la communique. | `AliasLinkWidget.VariableExpandingWidgetRoot` niche une classe publique sans besoin : les classes publiques non utilitaires vont au niveau supérieur du package. Une structure arbitraire invite les autres à la changer. | 303-304 |
| **G33** | Encapsulate Boundary Conditions | Regrouper le traitement des bornes en un seul endroit. | `level + 1` répété deux fois dans FIT ; extraire `int nextLevel = level + 1;`. Éviter la dispersion des `+1` et `-1`. | 304 |
| **G34** | Functions Should Descend Only One Level of Abstraction | Toutes les instructions d'une fonction au même niveau, un cran sous l'opération décrite par son nom. | Le plus difficile à interpréter et à suivre. `HruleWidget.render` mélange la notion de taille et la syntaxe HTML. Voir le zoom. | 304-306 |
| **G35** | Keep Configurable Data at High Levels | Les constantes de configuration connues au niveau haut ne doivent pas être enterrées dans une fonction basse. | `DEFAULT_PATH`, `DEFAULT_ROOT`, `DEFAULT_PORT`, `DEFAULT_VERSION_DAYS` en tête de `Arguments`, passés vers le bas ; pas de `if (arguments.port == 0) // use 80 by default` au fond du système. | 306 |
| **G36** | Avoid Transitive Navigation | Un module ne doit connaître que ses collaborateurs immédiats. | `a.getB().getC().doSomething()` viole la *Law of Demeter* (les Pragmatic Programmers disent « Writing Shy Code »). Préférer `myCollaborator.doSomething()`. | 306-307 |

### Zooms sur les entrées à plusieurs niveaux

#### G1 — Le mélange des langages

Le cas Java est simple : un fichier peut contenir du XML, du HTML, du YAML, du JavaDoc, de l'anglais et du JavaScript. Le cas JSP est le vrai test : HTML, Java, syntaxe de tag library, commentaires anglais, Javadoc, XML et JavaScript dans le même fichier. Martin ne demande pas l'impossible — un seul langage par fichier — il demande de **minimiser le nombre et l'étendue** des langages annexes.

Le jugement est gradué : le mélange est au mieux confus, au pire négligé. La règle n'est donc pas une interdiction mais une direction, et le chapitre ne dit ni comment découper un JSP, ni où placer le JavaScript, ni quel outil de templating utiliser. C'est une entrée de diagnostic, pas de solution.

#### G2 — Le comportement évident et la confiance

Le *Principle of Least Surprise* n'est pas défini dans le chapitre ; il est seulement illustré par `DayDate.StringToDay`. L'attente raisonnable porte sur trois choses : la traduction du nom complet, celle des abréviations usuelles, et l'insensibilité à la casse. Aucune n'est explicitement spécifiée par la signature ; toutes découlent du nom.

Le coût d'un comportement manquant n'est pas fonctionnel mais **épistémique** : les lecteurs et les utilisateurs ne peuvent plus se fier à leur intuition sur les noms de fonctions. Ils perdent confiance dans l'auteur et doivent lire les détails de l'implémentation. C'est le même mécanisme que G20 (le nom doit dire ce qu'il fait) et N7 (le nom doit dire les effets de bord) : un nom est un contrat, et un contrat non tenu oblige à tout vérifier.

La difficulté pratique est que « évident » dépend du domaine et de la culture de l'équipe. Un agent ne peut pas trancher seul ce qui est évident pour les utilisateurs d'une API métier ; il peut en revanche signaler l'écart entre le nom et les cas réellement traités.

#### G5 — Duplication : trois formes, un même remède

Le texte distingue trois formes par ordre de subtilité croissante :

1. **Blocs identiques copiés-collés** — le cas visible, à remplacer par de simples méthodes.
2. **Chaînes `switch/case` ou `if/else` répétées** dans plusieurs modules, testant toujours le même jeu de conditions — à remplacer par du polymorphisme.
3. **Modules aux algorithmes semblables mais sans lignes communes** — c'est encore de la duplication, à traiter par `TEMPLATE METHOD` ou `STRATEGY`.

Martin élargit ensuite la thèse : la plupart des design patterns des quinze dernières années sont des manières connues d'éliminer de la duplication ; les formes normales de Codd font la même chose pour les schémas de base de données ; l'orienté objet et la programmation structurée sont eux aussi des stratégies d'organisation et d'élimination de la duplication. La conséquence pratique est que G5 n'autorise pas seulement l'extraction de méthodes : elle autorise, et parfois exige, un changement de structure.

> « Every time you see duplication in the code, it represents a missed opportunity for abstraction. » (p. 289)

#### G6 — `Stack.percentFull()` : l'abstraction mal placée

L'exemple est une interface `Stack` avec `pop`, `push` et `percentFull`. Les deux premières sont au bon niveau ; la troisième ne l'est pas, parce que beaucoup d'implémentations de pile ne peuvent pas connaître leur remplissage. Elle devrait vivre dans une interface dérivée, `BoundedStack`.

Le contre-argument — « il suffit de retourner zéro pour une pile non bornée » — est refusé : aucune pile n'est réellement sans borne, et vérifier `percentFull() < 50.0` ne protège pas d'une `OutOfMemoryException`. Retourner zéro serait mentir. La leçon dépasse les classes : le même découpage vaut pour les fichiers sources, les composants et les modules, et la séparation doit être **complète** — pas de constante, variable ou utilitaire d'implémentation dans la classe de base.

> « The point is that you cannot lie or fake your way out of a misplaced abstraction. » (p. 291)

#### G7 — Base et dérivées : le critère est le déploiement

La règle générale est que la classe de base ignore les noms de ses dérivées. L'exception est précise : un nombre de dérivées strictement fixe, un code de sélection dans la base, et un déploiement conjoint dans le même JAR — le cas typique étant la machine à états finis. Martin ajoute que, dans ce cas, base et dérivées sont fortement couplées et changent ensemble.

Le critère opérationnel n'est donc pas l'héritage mais le **déploiement** : si les dérivées peuvent partir dans un autre JAR, la base ne doit rien en savoir. C'est ce qui permet de redéployer un composant sans toucher la base, donc de réduire l'impact d'un changement. La formule du texte — l'impact d'un changement s'en trouve fortement diminué — vaut comme test : si modifier une dérivée oblige à reconstruire et redéployer la base, le couplage est réel, même s'il est caché.

#### G8 et G13 — La surface exposée et le bon propriétaire

G8 traite de la **quantité** d'information exposée ; G13 du **lieu** où elle est déclarée. Les deux se rejoignent : un module bien défini a une interface petite, et ses éléments vivent chez leur propriétaire naturel. Martin donne trois critères informels : moins de méthodes, moins de variables connues, moins de champs d'instance. Il ajoute les `protected`, souvent multipliés pour les sous-classes sans besoin réel.

G13 fournit les exemples qui rendent la règle concrète : une enum générale ne se niche pas dans une classe spécifique, sinon toute l'application doit connaître cette classe ; une fonction statique d'usage général ne se déclare pas dans une classe particulière. Le mécanisme fautif est toujours le même — un placement choisi pour la commodité du moment, puis oublié. Le remède est une question unique : quel module est le propriétaire naturel de ce symbole ?

#### G14 — Feature Envy : le cas typique et l'exception

`HourlyPayCalculator.calculateWeeklyPay(HourlyEmployee e)` tire de `e` son taux, ses dixièmes travaillés, calcule heures normales et supplémentaires, et rend un `Money`. La méthode « envie » la portée de `HourlyEmployee` : elle aimerait être à l'intérieur pour accéder directement aux données qu'elle manipule. En règle générale, ce couplage expose les internes d'une classe à une autre et doit disparaître.

L'exception est instructive : `HourlyEmployeeReport.reportHours()` lit aussi les données de `HourlyEmployee`, et c'est légitime. Déplacer le format du rapport dans `HourlyEmployee` couplerait l'employé au format d'affichage et violerait plusieurs principes — la note 7 cite SRP, OCP et Common Closure Principle. Autrement dit, le critère n'est pas « qui lit les données » mais « où doit vivre la connaissance ». Un objet de présentation a le droit d'envier ; un calculateur de paie, non.

#### G17 — Où placer `PI` ?

L'exemple est volontairement modeste, et c'est ce qui le rend utile. `PI` pourrait aller dans `Math`, dans `Trigonometry` ou dans `Circle` ; la réponse de Martin est celle du lecteur : là où sont déclarées les fonctions trigonométriques. De même, `OVERTIME_RATE` appartient à `HourlyPayCalculator`, pas à une classe de constantes générales.

Le cas du total d'heures est plus subtil, parce qu'il oppose deux emplacements plausibles. Le calcul peut se faire au moment du rapport (`getTotalHours`) ou à l'acceptation des feuilles de temps (`saveTimeCard`). Le nom arbitre : seul `getTotalHours` implique le calcul. Si la performance impose un total courant, le nom doit le dire — `computeRunningTotalOfHours` — pour que le lecteur ne cherche pas le calcul là où il n'est pas. Le critère de G17 est donc la **surprise**, pas la proximité physique du code.

#### G21 — Comprendre, pas seulement faire passer

Le texte commence par une observation de pratique : beaucoup de code bizarre est écrit parce que personne n'a pris le temps de comprendre l'algorithme, et qu'on a empilé des `if` et des flags jusqu'à ce que « ça marche ». Martin ne condamne pas cette exploration — il la dit souvent nécessaire — mais il refuse de la laisser en l'état : les guillemets autour de « work » doivent disparaître.

La note 10 précise la distinction, et c'est la partie la plus utile de l'entrée : savoir **comment** le code fonctionne n'est pas savoir si l'algorithme **convient** au problème. On peut être légitimement incertain de l'adéquation d'un algorithme ; on ne peut pas être incertain de ce que son propre code fait. La sortie de l'incertitude est le refactoring vers une forme assez expressive pour que le fonctionnement soit évident.

#### G22 — La dépendance logique et le Listing 17-1

Le listing est présent dans la source (p. 298-299). `HourlyReporter` collecte des `LineItem` et les remet à un `HourlyReportFormatter` toutes les 55 lignes (`PAGE_SIZE = 55`). Le défaut est que la taille de page appartient au formateur, pas au rapport : `HourlyReporter` fait une **supposition** sur ce que le formateur sait gérer. C'est une dépendance logique, doublée d'une responsabilité mal placée (G17).

Le remède est mécanique : ajouter `getMaxPageSize()` à `HourlyReportFormatter` et appeler cette méthode au lieu de la constante. La dépendance devient physique — visible dans la signature et dans l'appel — au lieu d'être une convention implicite que seule la lecture des deux classes révèle.

#### G23 — « ONE SWITCH » et la tension avec le chapitre 6

Le chapitre 6 défend les `switch` là où l'ajout de fonctions est plus probable que l'ajout de types. G23 ne l'oublie pas : il commence par reconnaître que la recommandation peut sembler étrange. Sa thèse est double : la plupart des gens choisissent le `switch` parce que c'est la solution de force brute, pas parce qu'elle convient ; et les cas où les fonctions sont plus volatiles que les types sont relativement rares. D'où la formule : tout `switch` doit être suspect.

La règle opérationnelle est **ONE SWITCH** : au plus un `switch` par type de sélection, et ses cas doivent créer les objets polymorphes qui prennent le relais partout ailleurs. Un second `switch` sur le même type signale que la décision n'a pas été convertie en objet.

> « Every switch statement should be suspect. » (p. 299)

#### G25 — Les exceptions des nombres magiques

Le chapitre est ici plus nuancé que sa réputation. Trois exemples sont explicitement dispensés de constante nommée : `feetWalked / 5280.0`, `hourlyRate * 8`, `radius * Math.PI * 2`. Le raisonnement est celui du lecteur : `5280` est unique et universellement reconnu ; `8` s'insère dans une formule qui se lit bien ; `2` n'a aucun sens à nommer. Ajouter `FEET_PER_MILE`, `WORK_HOURS_PER_DAY` et `TWO` alourdirait la lecture sans rien clarifier.

`Math.PI` est l'exception inverse, et instructive : la valeur est reconnaissable, mais le risque de faute de frappe est trop grand. Le texte cite une variante erronée, `3.1415927535890793`, que l'œil corrige automatiquement tant elle ressemble à π. C'est précisément pourquoi il faut une constante unique : elle empêche aussi la coexistence de `3.14`, `3.14159` et `3.142`.

Enfin, « magic number » couvre tout token non auto-descriptif. Dans `assertEquals(7777, Employee.find("John Doe").employeeNumber())`, les deux arguments sont magiques : l'identifiant et le nom. La correction montre que la constante peut porter du sens métier (`HOURLY_EMPLOYEE_ID`, `HOURLY_EMPLOYEE_NAME`), pas seulement une valeur.

#### G26 — La précision comme décision

G26 est une liste de décisions concrètes, chacune avec son alternative précise : premier match contre unicité vérifiée ; flottant contre entier (ou classe `Money`) pour la monnaie ; absence de verrou contre verrouillage ; `ArrayList` contre `List` ; `protected` par défaut contre visibilité choisie ; `null` supposé contre `null` vérifié.

Le texte ne demande pas la perfection, il demande la conscience : savoir pourquoi la décision a été prise et comment les exceptions seront traitées. La formule finale est dure : l'ambiguïté et l'imprécision viennent soit d'un désaccord, soit de la paresse ; dans les deux cas, elles doivent être éliminées.

> « Ambiguities and imprecision in code are either a result of disagreements or laziness. » (p. 301)

Le lien avec G3 est direct : une frontière non testée est une imprécision, pas seulement un oubli de test.

#### G30 — `pay()` : trois choses dans une boucle

La version d'origine fait trois choses en un seul corps : elle boucle sur les employés, vérifie si c'est le jour de paie, et paie. La boucle est une chose, la condition une autre, le paiement une troisième. La version corrigée garde la boucle dans `pay()`, délègue la condition à `payIfNecessary(e)`, puis le calcul et la livraison à `calculateAndDeliverPay(e)`.

L'intérêt n'est pas la longueur — le code d'origine est court — mais la **nommabilité** : chaque étape reçoit un nom, et ce nom peut être discuté, testé, remplacé. C'est le critère pratique de G30 : si les sections d'une fonction ne peuvent pas être nommées sans employer « et », elle fait plus d'une chose. Noter que le découpage produit trois fonctions, dont deux privées, et ne change pas le comportement observable.

#### G31 — Le « bucket brigade » temporel

`MoogDiver.dive(reason)` appelle `saturateGradient()`, `reticulateSplines()`, `diveForMoog(reason)`. L'ordre est obligatoire — réticuler des splines non saturées lève `UnsaturatedGradientException` — mais rien dans le code ne l'impose. Un autre programmeur peut appeler les trois méthodes dans le désordre, et le compilateur ne dira rien.

La correction fait circuler les résultats : `Gradient gradient = saturateGradient()`, `List<Spline> splines = reticulateSplines(gradient)`, `diveForMoog(splines, reason)`. Chaque fonction produit ce que la suivante exige, donc l'appel dans le désordre devient impossible. Martin concède que cela augmente la complexité syntaxique, et assume : cette complexité expose la complexité temporelle réelle. Il laisse les champs d'instance en place, supposés nécessaires à des méthodes privées, mais tient à garder les arguments pour rendre le couplage explicite.

#### G32 et G33 — Structure lisible, bornes nommées

G32 ne demande pas une structure particulière : il demande que la structure **communique sa raison**. Une classe publique nichée dans une autre sans nécessité (`AliasLinkWidget.VariableExpandingWidgetRoot`) force des classes sans rapport à connaître `AliasLinkWidget` ; la convention est de la mettre au niveau supérieur du package. Une structure arbitraire n'est pas seulement laide, elle est instable : les autres se sentent autorisés à la modifier.

G33 est un cas particulier de G10 et G19 appliqué aux bornes. Dans FIT, `level + 1` apparaît deux fois — dans la condition et dans l'appel. La variable `nextLevel` ne fait pas que raccourcir : elle nomme la borne, la rend vérifiable et empêche les deux occurrences de diverger. Le critère : si un `+1` ou un `-1` apparaît plus d'une fois, il mérite un nom.

```java
int nextLevel = level + 1;
if (nextLevel < tags.length) {
    parts = new Parse(body, tags, nextLevel, offset + endTag);
    body = null;
}
```

#### G34 — Trois versions de `HruleWidget.render`

La première version construit la balise à la main :

```java
StringBuffer html = new StringBuffer("<hr");
if (size > 0)
    html.append(" size=\"").append(size + 1).append("\"");
html.append(">");
return html.toString();
```

Deux niveaux d'abstraction s'y mélangent : la notion qu'une règle horizontale a une taille, et la syntaxe de la balise `HR`. La deuxième version introduit `HtmlTag` mais laisse `""+(size+1)` dans `render` : la construction de la balise est séparée, l'interprétation et le formatage de la taille ne le sont pas. La troisième extrait `hrSize(int height)` et renomme le champ `size` en `extraDashes`, ce qui dit sa vraie nature.

C'est cette dernière séparation qui révèle un bug : le code d'origine émettait `<hr>` sans barre oblique fermante, alors que `HtmlTag` respectait déjà XHTML. Leçon annexe, explicitement tirée : découper par niveaux d'abstraction fait apparaître des lignes de découpage que la structure précédente masquait.

#### G36 — La navigation transitive et la rigidité

`a.getB().getC().doSomething()` n'est pas seulement une chaîne d'appels : c'est la preuve que le module connaît la carte du système. La conséquence est architecturale. Pour interposer un objet `Q` entre `B` et `C`, il faut retrouver chaque occurrence de `a.getB().getC()` et la réécrire en `a.getB().getQ().getC()`. Plus il y a d'occurrences, plus l'architecture est rigide — non par choix, mais parce que trop de modules savent trop de choses.

Le remède est que le collaborateur immédiat offre le service demandé : `myCollaborator.doSomething()`. Martin rattache l'entrée à la *Law of Demeter* et à l'expression des Pragmatic Programmers, « Writing Shy Code ». Le lien avec G8 est net : moins un module expose, moins les autres peuvent naviguer à travers lui.

## 5. Java (J1-J3) — p. 307-309

Trois entrées spécifiques au langage, dont deux sur les imports et une sur les enums, cette dernière explicitement datée de Java 5. Elles se lisent comme des conseils de couplage, pas de style.

| # | Nom | Règle | Exemple / nuance | p. |
|---|---|---|---|---|
| **J1** | Avoid Long Import Lists by Using Wildcards | Dès que deux classes d'un même package sont utilisées, importer le package entier. | `import package.*;` est une collaboration déclarée, pas une dépendance dure : la classe nommée doit exister, le package non. Exceptions : conflits de noms entre packages (qualifier alors explicitement) et recherche de mocks dans du legacy — cas rare ; les IDE convertissent les wildcards en imports spécifiques d'une commande. | 307 |
| **J2** | Don't Inherit Constants | Ne pas faire hériter d'une interface pour récupérer ses constantes. | `PayrollConstants` avec `TENTHS_PER_WEEK` et `OVERTIME_RATE`, héritée par `Employee` : les constantes sont cachées au sommet de la hiérarchie. Remplacer par `import static PayrollConstants.*;`. | 307-308 |
| **J3** | Constants versus Enums | Utiliser les enums plutôt que des `public static final int`. | Le sens d'un `int` se perd, celui d'une enum est nommé. Une enum peut avoir méthodes et champs : `HourlyPayGrade` déclare `rate()` abstraite et une implémentation par constante (`APPRENTICE` 1.0, `LEUTENANT_JOURNEYMAN` 1.2, `JOURNEYMAN` 1.5, `MASTER` 2.0). | 308-309 |

La faute de frappe `LEUTENANT_JOURNEYMAN` est dans la source (p. 309) ; elle n'est pas une convention de nommage à reproduire.

**Le fil de J1-J3 est le couplage, pas l'esthétique.** Un import spécifique crée une dépendance dure : la classe doit exister à la compilation. Un import de package élargit seulement le chemin de recherche des noms, donc il ne crée pas de dépendance équivalente. C'est pourquoi J1 préfère `import package.*;` dès deux classes utilisées, et pourquoi l'exception des homonymes est traitée par qualification explicite plutôt que par import massif.

J2 est un cas de couplage par héritage : `Employee implements PayrollConstants` fait remonter des constantes au sommet de la hiérarchie, où leur origine devient invisible depuis les feuilles. Le remède — `import static PayrollConstants.*;` — conserve l'accès sans imposer une relation d'héritage. J3 prolonge : une enum nommée porte son sens, et peut porter du comportement, comme `HourlyPayGrade.rate()`. Le chapitre ne discute pas le coût de J1 sur les builds incrémentaux, ni les conventions des IDE modernes, qui ont souvent inversé la préférence.

## 6. Names (N1-N7) — p. 309-313

Sept entrées qui reprennent le chapitre 2 en format court. Le fil directeur : un nom est un outil de conception, pas une étiquette, et il doit être réévalué quand le sens du code dérive.

| # | Nom | Règle | Exemple / nuance | p. |
|---|---|---|---|---|
| **N1** | Choose Descriptive Names | Prendre le temps de choisir un nom descriptif, et réévaluer son à-propos à mesure que le logiciel évolue. | Le bowling anonyme (`x`, `q`, `z`, `kk`, `l`) devient `score()`, `frame`, `isStrike(frame)`, `nextTwoBallsForStrike(frame)`. La version nommée est même moins complète, et pourtant immédiatement compréhensible. | 309-310 |
| **N2** | Choose Names at the Appropriate Level of Abstraction | Ne pas nommer l'implémentation ; nommer au niveau d'abstraction de la classe ou de la fonction. | `Modem.dial(String phoneNumber)` suppose un modem téléphonique ; `connect(String connectionLocator)` couvre le câble, l'USB et le reste. | 311 |
| **N3** | Use Standard Nomenclature Where Possible | S'appuyer sur les conventions existantes : patterns, langage, vocabulaire du projet. | `AutoHangupModemDecorator` pour un DECORATOR, `toString` en Java, et le *ubiquitous language* d'Eric Evans pour le domaine. | 311-312 |
| **N4** | Unambiguous Names | Choisir des noms qui lèvent l'ambiguïté sur ce que font la fonction ou la variable. | `doRename()` contient un appel à `renamePage()` : la différence est invisible. `renamePageAndOptionallyAllReferences` est long, mais appelé d'un seul endroit, et sa valeur explicative l'emporte. | 312 |
| **N5** | Use Long Names for Long Scopes | La longueur du nom suit la longueur de la portée. | `i` et `j` conviennent sur cinq lignes (`for (int i=0; i<n; i++)`) ; les remplacer par `rollCount` obscurcit. Plus la portée est longue, plus le nom doit être long et précis. | 312 |
| **N6** | Avoid Encodings | Ne pas encoder le type ou la portée dans le nom. | Préfixes `m_` ou `f`, encodages de sous-système comme `vis_` : inutiles, distrayants, redondants avec l'outillage moderne. Le texte parle de « pollution hongroise » des noms. | 312-313 |
| **N7** | Names Should Describe Side-Effects | Le nom doit décrire tout ce que la fonction, la variable ou la classe fait ou est. | `getOos()` crée l'`ObjectOutputStream` s'il n'existe pas : le nom cache un effet de bord. `createOrReturnOos` le dit. | 313 |

> « Names in software are 90 percent of what make software readable. » (p. 309)

**N1 est l'exemple le plus long du chapitre, et le plus convaincant.** Le programme de bowling anonyme (`x`, `q`, `z`, `kk`, `l`) est remplacé par une version nommée qui est *moins complète* et pourtant immédiatement lisible. Martin en tire une thèse forte : les noms bien choisis ajoutent une couche de description à la structure du code, au point qu'on peut inférer l'implémentation des fonctions appelées (`isStrike`) avant de les lire. C'est un argument de prédictibilité, pas d'élégance.

N5 corrige l'excès inverse : la brièveté est une vertu dans une petite portée. `i` dans une boucle de cinq lignes est parfait ; `rollCount` y ajoute du bruit. La règle est relative à la distance entre déclaration et usage, ce qui la rend incompatible avec toute longueur minimale fixe. N6 vise les encodages (`m_`, `f`, `vis_`) que l'outillage rend redondants ; N7 rappelle qu'un nom doit couvrir les effets de bord, pas seulement l'action principale.

## 7. Tests (T1-T9) — p. 313-314

Neuf entrées, dont aucune ne définit la manière d'écrire un test : toutes portent sur la **couverture**, la **détection** et la **vitesse**. Elles recoupent le chapitre 9 sans le citer.

| # | Nom | Règle | Exemple / nuance | p. |
|---|---|---|---|---|
| **T1** | Insufficient Tests | Tester tout ce qui peut casser. | « Ça a l'air suffisant » n'est pas une métrique. Une suite est insuffisante tant qu'une condition n'est pas explorée ou un calcul validé. | 313 |
| **T2** | Use a Coverage Tool! | Utiliser un outil de couverture pour révéler les trous. | L'IDE marque en vert les lignes couvertes, en rouge les autres ; les corps de `if` et de `catch` non exercés deviennent visibles. | 313 |
| **T3** | Don't Skip Trivial Tests | Écrire aussi les tests triviaux. | Faciles à écrire, et leur valeur documentaire dépasse leur coût. | 313 |
| **T4** | An Ignored Test Is a Question about an Ambiguity | Un test ignoré est une question sur une ambiguïté des exigences. | Test commenté ou `@Ignore` selon que l'ambiguïté porte sur quelque chose qui compilerait ou non. | 313 |
| **T5** | Test Boundary Conditions | Tester spécialement les bornes. | Le milieu d'un algorithme est souvent juste, les frontières mal jugées. | 314 |
| **T6** | Exhaustively Test Near Bugs | Tester exhaustivement autour d'un bug trouvé. | Les bugs se regroupent : le bug trouvé est rarement seul. | 314 |
| **T7** | Patterns of Failure Are Revealing | Lire les motifs d'échec, pas seulement les échecs. | Tous les tests avec une entrée de plus de cinq caractères échouent ? Tout second argument négatif échoue ? Voir l'exemple `SerialDate`, p. 267. | 314 |
| **T8** | Test Coverage Patterns Can Be Revealing | Lire aussi ce que les tests **qui passent** exécutent. | Le motif de couverture des tests verts éclaire la cause des tests rouges. | 314 |
| **T9** | Tests Should Be Fast | Garder les tests rapides. | Sous pression, ce sont les tests lents qui disparaissent de la suite. | 314 |

> « Bugs tend to congregate. » (p. 314)

> « A slow test is a test that won't get run. » (p. 314)

T2 ne fixe aucun seuil, et T1 non plus : le chapitre prescrit l'exhaustivité des conditions, pas un pourcentage. Cette absence est cohérente avec la conclusion, mais elle rend les deux entrées inopérantes sans jugement humain.

**T4 est la seule entrée qui traite du test comme document de question.** Quand les exigences sont ambiguës, le test ignoré (ou commenté) matérialise la question ; le choix entre `@Ignore` et commentaire dépend de la nature de l'ambiguïté — si elle empêche la compilation, il faut commenter, sinon `@Ignore` suffit. Le test n'est donc pas seulement un vérificateur : c'est un emplacement où l'incertitude est consignée.

**T7 et T8 se lisent ensemble.** T7 regarde les échecs et cherche un motif (taille d'entrée, signe, valeur limite) ; T8 regarde la couverture des tests qui passent pour comprendre pourquoi d'autres échouent. Les deux supposent une suite ordonnée et complète, ce qui renvoie à T1. Le chapitre ne mentionne ni le TDD, ni F.I.R.S.T., ni le chapitre 9 : les entrées sont autonomes et brèves, parfois au prix d'un lien avec le reste du livre.

**T1 et T2 : l'exhaustivité, pas le chiffre.** T1 ne demande pas « beaucoup de tests » mais que toute condition explorable le soit et que tout calcul soit validé ; la difficulté est qu'« explorable » n'est pas défini. T2 apporte le seul instrument concret du chapitre : l'outil de couverture, qui rend visibles les corps de `if` et de `catch` jamais exécutés. Aucun seuil n'est donné, et c'est cohérent : la couverture révèle des trous, elle ne prouve pas la correction. Un code couvert à 100 % peut n'avoir jamais été testé sur ses bornes (T5).

## 8. Conclusion (p. 314)

La conclusion désarme l'objection que le catalogue appelle lui-même : la liste n'est pas complète, et Martin doute qu'elle puisse jamais l'être. Ce n'est pas un défaut, parce que la complétude n'est pas le but. Ce que la liste fait, c'est **impliquer un système de valeurs** — et ce système a été le sujet du livre entier.

La thèse finale est anti-prescriptive : le code propre ne s'écrit pas en suivant un ensemble de règles, et on ne devient pas artisan en apprenant une liste d'heuristiques. Le professionnalisme et l'artisanat viennent de valeurs qui produisent des disciplines. Autrement dit, les 66 entrées sont les **symptômes** d'un système de valeurs, pas le système lui-même : appliquées sans les valeurs, elles deviennent une checklist de conformité, exactement ce que le chapitre refuse.

> « Clean code is not written by following a set of rules. » (p. 314)

**Le système de valeurs n'est pas énuméré.** Martin affirme que la liste implique un système de valeurs, que ce système a été le sujet du livre, et que le professionnalisme vient de valeurs qui produisent des disciplines. Mais il ne donne pas la liste de ces valeurs dans le chapitre. Le lecteur doit les reconstituer à partir des entrées : soin du lecteur, refus de la duplication, honnêteté de l'abstraction, préférence pour la structure, respect des conventions de l'équipe. C'est une conclusion rhétorique efficace, et volontairement non opérationnelle.

**Une conséquence pour l'usage du catalogue.** Si les entrées sont des symptômes et non des règles, alors la conformité mécanique n'est pas un critère de réussite. Un code qui satisfait les 66 entrées peut rester mauvais — le chapitre ne prétend pas le contraire. Inversement, un code qui en viole plusieurs peut être bon si les violations sont justifiées et comprises. C'est exactement la différence entre une heuristique et une norme.

La bibliographie (p. 315) liste sept références : `[Refactoring]`, `[PRAG]`, `[GOF]`, `[Beck97]`, `[Beck07]`, `[PPP]`, `[DDD]`. La mise en page de la source est dégradée pour `[PPP]` — l'éditeur et l'année sont détachés du titre, et l'entrée `[DDD]` s'intercale — mais le contenu se reconstitue sans ambiguïté. Toutes sont citées en note de bas de page dans le corps du chapitre, mais aucune n'y est développée.

---

## Ce que le chapitre ne dit pas

**Aucune métrique, aucun seuil.** Pas de nombre maximal d'arguments au-delà de « plus de trois est très douteux », pas de taille de fonction, pas de pourcentage de couverture, pas de durée pour T9, pas de nombre de tests. Le catalogue est qualitatif de bout en bout, et les quelques chiffres qu'il contient (`55`, `400`, `1.5`, `5280`) sont des exemples, pas des normes.

**Aucune priorisation.** Les entrées sont à plat, dans un ordre qui suit approximativement les chapitres. La seule hiérarchie est locale à G5. Le chapitre ne dit pas si une duplication vaut mieux qu'un commentaire obsolète, ni si G6 coûte plus cher que C1. Un lecteur qui cherche « par quoi commencer » ne trouvera pas de réponse.

**Aucun critère de faux positif.** Les exceptions sont dispersées dans le texte (G7, G14, G18, G23, G25, J1), jamais rassemblées en règles de recevabilité. Rien n'indique comment distinguer une duplication réelle d'une coïncidence de forme, ni un `switch` légitime d'un `switch` paresseux, sinon le jugement du lecteur.

**Aucune méthode de détection.** Le catalogue nomme des smells, il ne fournit pas d'outil, de métrique ou de requête pour les trouver. T2 renvoie à un outil de couverture, sans nom ni seuil. Rien sur l'analyse statique, les linters, la revue automatisée, les métriques de complexité.

**Rien sur le coût ni sur le calendrier.** Le chapitre ne dit jamais combien de temps prend un refactoring, ni comment arbitrer face à une échéance, ni comment vendre la correction à un management. G24 suppose une équipe mature ; E1 et E2 supposent une organisation qui investit dans l'outillage. Aucune de ces hypothèses n'est discutée.

**Rien sur le legacy à grande échelle.** C5 et F4 renvoient au VCS comme filet, ce qui suppose un historique propre et un droit de suppression. G1 recommande un seul langage par fichier sans traiter les JSP, les templates ou le code généré comme des cas structurels. Aucune entrée ne traite la migration progressive, les *strangler patterns* ou le code qu'on ne peut pas supprimer parce qu'un appelant externe en dépend.

**Rien sur les langages autres que Java.** Les entrées « Java » sont explicitement locales ; mais G18 (statique), G23 (polymorphisme), J3 (enums) et une partie de N3 (`toString`) sont formulées dans les termes de Java. Le chapitre ne dit pas ce qui se transpose à un langage fonctionnel, à un langage à prototypes ou à un DSL.

**Rien sur l'observation empirique.** L'argument est l'expérience de l'auteur — il a compilé la liste en parcourant plusieurs programmes — pas une étude. L'anecdote de Tchernobyl (G4) est rhétorique. La phrase sur les 90 % (N1) n'est pas sourcée. Ce n'est pas une faiblesse en soi, mais cela interdit de présenter le catalogue comme une preuve.

**Rien sur la complétude, assumée.** Le chapitre le dit lui-même : la liste ne peut probablement pas être complète. Il faut donc la lire comme un ensemble ouvert, et non comme une norme à saturer.

**Aucune définition du smell.** Fowler est cité en ouverture, mais le chapitre ne définit jamais ce qu'est un smell, ni ne distingue un smell de conception d'un smell de code. Le lecteur doit inférer la définition de l'usage : un écart entre ce que le code montre et ce qu'il devrait montrer.

**Aucun test exemple pour T1-T9.** Les entrées Tests, comme Environment et Functions, ne sont illustrées par aucun listing. T2 renvoie à un outil sans le nommer, T7 à un exemple situé p. 267, mais aucun code de test n'est reproduit. Le chapitre suppose la lecture du chapitre 9.

**Aucune architecture.** G36 effleure la rigidité architecturale, G7 le déploiement par JAR, mais le catalogue reste au niveau du code et du module. Rien sur les couches, les services, les frontières de contexte, les dépendances entre systèmes. Un audit d'architecture ne peut pas s'appuyer sur ce chapitre seul.

**Aucun cas de conflit entre entrées.** Le texte reconnaît des exceptions locales, jamais des contradictions globales : que faire si G5 (extraire) et G30 (une seule chose) poussent dans des directions opposées ? Si G8 (cacher) et G36 (collaborateur immédiat) se contredisent sur l'API à exposer ? Ces arbitrages sont laissés au lecteur.

**Rien sur la mesure de l'effet.** Aucune entrée ne dit comment vérifier qu'une correction a amélioré les choses : pas de métrique avant/après, pas de définition du succès, pas de retour d'expérience. Le catalogue est un langage de diagnostic, pas un protocole d'évaluation.

## Lecture d'agent

**Trier avant de corriger.** Toutes les entrées ne coûtent pas pareil. Un tri utile, fondé sur le texte et non sur le catalogue, sépare trois familles :

| Famille | Entrées | Pourquoi |
|---|---|---|
| **Structurelle** | G5, G6, G7, G14, G22, G23, G26, G27, G30, G31, G34, G36 | Le remède change des frontières ou des dépendances ; coût élevé, bénéfice durable, risque de régression. |
| **Locale** | C1-C5, F1-F4, G9-G13, G15, G16, G19, G20, G25, G28, G29, G33, N1-N7 | Le remède est mécanique et réversible ; bon candidat à une passe de nettoyage. |
| **Tests et environnement** | E1, E2, T1-T9 | Le remède porte sur la suite de tests ou l'outillage : couverture, vitesse, exécution en une commande. Un agent seul ne peut pas la traiter. |

Cette table est une commodité de lecture, pas une hiérarchie du livre. Elle sert à éviter l'erreur la plus fréquente : proposer un renommage (N1) là où le problème est une abstraction mal placée (G6), ou l'inverse.

**Le geste minimal, puis la citation.** Pour chaque constat, l'agent devrait produire : l'entrée, la page, le symptôme localisé, le remède minimal, et ce qui reste à décider. « G30, p. 302 : `pay()` fait trois choses ; extraire `payIfNecessary` et `calculateAndDeliverPay` » est actionnable. « Ce code n'est pas propre » ne l'est pas. La page ancrée dans le livre permet à un humain de vérifier l'interprétation.

**Ne pas confondre smell et violation.** Le texte donne des contre-exemples explicites qu'un agent trop zélé transformera en dette imaginaire :

- **G14** : un objet de rapport a le droit de lire les données d'un employé ; déplacer le format dans l'employé serait pire.
- **G23** : un `switch` unique qui crée des objets polymorphes est conforme à ONE SWITCH ; le supprimer au nom du polymorphisme serait une régression.
- **G25** : `5280.0`, `* 8`, `* 2` et `Math.PI` sont des exceptions nommées ; les remplacer par des constantes ajoute du bruit.
- **G18** : `Math.max` est le bon statique ; l'heuristique ne demande pas de rendre tout non statique.
- **J1** : deux classes homonymes de packages différents exigent des imports explicites.
- **G7** : une hiérarchie à nombre fixe de dérivées, déployée dans un même JAR, est l'exception prévue.
- **G2** : « évident » dépend du domaine et de la culture de l'équipe ; l'agent ne peut pas décider seul de ce qui est évident pour les utilisateurs.

**Faux positifs fréquents, à instruire avant de signaler.** Une duplication de trois lignes dans deux tests n'est pas forcément G5 ; deux algorithmes similaires sans lignes communes le sont, mais le remède (`TEMPLATE METHOD`, `STRATEGY`) est une décision de conception, pas une extraction automatique. Un nom long (N5) n'est pas un défaut dans une portée longue. Un commentaire qui explique un *pourquoi* non évident n'est ni C3 ni C4. Un `catch` qui semble impossible peut être un point d'entrée défensif (G9 ne s'applique qu'au code réellement inatteignable). Un `getOos()` qui crée l'objet peut être un cache assumé — mais alors N7 demande de le nommer.

**Exemple de triage sur un diff.** Soit le fragment suivant, typique d'un ajout pressé :

```java
// last modified: 2023-11-02, author: JV
public int m_otCalc(Employee e, boolean flag) {
    int i = e.getTenthsWorked();
    if (flag)
        return i * e.getTenthRate()
             + (int) Math.round(0.5 * e.getTenthRate() * Math.max(0, i - 400));
    return i * e.getTenthRate();
}
```

Cinq constats, dans l'ordre où je les instruirais :

| Constat | Entrée | Pourquoi ce rang |
|---|---|---|
| La méthode appelle trois fois `getTenthRate()` et manipule `Employee` de l'extérieur | G14 | Structurel : la méthode est au mauvais endroit ; la déplacer règle aussi le nom. |
| `flag` sélectionne deux comportements | F3, G15 | Structurel : découper en deux méthodes supprime le booléen et la duplication du calcul de base. |
| `400` et `0.5` en clair | G25 | Local, mais lié au découpage : les constantes apparaîtront dans les méthodes extraites. |
| `m_otCalc` | N6, G16 | Local : renommer après le découpage, pas avant. |
| Le commentaire d'en-tête | C1 | Local et indépendant : supprimer, le VCS et le ticket suffisent. |

Le point important est l'ordre : renommer d'abord (`m_otCalc` → `calculateOvertimePay`) obligerait à renommer deux fois si le découpage change la nature de la méthode. La règle pratique est de traiter les changements de **frontière** avant les changements de **surface**. Le commentaire, lui, peut partir immédiatement : il ne dépend d'aucune décision.

**Quand ne rien signaler.** Un diff de trois lignes qui ajoute un `if` défensif, un test supplémentaire ou une constante nommée n'appelle pas d'audit. Le catalogue est fait pour le code qui sera relu et modifié, pas pour chaque écriture. Signaler douze entrées sur une fonction de dix lignes produit le même effet qu'aucun signalement : l'auteur cesse d'écouter. Mieux vaut une entrée structurelle bien étayée que six entrées locales.

**Ce qu'un agent doit refuser de faire sans validation humaine.** Supprimer du code « mort » (F4, G9) sans vérifier les appels réflexifs, les points d'entrée, les tests et les consommateurs externes. Renommer une API publique au nom de N4 ou N1 sans vérifier les appelants. Changer un `switch` en hiérarchie (G23) sans tests de comportement. Extraire une abstraction (G5, G6) avant que le changement soit réel : le livre lui-même prévient qu'une abstraction prématurée coûte plus qu'elle ne rapporte. Réorganiser un package (G13, G32) sans mesurer l'impact sur les builds.

**Priorisation suggérée, en l'absence de hiérarchie dans le livre.** D'abord ce qui bloque le feedback : E1, E2, T9 (si les tests ne tournent pas vite, rien d'autre ne tient). Ensuite ce qui propage le changement : G5, G6, G7, G22, G23, G36. Puis ce qui trompe le lecteur : G2, G16, G20, N1-N4, C2, C3. Enfin l'hygiène : C1, C5, G9, G12, G13, G25, G28, G29. Cette séquence est une extrapolation raisonnée, pas une prescription du chapitre — elle doit être annoncée comme telle dans un rapport.

**Le point aveugle à signaler.** Un audit fondé sur ce chapitre peut nommer des smells, citer une page et proposer un remède local. Il ne peut pas conclure sur la couverture réelle (T1, T2), la vitesse de la suite (T9), le coût d'un refactoring structurel, ni la légitimité d'une abstraction dans un domaine qu'il ne connaît pas (G2, G6, G14). Ces jugements exigent le contexte du projet. Le catalogue fournit le vocabulaire de la discussion, pas la décision.
