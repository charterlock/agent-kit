# Review: `test1` — add / remove / save on a shopping cart

## What is wrong

**1. The name describes nothing.**
`test1` is a slot in a list, not a statement about behaviour. When it fails in CI you learn that "test1" is red, which is exactly the moment you need the name to tell you *what contract just broke*. A good name reads as a sentence: `adding_the_same_item_twice_increments_its_quantity`. If you cannot name the test, you probably have not decided what behaviour you are pinning down.

**2. Three behaviours, one test method.**
`add`, `remove` and `save` are three separate contracts with three separate reasons to fail. Bundling them:
- destroys diagnostic precision — a red bar tells you *one* of three things broke, and you have to read the body to find out which;
- hides failures — the first failing assertion aborts the method, so a broken `remove` masks a broken `save` until you fix `remove`;
- couples unrelated code paths, so the test can only be "fixed" by editing it as a whole;
- makes the test brittle in the wrong way: a signature change in `save` forces you to touch the test of `add`.

**3. It is almost certainly a script, not a test.**
A three-step sequence in one method tends to assert the *last* state and call the earlier steps setup. That makes `add` and `remove` untested in practice: nothing isolates their effect, so they can regress while the test stays green because `save` happened to overwrite everything. Sequencing without per-step assertions is not coverage.

**4. Likely weak assertions** (typical of this shape): `assertTrue(cart.size() > 0)`, `assertNotNull(result)`, `assertTrue(saved)`, or `verify(repository).save(any())`. These pass for a wide range of wrong implementations — a cart that adds the wrong item, adds it twice, or drops the previous line would still be green. And `verify(...save(...))` on a mock asserts that *a call happened*, not that anything correct was persisted: it over-specifies the interaction (binding the test to `save(cart)` vs `save(cart.id(), lines)` vs an event) while under-specifying the outcome.

**5. Hidden ambiguity in `remove`.**
"Remove" can mean decrement quantity by one, delete the line, or reject when absent. If one test covers all three verbs, the spec question "what does remove do when the item is not there?" never gets asked, let alone answered. That is a design gap the test should have surfaced.

**6. Missing boundaries.**
No test for: adding the same SKU twice (quantity vs duplicate line), removing the last item, removing something absent, saving an empty cart, or saving twice (idempotence / overwrite).

## How to write it instead

One test per behaviour, named for the behaviour, each with its own arrange → act → assert, each asserting *observable state* rather than internal calls. JUnit 5 + AssertJ shown; the structure is language-agnostic.

```java
class ShoppingCartTest {

    private final ShoppingCart cart = new ShoppingCart();          // fresh per test
    private final InMemoryCartRepository repository = new InMemoryCartRepository();

    @Test
    void adding_an_item_puts_one_line_in_the_cart() {
        cart.add(coffee());

        assertThat(cart.lines()).containsExactly(line("SKU-1", 1, money("8.50")));
    }

    @Test
    void adding_the_same_item_twice_increments_the_quantity_instead_of_duplicating_the_line() {
        cart.add(coffee());
        cart.add(coffee());

        assertThat(cart.lines()).containsExactly(line("SKU-1", 2, money("17.00")));
    }

    @Test
    void removing_an_item_deletes_its_line_and_leaves_the_others_untouched() {
        cart.add(coffee());
        cart.add(tea());

        cart.remove("SKU-1");

        assertThat(cart.lines()).extracting(Line::sku).containsExactly("SKU-2");
    }

    @Test
    void removing_an_item_that_is_not_in_the_cart_changes_nothing() {
        cart.add(coffee());

        cart.remove("SKU-404");

        assertThat(cart.lines()).containsExactly(line("SKU-1", 1, money("8.50")));
    }

    @Test
    void saving_persists_the_current_contents_of_the_cart() {
        cart.add(coffee());
        cart.add(tea());

        repository.save(cart);

        assertThat(repository.findById(cart.id())).containsExactly(
            line("SKU-1", 1, money("8.50")),
            line("SKU-2", 1, money("2.30")));
    }
}
```

Why this version is better:

- **Failure names point at the contract.** `removing_an_item_that_is_not_in_the_cart_changes_nothing` failing is a two-second diagnosis; `test1` failing is an investigation.
- **Independent failures.** Three real defects produce three red tests, not one red test that hides the other two.
- **State over interaction.** `save` is asserted by reading the cart *back out of the repository*, so any implementation that persists the right data passes, and one that writes the wrong data fails. A mock `verify(save)` would do the opposite: it would fail on a correct refactor and pass on a wrong write.
- **Each assertion is specific.** `containsExactly(line(...))` distinguishes "item added" from "item added with wrong price" from "item added twice" — `assertTrue(size > 0)` does not.
- **No shared mutable fixture.** Fresh cart and repository per test, so no ordering dependency and no need for a `@BeforeEach` that quietly accumulates state.

If the team genuinely wants the end-to-end walkthrough (add → remove → save → reload), keep it as an *additional* scenario test with a name that says which property it guarantees:

```java
@Test
void a_cart_survives_a_save_and_reload_after_an_item_was_removed() { ... }
```

That is a scenario, honestly labelled. It is not a substitute for per-behaviour unit tests, and it is not `test1`.

**Two design questions this test exposes**, worth settling before writing the code: does `remove` decrement quantity or delete the line, and should `save` live on the cart at all (persistence on the aggregate is usually a smell — a repository or an explicit application service usually owns it). The test can only be as precise as the decision behind it.
