# Chapitres 14 à 16 — Trois études de cas (p. 193-284)

Ces trois chapitres abandonnent le catalogue de principes pour montrer le travail en train de se faire. Martin y refactorise trois codes de nature très différente : un module qu'il vient d'écrire et qui a pourri (`Args`), un module d'un framework célèbre déjà propre (`ComparisonCompactor` de JUnit), et une classe d'une bibliothèque open source jugée « bonne » mais faiblement testée (`SerialDate`). Le fil commun n'est pas une technique mais un régime de travail : disposer de tests, avancer par micro-changements qui gardent le système vert, et accepter de traverser des états intermédiaires laids. Les trois études montrent aussi trois échecs différents de ce régime : la tentation d'empiler des features, la tentation d'être trop malin, et la tentation de réécrire une API publique. Enfin, elles documentent une asymétrie que les chapitres précédents laissaient implicite : ce qui autorise le refactoring n'est pas le talent, c'est la couverture de tests — et quand elle manque, il faut commencer par l'écrire.

## Repères

| Section | Pages |
|---|---|
| Ch. 14 : ouverture, exemple d'usage (Listing 14-1) | 193-194 |
| Args Implementation (Listings 14-2 à 14-7) | 194-200 |
| How Did I Do This? | 200-201 |
| Args: The Rough Draft (Listings 14-8 à 14-10) | 201-212 |
| So I Stopped ; On Incrementalism (Listing 14-11) | 212-214 |
| String Arguments : migration vers `ArgumentMarshaler` | 214-225 |
| Args.java (After first refactoring) (Listing 14-12) | 226-231 |
| Iterator, `set` abstrait, suppression du type-case | 231-237 |
| Ajout du type `double`, puis d'`ArgsException` | 237-242 |
| Tests et version finale (Listings 14-13 à 14-16) | 242-249 |
| Partitioning, SRP, conclusion | 250 |
| Ch. 15 : JUnit, `ComparisonCompactor`, tests (Listing 15-1) | 251-254 |
| Code original (Listing 15-2) et contre-exemple « defactored » (15-3) | 254-257 |
| Refactorings successifs (15-4 intermédiaire, 15-5 final) | 257-265 |
| Ch. 16 : First, Make It Work | 267-270 |
| Then Make It Right : commentaires, nom, enums, factory | 270-275 |
| Then Make It Right : tables, enums, méthodes, algèbre de dates | 275-282 |
| Passe finale, couverture, conclusion | 283-284 |

La page 266 est blanche. **Aucune figure** dans ces trois chapitres : uniquement des listings. Le chapitre 14 en contient seize, le chapitre 15 cinq, le chapitre 16 aucun listing numéroté — il renvoie en permanence à l'annexe B (`Listing B-1` à `B-16`, p. 349-405), **absente de ce volume de pages**. On ne voit donc de `SerialDate` que des fragments cités en cours de texte, repérés par des numéros de ligne.

#### Réserves sur les listings

Plusieurs listings sont matériellement abîmés dans la source, et il faut le dire avant de les commenter :

- **Listing 14-2** (p. 194-196) : les accolades sont déplacées. Une accolade ouvrante isolée précède `parseArgumentStrings`, et les fermetures de `parseArgumentCharacter`, `has`, `nextArgument` et des `getXXX` ont disparu. Le code tel qu'imprimé ne compile pas.
- **Listings 14-8 à 14-12** : même symptôme, avec des séries d'accolades orphelines en fin de listing (p. 205, 212, 231). Les corps de méthodes sont néanmoins lisibles.
- **Listing 14-16** (p. 247-249) : tronqué, et volontairement imparfait — Martin précise p. 250 qu'il reste « à portée » de la solution finale et laisse les dernières transformations au lecteur.
- **Listing 14-13** (p. 243) : `testInvalidArgumentFormat` attend `ErrorCode.INVALID_FORMAT`, alors que le Listing 14-7 (p. 200) nommait la constante `INVALID_ARGUMENT_FORMAT` et que le Listing 14-15 (p. 247) utilise bien `INVALID_FORMAT`. C'est une dérive de version entre listings, pas une subtilité.
- **p. 238** : `testInvalidDouble` vérifie `args.getInt('x')` sur un argument déclaré `##` — probable copier-coller de `testInvalidInteger`.
- **Listing 15-3** : le titre imprimé est « ComparisonCompator » au lieu de `ComparisonCompactor` (coquille).
- **p. 261** : `suffixOverlapsPrefix` utilise `prefixLength` alors que la variable s'appelle encore `prefixIndex` à ce stade ; **p. 277** : `WEDNESDAY(Calendar.WEDNESDAY),s`. Artefacts d'impression/OCR, sans portée conceptuelle.

---

## Chapitre 14 — Successive Refinement (p. 193-250)

### 14.1 Le contexte : un parseur d'arguments en Java

`Args` se construit avec un schéma et le tableau `String[]` de `main`, puis s'interroge par type (Listing 14-1, p. 194). Le schéma `"l,p#,d*"` déclare un booléen `-l`, un entier `-p`, une chaîne `-d`. Les suffixes sont le vrai langage du module : rien = booléen, `*` = chaîne, `#` = entier, `##` = double, `[*]` = tableau de chaînes. Si le schéma ou la ligne de commande sont invalides, le constructeur lève `ArgsException`, dont `errorMessage()` fournit un texte prêt à afficher.

Le contrat est volontairement étroit : une exception à la construction, des accesseurs ensuite. C'est ce contrat que la refactorisation devra préserver, et c'est lui qui rend l'exercice mesurable.

### 14.2 Le point d'arrivée présenté comme point de départ (p. 194-200)

Le chapitre présente d'abord le code **final** (Listing 14-2), avec cette consigne : « Please read it very carefully. I worked hard on the style and structure » (p. 194). La structure tient en trois champs :

| Champ | Rôle |
|---|---|
| `Map<Character, ArgumentMarshaler> marshalers` | associe chaque lettre du schéma à un objet qui sait stocker et restituer une valeur |
| `Set<Character> argsFound` | mémorise les lettres effectivement rencontrées, pour `has()` |
| `ListIterator<String> currentArgument` | curseur partagé sur les arguments, consommé par les marshalers qui attendent une valeur |

Le parsing se fait en deux temps. `parseSchema` découpe sur la virgule et délègue à `parseSchemaElement`, qui lit le premier caractère, valide que c'est une lettre, puis choisit l'implémentation d'après le suffixe. `parseArgumentStrings` avance sur la liste ; dès qu'un argument ne commence pas par `-`, il appelle `previous()` puis **s'arrête**. Ce détail est une décision de conception non commentée : tout ce qui suit le premier argument positionnel est ignoré.

