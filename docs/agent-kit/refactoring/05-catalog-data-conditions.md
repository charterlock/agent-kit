# Catalog II — organizing data, simplifying conditionals

Source: chapters 8 and 9 (p. 138-219). Names remain in English; page numbers are those of the file.

---

## Chapter 8 — Organizing Data (p. 138-191)

### Framing (p. 138)

Chapter thesis: data structures should become objects that carry behavior, not just field holders.

- Field access: "For many people Self Encapsulate Field seems unnecessary." Fowler settles it: "I generally use direct access because I find it simple to do this refactoring when I need it."
- New objects: "In all these cases the object is but the first step. The real advantage comes when you use Move Method to add behavior to the new objects."
- Magic numbers: they "have long been a problem" and "do keep appearing".
- Data duplication: "I normally don't like duplicating data, but this is an exception that is usually impossible to avoid."
- Type codes: "If the codes are for information and do not alter the behavior of the class, you can use Replace Type Code with Class"; otherwise Subclasses, and failing that "the more complicated (but more flexible) Replace Type Code with State/Strategy".

---

### 1. Self Encapsulate Field — p. 138-141

**Situation.** "You are accessing a field directly, but the coupling to the field is becoming awkward." → "Create getting and setting methods for the field and use only those to access the field."

**Motivation.** Two schools, and "Debates between the two can be heated": direct access (more readable) versus indirect access (a subclass can redefine access; lazy initialization). Fowler follows his team and, alone, prefers direct access "as a first resort, until it gets in the way". "Refactoring gives you the freedom to change your mind."

Decisive case: "The most important time to use Self Encapsulate Field is when you are accessing a field in a superclass but you want to override this variable access with a computed value in the subclass" (p. 139).

**Mechanics.** Create getter and setter → replace references (read → getter, assignment → setter); "You can get the compiler to help you check by temporarily renaming the field" → make the field `private` → check that no reference remains → compile and test.

**Example.** `IntRange` with `_low`, `_high`: `includes` goes from `arg >= _low && arg <= _high` to `arg >= getLow() && arg <= getHigh()`; `grow` becomes `setHigh(getHigh() * factor)`. `CappedRange extends IntRange` redefines `getHigh()` as `Math.min(super.getHigh(), getCap())` (p. 141).

**Limit.** Constructor trap: the setter may behave differently from initialization; prefer direct access from the constructor or an `initialize` method. Indirection cost. No benefit as long as no subclass redefines access.

---

### 2. Replace Data Value with Object — p. 141-144

**Situation.** "You have a data item that needs additional data or behavior." → "Turn the data item into an object."

**Motivation.** You first model a fact with a simple type (a phone number as a `String`), then the need grows. Putting the methods in the owning object "quickly the code smells of duplication and feature envy. When the smell begins, turn the data value into an object" (p. 142). Refrain as long as the value stays truly simple.

**Mechanics.** Create the value class (`final` field, getter, constructor) → compile → change the source field's type → make it call the getter of the new class → go through its constructor if the field is assigned in the source constructor → have the getter create an instance → compile and test → consider `Change Value to Reference`.

**Example.** `Order` stores `String _customer`; creation of `Customer` with `private final String _name`. The getter becomes `getCustomerName()` (`Rename Method`) to say that it is the name, not the object, that is returned. The setter creates a new `Customer` (p. 144).

**Limit.** The text contains a **code error** on p. 143: `public void setCustomer(String arg) { _customer = new Customer(customer); }` uses `customer` instead of `arg`. The result is a **value object**: "As a rule value objects should be immutable; this avoids some nasty aliasing bugs." Dead end: attributes cannot yet be added to the customer; you must follow up with `Change Value to Reference`.

---

### 3. Change Value to Reference — p. 144-148

**Situation.** "You have a class with many equal instances that you want to replace with a single object." → "Turn the object into a reference object."

**Motivation.** Foundational distinction: *reference objects* (customer, account) are identified by object identity; *value objects* (date, money) are defined by their data, and "You don't mind that copies exist; you may have hundreds of "1/1/2000" objects around your system" (p. 145). For value objects, redefine `equals` **and** `hashCode`. Trigger: you want shared mutable data, and "the changes ripple to everyone referring to the object". "The decision between reference and value is not always clear."

**Mechanics.** `Replace Constructor with Factory Method` → compile and test → decide which object provides access (static dictionary or registry) → decide whether objects are pre-created or created on the fly → modify the factory to return the reference object; decide how to handle a missing name; consider `Rename Method` → compile and test.

**Example.** `Customer` becomes a registry: `private static Dictionary _instances = new Hashtable();`, `loadCustomers()`, `store()`, the factory goes from `create(name)` to `getNamed(name)`. The constructor becomes private (p. 147-148).

**Limit.** Lifecycle to manage (loading, consistency, missing object); the example does not handle `null`. Choosing the access point is not trivial. Often the **second** step of `Replace Data Value with Object`.

---

### 4. Change Reference to Value — p. 148-150

**Situation.** "You have a reference object that is small, immutable, and awkward to manage." → "Turn it into a value object."

**Motivation.** "It is a decision that often needs reversing." A reference object must be controlled; you always have to ask the controller for it, and "The memory links also can be awkward." Value objects are "particularly useful for distributed and concurrent systems" (p. 148).

