# Test d'acceptation S1 — Export nominal (pytest)

Je n'ai pas inspecté le projet : les noms ci-dessous (`billing.export`, `billing.testing.make_invoice`, fixture `repo`, résultat `.csv` / `.total_label`) sont des hypothèses à aligner sur le code réel. Le test est écrit pour être rouge d'abord (TDD) : tant que l'API n'existe pas, il échoue à l'import.

Fichier proposé : `tests/acceptance/test_s1_export_nominal.py`

```python
import csv
import io
from datetime import date
from decimal import Decimal

import pytest

from billing.export import export_monthly_invoices_csv
from billing.testing import make_invoice

EXPECTED_COUNT = 1248
EXPECTED_TOTAL_HT = Decimal("2341780.00")
EXPECTED_TOTAL_LABEL = "2 341 780,00 € HT"


@pytest.fixture
def march_2026_invoices(repo):
    # 1247 factures à 1 876,00 € HT + 1 facture à 2 408,00 € HT = 2 341 780,00 € HT
    invoices = [
        make_invoice(issued_on=date(2026, 3, 1 + i % 31), amount_ht=Decimal("1876.00"))
        for i in range(1247)
    ]
    invoices.append(make_invoice(issued_on=date(2026, 3, 15), amount_ht=Decimal("2408.00")))
    for invoice in invoices:
        repo.add(invoice)
    return invoices


def test_s1_export_nominal_mars_2026(march_2026_invoices):
    # Étant donné 1 248 factures émises en mars 2026 pour 2 341 780,00 € HT
    # Quand j'exporte mars 2026 en CSV
    result = export_monthly_invoices_csv(2026, 3)

    # Alors le fichier contient 1 248 lignes et le total affiché vaut 2 341 780,00 € HT
    rows = list(csv.DictReader(io.StringIO(result.csv), delimiter=";"))
    assert len(rows) == EXPECTED_COUNT
    assert sum(Decimal(row["montant_ht"]) for row in rows) == EXPECTED_TOTAL_HT
    assert result.total_label == EXPECTED_TOTAL_LABEL
```

Commande qui fait foi :

```sh
pytest tests/acceptance/test_s1_export_nominal.py -v
```

Résultat attendu : un échec tant que l'export n'existe pas (ImportError ou assertion), puis un succès une fois l'implémentation en place. Je n'ai pas exécuté cette commande.

Ce que je n'ai pas modifié :
- aucun code de production (`billing/` intact) ;
- aucun test existant, ni `conftest.py`, ni configuration pytest (`pytest.ini`, `pyproject.toml`) ;
- aucune dépendance ajoutée (pas de `behave` ni `pytest-bdd`, conformément au choix pytest seul) ;
- aucun fichier hors de `tests/acceptance/test_s1_export_nominal.py` (et les fichiers de sortie demandés).
