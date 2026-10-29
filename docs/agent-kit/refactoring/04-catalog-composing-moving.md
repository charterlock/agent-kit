# Catalogue I — composer des méthodes, déplacer des responsabilités

Source : chapitres 6 et 7 (p. 89-137). Chaque fiche suit l'ordre du livre : situation, motivation, mechanics, limite. Les noms restent en anglais ; les pages sont celles du fichier.

**Rappel de méthode** : les mechanics sont des aide-mémoire, pas des procédures à dérouler sans réfléchir. « if I run into a bug, I back out the step and take the smaller steps » (p. 85).

---

## Chapitre 6 — Composing Methods (p. 89-114)

### Cadrage (p. 89)

« A large part of my refactoring is composing methods to package code properly. Almost all the time the problems come from methods that are too long » (p. 89). « Long methods are troublesome because they often contain lots of information, which gets buried by the complex logic that usually gets dragged in. »

Le refactoring central est `Extract Method` ; `Inline Method` en est « essentially the opposite », utilisé quand des méthodes issues d'extractions multiples « are no longer pulling their weight ».

Chaîne logique du chapitre : les variables locales gênent l'extraction, et les **temps** en sont la principale source. D'où `Replace Temp with Query`, précédé si besoin de `Split Temporary Variable` ; quand les temps sont « too tangled to replace », `Replace Method with Method Object`, « at the cost of introducing a new class for the job ». Les paramètres posent moins de problème « provided you don't assign to them » → `Remove Assignments to Parameters`. Une fois la méthode découpée, `Substitute Algorithm` peut introduire un algorithme plus clair.

---

### Extract Method — p. 89-95

**Situation.** « You have a code fragment that can be grouped together. Turn the fragment into a method whose name explains the purpose of the method » (p. 89).

**Motivation.** « Extract Method is one of the most common refactorings I do » (p. 90). Déclencheurs : une méthode trop longue, ou du code qui a besoin d'un commentaire pour être compris. Trois justifications : les méthodes finement granulées sont plus réutilisables ; les méthodes de haut niveau « read more like a series of comments » ; l'overriding est plus facile.

La règle de longueur est explicitement refusée : « To me length is not the issue. The key is the semantic distance between the method name and the method body. If extracting improves clarity, do it, even if the name is longer than the code you have extracted » (p. 90).

**Mechanics (p. 90-91).**

1. Créer une méthode, la nommer d'après l'intention : « name it by what it does, not by how it does it ».
   - Si le code est très simple (un seul message ou appel), extraire seulement si le nom révèle mieux l'intention : « If you can't come up with a more meaningful name, don't extract the code. »
2. Copier le code extrait dans la méthode cible.
3. Repérer les références aux variables locales à la méthode source (locales et paramètres).
4. Si des temporaires ne servent que dans le code extrait, les déclarer dans la cible.
5. Vérifier si des variables locales sont **modifiées** par le code extrait.
   - Une seule : traiter le code comme une *query* et affecter le résultat.
   - « If this is awkward, or if there is more than one such variable, you can't extract the method as it stands » → `Split Temporary Variable`, puis réessayer ; les temps s'éliminent avec `Replace Temp with Query`.
6. Passer en paramètres les variables locales seulement **lues**.
7. Compiler une fois toutes les variables traitées.
8. Remplacer le code extrait par un appel ; supprimer les déclarations devenues inutiles.
9. Compiler et tester.

**Exemples.** `printOwing()` → `printBanner()` (p. 91-92) ; variables lues passées en paramètre → `printDetails(outstanding)` (p. 92-93) ; réaffectation d'une variable locale → le code extrait retourne la valeur (`double outstanding = getOutstanding()`), avec `result` comme nom de retour (p. 93-95).

Plusieurs valeurs à retourner : « The best option usually is to pick different code to extract » (p. 95) ; sinon retour unique, ou paramètres de sortie si le langage le permet.

**Limite.** Les variables locales « cause me extra work » et « In some cases they even prevent me from doing the refactoring at all » (p. 92). Il faut « a little getting used to » et « small methods really work only when you have good names » (p. 90). Si les temps restent ingérables : `Replace Temp with Query`, puis `Replace Method with Method Object`, qui « doesn't care how many temporaries you have » (p. 95).

---

### Inline Method — p. 95-96

**Situation.** « A method's body is just as clear as its name. Put the method's body into the body of its callers and remove the method » (p. 95).

**Motivation.** Contrepoint à la préférence pour les petites méthodes nommées : quand « the body is as clear as the name », ou après refactoring du corps, « you should then get rid of the method ». « Indirection can be helpful, but needless indirection is irritating » (p. 96).

