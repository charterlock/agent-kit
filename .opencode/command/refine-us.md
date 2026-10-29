---
description: Brouillonne les scénarios d'acceptation d'une US, en hypothèses à valider — ne code rien.
---

US : $ARGUMENTS

Tu rédiges des scénarios **candidats**, pas des critères décidés. Aucun code, aucune modification de fichier, aucun test.

Rends exactement ceci :

## Scénarios proposés

5 à 8 scénarios. Pour chacun un titre et un bloc :

```text
Étant donné <contexte concret>
Quand <action>
Alors <résultat observable>
```

Valeurs concrètes — montants, devises, états, dates, identifiants. Jamais « valide », « correct » ou « normal ». Un scénario = un comportement observable. Les cas d'erreur et les cas limites sont obligatoires : ce sont eux qui portent les invariants.

## Séparation

| # | Scénario | Métier — à valider par le PO | Technique — décision dev |
|---|---|---|---|

Technique : timeout, reprise, double soumission, idempotence, état vide, concurrence, ordre des appels. Métier : tout ce qui engage une règle, un droit, un montant, une obligation.

## Hypothèses

Chaque hypothèse prise pour écrire un scénario, une par ligne, préfixée `H1`, `H2`… Une hypothèse non validée reste une hypothèse, même si elle paraît évidente.

## Questions ouvertes

Une question par ligne, préfixée `Q1`, `Q2`… Sans réponse inventée. Ce sont les questions à poser au PO, pas des points à trancher seul.

## Ce qui n'est pas couvert

Les cas que tu ne sais pas trancher, et ceux qui demandent une décision de périmètre.

## Découpe proposée

Seulement si l'US ne tient pas en 5 à 8 scénarios. Propose 2 à 4 tranches, chacune avec :

```text
Tranche <n> — <titre>
Test d'acceptation : <ce qui doit être démontrable au client>
Ce qui est dehors : <ce que cette tranche ne fait pas>
```

Puis vérifie chaque tranche contre trois critères, et dis laquelle échoue :

1. elle a son propre test d'acceptation en langage métier (GOOS p. 39) ;
2. elle traverse le système de bout en bout, pas une couche (GOOS p. 4) ;
3. elle a un critère de fin observable (GOOS p. 41).

Une tranche qui échoue au critère 2 est un plan de construction déguisé, pas une tranche. Le **critère de validité** vient de GOOS ; la **méthode** de découpe (story splitting) est hors sources : ne pas présenter une technique nommée comme si elle venait du kit.

## Règles

- Ne jamais présenter une hypothèse comme un critère validé.
- Ne pas inventer une règle métier : la mettre en question ouverte.
- Ne pas écrire de test ni de code : la sortie validée repart vers `tdd-pair`, qui la prendra comme Test List de niveau US.
- Si l'US est trop grosse pour 5 à 8 scénarios, le dire et remplir « Découpe proposée » plutôt que de comprimer.
- Ne jamais nommer une technique de découpe (SPIDR, INVEST…) comme si elle venait du kit : la méthode est hors sources, seul le critère de validité est sourcé.
- Si l'US contient déjà des scénarios, ne pas les réécrire : signaler ceux qui sont ambigus, non testables ou multi-comportements, et proposer la correction.

---

**Provenance** : pratique courante (critères d'acceptation, scénarios à la `Étant donné / Quand / Alors`), **hors sources du kit**. GOOS fournit désormais le test d'acceptation et la double boucle (`docs/goos/02-walking-skeleton.md`, p. 39-40), mais il place explicitement la découpe des stories hors de son périmètre (p. 34) : cette commande reste donc sans source sur le découpage, et le dit.
