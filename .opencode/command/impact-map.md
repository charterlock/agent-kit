---
description: Transforme un objectif business ou une liste de fonctionnalités en carte d'impact — objectif mesurable, acteurs, impacts aidants et bloquants, livrables en options, budget d'apprentissage et critère d'arrêt. Ne décide rien, ne code rien.
---

Objectif ou périmètre : $ARGUMENTS

Si l'entrée ci-dessus est vide, demande l'objectif business — ou la liste de fonctionnalités à l'origine de la demande — puis arrête-toi. Sans objectif, il n'y a pas de carte.

Charge le skill `impact-mapping` avant de répondre. Si l'entrée est une liste de fonctionnalités, remonte au comportement qu'elles changeraient, puis à l'argent (p. 80-81). Si l'entrée est un objectif-solution (« livrer le nouveau portail »), reformule-le en problème à résoudre (p. 19).

Tu produis une **carte d'hypothèses**, pas une décision : chaque trait entre deux niveaux est à ratifier par le PO.

Rends exactement ceci :

## Objectif du jalon

Une phrase : le problème à résoudre, pour qui, avec le lien à l'argent (économiser, gagner, protéger). Si l'objectif reste vague, dis-le et liste ce qui manque — n'invente pas de chiffre.

## Mesures

| Point | Valeur |
|---|---|
| Échelle — ce qu'on mesure | |
| Mètre — comment on le mesure | |
| Référence — la situation aujourd'hui | |
| Contrainte — le minimum acceptable | |
| Cible — la valeur visée | |

Une valeur inconnue s'écrit `à fournir`, jamais un chiffre inventé.

## Acteurs

| Acteur | Type (primaire / secondaire / hors scène) | Pourquoi il pèse sur l'objectif |
|---|---|---|

Rôles précis uniquement : jamais « les utilisateurs » ni « les gens » (p. 22-23).

## Impacts

| Acteur | Impact — changement observable | Sens (aidant / bloquant) | Priorité proposée |
|---|---|---|---|

Chaque impact se lit comme un écart avec aujourd'hui (« vendre cinq fois plus vite », pas « vendre »). Au moins une branche bloquante : qui peut empêcher la livraison ? (p. 25, 92)

## Livrables (options)

| Livrable | Impact soutenu | Justification : hypothèse validée, ou budget d'apprentissage |
|---|---|---|

Livrables de haut niveau, jamais une story. Au moins une option non logicielle est examinée (processus manuel, script, contrat, publicité) ; si aucune ne tient, dis pourquoi (p. 28, 97-98).

## Budget d'apprentissage et critère d'arrêt

- **Budget d'apprentissage** : durée ou coût maximal accepté pour apprendre (p. 97).
- **Critère d'arrêt** : quel résultat, à quelle date, et que fait-on si la cible minimale est ratée (p. 107).

## À ratifier par le PO

Les décisions que cette carte ne prend pas : l'objectif, les cibles, les contraintes, le choix des impacts à soutenir d'abord. Une ligne par point.

## Hors carte

Ce que la carte ne couvre pas : impacts écartés, acteurs non retenus, effets de long terme ou sur des tiers à surveiller (p. 105-106).

## Prochaine étape

- Hypothèse n° 1 non validée → `testing-assumptions` pour concevoir le plus petit test.
- Hypothèse validée → `/refine-us` sur le premier livrable.
- Plusieurs objectifs → séparer en jalons avant d'aller plus loin (p. 86).

## Règles

- **Un objectif par jalon.** Plusieurs objectifs : proposer la séparation en jalons, avec un critère de mesure pour chacun (p. 86-87).
- **Un impact est un comportement, pas une fonctionnalité.** Un écran, un clic ou un nom de produit à ce niveau est une erreur de niveau (p. 25).
- **Les livrables sont des options**, jamais un périmètre promis ; ne pas viser la carte entière, seulement le chemin le plus court vers l'objectif (p. 29).
- **Ne pas compléter le niveau 3 d'avance.** Une dizaine de livrables suffit à décider ; le reste vient à la livraison (p. 28).
- **Aucune estimation de coût, de durée ou de vélocité** : la question se déplace vers la valeur et l'investissement (p. 74-76).
- **Ne pas prioriser des livrables** : on priorise des impacts ou des acteurs (p. 95).
- **Un projet en maintenance est hors périmètre** : refuser et le dire (p. 38).
- **Ne rien inventer.** Un chiffre, un acteur ou un impact non fourni reste une hypothèse ou un `à fournir`.
- Ne rien coder, ne modifier aucun fichier : la sortie repart vers le PO, puis vers `/refine-us` ou `testing-assumptions`.

---

**Provenance** : structure Why/Who/How/What (p. 16-29), cinq points de mesure de Gilb (p. 83-84), budget d'apprentissage (p. 97), critère d'arrêt et révision (p. 105-107), refus de l'objectif-solution (p. 19), de la maintenance (p. 38), de la priorisation des livrables (p. 95) et de l'estimation (p. 74-76) — `docs/agent-kit/impact-mapping/`. Le format de sortie est une convention du kit, pas du livre.
