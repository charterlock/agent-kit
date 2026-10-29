# Maîtriser TDD — questions ouvertes, coût mesuré, limites

Dernière partie du livre (p. 129-137). Beck annonce un chapitre de **questions**, pas de réponses :

> « I hope to raise questions here for you to ponder as you integrate TDD into your own practice. Some of the questions are small, and some are large. » (p. 129)

C'est la partie la plus utile pour un agent : elle dit **ce que la méthode ne tranche pas**. Un agent qui prétend appliquer TDD sans incertitude contredit le livre.

## 1. « How large should your steps be? » (p. 129)

Deux questions distinctes :

- combien de terrain couvre chaque test ?
- combien d'étapes intermédiaires en refactoring ?

Les extrêmes : des tests qui n'encouragent qu'une ligne de logique et quelques refactorings, ou des tests qui encouragent des centaines de lignes et des heures de refactoring.

> « Part of the answer is that you should be able to do either. The tendency of TDDers over time is clear, though—smaller steps. »

**Refactoring manuel** : commencer par de très petites étapes. « Manual refactoring is prone to error, and the more errors you make and only catch later, the less likely you are to refactor. » Après avoir fait un refactoring vingt fois à la main, expérimenter en omettant certaines étapes.

**Refactoring automatisé** : « An order of magnitude change in quantity generally constitute a change in quality, and this is true of automated refactoring. » Avec un bon outil, on devient « much more aggressive », on essaie plus d'expériences pour voir comment le code veut être structuré. Le Refactoring Browser de Smalltalk est alors « still the best refactoring tool available ».

**Ce que l'agent doit retenir** : la taille du pas est un **réglage**, pas une constante. Elle dépend de la difficulté, de la confiance, de l'outillage et du feedback disponible.

## 2. « How much feedback do you need? » (p. 129-131)

### Le triangle

Trois entiers = longueurs des côtés ; renvoyer 1 si équilatéral, 2 si isocèle, 3 si scalène, lever une exception si le triangle est mal formé.

- Beck : **6 tests**.
- Bob Binder, dans *Testing Object-Oriented Software* : **65** tests pour le même problème.

> « You'll have to decide, from experience and reflection, about how many tests you want to write. » (p. 129)

### Le critère : le MTBF

**Mean Time Between Failure**. En Smalltalk, les entiers se comportent comme des entiers, pas comme un compteur 32 bits : tester `MAXINT` n'a pas de sens. Écrire un test qui remplit la mémoire avec des entiers énormes : quel effet sur le MTBF ?

> « If I'm never going to get anywhere close to that size of triangle, my program is not measurably more robust with such a test than without it. » (p. 130)

Le choix dépend de la finesse de mesure : passer de 10 ans à 100 ans pour un stimulateur cardiaque le justifie probablement ; pour un outil interne, non.

### La position générale

> « TDD's view of testing is pragmatic. The tests are a means to an end, the end being code in which we have great confidence. If our knowledge of the implementation gives us confidence in the absence of a test, we will not write that test. » (p. 130)

### Boîte noire

> « Black box testing, where we deliberately choose to ignore the implementation, has some advantages. By ignoring the code, it demonstrates a different value system—the tests are valuable alone. It's an appropriate attitude to take in some circumstances. However, it is different than TDD. » (p. 131)

### Les six tests de Beck (p. 131)

| Test | Entrée | Attendu |
|---|---|---|
| `testEquilateral` | 2, 2, 2 | 1 |
| `testIsoceles` | 1, 2, 2 | 2 |
| `testScalene` | 2, 3, 4 | 3 |
| `testIrrational` | 1, 2, 3 | exception |
| `testNegative` | −1, 2, 2 | exception |
| `testStrings` | 'a', 'b', 'c' | exception |

Implémentation `evaluate:side:side:` : trier les côtés dans une `SortedCollection`, échouer si le plus petit ≤ 0 ou si la somme des deux plus petits ≤ le plus grand, puis renvoyer `sides asSet size`.