Deuxième usage : un groupe de méthodes mal factorisées ; on inline tout dans une grosse méthode puis on ré-extrait. Kent Beck le recommande avant `Replace Method with Method Object` : « It's easier to move one method than to move the method and its called methods ». Troisième usage : trop de délégations simples, « I get lost in all the delegation ».

**Mechanics (p. 96).**

1. Vérifier que la méthode n'est pas polymorphe. « Don't inline if subclasses override the method; they cannot override a method that isn't there. »
2. Trouver tous les appels.
3. Remplacer chaque appel par le corps.
4. Compiler et tester.
5. Supprimer la définition.

**Exemple.** `getRating()` appelle `moreThanFiveLateDeliveries()` ; après inlining, `_numberOfLateDeliveries > 5` est écrit dans le ternaire, la méthode disparaît (p. 95-96).

**Limite assumée.** « Written this way, Inline Method is simple. In general it isn't » (p. 96). Le livre renonce aux cas durs : récursion, points de retour multiples, inlining dans un autre objet sans accesseurs. « The reason I don't is that if you encounter these complexities, you shouldn't do this refactoring. » Impasse revendiquée, pas de mechanics.

---

### Inline Temp — p. 96-97

**Situation.** « You have a temp that is assigned to once with a simple expression, and the temp is getting in the way of other refactorings. Replace all references to that temp with the expression » (p. 97).

**Motivation.** « Most of the time Inline Temp is used as part of Replace Temp with Query » (p. 97). Seul usage autonome : un temp affecté du résultat d'un appel de méthode. « Often this temp isn't doing any harm and you can safely leave it there » ; on inline seulement s'il gêne, par exemple `Extract Method`.

**Mechanics.**

1. Déclarer le temp `final` et compiler — « This checks that the temp is really only assigned to once ».
2. Remplacer toutes les références par le membre de droite.
3. Compiler et tester après chaque changement.
4. Supprimer la déclaration et l'affectation.
5. Compiler et tester.

**Exemple.** `double basePrice = anOrder.basePrice(); return (basePrice > 1000);` → `return (anOrder.basePrice() > 1000);` (p. 97).

**Limite.** Unicité de l'affectation (vérifiée par `final`) et absence d'effet de bord de l'expression. Le livre signale que le temp est souvent inoffensif (p. 97).

---

### Replace Temp with Query — p. 97-100

**Situation.** « You are using a temporary variable to hold the result of an expression. Extract the expression into a method. Replace all references to the temp with the expression. The new method can then be used in other methods » (p. 97).

**Motivation.** « The problem with temps is that they are temporary and local » (p. 98) ; comme ils ne sont visibles que dans leur méthode, « temps tend to encourage longer methods, because that's the only way you can reach the temp ». La query rend l'information accessible à toute la classe. « Replace Temp with Query often is a vital step before Extract Method. »

Cas simples : temp affecté une seule fois, expression sans effet de bord. Autres cas : `Split Temporary Variable` ou `Separate Query from Modifier` ; pour un temp collecteur (somme dans une boucle), « you need to copy some logic into the query method ».

**Mechanics — cas simple (p. 98-99).**

1. Chercher un temp affecté une seule fois. Sinon, envisager `Split Temporary Variable`.
2. Déclarer le temp `final`.
3. Compiler — garantit l'affectation unique.
4. Extraire le membre de droite dans une méthode.
   - La marquer d'abord `private`.
   - « Ensure the extracted method is free of side effects, that is, it does not modify any object » ; sinon `Separate Query from Modifier`.
5. Compiler et tester.
6. Remplacer les références au temp par l'appel (le texte écrit tautologiquement « Use Replace Temp with Query on the temp »).

**Temps collecteurs en boucle.** Extraire la boucle entière supprime « several lines of noisy code » (p. 99). Si la boucle agrège plusieurs valeurs, dupliquer la boucle pour chaque temp : « The loop should be very simple, so there is little danger in duplicating the code. »

**Performance.** « let it slide for the moment. Nine times out of ten, it won't matter » ; le code mieux factorisé ouvre souvent de meilleures optimisations, et « it's very easy to put the temp back ».

**Exemple.** `getPrice()` avec `basePrice` et `discountFactor`. Les deux temps déclarés `final`, `basePrice` extrait en `basePrice()` privée, remplacé référence par référence (« sounds like a caller at a line dance », p. 100), puis `discountFactor`. Résultat : `double getPrice() { return basePrice() * discountFactor(); }`. Rétrospectivement : « See how it would have been difficult to extract discountFactor if I had not replaced basePrice with a query. »