Lock: immutability. "If the value is mutable, you have to ensure that changing any object also updates all the other objects that represent the same thing. That's so much of a pain that the easiest thing to do is to make it a reference object" (p. 148-149). Nuance: "to change your salary, you need to replace the existing money object with a new money object rather than changing the amount on an exisiting money object".

**Mechanics.** Check that the candidate is immutable or can become so; otherwise "If the candidate cannot become immutable, you should abandon this refactoring." Tool: `Remove Setting Method` → create `equals` and `hashCode` → compile and test → consider deleting the factory and making the constructor public.

**Example.** `Currency` with `_code` and a private constructor. `new Currency("USD").equals(new Currency("USD"))` returns `false`. Adding `equals` (`instanceof` + comparison of `_code`) and `hashCode`, public constructor: the expression returns `true` (p. 150).

**Limit.** "If I define equals, I also need to define hashCode": otherwise "any collection that relies on hashing, such as Hashtable, HashSet or HashMap, may act strangely". "If the object isn't currently immutable, I don't try to make this change, as a mutable value causes no end of painful aliasing" (p. 149). Loss of centralized identity control.

---

### 5. Replace Array with Object — p. 150-153

**Situation.** "You have an array in which certain elements mean different things." → "Replace the array with an object that has a field for each element."

**Motivation.** An array should contain only "a collection of similar objects in some order". Positional conventions "are hard to remember". The object gives names, allows encapsulation, and opens the way to `Move Method`.

**Mechanics.** Create a class with a **public** field holding the array → make all users go through the class → compile and test → add getter/setter per element, migrate clients one by one, compile and test → make the array private once all access goes through methods → create one field per element and point the accessors at it → compile and test after each element → delete the array.

**Example.** `String[] row = new String[3]` with `row[0] = "Liverpool"`, `row[1] = "15"` becomes `Performance` with `setName`, `setWins`, `getName`, `getWins`. The text acknowledges the temporary public field: "I know this is evil and wicked, but I'll reform in due course" (p. 151).

**Limit.** Refactoring in **two phases**: "The most important part of this refactoring, changing the interface, is now done" (p. 153); the real fields are secondary. The code keeps conversions in the accessors (`getWins()` returns `int`, `setWins(String)` takes a `String`): asymmetry acknowledged. One compile-test round trip per element.

---

### 6. Duplicate Observed Data — p. 153-159

**Situation.** "You have domain data available only in a GUI control, and domain methods need access." → "Copy the data to a domain object. Set up an observer to synchronize the two pieces of data."

**Motivation.** A good layer separates the interface from the business logic. "Although the behavior can be separated easily, the data often cannot" (p. 153): the data is physically in the graphical control. When the logic has been developed in the UI, "you cannot just move the data, you have to duplicate it and provide the synchronization mechanism" (p. 154).

**Mechanics.** Make the presentation an observer of the domain → `Self Encapsulate Field` on the data in the GUI class → compile and test → in the handler, call the setter that reassigns the component's current value to itself, through **direct access**: "Of course this is completely unnecessary; you are just setting the value to its current value, but by using the setting method, you allow any behavior there to execute" → compile and test → define the data and accessors in the domain (the setter triggers `notify`), keep the **same type** → redirect the accessors → modify `update` to copy from the domain to the GUI control → compile and test.

**Example.** `IntervalWindow` (AWT) computes `length`/`end` in `FocusLost` handlers. Creation of `class Interval extends Observable {}`, `IntervalWindow implements Observer`, field `_subject`. `end` encapsulated then duplicated in `Interval` (`private String _end = "0"`, setter with `setChanged(); notifyObservers();`). `update` does `_endField.setText(_subject.getEnd())` by direct access, otherwise "I would get into an infinite recursion" (p. 159). Then `Move Method` for `calculateEnd`/`calculateLength`.

**Limit.** **Deliberate** duplication: this is the chapter's acknowledged exception. Two places require direct access (handler, `update`), otherwise a loop or permanent rewriting of input — a non-obvious trap. Type kept "because I want to make the smallest possible change". "Using Event Listeners" variant documented. No unsubscription mechanism.

---

### 7. Change Unidirectional Association to Bidirectional — p. 159-162

**Situation.** "You have two classes that need to use each other's features, but there is only a one-way link." → "Add back pointers, and change modifiers to update both sets."

**Motivation.** A client of the referenced class must be able to follow the pointer back. The back pointer can often be avoided by another path, but sometimes "you need to set up a two-way reference, sometimes called a back pointer" (p. 160). "Once you get used to the idiom, however, it is not too complicated."

**Mechanics.** Add the back pointer field → decide which class controls the association → create a helper method on the non-controlling side, named to signal its restricted use → modify the existing modifier, or create a control method and call it.

**Example.** `Order` → `Customer`. Add `private Set _orders = new HashSet();` ("I don't want a customer to have the same order more than once"). `Customer.friendOrders()` exposes the collection with `/** should only be used by Order when modifying the association */` and package visibility if possible. `Order.setCustomer` removes from the old one, assigns, adds to the new one. `Customer.addOrder(arg) { arg.setCustomer(this); }` (p. 160-161).

**Control rule (p. 161).**
1. Two reference objects, one-to-many → the one holding the "one" reference controls.
2. One object is a component of the other → the composite controls.
3. Many-to-many → indifferent.

