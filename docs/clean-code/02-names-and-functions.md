# Chapitres 2 et 3 — Noms et fonctions (p. 17-52)

Le chapitre 2 traite le nom comme la couche de compression du code : il doit porter le contexte qu'un lecteur n'a pas sous les yeux. Le chapitre 3 fait de la fonction l'unité où ce contexte se déploie, un niveau d'abstraction par fonction. Les deux chapitres partagent un même critère de réussite, le coût de lecture, mesuré au nombre de questions qu'un lecteur doit encore poser. Leurs règles sont presque toujours des signaux — un booléen en argument, un `switch`, un code d'erreur — plutôt que des interdits, et l'auteur le reconnaît explicitement. Le chapitre 2 est écrit par Tim Ottinger, le chapitre 3 par Robert C. Martin ; la différence de ton est sensible, le premier raisonne sur la langue, le second sur la refonte d'un fichier réel.

*Toutes les références `(p. N)` renvoient à la page imprimée, jamais à la page PDF.*

## Chapitre 2 — Meaningful Names (Tim Ottinger, p. 17-30)

L'ouverture est une constatation d'échelle : on nomme des variables, fonctions, arguments, classes, packages, fichiers, répertoires, jars, wars et ears ; c'en est partout, autant le faire bien (p. 17, paraphrase). Le chapitre ne propose pas une théorie du nom, mais une collection de règles de rédaction, dont plusieurs se contredisent si on les lit hors contexte.

### Tableau des règles

| Règle | Mauvais exemple | Bon exemple | Page |
|---|---|---|---|
| Révéler l'intention | `int d; // elapsed time in days` | `int elapsedTimeInDays;` | 18 |
| Ne pas désinformer | `accountList` alors que ce n'est pas une `List` ; `hp`, `aix`, `sco` | `accounts`, `accountGroup` | 19 |
| Éviter les variantes subtiles | `XYZControllerForEfficientHandlingOfStrings` / `...StorageOfStrings` | une différence visible sans relecture | 20 |
| Distinctions signifiantes | `a1`, `a2` ; `ProductInfo` / `ProductData` | `source`, `destination` | 21 |
| Prononçable | `genymdhms`, `DtaRcrd102`, `pszqint` | `generationTimestamp`, `recordId` | 22 |
| Recherchable | `7`, `e`, `34`, `5` | `MAX_CLASSES_PER_STUDENT`, `WORK_DAYS_PER_WEEK` | 22-23 |
| Pas d'encodage de type | `PhoneNumber phoneString` | pas d'encodage : le type est dans le type | 24 |
| Pas de préfixe de membre | `m_dsc` | `description` | 24 |
| Interfaces non encodées | `IShapeFactory` | `ShapeFactory` + `ShapeFactoryImp` | 24 |
| Pas de carte mentale | `r` pour l'URL privée de schéma et d'hôte | le nom du concept | 25 |
| Noms de classes | `Manager`, `Processor`, `Data`, `Info`, un verbe | `Customer`, `WikiPage`, `AddressParser` | 25 |
| Noms de méthodes | un nom sans verbe | `postPayment`, `deletePage`, `isPosted` | 25 |
| Pas de nom « cute » | `HolyHandGrenade`, `whack`, `eatMyShorts` | `DeleteItems`, `kill`, `abort` | 26 |
| Un mot par concept | `fetch` / `retrieve` / `get` pour la même idée | un seul verbe, appliqué partout | 26 |
| Pas de calembour | `add` pour insérer dans une collection | `insert`, `append` | 27 |
| Domaine solution | un terme métier là où le terme informatique existe | `AccountVisitor`, `JobQueue` | 27 |
| Domaine problème | un terme purement informatique pour un concept métier | le mot du métier | 27 |
| Contexte utile | `state`, `number`, `verb` isolés | classe `Address`, classe `GuessStatisticsMessage` | 27-29 |
| Pas de contexte gratuit | préfixe `GSD` sur toutes les classes ; `GSDAccountAddress` | `Address`, `PostalAddress`, `MAC`, `URI` | 29-30 |

### Ce que « révéler l'intention » veut dire

Le nom doit répondre aux grandes questions : pourquoi l'objet existe, ce qu'il fait, comment on s'en sert. D'où le critère opérationnel : « If a name requires a comment, then the name does not reveal its intent. » (p. 18). Le commentaire est traité comme un pansement sur un nom qui a échoué, pas comme un complément d'information.

L'exemple `getThem()` (p. 18) est instructif parce que le code est *simple* : trois variables, deux constantes, aucune expression compliquée. Le problème n'est pas la complexité mais ce que l'auteur appelle l'*implicity*, « the degree to which the context is not explicit in the code itself » (p. 18). Quatre questions restent sans réponse dans le source : que contient `theList`, que signifie l'indice zéro, que signifie `4`, à quoi sert la liste retournée (p. 18-19). Le renommage en `getFlaggedCells()` avec `gameBoard`, `STATUS_VALUE` et `FLAGGED` ne change pas un opérateur ni un niveau d'imbrication, et pourtant le code devient lisible (p. 19). La leçon de méthode : nommer, c'est déplacer du contexte depuis la tête du lecteur vers le texte.

Le mouvement suivant est le plus important du chapitre : remplacer `int[]` par une classe `Cell` dotée de `isFlagged()` (p. 19). Nommer un concept assez fort le fait devenir un type, et le type absorbe les nombres magiques. Autrement dit, la règle de nommage produit une règle de conception ; ce n'est pas un exercice cosmétique.

### Les tensions du chapitre 2

**Désinformation contre encodage du conteneur.** La règle naïve serait « appelez une liste une liste ». La note de bas de page la renverse : même si le conteneur *est* une `List`, il vaut probablement mieux ne pas encoder le type dans le nom (p. 19, n. 1). La règle réelle n'est donc pas « soyez exact sur le type » mais « nommez le concept, pas l'implémentation ». `accounts` bat `accountList` dans les deux cas, pour deux raisons différentes : mensonge dans un cas, couplage inutile dans l'autre.

**Longueur : trois règles qui se croisent.** Le chapitre affirme que les noms longs battent les noms courts pour la recherche (p. 22), que « The length of a name should correspond to the size of its scope » (p. 22-23, renvoi [N5]), et, à la page 30, que les noms courts sont généralement meilleurs *à condition d'être clairs*. Les trois tiennent ensemble si l'on comprend que la longueur se paie à la déclaration et se rembourse à chaque occurrence : un nom utilisé une fois dans trois lignes peut être court, un nom public utilisé partout doit être cherchable. Le corollaire implicite, jamais formulé ainsi : la longueur est une fonction de la fréquence d'usage, pas de l'importance du concept.