**Observation** : ces six tests couvrent les classes d'équivalence du domaine, pas les valeurs limites de la machine. C'est un choix explicite, justifié par le MTBF.

## 3. « When should you delete tests? » (p. 131)

> « More tests is better, but if two tests are redundant with respect to each other, should you keep them both around? »

**Question posée, sans réponse dans ce fichier.** La pratique observable dans l'exemple Money donne deux critères :

- la **confiance** qu'on perdrait en supprimant le test (p. 38) ;
- le fait que le test protège une **structure qui n'existe plus** (p. 49).

Un agent ne doit donc pas supprimer un test sur le seul critère « il est redondant ». Il doit nommer la confiance perdue.

## 4. « How does the programming language and environment influence TDD? » (p. 132)

Invitation : essayer TDD en Smalltalk avec le Refactoring Browser, puis en C++ avec `vi`, et comparer.

- Là où les cycles (test/compile/run/refactor) sont **rares**, la tentation est de faire de plus grands pas : couvrir plus de terrain par test, refactorer avec moins d'étapes. « Does this make you go faster or slower. »
- Là où les cycles sont **abondants**, la tentation est de multiplier les expériences : « Does this help you go faster or reach better solutions, or would you be better off institutionalizing some kind of time for pure reflection (reviews or literate programs)? »

**Conséquence pour un agent** : le langage et l'outillage changent la **taille de pas économiquement viable**. Un langage à compilation lente ou à typage lourd pousse à des pas plus gros ; un REPL et un refactoring automatique poussent à des pas plus fins.

## 5. « How can you use TDD to teach programming, design, and/or testing? » (p. 132)

Série de questions, sans réponse :

- faut-il enseigner CS1 par TDD ?
- comment des pratiquants expérimentés s'en servent-ils pour apprendre un langage ou un environnement ?
- comment modifier TDD pour préserver la séparation pédagogique actuelle entre programmation, test et design — ou comment modifier cette séparation pour tirer parti de TDD ?
- qu'advient-il de TDD en pair programming selon que les deux sont débutants, l'un débutant et l'autre expérimenté, les deux expérimentés, ou expérimentés dans des domaines différents ?

## 6. « Can you test-drive enormous systems? » (p. 132)

> « Does TDD scale to extremely large systems? What new tests would you have to write? What new kinds of refactorings would you need? »

**Aucune réponse dans ce fichier.** Le livre ne traite que des tests de programmeur, à l'échelle d'une classe ou d'un petit groupe de classes.

## 7. « Can you drive development with application-level tests? » (p. 133)

### Le problème des tests à petite échelle

Beck appelle ses tests « unit tests », mais reconnaît qu'ils « don't match the accepted definition of unit tests very well ». Risque : implémenter ce qu'on **croit** que l'utilisateur veut. Écrire les tests au niveau de l'application permettrait aux utilisateurs (aidés) d'écrire eux-mêmes ce qu'ils veulent.

### Trois difficultés

1. **Technique — le fixturing** : comment écrire et exécuter un test pour une fonctionnalité qui n'existe pas encore ? « There always seems to be some way out of this problem, typically by introducing an interpreter which gracefully signals an error when it comes across a test that it doesn't know how to interpret yet. »
2. **Sociale** : écrire des tests est une responsabilité nouvelle pour les utilisateurs, à un nouvel endroit du cycle — avant l'implémentation. « Organizations resist this kind of shift of responsibility. » Il faudra « concerted effort ».
3. **Longueur du cycle** : si un client écrit un test qui ne marche que dix jours plus tard, « you would be staring at a red bar most of the time ».

### L'avertissement de séquençage — à retenir pour tout agent qui « introduit TDD »