`ArgumentMarshaler` (Listing 14-3, p. 197) est une interface à une méthode, `void set(Iterator<String> currentArgument)`. Chaque implémentation (booléen, chaîne, entier) porte sa valeur dans un champ privé et expose un `static getValue(ArgumentMarshaler am)` qui teste `instanceof` et renvoie une valeur par défaut (`false`, `""`, `0`) si le marshaler est nul ou du mauvais type. Les `double` et `String[]` sont annoncés comme laissés en exercice au lecteur (p. 198).

`ArgsException` (Listing 14-7, p. 198-200) porte trois champs — `errorArgumentId`, `errorParameter`, `errorCode` — un enum `ErrorCode` à neuf valeurs, et surtout le `switch` de `errorMessage()` qui centralise tous les textes. C'est là que se loge le compromis dont Martin parlera p. 250.

Le commentaire de Martin sur ce listing est double. D'abord une remarque sur le langage : il s'étonne de la quantité de code nécessaire pour étoffer un concept aussi simple (p. 200), avec une note de bas de page avouant une réécriture en Ruby sept fois plus courte et de structure légèrement meilleure. Ensuite un critère d'extensibilité : ajouter un type de date ou de nombre complexe ne demanderait qu'un nouveau dérivé, un `getXXX`, un `case` dans `parseSchemaElement`, un code d'erreur et un message.

### 14.3 La méthode : « dirty code first » (p. 200-201)

La section *How Did I Do This?* est la clé méthodologique du chapitre. Martin refuse le mythe de l'écriture en une passe :

> « To write clean code, you must first write dirty code and then clean it. » (p. 200)

Il file la métaphore du brouillon d'écolier — premier jet, deuxième jet, jets successifs — et ajoute que la programmation relève plus de l'artisanat que de la science. Le diagnostic sur les débutants est sévère : ils croient que l'objectif premier est que le programme marche, puis passent à autre chose en laissant le code dans l'état où il a fini de marcher. Verdict : « Most seasoned programmers know that this is professional suicide » (p. 201).

Ce que le chapitre **montre** ensuite est plus intéressant que ce qu'il affirme : il exhibe le brouillon lui-même, et il l'exhibe dans son état le plus avancé — donc le plus laid.

### 14.4 Le brouillon (p. 201-212)

Le Listing 14-8 est une classe `Args` monolithique. Inventaire des dégâts :

| Symptôme | Manifestation |
|---|---|
| Variables d'instance pléthoriques | schéma, `args`, `valid`, `unexpectedArguments` (`TreeSet`), trois `Map` par type, `argsFound`, `currentArgument` (index entier), `errorArgumentId`, `errorParameter = "TILT"`, `errorCode` |
| Duplication par type | `booleanArgs`, `stringArgs`, `intArgs` + `isBooleanArg`/`isStringArg`/`isIntArg` + `setBooleanArg`/`setStringArg`/`setIntArg` |
| Exception privée vide | `private class ArgsException extends Exception {}` — un signal, pas une information |
| Exception avalée | `parse()` entoure `parseArguments()` d'un `catch (ArgsException e) {}` et renvoie `valid` |
| Erreurs en état global | `valid = false`, `errorArgumentId`, `errorCode` écrits depuis les setters |
| Sentinelle textuelle | `"TILT"` comme paramètre d'erreur par défaut ; `throw new Exception("TILT: Should not get here.")` |
| Indexation manuelle | `currentArgument++` puis `args[currentArgument]`, avec `ArrayIndexOutOfBoundsException` en garde-fou |
| Accesseurs défensifs | `falseIfNull`, `zeroIfNull`, `blankIfNull` |

Martin décrit lui-même la chose comme « a festering pile » (p. 206) et assume la responsabilité : il *voulait* garder de l'ordre, les noms et une structure grossière le prouvent, mais il reconnaît avoir laissé le problème lui échapper.

Deux listings antérieurs servent de preuve généalogique. Le Listing 14-9 (version booléens seuls) est compact et lisible : une `Map<Character, Boolean>`, un compteur, un `TreeSet` d'inconnus. Le Listing 14-10 (booléens + chaînes) ajoute une `Map`, un curseur, un `ErrorCode` à deux valeurs, et déjà le `switch` d'erreur. Conclusion de Martin : c'est l'ajout du type entier qui a fait fermenter le tas (p. 212). Le point n'est pas anecdotique, c'est une loi d'évolution : le coût marginal d'un type n'est pas linéaire, il croît avec le nombre de points d'insertion.

### 14.5 L'arrêt (p. 212)

C'est le moment le plus instructif du chapitre. Martin a encore deux types à ajouter. Il pourrait continuer : ça marcherait. Il s'arrête quand même, parce qu'il prévoit que le résultat serait un gâchis trop gros pour être rattrapé.

Le diagnostic est formulé comme une règle de trois : chaque type d'argument exige du code en **trois endroits** — (1) le parsing de l'élément de schéma pour choisir la `HashMap`, (2) le parsing de la ligne de commande et la conversion vers le type réel, (3) un `getXXX` pour rendre la valeur typée. La conclusion est un raisonnement par motif :

> « Many different types, all with similar methods—that sounds like a class to me. » (p. 212)

D'où `ArgumentMarshaler`. Noter la chronologie : l'abstraction naît d'une observation sur la *répétition des points d'insertion*, pas d'une intuition abstraite sur le polymorphisme. C'est un critère réutilisable : quand un nouveau cas d'espèce force N modifications dispersées, le seam est là.

### 14.6 On Incrementalism (p. 212-214)

La section commence par un avertissement contraire à l'air du temps :

> « One of the best ways to ruin a program is to make massive changes to its structure in the name of improvement. » (p. 212)

Le remède est TDD, non comme dogme de test mais comme **discipline de continuité** : il s'interdit toute modification qui casse le système (p. 213). Martin disposait, dit-il, d'une suite de tests unitaires JUnit *et* d'une suite d'acceptance FitNesse, écrites pendant qu'il construisait le tas. C'est cette double suite qui rend la suite du chapitre possible.

La première étape est volontairement inerte : ajouter à la fin du fichier le squelette `ArgumentMarshaler` avec trois sous-classes vides (Listing 14-11, p. 213). Aucun test ne peut casser. Puis changer le type de la `Map` des booléens de `Boolean` à `ArgumentMarshaler` — la modification la plus simple possible, celle qui casse le moins de choses.

### 14.7 La panne et sa réparation (p. 214)

Ce micro-changement casse des tests. `getBoolean` faisait `falseIfNull(booleanArgs.get(arg).getBoolean())` ; `booleanArgs.get('y')` renvoie désormais `null`, donc l'appel `.getBoolean()` lève une `NullPointerException` **avant** que `falseIfNull` puisse servir. La leçon est explicitement tirée : le garde-fou ne protégeait pas le bon objet.

