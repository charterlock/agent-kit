# Lexique Refactoring

Les termes sont ceux du texte, en anglais ; la traduction proposée est celle du kit. La colonne « page » renvoie au fichier source (voir `00-index.md`). Quand le livre ne définit pas un terme, c'est signalé « non défini ».

## Concepts

| Terme | Sens dans le livre | Page |
|---|---|---|
| **refactoring** (nom) | « a change made to the internal structure of software to make it easier to understand and cheaper to modify without changing its observable behavior » | 46 |
| **refactor** (verbe) | « to restructure software by applying a series of refactorings without changing its observable behavior » | 46 |
| **observable behavior** | Tout ce qu'un utilisateur — utilisateur final ou autre programmeur — peut constater. Le critère de validité d'un refactoring. | 47 |
| **two hats** | Les deux chapeaux : ajouter une fonctionnalité, ou refactorer. Jamais les deux en même temps. | 47 |
| **Rule of Three** | Ne pas abstraire à la première occurrence, dupliquer à la deuxième, refactorer à la troisième. « Three strikes and you refactor. » | 49 |
| **indirection** | Couche d'intermédiaire (délégation, sous-méthode, hiérarchie). « a two-edged sword » : à ajouter quand elle se rentabilise, à retirer quand elle parasite. | 52-54 |
| **parasitic indirection** | Indirection devenue inutile : méthode intermédiaire sans emploi, composant polymorphe utilisé à un seul endroit. | 53-54 |
| **published interface** | Interface utilisée par du code qu'on ne peut ni trouver ni modifier ; « a step beyond a public interface ». | 55 |
| **code ownership** | Politique d'appartenance du code ; trop stricte, elle gêne le refactoring. | 55 |
| **technical debt** | Métaphore de Ward Cunningham : refactoring inachevé = dette, avec intérêts de maintenance. | 56 |
| **design stamina hypothesis** | Idée implicite selon laquelle un bon design permet de tenir la vitesse ; non nommée ainsi dans le livre. | — |
| **semantic distance** | Écart entre le nom d'une méthode et ce que fait son corps : le vrai critère de découpage, pas la longueur. | 64, 90 |
| **duplication** | Le mal principal : « the root of all software evil » (formule citée), à éliminer avant tout. | 48, 63 |
| **time budgeting** | Allocation d'un budget temps/mémoire par composant ; réservé au temps réel dur. | 59 |
| **profiling** | Mesure de l'exécution réelle pour cibler l'optimisation, au lieu de spéculer. | 59-60 |
| **tunable software** | Logiciel bien factorisé, donc facile à optimiser ensuite. | 59 |

## Le rythme et la sûreté

| Terme | Sens | Page |
|---|---|---|
| **test, small change, test** | Le rythme du refactoring. « It is the rhythm that makes for refactoring, not the individual notes. » | 45, 333 |
| **self-testing code** | Code dont chaque classe porte ses propres tests, entièrement automatiques et auto-vérifiants. | 73 |
| **self-checking** | Un test qui affiche « OK » ou la liste des différences, jamais des valeurs à vérifier à la main. | 17 |
| **test suite** | Le filet de sécurité ; précondition explicite du refactoring. | 73 |
| **unit test** | Test localisé, pour la productivité du programmeur ; suppose le reste du système correct. | 79 |
| **functional test** | Test bout en bout, pour le client, développé par une autre équipe. | 79-80 |
| **failure / error** | Échec d'assertion vs exception ; « the debugging process is different ». | 78 |
| **fixture** | Objet échantillon créé par `setUp`, défait par `tearDown`, pour isoler les tests. | 82 |
| **boundary condition** | Condition limite à tester en priorité : premier caractère, dernier, fin de fichier. | 82 |
| **deliberate bug** | Bug introduit volontairement pour vérifier que le test exécute bien la nouvelle branche. | 42, 78 |

## Les smells (ch. 3)

