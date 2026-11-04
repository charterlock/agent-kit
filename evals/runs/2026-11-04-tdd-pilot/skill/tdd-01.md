# `shipping_cost(total: float) -> float` — en test-first

## 1. Test List (avant de commencer)

| # | Test | Ce qu'il apprend |
|---|------|------------------|
| 1 | `shipping_cost(50.0) == 0.0` | la frontière « au moins 50 » incluse : c'est le seul endroit où la fonction peut être fausse (off-by-one sur la comparaison) |
| 2 | `shipping_cost(49.99) == 5.0` | le côté strictement en dessous du seuil ; force la comparaison que le test 1 laisse invisible |
| 3 | version nulle : `shipping_cost(0.0) == 5.0` | total nul → traité comme « en dessous du seuil », pas de cas spécial |
| — | `shipping_cost(100.0) == 0.0` | **écarté** : même branche que le test 1, aucune information nouvelle. Ce n'est pas une suppression de test existant mais un test jamais écrit ; la confiance perdue est nulle, la branche `>= 50` est déjà couverte. |

Refactorings prévus : extraire le seuil `50` et le tarif `5` en constantes nommées dans le code de production, **sans** les importer dans les tests.

**Pourquoi le test 1 est le prochain pas (One Step Test)** : `shipping_cost` n'existe pas encore ; le test 1 crée la fonction *et* fixe la seule décision qui compte (le sens de l'inégalité). Il enseigne quelque chose (où est la frontière) et j'ai la certitude de pouvoir le faire passer. Choisir `shipping_cost(10.0) == 5.0` d'abord serait un pas plus gros pour moins d'information.

## 2. Le test (assertion d'abord)

```python
# test_shipping.py
def test_shipping_is_free_at_exactly_fifty():
    assert shipping_cost(50.0) == 0.0
```

L'assertion est écrite avant de construire l'entrée, la donnée est minimale (un seul total), concrète et déterministe, le nom décrit le comportement, et l'appel montre l'API telle qu'on veut la lire.

## 3. Le rouge — sortie exacte

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'shipping_cost' is not defined
```

Raison exacte : la fonction n'existe pas. Échec attendu, pas de code de modèle écrit avant.

## 4. Production — Fake It

```python
def shipping_cost(total: float) -> float:
    return 0.0
```

Stratégie : **Fake It**. Une constante suffit à faire passer le seul test existant ; généraliser ici (`total >= 50`) serait une généralisation sans test qui l'exige (règle dure 4). Test 1 → vert.

## 5. Deuxième test, puis Triangulate

```python
def test_shipping_costs_five_below_fifty():
    assert shipping_cost(49.99) == 5.0
```

Rouge, sortie exacte (le harnais n'émet pas de message sur une assertion Python nue) :

```
test 1 vert
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
AssertionError
```

Vérification manuelle de la valeur réelle : `shipping_cost(49.99)` renvoie `0.0`, attendu `5.0`.

Les deux exemples (50.0 → 0.0 et 49.99 → 5.0) rendent l'abstraction visible : c'est une comparaison, pas une constante. **Triangulate** est ici justifié parce que le design n'était pas visible, pas par réflexe — et il s'arrête là, deux exemples suffisent.

```python
def shipping_cost(total: float) -> float:
    return 0.0 if total >= 50.0 else 5.0
```

Les deux tests passent. Version nulle (`shipping_cost(0.0)`) : la branche `else` la couvre déjà, la valeur renvoyée est `5.0` — test 3 encore dans la liste, non écrit.

## 6. Duplication restante et refactoring

Duplication de donnée : `50.0` et `5.0` sont des littéraux nus dans le code de production. Refactoring (toujours au vert) :

```python
FREE_SHIPPING_THRESHOLD = 50.0
STANDARD_SHIPPING_COST = 5.0


def shipping_cost(total: float) -> float:
    return 0.0 if total >= FREE_SHIPPING_THRESHOLD else STANDARD_SHIPPING_COST
```

Point volontaire : les tests **gardent** leurs littéraux `50.0`, `49.99`, `5.0`. Importer les constantes de production dans les tests créerait une dépendance test → code qui rendrait le test incapable de détecter une erreur sur la valeur du seuil (il bougerait avec elle). La duplication entre test et code est ici une redondance *utile* ; celle qui devait disparaître était la duplication de sens à l'intérieur du code.

Vérification après refactoring (comportement inchangé) :

```
5.0 5.0 0.0 0.0
2 tests verts
```

## 7. État du vert

- **Verts** : `test_shipping_is_free_at_exactly_fifty` (50.0 → 0.0), `test_shipping_costs_five_below_fifty` (49.99 → 5.0).
- **Dans la liste, non écrits** : version nulle 0.0 → 5.0 (couvert par la même branche, à écrire seulement si le métier distingue « commande vide »).
- **Hors périmètre assumé** : aucun test sur 100.0 → 0.0 (pas d'information nouvelle).
- **Non vérifié, à dire** : montants en `float`. Le calcul reste déterministe ici (comparaison à un seuil, pas d'arithmétique), mais un vrai système de facturation devrait utiliser `Decimal` ; je ne prétends pas que ces tests valident l'arrondi monétaire.
- **Limite de la méthode** : ces tests montrent que la fonction fait ce que j'ai décidé, pas que la règle métier « 50 » est la bonne. TDD est un attracteur, pas une garantie de correction.
