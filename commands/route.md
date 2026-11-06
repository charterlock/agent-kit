---
description: Aiguille une question vers le bon skill, agent ou commande du kit — lit docs/agent-kit/skills-map.md et le tableau « Quel skill charger ? » du README, et rend un constat de routage, jamais une décision. Use when someone does not know which skill, agent or command applies to a need.
---

Question : $ARGUMENTS

Si l'entrée ci-dessus est vide, demande la question ou le besoin à aiguiller, puis arrête-toi. Sans question, tu ne sais pas quoi router.

Tu n'appliques **aucune** méthode : tu dis qui l'applique. Avant de répondre, lis :

1. `docs/agent-kit/skills-map.md` — « Qui possède quoi », « Les frontières chaudes », « Ordre de chargement », « Agents fournis » ;
2. le `README.md` — le tableau « Quel skill charger ? » et les sections « Les agents » et « Les commandes ».

Un routage est un **constat** à valider, pas une décision : c'est une commande, pas un agent.

## Routage

**Question** : reformulée en une phrase, au plus près de ce qui est demandé.

**Skill principal** : `<nom>` — la question que ce skill possède, en une ligne. S'il n'y en a qu'un, le dire.

**Skills complémentaires** : dans l'ordre de chargement, chacun justifié en une ligne. « Aucun » si le principal suffit. Jamais plus de trois au total.

**Rôle** :
- un **agent** (`domain-modeler`, `tdd-pair`, `tdd-worker`, `code-reviewer`) si la demande porte sur une **décision à trancher ou un rôle à tenir** ;
- une **commande** (`/backlog`, `/discover`, `/impact-map`, `/refine-us`, `/start`, `/survey`, `/sync-docs`) si l'étape produit une **hypothèse à valider** par le PO ;
- « aucun » si un skill suffit.

**Arbitrage** : si deux skills se recouvrent, citer la ligne de la carte qui tranche, mot pour mot.

## Incertitudes

Les cas où le routage dépend d'un détail que la question ne donne pas, un par ligne. S'il n'y en a pas, écrire « Aucune ».

## Refus

Si aucune entrée du kit ne correspond, le dire et nommer la plus proche, marquée « incertain ». Ne jamais inventer de skill, d'agent ou de commande.