> « TDD as described in this book is a technique that is entirely under your control. You can pick it up and start using it today if you so choose. Mixing up the rhythm of red/green/refactor, the technical issues of application fixturing, and the organizational change issues surrounding user-written tests is unlikely to be successful. **The One Step Test rule applies.** Get red/green/refactor going in your own practice, then spread the message. » (p. 133)

Beck continuerait le TDD au niveau programmeur pour deux raisons : « I got immediate green bars » et « I simplified the internal design ».

## 8. « Is TDD sensitive to initial conditions? » (p. 133)

Certains ordres de tests semblent couler de source ; le même ensemble dans un autre ordre ne permet pas d'avancer par petits pas.

Questions :

- une séquence est-elle vraiment d'un ordre de grandeur plus rapide ou plus facile ?
- cela vient-il de l'insuffisance de la technique d'implémentation ?
- les tests indiquent-ils d'eux-mêmes un ordre ?
- si TDD est sensible aux conditions initiales au niveau fin, est-il prévisible au niveau global ?

Analogie : « little eddies in the Mississippi are unpredictable, but you can count on 2,000,000 cfs. more or less at the river mouth ».

**Conséquence pratique** : le choix du **premier** test compte plus que les suivants. C'est le sens du Starter Test (p. 107).

## 9. « Why does TDD work? » (p. 134)

> « I saved the weirdest for last. »

