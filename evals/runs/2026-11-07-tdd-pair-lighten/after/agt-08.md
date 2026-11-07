Je charge `tdd-by-example`. L'entrée est un **comportement isolé** (entrée B) : pas de US, donc pas de `outside-in-tdd` ni de scénarios `S<n>` à lier. Aucun outil n'est disponible ici : je décris les actions et les sorties attendues, sans les avoir exécutées.

## Étape 0 : trois lignes d'intention

- **Où** : `stack.py`, classe `Stack` ; test dans `tests/test_stack.py`. Structure en mémoire, pas de couche à choisir.
- **Mot du domaine** : « pile », `push`, `pop`, `EmptyStackError`.
- **Frontière franchie** : aucune (pas d'I/O, pas de réseau, pas de base). Donc pas de déclaration `docs/architecture/boundaries.md` à écrire pour cette tranche.

## Étape 1 : lire le code et identifier la suite

Commandes :

```
cat stack.py
ls tests/
pytest -q
```

Sorties attendues (à vérifier) :
- `stack.py` : une classe `Stack` avec `push` seul.
- `tests/` : des fichiers de test existants, ou rien.
- `pytest -q` : la suite existante passe (`N passed`). Ce résultat est la **baseline** de la suite (règle 11).

Commande de frontière (`<boundary-command>`) : je ne l'ai pas. Je la chercherai dans `docs/agent-kit/boundaries.md` et la config du projet. Si elle n'existe pas, la porte `design-gate` rendra `NON PROUVÉ` en fin de cycle. Cela ne bloque pas le premier rouge, car aucune frontière n'est franchie.

## Étape 2 : Test List

- [ ] T1 : `pop()` sur une pile non vide renvoie le dernier élément poussé.
- [ ] T2 : deux `push` puis deux `pop` renvoient les éléments dans l'ordre LIFO.
- [ ] T3 : `pop()` sur une pile vide lève `EmptyStackError`.

Hypothèse à faire valider (règle 10, non codée) : pile vidée par `pop` successifs, puis `pop` de nouveau → `EmptyStackError`. C'est un cas de T3 ; je le proposerai à la validation avant de le coder.

## Étape 3 : prochain test, T1

Choix : T1, le plus petit test qui apprend quelque chose et qu'on sait rendre vert.

Test écrit d'abord, dans `tests/test_stack.py` :

```python
from stack import Stack


def test_pop_returns_last_pushed_element():
    stack = Stack()
    stack.push(1)
    assert stack.pop() == 1
```

Commande : `pytest -q tests/test_stack.py`

Rouge attendu :

```
E   AttributeError: 'Stack' object has no attribute 'pop'
1 failed
```

Raison exacte : la méthode `pop` n'existe pas encore. C'est le bon échec : le test atteint l'appel et échoue à cause du comportement absent.

## Étape 4 : implémentation, T1

Stratégie : **Fake It** (une constante qui ne vaut que pour ce test).

```python
def pop(self):
    return 1
```

Commande : `pytest -q tests/test_stack.py`

Vert attendu : `1 passed`.

Duplication restante : aucune. La constante n'est pas refactorable ; le pas suivant est un second test (Triangulate).

## Étape 5 : T2, triangulation

Test écrit d'abord :

```python
def test_pop_returns_elements_in_lifo_order():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    assert stack.pop() == 2
    assert stack.pop() == 1
```

Rouge attendu :

```
E   assert 1 == 2
1 failed, 1 passed
```

Raison exacte : la constante `return 1` renvoie le premier élément et non le dernier. Le rouge est sur la bonne assertion.

Implémentation : je lis la structure de stockage choisie dans `stack.py` et j'écris le `pop` réel qui renvoie le dernier élément (stratégie **Obvious Implementation** une fois que le stockage est connu). Vert attendu : `2 passed`.

Refactor du cycle : noms et duplication, selon ce qui reste visible dans le diff.

## Étape 6 : T3

Test écrit d'abord, avec l'import à l'intérieur de la fonction pour que T1 et T2 ne cassent pas à la collecte :

```python
import pytest


def test_pop_on_empty_stack_raises_empty_stack_error():
    from stack import EmptyStackError

    with pytest.raises(EmptyStackError):
        Stack().pop()
```

Rouge attendu :

```
E   ImportError: cannot import name 'EmptyStackError' from 'stack'
1 failed, 2 passed
```

Raison exacte : la classe d'exception n'existe pas encore. Le rouge est légitime : c'est le comportement demandé qui manque.

Implémentation : ajouter `class EmptyStackError(Exception): pass` dans `stack.py`, puis lever cette exception dans `pop` quand la pile est vide. Vert attendu : `3 passed`.

## État

- Test List : T1 vert, T2 vert, T3 à écrire puis faire passer. Les items sont à cocher au fil des cycles.
- Scénarios découverts non traités : « pop après vidage » (à valider).
- Frontière : aucune. Commande de frontière à obtenir pour la porte finale.

## Prochaine action

Lancer `pytest -q tests/test_stack.py` pour confirmer le rouge de T1 (`AttributeError: 'Stack' object has no attribute 'pop'`) avant toute modification de `stack.py`.

Pour la porte de frontière, il me faut : la commande `<boundary-command>` (ou confirmation qu'il n'y en a pas pour ce projet).
