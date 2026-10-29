# Documenter une architecture

Chapitre 22 (p. 329-354).

> Documentation is a love letter that you write to your future self. (p. 329)

Documenter n'est pas une étape qui suit la conception : « design and documentation are, ideally, the same piece of work » (p. 329). Le support peut être un wiki, pas forcément un document imprimé (p. 329).

## Les quatre usages

| Usage | Destinataire |
|---|---|
| **éduquer** | nouveaux arrivants, analystes, client qui découvre la solution (p. 330) |
| **communiquer** | parties prenantes, et surtout le **futur architecte** — peut-être vous (p. 330) |
| **analyser et construire** | implémenteurs, évaluateurs (p. 330) |
| **enquêter après incident** | celui qui cherche la cause immédiate et la cause profonde (p. 330-331) |

La documentation est à la fois **prescriptive** (ce qui doit être vrai) et **descriptive** (ce qui est vrai) selon le lecteur (p. 330).

## Trois degrés de notation

| Notation | Propriété | Coût |
|---|---|---|
| informelle | boîtes et flèches, sémantique en langage naturel | rapide, non analysable (p. 331) |
| semi-formelle | UML, SysML : éléments et règles, sans sémantique complète | analyse syntaxique possible (p. 331) |
| formelle | ADL, sémantique mathématique | analyse complète, rare en pratique (p. 331) |

> No UML class diagram will help you reason about schedulability, nor will a sequence diagram tell you very much about the system's likelihood of being delivered on time. (p. 331)

**Choisir la notation selon la question**, pas selon l'outil (p. 331-332).

## Le principe des vues

> Documenting an architecture is a matter of documenting the relevant views and then adding documentation that applies to more than one view. (p. 332)

Une **vue** représente un ensemble d'éléments et de relations d'un type donné ; elle n'est pas l'architecture entière (p. 332).

Le choix des vues dépend des **usages** et des **qualités** à exposer (p. 332) : une vue de modules sert la maintenabilité, une vue de déploiement sert la performance et la fiabilité. Chaque vue a un coût ; il doit être inférieur à son bénéfice (p. 332).

### Vue de modules

- éléments : modules (classes, paquets, couches) ;
- relations : *is-part-of*, *depends-on*, *is-a* ;
- usages : plan de construction, analyse d'impact, planification incrémentale, affectation du travail (p. 333).

Propriétés à documenter par module (p. 334) : nom, responsabilités, informations d'implémentation (fichiers, tests, planning, contraintes), historique de révision.

**Limite** : une vue de modules ne dit rien du comportement à l'exécution ; elle ne sert pas à analyser performance ou fiabilité (p. 334).

### Vue component-and-connector

- éléments : composants (processus, services, clients, serveurs, magasins) et connecteurs (appels, files, publication-abonnement, pipes) ;
- relation : attachement ;
- usages : montrer comment le système fonctionne, raisonner sur performance et disponibilité (p. 335).

Un connecteur **porte un protocole** : ordre des interactions, locus de contrôle, gestion des erreurs et des timeouts. Ce protocole doit être documenté (p. 335).

Propriétés utiles : fiabilité, performance, ressources, fonctionnalité, sécurité, concurrence, extensibilité à l'exécution (p. 335-336).

### Vue d'allocation

- éléments : éléments logiciels et éléments d'environnement (processeur, disque, dossier, équipe) ;
- relation : *allocated-to* ;
- usages : performance, disponibilité, sécurité, sûreté, développement distribué, installation (p. 337).