**Limite.** Coût d'exécution possible (recalcul à chaque appel), traité par le renvoi à l'optimisation. Les cas à affectations multiples ou effets de bord exigent d'autres refactorings préalables ; les temps collecteurs exigent de dupliquer la boucle (p. 98-99).

---

### Introduce Explaining Variable — p. 101-104

**Situation.** « You have a complicated expression. Put the result of the expression, or parts of the expression, in a temporary variable with a name that explains the purpose » (p. 101).

**Motivation.** Un temp nommé découpe l'expression. « particularly valuable with conditional logic in which it is useful to take each clause of a condition and explain what the condition means with a well-named temp » ; également pour un long algorithme, étape par étape.

Position assumée contre l'usage courant : « Introduce Explaining Variable is a very common refactoring, but I confess I don't use it that much. I almost always prefer to use Extract Method if I can » (p. 101). Raison : « A temp is useful only within the context of one method. A method is useable throughout the object and to other objects. » Il reste le recours quand les variables locales empêchent `Extract Method`.

**Mechanics (p. 102).**

1. Déclarer un temp `final` initialisé avec une partie de l'expression.
2. Remplacer cette partie par le temp ; si elle se répète, une occurrence à la fois.
3. Compiler et tester.
4. Répéter pour les autres parties.

**Exemple.** `price()` = base price − quantity discount + shipping. Introduction successive de `basePrice` (réutilisé dans `shipping`), `quantityDiscount`, `shipping`. Le commentaire `// price is base price - quantity discount + shipping` est supprimé : « now it doesn't say anything the code doesn't say » (p. 103).

**Variante `Extract Method`.** Même calcul traité par `basePrice()`, `quantityDiscount()`, `shipping()`. « I prefer to use Extract Method, because now these methods are available to any other part of the object that needs them » (p. 104) ; visibilité `private` au départ, relâchable.

**Quand l'utiliser.** « The answer is when Extract Method is more effort » (p. 104) : algorithme à nombreuses variables locales.

**Limite.** Portée strictement locale, pas de réutilisation hors de la méthode ; risque de multiplier des temps qui devront ensuite être remplacés par des queries (p. 104).

---

### Split Temporary Variable — p. 104-107

**Situation.** « You have a temporary variable assigned to more than once, but is not a loop variable nor a collecting temporary variable. Make a separate temporary variable for each assignment » (p. 104).

**Motivation.** *Loop variables* et *collecting temporary variables* [Beck] s'affectent naturellement plusieurs fois (p. 105). Les autres temps ne devraient être affectés qu'une fois. « That they are set more than once is a sign that they have more than one responsibility within the method. [...] Using a temp for two different things is very confusing for the reader. »

**Mechanics (p. 105).**

1. Renommer le temp à sa déclaration et à sa première affectation.
   - Si les affectations suivantes ont la forme `i = i + expression`, c'est un collecteur : ne pas le découper. Opérateurs typiques : addition, concaténation, écriture dans un flux, ajout à une collection.
2. Déclarer le nouveau temp `final`.
3. Changer les références jusqu'à la seconde affectation.
4. Déclarer le temp à sa seconde affectation.
5. Compiler et tester.
6. Répéter par étapes.

**Exemple.** `getDistanceTravelled(int time)` : `acc` est affecté deux fois. « It has two responsibilities: one to hold the initial acceleration caused by the first force and another later to hold the acceleration with both forces » (p. 106). Découpage en `primaryAcc` puis `secondaryAcc`, tous deux `final`.

**Limite.** Exclut les variables de boucle et les collecteurs ; impose des étapes compilées et testées. Le texte signale qu'il reste « a lot more refactoring to be done here » (p. 107).

---

### Remove Assignments to Parameters — p. 107-110

**Situation.** « The code assigns to a parameter. Use a temporary variable instead » (p. 107).

**Définition stricte.** « This means that if you pass in an object named foo, in the parameter, assigning to the parameter means to change foo to refer to a different object » (p. 107). Modifier l'objet est acceptable : `foo.modifyInSomeWay(); // that's OK` ; réaffecter ne l'est pas : `foo = anotherObject; // trouble and despair will follow you`.

**Motivation.** Manque de clarté et confusion entre passage par valeur et par référence. Java passe toujours par valeur : « any change to the parameter is not reflected in the calling routine ». « It is much clearer if you use only the parameter to represent what has been passed in, because that is a consistent usage » (p. 108).

**Règle.** « In Java, don't assign to parameters, and if you see code that does, apply Remove Assignments to Parameters. »

**Mechanics (p. 108).**

