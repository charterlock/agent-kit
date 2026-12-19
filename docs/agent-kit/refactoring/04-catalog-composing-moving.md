# Catalog I — composing methods, moving responsibilities

Source: chapters 6 and 7 (p. 89-137). Each entry follows the book's order: situation, motivation, mechanics, limit. Names remain in English; page numbers are those of the file.

**Method reminder**: the mechanics are memory aids, not procedures to follow without thinking. "if I run into a bug, I back out the step and take the smaller steps" (p. 85).

---

## Chapter 6 — Composing Methods (p. 89-114)

### Framing (p. 89)

"A large part of my refactoring is composing methods to package code properly. Almost all the time the problems come from methods that are too long" (p. 89). "Long methods are troublesome because they often contain lots of information, which gets buried by the complex logic that usually gets dragged in."

The central refactoring is `Extract Method`; `Inline Method` is "essentially the opposite", used when methods resulting from multiple extractions "are no longer pulling their weight".

Logical chain of the chapter: local variables hinder extraction, and **temps** are their main source. Hence `Replace Temp with Query`, preceded if needed by `Split Temporary Variable`; when temps are "too tangled to replace", `Replace Method with Method Object`, "at the cost of introducing a new class for the job". Parameters cause less trouble "provided you don't assign to them" → `Remove Assignments to Parameters`. Once the method is split up, `Substitute Algorithm` can introduce a clearer algorithm.

---

### Extract Method — p. 89-95

**Situation.** "You have a code fragment that can be grouped together. Turn the fragment into a method whose name explains the purpose of the method" (p. 89).

**Motivation.** "Extract Method is one of the most common refactorings I do" (p. 90). Triggers: a method that is too long, or code that needs a comment to be understood. Three justifications: finely grained methods are more reusable; high-level methods "read more like a series of comments"; overriding is easier.

The length rule is explicitly rejected: "To me length is not the issue. The key is the semantic distance between the method name and the method body. If extracting improves clarity, do it, even if the name is longer than the code you have extracted" (p. 90).

**Mechanics (p. 90-91).**

1. Create a method, name it after the intention: "name it by what it does, not by how it does it".
   - If the code is very simple (a single message or call), extract only if the name reveals the intention better: "If you can't come up with a more meaningful name, don't extract the code."
2. Copy the extracted code into the target method.
3. Identify references to local variables of the source method (locals and parameters).
4. If temporaries are used only in the extracted code, declare them in the target.
5. Check whether local variables are **modified** by the extracted code.
   - One only: treat the code as a *query* and assign the result.
   - "If this is awkward, or if there is more than one such variable, you can't extract the method as it stands" → `Split Temporary Variable`, then try again; temps are eliminated with `Replace Temp with Query`.
6. Pass as parameters the local variables that are only **read**.
7. Compile once all variables are handled.
8. Replace the extracted code with a call; delete declarations that have become useless.
9. Compile and test.

**Examples.** `printOwing()` → `printBanner()` (p. 91-92); read variables passed as parameters → `printDetails(outstanding)` (p. 92-93); reassignment of a local variable → the extracted code returns the value (`double outstanding = getOutstanding()`), with `result` as the return name (p. 93-95).

Several values to return: "The best option usually is to pick different code to extract" (p. 95); otherwise a single return, or output parameters if the language allows it.

**Limit.** Local variables "cause me extra work" and "In some cases they even prevent me from doing the refactoring at all" (p. 92). It takes "a little getting used to" and "small methods really work only when you have good names" (p. 90). If temps remain unmanageable: `Replace Temp with Query`, then `Replace Method with Method Object`, which "doesn't care how many temporaries you have" (p. 95).

---

### Inline Method — p. 95-96

**Situation.** "A method's body is just as clear as its name. Put the method's body into the body of its callers and remove the method" (p. 95).

**Motivation.** Counterpoint to the preference for small named methods: when "the body is as clear as the name", or after refactoring the body, "you should then get rid of the method". "Indirection can be helpful, but needless indirection is irritating" (p. 96).

