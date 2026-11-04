# Patterns 6-7 — Valider fréquemment et faire évoluer la documentation (ch. 10-11)

## Valider fréquemment

Une spec exécutable validée fréquemment devient aussi fiable que le code (p. 23). Sans validation fréquente, la spec diverge du système et la confiance s'effondre.

**Réduire l'instabilité** (p. 164-165) :

- Trouver la chose la plus agaçante, la corriger, répéter.
- Identifier les tests instables via l'historique de CI.
- Créer des **doubles de test plus simples** pour les systèmes externes ; isoler sélectivement les systèmes externes.
- Essayer la **validation multi-étapes** ; exécuter les tests en transactions ; des vérifications rapides pour les données de référence.
- Rendre le traitement asynchrone optionnel ; **ne pas utiliser les specs exécutables comme validations de bout en bout**.
- Sur un système legacy ou avec un mauvais support de test, procéder par rétrofit progressif (p. 164-165).

**L'environnement** (p. 166-167) : un environnement de validation continue dédié, un déploiement entièrement automatisé, et une gestion des sources de données externes.

**Le timing** (p. 170) : **attendre les événements, pas le temps écoulé** — les `sleep` fixes sont la source de flakiness.

**Obtenir le feedback plus vite** (p. 173-179) :

- Introduire le « **business time** » (simuler le temps métier plutôt que d'attendre).
- Éviter les bases en mémoire pour tester ; **séparer tests rapides et lents** ; garder les packs de nuit stables ; paralléliser.
- Découper les longs packs en modules (p. 174) ; créer un **pack d'itération courante** (p. 177).

**Gérer les tests en échec** (p. 179-181) : un pack de régressions connues, et vérifier automatiquement quels tests sont désactivés. Un test en échec désactivé **sur place** (plutôt que déplacé vers un pack séparé) pourrit la suite sans laisser de trace.

## Faire évoluer la documentation

Les équipes les plus avancées ne s'arrêtent pas à des specs validées : elles veillent à ce qu'elles soient **organisées, faciles à trouver, cohérentes** — et les mettent à jour quand la compréhension du domaine évolue (p. 24).

- **Lisible** (p. 183-185) : éviter les concepts d'automatisation technique dans les tests ; **baser le langage sur des personas** ; collaborer sur la définition du langage ; organiser selon la navigation UI ou les processus métier ; utiliser des tags plutôt que des URLs ; ne pas créer de longues specs (p. 184) ; ne pas utiliser beaucoup de petites specs pour une seule feature (p. 184) ; chercher les **concepts de plus haut niveau** (p. 185).
- **Cohérente** (p. 186-190) : faire **évoluer un langage** (p. 187), documenter les **briques de base** (p. 190).
- **Organisée pour l'accès** (p. 191-195) : organiser le travail courant par stories, puis réorganiser par zones fonctionnelles ; pour l'UI, la traçabilité de bout en bout, etc.
- **Écouter sa living documentation** (p. 196) : les specs qui deviennent lourdes, confuses ou dupliquées sont un signal — un symptôme de modèle de domaine mal découpé, pas un problème de formatage.

La boucle se referme : quand il faut revisiter une règle (étendre la livraison gratuite), on lit la living documentation pour comprendre l'existant, on re-spécifie en collaboration, on illustre par de nouveaux exemples, on raffine, on automatise, on valide, on réorganise — et le cycle recommence (p. 27).