1. Créer une variable temporaire pour le paramètre.
2. Remplacer les références postérieures à l'affectation par le temp.
3. Faire porter l'affectation au temp.
4. Compiler et tester.
   - Si la sémantique est *call by reference* : vérifier l'usage du paramètre chez l'appelant ; « Try to pass a single value back as the return value » ; sinon transformer le *data clump* en objet ou créer des méthodes séparées.

**Exemple.** `discount(inputVal, quantity, yearToDate)` décrémente `inputVal` selon trois conditions ; remplacement par `int result = inputVal;` puis `result -= ...`, `return result`.

**Pass By Value in Java (p. 109-110).** `triple(int arg)` affiche `arg in triple: 15` puis `x after triple: 5` : la réaffectation est locale. Avec un objet, `nextDateUpdate(Date arg)` (mutation via `setDate`) change `d1`, tandis que `nextDateReplace(Date arg)` (réaffectation) laisse `d2` inchangé. « Essentially the object reference is passed by value. » `final` interdit la réaffectation mais autorise la mutation de l'objet.

**Limite.** Un temp supplémentaire par paramètre affecté ; en *call by reference*, le refactoring ne suffit pas et impose de revoir les appelants et la signature (p. 108).

---

### Replace Method with Method Object — p. 110-113

**Situation.** « You have a long method that uses local variables in such a way that you cannot apply Extract Method. Turn the method into its own object so that all the local variables become fields on that object. You can then decompose the method into other methods on the same object » (p. 110).

**Motivation.** « The difficulty in decomposing a method lies in local variables » (p. 111). `Replace Temp with Query` réduit la gêne, mais parfois « you cannot break down a method that needs breaking » : recours au *method object* [Beck].

**Mechanics (p. 111) — « Stolen shamelessly from Beck ».**

1. Créer une classe, la nommer d'après la méthode.
2. Lui donner un champ `final` pour l'objet hôte et un champ pour chaque temp et paramètre.
3. Lui donner un constructeur prenant l'objet source et chaque paramètre.
4. Lui donner une méthode `compute`.
5. Copier le corps original dans `compute` ; utiliser le champ source pour les appels à l'objet d'origine.
6. Compiler.
7. Remplacer l'ancienne méthode par une méthode qui crée l'objet et appelle `compute`.

Puis : « Because all the local variables are now fields, you can freely decompose the method without having to pass any parameters » (p. 111).

**Exemple.** `Account.gamma(inputVal, quantity, yearToDate)` avec `importantValue1..3`. Création de `Gamma` avec `_account` (`final`) et un champ par paramètre/temp ; `compute()` où `delta()` devient `_account.delta()`. `gamma` délègue : `return new Gamma(this, inputVal, quantity, yearToDate).compute();`. Extraction finale de `importantThing()` (p. 112-113).

**Limite.** Coût explicite : « at the cost of introducing a new class for the job » (p. 89). L'exemple est délibérément non représentatif : « A proper example of this requires a long chapter, so I'm showing this refactoring for a method that doesn't need it » ; la logique est inventée : « Don't ask what the logic of this method is, I made it up as I went along » (p. 112). Impasse : ni récursion, ni paramètres de sortie, ni exposition de la classe.

---

### Substitute Algorithm — p. 113-114

**Situation.** « You want to replace an algorithm with one that is clearer. Replace the body of the method with the new algorithm » (p. 113).

**Motivation.** « If you find a clearer way to do something, you should replace the complicated way with the clearer way » (p. 114). Deux déclencheurs : meilleure compréhension du problème ; apparition d'une bibliothèque fournissant les mêmes fonctionnalités. Troisième usage : quand on veut modifier légèrement l'algorithme, « it is easier to subtitute the algorithm first into something easier for the change you need to make ».

**Condition préalable.** « make sure you have decomposed the method as much as you can. Substituting a large, complex algorithm is very difficult; only by making it simple can you make the substitution tractable. »

**Mechanics (p. 114).**

1. Préparer l'algorithme alternatif ; le rendre compilable.
2. L'exécuter contre les tests. « If the results are the same, you're finished. »
3. Si les résultats diffèrent, conserver l'ancien algorithme comme référence.
   - Exécuter chaque cas avec les deux algorithmes et observer les deux résultats : « That will help you see which test cases are causing trouble, and how. »

**Exemple.** `foundPerson(String[] people)` compare chaque élément à `"Don"`, `"John"`, `"Kent"` par trois `if`. Remplacé par une `List candidates = Arrays.asList(...)` et un `if (candidates.contains(people[i])) return people[i];` (p. 113-114).

