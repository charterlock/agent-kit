# Catalog III — simplifying calls, dealing with generalization

Source: chapters 10 and 11 (p. 220-292). Names remain in English; page numbers are those of the file.

---

## Chapter 10 — Making Method Calls Simpler (p. 220-258)

### Framing (p. 220)

"Objects are all about interfaces." Designing interfaces that are easy to understand and to use is "a key skill in developing good object-oriented software" (p. 220).

The simplest lever is the name: "Often the simplest and most important thing you can do is to change the name of a method." The book does not devote a separate entry to renaming variables and classes: they are "fairly simple text replacements" (p. 220).

Long parameter lists are designated as a smell of developers coming from other environments: "Objects allow you to keep parameter lists short" (p. 220). Four refactorings shorten them (`Preserve Whole Object`, `Introduce Parameter Object`, `Replace Parameter with Method`, `Replace Parameter with Explicit Methods`); `Parameterize Method` does the opposite.

**Warning from Doug Lea, cited p. 220**: these refactorings are risky in concurrent programming, where long lists are often used to pass immutable values. "Usually you can replace long parameter lists with immutable objects, but otherwise you need to be cautious about this group of refactorings."

Three other topics in the chapter:

- clearly separating methods that change state (*modifiers*) from those that query it (*queries*) — "I don't know how many times I've got myself into trouble" (p. 220) — hence `Separate Query from Modifier`;
- "Good interfaces show only what they have to and no more": hide data, but also methods (`Hide Method`, `Remove Setting Method`); making them temporarily visible during a refactoring is normal;
- constructors are "a particularly awkward feature of Java and C++" (p. 220) because they force you to know the class to instantiate → `Replace Constructor with Factory Method`; downcasting is "another bane of the Java programmer's life" → `Encapsulate Downcast`; finally error codes → `Replace Error Code with Exception`, but "sometimes exceptions aren't the right answer" (p. 220) → `Replace Exception with Test`.

---

### 1. Rename Method — p. 221-222

**Situation.** "The name of a method does not reveal its purpose." Change the name.

**Motivation.** Small factored methods force you to find out what each one does; the remedy is the name: "Methods should be named in a way that communicates their intention." Recipe: write the comment you would put, then make it the name. Good names do not come at the first try; the temptation to keep a bad name is attributed to "the evil demon Obfuscatis": "If you see a badly named method, it is imperative that you change it." "Remember your code is for a human first and a computer second." The reasoning applies to the whole signature: reorder parameters if needed (p. 222).

**Mechanics.**
1. Check whether the signature is implemented by a superclass or a subclass; if so, repeat for each implementation.
2. Declare the new method with the new name, copy the body there, adapt it.
3. Compile.
4. Have the old method's body call the new one — "If you only have a few references, you can reasonably skip this step."
5. Compile and test.
6. Switch all references, test after each change.
7. Delete the old method; if it is in the interface, keep it and mark it `deprecated`.
8. Compile and test.

**Example.** `getTelephoneNumber()` renamed `getOfficeTelephoneNumber()`: the old method delegates to the new name first, callers switch one by one, then the old one disappears. "The procedure is the same if I need to add or remove a parameter." (p. 222)

**Limit.** The transition method is temporary debt. If the API is published, the renaming is never complete. Global renaming in one step is a bet on the test suite: "If my tests throw a wobbly", the book backs off and redoes it "the slow way" (p. 222). No provision for dynamic or reflective calls.

---

### 2. Add Parameter — p. 222-223

**Situation.** "A method needs more information from its caller."

**Motivation.** Common refactoring, but most of the text is **against** it: "Actually most of what I have to say is motivation against doing this refactoring" (p. 222). Alternatives are preferred because they do not lengthen lists: "Long parameter lists smell bad because they are hard to remember and often involve data clumps" (p. 223).

Four questions before adding: can the information be requested from an existing parameter, or a method added to it? should the behavior be on the object that holds the information? should `Introduce Parameter Object` be used? "I'm not saying that you should never add parameters; I do it frequently, but you need to be aware of the alternatives" (p. 223).

**Mechanics.** Same as `Rename Method`. "If you need to add more than one parameter, it is easier to add them at the same time." During the transition, the old method calls the new one with a dummy value: "usually you use null for object parameter and a clearly odd value for built-in types" — for numbers, avoid zero so as to spot the case (p. 223).

**Example.** None: the procedure is that of `Rename Method` with one more parameter.

**Limit.** Lengthening of lists, hard to remember, data clumps. Dummy values make the code temporarily wrong if a test does not cover the path. Under concurrency, prefer immutable objects (Doug Lea warning, p. 220).

---

### 3. Remove Parameter — p. 223-225

**Situation.** "A parameter is no longer used by the method body."

**Motivation.** Developers gladly add parameters but are reluctant to remove them: "After all, a spurious parameter doesn't cause any problems, and you might need it again later." Answer: "This is the demon Obfuscatis speaking; purge him from your soul!" A parameter means necessary information: "A parameter indicates information that is needed; different values make a difference" (p. 224). Leaving it forces callers to choose an arbitrary value.

**Case to watch.** Polymorphic method where another implementation uses the parameter: "In this case you shouldn't remove the parameter." Option: a separate method without the parameter, but only if callers know they are handling a given subclass; otherwise "the callers should be left in blissful ignorance" (p. 224).