**Limit.** "Because I usually don't bother testing accessors (the risk is not high enough), this is the rare case of a refactoring that adds a test" (p. 160). The modifier code varies with multiplicity. Covers only back pointers: "Other techniques, such as link objects, require other refactorings." `friendOrders()` breaks encapsulation; mitigated by visibility and naming, not by the language.

---

### 8. Change Bidirectional Association to Unidirectional — p. 162-166

**Situation.** "You have a two-way association but one class no longer needs features from the other." → "Drop the unneeded end of the association."

**Motivation.** The bidirectional link has a price: maintaining both directions, correct creation/deletion, and "Bidirectional associations are not natural for many programmers, so they often are a source of errors" (p. 163). Above all: "Lots of two-way links also make it easy for mistakes to lead to zombies: objects that should be dead but still hang around because of a reference that was not cleared." Rule: "As soon as you see a bidirectional association is no longer pulling its weight, drop the unnecessary end."

**Mechanics.** Examine all readers of the field to be removed (direct readers and calling methods) → if the other object can be determined without the pointer, `Substitute Algorithm` on the getter; otherwise pass the object as an argument → if clients need the getter: `Self Encapsulate Field`, `Substitute Algorithm`, compile, test → otherwise, change each user; compile and test after each one → delete the assignments then the field (if there are many, go through a single setter, empty it, then delete it) → compile and test.

**Example.** `Order.getDiscountedPrice()` uses `_customer.getDiscount()`; it becomes `getDiscountedPrice(Customer customer)`. The caller `Customer.getPriceFor(Order order)` passes `this`. Other option: rewrite `getCustomer()` by scanning instances (`each.containsOrder(this)`), "Slow, but it works" (p. 165).

**Limit.** "The most difficult part of this refactoring is checking that I can do it" (p. 164): most of the cost is analysis. Crucial nuance: "If I retain the accessor, the association is still bidirectional in interface but is unidirectional in implementation. I remove the backpointer but retain the interdependencies between the two classes" (p. 165). Instance scanning is slow. Abandon threshold: "If it were complicated, I would give up on this refactoring."

---

### 9. Replace Magic Number with Symbolic Constant — p. 166-167

**Situation.** "You have a literal number with a particular meaning." → "Create a constant, name it after the meaning, and replace the number with it."

**Motivation.** "Magic numbers are one of oldest ills in computing." They are painful when the same logical value appears in several places, and "If the numbers might ever change, making the change is a nightmare." Zero performance cost, readability gain.

**First of all, look for an alternative.** "Before you do this refactoring, you should always look for an alternative." If the number is a type code → `Replace Type Code with Class`. If it is an array length → `anArray.length`.

**Mechanics.** Declare a constant with the value → find all occurrences → check that the number really matches the constant's use, then replace → compile → compile and test: "At this point all should work as if nothing has been changed."

**Example.** `mass * 9.81 * height` → `mass * GRAVITATIONAL_CONSTANT * height` with `static final double GRAVITATIONAL_CONSTANT = 9.81;` (p. 166).

**Limit.** Indirect validity test: "A good test is to see whether you can change the constant easily" — which "may mean altering some expected results to match the new value. This isn't always possible" (p. 167). Does not handle numbers lacking a unique meaning (several constants with the same value): the usage check is the only guard.

---

### 10. Encapsulate Field — p. 167

**Situation.** "There is a public field." → "Make it private and provide accessors."

**Motivation.** "One of the principal tenets of object orientation is encapsulation, or data hiding. This says that you should never make your data public." A public field separates data from behavior and "reduces the modularity of the program". Warning: "A class with only accessors is a dumb class that doesn't really take advantage of the opportunities of objects, and an object is terrible thing to waste." So follow up with `Move Method`.

**Mechanics.** Create getter and setter → find clients outside the class: read → getter, write → setter. If the field is an object and the client invokes a modifier on it, that is a **usage**, not an assignment: do not call the setter → compile and test after each change → declare `private` → compile and test.

**Example.** `public String _name` → `private String _name;` + `getName()` / `setName(String)` (p. 167).

**Limit.** Only a **first step**; the real gain comes from moving behavior. Shortest entry in the chapter, with no developed example. `static`/`final` fields not covered.

---

### 11. Encapsulate Collection — p. 168-175

**Situation.** "A method returns a collection." → "Make it return a read-only view and provide add/remove methods."

**Motivation.** "The getter should not return the collection object itself, because that allows clients to manipulate the contents of the collection without the owning class's knowing what is going on" (p. 168). This also reveals the internal structure. "In addition there should not be a setter for collection: rather there should be operations to add and remove elements." Different protocol: read-only getter, no setter, `add`/`remove`.

**Mechanics.** Add `add` and `remove` → initialize the field with an empty collection → compile → handle the setter's callers (either the setter uses `add`/`remove`, or clients call those operations); consider `Rename Method` `set` → `initialize` or `replace` → compile and test → find the getter's users that **modify** the collection, convert them, test after each one → once nobody modifies through the getter, return a read-only view (Java 2: unmodifiable view; Java 1.1: copy) → look in the users for code that should live on the host object; `Extract Method` + `Move Method` → Java 1.1: rename the getter and return an `Enumeration`.