La réparation est racontée en quatre micro-pas, et c'est là que le chapitre est le plus honnête sur la mécanique réelle :

1. supprimer `falseIfNull` devenu inutile — les tests échouent toujours *de la même façon*, ce qui confirme qu'aucune erreur nouvelle n'a été introduite ;
2. scinder en deux lignes avec une variable locale `argumentMarshaler` ;
3. raccourcir en `am` parce que le nom long est redondant et encombre [N5] ;
4. ajouter le test de nullité : `am != null && am.getBoolean()`.

Le point méthodologique est dans l'étape 1 : un test qui échoue **identiquement** après une suppression est une information positive. C'est un usage du rouge comme instrument de mesure, pas seulement comme signal d'alarme.

### 14.8 La migration, type par type (p. 214-231)

Les pages 214 à 225 déroulent la même séquence trois fois (booléen, chaîne, entier), puis la factorisent. Le tableau ci-dessous donne la logique, pas la chronologie exhaustive — Martin parle d'une très grande quantité de changements minuscules.

| Étape | Problème | Geste | Page |
|---|---|---|---|
| 1 | Trois `Map` typées, trois familles de setters | Faire porter la valeur par `ArgumentMarshaler` ; commencer par les booléens | 213-214 |
| 2 | NPE sur `getBoolean` d'un argument absent | Déplacer le test de nullité sur le marshaler, supprimer `falseIfNull` | 214 |
| 3 | Comportement dupliqué dans le type de base | Accumuler `setString`/`getString` puis `setInteger`/`getInteger` dans `ArgumentMarshaler` | 215-216 |
| 4 | Classe de base fourre-tout | Rendre `set(String)` abstrait, l'implémenter dans les dérivés, supprimer l'ancien | 217 |
| 5 | `get()` doit renvoyer des types différents | Retourner `Object` et caster chez l'appelant ; cast = laideur assumée | 218 |
| 6 | Trois `Map` + trois `instanceof` | Ajouter une `Map` unique `marshalers`, migrer les `isXxxArg` un par un, puis les inliner | 221-222 |
| 7 | Gestion d'erreur éclatée dans les setters | Regrouper le `try/catch` dans `setArgument` | 223 |
| 8 | `getBoolean` doit tolérer le mauvais type | Ajouter `catch (ClassCastException)` — révélé par FitNesse, pas par JUnit | 224 |
| 9 | Trois `Map` devenues mortes | Les supprimer une à une, après migration de chaque usage | 224-225 |
| 10 | Trois `parseXxxSchemaElement` vidés | Les inliner dans `parseSchemaElement` | 225 |
| 11 | `setIntArg` a besoin de `args` **et** de `currentArgument` | Passer un `Iterator<String>` unique plutôt que deux paramètres [F1] | 231 |
| 12 | Type-case dans `setArgument` [G23] | Déplacer les setters dans les dérivés, via `set(Iterator)` abstrait | 232-236 |
| 13 | Classe abstraite sans état | Transformer `ArgumentMarshaler` en interface | 237 |

Trois épisodes méritent d'être isolés.

**Le test qui manquait (p. 224).** Le `ClassCastException` n'apparaît que parce que les tests FitNesse vérifiaient qu'un `getBoolean` sur un argument non booléen renvoie `false`. Les tests unitaires, eux, ne le vérifiaient pas — et Martin n'avait exécuté que les unitaires. Il en tire une correction de processus : ajouter un test unitaire qui invoque tous les tests FitNesse (note 2, p. 224). C'est l'aveu le plus utile du chapitre : la couverture n'est pas une propriété du code, c'est une propriété de la suite, et deux suites peuvent couvrir des contrats différents.

**L'itérateur passé pour rien (p. 233).** `setBooleanArg` reçoit un `Iterator` dont il n'a aucun besoin. Justification : `setIntArg` et `setStringArg` en auront besoin, et l'unicité de la signature abstraite exige de l'aligner. Martin note que mettre des choses en place pour pouvoir les retirer ensuite est courant en refactoring. D'où l'image :

> « Refactoring is a lot like solving a Rubik's cube. » (p. 233)

**Le type-case (p. 231-236).** Après la première refactorisation, Martin juge le résultat « a bit disappointing » (p. 231) : les variables sont toujours en haut, `setArgument` contient une chaîne de `instanceof`, les setters sont laids, la gestion d'erreur pèse. Il faut noter ce moment : la refactorisation a produit un mieux *insuffisant*, et le chapitre ne le cache pas. La suppression du `if/else` se fait en déplaçant d'abord la gestion d'erreur hors du `if`, puis en déployant les setters un par un dans les dérivés, en supprimant `setBooleanArg` dès qu'il devient inutile, puis en unifiant les trois branches (`m.set(currentArgument)`) — le « coup de grâce » du type-case (p. 236).

### 14.9 Ajouter un type, mesurer l'abstraction (p. 237-239)

Le test de l'abstraction est simple : ajouter `double`. Martin procède dans l'ordre TDD — test d'abord (`testSimpleDoublePresent`), puis détection de `##` dans `parseSchemaElement`, puis `DoubleArgumentMarshaler`, puis `ErrorCode`, puis `getDouble`, puis tests d'erreur (`testInvalidDouble`, `testMissingDouble`). Le coût est conforme à la promesse de la p. 200 : un dérivé, un getter, une branche, deux codes d'erreur. C'est la validation empirique du design, et le seul endroit du chapitre où l'extensibilité est *mesurée* plutôt qu'affirmée.

### 14.10 Séparer l'exception (p. 239-249)

Diagnostic : le code d'exception est laid et n'appartient pas à la classe `Args`, et le module laisse de surcroît fuiter `ParseException`, qui n'est pas à lui (p. 239). Geste : créer `ArgsException` dans son propre module, y déplacer `ErrorCode` et tout le formatage, et ne plus laisser fuiter que ce type. Coût annoncé : une trentaine de micro-étapes, tests verts entre chaque (p. 242).

Le résultat (Listings 14-13 à 14-16) comprend la suite de tests (`ArgsTest`, 15 cas), les tests de messages (`ArgsExceptionTest`, 6 cas), l'exception et la classe `Args` allégée. `parse()` ne renvoie plus de booléen : il lève. `parseElement` lève `UNEXPECTED_ARGUMENT` au lieu d'accumuler dans un `TreeSet`. `setArgument` attache l'identifiant d'argument à l'exception (`e.setErrorArgumentId(argChar)`) au lieu de salir l'état de `Args`. Les getters conservent leur `try/catch` de cast avec valeur par défaut — la laideur résiduelle est localisée et assumée.

### 14.11 Bilan du chapitre 14

Ce qui est gagné : une `Map` au lieu de trois, un type-case supprimé, une exception unique et nommée, une extension à coût constant, et surtout un solde de changements dominé par les suppressions (p. 250). La formule qui généralise :

