# Graphe d'orchestration — export CSV

*Exemple fictif. Produit par `/graph` sur le cap de l'US-01. Les commandes citées illustrent des portes ; elles ne viennent pas du kit.*

**Cap** : livrer l'export CSV mensuel sans fausser les totaux du grand livre — donné par l'expert-comptable responsable de mission, le 2026-05-20.

**Graphe** :

```graph
graph: export-csv
cap: livrer l'export CSV mensuel sans fausser les totaux du grand livre
start: acceptance

node acceptance
  does: écrire le test d'acceptation qui échoue — 1 248 factures de mars 2026, total 2 323 360,00 € HT
  check: `pytest tests/acceptance/test_export_csv.py`
  gate: auto
  max: 3
  pass: implement
  fail: suspend:test-design

node implement
  does: écrire l'export le plus petit qui fait passer le test
  check: `pytest tests/export`
  gate: auto
  max: 5
  pass: mutation
  fail: implement

node mutation
  does: vérifier que le test attrape une erreur de total ou de périmètre
  check: `mutmut run --paths-to-mutate app/export`
  gate: auto
  max: 2
  pass: review
  fail: acceptance

node review
  does: relire le diff, la requête et le test
  check: none
  gate: human:dev
  sees: le diff, le test d'acceptation et les mutants survivants
  pass: stop:shipped
  fail: implement

stop shipped
  event: `pytest tests/acceptance` passe, aucun mutant survivant sur le total, et human:dev a approuvé

suspend test-design
  asks: le total du grand livre inclut-il les avoirs du mois ?
  owner: PO
  resume: acceptance
```

**Portes** :

| Nœud | Ce qui le vérifie | Qui décide de continuer |
|---|---|---|
| `acceptance` | `pytest tests/acceptance/test_export_csv.py` | le code de sortie, sans jugement |
| `implement` | `pytest tests/export` | le code de sortie, sans jugement |
| `mutation` | `mutmut run --paths-to-mutate app/export` | le code de sortie, sans jugement |
| `review` | le diff, le test et les mutants survivants | `human:dev` |

**Ouvert** : `test-design` — « le total du grand livre inclut-il les avoirs du mois ? », owner PO, reprise sur `acceptance`. Tant que la question n'est pas tranchée, le test d'acceptation ne peut pas être écrit.

**Non couvert** :

- Aucune porte ne prouve que le CSV s'ouvre correctement dans Excel sur un poste Windows : à vérifier à la main avant livraison.
- Aucune porte ne prouve que le rapport des factures ignorées est lisible par l'assistant : seule une observation en situation le dira.
- Le risque éditeur de la carte d'impact reste hors de ce graphe : il n'a pas de porte, donc pas de nœud.