**Recherchable : la constante contre le nom.** Le critère est l'outil, pas l'élégance : `MAX_CLASSES_PER_STUDENT` se grep, `7` non, car le chiffre apparaît dans des noms de fichiers, d'autres constantes et des expressions sans rapport (p. 22). Le cas est pire pour un nombre long, où une inversion de chiffres crée un bug qui échappe à la recherche. La lettre `e` est disqualifiée comme variable parce qu'elle est la lettre la plus fréquente de l'anglais (p. 22). L'exemple de la page 23 est le plus démonstratif : `s += (t[j]*4)/5` devient une série de constantes nommées (`realDaysPerIdealDay`, `WORK_DAYS_PER_WEEK`, `NUMBER_OF_TASKS`) et la fonction s'allonge — l'auteur l'assume, en rappelant que `sum` lui-même n'est pas un bon nom mais qu'il est au moins cherchable. Le calcul imprimé contient une coquille (`realdays` au lieu de `realTaskDays`), signalée plus bas.


**Lettres seules.** « Single-letter names can ONLY be used as local variables inside short methods » (p. 22), et `i`, `j`, `k` restent tolérés comme compteurs de boucle par tradition, `l` jamais (p. 25). L'exception est explicitement fondée sur la convention, pas sur la lisibilité : c'est un aveu que la règle générale est probabiliste.

**Séries et bruit : la fausse distinction.** Trois procédés produisent des noms différents sans produire de sens différent. La série numérique (`a1`, `a2`, …, `aN`) est le contraire du nommage intentionnel : elle n'est pas désinformante, elle est non informative (p. 21) ; `copyChars(char a1[], char a2[])` se lit mieux avec `source` et `destination`. Les mots de bruit (`Info`, `Data`) sont de l'article défini déguisé : `ProductInfo` et `ProductData` ne distinguent rien (p. 21). Les suffixes de conteneur (`NameString`, `CustomerObject`) sont pires, car ils suggèrent une différence de nature qui n'existe pas — et si `Name` pouvait être un flottant, la règle de désinformation serait violée (p. 21). Le test est simple : si l'on ne peut pas dire ce que le nom alternatif apporte, il n'apporte rien. Le cas `getActiveAccount` / `getActiveAccounts` / `getActiveAccountInfo` (p. 21) montre que le problème n'est pas académique : sans convention, personne ne sait laquelle appeler.

**Un mot par concept contre le calembour.** Les deux règles n'en font qu'une si on les prend au sérieux : il faut une bijection entre mots et concepts. « Un mot par concept » interdit trois verbes pour une action (`fetch`/`retrieve`/`get`, p. 26) ; « pas de calembour » interdit un verbe pour trois actions (le `add` d'une collection qui n'additionne rien, p. 27). La cohérence lexicale n'est donc pas la répétition d'un mot, c'est la stabilité d'une correspondance. Martin ajoute le critère de choix : garder `add` seulement si les listes de paramètres et les valeurs de retour sont sémantiquement équivalentes (p. 27).

**Domaine solution contre domaine problème.** Le défaut est le domaine solution, parce que les lecteurs sont des programmeurs et que `AccountVisitor` ou `JobQueue` (p. 27) sont immédiatement compris. Le domaine problème prend le relais quand il n'existe pas de terme informatique adéquat, avec un bénéfice précis : le mainteneur peut interroger un expert métier (p. 27). Le critère de partage est donc « qui peut répondre à la question » : un collègue développeur, ou un expert du domaine.

**Contexte : deux échecs symétriques.** Trop peu de contexte (`state` seul dans une méthode, p. 28) et trop de contexte (`GSDAccountAddress`, p. 29) échouent pour la même raison, le lecteur doit filtrer. La solution préférée est structurelle — une classe `Address` (p. 28) — le préfixe n'étant qu'un « last resort » (p. 27). Le cas `GSD` ajoute un argument d'outillage : préfixer toutes les classes ruine l'autocomplétion, on tape `G` et on obtient tout le système (p. 29). Sur `GSDAccountAddress`, dix des dix-sept caractères sont redondants ou hors sujet (p. 29).

**Encodages : la seule exception autorisée est l'implémentation.** Notation hongroise, préfixes `m_`, préfixe `I` : tous condamnés, avec leur histoire (Fortran, BASIC, API Windows C, p. 23). Le passage sur les interfaces est un raisonnement de conception déguisé en règle de nommage : l'utilisateur d'une interface n'a pas à savoir qu'on lui tend une interface ; donc si l'on doit encoder quelque chose, on encode l'implémentation (`ShapeFactoryImp`, voire `CShapeFactory`, p. 24). Le prix de cette position est assumé : le nom de l'implémentation devient laid pour que le nom public reste propre.

**Prononçable et « cute ».** Le critère du prononçable est social : « If you can't pronounce it, you can't discuss it without sounding like an idiot. » (p. 22). L'anecdote `genymdhms` (p. 22) montre le coût réel — les nouveaux arrivants doivent se faire expliquer les variables, puis parlent une langue inventée. Le « cute » (`HolyHandGrenade`, `whack`, `eatMyShorts`, p. 26) est le même problème poussé au bout : un nom drôle n'est mémorable que pour ceux qui partagent la blague et s'en souviennent. La consigne est nette : « Choose clarity over entertainment value. » (p. 26).

**Carte mentale.** La section est courte mais elle déplace l'argument du style vers la déontologie. `r` pour l'URL privée de schéma et d'hôte n'est pas illisible : c'est un exercice d'agilité mentale, et l'auteur concède que celui qui s'en souvient est clairement très intelligent (p. 25). La distinction qu'il pose est celle du programmeur intelligent et du programmeur professionnel : le second sait que la clarté prime et met sa puissance au service des autres (p. 25). La formule `c` parce que `a` et `b` sont pris (p. 25) est le cas limite : le nom ne code plus rien, il code l'ordre alphabétique de la déclaration.

### Noms de classes et de méthodes (p. 25)

Les classes et objets sont des noms ou des groupes nominaux : `Customer`, `WikiPage`, `Account`, `AddressParser`. À éviter : `Manager`, `Processor`, `Data`, `Info` — des mots qui ne disent pas ce que l'objet est mais ce qu'on aimerait qu'il fasse — et un verbe, qui transformerait une classe en action (p. 25).

Les méthodes sont des verbes ou des groupes verbaux : `postPayment`, `deletePage`, `save`. Les accesseurs, mutateurs et prédicats suivent la convention JavaBean : `get`, `set`, `is` (p. 25). Le point le plus opérationnel est ailleurs : quand un constructeur est surchargé, l'auteur veut des fabriques statiques nommées d'après leurs arguments — `Complex.FromRealNumber(23.0)` plutôt que `new Complex(23.0)` — et suggère de rendre les constructeurs privés pour forcer l'usage (p. 25). C'est la même idée que les mots-clés d'arguments (p. 43) : mettre dans le nom l'information que la signature ne porte pas.

### Listings 2-1 et 2-2 (p. 28-29)

`printGuessStatistics(char candidate, int count)` déclare `number`, `verb`, `pluralModifier` en locaux, les remplit dans un `if/else if/else`, puis formate un message (Listing 2-1, p. 28). Le diagnostic de l'auteur est double : la fonction est un peu trop longue et les variables traversent toute la fonction, si bien que leur contexte doit être deviné. La correction (Listing 2-2, p. 29) consiste à créer `GuessStatisticsMessage`, à promouvoir les trois variables en champs, puis à découper en `createPluralDependentMessageParts`, `thereAreNoLetters`, `thereIsOneLetter`, `thereAreManyLetters`.

