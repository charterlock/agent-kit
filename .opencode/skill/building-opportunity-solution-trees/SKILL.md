---
name: building-opportunity-solution-trees
description: Construire et tenir un arbre d'opportunités qui relie un résultat mesurable aux besoins clients, aux solutions candidates et aux hypothèses à tester. Use when il faut choisir quoi construire et justifier le choix, ou quand un backlog de fonctionnalités ne se rattache à aucun résultat.
---

# Arbre d'opportunités et de solutions — Teresa Torres

**Texte de référence** : `UPSTREAM.md` (Hamster, licence MIT). Ce fichier en est l'**adaptation opérationnelle française** : refus explicites, format de réponse et signaux d'alerte ajoutés au standard du kit. En cas de divergence, l'original fait foi.

**Périmètre** : ce skill possède la **structure de décision** — résultat, opportunités, solutions, hypothèses — et son entretien hebdomadaire. Il ne possède ni la conduite des entretiens (`conducting-weekly-customer-interviews`), ni la définition du travail visé (`defining-core-functional-jobs`), ni les tests d'hypothèses (`running-assumption-tests`).

## 1. Règles dures

1. **Un seul résultat mesurable en racine.** Deux résultats veulent dire deux arbres. Un arbre multi-racines ne filtre plus rien.
2. **Une opportunité est un besoin, une douleur ou un désir**, formulé dans les mots du client. Elle ne contient aucun nom de produit, d'écran ou de fonctionnalité.
3. **Au moins trois solutions distinctes** par opportunité ciblée, avant d'en évaluer une. Trois variantes de la même idée ne comptent pas.
4. **Chaque solution porte ses hypothèses**, et l'équipe désigne celle dont la fausse valeur invaliderait tout le reste — l'hypothèse de foi.
5. **L'arbre est vivant** : mis à jour à chaque entretien, élagué quand une hypothèse tombe. Un arbre inchangé deux semaines est un arbre mort.
6. **Hiérarchie courte** : résultat → opportunités parents → opportunités enfants. Plus profond, la découpe est trop fine.

## 2. Structure

```text
Résultat mesurable                    ← un seul, avec une direction et une base
├── Opportunité parente               ← besoin large, mots du client
│   ├── Opportunité enfant            ← besoin précis, observable
│   │   ├── Solution A
│   │   ├── Solution B
│   │   └── Solution C
│   └── Opportunité enfant
└── Opportunité parente
```

Une branche se lit de haut en bas : *ce résultat exige que ce besoin soit mieux servi ; pour le servir, voici trois façons différentes.*

## 3. Déroulé

| Étape | Action | Le piège à éviter |
|---|---|---|
| 1 | Écrire le résultat : métrique, base, direction | « Améliorer l'expérience » n'est pas un résultat |
| 2 | Rassembler 15 à 25 opportunités brutes issues d'entretiens | Filtrer trop tôt : on perd les besoins non anticipés |
| 3 | Regrouper en 3 à 5 parents, puis placer les enfants | Lister 30 enfants à plat : plus personne ne choisit |
| 4 | Choisir **une** zone d'opportunité à explorer | Tout traiter à la fois : aucun apprentissage profond |
| 5 | Générer au moins trois solutions par opportunité ciblée | Prendre la première idée, qui est aussi celle du concurrent |
| 6 | Lister les hypothèses par solution : désirabilité, viabilité, faisabilité, utilisabilité | « Les gens vont aimer » n'est pas une hypothèse testable |
| 7 | Vérifier l'intégrité : chaque solution remonte à une opportunité, chaque opportunité au résultat | Les nœuds orphelins, signe d'idées préexistantes |
| 8 | Présenter l'arbre aux parties prenantes comme une compréhension provisoire | Le présenter comme un plan à approuver |
| 9 | Tenir une revue hebdomadaire courte | Le laisser devenir un livrable de séminaire |

## 4. Signaux d'alerte

- Une opportunité contient un nom de fonctionnalité : c'est une solution déguisée.
- Une branche n'a qu'une solution : l'équipe n'a pas assez compris le besoin.
- L'arbre est beau mais n'a pas bougé depuis deux semaines.
- Le résultat n'a pas de métrique, seulement une intention.
- Les opportunités sont formulées en jargon interne, pas avec les mots des clients.

## 5. Refus explicites

| Demande | Réponse |
|---|---|
| « Mets deux ou trois résultats en haut, ça couvre plus » | Refus : deux racines rendent toute opportunité justifiable. Un résultat par arbre. |
| « Cette opportunité, c'est “avoir un tableau de bord” » | Refus : c'est une solution. L'opportunité est le besoin que le tableau de bord servirait. |
| « On n'a qu'une solution, on la teste directement » | Refus : sans alternatives, on ne saura pas si le problème est résolu ou seulement contourné. |
| « Remplis l'arbre une fois, on le montrera en revue » | Refus : un arbre figé crée une fausse confiance. Il se met à jour à chaque entretien. |
| « Prouve que cet arbre est le bon » | Refus : un arbre est une hypothèse de compréhension, pas une preuve. Il se juge à ce qu'il fait changer. |

## 6. Format de réponse

```text
Résultat     : <métrique, base, direction>
Racine       : <opportunité parente retenue>
Enfants      : <2 à 4 opportunités précises, mots du client>
Solutions    : <3 par enfant ciblé, réellement différentes>
Hypothèse de foi : <celle qui, si fausse, invalide la branche>
Prochain test    : <ce qui la testerait, et à quoi on le saura>
Incertitude      : <ce que l'arbre ne dit pas encore>
```

## 7. Provenance

Source : Hamster Skills, `skills/building-opportunity-solution-trees`, MIT — <https://github.com/gethamster/skills>. Méthode parente : *Continuous Discovery Habits* (Teresa Torres). L'original cite des pages web, **pas une édition paginée** : aucune page de livre n'est citée ici.
