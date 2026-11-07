# US-01 — Exporter les factures d'un mois en CSV

*Exemple fictif. Produit par `/backlog`, puis passé à `/refine-us`. La validation PO est inventée pour montrer la forme d'une US prête.*

En tant qu'expert-comptable responsable de mission, je veux exporter en une fois les factures d'un mois avec leur total, afin de clôturer sans recomposer le grand livre dans un tableur.

**Cap** : C1 — Exporter les factures d'un mois avec leur total
**Impact** : I1 — clôturer sans recomposer le grand livre dans un tableur
**Source** : carte d'impact du 2026-05-12, livrable 1.
**Validé par** : Claire Maury, 2026-05-20

## Scénarios

### S1 — Export nominal
Étant donné 1 248 factures émises en mars 2026 pour 2 341 780,00 € HT
Quand j'exporte mars 2026 en CSV
Alors le fichier contient 1 248 lignes et le total affiché vaut 2 341 780,00 € HT

### S2 — Avoirs du mois
Étant donné 37 avoirs émis en mars 2026 pour -18 420,00 € HT
Quand j'exporte mars 2026
Alors les 37 avoirs figurent en négatif et le total affiché vaut 2 323 360,00 € HT

### S3 — Mois sans facture
Étant donné aucune facture émise en février 2026
Quand j'exporte février 2026
Alors le fichier contient l'en-tête seul et le total affiché vaut 0,00 € HT

### S4 — Brouillons exclus
Étant donné 12 factures en brouillon en mars 2026
Quand j'exporte mars 2026
Alors les 12 brouillons sont absents du fichier et le rapport indique « 12 factures non émises ignorées »

### S5 — Double clic
Étant donné un export de mars 2026 déjà lancé
Quand je clique une seconde fois sur « Exporter »
Alors un seul fichier est produit, avec 1 248 lignes

### S6 — Devise non prise en charge
Étant donné 4 factures en CHF émises en mars 2026
Quand j'exporte mars 2026
Alors ces 4 factures sont exclues du fichier et listées dans le rapport comme « devise non prise en charge »

## Séparation

| # | Scénario | Métier — à valider par le PO | Technique — décision dev |
|---|---|---|---|
| S1 | Export nominal | périmètre : factures émises dans le mois | format CSV, encodage UTF-8 avec BOM pour Excel |
| S2 | Avoirs du mois | les avoirs comptent dans le mois de leur émission | signe négatif et arrondi à deux décimales |
| S3 | Mois sans facture | un mois vide reste exportable | en-tête seul, pas d'erreur |
| S4 | Brouillons exclus | un brouillon n'est pas une facture | filtre sur le statut `issued` |
| S5 | Double clic | — | idempotence : un export en cours n'en lance pas un second |
| S6 | Devise non prise en charge | le périmètre est l'euro | liste des devises refusées dans le rapport |

## Hypothèses

- H1 — le grand livre est tenu en HT et la TVA est suivie séparément.
- H2 — le mois d'une facture est sa date d'émission, pas sa date d'encaissement.
- H3 — une facture en brouillon n'a pas encore de numéro définitif et ne doit pas sortir.

## Questions ouvertes

Aucune. Q1 — « un avoir rattaché à une facture de février compte-t-il en février ou en mars ? » — a été tranchée par le PO le 2026-05-20 : il compte dans le mois de son émission, comme la facture.

## Hors périmètre

- Les devises autres que l'euro (CHF, GBP).
- L'export PDF et l'envoi automatique au DAF.
- Les factures annulées, qui ne figurent ni dans le fichier ni dans le rapport.

## Readiness

| Critère | Oui / Non |
|---|---|
| Rôle, capacité et bénéfice en une phrase | Oui |
| Fermée : un but atteint, pas une activité | Oui |
| Testable : l'observation qui prouve la fin est nommée | Oui |
| Petite : traverse le flux en quelques jours | Oui |
| Cas d'erreur et limites écrits | Oui |
| Hors périmètre écrit | Oui |
| Le PO a validé dans ce fichier | Oui |

**Verdict** : `PRÊTE`

## Traçabilité attendue au dev

Chaque scénario `S1…S6` doit être localisé par un test qui porte son identifiant. `/verify-us docs/us/01-export-factures-csv.md HEAD~1..HEAD` rend alors un tableau `scénario → liaison → preuve` et un verdict `CONFORME` / `NON CONFORME` / `NON PROUVÉ`. La section `## Implémentation` est écrite par `/sync-docs`, jamais par le PO.
