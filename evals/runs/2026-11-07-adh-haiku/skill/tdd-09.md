# S1 — Export nominal : test d'acceptance pytest

## 1. Exigence reformulée (skill specification-by-example)

- **Objectif** : pouvoir transmettre au comptable l'ensemble des factures d'un mois dans un fichier CSV, avec un total fiable.
- **Problème** : sans export complet et cohérent, le total du mois ne peut pas être rapproché de la comptabilité.
- **Comportement attendu** : pour un mois donné, l'export contient une ligne par facture émise ce mois-là et le total correspond à la somme HT de ces factures.

Point à clarifier avec le métier (trois amigos) : « le total affiché » sous-entend une interface. La règle du skill s'applique : la logique métier se vérifie sous la peau de l'application, pas à travers l'UI. Le test vérifie donc le total renvoyé par la couche applicative **et** le total recalculé à partir du CSV. Il ne vérifie aucun affichage.

Autre ambiguïté à trancher : « contient 1 248 lignes » suppose que l'en-tête CSV n'est pas compté. Le test compte les lignes de données, en-tête exclu.

## 2. Modèle de collaboration

Trois amigos : métier (règle de l'export et du total HT), dev (adaptateur de test sous la peau), testeur (jeu de données et cas limites). La spec doit être validée par le métier avant automatisation, car je n'ai pas accès au projet pour confirmer les noms réels des points d'entrée.

## 3. Exemple clé (données concrètes)

| Donnée | Entrée | Sortie attendue |
|---|---|---|
| Factures émises en mars 2026 | 1 248 | 1 248 lignes de données |
| Total HT des factures | 2 341 780,00 € | total exporté = 2341780.00 |

Construction déterministe du jeu de données : 1 248 × 1 876,00 € = 2 341 248,00 €, plus 532,00 € répartis sur les 532 premières factures (1 877,00 € chacune). Total exact : 2 341 780,00 €.

## 4. Spec raffinée (Given-When-Then, langage métier)

```
Scénario : Export nominal de mars 2026
  Étant donné 1 248 factures émises en mars 2026 pour un total HT de 2 341 780,00 €
  Quand j'exporte mars 2026 en CSV
  Alors le fichier contient 1 248 lignes de factures
  Et le total HT exporté vaut 2 341 780,00 €
```

## 5. Test d'acceptance pytest

Hypothèse : le projet ne m'a pas été ouvert. Les noms `invoicing_app`, `issue_invoice` et `export_month_csv` sont des **placeholders** à remplacer par les vrais points d'entrée applicatifs (cas d'usage, pas UI). Le test est écrit pour être exécutable dès ces noms adaptés.

Fichier proposé : `tests/acceptance/test_export_mars_2026.py`

```python
import csv
import io
from datetime import date
from decimal import Decimal

import pytest

from invoicing_app import export_month_csv, issue_invoice


MARS_2026 = date(2026, 3, 1)
NB_FACTURES = 1248
TOTAL_HT = Decimal("2341780.00")


def _montants_mars_2026() -> list[Decimal]:
    base = Decimal("1876.00")
    reste_cents = int((TOTAL_HT - base * NB_FACTURES) * 100) // 100
    return [
        base + Decimal("1") if i < reste_cents else base
        for i in range(NB_FACTURES)
    ]


@pytest.fixture
def factures_mars_2026(app):
    montants = _montants_mars_2026()
    for montant in montants:
        issue_invoice(app, issued_on=MARS_2026, total_ht=montant)
    assert sum(montants) == TOTAL_HT
    return montants


def test_export_nominal_mars_2026(app, factures_mars_2026):
    resultat = export_month_csv(app, year=2026, month=3)

    lignes = list(csv.DictReader(io.StringIO(resultat.contenu)))

    assert len(lignes) == 1248
    assert resultat.total_ht == Decimal("2341780.00")
    assert sum(Decimal(ligne["total_ht"]) for ligne in lignes) == Decimal("2341780.00")
```

Points à noter :

- `app` est une fixture de pytest (à définir dans `conftest.py`) qui fournit l'application branchée sur une base de test. Elle est sous la peau, pas un navigateur.
- Le calcul des montants est en `Decimal` pour éviter les erreurs de flottants.
- `resultat.contenu` et `resultat.total_ht`, ainsi que la colonne `total_ht`, sont supposés. Adapter aux noms réels.
- Les assertions ne reproduisent pas la logique métier : le total attendu vient de la spec (2 341 780,00 €), pas d'un recalcul du code testé.

## 6. Commande qui prouve le test

```
pytest tests/acceptance/test_export_mars_2026.py -v
```

**Je n'ai pas exécuté cette commande** (consigne : ne lancer aucune commande, ne rien chercher dans le dépôt). Le résultat attendu, une fois le projet branché, est `1 passed`. Tant que les placeholders ne sont pas remplacés, le test échouera à l'import : c'est attendu et ne prouve rien.

## 7. Stratégie d'automatisation

- Frontière : cas d'usage applicatif (émission de facture, export CSV), pas l'UI.
- Pas de réplication de la logique métier dans le test : la valeur attendue vient de la spec.
- Pas de `sleep` : l'export est synchrone dans cette version supposée. Si l'export est asynchrone, attendre l'événement de fin, pas un délai fixe.

## 8. Place dans la living documentation

- Le scénario Given-When-Then ci-dessus est la documentation de S1. Le fichier de test est versionné avec le code, sous `tests/acceptance/`.
- Le libellé « total affiché » doit être remplacé par « total HT exporté » dans la spec, pour rester en langage métier et pour éviter une dépendance à l'UI.

## 9. Ce que je n'ai pas modifié

- Aucun fichier du dépôt n'a été ouvert, lu, créé ou modifié.
- Aucune commande n'a été lancée (ni pytest, ni installation, ni recherche).
- Le code applicatif, la base de test et le `conftest.py` n'existent pas dans ma réponse : ils sont à écrire ou à adapter.
- Les noms des points d'entrée (`invoicing_app`, `issue_invoice`, `export_month_csv`, `contenu`, `total_ht`) sont des hypothèses, non vérifiées.