Le raisonnement vaut d'être isolé : le contexte n'est pas ajouté par un préfixe, il est ajouté par une *frontière*. Une fois les variables rattachées à un objet, la fonction longue peut être coupée parce que chaque morceau partage un état nommé. Contexte et taille de fonction ne sont donc pas deux sujets : le premier rend le second possible.

Deux réserves que le livre ne formule pas : les trois méthodes `thereAre...` sont quasi identiques (elles affectent les mêmes trois champs avec des valeurs différentes), ce qui frôle la duplication condamnée au chapitre 3 ; et le passage d'un objet à trois champs mutables introduit un état partagé que rien ne protège. Le texte ne les discute pas.

### Final Words (p. 30)

Le chapitre se termine sur un aveu utile : la difficulté du nommage est une difficulté de description et de culture partagée, donc un problème d'enseignement et non de technique, de commerce ou de management — ce qui explique que beaucoup ne l'apprennent pas. Second aveu : la peur de renommer. L'auteur la récuse, en s'appuyant sur le fait qu'on ne mémorise pas les noms, que les outils s'en chargent, et que le critère final est que le code se lise comme des paragraphes et des phrases (p. 30, paraphrase).

## Chapitre 3 — Functions (p. 31-52)

L'introduction est historique : routines et sous-routines, puis programmes, sous-programmes et fonctions de l'ère Fortran/PL-1 ; seule la fonction survit, et elle est la première ligne d'organisation de tout programme (p. 31, paraphrase). Le chapitre est donc fondé sur une thèse de structure, pas de style.

### Le trajet Listing 3-1 → 3-2 → 3-3

Le matériau est `HtmlUtil.testableHtml` dans FitNesse (Listing 3-1, p. 32-33), choisi parce qu'il est long, dupliqué, plein de chaînes opaques et de types obscurs. Le test proposé au lecteur est un test de lecture : trois minutes pour comprendre (p. 32). Le diagnostic tient en une phrase : trop de choses à trop de niveaux d'abstraction, des chaînes étranges et des appels mêlés à des `if` imbriqués pilotés par des drapeaux (p. 33).

Le Listing 3-2 (p. 33) obtient la même intention en neuf lignes, par extraction de méthodes et renommage. Le Listing 3-3 (p. 35) le réduit à trois lignes utiles : un test, un appel, un retour. La progression n'est pas cosmétique : chaque étape enlève un niveau d'abstraction mélangé. Noter que 3-2 est déjà court et pourtant condamné — c'est la mesure de l'exigence du chapitre.

### Anatomie du Listing 3-1 (p. 32-33)

La structure du code original mérite d'être dépliée, parce que c'est elle qui rend la duplication invisible. Le corps de `testableHtml` contient deux blocs `if (pageData.hasAttribute("Test"))` symétriques. Dans le premier :

1. si `includeSuiteSetup`, chercher la page héritée `SUITE_SETUP_NAME` par `PageCrawlerImpl.getInheritedPage`, obtenir son chemin complet, le rendre par `PathParser.render`, puis ajouter `"!include -setup ."` + chemin + saut de ligne ;
2. chercher la page héritée `"SetUp"`, même chaîne de traitement, même suffixe.

Dans le second, entrecoupé de `buffer.append(pageData.getContent())` :

3. chercher `"TearDown"`, même chaîne, avec `"!include -teardown ."` ;
4. si `includeSuiteSetup`, chercher `SUITE_TEARDOWN_NAME`, même chaîne, même directive.

Le motif répété quatre fois est donc : *chercher une page héritée, rendre son chemin, construire une directive d'inclusion, l'ajouter au buffer*. Ce qui varie : le nom de la page et le type de directive. Ce qui ne varie pas : les mêmes étapes. Voilà pourquoi le Listing 3-1 « fait plus d'une chose » au sens du chapitre : il fait quatre fois la même chose à un niveau bas, plus l'assemblage à un niveau haut. Et voilà pourquoi la duplication est difficile à repérer à l'œil : les quatre occurrences ne sont pas contiguës et l'une des conditions (`includeSuiteSetup`) est un drapeau.

Deux détails que le texte ne relève pas et qui pèsent : la variable `includeSuiteSetup` porte le nom d'une condition alors qu'elle est un paramètre, et le second bloc teste la même condition que le premier sans que rien ne garantisse la cohérence des deux tests.

### Small! (p. 34-35)

« The first rule of functions is that they should be small. The second rule of functions is that they should be smaller than that. » (p. 34). L'auteur précise aussitôt qu'il ne peut pas justifier cette règle par des références : c'est quarante ans d'essais et d'erreurs, des fonctions de 3 000 lignes, des séries de 100 à 300 lignes, et des fonctions de 20 à 30 lignes. La justification est biographique, et le texte l'assume.

L'argument historique est plus intéressant que la règle : dans les années 1980 on disait « un écran », ce qui valait 24 × 80 sur un VT100 ; aujourd'hui un grand écran tient 150 caractères et 100 lignes, mais les lignes ne doivent pas faire 150 caractères et les fonctions ne doivent pas faire 100 lignes (p. 34). La contrainte matérielle a disparu, la contrainte de lecture est restée. La formule de terrain : les fonctions ne devraient « presque jamais » faire 20 lignes (p. 34).

La référence concrète est le programme Sparkle de Kent Beck : des fonctions de deux, trois ou quatre lignes, chacune « transparente », chacune racontant une histoire et menant à la suivante (p. 34). C'est le modèle, pas le cas limite.

### Blocks and Indenting (p. 35)

Corollaire mécanique : le corps d'un `if`, `else`, `while` doit tenir en une ligne, et cette ligne devrait être un appel de fonction — ce qui garde la fonction courte et donne un nom au bloc. Second corollaire : pas d'imbrication profonde, un niveau d'indentation, deux au maximum. C'est la première règle du livre qui soit vérifiable automatiquement.

### Les seuils du chapitre

| Dimension | Seuil affirmé | Page |
|---|---|---|
| Longueur | « presque jamais » 20 lignes ; l'idéal observé est 2 à 4 | 34 |
| Indentation | 1 niveau, 2 au maximum | 35 |
| Corps de bloc | une ligne, si possible un appel de fonction | 35 |
| Arguments | 0 idéal, 1 bien, 2 acceptable, 3 à éviter, >3 exceptionnel | 40 |
| `switch` | une seule occurrence, création polymorphe, caché | 39 |
| `return` | multiple toléré si la fonction est courte | 49 |
| `try` | premier mot de la fonction, rien après `catch`/`finally` | 47 |

Ce tableau est la partie la plus citable du chapitre, et aussi la plus fragile : aucun de ces seuils n'est dérivé d'une mesure, et plusieurs sont explicitement des préférences, non des mesures. Il faut le lire comme un jeu de valeurs par défaut pour la revue, pas comme une norme.

### Do One Thing (p. 35-36)

Le chapitre cite l'adage : « FUNCTIONS SHOULD DO ONE THING. THEY SHOULD DO IT WELL. THEY SHOULD DO IT ONLY. » (p. 35). Il en montre immédiatement la faiblesse : on peut soutenir que le Listing 3-3 fait trois choses — tester si la page est une page de test, inclure setups et teardowns, rendre le HTML.