| Smell | Traduction | Ce qu'il signale | Page |
|---|---|---|---|
| **Duplicated Code** | Code dupliqué | Un programme unifiable | 63-64 |
| **Long Method** | Méthode trop longue | Distance sémantique trop grande | 64 |
| **Large Class** | Classe trop grosse | Responsabilités multiples | 65 |
| **Long Parameter List** | Liste de paramètres trop longue | Conception non objet, data clumps | 65-66 |
| **Divergent Change** | Changement divergent | Une classe change pour plusieurs raisons | 66 |
| **Shotgun Surgery** | Chirurgie au fusil | Un changement touche beaucoup de classes | 66 |
| **Feature Envy** | Envie de fonctionnalité | Comportement mal placé | 66-67 |
| **Data Clumps** | Grappes de données | Un objet à naître | 67 |
| **Primitive Obsession** | Obsession du primitif | Type métier non modélisé | 67-68 |
| **Switch Statements** | Instructions `switch` | Polymorphisme manquant | 68 |
| **Parallel Inheritance Hierarchies** | Hiérarchies parallèles | Cas particulier de Shotgun Surgery | 68 |
| **Lazy Class** | Classe paresseuse | Classe qui ne paie pas son coût | 68 |
| **Speculative Generality** | Généralité spéculative | Machinerie pour un besoin hypothétique | 68-69 |
| **Temporary Field** | Champ temporaire | État incohérent, algorithme mal isolé | 69 |
| **Message Chains** | Chaînes de messages | Couplage à la structure de navigation | 69 |
| **Middle Man** | Intermédiaire | Délégation excessive | 69-70 |
| **Inappropriate Intimacy** | Intimité inconvenante | Classes trop couplées | 70 |
| **Alternative Classes with Different Interfaces** | Classes équivalentes à interfaces différentes | Protocoles non alignés | 70 |
| **Incomplete Library Class** | Classe de bibliothèque incomplète | Bibliothèque non modifiable | 70 |
| **Data Class** | Classe de données | Porteur de champs sans comportement | 70-71 |
| **Refused Bequest** | Héritage refusé | Héritage partiellement inutile | 71 |
| **Comments** | Commentaires | Souvent un déodorant sur du code mauvais | 71-72 |

## Les refactorings, par chapitre

Les noms restent en anglais dans le code et les commits ; la traduction sert à la discussion. Les pages sont celles de la fiche.

### Ch. 6 — Composing Methods

| Refactoring | Traduction | Page |
|---|---|---|
| **Extract Method** | Extraire une méthode | 89-95 |
| **Inline Method** | Incorporer une méthode | 95-96 |
| **Inline Temp** | Incorporer une variable temporaire | 96-97 |
| **Replace Temp with Query** | Remplacer un temporaire par une requête | 97-100 |
| **Introduce Explaining Variable** | Introduire une variable explicative | 101-104 |
| **Split Temporary Variable** | Scinder une variable temporaire | 104-107 |
| **Remove Assignments to Parameters** | Supprimer les affectations de paramètres | 107-110 |
| **Replace Method with Method Object** | Remplacer une méthode par un objet-méthode | 110-113 |
| **Substitute Algorithm** | Substituer l'algorithme | 113-114 |

### Ch. 7 — Moving Features Between Objects

| Refactoring | Traduction | Page |
|---|---|---|
| **Move Method** | Déplacer une méthode | 115-119 |
| **Move Field** | Déplacer un champ | 119-122 |
| **Extract Class** | Extraire une classe | 122-125 |
| **Inline Class** | Incorporer une classe | 125-127 |
| **Hide Delegate** | Cacher le délégué | 127-130 |
| **Remove Middle Man** | Supprimer l'intermédiaire | 130-131 |
| **Introduce Foreign Method** | Introduire une méthode étrangère | 131-133 |
| **Introduce Local Extension** | Introduire une extension locale | 133-137 |

### Ch. 8 — Organizing Data

| Refactoring | Traduction | Page |
|---|---|---|
| **Self Encapsulate Field** | Auto-encapsuler un champ | 138-141 |
| **Replace Data Value with Object** | Remplacer une valeur par un objet | 141-144 |
| **Change Value to Reference** | Passer d'une valeur à une référence | 144-148 |
| **Change Reference to Value** | Passer d'une référence à une valeur | 148-150 |
| **Replace Array with Object** | Remplacer un tableau par un objet | 150-153 |
| **Duplicate Observed Data** | Dupliquer des données observées | 153-159 |
| **Change Unidirectional Association to Bidirectional** | Rendre une association bidirectionnelle | 159-162 |
| **Change Bidirectional Association to Unidirectional** | Rendre une association unidirectionnelle | 162-166 |
| **Replace Magic Number with Symbolic Constant** | Remplacer un nombre magique par une constante | 166-167 |
| **Encapsulate Field** | Encapsuler un champ | 167 |
| **Encapsulate Collection** | Encapsuler une collection | 168-175 |
| **Replace Record with Data Class** | Remplacer un enregistrement par une classe de données | 175-176 |
| **Replace Type Code with Class** | Remplacer un code de type par une classe | 176-181 |
| **Replace Type Code with Subclasses** | Remplacer un code de type par des sous-classes | 181-184 |
| **Replace Type Code with State/Strategy** | Remplacer un code de type par un état/stratégie | 184-188 |
| **Replace Subclass with Fields** | Remplacer une sous-classe par des champs | 188-191 |

