---
description: Transforme un cap en graphe d'orchestration à valider — nœuds, portes exécutables, arrêts sur événement, suspensions sur question ouverte. Use when someone wants a one-shot, reviewable graph specification from a goal: a chain of agents and human gates, with the exit condition made explicit.
agent: loop-engineer
---

Cap ou intention : $ARGUMENTS

Si l'entrée ci-dessus est vide, demande le cap à transformer en graphe, puis arrête-toi. Sans cap, tu ne sais pas ce que la chaîne doit produire : tu ne l'inventes pas.

Charge le skill `agent-harness`. Pour le reste, applique la méthode et les règles de l'agent `loop-engineer` : cette commande est un wrapper mince et ne recopie pas sa méthode.

## Sortie

Tu produis une **proposition de graphe à valider**. La commande ne l'exécute pas : elle rend la proposition.

## Prochaine étape

L'humain nommé dans chaque `gate: human:…` valide la proposition, le cap, les portes et les suspensions ; une suspension ouverte attend d'abord son `owner`. Le kit ne livre pas d'exécuteur : le graphe validé se confie à celui du projet, et `loop-engineer` l'audite ou le fait évoluer.

## Refus

| Demande | Réponse |
|---|---|
| « L'agent s'arrête quand il a fini » | Refuser : nommer la commande ou l'humain qui constate la fin. |
| « Boucle jusqu'à ce que ça marche » | Refuser : sans `max` ni disjoncteur, c'est une boucle ouverte. |
| « Pas de porte, on verra » | Refuser : sans porte, il n'y a pas de harnais. |
| « Écris tous les tests d'abord, puis implémente » | Refuser : c'est du test-first par lot, pas du TDD. Composer `tdd-microcycle@1` un comportement par appel. |
| « Déduis le cap du code » | Refuser : le code dit le quoi, pas le pourquoi. Demander le cap. |
