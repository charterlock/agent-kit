# Catalogue III — simplifier les appels, traiter la généralisation

Source : chapitres 10 et 11 (p. 220-292). Les noms restent en anglais ; les pages sont celles du fichier.

---

## Chapitre 10 — Making Method Calls Simpler (p. 220-258)

### Cadrage (p. 220)

« Objects are all about interfaces. » Concevoir des interfaces faciles à comprendre et à utiliser est « a key skill in developing good object-oriented software » (p. 220).

Le levier le plus simple est le nom : « Often the simplest and most important thing you can do is to change the name of a method. » Le livre ne consacre pas de fiche séparée au renommage des variables et des classes, ce sont « fairly simple text replacements » (p. 220).

Les listes de paramètres longues sont désignées comme un smell de développeurs venus d'autres environnements : « Objects allow you to keep parameter lists short » (p. 220). Quatre refactorings les raccourcissent (`Preserve Whole Object`, `Introduce Parameter Object`, `Replace Parameter with Method`, `Replace Parameter with Explicit Methods`) ; `Parameterize Method` fait l'inverse.

**Avertissement de Doug Lea, cité p. 220** : ces refactorings sont risqués en programmation concurrente, où les longues listes servent souvent à passer des valeurs immuables. « Usually you can replace long parameter lists with immutable objects, but otherwise you need to be cautious about this group of refactorings. »

Trois autres chantiers du chapitre :

- séparer nettement les méthodes qui changent l'état (*modifiers*) de celles qui l'interrogent (*queries*) — « I don't know how many times I've got myself into trouble » (p. 220) — d'où `Separate Query from Modifier` ;
- « Good interfaces show only what they have to and no more » : cacher les données, mais aussi les méthodes (`Hide Method`, `Remove Setting Method`) ; rendre temporairement visible pendant un refactoring est normal ;
- les constructeurs sont « a particularly awkward feature of Java and C++ » (p. 220) car ils forcent à connaître la classe à instancier → `Replace Constructor with Factory Method` ; le downcast est « another bane of the Java programmer's life » → `Encapsulate Downcast` ; enfin les codes d'erreur → `Replace Error Code with Exception`, mais « sometimes exceptions aren't the right answer » (p. 220) → `Replace Exception with Test`.

---

### 1. Rename Method — p. 221-222

**Situation.** « The name of a method does not reveal its purpose. » Changer le nom.

**Motivation.** Les petites méthodes factorisées obligent à retrouver ce que fait chacune ; le remède est le nom : « Methods should be named in a way that communicates their intention. » Recette : écrire le commentaire qu'on mettrait, puis en faire le nom. Les bons noms ne viennent pas du premier coup ; la tentation de garder un mauvais nom est attribuée à « the evil demon Obfuscatis » : « If you see a badly named method, it is imperative that you change it. » « Remember your code is for a human first and a computer second. » Le raisonnement vaut pour toute la signature : réordonner les paramètres s'il le faut (p. 222).

**Mechanics.**
1. Vérifier si la signature est implémentée par une superclasse ou une sous-classe ; si oui, répéter pour chaque implémentation.
2. Déclarer la nouvelle méthode au nouveau nom, y copier le corps, l'adapter.
3. Compiler.
4. Faire appeler la nouvelle par le corps de l'ancienne — « If you only have a few references, you can reasonably skip this step. »
5. Compiler et tester.
6. Basculer toutes les références, tester après chaque changement.
7. Supprimer l'ancienne méthode ; si elle est dans l'interface, la garder et la marquer `deprecated`.
8. Compiler et tester.

**Exemple.** `getTelephoneNumber()` renommé `getOfficeTelephoneNumber()` : l'ancienne délègue d'abord au nouveau nom, les appelants basculent un par un, puis l'ancienne disparaît. « The procedure is the same if I need to add or remove a parameter. » (p. 222)

**Limite.** La méthode de transition est une dette temporaire. Si l'API est publiée, le renommage n'est jamais total. Le renommage global en un pas est un pari sur la suite de tests : « If my tests throw a wobbly », le livre recule et refait « the slow way » (p. 222). Aucune aide prévue pour les appels dynamiques ou réflexifs.

---

### 2. Add Parameter — p. 222-223

**Situation.** « A method needs more information from its caller. »

**Motivation.** Refactoring courant, mais l'essentiel du texte est **contre** : « Actually most of what I have to say is motivation against doing this refactoring » (p. 222). Les alternatives sont préférées car elles n'allongent pas les listes : « Long parameter lists smell bad because they are hard to remember and often involve data clumps » (p. 223).

Quatre questions avant d'ajouter : peut-on demander l'information à un paramètre existant, ou lui ajouter une méthode ? le comportement devrait-il être sur l'objet qui détient l'information ? faut-il `Introduce Parameter Object` ? « I'm not saying that you should never add parameters; I do it frequently, but you need to be aware of the alternatives » (p. 223).

**Mechanics.** Identiques à `Rename Method`. « If you need to add more than one parameter, it is easier to add them at the same time. » Pendant la transition, l'ancienne méthode appelle la nouvelle avec une valeur factice : « usually you use null for object parameter and a clearly odd value for built-in types » — pour les nombres, éviter zéro afin de repérer le cas (p. 223).

**Exemple.** Aucun : la procédure est celle de `Rename Method` avec un paramètre de plus.

**Limite.** Allongement des listes, mémorisation difficile, data clumps. Les valeurs factices rendent le code temporairement faux si un test ne couvre pas le chemin. En concurrence, préférer des objets immuables (avertissement Doug Lea, p. 220).

---

### 3. Remove Parameter — p. 223-225

**Situation.** « A parameter is no longer used by the method body. »

**Motivation.** Les développeurs ajoutent volontiers des paramètres mais rechignent à en retirer : « After all, a spurious parameter doesn't cause any problems, and you might need it again later. » Réponse : « This is the demon Obfuscatis speaking; purge him from your soul! » Un paramètre signifie une information nécessaire : « A parameter indicates information that is needed; different values make a difference » (p. 224). Le laisser impose aux appelants de choisir une valeur arbitraire.

**Cas à surveiller.** Méthode polymorphe dont une autre implémentation utilise le paramètre : « In this case you shouldn't remove the parameter. » Option : une méthode séparée sans le paramètre, mais seulement si les appelants savent qu'ils manipulent une sous-classe donnée ; sinon « the callers should be left in blissful ignorance » (p. 224).