Second use: a group of poorly factored methods; inline everything into one big method and then extract again. Kent Beck recommends it before `Replace Method with Method Object`: "It's easier to move one method than to move the method and its called methods". Third use: too many simple delegations, "I get lost in all the delegation".

**Mechanics (p. 96).**

1. Check that the method is not polymorphic. "Don't inline if subclasses override the method; they cannot override a method that isn't there."
2. Find all calls.
3. Replace each call with the body.
4. Compile and test.
5. Delete the definition.

**Example.** `getRating()` calls `moreThanFiveLateDeliveries()`; after inlining, `_numberOfLateDeliveries > 5` is written in the ternary, the method disappears (p. 95-96).

**Acknowledged limit.** "Written this way, Inline Method is simple. In general it isn't" (p. 96). The book gives up on hard cases: recursion, multiple return points, inlining into another object without accessors. "The reason I don't is that if you encounter these complexities, you shouldn't do this refactoring." An acknowledged dead end, no mechanics.

---

### Inline Temp — p. 96-97

**Situation.** "You have a temp that is assigned to once with a simple expression, and the temp is getting in the way of other refactorings. Replace all references to that temp with the expression" (p. 97).

**Motivation.** "Most of the time Inline Temp is used as part of Replace Temp with Query" (p. 97). Only standalone use: a temp assigned the result of a method call. "Often this temp isn't doing any harm and you can safely leave it there"; inline only if it gets in the way, for example of `Extract Method`.

**Mechanics.**

1. Declare the temp `final` and compile — "This checks that the temp is really only assigned to once".
2. Replace all references with the right-hand side.
3. Compile and test after each change.
4. Delete the declaration and the assignment.
5. Compile and test.

**Example.** `double basePrice = anOrder.basePrice(); return (basePrice > 1000);` → `return (anOrder.basePrice() > 1000);` (p. 97).

**Limit.** Single assignment (checked by `final`) and no side effects in the expression. The book notes that the temp is often harmless (p. 97).

---

### Replace Temp with Query — p. 97-100

**Situation.** "You are using a temporary variable to hold the result of an expression. Extract the expression into a method. Replace all references to the temp with the expression. The new method can then be used in other methods" (p. 97).

**Motivation.** "The problem with temps is that they are temporary and local" (p. 98); since they are visible only in their method, "temps tend to encourage longer methods, because that's the only way you can reach the temp". The query makes the information accessible to the whole class. "Replace Temp with Query often is a vital step before Extract Method."

Simple cases: temp assigned only once, expression with no side effects. Other cases: `Split Temporary Variable` or `Separate Query from Modifier`; for a collecting temp (sum in a loop), "you need to copy some logic into the query method".

**Mechanics — simple case (p. 98-99).**

1. Look for a temp assigned only once. Otherwise, consider `Split Temporary Variable`.
2. Declare the temp `final`.
3. Compile — guarantees the single assignment.
4. Extract the right-hand side into a method.
   - Mark it `private` first.
   - "Ensure the extracted method is free of side effects, that is, it does not modify any object"; otherwise `Separate Query from Modifier`.
5. Compile and test.
6. Replace references to the temp with the call (the text tautologically writes "Use Replace Temp with Query on the temp").

**Collecting temps in a loop.** Extracting the whole loop removes "several lines of noisy code" (p. 99). If the loop aggregates several values, duplicate the loop for each temp: "The loop should be very simple, so there is little danger in duplicating the code."

**Performance.** "let it slide for the moment. Nine times out of ten, it won't matter"; better-factored code often opens the door to better optimizations, and "it's very easy to put the temp back".

**Example.** `getPrice()` with `basePrice` and `discountFactor`. Both temps declared `final`, `basePrice` extracted into a private `basePrice()`, replaced reference by reference ("sounds like a caller at a line dance", p. 100), then `discountFactor`. Result: `double getPrice() { return basePrice() * discountFactor(); }`. Retrospectively: "See how it would have been difficult to extract discountFactor if I had not replaced basePrice with a query."

