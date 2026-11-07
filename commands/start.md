---
description: Ouvre un cycle de travail à partir d'une idée, d'une feature ou d'un code existant — pose trois questions, choisit un parcours du kit et rend un plan d'une page. Ne code rien, ne décide rien.
---

Entrée : $ARGUMENTS

Si l'entrée est vide, demande exactement ces trois choses, puis arrête-toi :

1. **Où en êtes-vous ?** une idée, une feature, un code existant à reprendre, ou un bug, une dette ou un ajustement ?
2. **Quel résultat voulez-vous obtenir dans le prochain cycle ?**
3. **Quelle matière avez-vous déjà ?** des récits d'entretiens, une spec, un dépôt, ou rien ?

Ne choisis aucun parcours avant les réponses. Sans la situation, tu ne peux pas distinguer une idée d'une feature ; sans le résultat, tu ne peux pas dire si le parcours est adapté ; sans la matière, tu ne peux pas savoir quelle première étape est possible.

Lis `docs/agent-kit/routing.md` avant de répondre (les parcours détaillés sont dans `docs/agent-kit/README.md`, à ouvrir seulement si le parcours reste ambigu). Tu ne remplaces ni `/route` ni les commandes : tu choisis le **point d'entrée**, puis tu passes la main.

## Les quatre parcours

| Situation | Parcours | Première étape |
|---|---|---|
| Une idée, un problème, un nouveau produit | Découverte puis livraison | `/discover` |
| Une feature dans un produit existant | Readiness puis livraison | `/refine-us` |
| Un code existant à reprendre | Inventaire puis parcours 2 | `/survey` |
| Un bug, une dette ou un ajustement **sans décision métier nouvelle** | Test d'abord, sans amont produit | `tdd-pair` (agent primary, `Tab`), entrée B ou D |

Si l'objectif business est déjà clair mais que la chaîne objectif → acteurs → impacts → livrables manque, ajoute `/impact-map` entre la découverte et `/backlog`.

**Parcours 4.** Un bug est un écart à un comportement **déjà décidé** : le test rouge est le cas qui le reproduit (entrée B), ou un finding déjà posé (entrée D). Il n'y a pas de US, donc pas de `/verify-us` : `tdd-pair` écrit la raison de son absence. `design-gate` et la revue restent dus. Sur du code sans test, `tdd-pair` passe en mode legacy. Quand l'utilisateur donne le comportement attendu comme déjà décidé ou documenté et décrit un écart du code avec lui, c'est un bug : choisis le parcours 4 sans condition, même si la correction change les montants calculés — corriger un calcul n'est pas changer la règle. Écris dans « Ce qui manque » la source écrite de la règle si tu ne la trouves pas, sans en faire un préalable. La question qui tranche ne se pose que si l'entrée ne dit rien du comportement attendu, ou si elle **propose une règle différente** de celle qui existe (un autre seuil, un autre taux, un autre droit) : alors c'est le parcours 2. Si la correction change ce que le produit promet — une règle, un droit, un montant — ce n'est plus un bug : parcours 2, et le PO décide.

## Étapes

1. **Classer la situation** en idée, feature, code existant, ou bug/dette/ajustement. Si deux lectures restent possibles, poser **une** question et s'arrêter. Pour un bug, la question qui tranche est : la correction change-t-elle ce que le produit promet ?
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

La commande ou l'agent exact à lancer, avec les arguments à fournir. Une seule étape : pas de plan de dix commandes. Pour le parcours 4, ce qui manque est presque toujours un cas reproductible : étapes et valeurs concrètes.

### Ce qui manque

Les informations ou la matière qui empêchent d'aller plus loin, une par ligne. `Aucune` si le parcours peut démarrer.

### Ce que je ne fais pas

Deux ou trois refus explicites : je ne code rien, je ne décide pas du backlog, je ne remplace pas la validation du PO.

## Règles

- **Un projet jamais préparé n'est pas prêt pour `tdd-pair`.** Si `docs/us/00-index.md` n'a pas de bloc `## Exécution` rempli, ou si le parcours croise une frontière sans `docs/architecture/boundaries.md`, le dire dans « Ce qui manque » et placer `/setup` avant `tdd-pair`. Ne pas l'exiger pour la découverte.
- **Un seul parcours.** Une réponse qui propose les trois n'a rien choisi.
- **Une seule première étape.** Le plan complet se construit dans les commandes, pas ici.
- **Aucune matière inventée.** Un récit client absent s'écrit `à recueillir`, jamais reconstitué.
- **Aucune décision produit.** Le cap, la cible et le verdict de readiness appartiennent au PO.
- **Aucun code, aucun test, aucune modification de fichier.**
- **Deux skills au maximum** : un pour la décision, un pour la méthode. Le routage est dans `docs/agent-kit/routing.md` ; la carte complète `docs/agent-kit/skills-map.md` ne sert qu'à arbitrer une collision.
