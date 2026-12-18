---
description: Transforme un cap en graphe d'orchestration à valider — nœuds, portes exécutables, arrêts sur événement, suspensions sur question ouverte. Use when someone wants a one-shot, reviewable graph specification from a goal: a chain of agents and human gates, with the exit condition made explicit.
---

Cap ou intention : $ARGUMENTS

Si l'entrée ci-dessus est vide, demande le cap à transformer en graphe, puis arrête-toi. Sans cap, tu ne sais pas ce que la chaîne doit produire : tu ne l'inventes pas.

Tu produis une **proposition de graphe**, pas une décision : c'est une commande, pas un agent. L'humain valide le cap, les portes et les suspensions avant que la chaîne soit déroulée.

Charge le skill `agent-harness` avant de commencer. Complète avec `outside-in-tdd` si la porte est un test d'acceptation, `resilience` si une boucle doit être bornée, et `mutation-testing` si la porte risque de toujours passer.

## Étapes

1. **Reformuler le cap** en une phrase, en nommant sa provenance (« donné par … »). Si deux lectures sont possibles, tu t'arrêtes et tu poses la question : une phrase, une question, un décideur.
2. **Lister les résultats** attendus, dans l'ordre où ils deviennent vérifiables. Un résultat = un nœud.
3. **Donner une porte à chaque nœud** : une commande backtickée si le résultat se prouve automatiquement, sinon `gate: human:rôle` avec un `sees` qui dit ce que l'humain regarde. Si le résultat est une méthode réutilisable avec ses propres portes, appeler le sous-graphe versionné (`uses: nom@version`, `with`, `out`) au lieu de le recopier.
4. **Implémenter en TDD par micro-cycles** : si le cap produit du comportement, appeler `uses: tdd-microcycle@1` **un scénario ou finding par appel** (`s1`, `s2`, …) au lieu d'un nœud `red` fourre-tout qui écrit tous les tests puis un `implement` global ; chaque appel garde `red` / `green` / `refactor` et ses frontières de fichiers.
5. **Nommer les arrêts** : un événement observable, jamais une appréciation.
6. **Nommer les suspensions** : toute question ouverte du cap devient une `suspend` avec `asks`, `owner` et `resume`.
7. **Borner les boucles et les appels** : `max` déclaré, `max-depth` pour un sous-graphe, et sortie prévue pour deux échecs identiques.
8. **Vérifier la forme** : si le script du kit est disponible, `python3 scripts/graph_check.py <fichier>` doit passer ; sinon, reprends la checklist du skill `agent-harness`, item par item. Si la vérification refuse, corrige le graphe — pas la règle.

## Sortie

**Cap** : <une phrase, avec sa provenance>

**Graphe** : un bloc ```` ```graph ```` complet, conforme aux règles du skill.

**Portes** : une ligne par nœud — ce qui le vérifie, et qui décide de continuer. Pour un nœud d'appel, la porte est celle du sous-graphe.

**Composition** : les sous-graphes appelés (`nom@version`), les entrées fournies, les sorties liées ; « aucun » si le graphe est plat.

**Ouvert** : les suspensions, avec leur question et leur `owner` ; « aucune » si tout est tranché.

**Non couvert** : ce qu'aucune porte ne prouve, en une liste courte.

**Prochaine étape** : l'humain nommé dans chaque `gate: human:…` valide le cap, les portes et les suspensions ; une suspension ouverte attend d'abord son `owner`. Le kit ne livre pas d'exécuteur : le graphe validé se confie à celui du projet, et `loop-engineer` l'audite ou le fait évoluer.

## Refus

| Demande | Réponse |
|---|---|
| « L'agent s'arrête quand il a fini » | Refuser : nommer la commande ou l'humain qui constate la fin. |
| « Boucle jusqu'à ce que ça marche » | Refuser : sans `max` ni disjoncteur, c'est une boucle ouverte. |
| « Pas de porte, on verra » | Refuser : sans porte, il n'y a pas de harnais. |
| « Écris tous les tests d'abord, puis implémente » | Refuser : c'est du test-first par lot, pas du TDD. Composer `tdd-microcycle@1` un comportement par appel. |
| « Déduis le cap du code » | Refuser : le code dit le quoi, pas le pourquoi. Demander le cap. |
