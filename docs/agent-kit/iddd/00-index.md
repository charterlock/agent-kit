# IDDD — carte de lecture

Référence de travail pour les agents qui **implémentent** un modèle DDD : découpe en contextes, agrégats, événements, persistance, intégration.

**Source** : Vaughn Vernon, *Implementing Domain-Driven Design*, Addison-Wesley, 2013. PDF de **657 pages**. Les numéros cités (`p. 354`) renvoient à ce PDF ; **la page imprimée vaut la page PDF moins 43** (PDF 397 = p. 354). Le livre se lit après Evans : il suppose les patterns connus et les met au travail.

## Ce que ce kit contient

| Fichier | Chapitres | Contenu | Pages |
|---|---|---|---|
| `01-strategic-modeling.md` | 1-3 | DDD comme investissement, ANEMIC DOMAIN MODEL, UBIQUITOUS LANGUAGE, DOMAIN et SUBDOMAIN, BOUNDED CONTEXT, CONTEXT MAP | 1-112 |
| `02-architecture.md` | 4 | Couches, Dependency Inversion, Hexagonal, SOA, REST, CQRS, Event-Driven Architecture, Event Sourcing, data fabric | 113-170 |
| `03-entities-value-objects.md` | 5-6 | Identité et son moment de génération, ENTITY, validation, VALUE OBJECT, persistance des valeurs | 171-264 |
| `04-services-events-modules.md` | 7-9 | SERVICE, DOMAIN EVENT (publication, diffusion, event store), MODULE | 265-346 |
| `05-aggregates.md` | 10 | Les quatre règles, les quatre dérogations, le coût d'un agrégat, Law of Demeter, concurrence optimiste | 347-388 |
| `06-factories-repositories.md` | 11-12 | FACTORY sur racine et sur service, REPOSITORY orienté collection vs persistance, transactions, tests | 389-448 |
| `07-integration.md` | 13 | Intégration REST et messaging, ANTICORRUPTION LAYER, processus longs, indisponibilité | 449-508 |
| `08-application.md` | 14 | Interface, services applicatifs, composition de contextes, infrastructure | 509-538 |
| `09-aggregates-event-sourcing.md` | A | Agrégats event-sourcés, event store, projections, conditions d'emploi | 539-584 |

## Les quinze chapitres et ce qu'ils règlent

| Ch. | Titre | Question à laquelle il répond | Page |
|---|---|---|---|
| 1 | Getting Started with DDD | Ce projet mérite-t-il le coût du DDD ? | 1 |
| 2 | Domains, Subdomains, and Bounded Contexts | Où s'arrête un modèle, où commence un autre ? | 43 |
| 3 | Context Maps | Comment nommer et gérer les relations entre contextes ? | 87 |
| 4 | Architecture | Quel style d'architecture laisse le modèle vivant ? | 113 |
| 5 | Entities | Qui porte l'identité, et qui la fabrique ? | 171 |
| 6 | Value Objects | Comment empêcher une valeur de muter sous les pieds ? | 219 |
| 7 | Services | Cette opération doit-elle vivre hors d'un objet ? | 265 |
| 8 | Domain Events | Comment dire ce qui vient d'arriver, et à qui ? | 285 |
| 9 | Modules | Comment nommer les paquets sans trahir le modèle ? | 333 |
| 10 | Aggregates | Où couper, et qu'est-ce qui doit être vrai au commit ? | 347 |
| 11 | Factories | Comment créer sans exposer la construction ? | 389 |
| 12 | Repositories | Comment retrouver un agrégat sans exposer la base ? | 401 |
| 13 | Integrating Bounded Contexts | Comment faire parler deux contextes sans les corrompre ? | 449 |
| 14 | Application | Qui orchestre, qui décide, qui affiche ? | 509 |
| A | Aggregates and Event Sourcing | Quand l'historique des faits remplace l'état ? | 539 |

Bibliographie p. 585, index p. 589.

## Où chercher quoi

