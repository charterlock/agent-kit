# Rappels et qualité

## Recette en douze étapes

Le livre condense la méthode (p. 115) :

1. trouver les frontières du système (diagramme de contexte, liste *in/out*) ;
2. brainstormer et lister les acteurs primaires ;
3. brainstormer et lister leurs buts contre le système ;
4. écrire les cas stratégiques les plus externes couvrant tout cela ;
5. réviser : ajouter, retirer, fusionner des buts ;
6. choisir un but à développer ; au besoin écrire d'abord un récit d'usage ;
7. remplir parties prenantes et intérêts, précondition, condition de succès, protection en cas d'échec ;
8. écrire le scénario nominal et le vérifier contre les intérêts ;
9. brainstormer et lister les conditions d'échec ;
10. écrire la reprise pour chaque échec ;
11. extraire les sous-cas d'usage qui ont besoin de leur propre espace ;
12. relire de haut en bas, ajuster, vérifier complétude et lisibilité.

## Tests de passage

Le livre donne une liste de vingt-huit questions à réponse « oui » (p. 116-117). Les plus discriminantes :

| Objet | Question |
|---|---|
| titre | est-ce un groupe verbal actif, but de l'acteur primaire ? |
| titre | le système peut-il livrer ce but ? |
| portée, niveau | les deux champs sont-ils remplis et cohérents avec l'écriture ? |
| portée | le système est-il traité en boîte noire (sauf boîte blanche assumée) ? |
| acteur | a-t-il un comportement ? |
| acteur primaire | a-t-il un but qui est une promesse de service du système ? |
| précondition | est-elle garantie par le SuD ? n'est-elle jamais revérifiée ? |
| succès | tous les intérêts des parties prenantes sont-ils satisfaits ? |
| échec | sont-ils protégés ? |
| scénario nominal | va-t-il du déclencheur à la condition de succès ? |
| scénario nominal | fait-il 2 à 11 étapes ? |
| chaque étape | est-elle un but qui réussit, et fait-elle avancer le processus ? |
| chaque étape | sait-on qui a le ballon, et quelle est l'intention ? |
| chaque étape | le niveau du pas est-il inférieur à celui du cas d'usage ? |
| chaque étape | est-on sûr qu'elle ne décrit pas l'interface ? |
| chaque étape | valide-t-elle, plutôt que « vérifie si » ? |
| extension | le système peut-il et doit-il la détecter et la traiter ? |
| variation | est-ce bien un changement de moyen, pas de comportement ? |

### Qualité de l'ensemble

Trois questions (p. 118) :

1. la liste des buts couvre-t-elle tous les services attendus des acteurs primaires ?
2. les cas d'usage forment-ils une histoire du plus haut au plus bas ?
3. existe-t-il un cas de contexte au niveau le plus externe, pour chaque acteur primaire ?

## Habitudes de lisibilité

Le livre se compare à un professeur d'anglais de huitième (p. 117) :

1. faire court ;
2. partir du haut et créer une ligne narrative ;
3. nommer par un groupe verbal court ;
4. partir du déclencheur, finir au but livré ou abandonné, plus la comptabilité ;
5. écrire des phrases complètes, à la voix active, qui décrivent des sous-buts atteints ;
6. rendre l'acteur visible à chaque étape ;
7. faire ressortir conditions d'échec et reprises ;
8. mettre les alternatives dans les extensions, jamais dans des `if` ;
9. utiliser `includes` entre cas d'usage.

## Le coût de l'erreur décide du formalisme

Plus la communication est directe, moins l'erreur coûte cher : les gens se parlent et corrigent (p. 118). Plus l'équipe est distribuée, sous-traitée, nombreuse, ou le système critique, plus le coût monte (p. 118).

Conséquence : ne pas s'acharner sur un petit projet casual, être rigoureux quand un malentendu coûte cher (p. 118).

## Un mauvais cas d'usage reste un bon cas d'usage

Le simple fait d'écrire améliore la communication entre utilisateurs, dirigeants et développeurs (p. 118).

