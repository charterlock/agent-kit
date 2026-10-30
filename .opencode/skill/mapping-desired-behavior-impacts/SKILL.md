---
name: mapping-desired-behavior-impacts
description: Écrire les impacts d'une carte d'impact : changements observables du comportement d'un acteur, aidants ou bloquants, classés et bornés. Use when un objectif produit se décline en fonctionnalités sans que personne ne dise quel comportement doit changer.
---

# Carte d'impact — le niveau des comportements (Adzic)

**Texte de référence** : `UPSTREAM.md` (Hamster, licence MIT). Ce fichier en est l'**adaptation opérationnelle française** : refus explicites, format de réponse et signaux d'alerte ajoutés au standard du kit. En cas de divergence, l'original fait foi.

**Périmètre** : ce skill possède le **niveau « comment »** d'une carte d'impact : quels acteurs, quel changement de comportement, classé et borné. Il ne possède ni la définition de l'objectif, ni le choix des acteurs ni la production des livrables ni les expériences de validation : ces trois derniers appartiennent à des skills **amont de Hamster**, non repris dans le kit (`identifying-actors-and-stakeholders`, `generating-deliverables-from-impacts`, `validating-assumptions-with-experiments`).

## 1. Règles dures

1. **Un impact est un changement de comportement observable**, pas une fonctionnalité, pas un écran, pas un clic.
2. **Il se lit comme un changement par rapport à aujourd'hui** : plus vite, plus souvent, sans une étape, ou « commence à » / « arrête de ».
3. **Il commence par un verbe conjugué** à la troisième personne. Un nom en tête est presque toujours une fonctionnalité déguisée.
4. **Les impacts bloquants sont obligatoires.** Demander comment chaque acteur peut ralentir ou empêcher l'objectif. Les comportements à réduire donnent souvent des livrables moins chers.
5. **On classe avant de proposer des livrables.** Si une fonctionnalité est dans la salle pendant le classement, c'est elle qui décide.
6. **Chaque impact retenu reçoit une fourchette** : le minimum qui aurait de la valeur, et le niveau au-delà duquel l'effort n'est plus justifié.
7. **Un impact non observable ne compte pas.** Si l'équipe ne peut pas dire si le comportement a changé, la branche ne sera jamais validée.

## 2. Déroulé

| Étape | Action | Ce qui prouve que c'est fait |
|---|---|---|
| 1 | Traiter **un** acteur à la fois, en partant de celui qui pèse le plus sur l'objectif | L'acteur et l'objectif sont écrits côte à côte |
| 2 | Poser les trois questions : comment son comportement devrait changer, comment il peut aider, comment il peut bloquer | Chaque réponse est une phrase qui commence par un verbe |
| 3 | Réécrire les fonctionnalités en comportements | Plus aucun nom de produit dans la liste |
| 4 | Formuler le changement par rapport à aujourd'hui | Un tiers pourrait observer si le changement a eu lieu |
| 5 | Ajouter les impacts bloquants | La branche « à réduire » existe et n'est pas vide |
| 6 | Classer les impacts par contribution à l'objectif, livrables exclus | Un classement ordonné, pas une liste de priorités hautes |
| 7 | Donner une fourchette aux impacts retenus | Le minimum utile et le « trop » sont écrits |

## 3. Signaux d'alerte

- « Utiliser le nouveau tableau de bord » : c'est une interaction avec un livrable, pas un impact.
- « Les clients achètent des billets » : c'est le présent, il n'y a rien à mesurer.
- La liste contient vingt impacts : les trois qui comptent sont noyés.
- Aucun impact bloquant : les comportements qui sabotent l'objectif restent invisibles.
- Le classement a lieu après que les livrables ont été proposés : la décision est déjà prise.

## 4. Refus explicites

| Demande | Réponse |
|---|---|
| « Mets la fonctionnalité dans la carte, on verra le comportement après » | Refus : le niveau des impacts ne contient aucune fonctionnalité. Elle sera un livrable, plus tard. |
| « Un seul impact suffit, on sait ce qu'on veut » | Refus : un impact unique empêche de comparer et de choisir. Le classement est le but de l'exercice. |
| « Donne un chiffre exact, pas une fourchette » | Refus quand la donnée n'existe pas : une fourchette assumée vaut mieux qu'un chiffre inventé, et elle dit quand s'arrêter. |
| « On mesurera après la mise en production » | Refus : si aucun signal observable n'est nommé avant, il n'y aura rien à mesurer après. |
| « Ignore les comportements négatifs, on veut du positif » | Refus : les comportements à réduire produisent souvent les livrables les plus rentables. |

## 5. Format de réponse

```text
Objectif : <ce qui doit bouger, et pour qui>
Acteur   : <rôle précis>

Impacts aidants    : <changement observable, verbe en tête>
Impacts bloquants  : <comportement à réduire ou empêcher>
Classement         : <ordre, avec la raison en une ligne>
Fourchette         : <minimum utile → au-delà duquel on arrête>
Signal observé     : <ce qu'on regardera, et où>
Livrables          : <volontairement vide à ce stade>
```

## 6. Provenance

Source : Hamster Skills, `skills/mapping-desired-behavior-impacts`, MIT — <https://github.com/gethamster/skills>. Méthode parente : *Impact Mapping* (Gojko Adzic). L'original cite des pages web et un extrait du livre en PDF, **pas une édition paginée** : aucune page de livre n'est citée ici.
