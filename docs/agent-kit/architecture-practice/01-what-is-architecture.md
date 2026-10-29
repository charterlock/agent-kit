# Ce qu'est une architecture

Chapitre 1 (p. 1-22).

## Définition

> The software architecture of a system is the set of structures needed to reason about the system. (p. 2)

Le livre écarte les définitions par les « décisions importantes » ou « précoces » : beaucoup de décisions précoces ne sont pas architecturales, et certaines décisions architecturales arrivent tard (p. 2). Une **structure** est vérifiable ; une décision « majeure » ne l'est pas.

### Cinq implications

| Implication | Conséquence |
|---|---|
| l'architecture est un ensemble de structures | aucune structure seule n'est « l'architecture » (p. 2) |
| c'est une abstraction | elle omet volontairement les détails internes ; seules les interfaces publiques comptent (p. 3) |
| l'architecture est de la conception, mais toute conception n'est pas de l'architecture | beaucoup de décisions restent aux développeurs (p. 3) |
| tout système a une architecture | mais elle n'est pas forcément **connue** : d'où l'importance de la documentation (p. 3) |
| toutes les architectures ne sont pas bonnes | la définition est indifférente à la qualité ; d'où l'évaluation (p. 4) |

Le comportement des éléments fait partie de l'architecture **dans la mesure où il aide à raisonner** sur le système (p. 4).

## Les trois catégories de structures

> Architectural structures can be divided into three major categories. (p. 7)

| Catégorie | Éléments | Question à laquelle elle répond |
|---|---|---|
| **Component-and-connector (C&C)** | composants (services, clients, serveurs, filtres) et connecteurs (appels, pipes, messages) | comment le système s'exécute : composants majeurs, magasins partagés, réplication, parallélisme (p. 7) |
| **Module** | modules (classes, paquets, couches) | comment le code est découpé : unités d'implémentation, affectation du travail (p. 7-8) |
| **Allocation** | éléments logiciels et éléments d'environnement | où le logiciel s'exécute et qui le développe (p. 17) |

**Les C&C sont les plus visibles, mais les deux autres ne doivent pas être oubliées** (p. 7). Un HLD qui ne montre qu'une vue de déploiement, ou qu'une décomposition, est incomplet.

### Structures utiles et qualités concernées

| Structure | Type | Qualités |
|---|---|---|
| décomposition | module | modifiabilité |
| uses | module | sous-ensembles, extensibilité |
| couches | module | portabilité, modifiabilité |
| classes | module | modifiabilité, extensibilité |
| modèle de données | module | modifiabilité, performance |
| services | C&C | interopérabilité, disponibilité, modifiabilité |
| concurrence | C&C | performance |
| déploiement | allocation | performance, sécurité, énergie, disponibilité, déployabilité |
| affectation du travail | allocation | efficacité du développement |

D'après la table 1.1, p. 17.

## Une bonne architecture

Le critère n'est pas l'élégance : c'est la capacité à **satisfaire les exigences qui comptent** et à **supporter le changement** (p. 19-21). Une architecture qui rend un changement probable coûteux est mauvaise, même si elle est cohérente.

## Architecture logicielle, architecture système, architecture d'entreprise

| Niveau | Périmètre |
|---|---|
| **système** | matériel, logiciel et humains ; mappe les fonctions sur des processeurs et des réseaux (p. 4) |
| **logiciel** | la structure du logiciel et ses interactions (p. 5) |
| **entreprise** | processus, flux d'information, personnel, unités organisationnelles (p. 5) |

Le logiciel vit **dans** un système et une entreprise qui lui imposent des contraintes. Un HLD qui ignore ces contraintes est incomplet (p. 5).

## Ce que ce chapitre impose à un HLD

1. **Nommer les structures**, pas seulement dessiner des boîtes (p. 2).
2. **Couvrir au moins une structure de chaque catégorie** quand elles sont pertinentes : décomposition, C&C, déploiement (p. 7-17).
3. **Dire à quelle question chaque structure répond** : une vue sans question est de la décoration (p. 17).
4. **Assumer l'abstraction** : ne pas documenter les détails internes des éléments (p. 3).
