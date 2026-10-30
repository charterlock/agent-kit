# Petits pas et juste-à-temps — le geste de découpe

Chapitre 4 (p. 51-66) et chapitres 16-17 (p. 217-246). Le chapitre 4 explique **dans quel ordre** découper pour tenir une date ; le chapitre 16 donne **la recette** de l'atelier où la découpe se décide ; le chapitre 17 interdit de tout casser d'avance.

## 1. Découper n'est pas construire par morceaux

Patton oppose deux stratégies avec une métaphore de peintre (p. 59-61).

**Incrémental** — la stratégie du maçon : peindre une partie parfaitement, puis la suivante. Elle suppose que la vision est juste et que les parties sont aussi bien définies que des briques. En logiciel, elle produit le schéma de Kniberg : roues, puis châssis, puis carrosserie (p. 45).

**Itératif** — la stratégie de da Vinci : esquisser la composition entière, puis ajouter couleur et forme en corrigeant au passage (p. 61).

> « Even da Vinci would probably acknowledge that his vision wasn't perfect, and that he'd learn something as he was creating the painting. » (p. 61)

La conclusion n'est pas « soyez itératif ». Elle est que la découpe doit produire des pièces **évaluables en contexte**, ce qui suppose de traverser le système tôt.

### Le functional walking skeleton

Trois tranches, trois buts (p. 55) :

| Tranche | Ce qu'elle traverse | Ce qu'elle apprend |
|---|---|---|
| 1 | toute la fonctionnalité, de bout en bout | risques techniques : performance, échelle, intégration |
| 2 | épaissit la fonctionnalité | « predictably unpredictables » : ce qu'on n'avait pas prévu |
| 3 | raffine et polit | qualité perçue, finitions |

> « I call this first slice a functional walking skeleton—a term I borrowed from Alistair Cockburn. » (p. 55)

Patton note les synonymes entendus : *steel thread*, *tracer bullet*.

**Règle dure** :

> « Each of these slices isn't a release to customers and users: it's a milestone the team members will use to stop and take stock of where they are. » (p. 56)

Une tranche technique n'est pas une release. La confondre avec une livraison produit conduit à montrer aux utilisateurs quelque chose d'inutilisable — ce que le livre appelle explicitement une embarrassment (p. 56).

## 2. Le budget, pas le plan

> « The best estimates come from developers who really understand what they're estimating. » (p. 53)

Et le corollaire, qui justifie la découpe fine :

> « The more frequently you measure, the better you get at predicting. » (p. 57)

L'estimation initiale est traitée comme un **budget** que l'on dépense et que l'on surveille pièce par pièce (p. 57). Si l'équipe a consommé la moitié du budget pour un tiers du travail, elle peut emprunter sur une autre fonctionnalité, réduire sans perdre l'essentiel, ou renégocier les attentes — mais elle le sait (p. 57).

**Conséquence pour la découpe** : des pièces petites donnent des points de mesure. Des pièces grosses ne donnent qu'un écart tardif, quand plus rien n'est ajustable.

### Découper par le risque, pas par l'ordre logique

> « When slicing out a development strategy, they'll look to tackle the things that may blow their budget as early as possible. Those are the risky things. » (p. 57)

Le sidebar de Chris Shinkle (p. 58-59) ajoute un geste concret : faire figurer dans la carte des **Risk Stories** à côté des activités et des tâches, et suivre un *risk burndown* en plus du *feature burndown*. L'équipe y a gagné en prévisibilité parce que le travail d'apprentissage était enfin visible.

**Test** : une carte qui ne contient que des fonctionnalités annonce une date qu'elle ne tiendra pas — elle ignore le travail de réduction d'incertitude.

## 3. L'atelier de story : la recette

Le chapitre 16 donne la procédure la plus opérationnelle du livre (p. 220-221, résumée dans un encadré).

**Avant** : annoncer quelles stories seront travaillées, laisser les gens s'inscrire plutôt que les convoquer (p. 220).

**Taille** : trois à cinq personnes. « Dinner conversation–sized » (p. 220).

**Rôles** : quelqu'un qui comprend les utilisateurs et l'interface ; un ou deux développeurs qui connaissent le code ; un testeur qui pose les questions désagréables (p. 220).

**Contenu de la conversation** (p. 220-221) :

- qui est exactement l'utilisateur ;
- comment il s'en servirait ;
- à quoi ressemble l'interface ;
- comment le logiciel se comporte dessous — règles métier, validation ;
- comment on pourrait le construire, assez pour prédire la durée.

**Sortie** : les critères d'acceptation et la façon dont on démontrera que c'est fait (p. 221).

### Les signaux d'échec, donnés par le livre

> « It's not working when… No one participates—when one person describes what's required and everyone else listens. » (p. 221)

Deux autres signaux : ne parler que des critères d'acceptation sans raconter qui fait quoi et pourquoi ; ne considérer aucune option, ni fonctionnelle ni technique (p. 221).

### Les foules ne collaborent pas

> « Crowds don't collaborate. » (p. 225)

Le problème des *sprint planning* douloureux n'est pas la difficulté de la conversation, mais le nombre de participants (p. 225). Deux remèdes : l'opt-in, et le *fishbowl* — trois à cinq personnes au tableau, les autres observent, et celui qui entre fait sortir quelqu'un (p. 226).