Deux erreurs possibles : écrire trop peu, ou trop. **Écrire trop peu** (p. 118).

Le livre cite deux cas où le minimum a suffi : un projet à 15 M$ réussi avec le scénario nominal et quelques échecs en paragraphes, et l'équipe Chrysler dont les « stories » sur cartes étaient des promesses de conversation (p. 118).

## Les deux sorties

Chaque cas d'usage a **deux sorties**, succès et échec (p. 132).

- sortie de succès d'un sous-cas : retour à l'étape qui l'a nommé ;
- sortie d'échec : retour à la condition qui la nomme, pour que l'appelant la traite.

Il existe de rares cas de succès partiel (p. 132).

## Précondition et postconditions : les erreurs d'écriture

Une précondition est fausse si (p. 132) :

- une extension en nomme l'échec ;
- le cas d'usage peut démarrer sans elle, même dans un cas dégénéré.

Exemple de précondition surdimensionnée : « Evaluate order » ne peut démarrer que si la commande contient au moins un article. Ce n'est ni une exigence (une commande vide coûte zéro) ni une garantie possible (l'utilisateur peut évaluer n'importe quelle commande) (p. 132).

Sur un projet souple, l'erreur se corrige à l'oral ; sur un projet dur, elle coûte du temps de développement (p. 132-133).

## Valeurs essentielles

Le livre dégage un consensus sur ce qui fait la valeur d'un cas d'usage (p. 134-135) :

| Valeur | Sens |
|---|---|
| **lisible** | c'est la raison d'être ; on peut sacrifier un peu de précision, pas la lisibilité |
| **pas trop d'énergie** | le premier jet apporte environ deux tiers de la valeur ; continuer à polir les phrases n'ajoute plus rien (p. 134) |
| **fondé sur les buts** | chaque phrase est un sous-but atteint |
| **point de vue de l'oiseau** | la scène, pas l'intérieur du système |
| **utilisable à plusieurs fins** | spécification, processus, tests, documentation de conception |
| **boîte noire** | pour une spécification fonctionnelle, ne pas deviner l'intérieur : le texte devient fragile (p. 135) |
| **alternatives après le scénario nominal** | la forme que les lecteurs préfèrent (p. 135) |

## Variantes acceptables et inacceptables

| Variante | Verdict |
|---|---|
| étapes numérotées ou paragraphes | acceptable (p. 135) |
| gabarit *casual* ou *fully dressed* | acceptable selon l'énergie disponible (p. 135) |
| phrases complètes ou style théâtre | acceptable (p. 135) |
| modélisation métier préalable, avec ou sans cas d'usage | acceptable (p. 135) |
| diagramme ou liste acteur-but | acceptable (p. 136) |
| `if` dans le scénario nominal | **inacceptable** (p. 136) |
| diagramme de séquence à la place du texte | **inacceptable** (p. 136) |
| interface graphique dans la spécification | **inacceptable** (p. 137) |

## Planifier par les buts

Un tableau acteur / but / valeur métier / difficulté technique / priorité / numéro sert à négocier la séquence de développement (p. 137).

La livraison partielle d'un cas d'usage est normale : on surligne la partie livrée et on note la première et la dernière version (p. 138).

Conséquence sur les classes : elles ne sont jamais « complètes » dans l'absolu, seulement **complètes par rapport aux cas d'usage livrés** (p. 138). Le livre raconte le conflit avec un chef d'équipe venu du monde des bases de données, qui voulait atteindre « 100 % » d'une classe alors que l'application livrait tout ce que le client demandait (p. 138).

## Le canular du dessin

Le livre dénonce la focalisation sur les ellipses et les bonhommes : « use cases are fundamentally a text form » (p. 138-139). Le diagramme ne remplace pas le texte ; il sert de table des matières, de diagramme de contexte, de vue d'ensemble (p. 139).

L'image du voilier : les buts utilisateur sont à la surface, les stratégiques au-dessus, les sous-fonctions en dessous (p. 141). Colorier les ellipses indique l'avancement du projet — l'auteur admet ne l'avoir jamais vu faire (p. 140-141).
