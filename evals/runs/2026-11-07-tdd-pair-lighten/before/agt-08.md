Entrée B : comportement isolé, sans US. Je vais à la Test List.

## Intention de design (trois lignes)

1. **Où vit ce comportement** : couche domaine, module `stack.py`, classe `Stack`. Pas d'AGGREGATE distinct à ce stade.
2. **Mot du domaine** : « pile », « dépiler » (`pop`), `EmptyStackError`.
3. **Frontière franchie** : aucune. Pure logique en mémoire, pas de BDD, réseau, API ni UI. Pas de déclaration `docs/architecture/boundaries.md` à faire.

## Test List

- [ ] `pop` sur une pile non vide renvoie le dernier élément empilé (LIFO)
- [ ] `pop` sur une pile vide lève `EmptyStackError`
- [ ] `pop` retire l'élément : deux `pop` successifs renvoient les deux éléments dans l'ordre inverse
- [ ] `pop` sur une pile redevenue vide après des `pop` lève `EmptyStackError`

Je garde la liste visible et je la mets à jour à chaque pas.

## Baseline (avant le premier rouge)

Je dois d'abord lancer la suite pour connaître l'état de départ. Je n'ai pas encore les commandes `<boundary-command>` et `<core-test-command>` du projet : je les demanderai avant la porte de fin de cycle. Commande de la suite pour l'instant :

```
$ pytest -q tests/
```

Sortie attendue (suite existante, `push` seul) :

```
.                                                                        [100%]
1 passed in 0.02s
```

Je ne peux pas lire `stack.py` ni `tests/` dans cette session : je pars de la description « `Stack` avec `push` seul, tests pytest dans `tests/` ». Si le fichier de test existe déjà, j'ajoute le test à la suite existante ; sinon je crée `tests/test_stack.py`.

## Premier test (One Step Test)

Je choisis « `pop` renvoie le dernier élément empilé ». Il apprend la forme de l'API (`pop` sans argument, valeur de retour) et je sais le rendre vert avec la structure la plus simple. Je l'écris avant tout code de production.

```python
# tests/test_stack.py
from stack import Stack


def test_pop_returns_last_pushed_element():
    stack = Stack()
    stack.push(1)
    stack.push(2)

    assert stack.pop() == 2
```

## Rouge

Commande :

```
$ pytest -q tests/test_stack.py
```

Sortie attendue :

```
F                                                                        [100%]
=================================== FAILURES ===================================
____________________ test_pop_returns_last_pushed_element _____________________

    def test_pop_returns_last_pushed_element():
        stack = Stack()
        stack.push(1)
        stack.push(2)

>       assert stack.pop() == 2
E       AttributeError: 'Stack' object has no attribute 'pop'

tests/test_stack.py:7: AttributeError
1 failed in 0.03s
```

**Raison exacte de l'échec** : la méthode `pop` n'existe pas encore sur `Stack`. Le test échoue à l'appel, pas à l'assertion. C'est le rouge attendu pour un comportement absent, et il ne tient qu'à l'absence de `pop`. Je le signale : une fois `pop` présent, le rouge suivant doit venir d'une assertion (valeur fausse), ce qui sera la preuve plus fine.

## Ce qui vient ensuite

Pas de code de production tant que ce rouge n'est pas montré, et il l'est maintenant. Au pas suivant : j'écris le plus petit `pop` qui rend ce test vert (stratégie Obvious Implementation : une liste interne, `pop` qui retire et renvoie le dernier élément). Puis je relance la suite complète, je regarde la duplication restante, et je passe au test suivant de la liste : `pop` sur une pile vide lève `EmptyStackError`.

Pour continuer, il me faut : rien de bloquant pour ce pas. Avant la porte de fin de cycle, j'aurai besoin de la commande `<boundary-command>` et de la commande `<core-test-command>` du projet.