## 4. Split and thin

Deux verbes, deux opérations distinctes (p. 221, 227).

- **Split** : couper une story en plusieurs stories plus petites.
- **Thin** : retirer d'une story ce qui n'est pas nécessaire, sans la couper.

La confusion des deux produit des stories minuscules sans valeur. Le livre les nomme ensemble parce que l'atelier fait les deux dans la même conversation.

### La découverte centrale : les critères d'acceptation révèlent la découpe

Patton décrit son propre chapitre comme exemple (p. 227-228). Les critères d'acceptation finaux — relu par l'auteur, relu par l'éditeur, illustré, indexé, glossarisé — sont exactement les morceaux livrables :

> « The list of smaller, cupcake-sized stories looks a lot like the acceptance criteria for the chapter. » (p. 228)

> « It's the discussion of the acceptance criteria that reveals how we could break down the work into smaller parts we could create and inspect along the way. » (p. 228)

**Geste reproductible** : écrire les critères d'acceptation, puis vérifier si chacun d'eux peut être une story à part entière. Si oui, la découpe est déjà faite — et elle est alignée sur ce qui compte.

### Good-Better-Best

Technique de *thinning* en trois passes (p. 229-230) :

| Passe | Question | Exemple (base de films) |
|---|---|---|
| Good enough for now | qu'est-ce qui suffit à peine ? | titre, note, réalisateur, genre ; affiche ; bande-annonce |
| Better | qu'est-ce qui l'améliore ? | synopsis ; notes des membres ; notes des critiques ; liste des acteurs |
| Best | qu'est-ce qui le rendrait fabuleux ? | vidéos alternatives ; anecdotes |

Deux précautions : les éléments « Best » ne sont pas des exigences, ce sont des options (p. 230) ; et certains sont parfois **moins chers** qu'ils n'en ont l'air — d'où l'intérêt de les nommer sans les planifier.

**Usage** : quand une story ne rentre pas dans le cycle, redescendre de *better* à *good enough* plutôt que de négocier le temps (p. 232).

## 5. Astéroïdes : ne pas tout casser d'avance

Le chapitre 17 est la règle anti-sur-découpe.

> « A really bad product backlog management strategy is to break down all the big stories so they're small enough to fit into the next development cycle. » (p. 240)

Résultat : un backlog rempli de petits cailloux qui volent dans tous les sens, et la perte de la vue d'ensemble (p. 240).

> « Break stories down progressively, and just in time. » (p. 240)

Quatre moments, quatre buts (p. 240-241) :

| Moment | Question | Ce qu'on coupe |
|---|---|---|
| Opportunité | pour qui, quel problème, alignement stratégique | les opportunités trop grosses |
| Discovery | qui, pourquoi, comment ; valuable-usable-feasible | tout ce qui peut être jeté ou repoussé |
| Stratégie de développement | où sont les risques (usage et faisabilité) | ce qui apprend le plus tôt |
| Prochain cycle | que construit-on exactement, comment vérifie-t-on | chaque story jusqu'à un seul critère d'acceptation |

C'est la réponse au soupçon de sur-découpe : on ne découpe finement que ce qui entre dans le cycle, et on découpe **au moment** où la conversation a lieu.

## 6. La carte comme tableau de bord

Deux usages pendant la livraison (p. 233) : retirer les cartes terminées pour ne voir que le reste, ou les marquer pour voir l'avancement. Et un usage en atelier : dessiner une **mini-carte** des trois ou quatre étapes de l'utilisateur, puis y coller les critères d'acceptation au fil de la discussion (p. 234).

L'exemple de la campagne Obama 2012 (p. 234-237) montre pourquoi : deux cultures dans la même pièce, des outils que les décideurs n'ouvriront jamais, et un mur de post-its qui sert de pont. La carte n'est pas un artefact de documentation ; c'est un support de conversation.

## 7. Ce que ces chapitres interdisent

| Geste | Pourquoi | Page |
|---|---|---|
| Découper tout le backlog en stories de 3 jours | Perte de la vue d'ensemble, complexité inutile | p. 240 |
| Livrer le walking skeleton aux utilisateurs | C'est un jalon interne, pas une release | p. 56 |
| Traiter une estimation comme un engagement | C'est un budget à dépenser et à mesurer | p. 57 |
| Découper sans développeur ni testeur | La découpe se décide sur le code réel | p. 220 |
| Découper en réunion pleinière | Les foules ne collaborent pas | p. 225 |
| Couper une story sans écrire ses critères d'acceptation | Les critères sont la matière première de la découpe | p. 228 |
| Utiliser « Best » comme exigence | Ce sont des options, pas un périmètre | p. 230 |

## 8. Ce que ces chapitres laissent ouvert

- **Quel critère pour choisir entre deux découpes valables ?** Le livre propose le risque, l'évaluabilité et la valeur ; il ne donne pas d'ordre de priorité entre les trois.
- **Combien de tranches verticales avant la première release ?** Aucun chiffre.
- **Comment découper une story qui n'a qu'un seul critère d'acceptation ?** Cas non traité : c'est peut-être le signe qu'elle est déjà à la bonne taille.
