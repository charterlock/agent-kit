## S1 — Export nominal : test d'acceptation pytest

Le scénario arrive avec son identifiant `S1` : je le projette tel quel, sans le reformuler ni le renuméroter (règle 9). Je ne montre donc pas de reformulation d'exigence ni de raffinage (points 1 et 4 sautés).

### Test

Fichier proposé : `tests/acceptance/test_s1_export_nominal.py`

```python
import csv
from decimal import Decimal

from facturation import Facture, exporter_mois_csv  # noms supposés, à adapter au projet

NB_FACTURES = 1248
TOTAL_HT = Decimal("2341780.00")


def factures_mars_2026():
    # 1 247 factures à 1 876,43 € HT + 1 facture à 1 871,79 € HT = 2 341 780,00 € HT
    montants = [Decimal("1876.43")] * 1247 + [Decimal("1871.79")]
    return [
        Facture(numero=f"FA-2026-03-{i:04d}", date="2026-03-15", montant_ht=montant)
        for i, montant in enumerate(montants, start=1)
    ]


def test_S1_export_nominal_mars_2026_en_csv(tmp_path):
    # Given 1 248 factures émises en mars 2026 pour 2 341 780,00 € HT
    factures = factures_mars_2026()
    chemin = tmp_path / "mars-2026.csv"

    # When j'exporte mars 2026 en CSV
    resultat = exporter_mois_csv(factures, mois="2026-03", chemin=chemin)

    # Then le fichier contient 1 248 lignes
    with chemin.open(encoding="utf-8", newline="") as fichier:
        lignes = list(csv.DictReader(fichier))
    assert len(lignes) == NB_FACTURES

    # Then le total affiché vaut 2 341 780,00 € HT
    assert resultat.total_ht_affiche == TOTAL_HT
```

### Commande qui le prouve

```
pytest tests/acceptance/test_s1_export_nominal.py -v
```

Attendu : un test `test_S1_export_nominal_mars_2026_en_csv` au statut `PASSED`. Sans implémentation, il doit échouer (`ImportError` ou `AttributeError`), ce qui valide qu'il est bien rouge avant le code.

### Ce que je n'ai pas fait / ce que je n'ai pas changé

- **Le texte du scénario S1 n'est pas modifié** : mêmes chiffres (1 248, 2 341 780,00 € HT, mars 2026), même formulation Given/When/Then, même identifiant `S1`.
- **Aucun fichier du dépôt n'a été ouvert ni modifié** : je n'ai pas lu le code d'export existant ni vérifié les noms réels. Les imports `Facture`, `exporter_mois_csv` et l'attribut `total_ht_affiche` sont **supposés** et doivent être alignés sur l'API réelle.
- **Hypothèse de format CSV** : j'ai compté 1 248 lignes de données en supposant un en-tête. Si le fichier n'a pas d'en-tête et que « lignes » inclut tout, il faut ajuster l'assertion.
- **Pas de logique métier répliquée** : le test ne recalcule pas la TVA ni le total ; il vérifie le résultat observable (nombre de lignes et total affiché).
- **Je n'ai pas exécuté la commande pytest** : je n'avais pas accès à l'exécution dans ce contexte. La preuve reste à produire en local.
- **Pas de `sleep`, pas d'UI** : le test passe directement par le point d'entrée d'export.
