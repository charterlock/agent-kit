# Carte d'impact — clôture mensuelle

*Exemple fictif. Produit par `/impact-map` à partir du cap « nos cabinets passent trop de temps à clôturer ».*

## Objectif du jalon

Ramener de 6,2 à 3 jours ouvrés la clôture mensuelle des cabinets de 5 à 20 collaborateurs, pour libérer 3 jours de mission facturables par cabinet et par mois, à 900 € le jour.

## Mesures

| Point | Valeur |
|---|---|
| Échelle — ce qu'on mesure | jours ouvrés entre le 1er du mois et la signature de la clôture |
| Mètre — comment on le mesure | horodatage de la validation finale dans l'outil, moyenne glissante sur 3 mois |
| Référence — la situation aujourd'hui | 6,2 jours (moyenne janvier-mars 2026, 14 cabinets pilotes) |
| Contrainte — le minimum acceptable | 4,0 jours |
| Cible — la valeur visée | 3,0 jours |

## Acteurs

| Acteur | Type | Pourquoi il pèse sur l'objectif |
|---|---|---|
| Expert-comptable responsable de mission | primaire | signe la clôture ; c'est son temps qui borne le délai |
| Assistant de saisie | primaire | produit les écritures que la clôture attend |
| Éditeur du logiciel bancaire | hors scène | peut changer le format des relevés sans préavis |
| DAF du client final | secondaire | reçoit les états et peut refuser une clôture incomplète |

## Impacts

| Acteur | Impact — changement observable | Sens | Priorité proposée |
|---|---|---|---|
| Expert-comptable | valide la clôture sur un écran au lieu de recomposer quatre exports dans un tableur | aidant | 1 |
| Assistant de saisie | voit les écritures non rapprochées **avant** l'export, au lieu de les découvrir après | aidant | 2 |
| Éditeur bancaire | publie un format de relevé incompatible au 1er juillet 2026 | bloquant | 1 |
| DAF du client final | reçoit les états trois jours plus tôt | aidant | 3 |

## Livrables (options)

| Livrable | Impact soutenu | Justification |
|---|---|---|
| Export CSV mensuel unique, total rapproché au grand livre | expert-comptable, assistant | hypothèse validée : 12 entretiens, 11 cabinets citent la recomposition manuelle |
| Tableau des écritures non rapprochées avant export | assistant | budget d'apprentissage : 3 semaines pour savoir si l'assistant s'en sert |
| Clause de délai de clôture dans la lettre de mission | expert-comptable | option non logicielle, coût nul, à tester sur 5 cabinets |
| Connecteur dédié à l'éditeur bancaire | éditeur (bloquant) | hors budget : dépend d'un tiers, à surveiller sans le construire |

## Budget d'apprentissage et critère d'arrêt

- **Budget d'apprentissage** : 6 semaines, 1 développeur et 1 expert-comptable à 20 %.
- **Critère d'arrêt** : au 15 septembre 2026, si la clôture moyenne des 14 cabinets pilotes reste au-dessus de 4,0 jours, on arrête l'export et on réoriente vers le rapprochement automatique — sans rallonge.

## À ratifier par le PO

- L'objectif de 3,0 jours et la contrainte de 4,0 jours.
- La priorité à l'export CSV plutôt qu'au tableau des écritures.
- L'acceptation du risque éditeur, avec surveillance trimestrielle et sans connecteur.
- Le périmètre : cabinets de 5 à 20 collaborateurs, France, euros uniquement.

## Hors carte

- Les cabinets de moins de 5 collaborateurs.
- La refonte de l'interface de saisie.
- Le NPS et la rétention, qui mesurent un autre objectif.
- Les autres éditeurs bancaires, non identifiés à ce jour.

## Prochaine étape

- Hypothèse non validée — « l'export unique suffit à supprimer la recomposition » → `testing-assumptions` pour le plus petit test.
- Hypothèse validée → `/refine-us` sur le premier livrable.