**Limit.** Possible runtime cost (recomputation on each call), handled by referring to optimization. Cases with multiple assignments or side effects require other prior refactorings; collecting temps require duplicating the loop (p. 98-99).

---

### Introduce Explaining Variable — p. 101-104

**Situation.** "You have a complicated expression. Put the result of the expression, or parts of the expression, in a temporary variable with a name that explains the purpose" (p. 101).

**Motivation.** A named temp splits up the expression. "particularly valuable with conditional logic in which it is useful to take each clause of a condition and explain what the condition means with a well-named temp"; also for a long algorithm, step by step.

Deliberate position against common usage: "Introduce Explaining Variable is a very common refactoring, but I confess I don't use it that much. I almost always prefer to use Extract Method if I can" (p. 101). Reason: "A temp is useful only within the context of one method. A method is useable throughout the object and to other objects." It remains the fallback when local variables prevent `Extract Method`.

**Mechanics (p. 102).**

1. Declare a `final` temp initialized with part of the expression.
2. Replace that part with the temp; if it repeats, one occurrence at a time.
3. Compile and test.
4. Repeat for the other parts.

**Example.** `price()` = base price − quantity discount + shipping. Successive introduction of `basePrice` (reused in `shipping`), `quantityDiscount`, `shipping`. The comment `// price is base price - quantity discount + shipping` is deleted: "now it doesn't say anything the code doesn't say" (p. 103).

**`Extract Method` variant.** Same calculation handled by `basePrice()`, `quantityDiscount()`, `shipping()`. "I prefer to use Extract Method, because now these methods are available to any other part of the object that needs them" (p. 104); visibility `private` at first, can be relaxed.

**When to use it.** "The answer is when Extract Method is more effort" (p. 104): an algorithm with many local variables.

**Limit.** Strictly local scope, no reuse outside the method; risk of multiplying temps that will later have to be replaced with queries (p. 104).

---

### Split Temporary Variable — p. 104-107

**Situation.** "You have a temporary variable assigned to more than once, but is not a loop variable nor a collecting temporary variable. Make a separate temporary variable for each assignment" (p. 104).

**Motivation.** *Loop variables* and *collecting temporary variables* [Beck] are naturally assigned several times (p. 105). Other temps should be assigned only once. "That they are set more than once is a sign that they have more than one responsibility within the method. [...] Using a temp for two different things is very confusing for the reader."

**Mechanics (p. 105).**

1. Rename the temp at its declaration and at its first assignment.
   - If the subsequent assignments have the form `i = i + expression`, it is a collector: do not split it. Typical operators: addition, concatenation, writing to a stream, adding to a collection.
2. Declare the new temp `final`.
3. Change references up to the second assignment.
4. Declare the temp at its second assignment.
5. Compile and test.
6. Repeat in steps.

**Example.** `getDistanceTravelled(int time)`: `acc` is assigned twice. "It has two responsibilities: one to hold the initial acceleration caused by the first force and another later to hold the acceleration with both forces" (p. 106). Split into `primaryAcc` then `secondaryAcc`, both `final`.

**Limit.** Excludes loop variables and collectors; requires compiled and tested steps. The text notes that there remains "a lot more refactoring to be done here" (p. 107).

---

### Remove Assignments to Parameters — p. 107-110

**Situation.** "The code assigns to a parameter. Use a temporary variable instead" (p. 107).

**Strict definition.** "This means that if you pass in an object named foo, in the parameter, assigning to the parameter means to change foo to refer to a different object" (p. 107). Modifying the object is acceptable: `foo.modifyInSomeWay(); // that's OK`; reassigning is not: `foo = anotherObject; // trouble and despair will follow you`.

**Motivation.** Lack of clarity and confusion between pass-by-value and pass-by-reference. Java always passes by value: "any change to the parameter is not reflected in the calling routine". "It is much clearer if you use only the parameter to represent what has been passed in, because that is a consistent usage" (p. 108).