La résolution est le point théorique du chapitre : ces trois étapes sont *un niveau d'abstraction en dessous du nom*. On peut donc décrire la fonction comme un paragraphe `TO` : pour rendre la page avec setups et teardowns, on vérifie que c'est une page de test, et si oui on inclut les setups et teardowns ; dans tous les cas on rend le HTML (p. 36, paraphrase du paragraphe `TO`). Si une fonction ne contient que les étapes situées un niveau sous son nom, elle fait une chose. La raison d'être de la fonction est exactement cela : décomposer un concept nommé en étapes du niveau suivant.

D'où un test d'extraction, plus opérationnel que l'adage : une fonction fait plus d'une chose si l'on peut en extraire une autre fonction dont le nom n'est pas une simple reformulation de l'implémentation (p. 36, renvoi [G34]). Extraire `includeSetupsAndTeardownsIfTestPage` ne change pas de niveau d'abstraction : c'est une reformulation, donc un faux découpage. Le critère est donc *sémantique et relatif au nom*, pas syntaxique — ce qui le rend puissant et impossible à automatiser.

### Sections within Functions (p. 36)

Un symptôme : si une fonction se divise visiblement en sections — déclarations, initialisations, crible — elle fait plusieurs choses. L'exemple renvoie à `generatePrimes` au Listing 4-7, page 71, hors de cet extrait. Le raisonnement est négatif : l'absence de sections est une condition nécessaire, pas suffisante.

### Trois définitions de « une chose »

Le chapitre donne en réalité trois critères, qu'il ne hiérarchise pas :

1. **Le critère du nom.** La fonction ne contient que des étapes situées un niveau sous son nom (p. 36). C'est le critère de fond, et le seul qui produise un jugement stable.
2. **Le critère de l'extraction.** Si l'on peut extraire une fonction dont le nom n'est pas une reformulation de l'implémentation, alors il y avait plus d'une chose (p. 36, [G34]). C'est un test opérationnel, mais il dépend du vocabulaire disponible : quelqu'un de créatif trouvera toujours un nom.
3. **Le critère du symptôme.** Des sections visibles, un `switch`, un drapeau, une duplication interne signalent un découpage manqué (p. 36, 39, 41). Ce sont des indices, pas des preuves.

Les trois coïncident dans les exemples du livre, ce qui donne l'illusion d'un critère unique. En pratique, le critère 1 tranche et les deux autres alertent. Un agent qui n'applique que les critères 2 et 3 produit du code morcelé et nommé de façon plausible, sans garantie de cohérence.

### One Level of Abstraction per Function (p. 36-37)

Le Listing 3-1 viole la règle de façon démonstrative : `getHtml()` est très haut, `String pagePathName = PathParser.render(pagePath);` est intermédiaire, `.append("\n")` est très bas (p. 36). Le mélange a deux effets : le lecteur ne sait plus si une expression est un concept essentiel ou un détail, et, comme des carreaux cassés, les détails attirent d'autres détails (p. 36-37). C'est la première occurrence d'un argument quasi esthétique — la prolifération — dans un chapitre qui se veut mécanique.

### Reading Code from Top to Bottom: The Stepdown Rule (p. 37)

« We want the code to read like a top-down narrative. » (p. 37). Chaque fonction est suivie de celles du niveau d'abstraction immédiatement inférieur, si bien qu'on lit le programme en descendant un niveau à la fois. La forme canonique est le paragraphe `TO` :

- *To include the setups and teardowns*, on inclut les setups, puis le contenu de la page de test, puis les teardowns.
- *To include the setups*, on inclut le suite setup si c'est une suite, puis le setup ordinaire.
- *To include the suite setup*, on cherche « SuiteSetUp » dans la hiérarchie parente et on ajoute une instruction d'inclusion avec son chemin.
- *To search the parent*… (p. 37)

L'auteur reconnaît que la règle est très difficile à apprendre et qu'elle est pourtant la clé : elle garde les fonctions courtes et garantit le « une seule chose » (p. 37). Le lien logique est important — la STEPDOWN RULE n'est pas une préférence de mise en page, c'est le mécanisme qui rend la définition du « une chose » applicable. Elle est aussi une règle d'*ordre de déclaration* : le lecteur descend, donc le fichier doit descendre.

### Switch Statements (p. 37-39)