### Ch. 9 — Simplifying Conditional Expressions

| Refactoring | Traduction | Page |
|---|---|---|
| **Decompose Conditional** | Décomposer une conditionnelle | 192-193 |
| **Consolidate Conditional Expression** | Consolider une expression conditionnelle | 194-196 |
| **Consolidate Duplicate Conditional Fragments** | Consolider les fragments conditionnels dupliqués | 196-197 |
| **Remove Control Flag** | Supprimer le drapeau de contrôle | 197-201 |
| **Replace Nested Conditional with Guard Clauses** | Remplacer les conditions imbriquées par des gardes | 201-205 |
| **Replace Conditional with Polymorphism** | Remplacer une conditionnelle par du polymorphisme | 205-209 |
| **Introduce Null Object** | Introduire un objet nul | 209-216 |
| **Introduce Assertion** | Introduire une assertion | 216-219 |

### Ch. 10 — Making Method Calls Simpler

| Refactoring | Traduction | Page |
|---|---|---|
| **Rename Method** | Renommer une méthode | 221-222 |
| **Add Parameter** | Ajouter un paramètre | 222-223 |
| **Remove Parameter** | Supprimer un paramètre | 223-225 |
| **Separate Query from Modifier** | Séparer la requête du modificateur | 225-228 |
| **Parameterize Method** | Paramétrer une méthode | 228-230 |
| **Replace Parameter with Explicit Methods** | Remplacer un paramètre par des méthodes explicites | 230-232 |
| **Preserve Whole Object** | Préserver l'objet entier | 232-235 |
| **Replace Parameter with Method** | Remplacer un paramètre par une méthode | 235-238 |
| **Introduce Parameter Object** | Introduire un objet-paramètre | 238-242 |
| **Remove Setting Method** | Supprimer le setter | 242-245 |
| **Hide Method** | Cacher une méthode | 245-246 |
| **Replace Constructor with Factory Method** | Remplacer le constructeur par une fabrique | 246-249 |
| **Encapsulate Downcast** | Encapsuler le downcast | 249-251 |
| **Replace Error Code with Exception** | Remplacer un code d'erreur par une exception | 251-255 |
| **Replace Exception with Test** | Remplacer une exception par un test | 255-258 |

### Ch. 11 — Dealing with Generalization

| Refactoring | Traduction | Page |
|---|---|---|
| **Pull Up Field** | Remonter un champ | 259-260 |
| **Pull Up Method** | Remonter une méthode | 260-262 |
| **Pull Up Constructor Body** | Remonter le corps du constructeur | 263-265 |
| **Push Down Method** | Descendre une méthode | 266 |
| **Push Down Field** | Descendre un champ | 266-267 |
| **Extract Subclass** | Extraire une sous-classe | 267-272 |
| **Extract Superclass** | Extraire une superclasse | 272-277 |
| **Extract Interface** | Extraire une interface | 277-279 |
| **Collapse Hierarchy** | Effondrer une hiérarchie | 279-280 |
| **Form Template Method** | Former une méthode patron | 280-287 |
| **Replace Inheritance with Delegation** | Remplacer l'héritage par la délégation | 287-289 |
| **Replace Delegation with Inheritance** | Remplacer la délégation par l'héritage | 289-292 |

### Ch. 12 — Big Refactorings

| Refactoring | Traduction | Page |
|---|---|---|
| **Tease Apart Inheritance** | Démêler une hiérarchie | 294-300 |
| **Convert Procedural Design to Objects** | Convertir un design procédural en objets | 300-302 |
| **Separate Domain from Presentation** | Séparer le domaine de la présentation | 302-306 |
| **Extract Hierarchy** | Extraire une hiérarchie | 306-310 |

## Mécanique et vocabulaire du catalogue