**Mechanics.** Mirror of `Rename Method`: first check whether the class or superclass uses the parameter — "If it does, don't do this refactoring" — then a new method without the parameter, temporary delegation, callers switched, deletion. Removing several parameters at once is simpler. Author's note: "Because I'm pretty comfortable with adding and removing parameters, I often do a batch in one go" (p. 225).

**Example.** No dedicated example.

**Limit.** Clear block on polymorphic hierarchies; inspection of the whole hierarchy is necessary. Batch handling is safe only if tests cover the callers.

---

### 4. Separate Query from Modifier — p. 225-228

**Situation.** "You have a method that returns a value but also changes the state of an object." Create a query and a modifier.

**Motivation.** A function that returns a value with no observable side effect is "a very valuable thing": you can call it as many times as you like, move it around. Hence the rule: "any method that returns a value should not have observable side effects" (p. 225). Some make it an absolute rule [Meyer]; Fowler is not "100 percent pure" but usually follows it.

**Decisive nuance.** "observable side effects". Caching a query's result modifies internal state without being observable: "Any sequence of queries will always return the same results for each query" (p. 225).

**Mechanics.**
1. Create a query that returns the same value as the original method — look at what is returned, and if it is a temp, where it is assigned.
2. Make the original method return the query's result (each `return` becomes `return newQuery()`).
3. Compile and test.
4. For each call: call the modifier, then the query; compile and test after each call site.
5. Give the original method a `void` return type and delete the `return`s.

**Example.** `foundMiscreant(people)` alerts and returns `"Don"`/`"John"`/`""`. After separation, `checkSecurity` does `foundMiscreant(people); String found = foundPerson(people);` and the modifier is simplified with `Substitute Algorithm` to `if (! foundPerson(people).equals("")) sendAlert();` (p. 228).

**Concurrency (p. 228).** The atomic test-and-set idiom remains necessary. Solution retained after discussion with Doug Lea: **keep a third method**, synchronized, that calls the separate query and modifier; if the latter are not synchronized, restrict their visibility to package or `private`. "That way you have a safe, synchronized operation decomposed into two easier-to-understand methods."

**Limit.** Temporary duplication of the calculation. Double call on the client side: two traversals, hence cost and risk of inconsistency if the state changes in between. Under concurrency, separation alone breaks the test-and-set idiom.

---

### 5. Parameterize Method — p. 228-230

**Situation.** "Several methods do similar things but with different values contained in the method body."

**Motivation.** A parameterized method "removes duplicate code and increases flexibility": other variations are obtained by adding parameters (p. 228).

**Mechanics.** Create the parameterized method → compile → replace one old method with a call → compile and test → repeat, testing after each one. If only part is parameterizable: `Extract Method` first, then parameterize that method (p. 229).

**Example.** `tenPercentRaise()` / `fivePercentRaise()` become `raise(double factor)`. Less obvious case, tiered billing:

```java
double result = usageInRange(0, 100) * 0.03;
result += usageInRange(100, 200) * 0.05;
result += usageInRange(200, Integer.MAX_VALUE) * 0.07;
```

"The trick is to spot code that is repetitive on the basis of a few values that can be passed in as parameters" (p. 230).

**Limit.** Choosing the parameter is a design choice: badly parameterized, it makes the interface more obscure than a set of named methods — hence the inverse refactoring. On a fragment only, it requires an `Extract Method` step. No discussion of polymorphic cases.

---

### 6. Replace Parameter with Explicit Methods — p. 230-232

**Situation.** "You have a method that runs different code depending on the values of an enumerated parameter."

**Motivation.** "The reverse of Parameterize Method" (p. 230). Advantages: removal of the conditional, compile-time checking, clearer interface — with a parameter, the user must guess a valid value, "often poorly documented". Clarity alone sometimes suffices without type checking: "Switch.beOn() is a lot clearer than Switch.setState(true), even when all you are doing is setting an internal boolean field."

**Refrain.** "You shouldn't use Replace Parameter with Explicit Methods when the parameter values are likely to change a lot" (p. 231). If all you do is assign a field, a setter suffices; if conditional behavior is needed, see `Replace Conditional with Polymorphism`.

**Mechanics.** Create one method per value → call the right method in each branch of the conditional → compile and test after each branch → migrate callers → compile and test → delete the conditional method.

**Example.** The factory `create(int type)` with a `switch` becomes `createEngineer()`, `createSalesman()`, `createManager()`, the `switch` being emptied branch by branch. Here `Replace Conditional with Polymorphism` is impossible: "Because this is a factory method, I can't use Replace Conditional with Polymorphism, because I haven't created the object yet" (p. 231).

**Limit.** Adding a value requires adding a method and touching all sites: that is the acknowledged loss of flexibility. Unsuitable for volatile values. On a factory, it freezes the list of subclasses.

---

### 7. Preserve Whole Object — p. 232-235

**Situation.** "You are getting several values from an object and passing these values as parameters in a method call." Send the whole object.

**Motivation.** If the callee needs one more value tomorrow, all calls must be found again; passing the object avoids that: "The called object then can ask for whatever it wants from the whole object" (p. 233). Secondary benefits: readability, shorter lists, less duplication.

**Acknowledged cost, decisive criterion.** "Passing in the required object causes a dependency between the required object and the called object. If this is going to mess up your dependency structure, don't use Preserve Whole Object" (p. 233). The argument "only one field, so pass the value" is rejected: "One value and one object amount to the same thing when you pass them in"; "The driving force is the dependency issue."

**Signal.** If the callee uses many values of the object, the method should perhaps be on that object → consider `Move Method`. If the object does not exist → `Introduce Parameter Object`. If the caller passes its own values, passing `this` is possible if getters exist and the dependency is acceptable (p. 233).