**Limite.** Dépendance forte à une suite de tests : sans résultats comparables, le livre ne propose que la comparaison pas à pas des deux algorithmes.

---

### Notes sur le chapitre 6

- Impasse : `Inline Method` ne couvre ni récursion, ni retours multiples, ni accès sans accesseurs ; l'auteur invite à ne pas faire le refactoring dans ces cas (p. 96).
- Impasse : `Extract Method` échoue sur plusieurs variables modifiées ou une affectation non exprimable en query ; sortie par `Split Temporary Variable`, `Replace Temp with Query`, puis `Replace Method with Method Object` (p. 90, 95).
- Coût récurrent : les temps sont locaux, donc non réutilisables ; les method objects ajoutent une classe (p. 89, 101).
- Erreur de texte : `result = each.getAmount()` au lieu de `+=` (p. 94).

---

## Chapitre 7 — Moving Features Between Objects (p. 115-137)

### Cadrage (p. 115)

« One of the most fundamental, if not the fundamental, decision in object design is deciding where to put responsibilities. I've been working with objects for more than a decade, but I still never get it right the first time. » Le refactoring sert à « change my mind in these cases ».

Ordre de préférence : `Move Method` et `Move Field` pour déplacer le comportement ; « If I need to use both, I prefer to use Move Field first and then Move Method ». Classe trop chargée → `Extract Class` ; classe devenue inutile → `Inline Class` ; délégation à cacher → `Hide Delegate` ; interface du propriétaire qui change sans cesse → `Remove Middle Man`. Les deux derniers sont des cas réservés à l'impossibilité de modifier le code source : « If it is only one or two methods, I use Introduce Foreign Method; for more than one or two methods, I use Introduce Local Extension. »

---

### Move Method — p. 115-119

**Situation.** « A method is, or will be, using or used by more features of another class than the class on which it is defined. Create a new method with a similar body in the class it uses most. Either turn the old method into a simple delegation, or remove it altogether » (p. 115).

**Motivation.** « Moving methods is the bread and butter of refactoring » (p. 115). Déclencheurs : classe à trop de comportement, ou classes « collaborating too much and are too highly coupled ». Méthode candidate : celle qui « seems to reference another object more than the object it lives on » ; bon moment : après avoir déplacé des champs.

Décision difficile : « If it is difficult to make the decision, it probably does not matter that much. Then I choose according to instinct; after all, I can always change it again later » (p. 116).

**Mechanics (p. 116-117).**

1. Examiner ce que la méthode utilise sur la classe source ; envisager de le déplacer aussi.
   - Utilisé seulement par elle : le déplacer. Utilisé par d'autres : envisager aussi ; « Sometimes it is easier to move a clutch of methods than to move them one at a time. »
2. Vérifier les déclarations dans les sous-classes et super-classes.
   - S'il y en a, le déplacement peut être impossible « unless the polymorphism can also be expressed on the target ».
3. Déclarer la méthode dans la classe cible (un nom plus sensé est permis).
4. Copier et adapter.
   - Si la méthode utilise son objet source, déterminer comment le référencer depuis la cible ; sinon le passer en paramètre.
   - Si elle contient des gestionnaires d'exceptions, décider quelle classe doit les porter.
5. Compiler la cible.
6. Déterminer comment référencer la cible depuis la source (champ, méthode, sinon champ de liaison, éventuellement temporaire).
7. Transformer la méthode source en délégation.
8. Compiler et tester.
9. Décider de supprimer ou conserver la délégation. « Leaving the source as a delegating method is easier if you have many references. »
10. Si suppression, remplacer les références, tester après chacune.
11. Compiler et tester.

**Exemple.** `Account.overdraftCharge()` calcule selon `_type.isPremium()` et `_daysOverdrawn`. Anticipation de plusieurs types → déplacement vers `AccountType`. `_daysOverdrawn` reste sur `Account` car il varie par compte. Nouvelle méthode `AccountType.overdraftCharge(int daysOverdrawn)`, délégation, puis suppression de la source. Variante si la méthode appelle d'autres méthodes du compte : `overdraftCharge(Account account)` (p. 117-119).

**Quatre options quand la cible a besoin de la source** (p. 118) : (1) déplacer aussi la fonctionnalité ; (2) créer une référence de la cible vers la source ; (3) passer l'objet source en paramètre ; (4) passer la variable en paramètre.

**Limite.** Le polymorphisme peut bloquer (p. 116). Un champ de liaison peut devoir être ajouté, parfois définitivement. Si la méthode a besoin de trop d'éléments de la source : « further refactoring is needed. Typically I need to decompose and move some pieces back » (p. 119).

---

### Move Field — p. 119-122