**Example (Java 2).** `Person.getCourses()` returns `_courses`, `setCourses(Set)` assigns. A client does `kent.getCourses().add(refact)`. Add `addCourse`/`removeCourse`, `private Set _courses = new HashSet();`. The setter becomes `initializeCourses` with `Assert.isTrue(_courses.isEmpty())` then an add loop. The getter becomes `Collections.unmodifiableSet(_courses)`. Finally `kent.getCourses().size()` becomes `kent.numberOfCourses()` (p. 168-173).

**Example (Java 1.1).** `Vector`: `addElement`/`removeElement`, `initializeCourses(Vector)` with an `Enumeration`, getter returning `(Vector) _courses.clone()` because "vectors do not have an unmodifiable version" (p. 174).

**Example (arrays).** `getSkills()` returning `String[]`: `setSkill(int index, String newSkill)`, then `setSkills(String[] arg)` copying element by element; getter returning a copy via `System.arraycopy`; conversion to `List` (p. 174-175).

**Limit.** **Do not assign the received collection**: "I can't just assign the set, even though the previous set was empty. If the client [were to] modify the set after passing it in, that would violate encapsulation. I have to make a copy" (p. 171). The Java 2 / Java 1.1 choice is **dated**: `unmodifiableSet` is a view (runtime failure), `clone()` a copy (memory cost). Arrays: "There are numerous pitfalls here if things have to be done with the removed elements [...] That's another reason to prefer a collection" (p. 175). No `removeSkill` in the array version.

---

### 12. Replace Record with Data Class — p. 175-176

**Situation.** "You need to interface with a record structure in a traditional programming environment." → "Make a dumb data object for the record."

**Motivation.** `record` structures imported from a legacy system, a traditional API, or a database. "It is simplest to make the class look like the external record" (p. 176); fields and methods are moved afterwards. A less obvious but "very compelling" case: an array with meaningful indices — but then "you use Replace Array with Object".

**Mechanics.** Create a class representing the record → for each data item: private field, getter, setter.

**Example.** None: the text has **no** *Example* section. It stops at: "You now have a dumb data object. It has no behavior yet but further refactoring will explore that issue" (p. 176).

**Limit.** Deliberately minimal entry: two steps, no example, no variant. Entry point to other refactorings. Result: a **dumb data object**, without behavior; the value only comes later. No treatment of mapping to the external format.

---

### 13. Replace Type Code with Class — p. 176-181

**Situation.** "A class has a numeric type code that does not affect its behavior." → "Replace the number with a new class."

**Motivation.** C-style enumerations are readable, but "the symbolic name is only an alias; the compiler still sees the underlying number" (p. 176). Nothing forces use of the symbol, hence bugs and loss of readability. A class allows static type checking and factory methods guaranteeing the uniqueness of valid instances.

**Restrictive condition of use.** "Replace the type code with a class only if the type code is pure data, that is, it does not cause different behavior inside a switch statement" (p. 177). Second, technical reason: "Java can only switch on an integer, not an arbitrary class, so the replacement will fail."

**Mechanics.** Create the type code class (field `code`, getter, static variables for the authorized instances, static method returning the instance from the code) → modify the source class to use the new class, keeping the code-based interface → compile and test: "At this point the new class can do run-time checking of the codes" → for each method using the code, create an equivalent method using the new class; often `Rename Method` on the old accessor before creating a new one → migrate clients one by one → compile and test after each client → delete the old interface and the static code declarations → compile and test.

**Example.** `Person` with `O=0, A=1, B=2, AB=3` and `int _bloodGroup`. Creation of `BloodGroup` with four constants, `_values`, `getCode()` and `static BloodGroup code(int arg) { return _values[arg]; }`. `Person` temporarily keeps its constants (`BloodGroup.O.getCode()`), then `getBloodGroupCode()` and `getBloodGroup()` coexist; clients move from `new Person(Person.A)` to `new Person(BloodGroup.A)`. Finally `getCode()`/`code(int)` become private (p. 181).

**Limit.** **Explicit dead end**: does not replace a `switch`. The text says so twice (p. 177). For that: Subclasses or State/Strategy, then `Replace Conditional with Polymorphism`. The `switch` on `int` remains possible via `getCode()`: a way back to the numeric code is kept. Runtime checking only; `BloodGroup.code(int)` indexes `_values` with no bounds check. Migration through two parallel interfaces: "The art is to work on one client at a time so that you can take small steps" (p. 180).

---

### 14. Replace Type Code with Subclasses — p. 181-184

**Situation.** "You have an immutable type code that affects the behavior of a class." → "Replace the type code with subclasses."

**Motivation.** If the code does not affect behavior → `Replace Type Code with Class`. If it does, "the best thing to do is to use polymorphism to handle the variant behavior" (p. 181). Clue: `switch` or `if-then-else` conditionals testing the code. These conditionals must then leave through `Replace Conditional with Polymorphism`.

Framing: "Replace Type Code with Subclasses is primarily a scaffolding move that enables Replace Conditional with Polymorphism" (p. 182). Two impossibility cases: the code changes after object creation; the class is already subclassed for another reason → State/Strategy.

**Mechanics.** Self-encapsulate the type code; if it is passed to the constructor, `Replace Constructor with Factory Method` → for each value, create a subclass that redefines the code getter to return the value ("This looks messy, but it is a temporary measure until all case statements have been replaced") → compile and test after each value → remove the field from the superclass; declare the accessors `abstract` → compile and test.

