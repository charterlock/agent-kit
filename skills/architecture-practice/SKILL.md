---
name: architecture-practice
description: High-level design (HLD) — architecture de système : pilotes architecturaux, scénarios de qualité en six parties, structures module/C&C/allocation, vues, rationale, ADD, ATAM, évaluation légère. Use when producing a high-level design document from requirements, choosing which views to document, running an architecture review, or justifying a structural decision with its tradeoffs. Pour la direction des dépendances et les frontières dans le code, clean-architecture ; pour le modèle métier, ddd ; pour les mécanismes de résilience à l'exécution, resilience.
---

# Architecture en pratique — Bass, Clements, Kazman

Référence complète : `docs/agent-kit/architecture-practice/` (`02-quality-attributes-and-requirements.md` pour les pilotes, `03-designing-and-evaluating.md` pour ADD et l'ATAM, `04-documenting.md` pour les vues et le rationale). Pages de l'édition imprimée (4<sup>e</sup> éd., 2021).

**Périmètre** : ce skill possède la **production et la défense d'un document d'architecture** — quelles structures, quelles vues, quelles décisions, comment les évaluer. Il ne possède ni la direction des dépendances dans le code (`clean-architecture`), ni le modèle métier (`ddd-*`), ni les mécanismes de résilience (`resilience`), ni la découpe des exigences (`user-stories`, `use-cases`).

**Postulat de lecture** : une architecture est « the set of structures needed to reason about the system » (p. 2). Un document qui ne permet de raisonner sur aucune qualité n'est pas un document d'architecture, c'est une illustration.

## 1. Règles dures

1. **Une architecture est un ensemble de structures**, pas un diagramme unique (p. 2).
2. **La fonctionnalité ne justifie pas l'architecture** : ce sont les qualités qui la façonnent (p. 40).
3. **Toute qualité s'exprime en scénario de six parties**, avec une mesure (p. 43).
4. **Les pilotes architecturaux (ASR) se cherchent**, ils ne se supposent pas : documents, entretiens, objectifs métier (p. 277-282).
5. **Chaque vue répond à une question** et expose certaines qualités ; une vue sans question est décorative (p. 332).
6. **Chaque vue a un coût** : ne documenter que ce dont le bénéfice dépasse le coût (p. 332).
7. **Toute décision consigne l'alternative écartée et l'hypothèse** (p. 346-347).
8. **Concevoir par itérations**, avec un but explicite par itération (p. 291-292).
9. **Évaluer contre des scénarios**, pas contre des goûts (p. 309).
10. **Nommer les risques**, pas un verdict « bonne architecture » (p. 314).
11. **La correspondance entre vues fait tenir l'ensemble** (p. 345).
12. **La documentation se versionne et se publie** comme le code (p. 351).

## 2. Arbre de décision — produire un HLD

```
On me demande un HLD. Par quoi commencer ?
├─ les pilotes sont-ils connus ?
│   ├─ non → chercher les ASR (documents, entretiens, objectifs métier)
│   │        puis les écrire en scénarios de qualité (six parties)
│   └─ oui → les prioriser dans un arbre d'utilité (valeur métier, risque technique)
├─ quelles structures faut-il montrer ?
│   ├─ découpage du code, affectation du travail ....... vue de modules
│   ├─ exécution, flux, disponibilité, performance .... vue C&C
│   └─ machines, environnements, équipes .............. vue d'allocation
├─ une qualité est-elle transversale ?
│   └─ oui → vue de qualité dédiée (sécurité, erreurs, performance)
├─ la documentation est-elle complète ?
│   └─ ajouter correspondance entre vues, contexte, rationale, glossaire
└─ peut-on défendre les choix ?
    └─ évaluation légère (interne) ou ATAM (externe)
```

## 3. Les scénarios de qualité

| Partie | Question |
|---|---|
| source | qui produit le stimulus ? |
| stimulus | quel événement arrive ? |
| artifact | quelle partie du système est visée ? |
| environment | dans quel état (surcharge, nominal, test) ? |
| response | que doit faire le système ? |
| response measure | quelle mesure prouve que c'est fait ? |

Un scénario sans **mesure** n'est pas un scénario, c'est un souhait (p. 43). Un scénario **général** sert à brainstormer ; un scénario **concret** sert de critère (p. 43-44).

## 4. Les vues à produire

| Vue | Éléments | Ce qu'elle prouve |
|---|---|---|
| modules | modules, couches | maintenabilité, impact d'un changement (p. 333) |
| C&C | composants, connecteurs | performance, disponibilité, flux (p. 335) |
| allocation | logiciel → environnement | déploiement, sécurité, coût d'exploitation (p. 337) |
| qualité | extrait transversal | sécurité, erreurs, performance (p. 338) |

Une vue de modules **ne dit rien** du comportement à l'exécution (p. 334). Une vue C&C **porte les protocoles** : ordre, contrôle, erreurs, timeouts (p. 335).

## 5. Signaux d'alerte

| Signal observé | Diagnostic | Action |
|---|---|---|
| un seul diagramme de déploiement comme « architecture » | structures manquantes | ajouter modules et C&C (p. 7) |
| des qualités citées sans mesure | scénarios absents | réécrire en six parties (p. 43) |
| un HLD qui liste des technologies sans question | décisions non justifiées | ajouter le rationale et l'alternative écartée (p. 346) |
| des vues qui ne se recoupent jamais | pas de correspondance | table de correspondance (p. 345) |
| un diagramme de classes pour parler de performance | mauvaise notation | choisir la notation selon la question (p. 331) |
| une revue qui note l'architecture sur 10 | évaluation non fondée | évaluer par scénarios, nommer les risques (p. 309, 314) |
| un pattern appliqué sans qualités cibles | pattern décoratif | repartir des pilotes (p. 45) |
| une documentation jamais publiée | elle sera périmée | versionner et publier avant les jalons (p. 351) |

## 6. Checklist de revue

- [ ] Les pilotes architecturaux sont nommés et priorisés (arbre d'utilité).
- [ ] Chaque pilote est un scénario de qualité avec une mesure.
- [ ] Au moins une structure de chaque catégorie pertinente est documentée.
- [ ] Chaque vue annonce la question à laquelle elle répond.
- [ ] Les interfaces et protocoles sont documentés, pas seulement les boîtes.
- [ ] La correspondance entre vues existe.
- [ ] Chaque décision majeure a son rationale et son alternative écartée.
- [ ] Les risques et les compromis sont nommés.
- [ ] La documentation est versionnée et datée.
- [ ] Une évaluation a eu lieu (ATAM ou évaluation légère).

## 7. Refus explicites

| Demande | Réponse |
|---|---|
| « Fais-moi un HLD, on verra les exigences après » | Refuser l'ordre : les pilotes précèdent les structures (p. 277, 292). |
| « Un diagramme de classes suffit » | Refuser : il ne dit rien de l'exécution ni de la performance (p. 331, 334). |
| « Documente tout, à fond » | Refuser : chaque vue a un coût, documenter ce qui sert (p. 332). |
| « Note l'architecture sur 10 » | Refuser la métrique : nommer risques, sensibilités et compromis (p. 314-315). |
| « Applique le pattern X, c'est le meilleur » | Refuser : un pattern répond à des pilotes, pas à la mode (p. 45). |
| « On fera l'évaluation quand ce sera fini » | Signaler que l'évaluation réduit le risque avant construction (p. 309, 313). |
| « Copie l'architecture de ce système connu » | Vérifier les pilotes : un contexte différent justifie une autre structure (p. 290). |
| « Le rationale, c'est du temps perdu » | Refuser : sans lui, le futur architecte ne saura pas pourquoi (p. 346-347). |

## 8. Format de réponse

1. **Les pilotes** — ASR et scénarios de qualité, avec leur priorité.
2. **Le contexte** — ce qui est dans le système, ce qui est dehors.
3. **Les structures proposées** — par catégorie, avec la question à laquelle chacune répond.
4. **Les vues à produire** — et celles qu'on écarte, avec la raison.
5. **Les décisions et leurs alternatives** — rationale, hypothèses, compromis.
6. **Les risques** — ce qui reste incertain, et ce qui les révélerait.
7. **L'évaluation** — quel scénario, quel résultat, quel risque confirmé ou levé.

Un HLD sans pilotes est une opinion. Un HLD sans rationale est un dessin.