Une vue d'allocation compare les propriétés **requises** par le logiciel et **fournies** par l'environnement (p. 337). Elle peut être statique ou dynamique (migration de processus, mise à l'échelle) (p. 338).

### Vues de qualité

Quand une qualité est transversale, les vues structurelles la dispersent. Une **vue de qualité** extrait et regroupe les éléments pertinents (p. 338) :

- vue de sécurité ;
- vue de communication ;
- vue d'erreurs et d'exceptions ;
- vue de fiabilité ;
- vue de performance.

C'est la philosophie d'ISO/IEC/IEEE 42010:2011 : des vues pilotées par les préoccupations des parties prenantes (p. 339).

## Combiner les vues

Une **vue combinée** superpose deux ou trois vues dont les éléments sont fortement associés (p. 339). Combinaisons naturelles (p. 339-340) :

- C&C entre elles ;
- déploiement + une vue C&C de processus ;
- décomposition + affectation du travail, implémentation, uses ou couches.

Ne pas surcharger une vue combinée de trop de correspondances (p. 339).

## Documenter le comportement

Deux familles (p. 341) :

- **traces** : séquences pour un stimulus donné (cas d'usage, diagramme de séquence, de communication, d'activité) ;
- **modèles complets** : machines à états, par exemple (p. 344).

| Notation | Usage | Limite |
|---|---|---|
| cas d'usage | vue d'ensemble acteurs et comportements | le diagramme ne dit pas le texte (p. 341) |
| diagramme de séquence | interactions ordonnées, définition d'interfaces | explicite mal la concurrence (p. 341) |
| diagramme de communication | vérifier la couverture fonctionnelle | inutile pour la concurrence (p. 342) |
| diagramme d'activité | branches et parallélisme | moins précis sur les instances (p. 342) |
| machine à états | comportement complet d'un élément | un diagramme par élément (p. 344) |

## Au-delà des vues

Une documentation complète ajoute (p. 345-346) :

| Élément | Contenu |
|---|---|
| **correspondance entre vues** | tables « est implémenté par », « implémente », « inclus dans » (p. 345) |
| **patterns documentés** | le pattern employé, **pourquoi** il a été choisi (p. 345) |
| **diagrammes de contexte** | le système et son environnement, par vue (p. 345) |
| **guide de variabilité** | comment exercer les points de variation (p. 346) |
| **rationale** | pourquoi la conception a cette forme (p. 346) |
| **glossaire** | les termes et acronymes (p. 346) |
| **contrôle du document** | version, date, statut, historique, procédure de changement (p. 346) |

## Documenter le rationale

Quatre décisions à consigner (p. 346) :

1. le concept retenu parmi des alternatives ;
2. les structures instanciées à partir de ce concept ;
3. les relations et interfaces définies ;
4. les ressources allouées.

> If you leave it until later, you will not remember why you did things. (p. 347)

Le minimum tient en un tableau (p. 347) :

| Décision et lieu | Rationale et hypothèses (alternatives écartées) |
|---|---|
| introduire la concurrence dans le connecteur | recevoir plusieurs événements simultanément |
| ajouter une file de messages | coût de performance accepté pour satisfaire QA-3 |

Questions à se poser si l'on documente davantage : quelle preuve a justifié la décision ? qui a fait quoi ? quels raccourcis ont été pris ? quels compromis ? quelles hypothèses ? (p. 347).

## Les parties prenantes et leurs vues

| Partie prenante | Vues qui l'intéressent |
|---|---|
| chef de projet | décomposition, uses, couches ; déploiement, affectation du travail ; contexte (p. 347-348) |
| développeur | décomposition, uses, généralisation ; C&C de ses composants ; déploiement, implémentation ; interfaces (p. 348-349) |
| testeur, intégrateur | décomposition, uses, modèle de données ; toutes les C&C ; déploiement ; interfaces et comportement (p. 349) |
| utilisateur final | C&C de flux ; déploiement ; contexte (p. 349-350) |
| analyste | tout ce qui permet d'évaluer les qualités (p. 350) |
| exploitation | décomposition, uses ; C&C ; déploiement et installation ; guide de variabilité (p. 350) |
| futur architecte | tout, en particulier le rationale (p. 350) |

## Considérations pratiques

- **outils de modélisation** : versionnement, cohérence, traçabilité, génération ; leur prix se compare au coût de faire soi-même (p. 351) ;
- **documentation en ligne** : pages courtes, liens, wiki ; droits de lecture et d'écriture distincts (p. 351) ;
- **stratégie de publication** : versionner la documentation, la publier avant les jalons, laisser aux développeurs le temps de s'en servir (p. 351).

## Ce que ce chapitre impose à un HLD

1. **Un HLD est un ensemble de vues choisies**, pas un document unique (p. 332).
2. **Chaque vue répond à une question** et expose certaines qualités (p. 332).
3. **Le rationale est obligatoire** : décision, alternative écartée, hypothèse (p. 346-347).
4. **La correspondance entre vues** est ce qui fait tenir l'ensemble (p. 345).
5. **La documentation se publie et se versionne** comme le code (p. 351).
