---
name: story-slicing
description: Découper un travail trop gros en tranches verticales livrables — couper par résultat, par critère d'acceptation ou par Good-Better-Best, choisir le bon moment pour découper, et refuser la découpe par couche technique ou la découpe de tout le backlog d'avance.
---

# Story slicing — découper par la valeur

## Question à laquelle ce skill répond

**Ce travail est trop gros pour le cycle : où et comment le couper ?**

Il ne répond pas à « faut-il le faire ? » (`prioritizing-opportunities`), ni « cette story est-elle prête ? » (`user-stories`), ni « quel test écrire ? » (`tdd-by-example`). Il produit une **tranche** : un morceau plus petit, vertical, évaluable.

## Règles dures

1. **Jamais de coupe horizontale.** Une tranche par couche (écran / logique / base) n'est pas une tranche : rien n'est évaluable avant la fin (p. 134-135). Chaque morceau contient un peu de chaque couche, comme un cupcake.
2. **Une tranche se goûte.** Elle doit permettre à un utilisateur d'accomplir une tâche ou d'atteindre un but significatif (p. 136, 151). « Half a baked cake, not a half-baked cake » (p. 136).
3. **La taille dépend de l'interlocuteur.** Un besoin utilisateur peut être gros ; c'est la story de **développement** qui doit tenir en quelques jours (p. 137-138). Ne pas reformuler le besoin pour le faire entrer dans le cycle.
4. **Découper est une conversation, pas une édition de ticket.** Sans développeur et testeur dans la pièce, il n'y a pas eu de découpe, seulement un redécoupage de libellés (p. 140, 220).
5. **Juste-à-temps.** Ne découper finement que ce qui entre dans le prochain cycle (p. 240). Un backlog de micro-stories fait perdre la vue d'ensemble.
6. **Découper pour apprendre ou pour livrer, jamais pour « faire plus petit ».** Chaque tranche a un but nommé : réduire un risque, atteindre un outcome, ou vérifier un critère d'acceptation (p. 240-241).
7. **Une tranche technique n'est pas une release.** Le *walking skeleton* est un jalon interne (p. 56). Le montrer aux utilisateurs est une embarrassment assumée par le livre.
8. **Ne pas confondre couper et amincir.** *Split* = plusieurs stories ; *thin* = retirer le non-nécessaire d'une seule (p. 221, 227). Une story amincie reste entière.

## Arbre de décision

```
Le travail ne rentre pas dans le cycle.
│
├─ La solution coûte trop cher (budget, délai, complexité) ?
│  └─ OUI → ne pas découper : changer de solution (p. 134).
│           Revenir au problème et au résultat visé.
│
├─ La story est-elle évaluable telle quelle ?
│  └─ NON → découpe verticale par outcome utilisateur (p. 27-29, 136).
│
├─ Les critères d'acceptation se lisent-ils comme plusieurs morceaux ?
│  └─ OUI → une story par critère vérifiable (p. 228).
│
├─ Peut-on retirer du contenu sans perdre la valeur ?
│  └─ OUI → Good-Better-Best : redescendre à « good enough for now » (p. 229-232).
│
├─ Le risque dominant est-il technique (perf, intégration, échelle) ?
│  └─ OUI → première tranche = functional walking skeleton (p. 55),
│           jalon interne, pas une release (p. 56).
│
└─ Aucun de ces cas ?
   └─ La story est peut-être déjà à la bonne taille.
      Ne pas découper. Vérifier la readiness avec `user-stories`.
```

## Les quatre gestes, avec leur critère de réussite

| Geste | On l'utilise quand | Critère de réussite | Page |
|---|---|---|---|
| Couper par outcome | la story mélange plusieurs buts utilisateur | chaque tranche sert un acteur et un résultat nommés | p. 27-29 |
| Couper par critère d'acceptation | les critères sont déjà écrits et hétérogènes | chaque tranche vérifie un critère, démontrable seule | p. 228 |
| Amincir par Good-Better-Best | la story est bonne mais trop riche | une version « good enough » reste utile et livrable | p. 229-232 |
| Traverser tôt (walking skeleton) | le risque est technique, pas fonctionnel | la tranche expose le risque avant d'ajouter des features | p. 55-56 |

