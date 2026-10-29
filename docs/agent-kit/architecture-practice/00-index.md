# Software Architecture in Practice — concevoir, documenter, évaluer

**Source** : Len Bass, Paul Clements, Rick Kazman, *Software Architecture in Practice*, 4<sup>e</sup> édition, Addison-Wesley, 2021. PDF de **460 pages** ; **page imprimée = page PDF − 19**. Les pages citées sont celles de l'édition imprimée.

**Ce digest est une tranche.** Il couvre ce qui sert à produire et défendre un **HLD** (high-level design) :

| Fichier | Chapitres | Pages |
|---|---|---|
| `01-what-is-architecture.md` | 1 | 1-22 |
| `02-quality-attributes-and-requirements.md` | 3 et 19 | 39-50, 277-287 |
| `03-designing-and-evaluating.md` | 20 et 21 | 289-327 |
| `04-documenting.md` | 22 | 329-354 |

Les chapitres 4-14 (un attribut de qualité par chapitre), 15-18 (interfaces, virtualisation, cloud, mobile) et 23-25 (dette d'architecture, rôle de l'architecte) sont hors tranche : ils détaillent des tactiques par attribut ou traitent de l'organisation, pas de la production d'un document d'architecture.

## La thèse

> The software architecture of a system is the set of structures needed to reason about the system. These structures comprise software elements, relations among them, and properties of both. (p. 2)

Trois conséquences qui structurent tout le reste :

1. **Une architecture n'est pas un diagramme** : c'est un ensemble de **structures**, chacune répondant à une question différente (p. 2).
2. **Ce qui est architectural dépend du contexte** : une structure est architecturale si elle permet de raisonner sur une propriété qui compte pour une partie prenante (p. 3).
3. **L'architecture se conçoit, s'évalue et se documente** : ce sont trois activités distinctes, avec des méthodes nommées (ADD, ATAM, documentation par vues).

## Ce que le livre ne donne pas

- **Aucune notation imposée.** UML, SysML et les ADL sont présentés ; le choix reste au projet (p. 331-332).
- **Aucune méthode de gestion de projet.** Le livre parle d'architecture, pas de planning.
- **Aucun catalogue complet de styles.** Les patterns sont cités par attribut ; le catalogue de styles (layers, microservices, event-driven…) appartient à d'autres livres.
- **Aucun code.** Les exemples sont des architectures, pas des implémentations.

## Articulation avec les skills existants

| Sujet | Propriétaire | Ce que cette tranche ajoute |
|---|---|---|
| Sens des dépendances, frontières de composants, Dependency Rule | `clean-architecture` | rien : elle traite de la **structure du code** ; cette tranche traite des **structures d'architecture** et de leur documentation |
| Modèle métier, contextes, agrégats | `ddd-tactical`, `ddd-strategic` | les vues et les scénarios de qualité qui rendent ces décisions discutables |
| Choix de style de persistance | `enterprise-persistence` | rien |
| Comportement sous panne | `resilience` | la tactique correspond à un scénario de qualité ; le mécanisme reste chez `resilience` |
| **Concevoir une architecture à partir d'exigences** | cette tranche | ADD, pilotes architecturaux, arbre d'utilité |
| **Documenter un HLD** | cette tranche | vues, au-delà des vues, rationale |
| **Évaluer une architecture** | cette tranche | ATAM, évaluation légère, risques et compromis |

Le skill opérationnel correspondant est `architecture-practice` (`.opencode/skill/architecture-practice/SKILL.md`).