> « Much of good software design is simply about partitioning » (p. 250)

Ce qui reste imparfait, et que Martin signale lui-même :

- `errorMessage()` dans `ArgsException` viole la SRP (le formatage des messages n'est pas la détection d'erreur), et Martin tranche : c'est un compromis assumé (p. 250). Les utilisateurs qui veulent d'autres textes devront réécrire.
- Les getters gardent des `catch` de `ClassCastException` avec valeurs par défaut : un contrat silencieux, jamais discuté.
- `nextArgument()` et `usage()` restent des méthodes publiques marginales, non couvertes par les tests montrés.
- Le listing final (14-16) est incomplet : le lecteur doit finir le travail.
- La décision d'arrêter le parsing au premier argument non préfixé par `-` n'est ni commentée ni testée.
- Aucune mesure de temps n'est donnée, sinon indirectement par le nombre d'étapes.

La conclusion théorique dépasse largement le cas :

> « It is not enough for code to work. » (p. 250)

Le raisonnement est économique et cumulatif : un mauvais planning se refait, une mauvaise exigence se redéfinit, une mauvaise dynamique d'équipe se répare, mais le mauvais code pourrit et fermente, devenant un poids définitif. Le corollaire pratique est un argument de temporalité : nettoyer une saleté du matin l'après-midi est facile ; nettoyer une saleté de cinq minutes est trivial. D'où l'injonction finale : ne jamais laisser la pourriture s'installer.

---

## Chapitre 15 — JUnit Internals (p. 251-266)

### 15.1 Le contexte et le point de départ

`ComparisonCompactor` résout un problème étroit : quand deux chaînes diffèrent, produire un message qui rend la différence visible avec du contexte. `ABCDE` contre `ABXDE` doit donner `<...B[X]D...>` : crochets autour du delta, points de suspension quand du contexte est coupé, longueur de contexte paramétrable.

Le chapitre commence par les tests (Listing 15-1, p. 252-254), et la consigne est double : comprendre l'exigence, mais aussi **critiquer la structure des tests**. La suite couvre dix-neuf cas : message absent, préfixe commun, suffixe commun, chaînes identiques, contexte nul, chevauchements (dont le cas où l'attendu est plus long que l'actuel et inverse), `null` attendu, `null` réel, et un cas historique `testBug609972` sur `"S&P500"` contre `"0"` avec un contexte de 10.

Martin annonce une couverture de 100 % mesurée par analyse de couverture — chaque ligne, chaque `if`, chaque boucle étant exécutés par les tests (p. 254) — et en tire un respect explicite pour le travail des auteurs. Ce n'est pas une règle générale qu'il énonce, mais l'usage qu'il fait ici de la couverture : elle fonde la confiance avant toute critique de style.

### 15.2 Le code (p. 254-256)

Le Listing 15-2 tient en une classe de cinq champs préfixés `f` (`fContextLength`, `fExpected`, `fActual`, `fPrefix`, `fSuffix`), trois constantes (`ELLIPSIS`, `DELTA_END`, `DELTA_START`) et sept méthodes :

- `compact(String message)` : si l'une des chaînes est nulle ou si elles sont égales, formater directement ; sinon calculer préfixe et suffixe communs, compacter les deux chaînes, formater.
- `compactString(String source)` : encadrer le delta de crochets, préfixer par le contexte gauche et suffixer par le contexte droit, avec `...` si du texte est omis.
- `findCommonPrefix`, `findCommonSuffix` : boucles d'indices, la seconde s'arrêtant au préfixe.
- `computeCommonPrefix`, `computeCommonSuffix` : extraits de contexte, avec des expressions longues et des `+1` disséminés.
- `areStringsEqual` : un `equals`.

Le jugement est nuancé : il y a des expressions longues et d'étranges `+1` (p. 256), mais l'ensemble est bon. Pour le prouver, Martin exhibe un **contre-exemple hypothétique** (Listing 15-3, p. 256-257) : la même logique écrite en style dégradé — `ctxt`, `s1`, `s2`, `pfx`, `sfx`, boucles inlinées dans `compact`, `"...":""` dupliqué. Ce listing n'est pas du code JUnit : c'est un argument par contraste, et il faut le lire comme tel. Le message : le code d'origine a déjà fait les choix structurants ; ce qui reste relève du poli.

### 15.3 La suite des transformations

Le prétexte est le Boy Scout Rule : laisser le module plus propre qu'on ne l'a trouvé, même s'il était déjà propre.

| Étape | Problème | Geste | Page |
|---|---|---|---|
| 1 | Préfixe `f` des champs | Supprimer l'encodage de portée, devenu redondant [N6] | 257 |
| 2 | Conditionnel non encapsulé en tête de `compact` [G28] | Extraire `shouldNotCompact()` | 257-258 |
| 3 | `this.expected` / `this.actual` masquant des locales homonymes [N4] | Renommer les locales `compactExpected` / `compactActual` | 258 |
| 4 | Conditionnel négatif [G29] | Inverser en `canBeCompacted()` | 258 |
| 5 | Nom `compact` trompeur : la méthode peut ne pas compacter et renvoie un message [N7] | Renommer `formatCompactedComparison` | 258 |
| 6 | La méthode mélange compactage et formatage [G30] | Extraire `compactExpectedAndActual()`, promouvoir deux champs | 258-259 |
| 7 | Convention incohérente : deux méthodes écrivent des champs, deux renvoient des valeurs [G11] | Faire retourner `findCommonPrefix` / `findCommonSuffix` | 259 |
| 8 | Noms `prefix`/`suffix` imprécis [N1] | Renommer en `prefixIndex` / `suffixIndex` | 259 |
| 9 | Couplage temporel caché : le suffixe dépend du préfixe [G31] | Passer `prefixIndex` en argument | 259-260 |
| 10 | L'argument passé est arbitraire, rien n'explique l'ordre [G32] | Reculer : fusionner en `findCommonPrefixAndSuffix()` qui appelle le préfixe | 260 |
| 11 | Boucle de suffixe illisible | Extraire `charFromEnd` et `suffixOverlapsPrefix` | 260-261 |
| 12 | `suffixIndex` est 1-based, d'où les `+1` [G33] | Devenir 0-based, renommer `suffixLength`, absorber les `+1` | 261-262 |
| 13 | Deux `if` peut-être morts dans `compactString` [G9] | Les commenter, lancer les tests, constater qu'ils passent, les supprimer | 262 |
| 14 | Composition encore obscure | Décomposer en `startingEllipsis`, `startingContext`, `delta`, `endingContext`, `endingEllipsis` | 263-265 |

Deux moments valent d'être détaillés, parce qu'ils contredisent l'image d'un refactoring linéaire.