Constat : un `switch` est difficile à rendre petit, même à deux cas, et il fait par nature N choses (p. 37). L'exemple est `Payroll.calculatePay` (Listing 3-4, p. 38), qui aiguille sur `e.type`. Quatre défauts sont énumérés : il grandit à chaque nouveau type, il fait plus d'une chose, il viole SRP (plus d'une raison de changer) et OCP (il change à chaque ajout de type). Le pire est ailleurs : `isPayday`, `deliverPay` et une foule d'autres auront la même structure (p. 38). Le problème n'est pas la fonction, c'est le motif qui se réplique.

La solution (Listing 3-5, p. 39) est l'ABSTRACT FACTORY : le `switch` est enterré dans la fabrique, qui crée les dérivés de `Employee` ; le reste du système passe par l'interface et le dispatch polymorphe. La règle générale est triplement conditionnelle : un `switch` est toléré s'il apparaît une seule fois, s'il sert à créer des objets polymorphes, et s'il est caché derrière une relation d'héritage que le reste du système ne voit pas (p. 39, renvoi [G23]). L'auteur ajoute que chaque circonstance est unique et qu'il lui arrive de violer la règle — la seule formulation explicitement faillible du chapitre.

### Use Descriptive Names (p. 39-40)

`testableHtml` devient `SetupTeardownIncluder.render` (p. 39). Le nom dit ce que la fonction fait, et les méthodes privées reçoivent des noms du même registre, `isTestable`, `includeSetupAndTeardownPages`. Le principe invoqué est celui de Ward : « You know you are working on clean code when each routine turns out to be pretty much what you expected. » (p. 39). La moitié du travail consiste à trouver ces noms, et c'est plus facile quand la fonction est petite et focalisée — la causalité va dans les deux sens.

Le chapitre autorise explicitement le nom long : mieux vaut un nom long descriptif qu'un nom court énigmatique, et mieux vaut un nom long qu'un commentaire long (p. 39). Il recommande d'essayer plusieurs noms et de relire le code avec chacun, les IDE rendant le renommage trivial, et note qu'une bonne chasse au nom provoque souvent une restructuration (p. 40). Enfin, la cohérence de phrasé : `includeSetupPages`, `includeSuiteSetupPage`, `includeSetupPage` forment une série ; l'absence de `includeTeardownPages` dans la liste se remarque immédiatement (p. 40) — la cohérence produit une attente, et l'attente déçoit utilement.

### Function Arguments (p. 40-43)

« The ideal number of arguments for a function is zero (niladic). » (p. 40). Ensuite un, puis deux, trois à éviter, plus de trois avec justification exceptionnelle — et alors il ne faut pas l'utiliser quand même (p. 40). La raison est le coût conceptuel : chaque argument est un détail que le lecteur doit interpréter. L'exemple est le `StringBuffer` du Listing 3-7 : on aurait pu le passer en argument, mais `includeSetupPage()` se lit mieux que `includeSetupPageInto(newPageContent)`, parce que l'argument est à un autre niveau d'abstraction que le nom (p. 40).

Second coût, celui des tests : zéro argument est trivial à couvrir, un seul reste simple, deux compliquent, plus de deux rendent l'exploration des combinaisons décourageante (p. 40). « Arguments are hard. They take a lot of conceptual power. » (p. 40).

| Forme | Exemple du livre | Verdict | Page |
|---|---|---|---|
| Niladique (0) | `report.appendFooter()`, obtenu par refonte | idéal | 40, 45 |
| Monadique (1) | `fileExists("MyFile")`, `fileOpen("MyFile")`, `passwordAttemptFailedNtimes(n)` | acceptable si l'une des trois formes canoniques | 41 |
| Drapeau | `render(true)`, `render(boolean isSuite)` | à proscrire, découper en deux fonctions | 41 |
| Dyadique (2) | `writeField(outputStream, name)`, `Point(0,0)`, `assertEquals(expected, actual)` | coûteux ; acceptable si cohésion et ordre naturels | 42 |
| Triade (3) | `assertEquals(message, expected, actual)`, `assertEquals(1.0, amount, .001)` | à éviter ; parfois pédagogiquement justifiée | 42 |
| Objet d'arguments | `makeCircle(Point center, double radius)` | recommandé dès que 2-3 arguments forment un concept | 43 |
| Liste d'arguments | `format(String, Object...)`, `monad(Integer...)` | équivaut à un argument unique ; mêmes règles | 43 |

**Formes monadiques courantes.** Trois usages légitimes : poser une question sur l'argument (`boolean fileExists("MyFile")`), transformer l'argument et le retourner (`InputStream fileOpen("MyFile")`), ou signaler un événement (`void passwordAttemptFailedNtimes(int attempts)`) — cette dernière forme étant à manier avec précaution, car elle modifie l'état du système sans retour (p. 41). Tout le reste est à éviter : `void includeSetupPageInto(StringBuffer pageText)` utilise un argument de sortie pour une transformation, et `StringBuffer transform(StringBuffer in)` vaut mieux que `void transform(StringBuffer out)`, même si l'implémentation retourne simplement son entrée (p. 41). Le critère est la *forme* attendue par le lecteur, pas l'efficacité.

**Arguments drapeaux.** « Flag arguments are ugly. » (p. 41). Un booléen dans une signature annonce que la fonction fait deux choses, une selon la valeur. Le livre s'accuse lui-même : dans le Listing 3-7, `render(true)` est incompréhensible, et survoler l'appel pour voir `render(boolean isSuite)` n'aide qu'un peu ; il aurait fallu `renderForSuite()` et `renderForSingleTest()` (p. 41). Le drapeau est donc traité comme un symptôme de découpage manqué, pas comme un problème de nommage.

**Dyades.** `writeField(name)` glisse sur l'œil, `writeField(outputStream, name)` impose une pause pour apprendre à ignorer le premier paramètre — et les parties qu'on ignore sont celles où se cachent les bugs (p. 42, paraphrase). Deux arguments restent légitimes quand ils sont les composantes ordonnées d'une valeur unique (`new Point(0,0)`), non quand ils sont simplement juxtaposés (`outputStream`, `name`). Même `assertEquals(expected, actual)` est un problème : l'ordre est une convention, et l'inversion est fréquente. Trois remèdes sont donnés : faire de la méthode un membre de l'objet (`outputStream.writeField(name)`), faire de l'objet un champ de la classe, ou extraire une classe `FieldWriter` qui prend le flux au constructeur (p. 42). Les dyades ne sont pas diaboliques, elles coûtent.

**Triades.** Difficulté « significantly harder », les problèmes d'ordre, de pause et d'ignorance étant plus que doublés (p. 42). `assertEquals(message, expected, actual)` est le mauvais cas d'école : on lit le message en croyant lire l'attendu. `assertEquals(1.0, amount, .001)` est une triade acceptable, parce que le troisième argument est un rappel utile — l'égalité des flottants est relative (p. 42). La différence entre les deux n'est pas le nombre, c'est ce que l'argument supplémentaire apprend au lecteur.

**Objets d'arguments.** Au-delà de deux ou trois arguments, certains forment un concept : `makeCircle(double x, double y, double radius)` devient `makeCircle(Point center, double radius)` (p. 43). Ce n'est pas de la triche : des variables qui voyagent ensemble méritent un nom.

**Listes d'arguments.** `String.format("%s worked %.2f hours.", name, hours)` est en réalité dyadique, car les varargs sont traités identiquement et équivalent à une `List` (p. 43). Les mêmes règles s'appliquent : `monad(Integer...)`, `dyad(String, Integer...)`, `triad(String, int, Integer...)`, pas au-delà.

**Verbes et mots-clés.** Le nom de la fonction doit donner l'ordre et le sens des arguments. `write(name)` est un couple verbe/nom correct, `writeField(name)` est meilleur (p. 43). La forme « mot-clé » encode les noms d'arguments dans le nom de la fonction : `assertExpectedEqualsActual(expected, actual)` supprime le problème de l'ordre (p. 43).

### Have No Side Effects (p. 44)

« Side effects are lies. » (p. 44). La fonction promet une chose et en fait une autre, en modifiant l'état de sa classe, de ses paramètres ou de globales. L'exemple est `UserValidator.checkPassword` (Listing 3-6, p. 44) : la fonction vérifie le mot de passe, mais appelle `Session.initialize()` en cas de succès, ce que le nom ne dit pas. Le coût est un couplage temporel : `checkPassword` ne peut être appelé qu'à des moments sûrs, sinon la session existante est écrasée (p. 44).

La sortie proposée est instructive par sa faiblesse : renommer en `checkPasswordAndInitializeSession`, ce qui viole certainement le principe de la fonction qui ne fait qu'une chose (p. 44). L'auteur préfère donc le nom honnête au nom court, tout en montrant que le vrai remède est de supprimer l'effet, pas de le documenter. C'est l'un des rares endroits du chapitre où deux règles sont explicitement en conflit et où l'auteur ne tranche qu'à moitié.

### Output Arguments (p. 45)

`appendFooter(s)` est ambigu : `s` est-il le pied de page ou le rapport ? La signature `public void appendFooter(StringBuffer report)` lève le doute, mais au prix d'une vérification : tout ce qui oblige à ouvrir la déclaration produit l'équivalent d'un double take, une rupture cognitive à éviter (p. 45). La solution orientée objet est `report.appendFooter()`. La règle : si une fonction doit changer un état, qu'elle change celui de son objet propriétaire.

### Command Query Separation (p. 45-46)

« Functions should either do something or answer something, but not both. » (p. 45). Le contre-exemple est `public boolean set(String attribute, String value)`, qui affecte et retourne un succès. D'où `if (set("username", "unclebob"))`, où `set` est un verbe dont la phrase se lit comme un adjectif : si le nom d'utilisateur était déjà réglé à unclebob (p. 45). Renommer en `setAndCheckIfExists` n'aide pas la phrase ; la vraie solution est de séparer la commande de la requête : `attributeExists("username")` puis `setAttribute("username", "unclebob")` (p. 46).

### Prefer Exceptions to Returning Error Codes (p. 46-48)

Retourner un code d'erreur est une violation sournoise de COMMAND QUERY SEPARATION, parce que la commande devient une expression dans un prédicat (p. 46). `if (deletePage(page) == E_OK)` n'a pas l'ambiguïté verbe/adjectif, mais impose un traitement immédiat de l'erreur et produit des structures profondément imbriquées : trois appels, trois `else`, trois messages (p. 46). Les exceptions séparent le chemin nominal du traitement d'erreur et aplatissent le code : trois appels dans un `try`, un `catch` qui journalise.

Le gain est présenté comme cognitif avant tout : le code heureux se lit d'un trait, et l'erreur est traitée en un seul endroit.

### Extract Try/Catch Blocks (p. 46-47)

Les `try/catch` sont laids en eux-mêmes : ils brouillent la structure et mélangent traitement d'erreur et traitement normal. Il faut donc extraire le corps du `try` et le corps du `catch` dans des fonctions. Le résultat est `delete(Page)` qui ne fait que gérer l'erreur, `deletePageAndAllReferences(Page)` qui ne fait que supprimer, `logError(Exception)` qui ne fait que journaliser (p. 47). La fonction `delete` devient assez simple pour être ignorée après lecture.

### Error Handling Is One Thing (p. 47)

Application directe : gérer l'erreur est une chose, donc une fonction qui gère les erreurs ne fait rien d'autre. Conséquence syntaxique d'une précision rare : si le mot `try` est présent, il doit être le premier mot de la fonction, et il ne doit rien y avoir après les blocs `catch`/`finally` (p. 47). C'est la règle la plus mécanisable du chapitre.

### The Error.java Dependency Magnet (p. 47-48)

L'exemple est `public enum Error { OK, INVALID, NO_SUCH, LOCKED, OUT_OF_RESOURCES, WAITING_FOR_EVENT; }`. Une telle classe est un aimant à dépendances : beaucoup de classes l'importent, donc tout changement force recompilation et redéploiement (p. 47). Pression perverse : les programmeurs réutilisent les anciens codes plutôt que d'en ajouter, parce que l'ajout coûte un redéploiement global (p. 48). Les exceptions, dérivées d'une classe de base, s'ajoutent sans recompilation — l'auteur y voit une illustration de l'OCP (p. 48, n. 12).

### Don't Repeat Yourself (p. 48)

Le Listing 3-1 contient quatre fois le même algorithme : `SetUp`, `SuiteSetUp`, `TearDown`, `SuiteTearDown`. La duplication est difficile à voir parce qu'elle est entremêlée et non uniforme, mais elle quadruple le coût de toute modification et quadruple le risque d'oubli (p. 48). Elle est éliminée par la méthode `include` du Listing 3-7.

Le chapitre élargit alors la thèse : « Duplication may be the root of all evil in software. » (p. 48), et il enrôle les formes normales de Codd, l'héritage orienté objet, la programmation structurée, l'AOP et la COP comme autant de stratégies anti-duplication. C'est la généralisation la plus ambitieuse du chapitre, et la moins étayée.

### Structured Programming (p. 48-49)

Rappel des règles de Dijkstra : un point d'entrée, une sortie, un seul `return`, pas de `break`/`continue`, jamais de `goto` (p. 48). Position de l'auteur : ces règles n'apportent presque rien aux fonctions très courtes ; elles valent pour les grandes fonctions (p. 49). Donc, si les fonctions sont petites, le `return` multiple, le `break` et le `continue` occasionnels sont inoffensifs et parfois plus expressifs. Le `goto` reste condamné, parce qu'il n'a de sens que dans les grandes fonctions (p. 49).

### Le conflit que le chapitre ne nomme pas

Trois exigences du chapitre se contredisent en pratique : faire une seule chose, ne pas se répéter, et garder les noms descriptifs. Le découpage en petites fonctions produit souvent des variantes presque identiques — c'est exactement ce que fait le Listing 2-2 du chapitre précédent, avec ses trois méthodes `thereAre...`. À l'inverse, la factorisation de la duplication produit des fonctions à paramètres (`include(String, String)`, p. 51) qui portent moins bien leur nom. Le livre ne donne pas d'arbitrage : il traite DRY et « une chose » comme deux vertus compatibles, alors que le second chapitre fournit lui-même un contre-exemple.

La position défendable, cohérente avec l'ensemble, est que la duplication à supprimer est celle de la *connaissance* — le format de la directive d'inclusion, l'algorithme de recherche de page — et non celle de la *forme*. Trois méthodes qui affectent trois champs différents ne dupliquent pas une connaissance, elles expriment trois cas. Le texte ne fait pas cette distinction ; elle est utile pourtant, parce qu'elle évite de factoriser des choses qui n'ont en commun que leur silhouette.

### How Do You Write Functions Like This? (p. 49)

Réponse procédurale, et l'une des plus honnêtes du livre : les premières versions sont longues, imbriquées, à listes d'arguments interminables, aux noms arbitraires, avec de la duplication — mais couvertes par des tests unitaires. Puis on masse le code : extractions, renommages, suppression de duplication, réduction, réordonnancement, parfois extraction de classes, tests toujours verts. « I don't write them that way to start. I don't think anyone could. » (p. 49). Le chapitre n'est donc pas une norme de production, c'est une norme de *sortie*, atteinte par refactoring.

### Le rôle des tests dans l'argumentation

Les tests apparaissent deux fois, et chaque fois comme une condition de possibilité plutôt que comme un sujet. D'abord au titre du coût des arguments : plus il y en a, plus couvrir les combinaisons devient décourageant (p. 40). Ensuite au titre de la méthode : la suite de tests couvre chaque ligne maladroite et permet de masser le code sans casser (p. 49).

Il manque le maillon explicite : c'est parce que les tests sont là que le refactoring est sans risque, et donc que la norme de sortie est atteignable. Un lecteur qui retient les règles sans le filet de tests retient la partie la plus risquée du chapitre.

### Conclusion (p. 49-50)

Chaque système est construit sur un langage spécifique au domaine, conçu par les programmeurs ; les fonctions en sont les verbes, les classes les noms. « The art of programming is, and has always been, the art of language design. » (p. 49). Les bons programmeurs pensent le système comme une histoire à raconter, et la hiérarchie des fonctions est le récit des actions. La conclusion déplace ainsi le critère : la propreté d'une fonction n'est pas une propriété locale, c'est la qualité de sa contribution à une langue.

### SetupTeardownIncluder (Listing 3-7, p. 50-52)

Le listing final est la version refactorée de `testableHtml`, et il faut le lire comme la démonstration de tout le chapitre.

**La façade.** Deux `render` statiques publics : `render(PageData)` délègue à `render(pageData, false)`, et `render(PageData, boolean)` construit une instance puis appelle le `render(boolean)` privé (p. 50). L'API publique reste donc dyadique avec un drapeau — exactement ce que la page 41 condamne. L'auteur l'assume : les appelants passaient déjà ce drapeau et il voulait limiter la refonte à la fonction et en dessous (p. 41). C'est l'endroit le plus explicite du chapitre où une règle est sacrifiée à la compatibilité, et il faut le noter comme tel.

**Le constructeur privé comme collecte de contexte.** Il renseigne `pageData`, `testPage` (`pageData.getWikiPage()`), `pageCrawler` (`testPage.getPageCrawler()`) et `newPageContent` (un `StringBuffer`) (p. 50). C'est la réponse au problème des arguments de la page 40 : le `StringBuffer` n'est plus passé à chaque appel, il est devenu un champ, et `includeSetupPage()` peut se lire sans détail parasite. Le prix est un objet à état mutable, non réentrant — le livre ne le mentionne pas.

**Le `render` privé.** Quatre lignes : affecter `isSuite`, tester `isTestPage()`, inclure si nécessaire, retourner le HTML (p. 50). Un seul niveau d'abstraction, et le drapeau est consommé une fois pour devenir un champ, ce qui évite de le propager.

**La chaîne, niveau par niveau.** Le graphe d'appels se lit comme le plan du chapitre :

```
render(PageData)                  → render(pageData, false)
render(PageData, boolean)         → new SetupTeardownIncluder(pageData).render(isSuite)
  render(boolean)                 → isTestPage ? includeSetupAndTeardownPages ; getHtml
    includeSetupAndTeardownPages  → includeSetupPages, includePageContent,
                                    includeTeardownPages, updatePageContent
      includeSetupPages           → [isSuite] includeSuiteSetupPage, includeSetupPage
      includeTeardownPages        → includeTeardownPage, [isSuite] includeSuiteTeardownPage
        include(pageName, arg)    → findInheritedPage, getPathNameForPage, buildIncludeDirective
          findInheritedPage       → PageCrawlerImpl.getInheritedPage
          getPathNameForPage      → pageCrawler.getFullPath + PathParser.render
          buildIncludeDirective   → append("\n!include " + arg + " ." + path + "\n")
```

Chaque ligne est un niveau ; aucune fonction ne mélange deux lignes du graphe. C'est la vérification la plus simple de la STEPDOWN RULE : si l'on peut dessiner ce graphe en couches et que chaque corps ne contient que des appels de la couche suivante, la règle est respectée. Le graphe est reconstitué depuis le source dégradé (voir plus bas), mais l'imbrication est sans ambiguïté.

Un détail de nommage que le chapitre ne relève pas : trois méthodes s'appellent `render`, dont deux statiques et une d'instance, avec des signatures différentes (`PageData`, `PageData + boolean`, `boolean`). C'est une surcharge cohérente au sens Java, mais c'est aussi trois choses sous un mot — exactement ce que la règle « un mot par concept » du chapitre 2 cherche à éviter. L'auteur l'accepte parce que le nom public est le même contrat.

**La descente.** `includeSetupAndTeardownPages()` énumère quatre étapes : `includeSetupPages()`, `includePageContent()`, `includeTeardownPages()`, `updatePageContent()` (p. 50). C'est le paragraphe `TO` du Listing 3-3 rendu exécutable. Puis `includeSetupPages()` inclut le suite setup si `isSuite`, puis le setup ; `includeTeardownPages()` inclut le teardown, puis le suite teardown si `isSuite` (p. 51). L'asymétrie des deux conditions n'est pas un détail : le suite setup vient en premier, le suite teardown en dernier, ce qui justifie de garder `isSuite` comme état plutôt que de le passer en argument à chaque méthode.

**La fin de la duplication.** Les quatre cas ne diffèrent que par deux chaînes : le nom de page (`SuiteResponder.SUITE_SETUP_NAME`, `"SetUp"`, `"TearDown"`, `SUITE_TEARDOWN_NAME`) et le type de directive (`"-setup"`, `"-teardown"`). D'où `include(String pageName, String arg)`, qui appelle `findInheritedPage`, `getPathNameForPage`, puis `buildIncludeDirective` (p. 51). La duplication quatre fois répétée du Listing 3-1 est ramenée à un seul chemin de code.

**Ce que la factorisation laisse subsister.** `include` est une dyade de deux `String` sans cohésion, et le second paramètre est une chaîne magique qui encode une directive ; le chapitre, si sévère sur les drapeaux, ne commente pas cet encodage. `buildIncludeDirective` reconstitue la ligne `"\n!include " + arg + " ." + pagePathName + "\n"` (p. 51-52), c'est-à-dire le format que le Listing 3-1 écrivait à la main. Le résultat est plus court, plus homogène, et le format reste un détail enfermé dans une méthode — ce qui est précisément le résultat recherché.

**Le bilan.** Le listing illustre la chaîne complète : nom descriptif, façade statique, constructeur qui capture le contexte, méthodes d'un seul niveau, duplication éliminée, format confiné. Il illustre aussi les limites : un drapeau subsiste dans l'API publique, l'objet est à état, et deux `String` nus portent la variation. Un listing qui applique les règles n'est pas un listing sans compromis.

## Listings et figures : état du texte

| Élément | Page | État |
|---|---|---|
| Listing 2-1 (`printGuessStatistics`) | 28 | Complet et lisible |
| Listing 2-2 (`GuessStatisticsMessage`) | 29 | Complet et lisible |
| Listing 3-1 (`HtmlUtil.testableHtml`) | 32-33 | Complet, coupé en deux pages, long |
| Listing 3-2 (refactor) | 33 | Complet |
| Listing 3-3 (re-refactor) | 35 | Complet |
| Listing 3-4 (`Payroll.calculatePay`) | 38 | Complet |
| Listing 3-5 (`Employee` et fabrique) | 39 | Complet ; coquille `SalariedEmploye` (p. 39) |
| Listing 3-6 (`UserValidator`) | 44 | Complet |
| Listing 3-7 (`SetupTeardownIncluder`) | 50-52 | **Dégradé** : la plupart des accolades fermantes ont disparu, l'ordre des blocs est brouillé (`render` se ferme avant `isTestPage`), l'indentation seule permet de reconstituer l'imbrication |
| Listing 4-7 (`generatePrimes`, p. 71) | 36 | **Absent** de cet extrait, seulement référencé |
| Exemple de recherche `realDaysPerIdealDay` | 23 | **Dégradé** : le calcul utilise `realdays`, identifiant non déclaré (coquille du texte) |
| Exemple `try/catch` de `deletePage` | 46 | **Dégradé** : le `catch` apparaît avant l'accolade fermante du `try` |
| Notes 2 et 3 de la page 34 | 34 | Numérotation mélangée, les deux notes sont imprimées sur la même ligne |
| Encadré « FUNCTIONS SHOULD DO ONE THING » | 35 | Présent ; ce n'est pas une figure mais un callout |

Aucune figure graphique identifiable dans ces pages. Certains passages sont composés en lignes très courtes (p. 20, 26, 35, 48), ce qui suggère un encadré ou un flottant dont la mise en page est perdue dans l'extraction : le texte est continu, l'objet graphique ne l'est pas. À traiter comme un artefact de conversion, non comme un contenu manquant du livre.

## Ce que les chapitres ne disent pas

- **Aucune preuve.** L'auteur l'admet pour la taille des fonctions (p. 34). Il n'y a ni mesure, ni étude de défauts, ni corrélation entre longueur et coût de maintenance. Les chiffres cités (3 000, 100-300, 20-30 lignes) sont une autobiographie, pas une donnée.
- **Aucun critère de sortie stable pour « une chose ».** Le critère dépend du nom et du niveau d'abstraction, donc du jugement. Deux développeurs peuvent extraire des ensembles différents sans violer le texte.
- **Rien sur le sur-découpage.** Le chapitre pousse à extraire, mais ne dit jamais quand une fonction est trop petite, ni comment éviter la cascade de méthodes à un appel. Le Listing 3-3 est présenté comme un idéal, ce qui suggère que la limite est très basse, sans être définie.
- **Rien sur le coût d'exécution.** L'affirmation que les petites fonctions sont préférables ne discute ni l'inlining, ni la pile d'appels, ni les langages sans optimisation : la question n'est jamais posée.
- **Rien sur les API publiques.** Renommer est présenté comme peu coûteux (p. 30, p. 40), ce qui vaut pour un code privé ou un IDE qui refactorise tout le dépôt. Le coût d'un renommage de contrat public, de sérialisation ou d'URL n'est pas traité.
- **Rien sur les exceptions elles-mêmes.** Le chapitre recommande les exceptions plutôt que les codes d'erreur, mais ne traite ni leur hiérarchie, ni les exceptions vérifiées de Java (contexte de l'époque), ni le coût d'un `catch` trop large — alors que l'exemple de la page 47 attrape `Exception`.
- **Rien sur la concurrence ni l'état.** `SetupTeardownIncluder` est un objet à champs mutables ; `Session.initialize()` est un effet global. Le chapitre raisonne sur un seul fil d'exécution.
- **Rien sur l'internationalisation ni la culture.** Le nommage est supposé anglophone et l'humour supposé partagé, ce qui est justement le point du « cute » — mais aucune règle n'est donnée pour les équipes non anglophones.
- **Rien sur la testabilité au-delà des arguments.** Le lien arguments/tests est quantitatif (combinaisons), pas qualitatif.