**Example.** `Employee` with `ENGINEER/SALESMAN/MANAGER`, constructor taking `int type` → `private Employee(int type)` + `static Employee create(int type)`. `Engineer extends Employee` with `int getType() { return Employee.ENGINEER; }`; the factory dispatches. At the end, `getType()` is abstract and the factory contains a single `switch` (p. 183-184).

**Limit.** Code **must be immutable**; otherwise State/Strategy. Impossible if the class is already in another hierarchy. The `switch` does not disappear: it **moves** into the factory. "Of course this is the kind of switch statement I would prefer to avoid. But there is only one, and it is only used at creation" (p. 184). Next step not optional for the full gain: `Replace Conditional with Polymorphism`, then `Push Down Method/Field`.

---

### 15. Replace Type Code with State/Strategy — p. 184-188

**Situation.** "You have a type code that affects the behavior of a class, but you cannot use subclassing." → "Replace the type code with a state object."

**Motivation.** Same objective as Subclasses, but usable if the code **changes** during the object's lifetime or if subclassing is already taken. "State and strategy are very similar, so the refactoring is the same whichever you use, and it doesn't really matter" (p. 184). Guide: simplifying an algorithm with `Replace Conditional with Polymorphism` → strategy; moving state-specific data and thinking of the object as changing state → state.

**Mechanics.** Self-encapsulate the type code → create a class named after the type code's object → add one subclass per type code ("It is easier to add the subclasses all at once, rather than one at a time") → create an abstract query returning the type code, redefine it in each subclass → compile → create a state field in the old class → make the query delegate → make the setters assign an instance of the right subclass → compile and test.

**Example.** `Employee.payAmount()` does a `switch (_type)`. A manager can become an engineer: the code is **mutable**, so no subclasses of `Employee`. Creation of `abstract class EmployeeType { abstract int getTypeCode(); }` + `Engineer`, `Manager`, `Salesman`. Then `private EmployeeType _type;`, `getType() { return _type.getTypeCode(); }`, and `setType(int)` with a `switch` that instantiates the right subclass. Finally, moving the codes and creation into `EmployeeType` (`newType(int)`, constants) (p. 185-188).

**Limit.** The `switch` is not eliminated, it is **concentrated**: "Once I'm finished refactoring, it will be the only one anywhere in the code, and it will be executed only when the type is changed" (p. 187). Indirection cost: one state object per employee, one delegation per call. Add all subclasses at once. Migration of constants easy to forget. No discussion of serialization or sharing of state objects.

---

### 16. Replace Subclass with Fields — p. 188-191

**Situation.** "You have subclasses that vary only in methods that return constant data." → "Change the methods to superclass fields and eliminate the subclasses."

**Motivation.** A *constant method* [Beck] returns a hard-coded value; useful, but "a subclass that consists only of constant methods is not doing enough to be worth existing" (p. 188). Replacing it with superclass fields removes complexity.

**Mechanics.** `Replace Constructor with Factory Method` on the subclasses → if code references the subclasses, replace with the superclass → declare `final` fields for each constant method → superclass `protected` constructor initializing those fields → add/modify the subclasses' constructors to call it → compile and test → implement each constant method in the superclass, remove the method from the subclass → compile and test after each removal → `Inline Method` to fold the constructor into the factory → compile and test → delete the subclass → repeat.

**Example.** Abstract `Person` with `Male`/`Female` (`isMale()` → `true`/`false`, `getCode()` → `'M'`/`'F'`). `Person.createMale()` / `createFemale()`, replacement of `new Male()`; `private final boolean _isMale; private final char _code;` and `protected Person(boolean, char)`. The subclasses call `super(true, 'M')`, then the accessors migrate, the factory does `new Person(true, 'M')`, the classes are deleted (p. 189-191).

**Limit.** Applies only to subclasses **composed solely** of constant methods. Loss of type distinction: `Male`/`Female` are no longer types; any logic that tested the type will have to go through the fields. `final` forbids any later evolution. Empirical check: make the subclasses private to see whether any external access remains. Pace left to the practitioner: "I can do this one field and one subclass at a time or all in one go if I'm feeling lucky" (p. 191).

---

## Chapter 9 — Simplifying Conditional Expressions (p. 192-219)

### Framing (p. 192)

"Conditional logic has a way of getting tricky." The centerpiece is `Decompose Conditional`, which "separates the switching logic from the details of what happens". The others attack specific cases: multiple tests with the same effect, duplication in branches, control flags inherited from "one exit point", nested conditions, and above all replacing conditionals with polymorphism.

Acknowledged position on the single exit point: "I don't follow the rule about one exit point from a method." On polymorphism: "Polymorphism is better because the caller does not need to know about the conditional behavior, and it is thus easier to extend the conditions." Hence the rarity of `switch` in OO and their status as "prime candidates for Replace Conditional with Polymorphism".

---

### 17. Decompose Conditional — p. 192-193

**Situation.** "You have a complicated conditional (if-then-else) statement." → "Extract methods from the condition, then part, and else parts."

**Motivation.** Complex conditionals lengthen methods and blur the intention: "the code, both in the condition checks and in the actions, tells you what happens but can easily obscure why it happens" (p. 192). Decomposing highlights **what** you branch on and **why**.