**L'étape 9-10 est un aller-retour.** Passer `prefixIndex` en paramètre fonctionne mais ne *documente* pas la dépendance : un autre programmeur pourrait le retirer sans comprendre pourquoi il est là. Martin revient en arrière et crée une méthode qui appelle explicitement le calcul du préfixe avant celui du suffixe, rendant l'ordre beaucoup plus visible. Le paramètre inutile est éliminé, la dépendance devient structurelle. C'est un cas où la première solution correcte est rejetée pour une raison de lisibilité, pas de comportement.

**L'étape 12-13 révèle une condition morte.** En passant de 1-based à 0-based, Martin doit transformer `if (suffixLength > 0)` en `>= 0` — et découvre que ce changement n'a aucun sens. Conclusion : le `if` d'origine était **non fonctionnel**, puisque `suffixIndex` ne pouvait jamais être inférieur à 1 et que la condition était donc toujours vraie. Le second `if` tombe pour la même raison. Martin note qu'il ne s'agissait pas tout à fait d'un bug, mais que la garde ne décidait rien. Les deux conditions étaient toujours satisfaites, et les tests les exécutaient sans jamais révéler leur inutilité : la couverture à 100 % mesurait l'exécution, pas la nécessité.

### 15.4 Le résultat et l'aveu

Le Listing 15-5 (p. 263-265) réorganise la classe en deux groupes : les fonctions d'analyse d'abord (`shouldBeCompacted`, `shouldNotBeCompacted`, `findCommonPrefixAndSuffix`, `charFromEnd`, `suffixOverlapsPrefix`, `findCommonPrefix`), les fonctions de synthèse ensuite (`compact`, `startingEllipsis`, `startingContext`, `delta`, `endingContext`, `endingEllipsis`), triées topologiquement pour que chaque définition suive immédiatement son usage.

Le point le plus honnête du chapitre est l'aveu de régression volontaire : Martin a ré-inliné des méthodes extraites à l'étape 6, et a inversé le sens de `shouldNotBeCompacted` en `shouldBeCompacted` via une double négation — exactement ce qu'il avait critiqué plus tôt.

> « Often one refactoring leads to another that leads to the undoing of the first. » (p. 265)

La conclusion est cohérente avec le prétexte : le Boy Scout Rule est satisfait, le module est un peu plus propre, les auteurs avaient déjà bien travaillé, et aucun module n'est à l'abri d'une amélioration (p. 265).

### 15.5 Ce qui reste imparfait au chapitre 15

- Le résultat n'est pas objectivement plus simple sur tous les axes : la classe passe de sept à treize méthodes, et `shouldBeCompacted` n'est qu'une double négation de `shouldNotBeCompacted`. Martin reconnaît les régressions de décision, pas ce gonflement de surface.
- Le nommage reste affaire de goût : `formatCompactedComparison` est long, `delta(s)` est cryptique hors contexte.
- Aucun test nouveau n'est écrit — la couverture était déjà de 100 %, et le chapitre ne se demande jamais si les tests couvrent le *bon* contrat (leçon pourtant tirée au chapitre 14 avec FitNesse).
- Le listing 15-3 « defactored » est un homme de paille assumé, pas une mesure.
- Martin affirme une couverture de 100 % (p. 254) sans montrer le rapport ; on doit le croire.

---

## Chapitre 16 — Refactoring SerialDate (p. 267-284)

### 16.1 Le contexte : réviser du bon code

`SerialDate` vient de la bibliothèque JCommon (`org.jfree.date`), écrite par David Gilbert. Martin pose immédiatement le cadrage : c'est du « good code », et il va le mettre en pièces. Il désamorce ensuite deux malentendus — ce n'est ni de la malveillance ni de l'arrogance, mais « a professional review », activité que médecins, pilotes et avocats pratiquent et que les programmeurs doivent apprendre à recevoir (p. 268).

La classe représente une date (un jour, pas un instant), ce qui justifie son existence face à `java.util.Date` et `java.util.Calendar`. Elle s'appuie sur un « serial number » : un numéro de jour depuis le 30 décembre 1899.

### 16.2 First, Make It Work (p. 268-270)

Le point de départ n'est pas un code sale, c'est un **test suite insuffisant**. Les tests existants passent tous, mais :

- `MonthCodeToQuarter` n'est appelé nulle part [F4] ;
- Clover mesure 91 statements exécutés sur 185, soit ~50 % [T2] ;
- la carte de couverture ressemble à une courtepointe, avec de gros blocs de code jamais exécutés.

Martin écrit donc sa propre suite (Listing B-4, p. 374, absent de ce volume), dont une partie est **commentée parce qu'elle échoue** : ces tests représentent le comportement qu'il estime correct. La couverture monte à 170/185 (92 %). C'est une technique à retenir : les tests rouges commentés servent de cahier des charges pendant qu'on refactorise.

Les corrections de cette première phase :

| Cas | Diagnostic | Correctif | Page |
|---|---|---|---|
| `testWeekdayCodeToString` insensible à la casse | Comportement évident [G2], test trivial [T3] | `equalsIgnoreCase` aux lignes 259 et 263 | 269 |
| Abréviations de mois (`"tues"`, `"thurs"`) | Pas évident que ce soit souhaitable | Tests laissés commentés, décision suspendue | 269 |
| `stringToMonthCode` refuse les noms courts | Les tests lignes 153-213 échouent | Boucle sur `shortMonthNames` puis `monthNames` (lignes 457-468) | 269 |
| `getFollowingDayOfWeek` | 25/12/2004 est un samedi ; le samedi suivant est le 01/01/2005, or la méthode renvoie le 25/12 | Erreur de condition aux limites [T5] : `if (baseDOW >= targetWeekday)` (ligne 685) | 269-270 |
| `getNearestDayOfWeek` | La ligne 719 n'est jamais exécutée : `adjust` est toujours négatif, donc `>= 4` est toujours faux [T8] | Réécriture avec `delta`, `positiveDelta`, modulo 7 et correction `> 3` | 269-270 |
| `weekInMonthToString`, `relativeToString` | Renvoient une chaîne d'erreur | Lever `IllegalArgumentException` | 270 |

Le cas `getFollowingDayOfWeek` est instructif à double titre : le bug est un `>` au lieu d'un `>=`, et l'historique des changements (ligne 43) montre que la fonction avait déjà été « réparée » [T6]. Un bug corrigé sans test de limite revient.

### 16.3 Then Make It Right (p. 270-283)

La passe est annoncée comme descendante, de la ligne 1 à la fin, avec exécution de **toute** la suite JCommon après chaque changement. C'est la condition de possibilité, rappelée une fois et jamais répétée.

#### Commentaires, nom, héritage (p. 270-272)

