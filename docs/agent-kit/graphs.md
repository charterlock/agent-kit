# Graphes d'orchestration réutilisables

Le kit livre deux graphes : des **contrats**, pas des exemples à recopier. Chacun nomme les nœuds, les portes exécutables, les arrêts et les suspensions d'un parcours. Ils suivent le format du skill `agent-harness` ; le dépôt source les vérifie avec `scripts/graph_check.py` (non livré) — un graphe dont une boucle n'a pas de porte exécutable, dont un arrêt est une appréciation, ou dont une question ouverte n'a pas de décideur, est refusé.

## 1. `feature-to-docs` — de la feature au diff documenté

Le parcours complet : chaque étape produit une proposition validée par un humain (`human:PO`, `human:dev`) avant la suivante ; le nœud `tdd-pair` est la seule porte exécutable, bornée par `max`.

```graph
graph: feature-to-docs
cap: livrer une fonctionnalité validée par le PO, du cap au diff documenté
start: impact-map

node impact-map
  does: transformer le cap en carte d'impact
  check: none
  gate: human:PO
  sees: mesures, acteurs, impacts, livrables
  pass: backlog
  fail: stop:rejected

node backlog
  does: découper en capacités et en US du prochain cycle
  check: none
  gate: human:PO
  sees: capacités, epic-placeholders, US du prochain cycle
  pass: refine-us
  fail: stop:rejected

node refine-us
  does: préparer la porte de readiness
  check: none
  gate: human:PO
  sees: critères d'acceptation, hypothèses, verdict PRÊTE ou PAS PRÊTE
  pass: tdd-pair
  fail: stop:not-ready

node tdd-pair
  does: écrire un test rouge, puis le code qui le fait passer
  check: `pytest`
  gate: auto
  max: 10
  pass: code-reviewer
  fail: tdd-pair

node code-reviewer
  does: relire le diff, un catalogue à la fois
  check: none
  gate: human:dev
  sees: findings classés par sévérité, avec fichier et ligne
  pass: sync-docs
  fail: tdd-pair

node sync-docs
  does: réécrire les docs que le diff invalide
  check: none
  gate: human:PO
  sees: le diff documentaire
  pass: stop:done
  fail: suspend:docs-conflict

stop done
  event: `pytest` passe et la PR est fusionnée

stop rejected
  event: human:PO a refusé le cap ou le backlog

stop not-ready
  event: human:PO a rendu le verdict PAS PRÊTE

suspend docs-conflict
  asks: la mise à jour documentaire contredit-elle une décision du PO ?
  owner: PO
  resume: sync-docs
```

## 2. `tdd-microcycle` — la boucle interne de TDD

Le nœud `tdd-pair` ci-dessus est lui-même un graphe : trois phases (`red`, `green`, `refactor`), chacune avec sa porte et sa frontière d'écriture. Il est embarqué dans l'agent `tdd-pair` (section « Le micro-cycle en graphe »), à côté des règles qu'il contractualise — il ne vit qu'à un seul endroit, pour ne pas être recopié en deux exemplaires.

Les commandes de porte (`pytest`, `mutmut`, `git diff`) illustrent des vérifications ; elles ne viennent pas du kit — le runner et les chemins dépendent du projet. Ce qui ne dépend pas du projet, c'est l'inversion de la porte `red` : le rouge est un succès.