**Mechanics.** Extract the condition into a method → extract the `then` branch → extract the `else` branch. Nested case: "If I find a nested conditional, I usually first look to see whether I should use Replace Nested Conditional with Guard Clauses. If that does not make sense, I decompose each of the conditionals" (p. 193).

**Example.** `if (date.before(SUMMER_START) || date.after(SUMMER_END)) charge = quantity * _winterRate + _winterServiceCharge; else charge = quantity * _summerRate;` becomes `if (notSummer(date)) charge = winterCharge(quantity); else charge = summerCharge(quantity);` (p. 193).

**Limit.** Multiplication of methods; answer through intention. "Even in this little case, reading notSummer(date) conveys a clearer message to me than does the original code." The value depends entirely on the **name** chosen. Do the extractions one by one, with compilation and test.

---

### 18. Consolidate Conditional Expression — p. 194-196

**Situation.** "You have a sequence of conditional tests with the same result." → "Combine them into a single conditional expression and extract it."

**Motivation.** Make visible that it is **a single** test, and prepare `Extract Method`. "Extracting a condition is one of the most useful things you can do to clarify your code. It replaces a statement of what you are doing with why you are doing it" (p. 194).

Symmetrical contraindication: "If you think the checks are really independent and shouldn't be thought of as a single check, don't do the refactoring. Your code already communicates your intention."

**Mechanics.** Check that no conditional has side effects — "If there are side effects, you won't be able to do this refactoring" → replace the sequence with a single conditional using logical operators → compile and test → consider `Extract Method` on the condition.

**Example (ors).** Three `if (...) return 0;` (`_seniority < 2`, `_monthsDisabled > 12`, `_isPartTime`) become `if ((_seniority < 2) || (_monthsDisabled > 12) || (_isPartTime)) return 0;`, then `if (isNotEligibleForDisability()) return 0;` (p. 195).

**Example (ands).** `if (onVacation()) if (lengthOfService() > 10) return 1; return 0.5;` becomes `return (onVacation() && lengthOfService() > 10) ? 1 : 0.5;` (p. 195-196).

**Limit.** **Short-circuit semantics**: combining with `||`/`&&` changes the order and the possibility of evaluation. The text only makes "no side effects" explicit; it does not discuss costly tests or tests likely to throw an exception. The result can be unreadable; hence `Extract Method`, presented as a complement. Cases mixing `and`, `or`, `not` are "messy".

---

### 19. Consolidate Duplicate Conditional Fragments — p. 196-197

**Situation.** "The same fragment of code is in all branches of a conditional expression." → "Move it outside of the expression."

**Motivation.** "This makes clearer what varies and what stays the same" (p. 196).

**Mechanics.** Identify the code executed the same way whatever the condition → code at the start: move it **before** the conditional → code at the end: **after** → code in the middle: check whether the code before or after modifies anything; if so, move it up or down to the ends, then apply 2 or 3 → more than one statement: extract into a method.

**Example.** `if (isSpecialDeal()) { total = price * 0.95; send(); } else { total = price * 0.98; send(); }` becomes the calculation in each branch, then `send();` after the conditional (p. 197). Exception variant: "If code is repeated after an exception-causing statement in the try block and all the catch blocks, I can move it to the final block" — that is, `finally`.

**Limit.** Moving changes the relative execution order: if the fragment can throw an exception, or if a branch exits via `return`/`break`, the transformation is no longer equivalent — not made explicit. The "in the middle" case is the only truly risky one, and its mechanics remain vague ("look to see"). For `finally`, the statement assumes execution there is equivalent.

---

### 20. Remove Control Flag — p. 197-201

**Situation.** "You have a variable that is acting as a control flag for a series of boolean expressions." → "Use a break or return instead."

**Motivation.** "Such control flags are more trouble than they are worth. They come from rules of structured programming that call for routines with one entry and one exit point" (p. 197). Fowler accepts the single entry point ("I agree with (and modern languages enforce) one entry point") but rejects the single exit, which "leads you to very convoluted conditionals with these awkward flags". Effect: "The real purpose of the conditional becomes so much more clear."

**Mechanics — break/continue variant.** Find the flag value that exits → replace the assignments with `break` or `continue` → compile and test after each replacement.

**Mechanics — extraction + return (without `break`).** Extract the logic into a method → find the exit value → replace the assignments with `return` → compile and test.

Preference: "Even in languages with a break or continue, I usually prefer use of an extraction and of a return. The return clearly signals that no more code in the method is executed" (p. 198).

**Example 1 (break).** `checkSecurity(String[] people)` with `boolean found`: each detection (`"Don"`, `"John"`) does `sendAlert(); found = true;`. Replace the `found = true` with `break`, one at a time, then remove the flag and the `if (! found)` (p. 198-199).

**Example 2 (return + result).** The flag becomes `String found` (`""`, `"Don"`, `"John"`) and also serves as the result. Extraction of `foundMiscreant(people)` returning the value; `checkSecurity` reduces to `String found = foundMiscreant(people); someLaterCode(found);` (p. 200-201).

**Limit.** **Flag carrying a result**: hard case, handled by keeping it or changing the signature. **Side effect**: the extracted version keeps `sendAlert()`, so "Of course this has the problem of a function with side effects. So I want to use Separate Query from Modifier" (p. 201). `break` only exits the innermost loop; neither nested loops nor labeled `break` are covered. Intermediate states are awkward (p. 199).