| Cible | Problème | Geste | Page |
|---|---|---|---|
| Historique des changements | Vestige des années 1960, redondant avec le contrôle de version [C1] | Supprimer | 270 |
| Imports | Liste longue | Wildcards `java.text.*`, `java.util.*` [J1] | 270 |
| Javadoc HTML | Quatre langages dans un fichier (Java, anglais, Javadoc, HTML) [G1] | Envisager `<pre>` ; critique non résolue | 270 |
| Nom de classe `SerialDate` | « serial » n'est pas descriptif [N1] ; le nom implique une implémentation alors que la classe est abstraite [N2] | Renommer `DayDate`, compromis après rejet de `Date` et `Day` | 271 |
| Héritage de `MonthConstants` | Astuce Java pour éviter les préfixes, mauvaise idée [J2] | Enum `Month` interne, avec `make(int)` | 271-272 |
| `serialVersionUID` | Contrôle manuel dangereux en cas d'oubli [G4] | Supprimer — décision contestée, défendue en note 2 | 272 |
| Commentaires redondants | Des endroits où s'accumulent mensonges et informations fausses [C2] | Supprimer | 272 |
| `SERIAL_LOWER_BOUND` / `SERIAL_UPPER_BOUND` | Noms imprécis, valeurs propres à `SpreadsheetDate` [G6][N1] | Renommer `EARLIEST_DATE_ORDINAL` / `LATEST_DATE_ORDINAL` puis descendre dans `SpreadsheetDate` | 272-273 |

Le cas `serialVersionUID` est le seul où Martin explicite un désaccord avec ses relecteurs (note 2, p. 272). Son argument : un `InvalidClassException` a une cause claire, tandis qu'un ID oublié produit un échec silencieux et indéfini. Sa morale est qu'il ne faut pas attendre de pouvoir désérialiser entre versions. C'est une position d'ingénierie, pas une règle du livre — et elle est signalée comme telle.

#### La factory (p. 273-275)

`MINIMUM_YEAR_SUPPORTED` et `MAXIMUM_YEAR_SUPPORTED` posent un dilemme : ils décrivent l'implémentation, donc n'ont rien à faire dans une classe abstraite ; mais `RelativeDayOfWeekRule` en a besoin pour valider un millésime, sans recevoir d'instance de `DayDate`. Martin suit la chaîne : `getDate` crée l'instance via `getPreviousDayOfWeek`/`getNearestDayOfWeek`/`getFollowingDayOfWeek`, qui appellent `addDays`, qui appelle `createInstance`, qui instancie `SpreadsheetDate` [G7].

Diagnostic : une classe de base ne doit pas connaître ses dérivés. Solution : `DayDateFactory`, classe abstraite à méthodes `protected abstract _makeDate(...)` et `_getMinimumYear`/`_getMaximumYear`, avec des méthodes statiques publiques qui délèguent à une instance unique, remplaçable par `setInstance`. `SpreadsheetDateFactory` l'implémente et porte les deux constantes. Martin décrit lui-même le montage comme une combinaison de SINGLETON, DECORATOR et ABSTRACT FACTORY (p. 274) — le vocabulaire de patterns arrive *après* le besoin, comme conséquence.

#### Constantes, tables, enums (p. 275-277)

| Cible | Problème | Geste | Page |
|---|---|---|---|
| Constantes de jour | Entiers bruts | Enum `Day` [J3] | 275 |
| `LAST_DAY_OF_MONTH` | Commentaire redondant [C3] ; table publique alors qu'une fonction donne la même donnée [G8] | Supprimer le commentaire, rendre privé | 275 |
| `AGGREGATE_DAYS_TO_END_OF_MONTH` | Inutilisée [G9] | Supprimer | 275 |
| `LEAP_YEAR_AGGREGATE_DAYS_TO_END_OF_MONTH` | Idem | Supprimer | 275 |
| `AGGREGATE_DAYS_TO_END_OF_PRECEDING_MONTH` | Utilisée seulement par `SpreadsheetDate` | Descendre, par cohésion et proximité [G10][G11] | 275 |
| Constantes de semaine dans le mois | Entiers | Enum `WeekInMonth` : `FIRST(1)` … `LAST(0)` | 275 |
| `INCLUDE_NONE`/`FIRST`/`SECOND`/`BOTH` | Nomenclature obscure | Enum `DateInterval` : `CLOSED`, `CLOSED_LEFT`, `CLOSED_RIGHT`, `OPEN` [N3] | 276 |
| Constantes de recherche de jour | Entiers | Enum `WeekdayRange` : `LAST`, `NEXT`, `NEAREST` | 276 |
| Champ `description` | Inutilisé [G9] | Supprimer avec accesseur et mutateur | 276 |
| Constructeur par défaut | Dégénéré [G12] | Supprimer, le compilateur le génère | 276 |
| `isValidWeekdayCode` | Rendu inutile par l'enum | Supprimer | 276 |
| Javadoc de `stringToWeekdayCode` | N'ajoute rien et devient faux [C2][C3] | Supprimer | 276 |
| `final` partout | Bruit [G12] | Supprimer, contre la recommandation de Simmons | 276 |

Sur les enums, l'argument de Martin n'est pas esthétique mais **opérationnel** : les valeurs ne sont plus des entiers, donc le renommage et le changement de type sont sûrs, sans chasse aux `-1` et aux `2` résiduels. C'est exactement le même argument que dans *Clean Code* ch. 3 sur les magic numbers, mais appliqué à l'outillage IDE.

Sur `final`, la position est explicitement minoritaire : Simmons recommande d'en répandre partout, Martin juge que le keyword ajoute peu et encombre, et que les tests attrapent déjà les erreurs visées. Désaccord documenté, pas règle générale.

#### Déplacer le comportement vers les enums (p. 276-279)

`stringToWeekdayCode` devient `Day.parse(String)`, avec `trim()`, `equalsIgnoreCase` sur les noms courts et longs. Comme l'enum grossit, il sort dans son propre fichier : le concept de `Day` ne dépend pas de `DayDate` [G13]. `weekdayCodeToString` devient `Day.toString()`.

Même trajectoire pour les mois : `getMonths` (deux méthodes dont une seule sert) est fusionnée et renommée `getMonthNames`, réduite à `dateFormatSymbols.getMonths()`. `isValidMonthCode` disparaît avec l'enum. `monthCodeToQuarter` sent la FEATURE ENVY [G14] et devient `Month.quarter()` : `1 + (index - 1) / 3`. `monthCodeToString` et son jumeau à drapeau deviennent `toString()` et `toShortString()` — Martin rappelle qu'un booléen qui ne choisit que le format de sortie est un mauvais argument [G15]. `stringToMonthCode` devient `Month.parse`, avec un `matches` privé et un fallback numérique.

