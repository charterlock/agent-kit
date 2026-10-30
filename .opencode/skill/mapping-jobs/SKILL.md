---
name: mapping-jobs
description: Décomposer un job fonctionnel en job map et en énoncés d'outcome — huit étapes universelles, vue des besoins et non des actions, distinction avec le parcours client, structure direction + métrique + objet + contexte, 50 à 150 outcomes sans solution. Use when a team lists features instead of needs, when an outcome statement contains a solution or a number without a metric, when a customer journey is mistaken for a job map, or when priorities are set on outcomes that were never written as metrics.
---

# Job map et outcomes désirés — Tony Ulwick

Référence complète : `docs/agent-kit/jtbd/00-index.md` pour la carte, `docs/agent-kit/jtbd/03-job-map-and-outcomes.md` pour le chapitre 4 (III).

**Périmètre** : ce skill possède **la job map et la rédaction des énoncés d'outcome**. Il ne possède ni la formulation du job (`defining-core-functional-jobs`), ni la priorisation par algorithme d'opportunité (non digérée), ni la segmentation (non digérée), ni le cadrage de l'outcome produit (`framing-outcomes`).

**Postulat de lecture** : un besoin, au sens d'Ulwick, est une **métrique** — pas une phrase du client (p. 187). Un énoncé d'outcome mal formé rend les notes d'importance et de satisfaction incomparables (p. 94).

## 1. Règles dures

1. **La job map précède les outcomes.** On capture les métriques étape par étape, pas dans le désordre (p. 92-93).
2. **Huit étapes universelles** : define, locate, prepare, confirm, execute, monitor, modify, conclude (p. 93).
3. **Vue des besoins, pas des actions.** On ne dit pas « regarde l'écran » mais « surveille les signes vitaux » (p. 91).
4. **Une job map n'est pas un parcours client.** Achat, installation, maintenance, élimination sont des jobs de consommation, traités séparément (p. 91-92).
5. **Aucune solution dans la carte.** Elle doit rester vraie quels que soient les produits utilisés (p. 92).
6. **La carte décrit le flux idéal**, dans l'ordre le plus efficace (p. 92).
7. **Structure d'un énoncé d'outcome** : direction + métrique + objet de contrôle + clarificateur de contexte (p. 94).
8. **Cinq qualités** : mesurable, contrôlable, actionnable, sans solution, stable dans le temps (p. 58, 94).
9. **Mutuellement exclusifs.** Un outcome, une métrique ; pas de doublon reformulé (p. 51).
10. **50 à 150 outcomes** par job fonctionnel ; c'est un actif durable, pas un livrable de projet (p. 57, 93, 95).

## 2. La structure de l'énoncé

```text
[direction] + [métrique de performance] + [objet de contrôle] + [clarificateur de contexte]

Minimiser    la probabilité           que la musique sonne déformée    à fort volume
```

| Composant | Vocabulaire | Piège |
|---|---|---|
| Direction | minimiser, maximiser, augmenter, réduire | Un verbe d'action (« améliorer ») n'est pas une direction mesurable |
| Métrique | temps, probabilité, quantité | « rapidement » sans unité |
| Objet de contrôle | ce sur quoi on agit | Un nom de fonctionnalité |
| Contexte | quand, où, dans quelle condition | Absent : l'outcome devient ambigu |

## 3. Les huit étapes

| Étape | Verbes typiques |
|---|---|
| Define | planifier, sélectionner, déterminer |
| Locate | rassembler, accéder, recevoir |
| Prepare | installer, organiser, examiner |
| Confirm | valider, prioriser, décider |
| Execute | exécuter, transacter, administrer |
| Monitor | vérifier, suivre, contrôler |
| Modify | mettre à jour, ajuster, maintenir |
| Conclude | stocker, finir, clore |

## 4. Arbre de décision

```
La carte décrit-elle des écrans, des clics ou des fonctionnalités ?
├─ oui ..................................... vue solution : reformuler en buts (p. 91)
└─ non
   Décrit-elle l'achat, l'installation ou la maintenance ?
   ├─ oui .................................. jobs de consommation : carte séparée (p. 91-92)
   └─ non
      Une étape manque-t-elle parmi les huit ?
      ├─ oui ............................... vérifier avant d'ajouter (p. 93)
      └─ non
         L'énoncé contient-il une solution ?
         ├─ oui ............................ la retirer (p. 58, 94)
         └─ non ............................ vérifier direction, métrique, objet, contexte
```

## 5. Refus explicites

| Demande | Réponse |
|---|---|
| « On utilise le parcours client comme job map » | Refus : c'est une vue de consommation, pas le job fonctionnel (p. 91-92). |
| « Ajoute une étape “ouvrir l'application” » | Refus : c'est une action, une vue solution (p. 91). |
| « L'outcome, c'est +10 % de conversion » | Refus : c'est un résultat business, pas une métrique d'exécution du job (p. 94, 187). |
| « L'outcome, c'est avoir un bouton de recherche » | Refus : contient une solution (p. 58, 94). |
| « On a 8 outcomes, ça suffit » | Refus : un job fonctionnel en compte 50 à 150 (p. 57, 93). |
| « Regroupe les outcomes similaires en un seul » | Refus : ils doivent être mutuellement exclusifs, pas fusionnés (p. 51). |
| « Une fois le produit livré, on jette la liste » | Refus : les outcomes ne changent pas ; c'est un actif durable (p. 95). |
| « Priorise les outcomes avec une note d'équipe » | Refus : la priorisation relève de l'algorithme d'opportunité, non digéré. Ne pas improviser. |

## 6. Format de réponse

```text
Job           : <énoncé validé par defining-core-functional-jobs>
Étapes        : define | locate | prepare | confirm | execute | monitor | modify | conclude
Outcomes      : <par étape, au format direction + métrique + objet + contexte>
Couverture    : <nombre d'outcomes, étapes couvertes, étapes vides>
Hors carte     : <jobs de consommation, métriques financières, à traiter séparément>
Prochaine étape : <priorisation par importance et satisfaction, non digérée>
```

## 7. Signaux d'alerte

- Une étape contient un nom d'écran ou de produit : vue solution (p. 91).
- La carte ressemble à un parcours d'achat : confusion avec les jobs de consommation (p. 91-92).
- Les outcomes contiennent « facile », « rapide », « intuitif » : pas de métrique (p. 94).
- Moins de 20 outcomes : la carte n'a pas été parcourue étape par étape (p. 57, 93).
- Deux outcomes disent la même chose : ils ne sont pas mutuellement exclusifs (p. 51).
- L'outcome change quand le produit change : il contient une solution (p. 95).
