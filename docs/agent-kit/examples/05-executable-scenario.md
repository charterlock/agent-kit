# Scénario exécutable — de la US au test qui le prouve

*Exemple fictif. Le scénario `S1` de [l'US prête](02-user-story.md) est lié à un test
d'acceptation, puis projeté en Gherkin. Aucun test n'est réellement exécuté : l'exemple
montre la forme de la liaison et du rapport, pas une sortie de runner.*

**Scénario canonique — `docs/us/01-export-factures-csv.md` :**

```text
### S1 — Export nominal
Étant donné 1 248 factures émises en mars 2026 pour 2 341 780,00 € HT
Quand j'exporte mars 2026 en CSV
Alors le fichier contient 1 248 lignes et le total affiché vaut 2 341 780,00 € HT
```

La US reste la spécification. Le test ci-dessous est une **projection** : il porte
l'identifiant, les valeurs concrètes et le résultat observable, sans reformuler le
scénario.

## 1. Liaison par défaut — test nommé

`docs/us/00-index.md` déclare la convention :

```text
## Exécution

| Champ | Valeur |
|---|---|
| Commande de test | `pytest -q` |
| Dossier des tests | `tests/` |
| Liaison par défaut | `test-nommé` |
| Filtre par scénario | `-k S{n}` |
```

Le test d'acceptation :

```python
# tests/acceptance/test_export_factures.py
from datetime import date

from app.export import exporter


def test_s1_export_nominal_1248_factures():
    fichier = exporter(date(2026, 3, 1), date(2026, 3, 31))

    assert len(fichier.lignes) == 1248
    assert fichier.total == "2 341 780,00 € HT"
```

La preuve attendue :

```console
$ pytest -q tests/acceptance/test_export_factures.py -k S1
1 passed
```

Le nom du test contient `S1` ; le filtre `-k S1` exécute ce scénario seul. C'est un test
d'acceptation : il parle en vocabulaire métier et vérifie le résultat observable, pas le
détail d'implémentation de l'export.

## 2. Variante — projection Gherkin

Si le projet a déjà un runner BDD, le même scénario devient :

```gherkin
# tests/features/export_factures.feature
@S1
Fonctionnalité: Export des factures d'un mois
  Scénario: Export nominal
    Étant donné 1 248 factures émises en mars 2026 pour 2 341 780,00 € HT
    Quand j'exporte mars 2026 en CSV
    Alors le fichier contient 1 248 lignes et le total affiché vaut 2 341 780,00 € HT
```

```python
# tests/steps/export_steps.py
from datetime import date

from behave import then, when

from app.export import exporter


@when("j'exporte {mois} en CSV")
def export_mois(context, mois):
    annee, numero = mois.split()
    context.fichier = exporter(date(int(annee), 3, 1), date(int(annee), 3, 31))


@then("le fichier contient {nombre:d} lignes et le total affiché vaut {total}")
def verifie_export(context, nombre, total):
    assert len(context.fichier.lignes) == nombre
    assert context.fichier.total == total
```

La preuve attendue :

```console
$ behave tests/features/export_factures.feature --tags @S1
1 scenario passed
```

Le `.feature` vit dans `tests/features/`, pas dans `docs/us/`. `@S1` est la clé de
liaison ; la step definition est le code exécutable. **Sans step definition ni runner, le
`.feature` ne prouve rien** : il est classé `spec seule`.

## 3. Le rapport `/verify-us`

```text
### Verdict

CONFORME — S1 est lié à un test d'acceptation vert, et le diff n'implémente rien du hors-périmètre.

### Couverture des scénarios

| Scénario | Type | Liaison (fichier:ligne) | Vert ? | Asserte ? | Rouge d'abord ? | Preuve |
|---|---|---|---|---|---|---|
| S1 | test nommé | tests/acceptance/test_export_factures.py:7 | oui | oui (1 248 lignes, total `2 341 780,00 € HT`) | oui (`AssertionError` sur la base) | `pytest -q … -k S1` → 1 passed ; sur la base : 1 failed |

### Scénarios non couverts

Aucun.

### Spécifications sans preuve exécutable

Aucune : le `.feature` de la variante Gherkin n'est pas utilisé dans ce projet.
```

## 4. Ce que l'exemple ne prouve pas

- **La sensibilité fine du test** : il asserte les valeurs du scénario, mais une assertion
  peut rester trop faible. C'est l'objet de `mutation-testing`.
- **L'ordre de travail** : le rouge sur la base prouve que le test échoue sans le diff, pas
  qu'il a été écrit avant le code. Cette preuve vient de `tdd-pair`.
- **L'équivalence sémantique US ↔ test** : l'exemple conserve les valeurs, pas chaque mot.
- **L'exécution réelle** : les sorties `1 passed` et `1 scenario passed` sont des formes de
  preuve attendues, pas des sorties produites par le kit.
