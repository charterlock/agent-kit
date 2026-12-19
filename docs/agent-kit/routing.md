# Routage — quel skill, agent ou commande ?

Table d'entrée, à lire en premier. Elle tient en une page pour ne pas coûter un contexte entier : `skills-map.md` (la carte complète) ne se lit que pour arbitrer une collision, section « Les frontières chaudes » seulement.

**Un skill = une question.** Deux ou trois skills suffisent ; n'en charger qu'un tant que la question n'en exige pas un second.

## Skills

| Question | Skill |
|---|---|
| Qui décide du tour suivant, qu'est-ce qui prouve que c'est fini ? | `agent-harness` |
| Livre-t-on de la valeur ou juste des features ? | `build-trap` |
| Quel résultat poursuivre, comment le mesurer ? | `framing-outcomes` |
| Quel travail le client cherche-t-il à accomplir ? | `defining-core-functional-jobs` |
| Comment le décomposer en outcomes mesurables ? | `mapping-jobs` |
| Comment structurer l'espace des opportunités ? | `mapping-opportunities` |
| Quelle opportunité travailler maintenant ? | `prioritizing-opportunities` |
| Comment produire trois solutions candidates ? | `generating-solutions` |
| Comment garder un contact client chaque semaine ? | `conducting-weekly-customer-interviews` |
| Quelle hypothèse risque le plus, quel plus petit test ? | `testing-assumptions` |
| Quel impact changer, chez quel acteur, par quel livrable ? | `impact-mapping` |
| Cette story est-elle prête, comment la découper ? | `user-stories` |
| Ce travail est trop gros, où le couper ? | `story-slicing` |
| Comment spécifier avec des exemples exécutables ? | `specification-by-example` |
| Comment écrire un scénario, à quel niveau de but ? | `use-cases` |
| À qui revient cette décision Scrum ? | `scrum` |
| Par où commencer une fonctionnalité, quand est-elle finie ? | `outside-in-tdd` |
| Quel test écrire maintenant ? | `tdd-by-example` |
| Ce code est-il lisible au niveau unité ? | `clean-code` |
| Comment changer la structure sans changer le comportement ? | `refactoring` |
| Comment changer du code sans tests ? | `legacy-code` |
| Mes tests détectent-ils un défaut ? | `mutation-testing` |
| Où tracer une frontière, quel sens pour les dépendances ? | `clean-architecture` |
| Comment documenter et évaluer une architecture (HLD) ? | `architecture-practice` |
| Que fait le système quand une dépendance tombe ? | `resilience` |
| Faut-il un modèle objet, comment persister sans coupler ? | `enterprise-persistence` |
| Par où commencer en DDD ? | `ddd` (routeur) |
| Un objet est-il ENTITY ou VALUE OBJECT, quels invariants ? | `ddd-tactical` |
| Comment tenir un agrégat dans du code réel ? | `ddd-implementing` |
| Le modèle est correct mais ne dit rien ? | `ddd-deep-modeling` |
| Faut-il scinder un modèle, quelle relation entre contextes ? | `ddd-strategic` |
| Comment câbler deux contextes ? | `ddd-integrating` |

## Agents

| Agent | À prendre quand |
|---|---|
| `domain-modeler` | il faut trancher un modèle ou une frontière de contexte |
| `tdd-pair` | on implémente une US test-first avec un humain |
| `tdd-worker` | un graphe délègue un seul scénario ou finding, sans humain |
| `code-reviewer` | on relit un diff sans le modifier |
| `loop-engineer` | on transforme un cap en graphe d'orchestration |

## Commandes

| Commande | À lancer quand |
|---|---|
| `/start` | on ne sait pas par où entrer |
| `/setup` | le projet n'a jamais été préparé à `tdd-pair` : commande de test, couches |
| `/discover` | on part d'un outcome et de récits clients |
| `/impact-map` | il manque la chaîne objectif → acteurs → livrables |
| `/backlog` | on transforme une feature ou une spec en US |
| `/refine-us` | une US doit passer la porte de readiness |
| `/verify-us` | un diff livré doit être comparé aux scénarios de l'US |
| `/sync-docs` | une passe de code a pu invalider des docs |
| `/survey` | un code existant doit être inventorié avant d'y toucher |
| `/graph` | pour l'humain dans l'UI ; l'appel outillé passe par `loop-engineer` |
| `/route` | on ne sait pas quel skill, agent ou commande applique |

Flux complet : `/impact-map` → validation PO → `/backlog` → validation PO → `/refine-us` → validation PO → `tdd-pair` → `design-gate` → `code-reviewer` → `/verify-us` → `/sync-docs` → validation PO. En amont : `/discover`.

Bug, dette ou ajustement sans décision métier, sans US : `tdd-pair` (entrée B ou D) → `design-gate` → `code-reviewer` → `/sync-docs`. Une correction qui change une règle passe par la US.
