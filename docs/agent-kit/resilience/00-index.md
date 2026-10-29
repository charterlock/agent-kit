# Release It! — stabilité en production (Michael T. Nygard)

**Source** : Michael T. Nygard, *Release It! Design and Deploy Production-Ready Software*, The Pragmatic Bookshelf, 2007 (1<sup>re</sup> édition). PDF de **350 pages**, pagination du corps identique à celle du fichier (chapitre 4 = page 44 dans les deux).

**Ce digest est une tranche.** Il couvre les chapitres 4 et 5 — les onze antipatterns de stabilité et les huit patterns qui y répondent — soit les pages 44-144. Le reste du livre (capacité, conception générale, exploitation) est listé plus bas avec la raison de son exclusion.

## La thèse

> Failures are inevitable. (p. 144)

Un système qui suppose que ses dépendances répondent est un système qui tombe avec elles. Le livre ne promet pas d'éliminer les pannes : il apprend à les contenir. Deux forces les amplifient (p. 44) :

- **la complexité fortement interactive** : trop de pièces mobiles et de dépendances cachées pour que l'opérateur puisse s'en faire un modèle mental juste ;
- **le couplage fort** : une fissure dans une partie se propage ou se multiplie à travers les frontières.

Et deux avertissements qui structurent tout le reste :

- « Count of patterns applied is never a good quality metric » (p. 110) — appliquer tous les patterns n'est pas un objectif ;
- « things will break » (p. 45) — le but est de réduire les dégâts, pas de nier le risque.

## Carte des fichiers

| Fichier | Pages | Contenu |
|---|---|---|
| `01-integration-and-cascades.md` | 44-80 | points d'intégration, réactions en chaîne, défaillances en cascade, utilisateurs |
| `02-blocked-threads-and-capacity.md` | 81-109 | threads bloqués, auto-déni de service, effets d'échelle, capacités déséquilibrées, réponses lentes, inversion de SLA, résultats non bornés |
| `03-stability-patterns.md` | 110-144 | timeouts, disjoncteur, compartiments, régime permanent, échec rapide, poignée de main, banc d'essai, middleware découplant |

## Ce que le livre ne donne pas

- **Aucune règle de disponibilité chiffrée.** Il explique comment tenir un SLA, pas comment le négocier (p. 229-231).
- **Aucune recette d'observabilité complète.** Le chapitre 17 (transparence, journalisation, métriques) est hors tranche ; les patterns y renvoient seulement.
- **Aucune méthode de test de charge.** Le chapitre 7 et le chapitre 8 (capacité) sont hors tranche.
- **Aucun code transposable tel quel.** Les exemples sont en Java/J2EE de 2007 ; les mécanismes, non.

## Ce que cette tranche ne couvre pas, et pourquoi

| Chapitres | Sujet | Raison de l'exclusion |
|---|---|---|
| 1-3 | Vivre en production, étude de cas d'une compagnie aérienne | Contexte et récit ; les règles sont dans les chapitres 4-5 |
| 7-10 | Capacité : tests de charge, contraintes, pools, cache | Sujet distinct : « combien ça tient », pas « comment ça survit » |
| 11-14 | Réseau, sécurité, disponibilité, administration | Décisions d'infrastructure, hors du code que le kit outille |
| 16-18 | Exploitation, transparence, adaptation | Observabilité et évolution ; à ouvrir si un projet en a besoin |

Un projet qui doit dimensionner une plateforme ou instrumenter ses métriques le dit, et la tranche s'étend.

## Articulation avec les skills existants

| Sujet | Propriétaire | Ce que cette tranche ajoute |
|---|---|---|
| Direction des dépendances, base comme détail | `clean-architecture` | rien : elle traite le **comportement à l'exécution**, pas la structure du code |
| Sagas, événements, messaging entre contextes | `ddd-integrating` | les modes de défaillance de ces appels, et comment les contenir |
| Qualité du code, gestion des erreurs | `clean-code` | rien : une erreur bien levée ne protège pas d'un thread bloqué |
| **Comportement quand une dépendance tombe** | cette tranche | timeouts, disjoncteur, compartiments, échec rapide, régime permanent |
| **Découplage temporel** | cette tranche | pourquoi un appel synchrone est un amplificateur de panne (p. 141) |

Le skill opérationnel correspondant est `resilience` (`.opencode/skill/resilience/SKILL.md`).