`isLeapYear` est réécrit pour l'expressivité [G16] : trois booléens nommés (`fourth`, `hundredth`, `fourHundredth`) et une expression `fourth && (!hundredth || fourHundredth)`. `leapYearCount` descend dans `SpreadsheetDate` [G6]. `lastDayOfMonth` s'appuie sur `Month.lastDay()` et `isLeapYear`, la table `LAST_DAY_OF_MONTH` ayant migré dans l'enum [G17].

#### Arithmétique de dates et nommage (p. 279-281)

`addDays` devient une méthode d'instance [G18] et `toSerial` est renommé `toOrdinal` :

```java
public DayDate addDays(int days) {
    return DayDateFactory.makeDate(toOrdinal() + days);
}
```

`addMonths` introduit des variables temporaires explicatives [G19] et renomme `getYYY` en `getYear`. `addYears` devient `plusYears`.

Puis vient le moment de nommage le plus intéressant du chapitre. Martin s'interroge : `date.addDays(5)` laisse croire que l'objet est modifié, alors qu'un nouveau `DayDate` est retourné. Le code trompeur est cité :

```java
DayDate date = DateFactory.makeDate(5, Month.DECEMBER, 1952);
date.addDays(7); // bump date by one week.
```

D'où `plusDays`, `plusMonths` et `plusYears` [N4][G20], parce que `DayDate date = oldDate.plusDays(5);` rend l'immuabilité lisible. Noter la méthode : le nom n'est pas choisi pour décrire l'implémentation, mais pour empêcher une **lecture fausse** au point d'appel.

`getPreviousDayOfWeek`, `getFollowingDayOfWeek` et `getNearestDayOfWeek` sont réécrits avec un offset calculé, des temporaires explicatives [G19], en méthodes d'instance [G18], et sans la duplication d'instance [G5]. `getEndOfCurrentMonth`, qui « envie » sa propre classe en prenant un `DayDate` en argument [G14], devient `getEndOfMonth()`.

#### L'épisode « trop malin » (p. 281)

C'est l'aveu le plus utile du chapitre. `weekInMonthToString` est déplacé dans `WeekInMonth`, renommé `toString`, converti en méthode d'instance — tests verts à chaque étape. Puis Martin supprime la méthode : cinq assertions échouent, il les réécrit avec les noms d'énumérateurs, tout passe. La chaîne est élégante et pédagogique : les enums implémentent déjà `toString`, donc les appelants étaient déjà servis.

Puis la chute : les seuls utilisateurs de la fonction étaient les tests qu'il venait de modifier. Il supprime les tests. Même diagnostic pour `relativeToString`, et il cite l'adage :

> « Fool me once, shame on you. Fool me twice, shame on me! » (p. 281)

Deux lectures possibles, et le texte ne tranche pas : soit c'est une leçon sur les tests qui deviennent du code mort déguisé en contrat, soit c'est une rationalisation d'une suppression de tests. Martin présente l'épisode comme une leçon d'humilité — le refactoring « élégant » peut porter sur du vide.

#### Fin de classe, dépendances logiques, intervalles (p. 282-283)

`toSerial` devient `getOrdinalDay` (troisième nom en trois passages). `toDate` est remontée dans `DayDate` car son implémentation ne dépend de rien de spécifique [G6]. `getDayOfWeek` résiste : elle n'a pas de dépendance *physique* à l'implémentation, mais une dépendance *logique* à l'origine des ordinaux (le jour de la semaine du jour 0) [G22]. Solution : une méthode abstraite `getDayOfWeekForOrdinalZero()` implémentée dans `SpreadsheetDate` pour renvoyer `Day.SATURDAY`, et un calcul générique dans la classe de base — si quelque chose dépend logiquement de l'implémentation, quelque chose doit en dépendre physiquement.

`compare` est remontée, renommée `daysSince` (elle renvoie une différence de jours, pas un ordre), et **dotée de tests qui n'existaient pas**. Six méthodes abstraites remontent. `isInRange` remplace son `switch` [G23] par un polymorphisme porté par `DateInterval`, chaque constante implémentant `isIn(int d, int left, int right)`, et la méthode se réduit à `interval.isIn(...)` après normalisation des bornes par `min`/`max`.

#### Passe finale (p. 283-284)

Dernier balayage : commentaire d'ouverture obsolète raccourci [C2], enums sortis dans leurs fichiers [G12], `dateFormatSymbols` et trois méthodes statiques (`getMonthNames`, `isLeapYear`, `lastDayOfMonth`) déplacés dans un nouveau `DateUtil` [G6], méthodes abstraites remontées en tête [G24], `Month.make` renommé `fromInt` avec un `toInt()` et un champ `index` privé [N1], duplication entre `plusYears` et `plusMonths` extraite en `correctLastDayOfMonth`, magic number `1` remplacé par `Month.JANUARY.toInt()` ou `Day.SUNDAY.toInt()` [G25].

Le résultat le plus contre-intuitif : **la couverture baisse à 84,9 %** (45 statements sur 53), contre 92 % au départ de sa propre suite. Explication de Martin : la classe a tellement rétréci que les quelques lignes non couvertes pèsent davantage, et ces lignes sont triviales. C'est un rappel méthodologique : la couverture est un ratio, pas une mesure absolue de qualité ; elle ne se compare pas avant/après une réduction de surface.

### 16.4 Bilan du chapitre 16

Gains : bugs corrigés, couverture accrue, classe réduite, API cohérente (enums, factory, noms). Coûts et angles morts :

- L'API publique est cassée : `Month` remplace `int`, `addDays` devient `plusDays`, `createInstance` devient `makeDate`, `toSerial` devient `getOrdinalDay`. Martin chiffre une seule fois : une heure pour l'enum `Month` (p. 272). Aucune analyse des utilisateurs externes de JCommon.
- Les décisions de nommage sont personnelles et revendiquées comme telles : `DayDate` est présenté comme le meilleur compromis, `WeekdayRange` comme un pis-aller (choisir un nom y est jugé malaisé), et il concède que le lecteur peut ne pas être d'accord.
- Trois noms successifs pour la même méthode (`toSerial` → `toOrdinal` → `getOrdinalDay`) : le chapitre montre le tâtonnement, pas une trajectoire maîtrisée.
- La suppression de tests (épisode `weekInMonthToString`) est justifiée a posteriori, pas méthodiquement.
- La couverture baisse et Martin l'explique, mais ne fournit pas de métrique de remplacement.
- Le chapitre renvoie à des listings d'annexe absents : on ne juge que sur des fragments.

La conclusion reprend le Boy Scout Rule et ajoute une remarque de modestie : le prochain lecteur saura probablement nettoyer davantage. C'est cohérent avec le chapitre 15 — le refactoring n'a pas de point final, seulement des points d'arrêt.

---

## Ce que les chapitres ne disent pas

