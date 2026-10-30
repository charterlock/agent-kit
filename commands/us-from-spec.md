---
description: Lit un document de spécification et produit une US candidate par capacité utilisateur, avec ses scénarios, dans docs/us/. Ne code rien ; chaque US reste PAS PRÊTE tant que le PO n'a pas validé.
---

Spec : $ARGUMENTS

Si l'argument est vide, demande le chemin du document de spécification et arrête-toi. Ne lis aucun autre fichier.

Charge le skill `user-stories` avant d'écrire, et `use-cases` pour le scénario nominal et les extensions. Tu rédiges des US **candidates**, pas des décisions. Aucun code, aucun test.

## Étapes

1. **Lire la spec en entier.** Ce qui n'est pas écrit devient une question, jamais une règle.
2. **Extraire les capacités.** Une capacité est un but qu'un rôle atteint, observable de l'extérieur. Ne sont pas des US : les exigences techniques (performance, sécurité, format), les décisions d'interface, les règles sans acteur. Les lister dans `docs/us/00-index.md`, section « Hors US », avec leur source.
3. **Une US par capacité**, dans `docs/us/NN-<slug>.md` : NN sur deux chiffres dans l'ordre de la spec, slug en minuscules sans accents.
4. **Écrire chaque US** selon le gabarit ci-dessous : 3 à 8 scénarios, cas d'erreur et limites obligatoires, valeurs concrètes tirées de la spec ou marquées hypothèses.
5. **Si une capacité dépasse 8 scénarios**, la découper par opération ou par frontière de données (`user-stories`, § 5). Jamais par couche. Ne pas comprimer.
6. **Écrire `docs/us/00-index.md`** : un tableau des US avec leur verdict, la section « Hors US », et les questions transverses.
7. **Rendre le rapport** : nombre d'US, nombre de questions, capacités ambiguës.

## Gabarit d'une US

```text
# US-NN — <titre court>

En tant que <rôle>, je veux <capacité>, afin de <bénéfice>.

**Source** : <fichier de spec>, <section>

## Scénarios

### S1 — <titre>
Étant donné <contexte concret>
Quand <action>
Alors <résultat observable>

## Hypothèses
H1 — ...

## Questions ouvertes
Q1 — ...

## Hors périmètre
- ...

## Readiness
| Critère | Oui / Non |
|---|---|
| Rôle, capacité et bénéfice en une phrase | |
| Fermée : un but atteint, pas une activité | |
| Testable : l'observation qui prouve la fin est nommée | |
| Petite : traverse le flux en quelques jours | |
| Cas d'erreur et limites écrits | |
| Hors périmètre écrit | |
| Le PO a validé dans ce fichier | |

**Verdict** : `PAS PRÊTE` tant que la dernière ligne n'est pas `Oui`. `PRÊTE` seulement si toutes les lignes le sont.
```

## Règles

- Ne jamais présenter une hypothèse comme un critère validé.
- Ne jamais inventer un montant, un délai, un rôle ou une règle de gestion : une question ouverte.
- Une US `PAS PRÊTE` n'entre pas dans `tdd-pair`.
- Si `docs/us/NN-<slug>.md` existe déjà, le signaler et ne pas l'écraser.
- N'écrire que dans `docs/us/`.
