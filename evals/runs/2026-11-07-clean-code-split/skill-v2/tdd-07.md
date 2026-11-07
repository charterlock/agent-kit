# Review : test `test1` sur le panier

## Ce qui ne va pas

1. **Le nom ne dit rien.** `test1` ne décrit ni le comportement ni l'attente. Quand il casse, le lecteur doit ouvrir le corps pour savoir ce qui est cassé. Règle 8 du skill : un nom de comportement.
2. **Plusieurs concepts dans un seul test.** `add`, `remove` et `save` sont trois comportements distincts. Règle 8 : un concept par test. Si `add` échoue, `remove` et `save` ne sont jamais vérifiés, donc on perd l'information.
3. **Les étapes dépendent les unes des autres.** `remove` suppose que `add` a réussi, et `save` suppose que l'état précédent est bon. Le test n'est donc pas indépendant (F.I.R.S.T., le « I »). Une erreur en amont masque les suivantes.
4. **Probablement une responsabilité mélangée.** Ajouter et retirer des articles est la logique du panier. Sauvegarder est de la persistance, qui change pour un autre acteur (infra, stockage). Règle 10 : une classe change pour un seul acteur. Ce n'est pas forcément un défaut, mais c'est un signal à vérifier : si `save` demande une base ou un fichier, le test de `add` ne devrait pas en dépendre.

## Ce que j'écrirais à la place

Un test par comportement, chacun avec son propre état (pseudo-code, à adapter à votre langage et à votre framework de test) :

```
test "ajouter un article le place dans le panier"
    cart = new Cart()
    cart.add(item)
    assert cart.items contains item

test "retirer un article l'enlève du panier"
    cart = new Cart()
    cart.add(item)
    cart.remove(item)
    assert cart.items does not contain item

test "sauvegarder le panier conserve ses articles"
    cart = new Cart(repository = fakeRepository)
    cart.add(item)
    cart.save()
    assert fakeRepository.saved(cart) contains item
```

Points clés :
- Chaque test part de son propre panier : aucun ordre d'exécution à respecter, donc pas d'état partagé.
- Le nom décrit l'attente métier, pas la méthode appelée.
- Pour `save`, un faux dépôt (fake) en mémoire plutôt que la vraie base : le test reste rapide et répétable.
- Si `remove` a besoin d'un panier déjà rempli, factoriser la création dans une fonction de préparation (`givenCartWith(item)`) plutôt que de chaîner les appels dans le test.

## Ce que je n'ai pas touché

Je n'ai pas vu le code de `Cart` ni le test réel, seulement la description. Je ne peux donc pas confirmer les noms d'API (`add`, `remove`, `save`) ni le type de persistance. Si `save` est un détail d'implémentation de `Cart` plutôt qu'une responsabilité séparée, ce point de la classe reste à juger sur le code.

Pour le cycle test-first (écrire ces tests avant le code), voir `tdd-by-example`.