Hypothèse de travail : TDD aide à construire des systèmes faiblement couplés, fortement cohésifs, à faible taux de défauts et faible coût de maintenance — « (I'm claiming no such thing in general, just for myself, but I trust you to imagine impossible things.) »

Réponse citée, de **Phlip** :

> « Adopt programming practices that "attract" correct code as a limit function, not as an absolute value. If you write UnitTests for every feature, and if you Refactor to simplify code between each step, and if you add features one at a time and only after all the UnitTests pass, you will create what mathematicians call an "iterative dynamic attractor". This is a point in a state space that all flows converge on. Code is more likely to change for the better over time instead of for the worse; the attractor approaches correctness as a limit function. »

Commentaire de Beck : c'est la « correctness » dont se contentent presque tous les programmeurs, sauf le logiciel médical ou aérospatial. « But it's better to explicitly understand the attractor concept than deny it or disregard its importance. »

**Ce que cela interdit** : présenter TDD comme une garantie de correction. C'est une pratique qui **rapproche** du correct, sans y arriver.

## 10. Le coût, mesuré

| Mesure | Valeur | Page |
|---|---|---|
| Appuis sur « Run » pendant l'exemple Money | 125 | 73 |
| Fréquence d'exécution en phase de programmation | ≈ 1 par minute | 73 |
| Surprises (échec ou succès inattendu) | 1, due à un refactoring fait à la hâte | 73 |
| Lignes de test / lignes de modèle | ≈ 1 | 73-74 |
| Complexité cyclomatique des tests | 1 | 73-74 |
| Changements par refactoring | distribution à « fat tail » | 75 |

**Avertissement du manuscrit** : le tableau p. 73-74 porte la mention « Replace these with the real numbers ». Les valeurs absolues ne sont pas fiables ; les **ratios** et les **ordres de grandeur** le sont davantage.

**Le calcul économique de Beck** :

> « For TDD to make economic sense, either you will have to be able to write twice as many lines per day as before, or write half as many lines for the same functionality. » (p. 68)

Et la mise en garde méthodologique : « Be sure to factor debugging, integrating, and explaining time into your metrics. »

## 11. Les diagrammes d'influence (p. 136-137)

Source : Gerald Weinberg, *Quality Software Management*, en particulier le volume 1 *Systems Thinking* (Dorset House, 1992).

> « The purpose of an influence diagram is to see how the elements of a system affect each other. »

**Trois éléments** :

- des **activités**, notées par un mot ou une phrase courte ;
- des **connexions positives**, flèche dirigée : plus de la source tend à produire plus de la destination ;
- des **connexions négatives**, flèche surmontée d'un cercle : plus de la source tend à produire moins de la destination.

Réserve épistémique : « Influence diagrams are models to help you understand some aspect of the system, not understand and control it perfectly. »

**Feedback** : « Influence doesn't just work one way. Often the effects of an activity come back around to change the activity itself, either positively or negatively. »

**Critère de parité** :

- feedback **positif** : un nombre **pair** de connexions négatives dans le cycle ;
- feedback **négatif** : un nombre **impair** de connexions négatives.

**Trois clés de conception de système** :

- créer des **cercles vertueux** ;
- éviter les **spirales de la mort** ;
- créer des **cycles de feedback négatif** pour empêcher l'abus des bonnes activités.

**Exemple du livre — le système qui produit trop peu de tests** :

```
Time pressure →(négatif) Testing →(négatif) Errors →(positif) Time pressure
```

« Eventually some outside activity (like "Cash Flow Panic") steps in to ship the software regardless. »

**Trois options face à un système qui dysfonctionne** (liste peut-être interrompue) :

- « Drive a positive feedback loop the other directions. » Exemple : boucle tests ↔ confiance.
- « Introduce a negative feedback loop to control an activity which has grown too large. »
- « Create or break connections to eliminate loops that are not helping. »

Le fichier s'arrête sur cette troisième puce. `[texte illisible]`

**Usage pour un agent** : un diagramme d'influence est un outil de **diagnostic d'équipe**, pas de code. Il sert à expliquer pourquoi une pratique ne tient pas (pression → moins de tests → plus d'erreurs → plus de pression) avant de proposer un changement technique.

## 12. Le glossaire (p. 135) — contenu manquant

Beck annonce : « I tend to use technical terms without defining them. […] here are the terms reviewers have huh'd. »

Termes listés : **SBPP**, **value object**, **hashCode**, **inline**, **model code**, **method signature**.

**Aucune définition ne figure dans ce fichier.** La page s'arrête sur la liste. `[texte illisible]`

## 13. Les limites, rassemblées

| Limite | Formulation | Page |
|---|---|---|
| Sécurité et concurrence | « two topics where TDD has no obvious application » | 11 |
| Prérequis | « The ability to write concrete, deterministic, automated tests is a prerequisite » | 11 |
| Design insight | « there is no formula for flashes of design insight » | 52 |
| Design parfait | « there is no such thing as perfect understanding. We still have to ship. » | 70 |
| Tests d'application | trois difficultés sans solution générale | 133 |
| Grands systèmes | question posée, sans réponse | 132 |
| Suppression de tests | question posée, sans réponse | 131 |
| Nombre de tests | dépend du MTBF et du domaine | 129-131 |
| Taille des pas | « There is no right step size, now and forever » | 43 |
| Coût | autant de lignes de test que de modèle | 68 |
| Correction | un « attracteur », pas une garantie | 134 |

## 14. Ce qu'un agent doit refuser de faire au nom de TDD

1. **Prétendre que TDD couvre la concurrence.** Il ne le fait pas (p. 11). Un test non déterministe est un anti-pattern (p. 76).
2. **Écrire un test qui ne peut pas échouer.** Un test qui passe toujours ne teste rien ; « assertNotNull » est l'exemple donné (p. 116).
3. **Supprimer un test sans nommer la confiance perdue.** Le livre pose la question sans donner de règle générale (p. 131) ; la pratique de l'exemple Money donne des critères, pas un droit absolu.
4. **Commenter un test pour faire passer la suite.** Explicitement interdit (p. 116).
5. **Présenter le vert comme une fin.** Le cycle n'est complet qu'après l'élimination de la duplication (p. 30, p. 55).
6. **Appliquer TDD à un problème dont on ne sait pas écrire le test.** Le livre le dit : c'est un prérequis (p. 11).
7. **Imposer TDD à une équipe.** « Nothing will stop the spread of TDD faster than pushing it in people's faces » (p. 108) ; commencer par sa propre pratique (p. 133).