**Mechanics.** Add the object parameter → compile and test → determine which parameters can be obtained from the object → for each: replace its references with a call on the object, delete the parameter, compile and test → delete from the caller the calculation code that has become useless, "Unless, of course, the code is using these parameters somewhere else" (p. 234).

**Example.** `Room.withinPlan` extracts `low`/`high` from `daysTempRange()` to pass them to `HeatingPlan.withinRange(int, int)`; becomes `plan.withinRange(daysTempRange())` with `withinRange(TempRange roomRange)`. The book then pushes behavior into the object: `_range.includes(roomRange)`, then `TempRange.includes(TempRange arg)` — "Using whole objects this way soon leads you to realize that you can usefully move behavior into the whole object" (p. 235).

**Limit.** The new coupling is the only real criterion. The printed example is inconsistent: after the announcement of the deletion, the `low`/`high` temporaries remain (editing artifact, p. 235).

---

### 8. Replace Parameter with Method — p. 235-238

**Situation.** "An object invokes a method, then passes the result as a parameter for a method. The receiver can also invoke this method."

**Motivation.** "If a method can get a value that is passed in as parameter by another means, it should" (p. 236): long lists are hard to understand.

**Conditions.** The object calls itself, and the parameter calculation references no parameter of the calling method — otherwise extract the calculation into a method. Also applies to a call to another object that has a reference to the caller. **Impossible** if the calculation depends on a parameter of the caller, "because that parameter may change with each call", or if the receiver has no reference to the sender and you do not want to give it one.

**Parameter "for later".** Remove it anyway: "Deal with the parameterization when you need it; you may find out that you don't have the right parameter anyway." Exception: if the interface change is very expensive (long build, embedded code). "Stable interfaces are good, but freezing a poor interface is a problem" (p. 236).

**Mechanics.** Extract the calculation into a method if necessary → replace references to the parameter with calls, compile and test after each replacement → apply `Remove Parameter`.

**Example.** `getPrice()` calculates `basePrice` and `discountLevel` then calls `discountedPrice(basePrice, discountLevel)`. Extraction of `getDiscountLevel()` and `getBasePrice()`, substitution, `Remove Parameter`, then `Inline Method`: `discountedPrice()` disappears, `getPrice()` branches directly on `getDiscountLevel()` (p. 236-238).

**Limit.** Recreates a coupling: the receiver must reach the sender or the data holder. Forbidden if the calculation depends on a variable parameter. May multiply repeated calls to the calculation. The printed formula (`discountLevel == 2 → basePrice * 0.1`) is not justified: do not copy it as a business rule.

---

### 9. Introduce Parameter Object — p. 238-242

**Situation.** "You have a group of parameters that naturally go together."

**Motivation.** A group of parameters that travel together is a **data clump**. The object reduces list size, standardizes accessors, and makes it possible to move behavior there: "By moving this behavior into the new object, you can remove a lot of duplicated code" (p. 238). Frequent signal: start/end pairs describing a range (the author refers to the *range* pattern [Fowler, AP], p. 240).

**Mechanics.**
1. Create the group class — "Make the class immutable."
2. Compile.
3. `Add Parameter` for the data clump, with `null` at all callers; if there are many callers, keep the old signature calling the new one and migrate one by one.
4. Remove each parameter of the group from the signature, adapting callers and body.
5. Compile and test after each removal.
6. Look for movable behavior in the new object (`Move Method`, or `Extract Method` then `Move Method`).

**Example.** `Account.getFlowBetween(Date start, Date end)` becomes `getFlowBetween(DateRange range)` with an immutable `DateRange` class (`_start`, `_end` `final`). Then the membership test migrates: `range.includes(each.getDate())` and `DateRange.includes(Date arg)` (p. 242).

**Limit.** One more class. Immutability is insisted upon: "This is a wise move to avoid aliasing bugs"; it mimics Java's pass-by-value, "so this is the right assumption for this refactoring" (p. 240). The `null` step temporarily makes the signature misleading. Without moving behavior, you only have a data container. Nothing on `equals`, serialization, or performance.

---

### 10. Remove Setting Method — p. 242-245

**Situation.** "A field should be set at creation time and never altered." Delete the setter.

**Motivation.** "Providing a setting method indicates that a field may be changed" (p. 242). If the field must not change: no setter and a `final` field — "That way your intention is clear and you often remove the very possibility that the field will change." Targets blind use of indirect variable access [Beck], including setters called from the constructor: "I guess there is an argument for consistency but not compared with the confusion that the setting method will cause later on."

**Mechanics.**
1. Compile and test.
2. Check that the setter is called only in the constructor, or in a method it calls.
3. Have the constructor access the variables directly. Impossible if a subclass assigns private fields of the superclass: then provide a protected method (ideally a constructor) — "Whatever you do, don't give the superclass method a name that will confuse it with a setting method" (p. 243).
4. Compile and test.
5. Delete the setter, make the field `final`.
6. Compile.

**Example.** `Account` with `private String _id; Account(String id) { setId(id); }` becomes `private final String _id; Account(String id) { _id = id; }`. Variants: calculation on the argument (`_id = "ZZ" + arg`), `super(id)` constructor, collection replaced by `add`/`remove` (see `Encapsulate Collection`).

**Limit.** Assumes a field truly immutable after construction; a single legitimate use elsewhere makes the procedure fail. The protected-method workaround keeps an opening for writes. Requires revisiting subclasses — a case acknowledged as "awkward" (p. 244).