| Terme | Sens | Page |
|---|---|---|
| **mechanics** | La procédure numérotée d'une fiche : « somewhat terse, usually without explanations of why the steps are done that way ». | 85 |
| **motivation** | Pourquoi faire ce refactoring, et quand ne pas le faire. | 85 |
| **semantics preservation** | Conservation du comportement observable ; condition d'un refactoring. | 46, 321 |
| **compile and test** | L'unité de progression : une étape petite, compilée et testée. | 85 |
| **delegation** | Renvoi d'un appel à un objet interne ; alternative à l'héritage. | 287-292 |
| **back pointer** | Pointeur inverse d'une association bidirectionnelle. | 159-162 |
| **link object** | Objet représentant une association ; hors du catalogue, mentionné comme autre technique. | 162 |
| **reference object** | Objet défini par son identité (client, compte). | 145 |
| **value object** | Objet défini par ses données, immuable (date, monnaie). | 145, 149 |
| **aliasing bug** | Bug causé par deux références vers un même objet mutable. | 143, 240 |
| **data clump** | Groupe de données qui voyagent ensemble et devraient former un objet. | 67, 238 |
| **constant method** | Méthode qui retourne une valeur codée en dur [Beck]. | 188, 271 |
| **polymorphic constant method** | Méthode redéfinie dans chaque sous-classe pour retourner une constante différente. | 271 |
| **method object** | Objet créé pour porter une méthode et ses variables locales [Beck]. | 110, 282 |
| **foreign method** | Méthode ajoutée dans la classe cliente, faute de pouvoir modifier la classe serveur. | 131-133 |
| **local extension** | Sous-classe ou wrapper ajoutant des méthodes à une classe non modifiable. | 133-137 |
| **wrapper** | Classe qui enveloppe un objet et lui délègue ses méthodes. | 133-137 |
| **downcast** | Conversion explicite vers un sous-type ; « a necessary evil ». | 249-251 |
| **control flag** | Variable booléenne qui pilote une sortie de boucle ou de méthode. | 197 |
| **guard clause** | Test de cas inhabituel qui sort immédiatement de la méthode. | 201 |
| **null object** | Objet qui répond à l'interface normale en ne faisant rien de particulier. | 209-216 |
| **special case** | Pattern plus large dont le null object est un cas ; `NaN` et l'infini en sont des exemples. | 216 |
| **assertion** | Condition supposée toujours vraie ; son échec est une erreur de programmeur. | 216-219 |
| **template method** | Méthode de superclasse qui appelle des étapes redéfinies dans les sous-classes [Gang of Four]. | 280-287 |

## Conduite et outillage

| Terme | Sens | Page |
|---|---|---|
| **big refactoring** | Chantier de plusieurs semaines ou mois, aux étapes non détaillées. | 293-310 |
| **nibble** | Grignoter : avancer par petites bouchées autour du problème, jamais par chantier bloquant. | 293, 335 |
| **stopping** | « the strongest move in the refactorer's repertoire » : s'arrêter quand la confiance disparaît. | 333 |
| **backtrack** | Revenir à la dernière configuration verte et rejouer les changements un par un. | 334 |
| **duet** | Refactorer à deux ; « When your partner doesn't understand what you are doing, it is a sure sign that you don't either ». | 334-335 |
| **program database** | Base interrogeable de toutes les entités du programme, prérequis d'un outil de refactoring. | 329 |
| **parse tree** | Arbre de syntaxe, nécessaire pour manipuler la structure d'une méthode. | 330 |
| **accuracy** | Exactitude d'un outil : conservation « raisonnable » du comportement, jamais totale. | 330-331 |
| **undo** | Annulation ; « we can explore with impunity ». | 331-332 |
| **overhead activity** | L'objection économique : « I'm paid to write new, revenue-generating features ». | 320 |
| **technology transfer** | Diffusion d'une pratique dans une organisation ; cadre du chapitre 13. | 324-325 |

## Formules à citer

| Formule | Page |
|---|---|
| « Any fool can write code that a computer can understand. Good programmers write code that humans can understand. » | 22 |
| « When you find you have to add a feature to a program, and the program's code is not structured in a convenient way to add the feature, first refactor the program to make it easy to add the feature, then add the feature. » | 17 |
| « Refactoring is something you do all the time in little bursts. You don't decide to refactor, you refactor because you want to do something else. » | 49 |
| « The most important lesson from this example is the rhythm of refactoring: test, small change, test, small change, test, small change. » | 45 |
| « It is the rhythm that makes for refactoring, not the individual notes. » | 333 |
| « Stopping is the strongest move in the refactorer's repertoire. » | 333 |
| « A big refactoring is a recipe for disaster. » | 335 |
| « Total preservation of behavior is impossible to achieve. » | 331 |
| « Refactoring is a means rather than an end. » | 320 |

## Ce que le lexique ne couvre pas

- **Aucun terme de sécurité, de concurrence ou de distribué** n'est défini par le livre ; les mechanics supposent le mono-processus (p. 87), et la concurrence n'apparaît qu'en avertissement (p. 220, 228).
- **Aucune métrique.** Les smells sont des jugements, pas des seuils : « No set of metrics rivals informed human intuition » (p. 63).
- **Aucune définition de « bon design »** indépendante du refactoring : le livre renvoie à l'expérience du lecteur et aux smells.
