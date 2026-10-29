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

## Règles

- Ne jamais présenter une hypothèse comme un critère validé.
- Ne pas inventer une règle métier : la mettre en question ouverte.
- Ne pas écrire de test ni de code : la sortie validée repart vers `tdd-pair`, qui la prendra comme Test List de niveau US.
- Si l'US est trop grosse pour 5 à 8 scénarios, le dire et proposer une découpe en US plutôt que de comprimer.
- Si l'US contient déjà des scénarios, ne pas les réécrire : signaler ceux qui sont ambigus, non testables ou multi-comportements, et proposer la correction.

---

**Provenance** : pratique courante (critères d'acceptation, scénarios à la `Étant donné / Quand / Alors`), **hors sources du kit**. GOOS fournit désormais le test d'acceptation et la double boucle (`docs/goos/02-walking-skeleton.md`, p. 39-40), mais il place explicitement la découpe des stories hors de son périmètre (p. 34) : cette commande reste donc sans source sur le découpage, et le dit.