## Lecture d'agent

Ce que ces deux chapitres donnent à un agent, c'est un **modèle de coût de lecture**, pas une checklist.

1. **Un nom est un cache de contexte.** `getThem()` oblige le lecteur à charger quatre faits externes ; `getFlaggedCells()` les inline. Un agent qui écrit du code pour un humain doit considérer chaque identifiant comme une occasion de supprimer une question, et chaque commentaire explicatif comme l'aveu d'un nom raté (p. 18). Corollaire pratique : si un agent doit commenter une variable, il doit d'abord essayer de la renommer.
2. **Le test d'extraction [G34] est mécanisable à moitié.** Un agent peut détecter qu'une fonction contient plusieurs niveaux d'abstraction (appels de haut niveau mêlés à des `append`, des arithmétiques, des littéraux), mais il ne peut pas décider seul si le nom extrait est une reformulation ou un vrai concept. C'est le point où l'agent doit proposer, pas appliquer.
3. **Les signaux sont plus fiables que les règles.** Un booléen en paramètre, un `switch` sur un type, un code d'erreur retourné, une fonction qui affecte et retourne : ce sont des motifs détectables syntaxiquement, et chacun pointe vers un défaut de découpage. Un agent peut les signaler avec un taux de faux positifs faible, ce qui est plus utile que d'annoncer « cette fonction fait plus d'une chose ».
4. **La STEPDOWN RULE est une règle d'ordre de fichier.** Elle se traduit directement en convention de génération : fonction publique d'abord, puis les niveaux suivants dans l'ordre d'appel. Un agent qui génère un module peut l'appliquer sans comprendre le domaine, et le résultat est lisible même si le découpage est imparfait.
5. **La séquence d'écriture compte plus que le résultat.** Le chapitre 3 dit explicitement que personne n'écrit propre du premier coup (p. 49). Pour un agent, cela légitime un flux en deux temps : produire une version qui marche et qui est testée, puis refactorer sous tests. Un agent qui tente d'écrire directement la version finale produit souvent du code élégant et faux ; un agent qui refactore sans tests produit du code cassé et élégant.
6. **Les limites à ne pas franchir sans demander.** Renommer une API publique, changer la signature d'une méthode exportée, remplacer des codes d'erreur par des exceptions : ce sont des changements de contrat, pas des refactorings. Le livre les présente comme des améliorations locales ; dans un dépôt réel, ils ont un coût de coordination que le texte ignore.
7. **Le critère final n'est pas la conformité.** La conclusion du chapitre 3 (p. 49) déplace le but : les fonctions doivent former une langue. Une base qui respecte toutes les règles et dont les noms ne racontent rien a échoué au test de Ward (p. 39). Inversement, `SetupTeardownIncluder` viole sa propre règle sur les drapeaux et reste un bon exemple — ce qui est peut-être la leçon la plus utile du chapitre : les règles servent à voir les compromis, pas à les nier.