| Question concrète | Fichier | Page |
|---|---|---|
| « Mon projet est-il assez complexe pour du DDD ? » | `01` | 10-12 |
| « Pourquoi mon modèle est-il une simple structure de données ? » | `01` | 13-19 |
| « Ce mot veut-il dire la même chose dans les deux services ? » | `01` | 62-68 |
| « Comment nommer la relation entre ces deux contextes ? » | `01` | 87-111 |
| « Faut-il un CQRS ici ? » | `02` | 138-147 |
| « Où générer l'identifiant, et quand ? » | `03` | 173-190 |
| « Comment persister cette valeur sans polluer le modèle ? » | `03` | 249-263 |
| « À quoi sert un Domain Event, et que met-on dedans ? » | `04` | 285-307 |
| « Où couper l'agrégat ? » | `05` | 353-366 |
| « Ai-je le droit de modifier deux agrégats dans une transaction ? » | `05` | 367-370 |
| « Le repository doit-il exposer une requête par écran ? » | `06` | 401-448 |
| « Comment intégrer un système hérité ? » | `07` | 458-469 |
| « Que faire quand le message n'arrive pas ? » | `07` | 501-507 |
| « Que met-on dans un service applicatif ? » | `08` | 521-531 |
| « Quand l'event sourcing se justifie-t-il ? » | `09` | 539-558 |

## Trois parcours de lecture

**Agent qui modélise un domaine** — `01` (contexte et sous-domaine), `05` (agrégats), `03` (valeurs et identité). Le reste à la demande.

**Agent qui branche deux systèmes** — `01` (§ CONTEXT MAP), `07` (intégration), `04` (§ Domain Events) pour le transport des faits.

**Agent qui relit du code DDD** — `05` (les quatre règles) et `06` (§ repository) d'abord ; `03` pour la mutabilité, `04` pour les événements.

## Ce que le livre répète

1. **Un agrégat est une frontière de consistance transactionnelle**, pas un graphe d'objets : « Aggregate is synonymous with transactional consistency boundary » (p. 354).
2. **Un contexte est une frontière linguistique** : les termes n'ont de sens qu'à l'intérieur (p. 62). Chercher un sens global est un piège (p. 62).
3. **La cohérence est un choix de modèle, pas d'infrastructure** : la question qui tranche est « à qui revient le travail de rendre ceci cohérent ? » (p. 366-367).
4. **Petit agrégat, référence par identité, cohérence éventuelle au-dehors** (p. 355-366) : ces trois règles se tiennent ensemble.
5. **Le DDD se paie** : barème d'éligibilité (p. 10-12), anémie (p. 13-19), coût humain (p. 29-37). « Use DDD to simplify, not to complicate » (p. 10).
6. **Le repository est une illusion de collection**, pas une abstraction de la base : il s'exprime « with a collection orientation rather than a data access orientation » (p. 441).

## Ce que le livre ne donne pas

- **Aucun style d'architecture par défaut.** CQRS, event-driven, event sourcing sont conditionnels et coûteux : le livre les présente avec leurs pièges, pas comme des cibles (p. 138-163).
- **Aucun code réutilisable.** Les exemples sont Java/C# et liés à des infrastructures de 2013 (Hibernate, Coherence, MongoDB, RabbitMQ). Ils illustrent un raisonnement, ils ne se copient pas.
- **Aucune réponse sur les cas limites de l'event sourcing** : coût d'un flux infini, purge, migration de contrats persistés, sécurité des flux, délai accepté d'une projection. L'annexe (p. 539-584) ne les traite pas — absence constatée sur le texte, pas une omission signalée par l'auteur.
- **Aucune méthode de découverte complète.** La découpe se cherche en équipe, avec les experts métier ; le livre montre des cas, pas un algorithme.
- **Aucune garantie.** Chaque chapitre documente une équipe qui s'est trompée (SaaSOvation) autant qu'une solution : c'est un livre de conséquences.

## Provenance

PDF de 657 pages, texte extractible (conversion Word/PScript), pagination imprimée présente. **Aucune lacune de texte** : les cinq pages autrefois signalées comme manquantes (284, 332, 346, 388, 538) sont présentes, sauf la 346 qui est blanche dans l'édition (« This page intentionally left blank »). Les *Wrap-Up* des chapitres 7, 8, 10 et 14 sont donc résumés dans les digests correspondants.

Vérification de la pagination : la page imprimée *n* est la page PDF *n* + 43. Contrôlé sur huit repères — p. 10 (ch. 1), 43 (ch. 2), 62 (UBIQUITOUS LANGUAGE), 138 (CQRS), 354 (« transactional consistency boundary »), 366 (cohérence), 441 (REPOSITORY), 539 (annexe A) — tous concordants.
