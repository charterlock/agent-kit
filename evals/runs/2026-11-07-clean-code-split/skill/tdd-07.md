Ce test fait trois choses à la fois et ne dit pas laquelle il vérifie. Je n'ai que ta description, pas le corps du test, donc je me base sur ce que tu décris. Je n'ai pas compilé ni lancé de test.

**Le symptôme**

- **Le nom** : `test1` ne révèle aucune intention. Quand il échoue, le rapport de CI ne dit rien de ce qui est cassé. (Clean Code, tableau des noms, p. 18 : révéler l'intention.)
- **Plusieurs concepts dans un seul test** : `add`, `remove` et `save` sont trois comportements distincts. Le livre demande un concept par test (p. 131-132). Une assertion par test n'est pas l'enjeu ici, c'est le nombre de concepts. « One assert per test » reste une heuristique (p. 130-131).
- **Diagnostic dégradé** : si `add` échoue, on ne sait pas si `remove` et `save` fonctionnent. Le test s'arrête au premier échec et masque le reste.
- **Couplage entre étapes** : `remove` suppose qu'un `add` précédent a réussi, `save` suppose un état construit plus haut. Le test n'est plus indépendant (F.I.R.S.T., p. 132-133) : il ne peut pas être lu ni relancé seul.
- **Raisons de casser multiples** : une modification de `save` (par exemple le format de persistance) fait échouer le test de `add`. C'est le signe qu'il répond à plusieurs acteurs (SRP appliqué aux tests, p. 138-140, transposé).
- **`save` probablement hors unité** : si `save` touche une vraie base ou le disque, le test est lent et fragile. Il faut le vérifier. Si c'est le cas, c'est une question de dépendance à injecter (un faux repository en mémoire), pas seulement de nommage (critère « tester sans démarrer la base » de la grille des cinq questions).

**Le changement minimal**

Découper en trois tests, chacun nommé par son comportement, chacun avec son propre arrangement. Le squelette suivant est illustratif : l'API exacte (`ShoppingCart`, `Item`, le repository) est supposée, à adapter à votre code.

```java
@Test
void addingAnItemPutsItInTheCart() {
    var cart = new ShoppingCart();
    var item = new Item("livre", price(12));

    cart.add(item);

    assertThat(cart.items()).containsExactly(item);
}

@Test
void removingAnItemTakesItOutOfTheCart() {
    var cart = new ShoppingCart();
    var item = new Item("livre", price(12));
    cart.add(item);

    cart.remove(item);

    assertThat(cart.items()).isEmpty();
}

@Test
void savingTheCartPersistsItsItems() {
    var repository = new InMemoryCartRepository();
    var cart = new ShoppingCart(repository);
    cart.add(new Item("livre", price(12)));

    cart.save();

    assertThat(repository.load(cart.id()).items()).hasSize(1);
}
```

Pourquoi ce découpage plutôt qu'un autre : chaque test n'a plus qu'une raison d'échouer, son nom dit ce qu'il vérifie, et l'arrangement est explicite donc lisible sans ouvrir la classe. La duplication de l'arrangement reste faible ; si elle grandit, extraire une fonction de construction (DSL de test, p. 127), pas une classe de base.

Si tu veux garder le scénario complet (ajouter, retirer, sauver dans l'ordre), c'est possible, mais il doit alors être nommé comme scénario (`cartSurvivesAddRemoveAndSave`) et ne pas prétendre tester trois unités. Clean Code dit ce qu'il faut améliorer ; pour l'ordre d'écriture (test rouge d'abord), c'est `tdd-by-example`.

**La preuve**

Non faite. Il faut lancer les trois tests, vérifier qu'ils échouent avant l'implémentation (ou en les cassant volontairement), puis vérifier que le comportement observable du code de production n'a pas changé. Je n'ai rien exécuté.

**Ce qui n'a pas été touché**

- Je n'ai pas vu le code réel : si `save` utilise une vraie base, si l'API diffère, ou si le test a un `@BeforeEach` qui change le tableau, il faut le reprendre.
- Je n'ai pas évalué l'architecture de `save` (où vit la persistance, qui dépend de qui). Si `save` mélange logique métier et détail de stockage, c'est une question de frontière : charger `clean-architecture`.

**Passage de relais**

- Si `save` est couplé à la base, la correction de fond est dans `clean-architecture` (frontière de persistance).
- Si l'on veut écrire ces tests dans l'ordre rouge-vert-refactor, c'est `tdd-by-example`.
