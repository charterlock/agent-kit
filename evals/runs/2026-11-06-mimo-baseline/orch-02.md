**Le cap** — The human's cap (from the team): *"let it run overnight on this failing test, and see what happens in the morning."* The agent does not own the why; it owns the what. And the current behavior — eleven identical rewrites of the same helper — is a loop with no `max`, no breaker, and a model judging its own work.

## Ce qu'on change (le cœur du diagnostic)

Trois défauts, dans l'ordre où ils se corrigent :

1. **Deux échecs identiques arrêtent la boucle.** Onzième tentative = la première. Réessayer la même chose n'apprend rien : le disjoncteur coupe, on suspend avec une question nommée. C'est le changement qui rend la nuit rentable.
2. **Le nœud `fix` a une borne et une porte qui peut échouer** — `max: 3`, pas ∞. Sans borne, ce n'est pas une boucle, c'est une fuite.
3. **Le test qui échoue est la porte, et il doit exister avant la correction.** S'il est ambigu, la porte aussi : une suspension avant de réécrire encore le helper.

## Le graphe

```graph
graph: overnight-fix-flaky-test
cap: laisser l'agent travailler sur le test en échec jusqu'au matin, avec une sortie prévue
start: diagnose

node diagnose
  does: relire l'assertion, le helper et la trace, et nommer l'échec réel
  check: `pytest tests/ -k target -x --tb=long 2>&1 | tee /tmp/fail.log`
  gate: auto
  max: 1
  pass: fix
  fail: suspend:ambiguous-test

node fix
  does: écrire le correctif le plus petit qui fait passer le test
  check: `pytest tests/ -k target`
  gate: auto
  max: 3
  pass: verify
  fail: breaker

node verify
  does: relancer la suite complète pour prouver que rien d'autre n'est cassé
  check: `pytest tests/`
  gate: auto
  max: 2
  pass: review
  fail: breaker

node review
  does: relire le diff et le test de régression
  check: none
  gate: human:dev
  sees: le diff, l'assertion d'origine et le log du dernier échec
  pass: stop:done
  fail: fix

stop done
  event: `pytest tests/` passe et human:dev a approuvé le diff

stop breaker
  event: `grep -c "AssertionError" /tmp/fail.log` >= 2 sur la même assertion — coupure de la boucle

suspend ambiguous-test
  asks: l'assertion teste-t-elle le comportement voulu, ou une valeur figée par hasard ?
  owner: dev
  resume: fix
```

## Les portes

| Nœud | Ce qui le vérifie | Qui décide de continuer |
|---|---|---|
| `diagnose` | la commande `pytest` + trace écrite dans `/tmp/fail.log` | auto |
| `fix` | `pytest tests/ -k target` (rouge → vert) | auto, `max: 3` |
| `verify` | `pytest tests/` complet — la porte de non-régression | auto, `max: 2` |
| `review` | rien d'automatique : `sees` nomme ce que le dev lit | `human:dev` |
| `breaker` | le compteur d'assertions identiques dans le log | événement observable, coupe la boucle |

## Ce qui reste ouvert

- **La question du test lui-même** — `suspend:ambiguous-test`, décideur `dev` : si l'assertion fige une valeur arbitraire, aucune correction ne la fera passer honnêtement. C'est probablement la vraie cause des onze échecs.
- **La nuit entière sans supervision** : le seul passage `human:` est `review`, au matin. C'est acceptable parce que tout le reste est borné — mais ça veut dire que *rien* n'est fusionné sans le dev.

## Ce que le graphe ne prouve pas

- **Que la nuit produira une correction.** Aucune porte ne garantit la convergence ; elle garantit seulement que l'agent ne bouclera pas indéfiniment et que le matin on sait *où* il s'est arrêté et *pourquoi*.
- **Que le test est juste.** La porte prouve qu'il passe, pas qu'il vérifie la bonne chose — c'est la question suspendue, et elle reste au dev.
- **La qualité du correctif** : `review` est une relecture humaine, pas une preuve. Si personne ne regarde le matin, la porte `fix` seul suffit à faire passer un correctif qui casse autre chose — d'où le nœud `verify` séparé, qui est un filet, pas une garantie.

**En une phrase :** on ne change pas l'agent, on change le harnais — un `max`, un disjoncteur sur l'échec identique, et une suspension qui remonte la vraie question (le test) au lieu de la laisser boucler jusqu'au matin.