**Rule.** "In Java, don't assign to parameters, and if you see code that does, apply Remove Assignments to Parameters."

**Mechanics (p. 108).**

1. Create a temporary variable for the parameter.
2. Replace references after the assignment with the temp.
3. Make the assignment target the temp.
4. Compile and test.
   - If the semantics are *call by reference*: check the caller's use of the parameter; "Try to pass a single value back as the return value"; otherwise turn the *data clump* into an object or create separate methods.

**Example.** `discount(inputVal, quantity, yearToDate)` decrements `inputVal` according to three conditions; replaced with `int result = inputVal;` then `result -= ...`, `return result`.

**Pass By Value in Java (p. 109-110).** `triple(int arg)` prints `arg in triple: 15` then `x after triple: 5`: the reassignment is local. With an object, `nextDateUpdate(Date arg)` (mutation via `setDate`) changes `d1`, while `nextDateReplace(Date arg)` (reassignment) leaves `d2` unchanged. "Essentially the object reference is passed by value." `final` forbids reassignment but allows mutation of the object.

**Limit.** One extra temp per assigned parameter; under *call by reference*, the refactoring is not enough and requires reviewing callers and the signature (p. 108).

---

### Replace Method with Method Object — p. 110-113

**Situation.** "You have a long method that uses local variables in such a way that you cannot apply Extract Method. Turn the method into its own object so that all the local variables become fields on that object. You can then decompose the method into other methods on the same object" (p. 110).

**Motivation.** "The difficulty in decomposing a method lies in local variables" (p. 111). `Replace Temp with Query` reduces the nuisance, but sometimes "you cannot break down a method that needs breaking": recourse to the *method object* [Beck].

**Mechanics (p. 111) — "Stolen shamelessly from Beck".**

1. Create a class, name it after the method.
2. Give it a `final` field for the host object and a field for each temp and parameter.
3. Give it a constructor taking the source object and each parameter.
4. Give it a `compute` method.
5. Copy the original body into `compute`; use the source field for calls to the original object.
6. Compile.
7. Replace the old method with a method that creates the object and calls `compute`.

Then: "Because all the local variables are now fields, you can freely decompose the method without having to pass any parameters" (p. 111).

**Example.** `Account.gamma(inputVal, quantity, yearToDate)` with `importantValue1..3`. Creation of `Gamma` with `_account` (`final`) and one field per parameter/temp; `compute()` where `delta()` becomes `_account.delta()`. `gamma` delegates: `return new Gamma(this, inputVal, quantity, yearToDate).compute();`. Final extraction of `importantThing()` (p. 112-113).

**Limit.** Explicit cost: "at the cost of introducing a new class for the job" (p. 89). The example is deliberately unrepresentative: "A proper example of this requires a long chapter, so I'm showing this refactoring for a method that doesn't need it"; the logic is invented: "Don't ask what the logic of this method is, I made it up as I went along" (p. 112). Dead end: no recursion, no output parameters, no exposure of the class.

---

### Substitute Algorithm — p. 113-114

**Situation.** "You want to replace an algorithm with one that is clearer. Replace the body of the method with the new algorithm" (p. 113).

**Motivation.** "If you find a clearer way to do something, you should replace the complicated way with the clearer way" (p. 114). Two triggers: better understanding of the problem; the appearance of a library providing the same functionality. Third use: when you want to modify the algorithm slightly, "it is easier to subtitute the algorithm first into something easier for the change you need to make".

**Precondition.** "make sure you have decomposed the method as much as you can. Substituting a large, complex algorithm is very difficult; only by making it simple can you make the substitution tractable."

**Mechanics (p. 114).**

1. Prepare the alternative algorithm; make it compilable.
2. Run it against the tests. "If the results are the same, you're finished."
3. If the results differ, keep the old algorithm as a reference.
   - Run each case with both algorithms and observe both results: "That will help you see which test cases are causing trouble, and how."

