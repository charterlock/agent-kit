---
name: build-trap
description: Build trap et stratégie produit — est-ce qu'on livre de la valeur, ou juste des features ? Output contre outcome, les quatre modes d'organisation (sales-led, visionary-led, technology-led, product-led), cadre stratégique en quatre niveaux (vision → intention stratégique → initiative produit → option), product kata. Use when a feature request arrives without an outcome, when a roadmap is a list of features, when leadership measures progress by features shipped, or when deciding whether and why to build something. Pour formuler la métrique, framing-outcomes ; pour relier but→acteurs→livrables, impact-mapping ; pour le cycle TDD, tdd-by-example.
---

# Build trap — Melissa Perri

Référence complète : `docs/agent-kit/escaping-the-build-trap/` (`01-build-trap.md` pour le diagnostic, `02-product-manager.md` pour le rôle, `03-strategy.md` pour le cadre, `04-product-process.md` pour le kata et les métriques, `05-product-led-org.md` pour l'organisation). Page imprimée = page du PDF − 17.

**Périmètre** : ce skill possède la question « **livrons-nous de la valeur, ou des features ?** » et le cadre pour y répondre — diagnostic du build trap, stratégie en quatre niveaux, product kata. Il ne possède ni la formulation de la métrique (`framing-outcomes`), ni la carte but→acteurs→impacts→livrables (`impact-mapping`), ni les tactiques de découverte (`mapping-opportunities`, `testing-assumptions`), ni le cycle de construction (`tdd-by-example`).

**Postulat de lecture** : un feature request sans outcome est une hypothèse non exprimée. Le build trap naît quand la valeur est mesurée par le nombre de features livrées plutôt que par l'outcome produit (p. 1, 12). Le remède n'est pas une meilleure liste, c'est un cadre stratégique qui relie chaque feature à un outcome business.

## 1. Les règles dures

1. **L'output n'est pas l'outcome.** L'output est ce qu'on produit (features, releases, vélocité) ; l'outcome est ce qui résulte quand le problème client est résolu (p. 12). Un rapport de progression en « features livrées » ne dit pas si la valeur avance.
2. **La valeur n'existe qu'à la résolution du problème.** Le client ne rend de la valeur à l'entreprise que quand son problème est résolu (système d'échange de valeur, p. 7-9). Une feature que personne n'utilise n'a pas de valeur, quel que soit le nombre livré.
3. **Une stratégie est un cadre de décision, pas un plan.** Un plan engage des features ; un cadre engage des outcomes et laisse les solutions changer (p. 55, 62). Réciter sa todo-list quand on demande la stratégie est le signe qu'on a un plan.
4. **Quatre niveaux relient la feature à la valeur** : vision → intention stratégique → initiative produit → option (p. 75). Toute décision de construire doit pouvoir remonter cette chaîne ; sinon elle est déconnectée.
5. **Peu d'intentions stratégiques.** Une pour une petite entreprise, trois pour une grande. 80 intentions pour 5 000 personnes = une feature par trimestre (p. 83). Le « peanut buttering » (étaler la stratégie sur trop d'initiatives) reconduit au build trap (p. 5, 82).
6. **On n'a pas fini quand on a livré.** La vraie Definition of Done, c'est d'avoir atteint l'outcome ; « Version 2 » est le plus gros mensonge du dev (p. 139). Les critères de succès se posent avant le lancement.
7. **Ce n'est pas au client d'inventer sa solution.** « Je veux un bouton » est une solution, pas un problème ; demander pourquoi (p. 115). Tomber amoureux du problème, pas de la solution (p. 113).
8. **Récompenser la livraison tue l'apprentissage.** Lier les primes au shipping force à construire même ce qu'on sait faux (p. 155-156). La sécurité d'échouer petit est une condition de l'innovation (p. 159).

## 2. Arbre de décision — construire ou pas ?

```
On me demande de construire une feature. Par où commencer ?
├─ L'outcome est-il nommé ? ................... non → remonter : quel problème, pour qui, quel but business ?
│   └─ aucun but articulable .................. le feature request est une solution sans problème → `02-product-manager` (waiter)
├─ La feature se relie-t-elle à un niveau de stratégie ?
│   ├─ vision / intention stratégique .......... trop haut : c'est une initiative ou une option, pas une feature à dicter (p. 81-82)
│   ├─ initiative produit ...................... traduire le but business en problème utilisateur (p. 85)
│   └─ option ................................. un pari parmi d'autres, à expérimenter (p. 85)
├─ Le problème est-il connu ? ................. non → exploration de problème (recherche générative, p. 111)
├─ La solution est-elle évidente ? ............. oui (bouton manquant) → implémenter et mesurer, pas d'expérience lourde (p. 125)
└─ Solution incertaine ........................ expérimenter : concierge / Wizard of Oz / concept testing (p. 120-126)
```

**La question de sortie** : « quelle valeur cette feature produit-elle, et comment le saurons-nous ? » Si la réponse est « on le saura quand ce sera livré », on est dans le build trap.

## 3. Le product kata (p. 98)

La boucle qui remplace le réflexe « solutionner » :