**Situation.** « A field is, or will be, used by another class more than the class on which it is defined. Create a new field in the target class, and change all its users » (p. 119).

**Motivation.** « Moving state and behavior between classes is the very essence of refactoring. » « A design decision that is reasonable and correct one week can become incorrect in another. That is not a problem; the only problem is not to do something about it » (p. 119). Critère : plus de méthodes d'une autre classe utilisent le champ que la classe elle-même, y compris via getters/setters. Autre motif : `Extract Class`, où « the fields go first and then the methods ».

**Mechanics (p. 119-120).**

1. Si le champ est public, `Encapsulate Field`.
   - Si les méthodes qui y accèdent doivent être déplacées, `Self Encapsulate Field` peut aider.
2. Compiler et tester.
3. Créer le champ dans la cible avec getter et setter.
4. Compiler la cible.
5. Déterminer comment référencer la cible depuis la source.
6. Supprimer le champ de la source.
7. Remplacer les références : lecture → getter, affectation → setter. Chercher aussi dans les sous-classes.
8. Compiler et tester.

**Exemple.** `Account._interestRate` utilisé par `interestForAmount_days`. Création de `AccountType._interestRate`, redirection en `_type.getInterestRate() * amount * days / 365`. Point méthodologique : « I must remove the field to be sure that the redirection is actually happening. This way the compiler helps spot any method I failed to redirect » (p. 121).

**Variante `Self Encapsulation`.** Si beaucoup de méthodes utilisent le champ, passer d'abord par des accesseurs locaux, puis ne rediriger que ceux-ci. « Using self-encapsulation allows me to take a smaller step » (p. 121).

**Limite.** Champ public : encapsulation préalable. Références dans les sous-classes à traquer. Champ de liaison potentiellement permanent (p. 120).

---

### Extract Class — p. 122-125

**Situation.** « You have one class doing work that should be done by two. Create a new class and move the relevant fields and methods from the old class into the new class » (p. 122).

**Motivation.** « In practice, classes grow. You add some operations here, a bit of data there. » Une responsabilité jugée non rentable en classe séparée grandit : « Soon your class is as crisp as a microwaved duck. » Signes : un sous-ensemble de données et de méthodes qui vont ensemble ; données qui changent ensemble. Test : « ask yourself what would happen if you removed a piece of data or a method. What other fields and methods would become nonsense? »

**Mechanics (p. 122-123).**

1. Décider comment scinder les responsabilités.
2. Créer la nouvelle classe. Si les responsabilités restantes ne correspondent plus au nom de l'ancienne, la renommer.
3. Établir un lien de l'ancienne vers la nouvelle. Lien bidirectionnel possible, mais « don't make the back link until you find you need it ».
4. `Move Field` pour chaque champ.
5. Compiler et tester après chaque déplacement.
6. `Move Method`, en commençant par les méthodes de bas niveau (« called rather than calling »).
7. Compiler et tester après chaque déplacement.
8. Réduire les interfaces des deux classes ; si lien bidirectionnel, voir s'il peut devenir unidirectionnel.
9. Décider d'exposer ou non la nouvelle classe ; si oui, choisir entre *reference object* et *immutable value object*.

**Exemple.** `Person` porte `_name`, `_officeAreaCode`, `_officeNumber` et `getTelephoneNumber()`. Création de `TelephoneNumber`, `Move Field` de `_areaCode` puis `_number`, `Move Method` de `getTelephoneNumber()`. `Person` délègue et expose `getOfficeTelephone()` (p. 123-125).

**Limite.** Dangers d'aliasing si la classe est exposée : « If I expose the telephone number and a client changes the area code in that object, how do I feel about it? » (p. 125), y compris via « the client of a client of a client ». Options : accepter les modifications (→ *reference object*) ; rendre immuable ; fournir une interface immuable ; cloner avant transmission, ce qui « can lead to confusion because people think they can change the value ». Concurrence : verrouiller les deux classes ensemble « get into the area of transactions and other kinds of shared locks », « this is complex territory and requires heavier machinery than it is typically worth » ; « writing transaction managers is more than most programmers should attempt ».

---

### Inline Class — p. 125-127

**Situation.** « A class isn't doing very much. Move all its features into another class and delete it » (p. 125).

**Motivation.** « Inline Class is the reverse of Extract Class. » Utilisé quand une classe « is no longer pulling its weight », souvent après que d'autres refactorings lui ont retiré ses responsabilités. On la fond dans la classe qui l'utilise le plus (une « runt class »).

**Mechanics (p. 126).**

