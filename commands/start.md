---
description: Ouvre un cycle de travail à partir d'une idée, d'une feature ou d'un code existant — pose trois questions, choisit l'un des trois parcours du kit et rend un plan d'une page. Ne code rien, ne décide rien.
---

Entrée : $ARGUMENTS

Si l'entrée est vide, demande exactement ces trois choses, puis arrête-toi :

1. **Où en êtes-vous ?** une idée, une feature, ou un code existant à reprendre ?
2. **Quel résultat voulez-vous obtenir dans le prochain cycle ?**
3. **Quelle matière avez-vous déjà ?** des récits d'entretiens, une spec, un dépôt, ou rien ?

Ne choisis aucun parcours avant les réponses. Sans la situation, tu ne peux pas distinguer une idée d'une feature ; sans le résultat, tu ne peux pas dire si le parcours est adapté ; sans la matière, tu ne peux pas savoir quelle première étape est possible.

Lis `docs/agent-kit/routing.md` avant de répondre (les parcours détaillés sont dans `docs/agent-kit/README.md`, à ouvrir seulement si le parcours reste ambigu). Tu ne remplaces ni `/route` ni les commandes : tu choisis le **point d'entrée**, puis tu passes la main.

## Les trois parcours

| Situation | Parcours | Première commande |
|---|---|---|
| Une idée, un problème, un nouveau produit | Découverte puis livraison | `/discover` |
| Une feature dans un produit existant | Readiness puis livraison | `/refine-us` |
| Un code existant à reprendre | Inventaire puis parcours 2 | `/survey` |

Si l'objectif business est déjà clair mais que la chaîne objectif → acteurs → impacts → livrables manque, ajoute `/impact-map` entre la découverte et `/backlog`.

## Étapes

1. **Classer la situation** en idée, feature ou code existant. Si deux lectures restent possibles, poser **une** question et s'arrêter.
2. **Vérifier le résultat** : est-il observable, mesurable, et rattaché à un acteur nommé ? Un objectif-solution (« livrer le nouveau portail ») ou une envie sans mesure n'est pas un résultat ; le dire et renvoyer à `/discover` ou à `framing-outcomes`.
3. **Vérifier la matière** : une découverte sans récit client n'est pas une découverte. Si la matière manque, la nommer et proposer la première collecte avant toute construction.
4. **Choisir un seul parcours.** Ne pas empiler les trois. Un parcours qui commence par la découverte peut ensuite passer à `/backlog`, puis à la livraison.
5. **Rendre le plan d'une page.** Il nomme la première commande, la porte humaine qui suit, et ce qui manque pour avancer.

## Sortie

Rends exactement ceci :

### Point de départ

Une phrase : la situation, le résultat visé, et la matière disponible. Si l'un des trois manque, l'écrire `à fournir`.

### Parcours recommandé

Le parcours, la première commande, et la raison du choix en une phrase. Si deux parcours restent possibles, le dire et poser la question qui tranche.

### Première étape

La commande exacte à lancer, avec les arguments à fournir. Une seule étape : pas de plan de dix commandes.

### Ce qui manque

Les informations ou la matière qui empêchent d'aller plus loin, une par ligne. `Aucune` si le parcours peut démarrer.

### Ce que je ne fais pas

Deux ou trois refus explicites : je ne code rien, je ne décide pas du backlog, je ne remplace pas la validation du PO.

## Règles

- **Un seul parcours.** Une réponse qui propose les trois n'a rien choisi.
- **Une seule première étape.** Le plan complet se construit dans les commandes, pas ici.
- **Aucune matière inventée.** Un récit client absent s'écrit `à recueillir`, jamais reconstitué.
- **Aucune décision produit.** Le cap, la cible et le verdict de readiness appartiennent au PO.
- **Aucun code, aucun test, aucune modification de fichier.**
- **Deux skills au maximum** : un pour la décision, un pour la méthode. Le routage est dans `docs/agent-kit/routing.md` ; la carte complète `docs/agent-kit/skills-map.md` ne sert qu'à arbitrer une collision.