**Ce ne sont pas des patterns numérotés.** Patton ne fournit aucune taxonomie ; présenter cette liste comme exhaustive serait une invention. Si aucun geste ne s'applique, le dire.

## Signaux d'alerte

| Signal | Ce qu'il révèle | Réponse |
|---|---|---|
| « On découpe en front / back / base » | coupe horizontale | refuser : rien d'évaluable |
| « C'est un epic, pas une story » dit sur un ton de reproche | abus de vocabulaire | l'epic est peut-être la bonne taille métier (p. 141) |
| Le backlog est plein de stories de 2 jours | découpe d'avance | remonter d'un niveau, découper juste-à-temps (p. 240) |
| Une story par écran | découpe par UI, pas par tâche | vérifier le but utilisateur atteint (p. 151) |
| « MVP » employé pour une version dégradée | mauvaise définition | c'est le plus petit produit qui atteint le résultat (p. 33) |
| Personne ne parle pendant l'atelier | réunion, pas atelier | arrêter, réduire à 3-5 personnes (p. 221, 225) |
| La tranche n'a pas de résultat nommé | découpe sans but | nommer l'outcome ou le risque avant de couper |

## Checklist de revue d'une découpe

Pour chaque tranche proposée :

- [ ] Elle est **verticale** : un peu de chaque couche, pas une couche entière.
- [ ] Elle est **évaluable seule** : un utilisateur peut accomplir quelque chose, ou l'équipe peut mesurer un risque.
- [ ] Son **but est nommé** : outcome, critère d'acceptation, ou risque.
- [ ] Elle tient dans le **cycle** — sinon, elle se découpe encore.
- [ ] Elle **ne dépend pas d'une tranche ultérieure** pour avoir de la valeur.
- [ ] Le **découpage est justifié par une conversation** avec les builders, pas par le format d'un outil.
- [ ] Les tranches **non nécessaires au cycle** ne sont pas découpées.
- [ ] Si c'est un *walking skeleton*, il est **explicitement interne** et n'est pas annoncé comme une release.

## Format de réponse

```
## Découpe proposée

**Travail d'origine** : <une phrase, avec le besoin ou l'outcome>
**Pourquoi il ne rentre pas** : <taille / risque / coût — et lequel des trois>
**Geste retenu** : <outcome | critère d'acceptation | Good-Better-Best | walking skeleton>
**Justification** : <page et phrase du livre>

| Tranche | But nommé | Ce qu'elle prouve | Taille estimée |
|---|---|---|---|

**Ce qui n'est pas découpé, et pourquoi** : <le reste du backlog reste gros>
**Risque de la découpe** : <ce que cette coupe pourrait casser>
**Décision à reprendre si** : <condition>
```

Si le cas ne relève pas d'une découpe : le dire en une phrase et renvoyer au skill compétent.

## Refus explicites

- Refuser de découper **sans conversation** avec un développeur et un testeur.
- Refuser une **coupe par couche technique**, même présentée comme « plus simple à planifier ».
- Refuser d'appeler **MVP** une version dégradée sans outcome nommé.
- Refuser de découper **tout le backlog** d'avance.
- Refuser de **prioriser** entre deux outcomes : c'est `prioritizing-opportunities`.
- Refuser de **juger la readiness** d'une story : c'est `user-stories`.
- Refuser de décrire **un scénario complet avec ses branches** : c'est `use-cases`.
- Refuser d'inventer un **catalogue de patterns** que le livre ne contient pas.

## Délégations

| Situation | Skill |
|---|---|
| La story est-elle prête, au sens INVEST ? | `user-stories` |
| Faut-il poursuivre cette opportunité ? | `prioritizing-opportunities` |
| Quel résultat mesurer, et comment ? | `framing-outcomes` |
| Quel comportement doit changer, chez quel acteur ? | `mapping-desired-behavior-impacts` |
| Quel scénario complet, avec quelles extensions ? | `use-cases` |
| Par où entrer dans le code, et quand est-ce fini ? | `outside-in-tdd` |
| Quel test écrire maintenant ? | `tdd-by-example` |
| Où tracer une frontière, dans quel sens vont les dépendances ? | `clean-architecture` |

## Référence complète

`docs/agent-kit/user-story-mapping/` — tranche : ch. 2-4, 10-12, 16-17. Commencer par `00-index.md` pour la pagination (`page imprimée = page PDF − 46`) et les chapitres écartés.