**Mechanics.** Miroir de `Rename Method` : vérifier d'abord si la classe ou la superclasse utilise le paramètre — « If it does, don't do this refactoring » — puis nouvelle méthode sans le paramètre, délégation temporaire, bascule des appelants, suppression. Retirer plusieurs paramètres à la fois est plus simple. Note d'auteur : « Because I'm pretty comfortable with adding and removing parameters, I often do a batch in one go » (p. 225).

**Exemple.** Aucun exemple dédié.

**Limite.** Blocage net sur les hiérarchies polymorphes ; inspection de toute la hiérarchie nécessaire. Le traitement par lot n'est sûr que si les tests couvrent les appelants.

---

### 4. Separate Query from Modifier — p. 225-228

**Situation.** « You have a method that returns a value but also changes the state of an object. » Créer une query et un modifier.

**Motivation.** Une fonction qui rend une valeur sans effet de bord observable est « a very valuable thing » : on peut l'appeler autant de fois qu'on veut, la déplacer. D'où la règle : « any method that returns a value should not have observable side effects » (p. 225). Certains en font une règle absolue [Meyer] ; Fowler ne l'est pas « 100 percent pure » mais la suit le plus souvent.

**Nuance décisive.** « observable side effects ». Mettre en cache le résultat d'une query modifie l'état interne sans être observable : « Any sequence of queries will always return the same results for each query » (p. 225).

**Mechanics.**
1. Créer une query qui retourne la même valeur que la méthode d'origine — regarder ce qui est retourné, et si c'est un temp, où il est affecté.
2. Faire retourner à la méthode d'origine le résultat de la query (chaque `return` devient `return newQuery()`).
3. Compiler et tester.
4. Pour chaque appel : appeler le modifier, puis la query ; compiler et tester après chaque site.
5. Donner à la méthode d'origine un type de retour `void` et supprimer les `return`.

**Exemple.** `foundMiscreant(people)` alerte et retourne `"Don"`/`"John"`/`""`. Après séparation, `checkSecurity` fait `foundMiscreant(people); String found = foundPerson(people);` et le modifier se simplifie par `Substitute Algorithm` en `if (! foundPerson(people).equals("")) sendAlert();` (p. 228).

**Concurrence (p. 228).** L'idiome test-and-set atomique reste nécessaire. Solution retenue après discussion avec Doug Lea : **garder une troisième méthode** synchronisée qui appelle la query et le modifier séparés ; si ces derniers ne sont pas synchronisés, restreindre leur visibilité à package ou `private`. « That way you have a safe, synchronized operation decomposed into two easier-to-understand methods. »

**Limite.** Duplication temporaire du calcul. Double appel côté client : deux parcours, donc coût et risque d'incohérence si l'état change entre les deux. En concurrence, la séparation seule casse l'idiome test-and-set.

---

### 5. Parameterize Method — p. 228-230

**Situation.** « Several methods do similar things but with different values contained in the method body. »

**Motivation.** Une méthode paramétrée « removes duplicate code and increases flexibility » : les autres variations s'obtiennent en ajoutant des paramètres (p. 228).

**Mechanics.** Créer la méthode paramétrée → compiler → remplacer une ancienne méthode par un appel → compiler et tester → répéter, en testant après chacune. Si seule une partie est paramétrable : `Extract Method` d'abord, puis paramétrer cette méthode (p. 229).

**Exemple.** `tenPercentRaise()` / `fivePercentRaise()` deviennent `raise(double factor)`. Cas moins évident, la facturation par tranches :

```java
double result = usageInRange(0, 100) * 0.03;
result += usageInRange(100, 200) * 0.05;
result += usageInRange(200, Integer.MAX_VALUE) * 0.07;
```

« The trick is to spot code that is repetitive on the basis of a few values that can be passed in as parameters » (p. 230).

**Limite.** Le choix du paramètre est un choix de conception : mal paramétré, il rend l'interface plus obscure qu'un ensemble de méthodes nommées — d'où le refactoring inverse. Sur un fragment seulement, impose une étape `Extract Method`. Aucune discussion des cas polymorphes.

---

### 6. Replace Parameter with Explicit Methods — p. 230-232

**Situation.** « You have a method that runs different code depending on the values of an enumerated parameter. »

**Motivation.** « The reverse of Parameterize Method » (p. 230). Avantages : suppression du conditionnel, contrôle à la compilation, interface plus claire — avec un paramètre, l'utilisateur doit deviner une valeur valide, « often poorly documented ». La clarté suffit parfois sans contrôle de type : « Switch.beOn() is a lot clearer than Switch.setState(true), even when all you are doing is setting an internal boolean field. »

**S'abstenir.** « You shouldn't use Replace Parameter with Explicit Methods when the parameter values are likely to change a lot » (p. 231). Si l'on ne fait qu'affecter un champ, un setter suffit ; s'il faut un comportement conditionnel, voir `Replace Conditional with Polymorphism`.

**Mechanics.** Créer une méthode par valeur → appeler la bonne méthode dans chaque branche du conditionnel → compiler et tester après chaque branche → migrer les appelants → compiler et tester → supprimer la méthode conditionnelle.

**Exemple.** La fabrique `create(int type)` avec un `switch` devient `createEngineer()`, `createSalesman()`, `createManager()`, le `switch` étant vidé branche par branche. Ici `Replace Conditional with Polymorphism` est impossible : « Because this is a factory method, I can't use Replace Conditional with Polymorphism, because I haven't created the object yet » (p. 231).

**Limite.** Ajouter une valeur oblige à ajouter une méthode et à toucher tous les sites : c'est la perte de souplesse assumée. Ne convient pas aux valeurs volatiles. Sur une fabrique, fige la liste des sous-classes.

---

### 7. Preserve Whole Object — p. 232-235

**Situation.** « You are getting several values from an object and passing these values as parameters in a method call. » Envoyer l'objet entier.

**Motivation.** Si l'appelé a besoin demain d'une valeur de plus, il faut retrouver tous les appels ; passer l'objet évite cela : « The called object then can ask for whatever it wants from the whole object » (p. 233). Bénéfices secondaires : lisibilité, listes plus courtes, moins de duplication.

**Coût assumé, critère décisif.** « Passing in the required object causes a dependency between the required object and the called object. If this is going to mess up your dependency structure, don't use Preserve Whole Object » (p. 233). L'argument « un seul champ, donc passer la valeur » est refusé : « One value and one object amount to the same thing when you pass them in » ; « The driving force is the dependency issue. »