1. Déclarer le protocole public de la source sur la classe absorbante ; déléguer.
   - Si une interface séparée a du sens, `Extract Interface` avant l'inlining.
2. Changer toutes les références vers la classe absorbante.
   - Rendre la source `private`, changer son nom pour que le compilateur attrape les références orphelines.
3. Compiler et tester.
4. `Move Method` et `Move Field` jusqu'à ce qu'il ne reste rien.
5. « Hold a short, simple funeral service. »

**Exemple.** `TelephoneNumber` réinlinée dans `Person`. `Person` déclare `getAreaCode`, `setAreaCode`, `getNumber`, `setNumber` déléguant à `_officeTelephone`. `martin.getOfficeTelephone().setAreaCode("781")` devient `martin.setAreaCode("781")` (p. 127). Puis déplacement jusqu'à disparition.

**Limite.** Perte d'une frontière de classe et de l'interface séparée possible (d'où `Extract Interface` préalable). Le texte ne détaille pas le sort des clients hors paquet au-delà de la visibilité `private` et du renommage.

---

### Hide Delegate — p. 127-130

**Situation.** « A client is calling a delegate class of an object. Create methods on the server to hide the delegate » (p. 127).

**Motivation.** « One of the keys, if not the key, to objects is encapsulation. Encapsulation means that objects need to know less about other parts of the system. Then when things change, fewer objects need to be told about the change—which makes the change easier to make » (p. 128). Si un client appelle une méthode d'un champ du serveur, il dépend du délégué ; une méthode de délégation supprime cette dépendance.

**Mechanics (p. 128-129).**

1. Pour chaque méthode du délégué, créer une méthode de délégation sur le serveur.
2. Ajuster le client pour appeler le serveur.
   - Si le client n'est pas dans le même paquet, envisager la visibilité paquet.
3. Compiler et tester après chaque méthode.
4. Si plus aucun client n'a besoin du délégué, supprimer l'accesseur.
5. Compiler et tester.

**Exemple.** `Person` détient `Department`, qui détient `_manager`. Un client fait `manager = john.getDepartment().getManager();`, ce qui « reveals to the client how the department class works and that the department is responsible to tracking the manager » (p. 129). Ajout de `Person.getManager()`, puis `manager = john.getManager();`. Une fois tous les clients migrés, `getDepartment()` peut être supprimé.

**Limite.** Chaque nouvelle fonctionnalité du délégué exige une méthode de délégation supplémentaire (p. 130) — c'est le prix explicité par `Remove Middle Man`. Figure 7.1 absente du fichier.

---

### Remove Middle Man — p. 130-131

**Situation.** « A class is doing too much simple delegation. Get the client to call the delegate directly » (p. 130).

**Motivation.** Contrepartie de `Hide Delegate` : « every time the client wants to use a new feature of the delegate, you have to add a simple delegating method to the server. » Après accumulation, « The server class is just a middle man. »

Justesse du dosage : « It's hard to figure out what the right amount of hiding is. Fortunately, with Hide Delegate and Remove Middle Man it does not matter so much. You can adjust your system as time goes on. » « A good encapsulation six months ago may be awkward now. Refactoring means you never have to say you're sorry—you just fix it. »

**Mechanics (p. 130).**

1. Créer un accesseur pour le délégué.
2. Pour chaque usage client d'une méthode du délégué : supprimer la méthode du serveur et remplacer l'appel.
3. Compiler et tester après chaque méthode.

**Exemple.** `Person` masque `Department` via `getManager()`. Ajout de `getDepartment()`, transformation de `manager = john.getManager();` en `manager = john.getDepartment().getManager();`, suppression de `getManager()`. « A compile shows whether I missed anything » (p. 131).

Exceptions admises : conserver certaines délégations « for convenience », ou cacher le délégué à certains clients seulement.

**Limite.** Exposition du délégué et couplage accru (p. 130). Aucun remède automatique au dosage : l'ajustement se fait dans le temps.

---

### Introduce Foreign Method — p. 131-133

**Situation.** « A server class you are using needs an additional method, but you can't modify the class. Create a method in the client class with an instance of the server class as its first argument » (p. 131).

**Motivation.** « You are using this really nice class that gives you all these great services. Then there is one service it doesn't give you but should » (p. 132). Si le code source est accessible, on ajoute la méthode ; sinon on code autour. Usage unique : surcoût négligeable. Usage répété : « Because repetition is the root of all software evil, this repetitive code should be factored into a single method. » Nommer la méthode comme une *foreign method* signale qu'elle devrait appartenir à la classe d'origine.

Seuil de bascule : « If you find yourself creating many foreign methods on a server class, or you find many of your classes need the same foreign method, you should use Introduce Local Extension instead. »

**Avertissement.** « Don't forget that foreign methods are a work-around. If you can, try to get the methods moved to their proper homes. If code ownership is the issue, send the foreign method to the owner of the server class and ask the owner to implement the method for you. »

**Mechanics (p. 132).**

1. Créer la méthode dans la classe cliente.
   - Elle ne doit accéder à aucune fonctionnalité du client ; si elle a besoin d'une valeur, la passer en paramètre.
2. Mettre une instance de la classe serveur en premier paramètre.
3. Commenter : `// foreign method; should be in server`.

**Exemple.** Calcul de report de période : `new Date(previousEnd.getYear(), previousEnd.getMonth(), previousEnd.getDate() + 1)` extrait en `private static Date nextDay(Date arg)`, avec le commentaire `// foreign method, should be on date` (p. 133).

**Limite.** Work-around explicite ; la méthode ne peut pas accéder à l'état du client ; inadapté au-delà d'une ou deux méthodes.

---

### Introduce Local Extension — p. 133-137

**Situation.** « A server class you are using needs several additional methods, but you can't modify the class. Create a new class that contains these extra methods. Make this extension class a subclass or a wrapper of the original » (p. 133).

**Motivation.** « Authors of classes sadly are not omniscient, and they fail to provide useful methods for you » (p. 133). Une ou deux méthodes → `Introduce Foreign Method` ; au-delà, « they get out of hand » : regrouper dans une *local extension*, sous-classe ou wrapper.

Principe préservé : « methods and data should be packaged into well-formed units » ; disperser le code dans d'autres classes « you end up complicating the other classes, and making it harder to reuse these methods ».

**Choix sous-classe vs wrapper.** « I usually prefer the subclass because it is less work » (p. 133). Obstacle de la sous-classe : « it needs to apply at object-creation time ». Si l'extension est appliquée plus tard, la sous-classe impose un nouvel objet : « If other objects refer to the old one, I have two objects with the original's data. » Original immuable → copie sûre ; original mutable → wrapper obligatoire, « That way changes made through the local extension affect the original object and vice versa » (p. 134).

**Mechanics (p. 134).**

1. Créer une classe d'extension, sous-classe ou wrapper.
2. Ajouter des constructeurs de conversion.
   - Sous-classe : appeler le constructeur adéquat du parent. Wrapper : affecter le champ délégué.
3. Ajouter les nouvelles fonctionnalités.
4. Remplacer l'original par l'extension là où c'est nécessaire.
5. Déplacer vers l'extension les foreign methods déjà définies.

**Exemple — sous-classe.** `class MfDateSub extends Date`, constructeurs par délégation, constructeur de conversion `MfDateSub(Date arg) { super(arg.getTime()); }`, puis `Move Method` de `nextDay` (p. 134-135).

**Exemple — wrapper.** `class MfDateWrap { private Date _original; }`, constructeurs délégués, constructeur de conversion, puis « Then there is the tedious task of delegating all the methods of the original class » (p. 135), et `Move Method` de `nextDay`.

**Limites.**
- Wrapper : délégation de toutes les méthodes de l'original, « tedious task ».
- Méthodes prenant un original en argument : `aWrapper.after(aDate)` et `aWrapper.after(anotherWrapper)` « can be made to work », mais `aDate.after(aWrapper)` « will not work » : le wrapper ne peut pas être totalement transparent (p. 136).
- `equals` : surcharger `public boolean equals(Date arg)` « causes problems » car « other parts of the java system assume that equals is symmetric ». Conséquence assumée : exposer le wrapping via `equalsDate(Date arg)` et `equalsDate(MfDateWrap arg)` (p. 136-137).
- Sous-classe : « The same problem is not an issue with subclassing, if I don't override the operation. If I do override, I become completely confused with the method lookup. » Pratique : « I usually don't do override methods with extensions; I usually just add methods » (p. 137).

---

### Notes sur le chapitre 7

- Deux paires en tension, sans règle définitive : `Hide Delegate` / `Remove Middle Man` (« It's hard to figure out what the right amount of hiding is », p. 130) et `Extract Class` / `Inline Class` (p. 125).
- Impasse : `Move Method` ne traite pas le polymorphisme non exprimable sur la cible (p. 116) ; `Introduce Local Extension` ne peut pas rendre un wrapper transparent pour les méthodes prenant l'original en argument, ni pour `equals` (p. 136).
- Aucune fiche du chapitre ne manque de section *Mechanics*, mais `Hide Delegate` et `Remove Middle Man` n'ont pas d'exemple complet compilable (p. 129-131).