---

### 21. Replace Nested Conditional with Guard Clauses — p. 201-205

**Situation.** "A method has conditional behavior that does not make clear the normal path of execution." → "Use guard clauses for all the special cases."

**Motivation.** Two forms: both branches are normal behavior (→ `if/else`), or one branch is an unusual case (→ guard clause). "These kinds of conditionals have different intentions, and these intentions should come through in the code" (p. 202).

The central point is **emphasis**: "If you are using an if-then-else construct you are giving equal weight to the if leg and the else leg. This communicates to the reader that the legs are equally likely and important. Instead the guard clause says, "This is rare, and if it happens, do something and get out.""

On the single exit point: "One entry point is enforced by modern languages, and one exit point is really not a useful rule. Clarity is the key principle: if the method is clearer with one exit point, use one exit point; otherwise don't."

**Mechanics.** For each test, put in a guard clause (`return` or exception) → compile and test after each guard → if all guards give the same result, `Consolidate Conditional Expressions`.

**Example.** `getPayAmount()` nested on `_isDead`, `_isSeparated`, `_isRetired` with a `result` variable. Guards introduced one by one, from top to bottom, then "By this point the result temp isn't pulling its weight so I nuke it": four `if (...) return ...;` and one `return normalPayAmount();` (p. 203).

**Example (condition inversion, after Joshua Kerievsky).** `getAdjustedCapital()` with two nested `if`s: `if (_capital <= 0.0) return result;`, then `if (!(_intRate > 0.0 && _duration > 0.0)) return result;`, simplified to `if (_intRate <= 0.0 || _duration <= 0.0) return result;` because "Leaving nots in a conditional like that twists my mind around at a painful angle" (p. 204).

**Limit.** Applies to **unusual cases**, not symmetrical branches. Return values are often literals: prefer an explicit value, and consider `Replace Magic Number with Symbolic Constant`. Inversion produces negations to simplify. The example does not discuss side effects before the guards.

---

### 22. Replace Conditional with Polymorphism — p. 205-209

**Situation.** "You have a conditional that chooses different behavior depending on the type of an object." → "Move each leg of the conditional to an overriding method in a subclass. Make the original method abstract."

**Motivation.** "The essence of polymorphsim is that it allows you to avoid writing an explicit conditional when you have objects whose behavior varies depending on their types" (p. 205). Main gain: "The biggest gain occurs when this same set of conditions appears in many places in the program." Adding a type = adding a subclass, without touching clients; "Clients of the class don't need to know about the subclasses, which reduces the dependencies in your system and makes it easier to update" (p. 206).

**Prerequisites.** Build the hierarchy: `Replace Type Code with Subclasses` (simplest) or `Replace Type Code with State/Strategy` (if the code changes or the class is already subclassed). "Remember that if several case statements are switching on the same type code, you only need to create one inheritance structure for that type code" (p. 206).

**Mechanics.** If the conditional is part of a larger method, split it with `Extract Method` → if necessary, `Move Method` to put it at the top of the hierarchy → choose a subclass, create a method that redefines the conditional method, copy the branch there and adapt it ("You may need to make some private members of the superclass protected") → compile and test → delete the copied branch from the conditional → compile and test → repeat for each branch → make the superclass method `abstract`.

**Example.** After State/Strategy, `Employee.payAmount()` does a `switch (getType())`. Move into `EmployeeType`: `int payAmount(Employee emp)` with a `switch (getTypeCode())`, because "Because I need data from the employee, I need to pass in the employee as an argument" (p. 208). `Employee.payAmount()` delegates: `return _type.payAmount(this);`. Then one branch at a time in `Engineer`, `Salesman`, `Manager`. Trick: "Because I'm paranoid, I sometimes put a trap in the case statement" — `throw new RuntimeException("Should be being overridden")` in the already-migrated branch (p. 209). Finally `abstract int payAmount(Employee emp);`.

**Limit.** Depends on a pre-existing or to-be-created hierarchy: not a standalone refactoring, it is the second stage. The moved method must receive the host object if it needs its data. Turning `private` members into `protected` widens encapsulation. If the type code is mutable, State/Strategy with indirection cost. The `switch` may remain in the factory. Branch-by-branch procedure: "rather like the way small boys kill insects—I remove one leg at a time" (p. 208).

---

### 23. Introduce Null Object — p. 209-216

**Situation.** "You have repeated checks for a null value." → "Replace the null value with a null object."

**Motivation.** "The essence of polymorphism is that instead of asking an object what type it is and then invoking some behavior based on the answer, you just invoke the behavior" (p. 210). The less intuitive case is the null field.

Ron Jeffries' account (p. 210-211): the pattern is born from duplicated presence checks before sending a message. Uses: displaying objects with many optional fields, a dummy Gemstone session, a "missing bin" behaving like an empty bin. Counterintuitive point: "An interesting characteristic of using null objects is that things almost never blow up. Because the null object responds to all the same messages as a real one, the system generally behaves normally. This can sometimes make it difficult to detect or find a problem, because nothing ever breaks" (p. 211).

Implementation rule: "Remember, null objects are always constant: nothing about them ever changes. Accordingly, we implement them using the Singleton pattern."

