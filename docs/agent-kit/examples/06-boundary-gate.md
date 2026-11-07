# Porte de frontière — quand le test est vert et la dépendance inversée

*Exemple fictif. Le domaine de la clôture mensuelle importe l'ORM pour aller plus vite. La
suite est verte, la revue n'a pas encore commencé, et la porte `design-gate` refuse le diff.
Aucune commande n'est réellement exécutée : l'exemple montre la forme de la déclaration, de
la preuve et du retour au cycle, pas une sortie d'outil.*

Le contrat complet est dans [Frontières de code](../boundaries.md). Le scénario `S1` vient
de [l'US prête](02-user-story.md) ; le test qui le porte est décrit dans [le scénario
exécutable](05-executable-scenario.md).

## 1. La déclaration du projet

`docs/architecture/boundaries.md` :

```text
## Couches

| Couche | Chemins | Possède | Ne peut pas importer |
|---|---|---|---|
| domaine | src/domain/ | entités, invariants, ports du domaine | src/application/, src/adapters/, sqlalchemy, fastapi |
| application | src/application/ | cas d'usage, ports de sortie | src/adapters/, sqlalchemy, fastapi |
| adaptateurs | src/adapters/ | implémentations des ports | — |

## Ports

| Port | Propriétaire | Adaptateurs | Preuve |
|---|---|---|---|
| InvoiceExporter | domaine | CsvInvoiceExporter | le port est dans src/domain/, l'adaptateur l'importe |
| InvoiceRepository | application | SqlInvoiceRepository | idem |

## Commandes

| Champ | Valeur |
|---|---|
| Commande de frontière | `lint-imports` |
| Commande du cœur | `pytest -q tests/unit` |
| Baseline | 2026-11-07, 0 violation, aucune dette |
```

La baseline est verte : le projet n'a aucune dette de frontière au départ. La porte pourra
donc échouer sur toute violation nouvelle.

## 2. Le diff qui passe les tests

`src/domain/invoice.py` :

```python
from sqlalchemy.orm import Mapped, mapped_column

from src.adapters.db.models import InvoiceRow


class Invoice:
    def __init__(self, number: str, total_cents: int) -> None:
        self.number = number
        self.total_cents = total_cents

    def export_row(self) -> InvoiceRow:
        return InvoiceRow(number=self.number, total_cents=self.total_cents)
```

Le test d'acceptation `S1` est vert : l'export produit bien 1 248 lignes et le bon total.
Le test unitaire du domaine est vert aussi, parce que la base est démarrée dans l'environnement
de test. La suite complète passe.

```console
$ pytest -q
1248 passed
```

C'est exactement le piège : **un test vert ne prouve pas le sens d'un import**. Le domaine
connaît l'ORM et l'adaptateur ; la Dependency Rule est inversée.

## 3. La porte sur le diff

`tdd-pair` a capturé la baseline avant le premier rouge :

```console
$ lint-imports > /tmp/boundary-baseline.txt; echo $?
0
```

La porte `design-gate` exécute les commandes déclarées sur le diff :

```console
$ lint-imports
src/domain/invoice.py:1: Import of 'sqlalchemy.orm' is not allowed in layer 'domain'.
src/domain/invoice.py:3: Import of 'src.adapters.db.models' is not allowed in layer 'domain'.
2 violations found.
$ echo $?
1
```

```console
$ pytest -q tests/unit
1 failed
FAILED tests/unit/test_invoice.py::test_domain_has_no_infrastructure
```

```console
$ git diff --name-only --diff-filter=ACM | grep -E '^(src/domain|src/application)/' | xargs grep -lE 'sqlalchemy|fastapi|src/adapters'
src/domain/invoice.py
```

```console
$ grep -rn "class InvoiceRow" src/domain src/adapters
src/adapters/db/models.py:4:class InvoiceRow(Base):
```

Quatre preuves échouent : P1 (sens des imports), P2 (provenance du port — `InvoiceRow`
est déclaré dans l'adaptateur), P3 (cœur sans infrastructure) et P4 (périmètre du diff).
La baseline était verte ; les deux violations sont **nouvelles**.

## 4. Le verdict et le retour au cycle

```text
design-gate — ÉCHEC
Baseline : 0 violation
Diff : 2 violations nouvelles
  - src/domain/invoice.py:1  sqlalchemy.orm
  - src/domain/invoice.py:3  src.adapters.db.models
Décision : fail → tdd-pair (on corrige dans le cycle, pas dans la revue)
```

Le relecteur n'est pas appelé. Il n'a pas à dépenser une revue sur une frontière déjà
franchie ; le cycle doit produire un diff qui tient la règle.

## 5. Le diff corrigé

Le port est déclaré dans le domaine ; l'adaptateur l'implémente et importe le port.

`src/domain/invoice.py` :

```python
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class InvoiceRow:
    number: str
    total_cents: int


class InvoiceExporter(Protocol):
    def export(self, invoice: "Invoice") -> InvoiceRow: ...


class Invoice:
    def __init__(self, number: str, total_cents: int) -> None:
        self.number = number
        self.total_cents = total_cents

    def to_row(self) -> InvoiceRow:
        return InvoiceRow(number=self.number, total_cents=self.total_cents)
```

`src/adapters/csv/exporter.py` :

```python
from src.domain.invoice import Invoice, InvoiceExporter, InvoiceRow


class CsvInvoiceExporter(InvoiceExporter):
    def export(self, invoice: Invoice) -> InvoiceRow:
        return invoice.to_row()
```

`src/adapters/db/models.py` :

```python
from sqlalchemy.orm import Mapped, mapped_column

from src.domain.invoice import InvoiceRow


class SqlInvoiceRow:
    number: Mapped[str] = mapped_column()
    total_cents: Mapped[int] = mapped_column()

    def to_domain(self) -> InvoiceRow:
        return InvoiceRow(number=self.number, total_cents=self.total_cents)
```

Les deux adaptateurs importent le domaine ; le domaine n'importe plus ni l'ORM ni
`src/adapters/`.

La porte repasse :

```console
$ lint-imports
0 violations found.
$ pytest -q tests/unit
1 passed
$ git diff --name-only --diff-filter=ACM | grep -E '^(src/domain|src/application)/' | xargs grep -lE 'sqlalchemy|fastapi|src/adapters'
(aucune sortie)
```

Le test d'acceptation `S1` reste vert ; le comportement n'a pas changé, seule la dépendance
a changé de sens. La revue peut commencer.

## 6. Ce que l'exemple ne prouve pas

- **Que le port soit le bon.** `InvoiceExporter` et son `InvoiceRow` sont peut-être au
  mauvais niveau : c'est une décision de `clean-architecture`, pas de la porte.
- **Que la denylist soit exhaustive.** `sqlalchemy` et `fastapi` sont déclarés ; un autre
  framework passerait si le projet ne l'ajoute pas.
- **Que le test d'acceptation soit sensible.** Il peut être vert sans rien vérifier ;
  c'est l'objet de `mutation-testing`.
- **Que la baseline soit honnête.** Ici elle est verte et datée. Une baseline rouge avec une
  dette « acceptée » demanderait un propriétaire et une raison, pas un blanc-seing.