---

### 11. Hide Method — p. 245-246

**Situation.** "A method is not used by any other class." Make it private.

**Motivation.** Making something more visible is easy to spot; "It is somewhat more difficult to tell when a method is too visible" (p. 245). Ideally a tool checks it; otherwise, regular review. Common case: hiding getters and setters as the class gains behavior, especially starting from a simple data holder — "If you make a getting or setting method private and you are using direct variable access, you can remove the method."

**Mechanics.**
1. Look for opportunities regularly: lint-type tool, manual checks, verification each time an external call is deleted; look especially at setters.
2. Make each method as private as possible.
3. Compile in batches of changes: "The compiler checks this naturally, so you don't need to compile with each change. If one goes wrong, it is easy to spot" (p. 246).

**Example.** None.

**Limit.** Deliberately minimal procedure, with no dedicated test: it relies on the compiler and review. Untreated risk: callers outside the compiled code (reflection, tests, external clients). "Package" visibility is not discussed.

---

### 12. Replace Constructor with Factory Method — p. 246-249

**Situation.** "You want to do more than simple construction when you create an object."

**Motivation.** Main motivation: replacing a type code with subclasses. "However, constructors can only return an instance of the object that is asked for" (p. 246) — hence the factory [Gang of Four]. Also useful when the constructor is too limited: indispensable for `Change Value to Reference`; allows signaling creation behavior beyond the number and type of parameters.

**Mechanics.** Create a factory method that calls the constructor → replace all calls to the constructor → compile and test after each replacement → declare the constructor private → compile.

**Example.** `Employee(int type)` with constants becomes `static Employee create(int type)` + private constructor; after `Replace Type Code with Subclasses`, the factory hides the subclasses behind a `switch`.

**Variant `String` / `Class.forName` (p. 247-248).** Advantages: no more `switch` to update. Disadvantages: "The approach, however, lacks compile time checking: a spelling mistake leads to a runtime error"; "Another reason to be wary of Class.forName is that it exposes subclass names to clients." Trade-off: "It's a trade-off between flexibility and type safety."

**Explicit-methods variant (p. 249).** `Person.createMale()`, `Person.createFemale()`: "This leaves the superclass knowing about the subclasses." Avoiding that coupling would require a more complex scheme (*product trader* [Bäumer and Riehle]) — "Most of the time, however, that complexity isn't needed."

**Limit.** A central `switch` to maintain with each new subclass ("I tend toward forgetfulness", p. 247). `Class.forName`: loss of compile-time checking, exposed names, runtime errors. Explicit methods: the superclass knows its subclasses. Do not apply `Inline Method` to the factory, precisely so as not to re-expose the names (p. 248).

---

### 13. Encapsulate Downcast — p. 249-251

**Situation.** "A method returns an object that needs to be downcasted by its callers." Move the downcast into the method.

**Motivation.** "Downcasting is one of the most annoying things you have to do with strongly typed OO languages" (p. 249): you tell the compiler what it should deduce. Prevalent in Java without templates, on every extraction of an object from a collection. "Downcasting may be a necessary evil, but you should do it as little as possible"; if the real type is more specialized than the signature, "you should always provide them with the most specific type you can" (p. 250).

Typical case: methods returning an iterator or a collection. "Look instead to see what people are using the iterator for and provide the method for that."

**Mechanics.** Spot the downcasted results (often collections and iterators) → move the downcast into the method; for collections, `Encapsulate Collection`.

**Example.** `Object lastReading() { return readings.lastElement(); }` becomes `Reading lastReading() { return (Reading) readings.lastElement(); }`; the caller no longer casts.

**Limit.** Two steps, with no fallback procedure. "Altering a method to return a subclass alters the signature of the method but does not break existing code because the compiler knows it can substitute a subclass for the superclass" (p. 251) — "Of course you should ensure that the subclass does not do anything that breaks the contract of the superclass." Assumes the real type is always the announced subtype; otherwise the cast fails at runtime (not discussed).

---

### 14. Replace Error Code with Exception — p. 251-255

**Situation.** "A method returns a special code to indicate an error."

**Motivation.** Stopping the program with an error code is "the software equivalent of committing suicide because you miss a flight" (p. 251); defensible if the crash costs little and the user is tolerant. The real problem: "the part of a program that spots an error isn't always the part that can figure out what to do about it." Exceptions "clearly separate normal processing from error processing", hence make the program more comprehensible.

**Mechanics.**
1. Decide *checked* or *unchecked*: "If the caller is responsible for testing the condition before calling, make the exception unchecked" (p. 251); if checked, create or reuse an exception.
2. Find and adapt all callers: if unchecked, add the test before the call; if checked, call inside a `try`.
3. Change the signature.

**Gradual variant** if there are too many callers: a new method that throws the exception → the old one delegates → compile and test → switch callers one by one → delete the old one.

**Example.** `withdraw` returning `-1` or `0`. In the *unchecked* version, the caller tests `canWithdraw` beforehand; the method throws `IllegalArgumentException("Amount too large")`, then becomes an assertion: `Assert.isTrue("amount too large", amount > _balance)`. In the *checked* version: `BalanceException extends Exception`, callers in `try/catch`, signature `throws BalanceException`. The book acknowledges the difficulty: "The awkward thing about this procedure is that I have to change all the callers and the called routine in one go. Otherwise the compiler spanks us" (p. 254) — hence the intermediate `newWithdraw` method, then `Rename Method`.