**Mechanics.** Create a subclass of the source class playing the null version; create an `isNull` operation (`false` on the source, `true` on the null one); variants: explicitly nullable interface, or testing interface → compile → find all places that can return `null` and make them return the null object → find all `== null` comparisons and replace them with `isNull()`; "A few assertions that check for null in places where you should no longer see it can be useful" → compile and test → spot cases where the client invokes an operation if non-null and does something else if null → redefine the operation in the null class with the alternative behavior → delete the test, compile and test.

**Example.** `Site.getCustomer()` can return `null`. Three fragments test `customer == null` (billing plan, name `"occupant"`, weeks delinquent). Creation of `NullCustomer extends Customer` with `isNull() { return true; }`, `Customer.isNull() { return false; }` and a `protected Customer() {}` constructor. Then `Site.getCustomer()` returns `Customer.newNull()` if the field is null, and clients test `customer.isNull()`. Then the gain: `NullCustomer.getName()` returns `"occupant"`, so the ternary disappears; same for `setPlan` (empty setter) and `getHistory()` returning a `NullPaymentHistory` whose `getWeeksDelinquentInLastYear()` returns `0` (p. 212-216).

**Limit.** Step 4 explicitly costly: "There's no doubt that this is the trickiest part of this refactoring. [...] It is hard to break this process into small steps. [...] this is still a messy step" (p. 214). Hiding bugs: the system "never breaks"; countermeasure: residual non-nullness assertion. Move behavior only if "most clients want the same response. Notice that I said most not all" (p. 215). Cascading null objects: "You often find that null objects return other null objects" — each level must be provided. `isNull()` pollutes the interface; "testing interface" variant (`aCustomer instanceof Null`): "I normally run away screaming from the instanceof operator, but in this case it is okay to use it." Broader pattern: *special case* (`UnknownCustomer`, `NoCustomer`), like `NaN`/infinity (p. 216).

---

### 24. Introduce Assertion — p. 216-219

**Situation.** "A section of code assumes something about the state of the program." → "Make the assumption explicit with an assertion."

**Motivation.** Much code works only under certain conditions (square root of a positive number; at least one field filled among several). These assumptions are implicit, sometimes in a comment. "A better technique is to make the assumption explicit by writing an assertion" (p. 217).

Definition and status: "An assertion is a conditional statement that is assumed to be always true. Failure of an assertion indicates programmer error. As such, assertion failures should always result in unchecked exceptions. Assertions should never be used by other parts of the system. Indeed assertions usually are removed for production code."

Dual role: communication (document the assumptions) and debugging (catch the bug near its source). "I've noticed the debugging help is less important when I write self-testing code, but I still appreciate the value of assertions in communciation."

**Mechanics.** "Because assertions should not affect the running of a system, adding one is always behavior preserving." When a condition is supposed to be true, add an assertion stating it; have an `Assert` class available. No other numbered step: the essentials consist of warnings.

**Warnings (p. 217-218).**
- "Beware of overusing assertions. Don't use assertions to check everything that you think is true for a section of code. Use assertions only to check things that need to be true."
- "Overusing assertions can lead to duplicate logic that is awkward to maintain."
- "If the code works without the assertion, the assertion is confusing rather than helpful and may hinder modification in the future."
- "Always ask whether the code still works if an assertion fails. If the code does work, remove the assertion."
- "Beware of duplicate code in assertions. [...] Use Extract Method liberally to get rid of the duplication."

**Example.** `Employee.getExpenseLimit()` returns `_expenseLimit` or `_primaryProject.getMemberExpenseLimit()`, with the implicit assumption that at least one of the two exists. Adding `Assert.isTrue(_expenseLimit != NULL_EXPENSE || _primaryProject != null);` before the calculation. "This assertion does not change any aspect of the behavior of the program. Either way, if the condition is not true, I get a runtime exception" (p. 218) — either an NPE or the exception from `Assert.isTrue`; the assertion brings the error closer to its cause and documents the contract.

**Limit.** **No native support in Java at the time**: "One of the complications of assertions in Java is that there is no simple mechanism to putting them in." Assertions should be easily removable. Evaluation problem: "any expression inside the assertion parameters executes whatever happens" (p. 218). Workarounds: `Assert.isTrue(Assert.ON && (...))` or `if (Assert.ON) Assert.isTrue(...)`; if `Assert.ON` is a constant, the compiler eliminates dead code. These workarounds are painful: "many programmers prefer the simpler use of Assert and then use a filter to remove any line that uses assert at production time (using perl or the like)" — with the associated risk. Assertions do not replace validation of user input: they note a programmer error, not an operational one. Suggested API: `isTrue`, `equals`, `shouldNeverReachHere`.

---

## Notes on chapters 8 and 9

- Dead end: `Replace Type Code with Class` does not replace a `switch` (p. 177); Subclasses fails if the code is mutable (p. 181-182); State/Strategy moves the `switch` into the factory and the setter (p. 187).
- Dead end: `Introduce Null Object` makes bugs silent ("nothing ever breaks") and requires cascading null objects (p. 211, 216).
- Dead end: `Replace Record with Data Class` has neither example nor behavior; it is only an entry point (p. 176).
- Recurring cost: state objects, collection views, wrappers, and null objects add indirection and classes.
- Text errors: `customer` instead of `arg` (p. 143), `biwise` (p. 150), `isNotEligable` (p. 195), `polymorphsim` (p. 205).
