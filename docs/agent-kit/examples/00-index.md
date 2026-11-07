# Exemples travaillés

Six artefacts remplis, sur le même fil produit : ramener de 6,2 à 3 jours ouvrés la clôture mensuelle d'un cabinet comptable.

| Exemple | Produit par | Ce qu'il montre |
|---|---|---|
| [Carte d'impact](01-impact-map.md) | `/impact-map` | un objectif mesuré, des acteurs nommés, une branche bloquante, une option non logicielle |
| [US prête](02-user-story.md) | `/backlog`, puis `/refine-us` | des scénarios concrets, la séparation métier/technique, un verdict `PRÊTE` |
| [Graphe d'orchestration](03-graph.md) | `/graph` | des portes exécutables, un arrêt observable, une suspension, une boucle bornée |
| [Sous-graphe](04-subgraph.md) | `tdd-pair`, `loop-engineer` | un scénario appelé par un graphe parent, une porte par phase, une suspension |
| [Scénario exécutable](05-executable-scenario.md) | `tdd-pair` | la US canonique, un test nommé, une projection Gherkin, le rapport `/verify-us` |
| [Porte de frontière](06-boundary-gate.md) | `tdd-pair`, `design-gate` | un domaine qui importe l'ORM, la déclaration, quatre preuves qui échouent, le retour au cycle |

**Ce sont des instances, pas des gabarits.** Le gabarit vit dans la commande qui produit l'artefact. Ces fichiers montrent à quoi ressemble une sortie acceptable — pas ce qu'il faut copier, et pas une règle de plus.

**Les noms, montants, dates et validations sont inventés.** La ligne « Le PO a validé » à `Oui` montre la forme d'une US prête ; dans un vrai projet, elle n'est écrite qu'après une validation réelle.

**Si un exemple contredit un skill, c'est le skill qui fait foi.** Un exemple ne prouve rien : il illustre.

## Ce qu'ils ne montrent pas

- **Aucun test réellement exécuté.** Les extraits de code et les sorties de runner montrent la forme de la liaison, pas une exécution produite par le kit.
- **Aucun chiffre réel.** Les mesures de la carte d'impact servent à montrer l'échelle, le mètre et la contrainte, pas à être reprises.
- **Aucune décision prise.** Chaque artefact se termine par ce qui reste à ratifier par le PO.