**Limit.** *Checked*/*unchecked* is a **responsibility** choice: "If testing the balance is the caller's responsibility, it is a programming error to call withdraw with an amount greater than the balance" (p. 252). When checked, all callers change at once. When unchecked, the check moves to the caller: forgetting it becomes a runtime exception.

---

### 15. Replace Exception with Test — p. 255-258

**Situation.** "You are throwing a checked exception on a condition the caller could have checked first."

**Motivation.** Exceptions are progress, "Like so many pleasures, exceptions can be used to excess" (p. 255). "Exceptions should be used for exceptional behavior—behavior that is an unexpected error. They should not act as a substitute for conditional tests."

**Mechanics.**
1. Put a test upstream and copy the `catch` code into the `if` branch.
2. Add an assertion in the `catch` to know whether it is executed.
3. Compile and test.
4. Delete the `catch` and the `try` if there is no other `catch`.
5. Compile and test.

**Example.** `getResource()` catches `EmptyStackException` to create a resource. "In this case running out of resources is not an unexpected occurrence, so I should not use an exception" (p. 256). Adding the test `if (_available.isEmpty())`, `Assert.shouldNeverReachHere(...)` in the `catch`, deleting the `try`, cleaning up with `Consolidate Duplicate Conditional Fragments` (p. 258).

**Limit.** Assumes the upstream test is reliable and equivalent; the assertion serves to detect the contrary. Inapplicable if the condition cannot be foreseen by the caller. Deleting the temporary assertion is not described. The cost of the repeated test before each call is not discussed.

---

## Chapter 11 — Dealing with Generalization (p. 259-292)

### Framing (p. 259)

Generalization refactorings mostly move methods around a hierarchy: `Pull Up Field`/`Pull Up Method` move up, `Push Down Method`/`Push Down Field` move down. "Constructors are a little bit more awkward to pull up" → `Pull Up Constructor Body`; "Rather than pushing down a constructor, it is often useful to use Replace Constructor with Factory Method."

`Form Template Method` separates, within a common skeleton, what varies from what is identical. `Extract Subclass`, `Extract Superclass`, and `Extract Interface` create; `Collapse Hierarchy` deletes. Finally: "Sometimes you find that inheritance is not the best way of handling a situation and that you need delegation instead" → `Replace Inheritance with Delegation`, and the reverse also exists.

---

### 16. Pull Up Field — p. 259-260

**Situation.** "Two subclasses have the same field."

**Motivation.** Subclasses developed independently or merged by refactoring duplicate traits, including fields; names may differ. "The only way to determine what is going on is to look at the fields and see how they are used by other methods" (p. 259). Similar use → generalize. Double gain: removal of the duplicate declaration and the possibility of pulling up the behavior that uses it.

**Mechanics.** Inspect all uses of the candidate fields to check that they are used the same way → rename if needed with the desired name in the superclass → compile and test → create the field in the superclass (make it `protected` if subclasses must access it) → delete the fields from the subclasses → compile and test → consider `Self Encapsulate Field`.

**Example.** None.

**Limit.** "used in the same way" is a judgment, not an automatic test; divergent use produces a misleading common field. Making it `protected` widens visibility: presented as a consequence, not a cost. Fields of different types not covered.

---

### 17. Pull Up Method — p. 260-262

**Situation.** "You have methods with identical results on subclasses."

**Motivation.** "Eliminating duplicate behavior is important": two duplicated methods "are nothing more than a breeding ground for bugs in the future", because a change may be made on only one side. "Usually it is difficult to find the duplicates" (p. 260).

Simplest case: identical bodies. Otherwise, look for differences: "often they show up behavior that I forgot to test for." On refactoring and letting tests speak: "You could just do the refactoring and see if the tests croak, but that puts a lot of reliance on your tests."

**Main difficulty.** The body may reference traits present only in the subclass. If it is a method, generalize it or create an abstract method in the superclass; it may be necessary to change a signature or create a delegating method.

**Mechanics.** Inspect the methods (if they look identical without being so, `Substitute Algorithm` on one to make them identical) → align the signatures → create the method in the superclass, copy a body there, adjust, compile (declare abstract any method called and absent from the superclass; `Pull Up Field` or `Self Encapsulate Field` + abstract getter for a field) → delete the method from one subclass → compile and test → continue until only the superclass one remains → examine callers to see whether a required type can become the superclass.

**Example.** `createBill(Date)` identical in two client subclasses, but `chargeFor` differs: declare `abstract double chargeFor(Date start, Date end)` in `Customer`, then pull up `createBill`, deleting it from one subclass, compiling and testing, then from the other (p. 262).

**Limit.** Depends on the real identity of the bodies; `Substitute Algorithm` may subtly change behavior. The superclass becomes more abstract, hence harder to instantiate. The book relies heavily on tests. The final state is not printed: page 262 stops after the deletion.

---

### 18. Pull Up Constructor Body — p. 263-265

**Situation.** "You have constructors on subclasses with mostly identical bodies."

**Motivation.** "Constructors are tricky things" (p. 263): they are not normal methods, the possibilities are more restricted. The reflex — extract common behavior then pull it up — hits this: "You can't use Pull Up Method here, because you can't inherit constructors (don't you just hate that?)." If the refactoring becomes complex: consider `Replace Constructor with Factory Method`.

**Mechanics.** Define a superclass constructor → move the common code from the beginning of the subclass there (it may be all the code; try to put the common part at the beginning) → call `super(...)` as the first statement → compile and test; if some common code remains later, `Extract Method` then `Pull Up Method`.

**Example.** `Manager(String name, String id, int grade)` assigning `_name`, `_id`, `_grade` becomes `super(name, id); _grade = grade;` with a `protected Employee(String name, String id)` constructor. Variant: `if (isPriviliged()) assignCar();` cannot migrate because `grade` must be assigned first — extraction of `initialize()` then pull up (p. 265).

**Limit.** Ordering constraint: `super(...)` must be the first statement; any late common code requires a separate `initialize` method. The superclass constructor must often be `protected`. Constructors are not polymorphic.

---

### 19. Push Down Method — p. 266

**Situation.** "Behavior on a superclass is relevant only for some of its subclasses."

**Motivation.** Inverse of `Pull Up Method`; used when the behavior makes sense only in a subclass, often after `Extract Subclass`. The text prints "Pull Down Method is the opposite of Pull Up Method" (p. 266): the name **Push Down Method** serves as the heading — a naming inconsistency in the book.

**Mechanics.** Declare the method in all subclasses and copy the body there (make fields `protected` if needed, or go through a `protected` accessor of the superclass) → delete the method from the superclass (change callers: variables, parameter types; if access through a superclass variable still makes sense and the superclass is abstract, declare it abstract) → compile and test → delete the method from subclasses that do not need it → compile and test.

**Example.** None.

**Limit.** Temporary duplication in all subclasses before the deletions. May force widening types at callers or introducing an abstract method. Widening to `protected` if preparing a `Push Down Field`.

---

### 20. Push Down Field — p. 266-267

**Situation.** "A field is used only by some subclasses."

**Motivation.** "Push Down Field is the opposite of Pull Up Field" (p. 267). To be used when the superclass does not need the field, only a subclass does.

**Mechanics.** Declare the field in all subclasses → delete it from the superclass → compile and test → delete it from subclasses that do not need it → compile and test.

**Example.** None.

**Limit.** Initial duplication. The case where several subclasses share the field while the superclass does not use it is not handled (no intermediate sub-superclass mentioned). Visibility of the pushed-down field not discussed.

---

### 21. Extract Subclass — p. 267-272

**Situation.** "A class has features that are used only in some instances."

**Motivation.** Trigger: behavior used only by certain instances; sometimes signaled by a type code (→ `Replace Type Code with Subclasses` or `State/Strategy`), but not necessarily.

**Main alternative: `Extract Class`.** "This is a choice between delegation and inheritance" (p. 268). Acknowledged limits of inheritance: "You can't change the class-based behavior of an object once the object is created"; with `Extract Class`, behavior is changed by plugging in other components. And: "You can also use only subclasses to represent one set of variations. If you want the class to vary in several different ways, you have to use delegation for all but one of them."

**Mechanics.**
1. Define a subclass of the source class.
2. Provide constructors (copy the arguments and call `super`; to hide the subclass, `Replace Constructor with Factory Method`).
3. Replace calls to constructors that need the subclass; `Rename Method` if the arguments change; declare the superclass abstract if it can no longer be instantiated.
4. Move the traits one by one with `Push Down Method` and `Push Down Field` — unlike `Extract Class`, start with methods and finish with data.
5. Eliminate any field encoding information now carried by the hierarchy (boolean, type code): `Self Encapsulate Field` + polymorphic constant-value getter, then `Replace Conditional with Polymorphism` at the users.
6. Compile and test after each push down.

**Example.** `JobItem` with `_isLabor` and `_employee`; `getUnitPrice()` branches on `_isLabor`. Creation of `LaborItem`, switching of `new JobItem(...)`, cleanup of constructors, push down of `getEmployee`, moving `_employee` to `protected`, then polymorphic constant-value method — `isLabor()` returning `false` in `JobItem`, `true` in `LaborItem` — and two `getUnitPrice` implementations. "A polymorphic constant method is one whereby each implementation returns a (different) fixed value" (p. 271). A second `Extract Subclass` creates `PartsItem` and makes `JobItem` abstract (p. 272).

**Limit.** Behavior frozen at creation; only one dimension of variation through inheritance. Temporary duplication and widening to `protected` during migration. "That I can't use it because a method uses the data is a signal for more work on the methods" (p. 272). Constructors become awkward in the middle of the refactoring: "the constructor is messy; some arguments are needed by the labor item, and some are not" (p. 270).

---

### 22. Extract Superclass — p. 272-277

**Situation.** "You have two classes with similar features."

**Motivation.** "Duplicate code is one of the principal bad things in systems" (p. 272). Inheritance is the built-in mechanism, but commonalities often appear only after the fact. Alternative: `Extract Class`; "The choice is essentially between inheritance and delegation." Criterion: "Inheritance is the simpler choice if the two classes share interface as well as behavior." Reversible: "If you make the wrong choice, you can always use Replace Inheritance with Delegation later" (p. 273).

**Mechanics.**
1. Create an empty abstract superclass; make it the superclass of both classes.
2. Pull up one by one with `Pull Up Field`, `Pull Up Method`, `Pull Up Constructor Body` — start with fields. Different signatures, same intention: `Rename Method` then `Pull Up Method`. Same signature, different bodies: declare the signature abstract. Different bodies, same effect: try `Substitute Algorithm` to copy one body into the other, then pull up.
3. Compile and test after each pull up.
4. Examine the remaining methods: common parts → `Extract Method` then `Pull Up Method`; similar overall flow → `Form Template Method`.
5. Examine each client: if it uses only the common interface, change the required type to the superclass.

**Example.** `Employee` and `Department` → `abstract class Party {}`; pulling up `_name`, `getName()`, then constructor `protected Party(String name)`. `Department.getTotalAnnualCost` renamed `getAnnualCost` then declared abstract in `Party` because the bodies differ (p. 276). The client can then loop over `Party` objects.

**Limit.** Only one superclass is possible: multiple variations are not covered. Pulling up a constructor modifies all subclasses. Treating `Department`/`Employee` as a composite [Gang of Four] "would be new functionality, so it is not strictly a refactoring" (p. 276): the refactoring/functionality boundary is explicit. Different bodies require an abstract method: shared contract, not shared behavior.

---

### 23. Extract Interface — p. 277-279

**Situation.** "Several clients use the same subset of a class's interface, or two classes have part of their interfaces in common."

**Motivation.** Three uses of a class: its entire domain of responsibilities; a subset by a group of clients; the ability to work with any class able to answer certain requests. For the last two, making the subset a thing in itself clarifies the distribution of responsibilities. Where some languages have multiple inheritance, Java has single inheritance plus interfaces, with interfaces having had "a big influence" on Java's design (p. 277).

**Comparison with `Extract Superclass`.** "Extract Interface can only bring out common interfaces, not common code. Using Extract Interface can lead to smelly duplicate code" (p. 278). Remedy: `Extract Class` + delegation; if the common behavior is substantial, `Extract Superclass` is simpler, but only one superclass is possible.

**Good cases.** Distinct roles of a class (one interface per role); describing a class's outgoing interface (the operations it performs on its server), to allow other servers.

**Mechanics.** Create an empty interface → declare the common operations there → declare the class(es) as implementing it → adjust type declarations at clients.

**Example.** `charge(Employee emp, int days)` using `getRate()` and `hasSpecialSkill()` becomes `charge(Billable emp, int days)` with `interface Billable { int getRate(); boolean hasSpecialSkill(); }`. "At the moment the gain is a modest gain in documentability" (p. 279); the real gain comes when other classes become billable by implementing the interface.

**Limit.** Brings no common code: possible duplication, even "smelly". Small documentation gain for a single client. Does not replace a superclass when the behavior is substantial. Adds a type to maintain; name collisions and overly broad interfaces not covered.

---

### 24. Collapse Hierarchy — p. 279-280

**Situation.** "A superclass and subclass are not very different."

**Motivation.** A hierarchy worked on for a long time becomes "too tangled for its own good" (p. 279): after pull ups/push downs, a subclass may add no value.

**Mechanics.** Choose the class to delete → `Pull Up Field`/`Method` or `Push Down Method`/`Field` to move behavior and data to the retained class → compile and test at each move → adjust references to the deleted class (declarations, parameter types, constructors) → delete the empty class → compile and test.

**Example.** None.

**Limit.** The choice of class to delete determines the changes at clients. Constructors must be revisited. Multiple subclasses and virtual methods that have become useless are not covered.

---

### 25. Form Template Method — p. 280-287

**Situation.** "You have two methods in subclasses that perform similar steps in the same order, yet the steps are different." Put the steps under one signature to make the methods identical, then pull them up.

**Motivation.** "Inheritance is a powerful tool for eliminating duplicate behavior" (p. 280), but what to do when two methods are not exactly identical? Remove as much duplication as possible while keeping the essential differences. The sequence is moved into the superclass and polymorphism lets the steps vary: "This kind of method is called a template method [Gang of Four]" (p. 281).

**Mechanics.**
1. Decompose the methods so that all extracted methods are either identical or completely different.
2. `Pull Up Method` on the identical methods.
3. For the different methods, `Rename Method` so that the signatures of a given step match.
4. Compile and test after each signature change.
5. `Pull Up Method` on one of the original methods; declare the different steps abstract in the superclass.
6. Compile and test.
7. Delete the other methods, compile and test after each deletion.

**Example.** Return to chapter 1: `statement()` and `htmlStatement()` in `Customer`. Lacking a hierarchy, create a strategy hierarchy via *method object* [Beck] — `Statement`, `TextStatement`, `HtmlStatement` — and `Move Method` puts the two methods in the subclasses under the common name `value(Customer)`; `Customer.statement()` becomes `new TextStatement().value(this)`. Then extraction of the varying steps with identical signatures: `headerString(Customer)`, `eachRentalString(Rental)`, `footerString(Customer)`. The two `value` methods become identical and pull up with three abstract methods. "After this refactoring, it is easy to add new kinds of statements. All you have to do is create a subclass of statement that overrides the three abstract methods" (p. 287).

**Limit.** Requires a pre-existing hierarchy: here a strategy hierarchy created for the occasion, hence a detour through a method object. Multiplication of small abstract methods: the reader jumps from the superclass to the subclasses. Assumes the order of steps is truly stable; any divergence in sequence breaks the pattern. Incidental adjustments: adding `getRentals`, widening the visibility of `getTotalCharge` and `getTotalFrequentRenterPoints` (p. 284). Pages 281-286 contain extraction artifacts (isolated `+ "\n";` line, broken strings): the printed code is not guaranteed compilable.

---

### 26. Replace Inheritance with Delegation — p. 287-289

**Situation.** "A subclass uses only part of a superclasses interface or does not want to inherit data." Create a field for the superclass, delegate, delete inheritance.

**Motivation.** Inheritance is not always wanted: some superclass operations are not true of the subclass, the interface no longer reflects what the class does, you inherit inappropriate data or meaningless protected methods. You can live with the convention "it's using only part of the superclass function", but "that results in code that says one thing when your intention is something else" (p. 288). Delegation makes partial use explicit: "You control which aspects of the interface to take and which to ignore." Announced cost: "The cost is extra delegating methods that are boring to write but are too simple to go wrong."

**Mechanics.**
1. Create in the subclass a field referencing an instance of the superclass; initialize it to `this`.
2. Have each method defined in the subclass use the delegate field; compile and test after each one. Impossible to replace methods that call `super` on a method defined in the subclass: infinite recursion. "These methods can be replaced only after you have broken the inheritance" (p. 288).
3. Delete the subclass declaration and replace `_vector = this` with `new`.
4. Add a delegating method for each superclass method used by a client.
5. Compile and test.

**Example.** `class MyStack extends Vector` with `push`/`pop`. Clients use only `push`, `pop`, `size`, `isEmpty`. Create `private Vector _vector = this;`, rewrite `push` and `pop` on `_vector`, then break the link (`new Vector()`), and add delegated `size()` and `isEmpty()`. "If I forgot to add a delegating method, the compilation will tell me" (p. 289). Book comment: "One of the classic examples of inappropriate inheritance is making a stack a subclass of vector. Java 1.1 does this in its utilities (naughty boys!)" (p. 288).

**Limit.** Numerous and tedious delegating methods; more verbose interface. Infinite recursion trap during the transition, removed only after the break. Loss of type polymorphism: a `MyStack` is no longer a `Vector`. The printed example still shows `class MyStack extends Vector` at the step where the declaration must be deleted: the line should be read as removed (artifact p. 289).

---

### 27. Replace Delegation with Inheritance — p. 289-292

**Situation.** "You're using delegation and are often writing many simple delegations for the entire interface." Make the delegator a subclass of the delegate.

**Motivation.** Inverse of the previous one; if you use **all** the delegate's methods and the simple delegations wear you out, going back to inheritance is easy.

**Abstention conditions.** "If you aren't using all the methods of the class to which you are delegating, you shouldn't use Replace Delegation with Inheritance, because a subclass should always follow the interface of the superclass" (p. 290). Alternatives if the delegations are burdensome: `Remove Middle Man`, `Extract Superclass` to isolate the common interface then inherit, `Extract Interface` in the same way.

**Second trap: shared and mutable delegate.** "In this case you can't replace the delegate with inheritance because you'll no longer share the data. Data sharing is a responsibility that cannot be transferred back to inheritance" (p. 290). If the object is immutable, sharing is not a problem: "you can just copy and nobody can tell."

**Mechanics.** Make the delegator a subclass of the delegate → compile (possible collisions of names, return types, exceptions, visibilities; `Rename Method` to resolve them) → point the delegate field at the object itself → delete the simple delegating methods → compile and test → replace the other delegations with calls to the object itself → delete the field.

**Example.** `Employee` delegates `getName`/`setName` to `Person` and `toString` uses `_person.getLastName()`. Declare `class Employee extends Person`, compile to detect collisions, delete `getName`/`setName` — "If I leave any in, I will get a stack overflow error caused by infinite recursion" (p. 291) — then `toString` calls `getLastName()` directly and `_person` disappears.

**Limit.** Forbidden if use of the delegate is partial: the inherited interface would expose false operations. Forbidden if the delegate is shared and mutable: inheritance breaks data sharing. Signature collisions to rename, hence an API change. Infinite recursion if the delegations are not deleted. Self-reference typo p. 290: "This is the flip side of Replace Delegation with Inheritance" — read `Replace Inheritance with Delegation`.

---

## Notes on chapters 10 and 11

- **Cross-cutting warning**: parameter-list refactorings are risky under concurrency (Doug Lea, p. 220); `Separate Query from Modifier` is not safe alone in multithreading and requires a third synchronized method (p. 228).
- **Explicit dead ends**: `Replace Parameter with Method` fails if the calculation depends on a parameter of the caller (p. 236); `Replace Type Code with Class` does not replace a `switch` (p. 177); `Extract Interface` pulls up no code (p. 278); `Replace Delegation with Inheritance` is forbidden if use is partial or the delegate is shared and mutable (p. 290).
- **Acknowledged language constraints**: `Introduce Parameter Object` assumes immutability to mimic pass-by-value (p. 240); `Replace Constructor with Factory Method` via `Class.forName` trades type safety for flexibility (p. 248); `Pull Up Constructor Body` is subject to the mandatory order of `super(...)` (p. 264).
- **Refactoring / functionality boundary**: turning `Employee`/`Department` into a composite "would be new functionality, so it is not strictly a refactoring" (p. 276). Same remark for any behavior added under the guise of `Form Template Method`.
- **Recurring cost**: the seventeen refactorings of chapter 10 lengthen or shorten signatures; those of chapter 11 move behavior around a hierarchy and often widen visibility to `protected`.
- **Text artifacts**: missing example lists (`Push Down Method`, `Push Down Field`, `Collapse Hierarchy`, `Hide Method`, `Pull Up Field`); `Pull Down Method` for `Push Down Method` (p. 266); duplicated before/after block in `Preserve Whole Object` (p. 235); missing final state in `Pull Up Method` (p. 262); uncompilable code in `Form Template Method` (p. 281-286); `class MyStack extends Vector` displayed too long (p. 289); erroneous self-reference (p. 290).
