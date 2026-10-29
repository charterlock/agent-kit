# Attributs de qualité et exigences architecturales

Chapitres 3 (p. 39-50) et 19 (p. 277-287).

## La fonctionnalité ne détermine pas l'architecture

> Given a set of required functionality, there is no end to the architectures you could create to satisfy that functionality. (p. 40)

Si la fonctionnalité était le seul critère, un bloc monolithique suffirait. On découpe le système pour **d'autres raisons** : ce sont les attributs de qualité (p. 40).

Le livre préfère parler de **responsabilités** plutôt que de « fonctionnalités » : « quelles contraintes de temps sur ces responsabilités ? », « quelles modifications anticipe-t-on ? », « quels utilisateurs peuvent les exécuter ? » sont des questions actionnables (p. 41).

## Attribut de qualité

> A quality attribute (QA) is a measurable or testable property of a system that is used to indicate how well the system satisfies the needs of its stakeholders beyond the basic function of the system. (p. 39)

Deux familles (p. 42) :

- **à l'exécution** : disponibilité, performance, sécurité, usabilité ;
- **au développement** : modifiabilité, testabilité, déployabilité.

### Trois problèmes des définitions usuelles

1. elles ne sont **pas testables** : « le système sera modifiable » ne veut rien dire sans dire modifiable *pour quel changement* (p. 41) ;
2. le **classement** des sujets fait débat : une attaque par déni de service est-elle disponibilité, performance, sécurité ou usabilité ? (p. 41) ;
3. chaque communauté a son **vocabulaire** : événement, attaque, faute, saisie utilisateur désignent parfois le même phénomène (p. 42).

La réponse aux deux premiers problèmes : le **scénario de qualité**. La réponse au troisième : une forme commune pour tous les attributs (p. 42).

## Le scénario de qualité en six parties

| Partie | Contenu |
|---|---|
| **stimulus** | l'événement qui arrive au système ou au projet (p. 42) |
| **source** | l'entité qui l'a produit ; une source de confiance n'est pas traitée comme une source hostile (p. 42-43) |
| **response** | l'activité attendue en réaction (p. 43) |
| **response measure** | la mesure qui rend le scénario testable (p. 43) |
| **environment** | l'état du système : surcharge, fonctionnement normal, développement, test (p. 43) |
| **artifact** | la cible : le système entier, un sous-ensemble, un magasin de données (p. 43) |

Les quatre premières parties sont le cœur ; les deux dernières sont souvent oubliées et changent l'interprétation (p. 43).

**Scénario général** : indépendant du système, il sert à brainstormer. **Scénario concret** : propre au système, il sert de critère (p. 43-44).

## Tactiques et patterns

> A tactic is a design decision that influences the achievement of a quality attribute response. (p. 45)

Un **pattern** est une solution récurrente à un problème de conception dans un contexte ; il regroupe souvent plusieurs décisions et **plusieurs tactiques** (p. 45).

Pourquoi raisonner en tactiques plutôt qu'en patterns (p. 46-47) :

1. aucun pattern ne couvre exactement le besoin ; les tactiques comblent les écarts ;
2. sans pattern, elles permettent de construire un fragment de conception « à partir des premiers principes » ;
3. elles rendent la conception et l'analyse plus systématiques.

Une tactique se **raffine** selon le contexte : « utiliser un intermédiaire » devient couche, broker, proxy ou tier selon le cas (p. 47).

### Le piège de la dette

Une architecture se dégrade par « death by a thousand cuts » : ajouts de fonctionnalités et corrections de bugs érodent les qualités (p. 46). C'est une **dette d'architecture**, à traiter par refactoring — au niveau code comme au niveau architecture (p. 46).

## Exigences architecturalement significatives (ASR)

> An architecturally significant requirement (ASR) is a requirement that will have a profound effect on the architecture. (p. 277)

Sans ASR, pas d'architecture réussie possible (p. 277). Les ASR prennent souvent la forme de scénarios de qualité, mais pas toujours.

### Pourquoi les documents d'exigences déçoivent

| Problème | Conséquence |
|---|---|
| l'essentiel du document porte sur les fonctionnalités | ce qui façonne le moins l'architecture (p. 278) |
| les exigences de qualité y sont mal capturées | « le système doit être modulaire » n'est pas falsifiable (p. 278) |
| beaucoup de pilotes ne sont pas des observables | objectifs métier, hypothèses d'équipe, contraintes d'acquisition (p. 278-279) |

### Où chercher les ASR

Le livre donne des catégories à fouiller dans un document d'exigences (p. 279) :

usage et rôles, temps et coordination, éléments externes et protocoles, réseau, orchestration, sécurité, données, ressources (temps, mémoire, concurrence, énergie), gestion de projet et équipes, choix matériels, flexibilité et configuration, technologies nommées.

**L'évolution de chacun de ces éléments est elle-même architecturale** (p. 279).

### L'entretien avec les parties prenantes

Les parties prenantes ne connaissent souvent pas leurs exigences de qualité (p. 280). L'architecte aide à les établir, en expliquant le coût d'une exigence (« 24/7, voici ce que cela coûte ») et en proposant mieux que demandé quand c'est possible (p. 280).

Technique utile : **jouer l'idiot** pour obtenir un ordre de grandeur. « 24 heures, ça irait ? — Non ! — Une heure ? — Non ! — Dix secondes ? — Bon, disons ça. » (p. 281-282).

### Le Quality Attribute Workshop (QAW)

Atelier facilité, avant que l'architecture soit terminée (p. 280-281) :

1. présentation du métier et de la mission ;
2. présentation du plan d'architecture, s'il existe ;
3. identification des pilotes architecturaux ;
4. brainstorming de scénarios par les parties prenantes ;
5. consolidation des scénarios similaires ;
6. priorisation par vote (30 % du nombre de scénarios par participant) ;
7. raffinement des scénarios retenus au format en six parties.

Sorties : liste des pilotes, scénarios priorisés, justification des décisions ultérieures, guide des prototypes, ordre de développement (p. 281).

## L'arbre d'utilité

Quand les parties prenantes ne sont pas disponibles, l'architecte construit un **utility tree** : une représentation descendante de ce qu'il croit être les ASR critiques (p. 284).

```
Utility
├─ Performance
│   ├─ temps de réponse  → scénario (H, H)
│   └─ débit             → scénario (M, M)
├─ Modifiabilité
│   └─ changement routinier → scénario (H, L)
└─ Sécurité
    └─ confidentialité   → scénario (H, M)
```

Chaque scénario est noté sur deux axes (p. 284-285) :

- **valeur métier** : H = indispensable, M = important mais non vital, L = agréable ;
- **risque technique** : H = « cela m'empêche de dormir », M = préoccupant, L = maîtrise.

L'arbre sert à **choisir ce qu'on conçoit et ce qu'on évalue en premier** (p. 285). Il est aussi l'entrée de l'ATAM (p. 317).

## Ce que ce chapitre impose à un HLD

1. **Chaque qualité est un scénario en six parties**, avec une mesure (p. 43).
2. **Les exigences fonctionnelles ne suffisent pas** à justifier l'architecture (p. 40).
3. **Les ASR sont identifiées, pas supposées** : document, entretiens, objectifs métier (p. 278-282).
4. **L'arbre d'utilité rend les priorités explicites** et se révise (p. 284-285).