**Example.** `foundPerson(String[] people)` compares each element with `"Don"`, `"John"`, `"Kent"` through three `if`s. Replaced by a `List candidates = Arrays.asList(...)` and an `if (candidates.contains(people[i])) return people[i];` (p. 113-114).

**Limit.** Strong dependence on a test suite: without comparable results, the book only proposes step-by-step comparison of the two algorithms.

---

### Notes on chapter 6

- Dead end: `Inline Method` covers neither recursion, nor multiple returns, nor access without accessors; the author invites not to do the refactoring in those cases (p. 96).
- Dead end: `Extract Method` fails on several modified variables or an assignment not expressible as a query; way out through `Split Temporary Variable`, `Replace Temp with Query`, then `Replace Method with Method Object` (p. 90, 95).
- Recurring cost: temps are local, hence not reusable; method objects add a class (p. 89, 101).
- Text error: `result = each.getAmount()` instead of `+=` (p. 94).

---

## Chapter 7 — Moving Features Between Objects (p. 115-137)

### Framing (p. 115)

"One of the most fundamental, if not the fundamental, decision in object design is deciding where to put responsibilities. I've been working with objects for more than a decade, but I still never get it right the first time." Refactoring serves to "change my mind in these cases".

Order of preference: `Move Method` and `Move Field` to move behavior; "If I need to use both, I prefer to use Move Field first and then Move Method". Overloaded class → `Extract Class`; class that has become useless → `Inline Class`; delegation to hide → `Hide Delegate`; owner's interface that keeps changing → `Remove Middle Man`. The last two are cases reserved for when the source code cannot be modified: "If it is only one or two methods, I use Introduce Foreign Method; for more than one or two methods, I use Introduce Local Extension."

---

### Move Method — p. 115-119

**Situation.** "A method is, or will be, using or used by more features of another class than the class on which it is defined. Create a new method with a similar body in the class it uses most. Either turn the old method into a simple delegation, or remove it altogether" (p. 115).

**Motivation.** "Moving methods is the bread and butter of refactoring" (p. 115). Triggers: a class with too much behavior, or classes "collaborating too much and are too highly coupled". Candidate method: the one that "seems to reference another object more than the object it lives on"; good timing: after moving fields.

Difficult decision: "If it is difficult to make the decision, it probably does not matter that much. Then I choose according to instinct; after all, I can always change it again later" (p. 116).

**Mechanics (p. 116-117).**

1. Examine what the method uses on the source class; consider moving that too.
   - Used only by it: move it. Used by others: consider it too; "Sometimes it is easier to move a clutch of methods than to move them one at a time."
2. Check declarations in subclasses and superclasses.
   - If there are any, the move may be impossible "unless the polymorphism can also be expressed on the target".
3. Declare the method in the target class (a more sensible name is allowed).
4. Copy and adapt.
   - If the method uses its source object, determine how to reference it from the target; otherwise pass it as a parameter.
   - If it contains exception handlers, decide which class should carry them.
5. Compile the target.
6. Determine how to reference the target from the source (field, method, otherwise back link field, possibly temporary).
7. Turn the source method into a delegation.
8. Compile and test.
9. Decide whether to delete or keep the delegation. "Leaving the source as a delegating method is easier if you have many references."
10. If deleting, replace the references, test after each one.
11. Compile and test.

**Example.** `Account.overdraftCharge()` calculates according to `_type.isPremium()` and `_daysOverdrawn`. Anticipating several types → move to `AccountType`. `_daysOverdrawn` stays on `Account` because it varies per account. New method `AccountType.overdraftCharge(int daysOverdrawn)`, delegation, then deletion of the source. Variant if the method calls other methods of the account: `overdraftCharge(Account account)` (p. 117-119).

**Four options when the target needs the source** (p. 118): (1) move the functionality too; (2) create a reference from the target to the source; (3) pass the source object as a parameter; (4) pass the variable as a parameter.

**Limit.** Polymorphism may block it (p. 116). A back link field may need to be added, sometimes permanently. If the method needs too many elements from the source: "further refactoring is needed. Typically I need to decompose and move some pieces back" (p. 119).

---

