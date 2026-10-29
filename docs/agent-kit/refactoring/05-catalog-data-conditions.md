# Catalogue II — organiser les données, simplifier les conditionnelles

Source : chapitres 8 et 9 (p. 138-219). Les noms restent en anglais ; les pages sont celles du fichier.

---

## Chapitre 8 — Organizing Data (p. 138-191)

### Cadrage (p. 138)

Thèse du chapitre : les structures de données doivent devenir des objets qui portent du comportement, pas seulement des porteurs de champs.

- Accès aux champs : « For many people Self Encapsulate Field seems unnecessary. » Fowler tranche : « I generally use direct access because I find it simple to do this refactoring when I need it. »
- Nouveaux objets : « In all these cases the object is but the first step. The real advantage comes when you use Move Method to add behavior to the new objects. »
- Nombres magiques : ils « have long been a problem » et « do keep appearing ».
- Duplication de données : « I normally don't like duplicating data, but this is an exception that is usually impossible to avoid. »
- Type codes : « If the codes are for information and do not alter the behavior of the class, you can use Replace Type Code with Class » ; sinon Subclasses, et à défaut « the more complicated (but more flexible) Replace Type Code with State/Strategy ».

---

### 1. Self Encapsulate Field — p. 138-141

**Situation.** « You are accessing a field directly, but the coupling to the field is becoming awkward. » → « Create getting and setting methods for the field and use only those to access the field. »