**Signal.** Si l'appelé utilise beaucoup de valeurs de l'objet, la méthode devrait peut-être être sur cet objet → envisager `Move Method`. Si l'objet n'existe pas → `Introduce Parameter Object`. Si l'appelant passe ses propres valeurs, passer `this` est possible si les getters existent et la dépendance acceptable (p. 233).

**Mechanics.** Ajouter le paramètre objet → compiler et tester → déterminer quels paramètres peuvent être obtenus de l'objet → pour chacun : remplacer ses références par un appel sur l'objet, supprimer le paramètre, compiler et tester → supprimer chez l'appelant le code de calcul devenu inutile, « Unless, of course, the code is using these parameters somewhere else » (p. 234).

**Exemple.** `Room.withinPlan` extrait `low`/`high` de `daysTempRange()` pour les passer à `HeatingPlan.withinRange(int, int)` ; devient `plan.withinRange(daysTempRange())` avec `withinRange(TempRange roomRange)`. Le livre pousse ensuite le comportement dans l'objet : `_range.includes(roomRange)`, puis `TempRange.includes(TempRange arg)` — « Using whole objects this way soon leads you to realize that you can usefully move behavior into the whole object » (p. 235).

**Limite.** Le couplage nouveau est le seul vrai critère. L'exemple imprimé est incohérent : après l'annonce de la suppression, les temporaires `low`/`high` subsistent (artefact d'édition, p. 235).

---

### 8. Replace Parameter with Method — p. 235-238

**Situation.** « An object invokes a method, then passes the result as a parameter for a method. The receiver can also invoke this method. »

**Motivation.** « If a method can get a value that is passed in as parameter by another means, it should » (p. 236) : les listes longues sont difficiles à comprendre.

**Conditions.** L'objet s'appelle lui-même, et le calcul du paramètre ne référence aucun paramètre de la méthode appelante — sinon extraire le calcul en méthode. Vaut aussi pour un appel à un autre objet qui a une référence vers l'appelant. **Impossible** si le calcul dépend d'un paramètre de l'appelant, « because that parameter may change with each call », ou si le receveur n'a pas de référence vers l'émetteur et qu'on ne veut pas la donner.

**Paramètre « pour plus tard ».** Le retirer quand même : « Deal with the parameterization when you need it; you may find out that you don't have the right parameter anyway. » Exception : si le changement d'interface coûte très cher (build long, code embarqué). « Stable interfaces are good, but freezing a poor interface is a problem » (p. 236).

**Mechanics.** Extraire si nécessaire le calcul en méthode → remplacer les références au paramètre par des appels, compiler et tester après chaque remplacement → appliquer `Remove Parameter`.

**Exemple.** `getPrice()` calcule `basePrice` et `discountLevel` puis appelle `discountedPrice(basePrice, discountLevel)`. Extraction de `getDiscountLevel()` et `getBasePrice()`, substitution, `Remove Parameter`, puis `Inline Method` : `discountedPrice()` disparaît, `getPrice()` branche directement sur `getDiscountLevel()` (p. 236-238).

**Limite.** Recrée un couplage : le receveur doit atteindre l'émetteur ou le porteur de la donnée. Interdit si le calcul dépend d'un paramètre variable. Peut multiplier les appels répétés au calcul. La formule imprimée (`discountLevel == 2 → basePrice * 0.1`) n'est pas justifiée : à ne pas recopier comme règle métier.

---

### 9. Introduce Parameter Object — p. 238-242

**Situation.** « You have a group of parameters that naturally go together. »

**Motivation.** Un groupe de paramètres qui voyagent ensemble est un **data clump**. L'objet réduit la taille des listes, homogénéise les accesseurs et permet d'y déplacer du comportement : « By moving this behavior into the new object, you can remove a lot of duplicated code » (p. 238). Signal fréquent : les paires début/fin décrivant un intervalle (l'auteur renvoie au patron *range* [Fowler, AP], p. 240).

**Mechanics.**
1. Créer la classe du groupe — « Make the class immutable. »
2. Compiler.
3. `Add Parameter` pour le data clump, avec `null` chez tous les appelants ; s'il y a beaucoup d'appelants, garder l'ancienne signature qui appelle la nouvelle et migrer un par un.
4. Retirer chaque paramètre du groupe de la signature, en adaptant appelants et corps.
5. Compiler et tester après chaque retrait.
6. Chercher le comportement déplaçable dans le nouvel objet (`Move Method`, ou `Extract Method` puis `Move Method`).

**Exemple.** `Account.getFlowBetween(Date start, Date end)` devient `getFlowBetween(DateRange range)` avec une classe `DateRange` immuable (`_start`, `_end` `final`). Puis le test d'appartenance migre : `range.includes(each.getDate())` et `DateRange.includes(Date arg)` (p. 242).

**Limite.** Une classe de plus. L'immuabilité est insistée : « This is a wise move to avoid aliasing bugs » ; elle mime le passage par valeur de Java, « so this is the right assumption for this refactoring » (p. 240). L'étape `null` rend la signature temporairement mensongère. Sans déplacement de comportement, on n'a qu'un conteneur de données. Rien sur `equals`, la sérialisation ou les performances.

---

### 10. Remove Setting Method — p. 242-245

**Situation.** « A field should be set at creation time and never altered. » Supprimer le setter.

**Motivation.** « Providing a setting method indicates that a field may be changed » (p. 242). Si le champ ne doit pas changer : pas de setter et champ `final` — « That way your intention is clear and you often remove the very possibility that the field will change. » Vise l'usage aveugle de l'accès indirect aux variables [Beck], y compris les setters appelés depuis le constructeur : « I guess there is an argument for consistency but not compared with the confusion that the setting method will cause later on. »

**Mechanics.**
1. Compiler et tester.
2. Vérifier que le setter n'est appelé que dans le constructeur, ou dans une méthode appelée par lui.
3. Faire accéder le constructeur directement aux variables. Impossible si une sous-classe affecte des champs privés de la superclasse : fournir alors une méthode protégée (idéalement un constructeur) — « Whatever you do, don't give the superclass method a name that will confuse it with a setting method » (p. 243).
4. Compiler et tester.
5. Supprimer le setter, rendre le champ `final`.
6. Compiler.

**Exemple.** `Account` avec `private String _id; Account(String id) { setId(id); }` devient `private final String _id; Account(String id) { _id = id; }`. Variantes : calcul sur l'argument (`_id = "ZZ" + arg`), constructeur `super(id)`, collection remplacée par `add`/`remove` (renvoi à `Encapsulate Collection`).

**Limite.** Suppose un champ réellement immuable après construction ; un seul usage légitime ailleurs fait échouer la procédure. Le contournement par méthode protégée garde une porte d'écriture. Impose de reprendre les sous-classes — cas reconnu comme « awkward » (p. 244).

---

### 11. Hide Method — p. 245-246

**Situation.** « A method is not used by any other class. » La rendre privée.

**Motivation.** Rendre plus visible est facile à repérer ; « It is somewhat more difficult to tell when a method is too visible » (p. 245). Idéalement un outil le vérifie ; sinon, contrôle régulier. Cas fréquent : cacher getters et setters à mesure que la classe gagne du comportement, surtout en partant d'un simple porteur de données — « If you make a getting or setting method private and you are using direct variable access, you can remove the method. »

**Mechanics.**
1. Chercher régulièrement les occasions : outil de type lint, contrôles manuels, vérification à chaque suppression d'appel externe ; regarder particulièrement les setters.
2. Rendre chaque méthode aussi privée que possible.
3. Compiler par groupe de changements : « The compiler checks this naturally, so you don't need to compile with each change. If one goes wrong, it is easy to spot » (p. 246).

**Exemple.** Aucun.

**Limite.** Procédure volontairement minimale, sans test dédié : elle repose sur le compilateur et la revue. Risque non traité : appelants hors du code compilé (réflexion, tests, clients externes). La visibilité « package » n'est pas discutée.

---

### 12. Replace Constructor with Factory Method — p. 246-249

**Situation.** « You want to do more than simple construction when you create an object. »

**Motivation.** Motivation principale : le remplacement d'un type code par des sous-classes. « However, constructors can only return an instance of the object that is asked for » (p. 246) — d'où la fabrique [Gang of Four]. Utile aussi quand le constructeur est trop limité : indispensable pour `Change Value to Reference` ; permet de signaler un comportement de création différent au-delà du nombre et du type des paramètres.

**Mechanics.** Créer une méthode de fabrique qui appelle le constructeur → remplacer tous les appels au constructeur → compiler et tester après chaque remplacement → déclarer le constructeur privé → compiler.

**Exemple.** `Employee(int type)` avec constantes devient `static Employee create(int type)` + constructeur privé ; après `Replace Type Code with Subclasses`, la fabrique cache les sous-classes derrière un `switch`.

**Variante `String` / `Class.forName` (p. 247-248).** Avantages : plus de `switch` à mettre à jour. Inconvénients : « The approach, however, lacks compile time checking: a spelling mistake leads to a runtime error » ; « Another reason to be wary of Class.forName is that it exposes subclass names to clients. » Arbitrage : « It's a trade-off between flexibility and type safety. »

**Variante méthodes explicites (p. 249).** `Person.createMale()`, `Person.createFemale()` : « This leaves the superclass knowing about the subclasses. » Éviter ce couplage exigerait un schéma plus complexe (*product trader* [Bäumer and Riehle]) — « Most of the time, however, that complexity isn't needed. »

**Limite.** Un `switch` central à maintenir à chaque nouvelle sous-classe (« I tend toward forgetfulness », p. 247). `Class.forName` : perte du contrôle à la compilation, noms exposés, erreurs à l'exécution. Méthodes explicites : la superclasse connaît ses sous-classes. Ne pas appliquer `Inline Method` sur la fabrique, précisément pour ne pas réexposer les noms (p. 248).

---

### 13. Encapsulate Downcast — p. 249-251

**Situation.** « A method returns an object that needs to be downcasted by its callers. » Déplacer le downcast dans la méthode.

**Motivation.** « Downcasting is one of the most annoying things you have to do with strongly typed OO languages » (p. 249) : on dit au compilateur ce qu'il devrait déduire. Prévalent en Java sans templates, à chaque extraction d'objet d'une collection. « Downcasting may be a necessary evil, but you should do it as little as possible » ; si le type réel est plus spécialisé que la signature, « you should always provide them with the most specific type you can » (p. 250).

Cas typique : méthodes retournant un itérateur ou une collection. « Look instead to see what people are using the iterator for and provide the method for that. »

**Mechanics.** Repérer les résultats downcastés (souvent collections et itérateurs) → déplacer le downcast dans la méthode ; pour les collections, `Encapsulate Collection`.

**Exemple.** `Object lastReading() { return readings.lastElement(); }` devient `Reading lastReading() { return (Reading) readings.lastElement(); }` ; l'appelant ne caste plus.

**Limite.** Deux étapes, sans procédure de repli. « Altering a method to return a subclass alters the signature of the method but does not break existing code because the compiler knows it can substitute a subclass for the superclass » (p. 251) — « Of course you should ensure that the subclass does not do anything that breaks the contract of the superclass. » Suppose que le type réel est toujours le sous-type annoncé ; sinon le cast échoue à l'exécution (non discuté).

---

### 14. Replace Error Code with Exception — p. 251-255

**Situation.** « A method returns a special code to indicate an error. »

**Motivation.** Arrêter le programme avec un code d'erreur est « the software equivalent of committing suicide because you miss a flight » (p. 251) ; cela se défend si le crash coûte peu et que l'utilisateur est tolérant. Le problème réel : « the part of a program that spots an error isn't always the part that can figure out what to do about it. » Les exceptions « clearly separate normal processing from error processing », donc rendent le programme plus compréhensible.

**Mechanics.**
1. Décider *checked* ou *unchecked* : « If the caller is responsible for testing the condition before calling, make the exception unchecked » (p. 251) ; si checked, créer ou réutiliser une exception.
2. Trouver et adapter tous les appelants : si unchecked, ajouter le test avant l'appel ; si checked, appeler dans un `try`.
3. Changer la signature.

**Variante graduelle** si trop d'appelants : nouvelle méthode qui lève l'exception → l'ancienne délègue → compiler et tester → basculer les appelants un par un → supprimer l'ancienne.

**Exemple.** `withdraw` retournant `-1` ou `0`. En *unchecked*, l'appelant teste `canWithdraw` avant ; la méthode lève `IllegalArgumentException("Amount too large")`, puis devient une assertion : `Assert.isTrue("amount too large", amount > _balance)`. En *checked* : `BalanceException extends Exception`, appelants en `try/catch`, signature `throws BalanceException`. Le livre reconnaît la difficulté : « The awkward thing about this procedure is that I have to change all the callers and the called routine in one go. Otherwise the compiler spanks us » (p. 254) — d'où la méthode intermédiaire `newWithdraw`, puis `Rename Method`.

**Limite.** *Checked*/*unchecked* est un choix de **responsabilité** : « If testing the balance is the caller's responsibility, it is a programming error to call withdraw with an amount greater than the balance » (p. 252). En checked, tous les appelants changent d'un coup. En unchecked, la vérification se déplace chez l'appelant : un oubli devient une exception à l'exécution.

---

### 15. Replace Exception with Test — p. 255-258

**Situation.** « You are throwing a checked exception on a condition the caller could have checked first. »

**Motivation.** Les exceptions sont un progrès, « Like so many pleasures, exceptions can be used to excess » (p. 255). « Exceptions should be used for exceptional behavior—behavior that is an unexpected error. They should not act as a substitute for conditional tests. »

**Mechanics.**
1. Placer un test en amont et copier le code du `catch` dans la branche `if`.
2. Ajouter une assertion dans le `catch` pour savoir s'il est exécuté.
3. Compiler et tester.
4. Supprimer le `catch` et le `try` s'il n'y a pas d'autre `catch`.
5. Compiler et tester.

**Exemple.** `getResource()` attrape `EmptyStackException` pour créer une ressource. « In this case running out of resources is not an unexpected occurrence, so I should not use an exception » (p. 256). Ajout du test `if (_available.isEmpty())`, `Assert.shouldNeverReachHere(...)` dans le `catch`, suppression du `try`, nettoyage par `Consolidate Duplicate Conditional Fragments` (p. 258).

**Limite.** Suppose le test en amont fiable et équivalent ; l'assertion sert à détecter le contraire. Inapplicable si la condition n'est pas prévisible par l'appelant. La suppression de l'assertion temporaire n'est pas décrite. Le coût du test répété avant chaque appel n'est pas discuté.

---

## Chapitre 11 — Dealing with Generalization (p. 259-292)

### Cadrage (p. 259)

Les refactorings de généralisation déplacent surtout des méthodes dans une hiérarchie : `Pull Up Field`/`Pull Up Method` montent, `Push Down Method`/`Push Down Field` descendent. « Constructors are a little bit more awkward to pull up » → `Pull Up Constructor Body` ; « Rather than pushing down a constructor, it is often useful to use Replace Constructor with Factory Method. »

`Form Template Method` sépare, dans un squelette commun, ce qui varie de ce qui est identique. `Extract Subclass`, `Extract Superclass` et `Extract Interface` créent ; `Collapse Hierarchy` supprime. Enfin : « Sometimes you find that inheritance is not the best way of handling a situation and that you need delegation instead » → `Replace Inheritance with Delegation`, et l'inverse existe.

---

### 16. Pull Up Field — p. 259-260

**Situation.** « Two subclasses have the same field. »

**Motivation.** Des sous-classes développées indépendamment ou fusionnées par refactoring dupliquent des traits, notamment des champs ; les noms peuvent différer. « The only way to determine what is going on is to look at the fields and see how they are used by other methods » (p. 259). Usage similaire → généraliser. Double gain : suppression de la déclaration dupliquée et possibilité de remonter le comportement qui l'utilise.

**Mechanics.** Inspecter tous les usages des champs candidats pour vérifier qu'ils sont utilisés de la même façon → renommer si nécessaire avec le nom voulu dans la superclasse → compiler et tester → créer le champ dans la superclasse (le rendre `protected` si les sous-classes doivent y accéder) → supprimer les champs des sous-classes → compiler et tester → envisager `Self Encapsulate Field`.

**Exemple.** Aucun.

**Limite.** « used in the same way » est un jugement, pas un test automatique ; un usage divergent produit un champ commun trompeur. Le passage en `protected` élargit la visibilité : présenté comme une conséquence, pas comme un coût. Champs de types différents non traités.

---

### 17. Pull Up Method — p. 260-262

**Situation.** « You have methods with identical results on subclasses. »

**Motivation.** « Eliminating duplicate behavior is important » : deux méthodes dupliquées « are nothing more than a breeding ground for bugs in the future », car une modification peut n'être faite que d'un côté. « Usually it is difficult to find the duplicates » (p. 260).

Cas le plus simple : corps identiques. Sinon, chercher les différences : « often they show up behavior that I forgot to test for. » Sur le fait de refactorer et de laisser les tests parler : « You could just do the refactoring and see if the tests croak, but that puts a lot of reliance on your tests. »

**Difficulté principale.** Le corps peut référencer des traits présents seulement dans la sous-classe. Si c'est une méthode, la généraliser ou créer une méthode abstraite dans la superclasse ; il peut falloir changer une signature ou créer une méthode de délégation.

**Mechanics.** Inspecter les méthodes (si elles semblent identiques sans l'être, `Substitute Algorithm` sur l'une pour les rendre identiques) → aligner les signatures → créer la méthode dans la superclasse, y copier un corps, ajuster, compiler (déclarer abstraite toute méthode appelée et absente de la superclasse ; `Pull Up Field` ou `Self Encapsulate Field` + getter abstrait pour un champ) → supprimer la méthode d'une sous-classe → compiler et tester → continuer jusqu'à ce qu'il ne reste que celle de la superclasse → examiner les appelants pour voir si un type requis peut devenir la superclasse.

**Exemple.** `createBill(Date)` identique chez deux sous-clients, mais `chargeFor` diffère : déclarer `abstract double chargeFor(Date start, Date end)` dans `Customer`, puis remonter `createBill`, en supprimant d'une sous-classe, compilant et testant, puis de l'autre (p. 262).

**Limite.** Dépend de l'identité réelle des corps ; `Substitute Algorithm` peut changer subtilement le comportement. La superclasse devient plus abstraite, donc plus difficile à instancier. Le livre s'appuie fortement sur les tests. L'état final n'est pas imprimé : la page 262 s'arrête après la suppression.

---

### 18. Pull Up Constructor Body — p. 263-265

**Situation.** « You have constructors on subclasses with mostly identical bodies. »

**Motivation.** « Constructors are tricky things » (p. 263) : ce ne sont pas des méthodes normales, les possibilités sont plus restreintes. Le réflexe — extraire le comportement commun puis le remonter — se heurte à ceci : « You can't use Pull Up Method here, because you can't inherit constructors (don't you just hate that?). » Si le refactoring devient complexe : envisager `Replace Constructor with Factory Method`.

**Mechanics.** Définir un constructeur de superclasse → y déplacer le code commun du début de la sous-classe (cela peut être tout le code ; essayer de placer le commun au début) → appeler `super(...)` en première instruction → compiler et tester ; s'il reste du code commun plus tard, `Extract Method` puis `Pull Up Method`.

**Exemple.** `Manager(String name, String id, int grade)` affectant `_name`, `_id`, `_grade` devient `super(name, id); _grade = grade;` avec un constructeur `protected Employee(String name, String id)`. Variante : `if (isPriviliged()) assignCar();` ne peut pas migrer car `grade` doit être affecté avant — extraction d'`initialize()` puis remontée (p. 265).

**Limite.** Contrainte d'ordre : `super(...)` doit être la première instruction ; tout code commun tardif exige une méthode `initialize` séparée. Le constructeur de superclasse doit souvent être `protected`. Les constructeurs ne se polymorphent pas.

---

### 19. Push Down Method — p. 266

**Situation.** « Behavior on a superclass is relevant only for some of its subclasses. »

**Motivation.** Inverse de `Pull Up Method` ; utilisé quand le comportement n'a de sens que dans une sous-classe, souvent après `Extract Subclass`. Le texte imprime « Pull Down Method is the opposite of Pull Up Method » (p. 266) : c'est le nom **Push Down Method** qui sert de titre — incohérence de dénomination du livre.

**Mechanics.** Déclarer la méthode dans toutes les sous-classes et y copier le corps (passer des champs en `protected` si besoin, ou passer par un accesseur `protected` de la superclasse) → supprimer la méthode de la superclasse (changer les appelants : variables, types de paramètres ; si l'accès via une variable de superclasse garde un sens et que la superclasse est abstraite, la déclarer abstraite) → compiler et tester → supprimer la méthode des sous-classes qui n'en ont pas besoin → compiler et tester.

**Exemple.** Aucun.

**Limite.** Duplication temporaire dans toutes les sous-classes avant les suppressions. Peut forcer l'élargissement de types chez les appelants ou l'introduction d'une méthode abstraite. Élargissement en `protected` si l'on prépare un `Push Down Field`.

---

### 20. Push Down Field — p. 266-267

**Situation.** « A field is used only by some subclasses. »

**Motivation.** « Push Down Field is the opposite of Pull Up Field » (p. 267). À utiliser quand la superclasse n'a pas besoin du champ, seulement une sous-classe.

**Mechanics.** Déclarer le champ dans toutes les sous-classes → supprimer de la superclasse → compiler et tester → supprimer des sous-classes qui n'en ont pas besoin → compiler et tester.

**Exemple.** Aucun.

**Limite.** Duplication initiale. Le cas où plusieurs sous-classes partagent le champ alors que la superclasse ne l'utilise pas n'est pas traité (pas de sous-superclasse intermédiaire évoquée). Visibilité du champ poussé non discutée.

---

### 21. Extract Subclass — p. 267-272

**Situation.** « A class has features that are used only in some instances. »

**Motivation.** Déclencheur : un comportement utilisé seulement par certaines instances ; parfois signalé par un type code (→ `Replace Type Code with Subclasses` ou `State/Strategy`), mais pas nécessairement.

**Alternative principale : `Extract Class`.** « This is a choice between delegation and inheritance » (p. 268). Limites assumées de l'héritage : « You can't change the class-based behavior of an object once the object is created » ; avec `Extract Class`, on change le comportement en branchant d'autres composants. Et : « You can also use only subclasses to represent one set of variations. If you want the class to vary in several different ways, you have to use delegation for all but one of them. »

**Mechanics.**
1. Définir une sous-classe de la classe source.
2. Fournir des constructeurs (recopier les arguments et appeler `super` ; pour cacher la sous-classe, `Replace Constructor with Factory Method`).
3. Remplacer les appels aux constructeurs qui ont besoin de la sous-classe ; `Rename Method` si les arguments changent ; déclarer la superclasse abstraite si elle ne peut plus être instanciée.
4. Déplacer les traits un par un avec `Push Down Method` et `Push Down Field` — contrairement à `Extract Class`, commencer par les méthodes et finir par les données.
5. Éliminer tout champ qui encode une information désormais portée par la hiérarchie (booléen, type code) : `Self Encapsulate Field` + getter polymorphe à valeur constante, puis `Replace Conditional with Polymorphism` chez les utilisateurs.
6. Compiler et tester après chaque push down.

**Exemple.** `JobItem` avec `_isLabor` et `_employee` ; `getUnitPrice()` branche sur `_isLabor`. Création de `LaborItem`, bascule des `new JobItem(...)`, nettoyage des constructeurs, push down de `getEmployee`, passage de `_employee` en `protected`, puis méthode polymorphe à valeur constante — `isLabor()` retournant `false` dans `JobItem`, `true` dans `LaborItem` — et deux implémentations de `getUnitPrice`. « A polymorphic constant method is one whereby each implementation returns a (different) fixed value » (p. 271). Un second `Extract Subclass` crée `PartsItem` et rend `JobItem` abstraite (p. 272).

**Limite.** Comportement figé à la création ; une seule dimension de variation par héritage. Duplication temporaire et élargissement en `protected` pendant la migration. « That I can't use it because a method uses the data is a signal for more work on the methods » (p. 272). Les constructeurs deviennent bancals au milieu du refactoring : « the constructor is messy; some arguments are needed by the labor item, and some are not » (p. 270).

---

### 22. Extract Superclass — p. 272-277

**Situation.** « You have two classes with similar features. »

**Motivation.** « Duplicate code is one of the principal bad things in systems » (p. 272). L'héritage est le mécanisme intégré, mais les points communs n'apparaissent souvent qu'après coup. Alternative : `Extract Class` ; « The choice is essentially between inheritance and delegation. » Critère : « Inheritance is the simpler choice if the two classes share interface as well as behavior. » Réversible : « If you make the wrong choice, you can always use Replace Inheritance with Delegation later » (p. 273).

**Mechanics.**
1. Créer une superclasse abstraite vide ; en faire la superclasse des deux classes.
2. Remonter un par un avec `Pull Up Field`, `Pull Up Method`, `Pull Up Constructor Body` — commencer par les champs. Signatures différentes, même intention : `Rename Method` puis `Pull Up Method`. Même signature, corps différents : déclarer la signature abstraite. Corps différents, même effet : tenter `Substitute Algorithm` pour copier un corps dans l'autre, puis remonter.
3. Compiler et tester après chaque remontée.
4. Examiner les méthodes restées : parties communes → `Extract Method` puis `Pull Up Method` ; flux global similaire → `Form Template Method`.
5. Examiner chaque client : s'il n'utilise que l'interface commune, changer le type requis en la superclasse.

**Exemple.** `Employee` et `Department` → `abstract class Party {}` ; remontée de `_name`, `getName()`, puis constructeur `protected Party(String name)`. `Department.getTotalAnnualCost` renommé `getAnnualCost` puis déclaré abstrait dans `Party` car les corps diffèrent (p. 276). Le client peut alors boucler sur des `Party`.

**Limite.** Une seule superclasse possible : les variations multiples ne sont pas couvertes. La remontée d'un constructeur modifie toutes les sous-classes. Traiter `Department`/`Employee` comme un composite [Gang of Four] « would be new functionality, so it is not strictly a refactoring » (p. 276) : la frontière refactoring/fonctionnalité est explicite. Des corps différents obligent à une méthode abstraite : contrat partagé, pas comportement partagé.

---

### 23. Extract Interface — p. 277-279

**Situation.** « Several clients use the same subset of a class's interface, or two classes have part of their interfaces in common. »

**Motivation.** Trois usages d'une classe : tout son domaine de responsabilités ; un sous-ensemble par un groupe de clients ; la capacité à travailler avec toute classe sachant répondre à certaines requêtes. Pour les deux derniers, faire du sous-ensemble une chose en soi clarifie la répartition des responsabilités. Là où certains langages ont l'héritage multiple, Java a l'héritage simple plus les interfaces, celles-ci ayant eu « a big influence » sur la conception Java (p. 277).

**Comparaison avec `Extract Superclass`.** « Extract Interface can only bring out common interfaces, not common code. Using Extract Interface can lead to smelly duplicate code » (p. 278). Remède : `Extract Class` + délégation ; si le comportement commun est substantiel, `Extract Superclass` est plus simple, mais une seule superclasse.

**Bons cas.** Rôles distincts d'une classe (une interface par rôle) ; description de l'interface sortante d'une classe (les opérations qu'elle fait sur son serveur), pour permettre d'autres serveurs.

**Mechanics.** Créer une interface vide → y déclarer les opérations communes → déclarer la ou les classes comme l'implémentant → ajuster les déclarations de types chez les clients.

**Exemple.** `charge(Employee emp, int days)` utilisant `getRate()` et `hasSpecialSkill()` devient `charge(Billable emp, int days)` avec `interface Billable { int getRate(); boolean hasSpecialSkill(); }`. « At the moment the gain is a modest gain in documentability » (p. 279) ; le gain réel vient quand d'autres classes deviennent facturables en implémentant l'interface.

**Limite.** N'apporte aucun code commun : duplication possible, voire « smelly ». Gain de documentation faible pour un seul client. Ne remplace pas une superclasse quand le comportement est substantiel. Ajoute un type à maintenir ; collisions de noms et interfaces trop larges non traitées.

---

### 24. Collapse Hierarchy — p. 279-280

**Situation.** « A superclass and subclass are not very different. »

**Motivation.** Une hiérarchie travaillée longtemps devient « too tangled for its own good » (p. 279) : après des push up/down, une sous-classe peut n'ajouter aucune valeur.

**Mechanics.** Choisir la classe à supprimer → `Pull Up Field`/`Method` ou `Push Down Method`/`Field` pour déplacer comportement et données vers la classe conservée → compiler et tester à chaque déplacement → ajuster les références à la classe supprimée (déclarations, types de paramètres, constructeurs) → supprimer la classe vide → compiler et tester.

**Exemple.** Aucun.

**Limite.** Le choix de la classe à supprimer conditionne les changements chez les clients. Les constructeurs doivent être repris. Sous-classes multiples et méthodes virtuelles devenues inutiles non traités.

---

### 25. Form Template Method — p. 280-287

**Situation.** « You have two methods in subclasses that perform similar steps in the same order, yet the steps are different. » Mettre les étapes sous une même signature pour rendre les méthodes identiques, puis les remonter.

**Motivation.** « Inheritance is a powerful tool for eliminating duplicate behavior » (p. 280), mais que faire quand deux méthodes ne sont pas exactement identiques ? Supprimer le plus de duplication possible en gardant les différences essentielles. On déplace la séquence dans la superclasse et on laisse le polymorphisme varier les étapes : « This kind of method is called a template method [Gang of Four] » (p. 281).

**Mechanics.**
1. Décomposer les méthodes pour que toutes les méthodes extraites soient soit identiques, soit complètement différentes.
2. `Pull Up Method` sur les méthodes identiques.
3. Pour les méthodes différentes, `Rename Method` afin que les signatures d'une même étape coïncident.
4. Compiler et tester après chaque changement de signature.
5. `Pull Up Method` sur l'une des méthodes d'origine ; déclarer les étapes différentes abstraites dans la superclasse.
6. Compiler et tester.
7. Supprimer les autres méthodes, compiler et tester après chaque suppression.

**Exemple.** Reprise du chapitre 1 : `statement()` et `htmlStatement()` chez `Customer`. Faute de hiérarchie, on crée une hiérarchie de stratégies par *method object* [Beck] — `Statement`, `TextStatement`, `HtmlStatement` — et `Move Method` place les deux méthodes dans les sous-classes sous le nom commun `value(Customer)` ; `Customer.statement()` devient `new TextStatement().value(this)`. Puis extraction des étapes variables avec signatures identiques : `headerString(Customer)`, `eachRentalString(Rental)`, `footerString(Customer)`. Les deux `value` deviennent identiques et remontent avec trois méthodes abstraites. « After this refactoring, it is easy to add new kinds of statements. All you have to do is create a subclass of statement that overrides the three abstract methods » (p. 287).

**Limite.** Exige une hiérarchie préalable : ici une hiérarchie de stratégies créée pour l'occasion, donc un détour par un method object. Multiplication des petites méthodes abstraites : le lecteur saute de la superclasse aux sous-classes. Suppose que l'ordre des étapes est réellement stable ; toute divergence de séquence casse le patron. Ajustements annexes : ajout de `getRentals`, élargissement de la visibilité de `getTotalCharge` et `getTotalFrequentRenterPoints` (p. 284). Les pages 281-286 contiennent des artefacts d'extraction (ligne `+ "\n";` isolée, chaînes coupées) : le code imprimé n'est pas garanti compilable.

---

### 26. Replace Inheritance with Delegation — p. 287-289

**Situation.** « A subclass uses only part of a superclasses interface or does not want to inherit data. » Créer un champ pour la superclasse, déléguer, supprimer l'héritage.

**Motivation.** L'héritage n'est pas toujours voulu : des opérations de la superclasse ne sont pas vraies de la sous-classe, l'interface ne reflète plus ce que fait la classe, on hérite de données inappropriées ou de méthodes protégées sans sens. On peut vivre avec la convention « it's using only part of the superclass function », mais « that results in code that says one thing when your intention is something else » (p. 288). La délégation rend explicite l'usage partiel : « You control which aspects of the interface to take and which to ignore. » Coût annoncé : « The cost is extra delegating methods that are boring to write but are too simple to go wrong. »

**Mechanics.**
1. Créer dans la sous-classe un champ référençant une instance de la superclasse ; l'initialiser à `this`.
2. Faire utiliser le champ délégué par chaque méthode définie dans la sous-classe ; compiler et tester après chacune. Impossible de remplacer les méthodes qui appellent `super` sur une méthode définie dans la sous-classe : récursion infinie. « These methods can be replaced only after you have broken the inheritance » (p. 288).
3. Supprimer la déclaration de sous-classe et remplacer `_vector = this` par `new`.
4. Ajouter une méthode de délégation pour chaque méthode de superclasse utilisée par un client.
5. Compiler et tester.

**Exemple.** `class MyStack extends Vector` avec `push`/`pop`. Les clients n'utilisent que `push`, `pop`, `size`, `isEmpty`. On crée `private Vector _vector = this;`, on réécrit `push` et `pop` sur `_vector`, puis on casse le lien (`new Vector()`), et on ajoute `size()` et `isEmpty()` délégués. « If I forgot to add a delegating method, the compilation will tell me » (p. 289). Commentaire du livre : « One of the classic examples of inappropriate inheritance is making a stack a subclass of vector. Java 1.1 does this in its utilities (naughty boys!) » (p. 288).

**Limite.** Méthodes de délégation nombreuses et fastidieuses ; interface plus verbeuse. Piège de récursion infinie pendant la transition, levé seulement après la rupture. Perte du polymorphisme de type : un `MyStack` n'est plus un `Vector`. L'exemple imprimé montre encore `class MyStack extends Vector` à l'étape où la déclaration doit être supprimée : ligne à lire comme retirée (artefact p. 289).

---

### 27. Replace Delegation with Inheritance — p. 289-292

**Situation.** « You're using delegation and are often writing many simple delegations for the entire interface. » Faire du délégant une sous-classe du délégué.

**Motivation.** Inverse du précédent ; si l'on utilise **toutes** les méthodes du délégué et que les délégations simples fatiguent, le retour à l'héritage est facile.

**Conditions d'abstention.** « If you aren't using all the methods of the class to which you are delegating, you shouldn't use Replace Delegation with Inheritance, because a subclass should always follow the interface of the superclass » (p. 290). Alternatives si les délégations pèsent : `Remove Middle Man`, `Extract Superclass` pour isoler l'interface commune puis hériter, `Extract Interface` de la même façon.

**Second piège : délégué partagé et mutable.** « In this case you can't replace the delegate with inheritance because you'll no longer share the data. Data sharing is a responsibility that cannot be transferred back to inheritance » (p. 290). Si l'objet est immuable, le partage n'est pas un problème : « you can just copy and nobody can tell. »

**Mechanics.** Faire du délégant une sous-classe du délégué → compiler (collisions possibles de noms, types de retour, exceptions, visibilités ; `Rename Method` pour les résoudre) → faire pointer le champ délégué sur l'objet lui-même → supprimer les méthodes de délégation simples → compiler et tester → remplacer les autres délégations par des appels à l'objet lui-même → supprimer le champ.

**Exemple.** `Employee` délègue `getName`/`setName` à `Person` et `toString` utilise `_person.getLastName()`. On déclare `class Employee extends Person`, on compile pour détecter les collisions, on supprime `getName`/`setName` — « If I leave any in, I will get a stack overflow error caused by infinite recursion » (p. 291) — puis `toString` appelle `getLastName()` directement et `_person` disparaît.

**Limite.** Interdit si l'usage du délégué est partiel : l'interface héritée exposerait des opérations fausses. Interdit si le délégué est partagé et mutable : l'héritage casse le partage des données. Collisions de signatures à renommer, donc changement d'API. Récursion infinie si les délégations ne sont pas supprimées. Coquille d'auto-référence p. 290 : « This is the flip side of Replace Delegation with Inheritance » — lire `Replace Inheritance with Delegation`.

---

## Notes sur les chapitres 10 et 11

- **Avertissement transverse** : les refactorings de listes de paramètres sont risqués en concurrence (Doug Lea, p. 220) ; `Separate Query from Modifier` n'est pas sûr seul en multi-thread et exige une troisième méthode synchronisée (p. 228).
- **Impasses explicites** : `Replace Parameter with Method` échoue si le calcul dépend d'un paramètre de l'appelant (p. 236) ; `Replace Type Code with Class` ne remplace pas un `switch` (p. 177) ; `Extract Interface` ne remonte aucun code (p. 278) ; `Replace Delegation with Inheritance` est interdit si l'usage est partiel ou le délégué partagé et mutable (p. 290).
- **Contraintes de langage assumées** : `Introduce Parameter Object` suppose l'immuabilité pour mimer le passage par valeur (p. 240) ; `Replace Constructor with Factory Method` par `Class.forName` échange la sécurité de typage contre la flexibilité (p. 248) ; `Pull Up Constructor Body` subit l'ordre obligatoire de `super(...)` (p. 264).
- **Frontière refactoring / fonctionnalité** : transformer `Employee`/`Department` en composite « would be new functionality, so it is not strictly a refactoring » (p. 276). Même remarque pour tout comportement ajouté sous couvert de `Form Template Method`.
- **Coût récurrent** : les dix-sept refactorings du chapitre 10 allongent ou raccourcissent des signatures ; ceux du chapitre 11 déplacent du comportement dans une hiérarchie et élargissent souvent la visibilité en `protected`.
- **Artefacts de texte** : listes d'exemples absentes (`Push Down Method`, `Push Down Field`, `Collapse Hierarchy`, `Hide Method`, `Pull Up Field`) ; `Pull Down Method` pour `Push Down Method` (p. 266) ; bloc avant/après dupliqué dans `Preserve Whole Object` (p. 235) ; état final absent dans `Pull Up Method` (p. 262) ; code non compilable dans `Form Template Method` (p. 281-286) ; `class MyStack extends Vector` affiché trop longtemps (p. 289) ; auto-référence erronée (p. 290).