### Move Field — p. 119-122

**Situation.** "A field is, or will be, used by another class more than the class on which it is defined. Create a new field in the target class, and change all its users" (p. 119).

**Motivation.** "Moving state and behavior between classes is the very essence of refactoring." "A design decision that is reasonable and correct one week can become incorrect in another. That is not a problem; the only problem is not to do something about it" (p. 119). Criterion: more methods of another class use the field than the class itself, including through getters/setters. Another reason: `Extract Class`, where "the fields go first and then the methods".

**Mechanics (p. 119-120).**

1. If the field is public, `Encapsulate Field`.
   - If the methods accessing it must be moved, `Self Encapsulate Field` can help.
2. Compile and test.
3. Create the field in the target with getter and setter.
4. Compile the target.
5. Determine how to reference the target from the source.
6. Delete the field from the source.
7. Replace the references: read → getter, assignment → setter. Also search subclasses.
8. Compile and test.

**Example.** `Account._interestRate` used by `interestForAmount_days`. Creation of `AccountType._interestRate`, redirection as `_type.getInterestRate() * amount * days / 365`. Methodological point: "I must remove the field to be sure that the redirection is actually happening. This way the compiler helps spot any method I failed to redirect" (p. 121).

**`Self Encapsulation` variant.** If many methods use the field, first go through local accessors, then redirect only those. "Using self-encapsulation allows me to take a smaller step" (p. 121).

**Limit.** Public field: prior encapsulation. References in subclasses to track down. Back link field potentially permanent (p. 120).

---

### Extract Class — p. 122-125

**Situation.** "You have one class doing work that should be done by two. Create a new class and move the relevant fields and methods from the old class into the new class" (p. 122).

**Motivation.** "In practice, classes grow. You add some operations here, a bit of data there." A responsibility judged not worthwhile in a separate class grows: "Soon your class is as crisp as a microwaved duck." Signs: a subset of data and methods that go together; data that change together. Test: "ask yourself what would happen if you removed a piece of data or a method. What other fields and methods would become nonsense?"

**Mechanics (p. 122-123).**

1. Decide how to split the responsibilities.
2. Create the new class. If the remaining responsibilities no longer match the old name, rename it.
3. Establish a link from the old class to the new one. A bidirectional link is possible, but "don't make the back link until you find you need it".
4. `Move Field` for each field.
5. Compile and test after each move.
6. `Move Method`, starting with low-level methods ("called rather than calling").
7. Compile and test after each move.
8. Reduce the interfaces of both classes; if the link is bidirectional, see whether it can become unidirectional.
9. Decide whether to expose the new class; if so, choose between *reference object* and *immutable value object*.

**Example.** `Person` carries `_name`, `_officeAreaCode`, `_officeNumber` and `getTelephoneNumber()`. Creation of `TelephoneNumber`, `Move Field` of `_areaCode` then `_number`, `Move Method` of `getTelephoneNumber()`. `Person` delegates and exposes `getOfficeTelephone()` (p. 123-125).

**Limit.** Aliasing hazards if the class is exposed: "If I expose the telephone number and a client changes the area code in that object, how do I feel about it?" (p. 125), including through "the client of a client of a client". Options: accept modifications (→ *reference object*); make it immutable; provide an immutable interface; clone before passing it on, which "can lead to confusion because people think they can change the value". Concurrency: locking both classes together "get into the area of transactions and other kinds of shared locks", "this is complex territory and requires heavier machinery than it is typically worth"; "writing transaction managers is more than most programmers should attempt".

---

### Inline Class — p. 125-127

**Situation.** "A class isn't doing very much. Move all its features into another class and delete it" (p. 125).

**Motivation.** "Inline Class is the reverse of Extract Class." Used when a class "is no longer pulling its weight", often after other refactorings have stripped it of its responsibilities. It is merged into the class that uses it most (a "runt class").

**Mechanics (p. 126).**

1. Declare the public protocol of the source on the absorbing class; delegate.
   - If a separate interface makes sense, `Extract Interface` before inlining.