**Motivation.** Deux écoles, et « Debates between the two can be heated » : accès direct (plus lisible) contre accès indirect (une sous-classe peut redéfinir l'accès ; initialisation paresseuse). Fowler suit l'équipe et, seul, préfère l'accès direct « as a first resort, until it gets in the way ». « Refactoring gives you the freedom to change your mind. »

Cas décisif : « The most important time to use Self Encapsulate Field is when you are accessing a field in a superclass but you want to override this variable access with a computed value in the subclass » (p. 139).

**Mechanics.** Créer getter et setter → remplacer les références (lecture → getter, affectation → setter) ; « You can get the compiler to help you check by temporarily renaming the field » → rendre le champ `private` → vérifier qu'aucune référence ne subsiste → compiler et tester.

**Exemple.** `IntRange` avec `_low`, `_high` : `includes` passe de `arg >= _low && arg <= _high` à `arg >= getLow() && arg <= getHigh()` ; `grow` devient `setHigh(getHigh() * factor)`. `CappedRange extends IntRange` redéfinit `getHigh()` en `Math.min(super.getHigh(), getCap())` (p. 141).

**Limite.** Piège du constructeur : le setter peut avoir un comportement différent de l'initialisation ; préférer l'accès direct depuis le constructeur ou une méthode `initialize`. Coût d'indirection. Aucun apport tant qu'aucune sous-classe ne redéfinit l'accès.

---

### 2. Replace Data Value with Object — p. 141-144

**Situation.** « You have a data item that needs additional data or behavior. » → « Turn the data item into an object. »

**Motivation.** On modélise d'abord un fait avec un type simple (un numéro de téléphone en `String`), puis le besoin grandit. Mettre les méthodes dans l'objet propriétaire « quickly the code smells of duplication and feature envy. When the smell begins, turn the data value into an object » (p. 142). S'abstenir tant que la valeur reste vraiment simple.

**Mechanics.** Créer la classe de valeur (champ `final`, getter, constructeur) → compiler → changer le type du champ source → faire appeler le getter de la nouvelle classe → passer par son constructeur si le champ est affecté dans le constructeur source → faire créer une instance par le getter → compiler et tester → envisager `Change Value to Reference`.

**Exemple.** `Order` stocke `String _customer` ; création de `Customer` avec `private final String _name`. Le getter devient `getCustomerName()` (`Rename Method`) pour dire que c'est le nom, pas l'objet, qui est retourné. Le setter crée un nouveau `Customer` (p. 144).

**Limite.** Le texte contient une **erreur de code** p. 143 : `public void setCustomer(String arg) { _customer = new Customer(customer); }` utilise `customer` au lieu de `arg`. Le résultat est un **value object** : « As a rule value objects should be immutable; this avoids some nasty aliasing bugs. » Impasse : on ne peut pas encore ajouter d'attributs au client ; il faut enchaîner sur `Change Value to Reference`.

---

### 3. Change Value to Reference — p. 144-148

**Situation.** « You have a class with many equal instances that you want to replace with a single object. » → « Turn the object into a reference object. »

**Motivation.** Distinction fondatrice : les *reference objects* (client, compte) s'identifient par l'identité de l'objet ; les *value objects* (date, monnaie) se définissent par leurs données, et « You don't mind that copies exist; you may have hundreds of "1/1/2000" objects around your system » (p. 145). Pour les value objects, redéfinir `equals` **et** `hashCode`. Déclencheur : on veut des données mutables partagées, et « the changes ripple to everyone referring to the object ». « The decision between reference and value is not always clear. »

**Mechanics.** `Replace Constructor with Factory Method` → compiler et tester → décider quel objet fournit l'accès (dictionnaire statique ou registre) → décider si les objets sont pré-créés ou créés à la volée → modifier la factory pour retourner l'objet de référence ; décider du traitement d'un nom inexistant ; envisager `Rename Method` → compiler et tester.

**Exemple.** `Customer` devient un registre : `private static Dictionary _instances = new Hashtable();`, `loadCustomers()`, `store()`, la factory passe de `create(name)` à `getNamed(name)`. Le constructeur devient privé (p. 147-148).

**Limite.** Cycle de vie à gérer (chargement, cohérence, objet absent) ; l'exemple ne traite pas le `null`. Choix du point d'accès non trivial. Souvent le **second** temps de `Replace Data Value with Object`.

---

### 4. Change Reference to Value — p. 148-150

**Situation.** « You have a reference object that is small, immutable, and awkward to manage. » → « Turn it into a value object. »

**Motivation.** « It is a decision that often needs reversing. » Un objet de référence doit être contrôlé ; il faut toujours le demander au contrôleur, et « The memory links also can be awkward. » Les value objects sont « particularly useful for distributed and concurrent systems » (p. 148).

Verrou : l'immuabilité. « If the value is mutable, you have to ensure that changing any object also updates all the other objects that represent the same thing. That's so much of a pain that the easiest thing to do is to make it a reference object » (p. 148-149). Nuance : « to change your salary, you need to replace the existing money object with a new money object rather than changing the amount on an exisiting money object ».

**Mechanics.** Vérifier que le candidat est immuable ou peut le devenir ; sinon « If the candidate cannot become immutable, you should abandon this refactoring. » Outil : `Remove Setting Method` → créer `equals` et `hashCode` → compiler et tester → envisager de supprimer la factory et rendre le constructeur public.

**Exemple.** `Currency` avec `_code` et constructeur privé. `new Currency("USD").equals(new Currency("USD"))` renvoie `false`. Ajout de `equals` (`instanceof` + comparaison de `_code`) et `hashCode`, constructeur public : l'expression renvoie `true` (p. 150).

**Limite.** « If I define equals, I also need to define hashCode » : sinon « any collection that relies on hashing, such as Hashtable, HashSet or HashMap, may act strangely ». « If the object isn't currently immutable, I don't try to make this change, as a mutable value causes no end of painful aliasing » (p. 149). Perte du contrôle centralisé de l'identité.

---

### 5. Replace Array with Object — p. 150-153

**Situation.** « You have an array in which certain elements mean different things. » → « Replace the array with an object that has a field for each element. »

**Motivation.** Un tableau ne devrait contenir qu'« a collection of similar objects in some order ». Les conventions positionnelles « are hard to remember ». L'objet donne des noms, permet l'encapsulation et ouvre la voie à `Move Method`.

**Mechanics.** Créer une classe avec un champ **public** contenant le tableau → faire passer tous les utilisateurs par la classe → compiler et tester → ajouter getter/setter par élément, migrer les clients un par un, compiler et tester → rendre le tableau privé quand tous les accès passent par des méthodes → créer un champ par élément et faire pointer les accesseurs dessus → compiler et tester après chaque élément → supprimer le tableau.

**Exemple.** `String[] row = new String[3]` avec `row[0] = "Liverpool"`, `row[1] = "15"` devient `Performance` avec `setName`, `setWins`, `getName`, `getWins`. Le texte assume le champ public temporaire : « I know this is evil and wicked, but I'll reform in due course » (p. 151).

**Limite.** Refactoring en **deux phases** : « The most important part of this refactoring, changing the interface, is now done » (p. 153) ; les champs réels sont secondaires. Le code garde des conversions dans les accesseurs (`getWins()` renvoie `int`, `setWins(String)` prend une `String`) : asymétrie assumée. Un aller-retour de compilation par élément.

---

### 6. Duplicate Observed Data — p. 153-159

**Situation.** « You have domain data available only in a GUI control, and domain methods need access. » → « Copy the data to a domain object. Set up an observer to synchronize the two pieces of data. »

**Motivation.** Une bonne couche sépare l'interface du métier. « Although the behavior can be separated easily, the data often cannot » (p. 153) : les données sont physiquement dans le contrôle graphique. Quand la logique a été développée dans l'UI, « you cannot just move the data, you have to duplicate it and provide the synchronization mechanism » (p. 154).

**Mechanics.** Faire de la présentation un observer du domaine → `Self Encapsulate Field` sur la donnée dans la classe GUI → compiler et tester → dans le handler, appeler le setter qui réaffecte au composant sa valeur courante, via **accès direct** : « Of course this is completely unnecessary; you are just setting the value to its current value, but by using the setting method, you allow any behavior there to execute » → compiler et tester → définir donnée et accesseurs dans le domaine (le setter déclenche `notify`), garder le **même type** → rediriger les accesseurs → modifier `update` pour recopier du domaine vers le contrôle GUI → compiler et tester.

**Exemple.** `IntervalWindow` (AWT) calcule `length`/`end` dans des `FocusLost`. Création de `class Interval extends Observable {}`, `IntervalWindow implements Observer`, champ `_subject`. `end` encapsulé puis dupliqué dans `Interval` (`private String _end = "0"`, setter avec `setChanged(); notifyObservers();`). `update` fait `_endField.setText(_subject.getEnd())` en accès direct, sinon « I would get into an infinite recursion » (p. 159). Puis `Move Method` pour `calculateEnd`/`calculateLength`.

**Limite.** Duplication **délibérée** : c'est l'exception assumée du chapitre. Deux points exigent l'accès direct (handler, `update`), sinon boucle ou réécriture permanente de la saisie — piège non évident. Type conservé « because I want to make the smallest possible change ». Variante « Using Event Listeners » documentée. Aucun mécanisme de désabonnement.

---

### 7. Change Unidirectional Association to Bidirectional — p. 159-162

**Situation.** « You have two classes that need to use each other's features, but there is only a one-way link. » → « Add back pointers, and change modifiers to update both sets. »

**Motivation.** Un client de la classe référencée doit remonter le pointeur. On peut souvent éviter le back pointer par un autre chemin, mais parfois « you need to set up a two-way reference, sometimes called a back pointer » (p. 160). « Once you get used to the idiom, however, it is not too complicated. »

**Mechanics.** Ajouter le champ back pointer → décider quelle classe contrôle l'association → créer une méthode d'aide du côté non contrôlant, nommée pour signaler son usage restreint → modifier le modificateur existant, ou créer une méthode de contrôle et l'appeler.

**Exemple.** `Order` → `Customer`. Ajout de `private Set _orders = new HashSet();` (« I don't want a customer to have the same order more than once »). `Customer.friendOrders()` expose la collection avec `/** should only be used by Order when modifying the association */` et une visibilité paquet si possible. `Order.setCustomer` retire l'ancien, affecte, ajoute le nouveau. `Customer.addOrder(arg) { arg.setCustomer(this); }` (p. 160-161).

**Règle de contrôle (p. 161).**
1. Deux reference objects, un-à-plusieurs → celui qui porte la référence « un » contrôle.
2. Un objet est composant de l'autre → le composite contrôle.
3. Plusieurs-à-plusieurs → indifférent.

**Limite.** « Because I usually don't bother testing accessors (the risk is not high enough), this is the rare case of a refactoring that adds a test » (p. 160). Le code du modificateur varie avec la multiplicité. Ne couvre que les back pointers : « Other techniques, such as link objects, require other refactorings. » `friendOrders()` casse l'encapsulation ; mitigation par visibilité et nom, pas par le langage.

---

### 8. Change Bidirectional Association to Unidirectional — p. 162-166

**Situation.** « You have a two-way association but one class no longer needs features from the other. » → « Drop the unneeded end of the association. »

**Motivation.** Le lien bidirectionnel a un prix : maintenance des deux sens, création/suppression correctes, et « Bidirectional associations are not natural for many programmers, so they often are a source of errors » (p. 163). Surtout : « Lots of two-way links also make it easy for mistakes to lead to zombies: objects that should be dead but still hang around because of a reference that was not cleared. » Règle : « As soon as you see a bidirectional association is no longer pulling its weight, drop the unnecessary end. »

**Mechanics.** Examiner tous les lecteurs du champ à supprimer (lecteurs directs et méthodes appelantes) → si l'autre objet peut être déterminé sans le pointeur, `Substitute Algorithm` sur le getter ; sinon passer l'objet en argument → si les clients ont besoin du getter : `Self Encapsulate Field`, `Substitute Algorithm`, compiler, tester → sinon, changer chaque utilisateur ; compiler et tester après chacun → supprimer les affectations puis le champ (si nombreuses, passer par un setter unique, le vider, puis supprimer) → compiler et tester.

**Exemple.** `Order.getDiscountedPrice()` utilise `_customer.getDiscount()` ; il devient `getDiscountedPrice(Customer customer)`. L'appelant `Customer.getPriceFor(Order order)` passe `this`. Autre option : réécrire `getCustomer()` en scannant les instances (`each.containsOrder(this)`), « Slow, but it works » (p. 165).

**Limite.** « The most difficult part of this refactoring is checking that I can do it » (p. 164) : l'essentiel du coût est l'analyse. Nuance capitale : « If I retain the accessor, the association is still bidirectional in interface but is unidirectional in implementation. I remove the backpointer but retain the interdependencies between the two classes » (p. 165). Scan d'instances lent. Seuil d'abandon : « If it were complicated, I would give up on this refactoring. »

---

### 9. Replace Magic Number with Symbolic Constant — p. 166-167

**Situation.** « You have a literal number with a particular meaning. » → « Create a constant, name it after the meaning, and replace the number with it. »

**Motivation.** « Magic numbers are one of oldest ills in computing. » Ils sont pénibles quand la même valeur logique apparaît à plusieurs endroits, et « If the numbers might ever change, making the change is a nightmare. » Coût nul en performance, gain en lisibilité.

**Avant tout, chercher une alternative.** « Before you do this refactoring, you should always look for an alternative. » Si le nombre est un type code → `Replace Type Code with Class`. Si c'est une longueur de tableau → `anArray.length`.

**Mechanics.** Déclarer une constante avec la valeur → trouver toutes les occurrences → vérifier que le nombre correspond bien à l'usage de la constante, puis remplacer → compiler → compiler et tester : « At this point all should work as if nothing has been changed. »

**Exemple.** `mass * 9.81 * height` → `mass * GRAVITATIONAL_CONSTANT * height` avec `static final double GRAVITATIONAL_CONSTANT = 9.81;` (p. 166).

**Limite.** Test de validité indirect : « A good test is to see whether you can change the constant easily » — ce qui « may mean altering some expected results to match the new value. This isn't always possible » (p. 167). Ne traite pas les nombres dépourvus de sens unique (plusieurs constantes de même valeur) : la vérification d'usage est la seule garde.

---

### 10. Encapsulate Field — p. 167

**Situation.** « There is a public field. » → « Make it private and provide accessors. »

**Motivation.** « One of the principal tenets of object orientation is encapsulation, or data hiding. This says that you should never make your data public. » Un champ public sépare les données du comportement et « reduces the modularity of the program ». Avertissement : « A class with only accessors is a dumb class that doesn't really take advantage of the opportunities of objects, and an object is terrible thing to waste. » Donc enchaîner avec `Move Method`.

**Mechanics.** Créer getter et setter → trouver les clients hors de la classe : lecture → getter, écriture → setter. Si le champ est un objet et que le client invoque un modificateur dessus, c'est un **usage**, pas une affectation : ne pas appeler le setter → compiler et tester après chaque changement → déclarer `private` → compiler et tester.

**Exemple.** `public String _name` → `private String _name;` + `getName()` / `setName(String)` (p. 167).

**Limite.** Ce n'est qu'une **première étape** ; le gain réel vient du déplacement du comportement. Fiche la plus courte du chapitre, sans exemple développé. Champs `static`/`final` non traités.

---

### 11. Encapsulate Collection — p. 168-175

**Situation.** « A method returns a collection. » → « Make it return a read-only view and provide add/remove methods. »

**Motivation.** « The getter should not return the collection object itself, because that allows clients to manipulate the contents of the collection without the owning class's knowing what is going on » (p. 168). Cela révèle aussi la structure interne. « In addition there should not be a setter for collection: rather there should be operations to add and remove elements. » Protocole différent : getter non modifiable, pas de setter, `add`/`remove`.

**Mechanics.** Ajouter `add` et `remove` → initialiser le champ avec une collection vide → compiler → traiter les appelants du setter (soit le setter utilise `add`/`remove`, soit les clients appellent ces opérations) ; envisager `Rename Method` `set` → `initialize` ou `replace` → compiler et tester → trouver les utilisateurs du getter qui **modifient** la collection, les convertir, tester après chacun → quand plus personne ne modifie via le getter, retourner une vue en lecture seule (Java 2 : vue non modifiable ; Java 1.1 : copie) → chercher dans les utilisateurs le code qui devrait vivre sur l'objet hôte ; `Extract Method` + `Move Method` → Java 1.1 : renommer le getter et retourner une `Enumeration`.

**Exemple (Java 2).** `Person.getCourses()` retourne `_courses`, `setCourses(Set)` affecte. Un client fait `kent.getCourses().add(refact)`. Ajout de `addCourse`/`removeCourse`, `private Set _courses = new HashSet();`. Le setter devient `initializeCourses` avec `Assert.isTrue(_courses.isEmpty())` puis boucle d'ajout. Le getter devient `Collections.unmodifiableSet(_courses)`. Enfin `kent.getCourses().size()` devient `kent.numberOfCourses()` (p. 168-173).

**Exemple (Java 1.1).** `Vector` : `addElement`/`removeElement`, `initializeCourses(Vector)` avec `Enumeration`, getter retournant `(Vector) _courses.clone()` car « vectors do not have an unmodifiable version » (p. 174).

**Exemple (tableaux).** `getSkills()` retournant `String[]` : `setSkill(int index, String newSkill)`, puis `setSkills(String[] arg)` recopiant élément par élément ; getter retournant une copie via `System.arraycopy` ; conversion en `List` (p. 174-175).

**Limite.** **Ne pas affecter la collection reçue** : « I can't just assign the set, even though the previous set was empty. If the client [were to] modify the set after passing it in, that would violate encapsulation. I have to make a copy » (p. 171). Le choix Java 2 / Java 1.1 est **daté** : `unmodifiableSet` est une vue (échec à l'exécution), `clone()` une copie (coût mémoire). Tableaux : « There are numerous pitfalls here if things have to be done with the removed elements [...] That's another reason to prefer a collection » (p. 175). Pas de `removeSkill` dans la version tableau.

---

### 12. Replace Record with Data Class — p. 175-176

**Situation.** « You need to interface with a record structure in a traditional programming environment. » → « Make a dumb data object for the record. »

**Motivation.** Structures `record` importées d'un legacy, d'une API traditionnelle ou d'une base. « It is simplest to make the class look like the external record » (p. 176) ; on déplace champs et méthodes ensuite. Cas moins évident mais « very compelling » : un tableau à indices signifiants — mais alors « you use Replace Array with Object ».

**Mechanics.** Créer une classe représentant l'enregistrement → pour chaque donnée : champ privé, getter, setter.

**Exemple.** Aucun : le texte ne comporte **pas** de section *Example*. Il s'arrête sur : « You now have a dumb data object. It has no behavior yet but further refactoring will explore that issue » (p. 176).

**Limite.** Fiche délibérément minimale : deux étapes, pas d'exemple, pas de variante. Point d'entrée vers d'autres refactorings. Résultat : un **dumb data object**, sans comportement ; la valeur ne vient qu'après. Pas de traitement du mapping vers le format externe.

---

### 13. Replace Type Code with Class — p. 176-181

**Situation.** « A class has a numeric type code that does not affect its behavior. » → « Replace the number with a new class. »

**Motivation.** Les énumérations à la C sont lisibles, mais « the symbolic name is only an alias; the compiler still sees the underlying number » (p. 176). Rien ne force l'usage du symbole, d'où bugs et perte de lisibilité. Une classe permet le contrôle de type statique et des factory methods garantissant l'unicité des instances valides.

**Condition d'emploi, restrictive.** « Replace the type code with a class only if the type code is pure data, that is, it does not cause different behavior inside a switch statement » (p. 177). Deuxième raison, technique : « Java can only switch on an integer, not an arbitrary class, so the replacement will fail. »

**Mechanics.** Créer la classe du type code (champ `code`, getter, variables statiques pour les instances autorisées, méthode statique retournant l'instance à partir du code) → modifier la classe source pour utiliser la nouvelle classe, en conservant l'interface basée sur les codes → compiler et tester : « At this point the new class can do run-time checking of the codes » → pour chaque méthode utilisant le code, créer une méthode équivalente utilisant la nouvelle classe ; souvent `Rename Method` sur l'ancien accesseur avant d'en créer un nouveau → migrer les clients un par un → compiler et tester après chaque client → supprimer l'ancienne interface et les déclarations statiques de codes → compiler et tester.

**Exemple.** `Person` avec `O=0, A=1, B=2, AB=3` et `int _bloodGroup`. Création de `BloodGroup` avec quatre constantes, `_values`, `getCode()` et `static BloodGroup code(int arg) { return _values[arg]; }`. `Person` garde temporairement ses constantes (`BloodGroup.O.getCode()`), puis `getBloodGroupCode()` et `getBloodGroup()` cohabitent ; les clients passent de `new Person(Person.A)` à `new Person(BloodGroup.A)`. Enfin `getCode()`/`code(int)` deviennent privés (p. 181).

**Limite.** **Impasse explicite** : ne remplace pas un `switch`. Le texte le dit deux fois (p. 177). Pour cela : Subclasses ou State/Strategy, puis `Replace Conditional with Polymorphism`. Le `switch` sur `int` reste possible via `getCode()` : on conserve un chemin de retour vers le code numérique. Contrôle d'exécution seulement ; `BloodGroup.code(int)` indexe `_values` sans vérification de borne. Migration en deux interfaces parallèles : « The art is to work on one client at a time so that you can take small steps » (p. 180).

---

### 14. Replace Type Code with Subclasses — p. 181-184

**Situation.** « You have an immutable type code that affects the behavior of a class. » → « Replace the type code with subclasses. »

**Motivation.** Si le code n'affecte pas le comportement → `Replace Type Code with Class`. S'il l'affecte, « the best thing to do is to use polymorphism to handle the variant behavior » (p. 181). Indice : des conditionnels `switch` ou `if-then-else` testant le code. Ces conditionnels doivent ensuite partir via `Replace Conditional with Polymorphism`.

Cadrage : « Replace Type Code with Subclasses is primarily a scaffolding move that enables Replace Conditional with Polymorphism » (p. 182). Deux cas d'impossibilité : le code change après création de l'objet ; la classe est déjà sous-classée pour une autre raison → State/Strategy.

**Mechanics.** Self-encapsuler le type code ; s'il est passé au constructeur, `Replace Constructor with Factory Method` → pour chaque valeur, créer une sous-classe qui redéfinit le getter du code pour retourner la valeur (« This looks messy, but it is a temporary measure until all case statements have been replaced ») → compiler et tester après chaque valeur → retirer le champ de la superclasse ; déclarer les accesseurs `abstract` → compiler et tester.

**Exemple.** `Employee` avec `ENGINEER/SALESMAN/MANAGER`, constructeur prenant `int type` → `private Employee(int type)` + `static Employee create(int type)`. `Engineer extends Employee` avec `int getType() { return Employee.ENGINEER; }` ; la factory aiguille. À la fin, `getType()` est abstrait et la factory contient un `switch` unique (p. 183-184).

**Limite.** **Immuabilité obligatoire** du code ; sinon State/Strategy. Impossible si la classe est déjà dans une autre hiérarchie. Le `switch` ne disparaît pas : il se **déplace** dans la factory. « Of course this is the kind of switch statement I would prefer to avoid. But there is only one, and it is only used at creation » (p. 184). Étape suivante non facultative pour le gain complet : `Replace Conditional with Polymorphism`, puis `Push Down Method/Field`.

---

### 15. Replace Type Code with State/Strategy — p. 184-188

**Situation.** « You have a type code that affects the behavior of a class, but you cannot use subclassing. » → « Replace the type code with a state object. »

**Motivation.** Même objectif que Subclasses, mais utilisable si le code **change** pendant la vie de l'objet ou si le sous-classement est déjà pris. « State and strategy are very similar, so the refactoring is the same whichever you use, and it doesn't really matter » (p. 184). Guide : simplifier un algorithme avec `Replace Conditional with Polymorphism` → strategy ; déplacer des données spécifiques à l'état et penser l'objet comme changeant d'état → state.

**Mechanics.** Self-encapsuler le type code → créer une classe nommée d'après l'objet du type code → ajouter une sous-classe par type code (« It is easier to add the subclasses all at once, rather than one at a time ») → créer une requête abstraite retournant le type code, la redéfinir dans chaque sous-classe → compiler → créer un champ d'état dans l'ancienne classe → faire déléguer la requête → faire affecter par les setters une instance de la bonne sous-classe → compiler et tester.

**Exemple.** `Employee.payAmount()` fait un `switch (_type)`. Un manager peut devenir engineer : le code est **mutable**, donc pas de sous-classes d'`Employee`. Création de `abstract class EmployeeType { abstract int getTypeCode(); }` + `Engineer`, `Manager`, `Salesman`. Puis `private EmployeeType _type;`, `getType() { return _type.getTypeCode(); }`, et `setType(int)` avec un `switch` qui instancie la bonne sous-classe. Enfin déplacement des codes et de la création dans `EmployeeType` (`newType(int)`, constantes) (p. 185-188).

**Limite.** Le `switch` n'est pas éliminé, il est **concentré** : « Once I'm finished refactoring, it will be the only one anywhere in the code, and it will be executed only when the type is changed » (p. 187). Coût d'indirection : un objet d'état par employé, une délégation par appel. Ajouter toutes les sous-classes d'un coup. Migration des constantes facile à oublier. Aucune discussion de la sérialisation ni du partage des objets d'état.

---

### 16. Replace Subclass with Fields — p. 188-191

**Situation.** « You have subclasses that vary only in methods that return constant data. » → « Change the methods to superclass fields and eliminate the subclasses. »

**Motivation.** La *constant method* [Beck] retourne une valeur codée en dur ; utile, mais « a subclass that consists only of constant methods is not doing enough to be worth existing » (p. 188). Remplacer par des champs de la superclasse supprime la complexité.

**Mechanics.** `Replace Constructor with Factory Method` sur les sous-classes → si du code référence les sous-classes, remplacer par la superclasse → déclarer des champs `final` pour chaque méthode constante → constructeur `protected` de superclasse initialisant ces champs → ajouter/modifier les constructeurs des sous-classes pour l'appeler → compiler et tester → implémenter chaque méthode constante dans la superclasse, retirer la méthode de la sous-classe → compiler et tester après chaque retrait → `Inline Method` pour intégrer le constructeur dans la factory → compiler et tester → supprimer la sous-classe → répéter.

**Exemple.** `Person` abstrait avec `Male`/`Female` (`isMale()` → `true`/`false`, `getCode()` → `'M'`/`'F'`). `Person.createMale()` / `createFemale()`, remplacement de `new Male()` ; `private final boolean _isMale; private final char _code;` et `protected Person(boolean, char)`. Les sous-classes appellent `super(true, 'M')`, puis les accesseurs migrent, la factory fait `new Person(true, 'M')`, les classes sont supprimées (p. 189-191).

**Limite.** Ne s'applique qu'aux sous-classes **uniquement** composées de méthodes constantes. Perte de la distinction de type : `Male`/`Female` ne sont plus des types ; toute logique qui testait le type devra passer par les champs. Le `final` interdit toute évolution ultérieure. Vérification empirique : rendre les sous-classes privées pour voir si un accès externe subsiste. Rythme laissé à l'exécutant : « I can do this one field and one subclass at a time or all in one go if I'm feeling lucky » (p. 191).

---

## Chapitre 9 — Simplifying Conditional Expressions (p. 192-219)

### Cadrage (p. 192)

« Conditional logic has a way of getting tricky. » La pièce centrale est `Decompose Conditional`, qui « separates the switching logic from the details of what happens ». Les autres attaquent des cas précis : tests multiples à même effet, duplication dans les branches, drapeaux de contrôle hérités du « one exit point », conditions imbriquées, et surtout le remplacement du conditionnel par du polymorphisme.

Position assumée sur le point de sortie unique : « I don't follow the rule about one exit point from a method. » Sur le polymorphisme : « Polymorphism is better because the caller does not need to know about the conditional behavior, and it is thus easier to extend the conditions. » D'où la rareté des `switch` en POO et leur statut de « prime candidates for Replace Conditional with Polymorphism ».

---

### 17. Decompose Conditional — p. 192-193

**Situation.** « You have a complicated conditional (if-then-else) statement. » → « Extract methods from the condition, then part, and else parts. »

**Motivation.** Les conditionnels complexes allongent les méthodes et brouillent l'intention : « the code, both in the condition checks and in the actions, tells you what happens but can easily obscure why it happens » (p. 192). Décomposer met en avant **ce sur quoi** on branche et **pourquoi**.

**Mechanics.** Extraire la condition dans une méthode → extraire la branche `then` → extraire la branche `else`. Cas imbriqué : « If I find a nested conditional, I usually first look to see whether I should use Replace Nested Conditional with Guard Clauses. If that does not make sense, I decompose each of the conditionals » (p. 193).

**Exemple.** `if (date.before(SUMMER_START) || date.after(SUMMER_END)) charge = quantity * _winterRate + _winterServiceCharge; else charge = quantity * _summerRate;` devient `if (notSummer(date)) charge = winterCharge(quantity); else charge = summerCharge(quantity);` (p. 193).

**Limite.** Multiplication des méthodes ; réponse par l'intention. « Even in this little case, reading notSummer(date) conveys a clearer message to me than does the original code. » La valeur dépend entièrement du **nom** choisi. Faire les extractions une par une, avec compilation et test.

---

### 18. Consolidate Conditional Expression — p. 194-196

**Situation.** « You have a sequence of conditional tests with the same result. » → « Combine them into a single conditional expression and extract it. »

**Motivation.** Rendre visible qu'il s'agit d'**un seul** test, et préparer `Extract Method`. « Extracting a condition is one of the most useful things you can do to clarify your code. It replaces a statement of what you are doing with why you are doing it » (p. 194).

Contre-indication symétrique : « If you think the checks are really independent and shouldn't be thought of as a single check, don't do the refactoring. Your code already communicates your intention. »

**Mechanics.** Vérifier qu'aucun conditionnel n'a d'effet de bord — « If there are side effects, you won't be able to do this refactoring » → remplacer la suite par un seul conditionnel avec opérateurs logiques → compiler et tester → envisager `Extract Method` sur la condition.

**Exemple (ors).** Trois `if (...) return 0;` (`_seniority < 2`, `_monthsDisabled > 12`, `_isPartTime`) deviennent `if ((_seniority < 2) || (_monthsDisabled > 12) || (_isPartTime)) return 0;`, puis `if (isNotEligibleForDisability()) return 0;` (p. 195).

**Exemple (ands).** `if (onVacation()) if (lengthOfService() > 10) return 1; return 0.5;` devient `return (onVacation() && lengthOfService() > 10) ? 1 : 0.5;` (p. 195-196).

**Limite.** **Sémantique de court-circuit** : combiner avec `||`/`&&` change l'ordre et la possibilité d'évaluation. Le texte n'explicite que « no side effects » ; il ne discute pas les tests coûteux ou susceptibles de lever une exception. Le résultat peut être illisible ; d'où `Extract Method`, présenté comme un complément. Les cas mêlant `and`, `or`, `not` sont « messy ».

---

### 19. Consolidate Duplicate Conditional Fragments — p. 196-197

**Situation.** « The same fragment of code is in all branches of a conditional expression. » → « Move it outside of the expression. »

**Motivation.** « This makes clearer what varies and what stays the same » (p. 196).

**Mechanics.** Identifier le code exécuté de la même façon quelle que soit la condition → code en début : le déplacer **avant** le conditionnel → code en fin : **après** → code au milieu : vérifier si le code avant ou après modifie quelque chose ; si oui, le faire remonter ou descendre jusqu'aux extrémités, puis appliquer 2 ou 3 → plus d'une instruction : extraire dans une méthode.

**Exemple.** `if (isSpecialDeal()) { total = price * 0.95; send(); } else { total = price * 0.98; send(); }` devient le calcul dans chaque branche, puis `send();` après le conditionnel (p. 197). Variante exceptions : « If code is repeated after an exception-causing statement in the try block and all the catch blocks, I can move it to the final block » — c'est-à-dire `finally`.

**Limite.** Le déplacement change l'ordre d'exécution relatif : si le fragment peut lever une exception, ou si une branche sort par `return`/`break`, la transformation n'est plus équivalente — non explicité. Le cas « au milieu » est le seul vraiment risqué, et sa mécanique reste vague (« look to see »). Pour `finally`, l'affirmation suppose que l'exécution y est équivalente.

---

### 20. Remove Control Flag — p. 197-201

**Situation.** « You have a variable that is acting as a control flag for a series of boolean expressions. » → « Use a break or return instead. »

**Motivation.** « Such control flags are more trouble than they are worth. They come from rules of structured programming that call for routines with one entry and one exit point » (p. 197). Fowler accepte le point d'entrée unique (« I agree with (and modern languages enforce) one entry point ») mais rejette la sortie unique, qui « leads you to very convoluted conditionals with these awkward flags ». Effet : « The real purpose of the conditional becomes so much more clear. »

**Mechanics — variante break/continue.** Trouver la valeur du drapeau qui fait sortir → remplacer les affectations par `break` ou `continue` → compiler et tester après chaque remplacement.

**Mechanics — extraction + return (sans `break`).** Extraire la logique dans une méthode → trouver la valeur de sortie → remplacer les affectations par `return` → compiler et tester.

Préférence : « Even in languages with a break or continue, I usually prefer use of an extraction and of a return. The return clearly signals that no more code in the method is executed » (p. 198).

**Exemple 1 (break).** `checkSecurity(String[] people)` avec `boolean found` : chaque détection (`"Don"`, `"John"`) fait `sendAlert(); found = true;`. Remplacer les `found = true` par `break`, un à la fois, puis supprimer le drapeau et le `if (! found)` (p. 198-199).

**Exemple 2 (return + résultat).** Le drapeau devient `String found` (`""`, `"Don"`, `"John"`) et sert aussi de résultat. Extraction de `foundMiscreant(people)` qui retourne la valeur ; `checkSecurity` se réduit à `String found = foundMiscreant(people); someLaterCode(found);` (p. 200-201).

**Limite.** **Drapeau porteur de résultat** : cas difficile, traité par conservation ou changement de signature. **Effet de bord** : la version extraite garde `sendAlert()`, donc « Of course this has the problem of a function with side effects. So I want to use Separate Query from Modifier » (p. 201). `break` ne sort que de la boucle la plus interne ; ni boucles imbriquées ni `break` étiquetés. États intermédiaires bancals (p. 199).

---

### 21. Replace Nested Conditional with Guard Clauses — p. 201-205

**Situation.** « A method has conditional behavior that does not make clear the normal path of execution. » → « Use guard clauses for all the special cases. »

**Motivation.** Deux formes : les deux branches sont du comportement normal (→ `if/else`), ou une branche est un cas inhabituel (→ guard clause). « These kinds of conditionals have different intentions, and these intentions should come through in the code » (p. 202).

Le point central est l'**emphase** : « If you are using an if-then-else construct you are giving equal weight to the if leg and the else leg. This communicates to the reader that the legs are equally likely and important. Instead the guard clause says, "This is rare, and if it happens, do something and get out." »

Sur le point de sortie unique : « One entry point is enforced by modern languages, and one exit point is really not a useful rule. Clarity is the key principle: if the method is clearer with one exit point, use one exit point; otherwise don't. »

**Mechanics.** Pour chaque test, poser une guard clause (`return` ou exception) → compiler et tester après chaque garde → si toutes les gardes donnent le même résultat, `Consolidate Conditional Expressions`.

**Exemple.** `getPayAmount()` imbriqué sur `_isDead`, `_isSeparated`, `_isRetired` avec une variable `result`. Gardes introduites une par une, du haut vers le bas, puis « By this point the result temp isn't pulling its weight so I nuke it » : quatre `if (...) return ...;` et un `return normalPayAmount();` (p. 203).

**Exemple (inversion de condition, d'après Joshua Kerievsky).** `getAdjustedCapital()` avec deux `if` imbriqués : `if (_capital <= 0.0) return result;`, puis `if (!(_intRate > 0.0 && _duration > 0.0)) return result;`, simplifié en `if (_intRate <= 0.0 || _duration <= 0.0) return result;` car « Leaving nots in a conditional like that twists my mind around at a painful angle » (p. 204).

**Limite.** S'applique aux **cas inhabituels**, pas aux branches symétriques. Les valeurs de retour sont souvent des littéraux : préférer une valeur explicite, et envisager `Replace Magic Number with Symbolic Constant`. L'inversion produit des négations à simplifier. L'exemple ne discute pas les effets de bord avant les gardes.

---

### 22. Replace Conditional with Polymorphism — p. 205-209

**Situation.** « You have a conditional that chooses different behavior depending on the type of an object. » → « Move each leg of the conditional to an overriding method in a subclass. Make the original method abstract. »

**Motivation.** « The essence of polymorphsim is that it allows you to avoid writing an explicit conditional when you have objects whose behavior varies depending on their types » (p. 205). Gain principal : « The biggest gain occurs when this same set of conditions appears in many places in the program. » Ajouter un type = ajouter une sous-classe, sans toucher les clients ; « Clients of the class don't need to know about the subclasses, which reduces the dependencies in your system and makes it easier to update » (p. 206).

**Prérequis.** Construire la hiérarchie : `Replace Type Code with Subclasses` (le plus simple) ou `Replace Type Code with State/Strategy` (si le code change ou si la classe est déjà sous-classée). « Remember that if several case statements are switching on the same type code, you only need to create one inheritance structure for that type code » (p. 206).

**Mechanics.** Si le conditionnel est une partie d'une méthode plus large, le découper avec `Extract Method` → si nécessaire, `Move Method` pour le placer en haut de la hiérarchie → choisir une sous-classe, créer une méthode qui redéfinit la méthode conditionnelle, y copier la branche et l'adapter (« You may need to make some private members of the superclass protected ») → compiler et tester → supprimer la branche copiée du conditionnel → compiler et tester → répéter pour chaque branche → rendre la méthode de la superclasse `abstract`.

**Exemple.** Après State/Strategy, `Employee.payAmount()` fait un `switch (getType())`. Déplacement dans `EmployeeType` : `int payAmount(Employee emp)` avec un `switch (getTypeCode())`, car « Because I need data from the employee, I need to pass in the employee as an argument » (p. 208). `Employee.payAmount()` délègue : `return _type.payAmount(this);`. Puis une branche à la fois dans `Engineer`, `Salesman`, `Manager`. Astuce : « Because I'm paranoid, I sometimes put a trap in the case statement » — `throw new RuntimeException("Should be being overridden")` dans la branche déjà migrée (p. 209). Enfin `abstract int payAmount(Employee emp);`.

**Limite.** Dépend d'une hiérarchie préexistante ou à créer : ce n'est pas un refactoring autonome, c'est le second temps. La méthode déplacée doit recevoir l'objet hôte si elle a besoin de ses données. Passer des membres `private` en `protected` élargit l'encapsulation. Si le type code est mutable, State/Strategy avec coût d'indirection. Le `switch` peut subsister dans la factory. Procédure par branches : « rather like the way small boys kill insects—I remove one leg at a time » (p. 208).

---

### 23. Introduce Null Object — p. 209-216

**Situation.** « You have repeated checks for a null value. » → « Replace the null value with a null object. »

**Motivation.** « The essence of polymorphism is that instead of asking an object what type it is and then invoking some behavior based on the answer, you just invoke the behavior » (p. 210). Le cas moins intuitif est le champ nul.

Témoignage de Ron Jeffries (p. 210-211) : le pattern naît de la duplication des tests de présence avant envoi de message. Usages : affichage d'objets à nombreux champs optionnels, session Gemstone factice, « missing bin » qui se comporte comme un bin vide. Point contre-intuitif : « An interesting characteristic of using null objects is that things almost never blow up. Because the null object responds to all the same messages as a real one, the system generally behaves normally. This can sometimes make it difficult to detect or find a problem, because nothing ever breaks » (p. 211).

Règle d'implémentation : « Remember, null objects are always constant: nothing about them ever changes. Accordingly, we implement them using the Singleton pattern. »

**Mechanics.** Créer une sous-classe de la classe source jouant le rôle de version nulle ; créer une opération `isNull` (`false` sur la source, `true` sur la nulle) ; variantes : interface explicitement nullable, ou interface de test → compiler → trouver tous les endroits qui peuvent retourner `null` et les faire retourner l'objet nul → trouver toutes les comparaisons `== null` et les remplacer par `isNull()` ; « A few assertions that check for null in places where you should no longer see it can be useful » → compiler et tester → repérer les cas où le client invoque une opération si non nul et fait autre chose si nul → redéfinir l'opération dans la classe nulle avec le comportement alternatif → supprimer le test, compiler et tester.

**Exemple.** `Site.getCustomer()` peut retourner `null`. Trois fragments testent `customer == null` (plan de facturation, nom `"occupant"`, semaines de retard). Création de `NullCustomer extends Customer` avec `isNull() { return true; }`, `Customer.isNull() { return false; }` et un constructeur `protected Customer() {}`. Puis `Site.getCustomer()` retourne `Customer.newNull()` si le champ est nul, et les clients testent `customer.isNull()`. Ensuite le gain : `NullCustomer.getName()` retourne `"occupant"`, donc le ternaire disparaît ; idem pour `setPlan` (setter vide) et `getHistory()` qui retourne un `NullPaymentHistory` dont `getWeeksDelinquentInLastYear()` retourne `0` (p. 212-216).

**Limite.** Étape 4 explicitement coûteuse : « There's no doubt that this is the trickiest part of this refactoring. [...] It is hard to break this process into small steps. [...] this is still a messy step » (p. 214). Masquage de bugs : le système « never breaks » ; contre-mesure : assertion résiduelle de non-nullité. Ne déplacer le comportement que si « most clients want the same response. Notice that I said most not all » (p. 215). Objets nuls en cascade : « You often find that null objects return other null objects » — chaque niveau doit être pourvu. `isNull()` pollue l'interface ; variante « testing interface » (`aCustomer instanceof Null`) : « I normally run away screaming from the instanceof operator, but in this case it is okay to use it. » Pattern plus large : *special case* (`UnknownCustomer`, `NoCustomer`), à l'image de `NaN`/infini (p. 216).

---

### 24. Introduce Assertion — p. 216-219

**Situation.** « A section of code assumes something about the state of the program. » → « Make the assumption explicit with an assertion. »

**Motivation.** Beaucoup de code ne fonctionne que sous certaines conditions (racine carrée d'un positif ; au moins un champ renseigné parmi plusieurs). Ces hypothèses sont implicites, parfois en commentaire. « A better technique is to make the assumption explicit by writing an assertion » (p. 217).

Définition et statut : « An assertion is a conditional statement that is assumed to be always true. Failure of an assertion indicates programmer error. As such, assertion failures should always result in unchecked exceptions. Assertions should never be used by other parts of the system. Indeed assertions usually are removed for production code. »

Double rôle : communication (documenter les hypothèses) et débogage (attraper le bug près de sa source). « I've noticed the debugging help is less important when I write self-testing code, but I still appreciate the value of assertions in communciation. »

**Mechanics.** « Because assertions should not affect the running of a system, adding one is always behavior preserving. » Quand une condition est supposée vraie, ajouter une assertion qui l'énonce ; disposer d'une classe `Assert`. Pas d'autre étape numérotée : l'essentiel est constitué d'avertissements.

**Avertissements (p. 217-218).**
- « Beware of overusing assertions. Don't use assertions to check everything that you think is true for a section of code. Use assertions only to check things that need to be true. »
- « Overusing assertions can lead to duplicate logic that is awkward to maintain. »
- « If the code works without the assertion, the assertion is confusing rather than helpful and may hinder modification in the future. »
- « Always ask whether the code still works if an assertion fails. If the code does work, remove the assertion. »
- « Beware of duplicate code in assertions. [...] Use Extract Method liberally to get rid of the duplication. »

**Exemple.** `Employee.getExpenseLimit()` retourne `_expenseLimit` ou `_primaryProject.getMemberExpenseLimit()`, avec l'hypothèse implicite qu'au moins l'un des deux existe. Ajout de `Assert.isTrue(_expenseLimit != NULL_EXPENSE || _primaryProject != null);` avant le calcul. « This assertion does not change any aspect of the behavior of the program. Either way, if the condition is not true, I get a runtime exception » (p. 218) — soit une NPE, soit l'exception de `Assert.isTrue` ; l'assertion rapproche l'erreur de sa cause et documente le contrat.

**Limite.** **Pas de support natif en Java à l'époque** : « One of the complications of assertions in Java is that there is no simple mechanism to putting them in. » Les assertions devraient être facilement retirables. Problème d'évaluation : « any expression inside the assertion parameters executes whatever happens » (p. 218). Contournements : `Assert.isTrue(Assert.ON && (...))` ou `if (Assert.ON) Assert.isTrue(...)` ; si `Assert.ON` est une constante, le compilateur élimine le code mort. Ces contournements sont pénibles : « many programmers prefer the simpler use of Assert and then use a filter to remove any line that uses assert at production time (using perl or the like) » — avec le risque associé. L'assertion ne remplace pas la validation des entrées utilisateur : elle constate une erreur de programmeur, pas d'exploitation. API suggérée : `isTrue`, `equals`, `shouldNeverReachHere`.

---

## Notes sur les chapitres 8 et 9

- Impasse : `Replace Type Code with Class` ne remplace pas un `switch` (p. 177) ; Subclasses échoue si le code est mutable (p. 181-182) ; State/Strategy déplace le `switch` dans la factory et le setter (p. 187).
- Impasse : `Introduce Null Object` rend les bugs silencieux (« nothing ever breaks ») et exige des objets nuls en cascade (p. 211, 216).
- Impasse : `Replace Record with Data Class` n'a ni exemple ni comportement ; ce n'est qu'un point d'entrée (p. 176).
- Coût récurrent : les objets d'état, les vues de collection, les wrappers et les objets nuls ajoutent de l'indirection et des classes.
- Erreurs de texte : `customer` au lieu de `arg` (p. 143), `biwise` (p. 150), `isNotEligable` (p. 195), `polymorphsim` (p. 205).
