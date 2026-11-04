# Patterns 4-5 — Raffiner et automatiser (ch. 8-9)

## Raffiner la spécification

La discussion ouverte produit des exemples plus détaillés que nécessaire. Les business users pensent en termes d'UI (clics, champs) ; ces descriptions verbeuses contraignent le système en détaillant *comment* faire plutôt que *quoi* faire (p. 20). Les exemples doivent être **concis** pour être utiles.

Une bonne spec (p. 116) ressemble au tableau « free delivery » : un titre, une phrase d'objectif, un tableau *type de client × contenu du panier → livraison*. Une mauvaise spec (p. 117) décrit le parcours de clics au lieu du comportement.

Les règles (p. 119-135) :

- **Les exemples précis et testables** ; **les scripts ne sont pas des specs** (p. 119).
- **Pas de descriptions en flux** (« puis cliquez, puis… ») — décrire le comportement, pas le chemin (p. 120).
- **La spec parle de fonctionnalité business, pas de design logiciel** (p. 121). Éviter les specs étroitement couplées au code (p. 121) ; sur du legacy, décrire le comportement attendu, pas l'implémentation (p. 122).
- **Self-explanatory** : une spec doit s'expliquer seule. Commencer par des exemples de base puis étendre ; utiliser le langage **Given-When-Then** ; ne pas déclarer toutes les dépendances ; ne pas se reposer toujours sur des défauts ; donner un titre descriptif et une phrase d'objectif (p. 124-125).
- **Ne pas sur-spécifier** les exemples (p. 126) ; décrire les règles à nombreuses combinaisons de paramètres par le concept, pas par l'énumération (p. 128).
- **Appliquer les défauts dans la couche d'automatisation**, pas dans la spec (p. 131).
- **La spec en langage de domaine** (p. 132) : le vocabulaire du métier, pas le jargon technique.

## Automatiser sans changer la spécification

La validation sera répétée des dizaines de fois ; la faire à la main introduit des délais et un feedback lent. L'automatisation est la solution, mais elle diffère de l'automatisation classique (p. 21) : **automatiser en gardant l'information littéralement identique**, sans traduction. Pas de « deuxième version de la vérité » (Word + tests) qui se désynchronise.

- **L'automatisation est-elle requise ?** Commencer par un projet simple pour apprendre les outils ; gagner la confiance avec des tests UI ; automatiser **le long des frontières du système** et **sous la peau** de l'application (p. 137-139). Ne vérifier que la fonctionnalité UI avec des specs UI (p. 139) ; éviter les données pré-remplies (p. 139).
- **Commencer** : planifier l'automatisation d'emblée (p. 140) ; ne pas la **postposer ni la déléguer** (p. 141) ; ne pas automatiser des scripts de test manuels existants (p. 142).
- **Gérer la couche d'automatisation** : ne pas la traiter comme du code de second ordre (p. 145) ; décrire les processus de validation dans la couche d'automatisation (p. 146) ; **ne pas répliquer la logique métier** dans la couche de test (p. 147) ; sur les intégrations complexes, isoler (p. 148) ; **ne pas vérifier la logique métier à travers l'UI** (p. 149).
- **Automatiser l'UI** à un plus haut niveau d'abstraction (p. 152-153) ; quand l'UI contient de la logique complexe, la traiter à part (p. 154) ; éviter les tests UI enregistrés (p. 155) ; monter le contexte en base (p. 157).
- **Gestion des données de test** (p. 157-160) : pour la logique non data-driven, utiliser des données de référence pré-remplies ; pour les systèmes data-driven, tirer des prototypes de la base.

Le résultat : la **spécification exécutable** — compréhensible par tous, cible du dev, critère de validation, et document de clarification. Une seule place à changer (p. 21).