2. Change all references to the absorbing class.
   - Make the source `private`, rename it so the compiler catches orphan references.
3. Compile and test.
4. `Move Method` and `Move Field` until nothing remains.
5. "Hold a short, simple funeral service."

**Example.** `TelephoneNumber` inlined back into `Person`. `Person` declares `getAreaCode`, `setAreaCode`, `getNumber`, `setNumber` delegating to `_officeTelephone`. `martin.getOfficeTelephone().setAreaCode("781")` becomes `martin.setAreaCode("781")` (p. 127). Then move until it disappears.

**Limit.** Loss of a class boundary and of the possible separate interface (hence `Extract Interface` beforehand). The text does not detail the fate of out-of-package clients beyond `private` visibility and renaming.

---

### Hide Delegate — p. 127-130

**Situation.** "A client is calling a delegate class of an object. Create methods on the server to hide the delegate" (p. 127).

**Motivation.** "One of the keys, if not the key, to objects is encapsulation. Encapsulation means that objects need to know less about other parts of the system. Then when things change, fewer objects need to be told about the change—which makes the change easier to make" (p. 128). If a client calls a method on a field of the server, it depends on the delegate; a delegating method removes that dependency.

**Mechanics (p. 128-129).**

1. For each method of the delegate, create a delegating method on the server.
2. Adjust the client to call the server.
   - If the client is not in the same package, consider package visibility.
3. Compile and test after each method.
4. If no client needs the delegate anymore, delete the accessor.
5. Compile and test.

**Example.** `Person` holds `Department`, which holds `_manager`. A client does `manager = john.getDepartment().getManager();`, which "reveals to the client how the department class works and that the department is responsible to tracking the manager" (p. 129). Add `Person.getManager()`, then `manager = john.getManager();`. Once all clients have migrated, `getDepartment()` can be deleted.

**Limit.** Each new feature of the delegate requires an extra delegating method (p. 130) — the price stated by `Remove Middle Man`. Figure 7.1 is missing from the file.

---

### Remove Middle Man — p. 130-131

**Situation.** "A class is doing too much simple delegation. Get the client to call the delegate directly" (p. 130).

**Motivation.** Counterpart of `Hide Delegate`: "every time the client wants to use a new feature of the delegate, you have to add a simple delegating method to the server." After accumulation, "The server class is just a middle man."

Getting the dosage right: "It's hard to figure out what the right amount of hiding is. Fortunately, with Hide Delegate and Remove Middle Man it does not matter so much. You can adjust your system as time goes on." "A good encapsulation six months ago may be awkward now. Refactoring means you never have to say you're sorry—you just fix it."

**Mechanics (p. 130).**

1. Create an accessor for the delegate.
2. For each client use of a method of the delegate: delete the method from the server and replace the call.
3. Compile and test after each method.

**Example.** `Person` hides `Department` through `getManager()`. Add `getDepartment()`, turn `manager = john.getManager();` into `manager = john.getDepartment().getManager();`, delete `getManager()`. "A compile shows whether I missed anything" (p. 131).

Accepted exceptions: keep some delegations "for convenience", or hide the delegate only from some clients.

**Limit.** Exposure of the delegate and increased coupling (p. 130). No automatic remedy for the dosage: adjustment happens over time.

---

### Introduce Foreign Method — p. 131-133

**Situation.** "A server class you are using needs an additional method, but you can't modify the class. Create a method in the client class with an instance of the server class as its first argument" (p. 131).

**Motivation.** "You are using this really nice class that gives you all these great services. Then there is one service it doesn't give you but should" (p. 132). If the source code is accessible, you add the method; otherwise you code around it. Single use: negligible extra cost. Repeated use: "Because repetition is the root of all software evil, this repetitive code should be factored into a single method." Naming the method as a *foreign method* signals that it should belong to the original class.

Switchover threshold: "If you find yourself creating many foreign methods on a server class, or you find many of your classes need the same foreign method, you should use Introduce Local Extension instead."