**Aucune économie du refactoring.** À part une heure (p. 272) et « a little time » (p. 283), aucune durée, aucun coût, aucun bénéfice chiffré. Les trente étapes de la séparation d'`ArgsException` et les dix étapes de la conversion en itérateur sont annoncées, jamais mesurées.

**Le critère d'arrêt n'est jamais défini.** Chaque chapitre s'arrête parce que Martin décide de s'arrêter : il laisse les dernières transformations au lecteur (p. 250), ne veut pas infliger le reste des changements (p. 263), parie que le prochain lecteur fera mieux. Aucun seuil, aucune définition de « assez propre ».

**Les tests sont invisibles ou résumés.** Le chapitre 14 publie ses tests à la fin, pas au fil des étapes ; le chapitre 15 affirme 100 % de couverture sans montrer de rapport ; le chapitre 16 renvoie à des listings d'annexe. Le lecteur ne peut donc pas vérifier la claim centrale — « les tests restaient verts » —, il doit la croire.

**Le versioning et l'intégration continue sont absents.** On ne voit ni branche, ni commit, ni revue, ni build. Or les trois études reposent sur la possibilité de revenir en arrière à tout instant.

**Les coûts de compatibilité sont sous-estimés.** Le chapitre 16 modifie une API de bibliothèque open source ; le seul coût mentionné est le temps de Martin. La question des utilisateurs, des dépréciations et des versions n'est pas traitée.

**La performance et la concurrence n'existent pas.** Aucun profil, aucune mesure. `ComparisonCompactor` gagne un `StringBuilder` par appel, et `SerialDate` une factory statique mutable (`setInstance`) : ni l'un ni l'autre n'est discuté.

**Le goût tient lieu de preuve.** Les meilleurs arguments du livre sont opérationnels (un nouveau type coûte N points d'insertion ; un enum rend le renommage sûr ; une factory supprime une dépendance inverse), mais beaucoup de décisions sont justifiées par « je n'aime pas » ou « cela me dérange ». Martin l'assume parfois, l'oublie ailleurs.

**Les échecs sont édulcorés.** Le seul vrai échec raconté est l'épisode « trop malin » du chapitre 16, et il est immédiatement converti en leçon. On ne voit aucune refactorisation abandonnée, aucun test supprimé à tort, aucun bug introduit et découvert en production.

**La tension Boy Scout / réécriture n'est pas résolue.** Le Boy Scout Rule suppose un nettoyage local et peu risqué ; le chapitre 16 est une réécriture invasive de plusieurs heures sur une API publique. Martin emploie la même maxime pour les deux, sans distinguer les régimes.

---

## Lecture d'agent

### La méthode, réduite à un protocole

1. **Mesurer avant de toucher.** Couverture, tests existants, zones mortes. Si la couverture est faible, écrire d'abord des tests — y compris des tests commentés qui décrivent le comportement souhaité (ch. 16).
2. **Nommer l'axe de variation.** Chercher ce qu'un nouveau cas d'espèce obligerait à modifier. Trois points d'insertion dispersés = un seam (ch. 14). C'est le meilleur déclencheur d'abstraction du livre, parce qu'il est vérifiable.
3. **Introduire l'abstraction à vide.** Ajouter la classe, l'interface ou l'enum sans changer aucun comportement (Listing 14-11, p. 213). Le premier pas doit être inerte.
4. **Migrer un appelant à la fois.** Un type, une méthode, une `Map`. Après chaque pas, le système doit tourner — pas seulement compiler.
5. **Accepter l'intermédiaire laid.** Ajouter du code pour pouvoir en retirer (l'itérateur passé à `setBooleanArg`), dupliquer temporairement, laisser deux structures coexister. Le chapitre 14 montre un état intermédiaire que Martin juge lui-même « disappointing » (p. 231).
6. **Supprimer seulement après le dernier appelant.** Les trois `Map` meurent une par une, pas en bloc. La suppression est la récompense, pas le point de départ.
7. **Renommer en dernier.** Le chapitre 16 renomme trois fois la même méthode ; le chapitre 15 renomme `compact` quand la structure est stable. Renommer trop tôt fige une compréhension provisoire.
8. **S'arrêter explicitement.** Dire où l'on s'arrête et pourquoi. Un refactoring sans point d'arrêt nommé devient une réécriture.

### Ce qu'un agent doit retenir, et ce qu'il doit craindre

**Retenir.** L'ordre des opérations compte : mesurer, isoler, déplacer, supprimer, renommer. Les trois chapitres suivent cet ordre et échouent chaque fois qu'ils l'inversent — l'épisode `weekInMonthToString` est un renommage réussi suivi d'une suppression de tests, et la leçon est que l'élégance n'est pas une preuve d'utilité.

**Craindre.** Un agent qui refactorise a trois défauts naturels que ces chapitres corrigent explicitement :

- **le big bang** : réécrire la classe entière en une passe, puis constater que les tests ne passent plus et chercher la cause. Martin répond que les changements massifs ruinent un programme (p. 212) et impose des pas dont chacun laisse le système vert.
- **la confiance dans une seule suite** : le bug de cast du chapitre 14 n'est révélé que par FitNesse. Un agent qui ne lance que les tests unitaires reproduira exactement cette cécité.
- **le code mort conservé** : garder l'ancienne et la nouvelle voie « au cas où ». Les chapitres 14 et 16 suppriment agressivement (`AGGREGATE_DAYS_TO_END_OF_MONTH`, `description`, `isValidMonthCode`, `isValidWeekdayCode`, `final`, `serialVersionUID`), et c'est là que le code maigrit.

**Limites de transposition.** Ces études sont du Java d'avant les génériques, sur des modules de quelques centaines de lignes, écrits par un auteur qui connaît son code par cœur et qui dispose d'un IDE à refactorings automatiques et de deux suites de tests. Rien n'est dit sur les bases de code de plusieurs millions de lignes, les équipes distribuées, les dépendances binaires, ni sur le cas où les tests n'existent pas et où le comportement observé est la seule spécification. Le chapitre 16 s'en approche — c'est le plus transposable des trois — mais il commence par écrire une suite, ce qui est précisément le geste que la plupart des projets legacy ne peuvent pas se permettre d'un coup.

**Usage documentaire.** Ce fichier décrit ce que Martin fait et dit aux pages 193-284. Les listings du chapitre 14 sont partiellement illisibles (accolades déplacées) et celui du chapitre 16 est absent (annexe B) : toute reconstruction de code à partir de ce digest serait une invention. Les renvois `[C1]`, `[G23]`, `[N5]`, `[T5]`, `[F4]`, `[J3]` sont les étiquettes de smells et d'heuristiques du livre, rappelées en marge par l'auteur ; elles indiquent le principe invoqué, pas une référence externe.