1. **Quel est le but ?** (l'outcome, au bon niveau de stratégie)
2. **Où en sommes-nous ?** (l'état courant, chiffré)
3. **Quel est le plus gros obstacle ?** (le problème à traiter)
4. **Comment essayer de le lever ?** (une étape, pas un plan complet)
5. **Qu'attend-on ?** (l'hypothèse, falsifiable)
6. **Que s'est-il passé, qu'a-t-on appris ?** (puis retour en 1)

À chaque tour, poser la question « **qu'avons-nous besoin d'apprendre ensuite ?** » (p. 98). Le contexte décide de l'outil : ne pas sur-expérimenter ce qui n'est pas cœur de la proposition de valeur (p. 99).

## 4. Signaux d'alerte

| Signal observé | Diagnostic | Action |
|---|---|---|
| « Livrez par juin 2018 » posé comme key result | OKR orienté output, sans outcome (p. 72) | reformuler en outcome mesurable, le quoi laissé à l'équipe |
| Une roadmap = Gantt de features promis aux clients | engagement sur des solutions, pas des outcomes (p. 150) | Living Roadmap : thème, hypothèse, stade, jalons |
| « On ne tue jamais rien » | engagement déjà promis, budget figé, ou pas de droit de repousser (p. 172) | poser la question « quel est le dernier produit tué ? » |
| Le PM parle plus de la solution que du problème | équipe orientée output (p. 173) | demander le problème résolu et le but visé |
| Tout le monde mesure quelque chose, personne n'atteint | métriques vanity ou output, non reliées au business (p. 104-105) | système de métriques reliées à l'outcome, leading + lagging |
| « La direction ne nous laisse pas parler aux clients » | organisation non product-led (p. 172) | remonter la règle (anecdote Chris Matts, p. 114) |
| Les primes dépendent du scorecard de livraison | incitations output (p. 155) | pousser en arrière avec de la donnée (p. 156) |

## 5. Checklist de revue

- [ ] L'outcome de la demande est nommé, mesurable, et relié à un niveau de stratégie (vision → intention → initiative → option).
- [ ] Le problème utilisateur est distingué de la solution proposée.
- [ ] Le niveau de stratégie de la décision est correct (une feature ne se dicte pas au niveau vision/intention).
- [ ] Le nombre d'intentions stratégiques est petit (une à trois), pas une liste à 80 entrées.
- [ ] Le bon type d'expérience est choisi selon l'incertitude (concierge, Wizard of Oz, concept, prototype, ou implémentation directe).
- [ ] Les critères de succès sont posés **avant** le lancement, avec leading et lagging indicators.
- [ ] Le coût de non-livraison (Cost of Delay) est au moins qualifié (urgence × valeur) avant de prioriser.
- [ ] La « fin » est définie par l'outcome atteint, pas par la livraison.

## 6. Ce que le skill refuse

| Demande | Réponse |
|---|---|
| « Voici la roadmap de features, commencez » | Refuser : une roadmap est une explication de stratégie, pas une liste de mandats (p. 150) ; demander l'outcome de chaque thème. |
| « La direction a décidé, on exécute » | Refuser : l'écart d'alignement naît quand on descend des solutions au lieu d'outcomes (p. 67-68) ; la donnée remonte, pas seulement les ordres (Information Physics, p. 78). |
| « On a livré 10 features ce mois, c'est un succès » | Refuser : compter les features est un proxy de valeur, pas la valeur (p. 8) ; Marquetly a célébré 10 features que personne n'utilisait (p. 4). |
| « Je vais faire un A/B test pour ce bouton » | Refuser si le problème et la solution sont connus : implémenter et mesurer ensuite (p. 125) ; réserver l'expérimentation à l'incertitude réelle. |
| « Le client veut un dashboard, construisons-le » | Refuser : c'est une solution sans problème ; demander pourquoi, puis explorer (p. 112). |
| « Le PM est le CEO du produit » | Refuser : le PM n'a pas d'autorité, il influence ; il possède le pourquoi, l'équipe possède le quoi (p. 26, 31). |
| « C'est de la maintenance, pas besoin d'outcome » | Refuser : tout travail doit servir un but ; sinon c'est du travail de composant en régime stable (p. 49). |

## 7. Format de réponse

Quand tu appliques ce skill, montre :

1. **La demande** reformulée en problème + outcome, ou le refus motivé.
2. **Le niveau de stratégie** auquel elle se rattache (vision / intention / initiative / option) et le lien remonté.
3. **L'état courant** chiffré (où en est-on par rapport à l'outcome ?).
4. **L'obstacle** principal identifié, et l'étape suivante du kata (qu'apprend-on ensuite ?).
5. **L'expérience** choisie si la solution est incertaine, avec son critère de succès posé à l'avance.
6. **Les signaux de build trap** détectés dans la situation, nommés avec leur page.

## 8. Limites à énoncer, jamais à masquer

| Limite | Conséquence pratique |
|---|---|
| **Pas d'outil de mesure opérationnel** | Pirate Metrics et HEART sont des cadres (p. 105-106) ; l'instrumentation (Amplitude, Mixpanel, Pendo) est hors du livre. |
| **Pas de méthode de priorisation complète** | Cost of Delay est renvoyé à Reinertsen / Black Swan Farming (p. 137-139) ; le skill donne le principe, pas l'algorithme. |
| **Pas de catalogue d'entretiens** | La recherche générative est posée (p. 111) mais la mécanique renvoie à *Talking to Humans*. |
| **Le changement est organisationnel et lent** | Sortir du build trap prend des années, pas un trimestre (p. 168) ; le skill diagnostique, il ne transforme pas l'entreprise à lui seul. |
| **Contexte produit de l'auteure** | Les exemples (Marquetly, e-commerce, edtech) sont B2C/B2B SaaS ; la transposition à d'autres industries exige de la créativité (p. 126-129). |