**Warning.** "Don't forget that foreign methods are a work-around. If you can, try to get the methods moved to their proper homes. If code ownership is the issue, send the foreign method to the owner of the server class and ask the owner to implement the method for you."

**Mechanics (p. 132).**

1. Create the method in the client class.
   - It must not access any functionality of the client; if it needs a value, pass it as a parameter.
2. Put an instance of the server class as the first parameter.
3. Comment: `// foreign method; should be in server`.

**Example.** Period rollover calculation: `new Date(previousEnd.getYear(), previousEnd.getMonth(), previousEnd.getDate() + 1)` extracted into `private static Date nextDay(Date arg)`, with the comment `// foreign method, should be on date` (p. 133).

**Limit.** Explicit work-around; the method cannot access the client's state; unsuitable beyond one or two methods.

---

### Introduce Local Extension — p. 133-137

**Situation.** "A server class you are using needs several additional methods, but you can't modify the class. Create a new class that contains these extra methods. Make this extension class a subclass or a wrapper of the original" (p. 133).

**Motivation.** "Authors of classes sadly are not omniscient, and they fail to provide useful methods for you" (p. 133). One or two methods → `Introduce Foreign Method`; beyond that, "they get out of hand": gather them into a *local extension*, subclass or wrapper.

Preserved principle: "methods and data should be packaged into well-formed units"; scattering code in other classes "you end up complicating the other classes, and making it harder to reuse these methods".

**Subclass vs wrapper choice.** "I usually prefer the subclass because it is less work" (p. 133). Obstacle to the subclass: "it needs to apply at object-creation time". If the extension is applied later, the subclass requires a new object: "If other objects refer to the old one, I have two objects with the original's data." Immutable original → safe copy; mutable original → wrapper mandatory, "That way changes made through the local extension affect the original object and vice versa" (p. 134).

**Mechanics (p. 134).**

1. Create an extension class, subclass or wrapper.
2. Add conversion constructors.
   - Subclass: call the appropriate constructor of the parent. Wrapper: assign the delegate field.
3. Add the new features.
4. Replace the original with the extension where necessary.
5. Move already-defined foreign methods to the extension.

**Example — subclass.** `class MfDateSub extends Date`, delegating constructors, conversion constructor `MfDateSub(Date arg) { super(arg.getTime()); }`, then `Move Method` of `nextDay` (p. 134-135).

**Example — wrapper.** `class MfDateWrap { private Date _original; }`, delegating constructors, conversion constructor, then "Then there is the tedious task of delegating all the methods of the original class" (p. 135), and `Move Method` of `nextDay`.

**Limits.**
- Wrapper: delegating all the methods of the original, a "tedious task".
- Methods taking an original as argument: `aWrapper.after(aDate)` and `aWrapper.after(anotherWrapper)` "can be made to work", but `aDate.after(aWrapper)` "will not work": the wrapper cannot be fully transparent (p. 136).
- `equals`: overriding `public boolean equals(Date arg)` "causes problems" because "other parts of the java system assume that equals is symmetric". Acknowledged consequence: expose the wrapping through `equalsDate(Date arg)` and `equalsDate(MfDateWrap arg)` (p. 136-137).
- Subclass: "The same problem is not an issue with subclassing, if I don't override the operation. If I do override, I become completely confused with the method lookup." Practice: "I usually don't do override methods with extensions; I usually just add methods" (p. 137).

---

### Notes on chapter 7

- Two pairs in tension, with no definitive rule: `Hide Delegate` / `Remove Middle Man` ("It's hard to figure out what the right amount of hiding is", p. 130) and `Extract Class` / `Inline Class` (p. 125).
- Dead end: `Move Method` does not handle polymorphism that cannot be expressed on the target (p. 116); `Introduce Local Extension` cannot make a wrapper transparent for methods taking the original as argument, nor for `equals` (p. 136).
- No entry in the chapter lacks a *Mechanics* section, but `Hide Delegate` and `Remove Middle Man` have no complete compilable example (p. 129-131).