### Table de diagnostic

| Signal observable | Lecture | Action proposée | Page |
|---|---|---|---|
| Un commentaire décrit ce que fait un nom | le nom a échoué | renommer avant de commenter | 18 |
| Un nom de conteneur (`List`, `Map`, `[]`) | encodage d'implémentation | nommer le concept | 19, 24 |
| Un suffixe `Info`, `Data`, `Object`, `String` | bruit | supprimer le suffixe ou changer le concept | 21 |
| Une série `a1`, `a2` ou un nom d'une lettre hors boucle courte | non-information | nommer par rôle | 21-22, 25 |
| Un booléen dans la signature | fonction à deux comportements | scinder en deux fonctions | 41 |
| Un `switch` sur un type | polymorphisme manquant | ABSTRACT FACTORY + interface | 39 |
| Une fonction qui modifie un paramètre | argument de sortie | méthode sur l'objet, ou retour | 45 |
| Une fonction qui agit et retourne un statut | CQS violé | séparer commande et requête | 45-46 |
| Un code d'erreur retourné et testé dans un `if` | couplage et imbrication | exceptions | 46 |
| Un `try` qui n'est pas le premier mot | traitement d'erreur mélangé | extraire le corps, isoler le `catch` | 47 |
| Une énumération `Error` partagée | aimant à dépendances | hiérarchie d'exceptions | 47-48 |
| Le même bloc recopié | duplication | extraire, nommer le concept commun | 48 |
| Trois `return` dans une fonction de 5 lignes | faux problème | laisser tel quel | 49 |

### Ce qu'un agent ne peut pas décider seul

Trois jugements restent hors de portée d'une analyse syntaxique : le niveau d'abstraction d'une expression (dépend du domaine), le caractère « reformulation » d'un nom extrait (dépend du vocabulaire), et le degré de détail utile au lecteur (dépend du public). Un agent peut produire des candidats et des mesures — nombre d'arguments, profondeur d'indentation, présence de drapeaux, duplication textuelle — mais la décision de découper reste une décision de conception. Le chapitre lui-même ne fournit pas d'algorithme : il fournit des exemples et un critère esthétique, ce qui est probablement tout ce qu'on peut fournir.

