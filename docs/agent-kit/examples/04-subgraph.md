# Sous-graphe — un scénario appelé par un graphe parent

*Exemple fictif. Le parent appelle `tdd-microcycle@1` pour un scénario, puis fait relire la preuve. Les commandes citées illustrent des portes ; elles ne viennent pas du kit.*

**Cap** : livrer le scénario S1 de l'export CSV en appelant le micro-cycle TDD, sans recopier ses phases — donné par l'expert-comptable, le 2026-05-20.

**Graphe** :

```graph
graph: export-csv-scenario
cap: livrer le scénario S1 de l'export CSV en appelant le micro-cycle TDD
start: s1

node s1
  does: faire exécuter S1 par tdd-worker
  uses: tdd-microcycle@1
  with: scenario=S1, test-command=`pytest tests/acceptance/test_export_csv.py -k S1`, test-path=tests/, src-path=app/
  out: s1-proof
  max: 2
  pass: review
  fail: suspend:scenario-design

node review
  does: relire le diff et la preuve rouge
  check: none
  gate: human:dev
  sees: le diff, le test, la sortie rouge et la sortie verte
  pass: stop:done
  fail: s1

stop done
  event: `pytest tests/acceptance/test_export_csv.py -k S1` passe et human:dev a approuvé

suspend scenario-design
  asks: le scénario S1 est-il complet, et la couture est-elle choisie ?
  owner: dev
  resume: s1
```

**Portes** :

| Nœud | Ce qui le vérifie | Qui décide de continuer |
|---|---|---|
| `s1` | les portes de `tdd-microcycle@1` : `red` échoue sur une assertion, `green` passe, `refactor` reste vert | le code de sortie, via le sous-graphe |
| `review` | le diff, le test et les sorties rouge/verte | `human:dev` |

**Composition** :

- `uses: tdd-microcycle@1` — sous-graphe versionné, livré dans `docs/agent-kit/graphs/tdd-microcycle.graph`.
- `with` fournit les quatre entrées : `scenario`, `test-command`, `test-path`, `src-path`.
- `out: s1-proof` lie les sorties du sous-graphe.
- Le nœud `s1` n'a **ni `check` ni `gate`** : la porte est celle des phases du sous-graphe.
- `max: 2` borne les réessais de l'appel ; `max-depth` borne la profondeur (défaut 8).

**Non couvert** :

- Le rejeu du test sur le code d'avant le correctif reste une commande de CI : le sous-graphe prouve le rouge dans la session, pas l'ordre des commits.
- La lecture du CSV dans Excel reste une vérification humaine, hors graphe.
