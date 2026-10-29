# TDD — les règles et le rythme

Ce fichier contient le noyau opérationnel du livre : pourquoi les pas minuscules, quelles règles exactement, comment les enchaîner, et comment régler la taille du pas. Les citations sont celles du manuscrit ; la pagination renvoie à ce fichier (voir `00-index.md`).

## 1. Le problème que TDD traite : la peur

> « Test-driven development (TDD) is a way of managing fear during programming. » (p. 10)

Beck ne parle pas de la peur ridiculisée, mais de celle qui est légitime : « this-is-a-hard-problem-and-I-can't-see-the-end-from-the-beginning » (p. 10). « If pain is nature's way of saying "Stop!", fear is nature's way of saying "Be careful." »

La peur rend hésitant, maussade, moins communicant, et fait fuir le feedback. Les contre-mesures sont : apprendre concrètement le plus vite possible, communiquer plus clairement, chercher un feedback concret et utile (p. 10).

### Le cliquet

> « The tests in test-driven development are the teeth of the ratchet. Once you get one test working, you know it is working, now and forever. » (p. 10)

Le cliquet empêche de redescendre : chaque test vert est un cran acquis. D'où la règle de granularité, **proportionnelle à la difficulté** :

> « the tougher the programming problem, the less ground should be covered by each test » (p. 10)

### La définition, plus utile que le slogan

> « TDD is an awareness of the gap between decision and feedback during programming, and control over that gap. » (p. 10)

Conséquence : TDD n'est pas un absolu. On peut le pratiquer avec des tests au niveau application et un écart de plusieurs jours, « but for extremely skilled programmers that might be enough feedback » (p. 10). La métaphore du 4x4 : « 4WD Low » quand il neige, vitesses normales quand la route se dégage.

### Ce que TDD n'est pas

- **TDD n'est pas XP.** « TDD isn't an absolute like Extreme Programming » (p. 10).
- **TDD n'est pas la certitude.** « We aren't striving for perfection. By saying everything two ways, as both code and tests, we hope to reduce our defects enough to move forward with confidence » (p. 28).
- **TDD ne rend pas Genius.** « If you are a genius, you don't need these rules. If you are a dolt, the rules won't help. For the vast majority of us in between, though, following these two simple rules can lead us to work much closer to our potential » (p. 14).

## 2. Les deux règles

Formulation de la préface (p. 9), reprise p. 14 :

> • « Don't write a line of new code unless you first have a failing automated test. »
> • « Eliminate duplication. »

Variante de la p. 14 :

> • « Always write a failing automated test before you write any code »
> • « Always remove duplication »

« Two simple rules, but they generate complex individual and group behavior » (p. 9).

### Ce que la première règle interdit exactement

- Écrire du **code de modèle** sans test : « we can't change model code without a test » (p. 46).
- Généraliser sans qu'un test l'exige : « the tests don't demand it. So, we write another test » (p. 88).
- Anticiper une classe dont on « sait » qu'on aura besoin : Beck le fait une fois et se flagelle — « shame, shame on me » (p. 57).

### Les exceptions que Beck s'autorise, et leur prix

| Exception | Contexte | Justification donnée |
|---|---|---|
| `toString()` sans test (p. 46) | Débogage d'une barre rouge | Le résultat va s'afficher ; le risque est faible ; **on ne veut pas écrire de test sur une barre rouge**. « Exception noted. » |
| Code écrit avant son test (`tearDown`, p. 84) | Symétrie avec `setUp`, idée de démonstration | Beck l'avoue : « Am I violating the "don't code it until you need it" rule? Yes, a little. » |
| Méthodes privées auxiliaires sans tests (p. 62) | `equals()`/`hashCode()` d'une classe `Pair` créée **pendant un refactoring** | Le refactoring entier les exerce. « If I was programming with someone who didn't see exactly where we were going with this, or if the logic became the least bit complex, I would begin writing separate tests. » |

**Règle de lecture pour un agent** : ces exceptions sont **documentées, locales et réversibles**. Elles ne fondent pas une pratique générale « je testerai après ».

### Écrire les tests qu'on aurait dû avoir

Quand on refactore du code mal testé :

> « When you don't have enough tests, you are bound to come across refactorings that aren't supported by tests. […] **write the tests you wish you had**. » (p. 33)

Et la conséquence pratique : « retroactively test before refactoring » (p. 33). Sinon : on casse, on prend le refactoring en grippe, on en fait moins, le design se dégrade.

## 3. Red / Green / Refactor

### Le triptyque de la préface (p. 9)

> • « Red—write a little test that doesn't work, perhaps doesn't even compile at first »
> • « Green—make the test work quickly, committing whatever sins necessary in the process »
> • « Refactor—eliminate all the duplication created in just getting the test to work »

> « Red/green/refactor. The TDDs mantra. »

### Le cycle long en cinq pas (p. 15, répété p. 19)

1. « Quickly add a test »
2. « Run all tests and see the new one fail »
3. « Make a little change »
4. « Run all tests and see them all succeed »
5. « Refactor to remove duplication »

### Le cycle court en quatre phases (p. 29-30)

1. « Write a test »
2. « Make it compile »
3. « Make it run »
4. « Remove duplication »

> « The different phases have different purposes. They call for different styles of solution, different aesthetic viewpoints. The first three phases need to go by quickly, so we get to a known state with the new functionality. You can commit any number of sins to get there, because speed trumps design, just for that brief moment. » (p. 29-30)

Correction immédiate de Beck, à ne pas couper de la citation :

> « Halt. The cycle is not complete. A three legged horse can't gallop. The first three steps of the cycle won't work without the fourth. Good design at good times. Make it run, make it right. » (p. 30)

### L'esthétique change à chaque phase (p. 3)

> « Write a test—what should the API be? Make it compile—do as little as possible to satisfy the compiler. Make it run—get back to green so you have confidence. Refactor—remove duplication to prepare for the next test. »

C'est le point le plus mal compris du livre : **la laideur des phases 2 et 3 est un budget temporaire, pas une permission**. Beck annonce explicitement la pénitence : « penance for our sin will occupy the next several chapters » (p. 30).

### Ce que « vert » autorise

- Un `instanceof` et des casts : « Ugly, ugly, ugly. However, we now have a green bar, and refactoring is possible » (p. 58).
- Un `hashCode()` qui renvoie `0` : « "0" is a terrible hash value, but it has the advantage that it's easy to implement and it will get us running quickly » (p. 62).
- Une constante en dur : « the goal right now is not to get the perfect answer, the goal is to pass the test » (p. 18).

Ce que « vert » n'autorise **pas** : changer du code de modèle sans test (p. 46). Si une expérience produit une barre rouge inattendue, la marche à suivre est de **revenir au vert d'abord**, puis d'écrire le test manquant, puis de refaire l'expérience.

### Ne pas commenter un test pour faire passer la suite

> « commenting out tests to make the suite pass is strictly verboten » (p. 116)

## 4. Dependency and Duplication — le cœur théorique

Apport attribué à Steve Freeman (p. 19-20). Le problème n'est pas d'abord la duplication, mais **la dépendance entre le code et le test** : on ne peut pas changer l'un sans changer l'autre. Le but est de pouvoir écrire un autre test qui a du sens **sans** toucher au code.

> « Dependency is the key problem in software development at all scales. » (p. 20)

> « If dependency is the problem, duplication is the symptom. » (p. 20)

La duplication prend le plus souvent la forme de **duplicate logic** (même expression conditionnelle répétée). Elle apparaît aussi dans les **données** : un `10` dans le code qui vient d'un `5 * 2` fait de tête est une duplication de donnée entre le test et le code (p. 20-21, p. 55).

Renversement argumentatif à conserver :

> « Unlike most problems in life, where eliminating the symptoms only makes the problem pop up elsewhere in worse form, eliminating duplication in programs eliminates dependency. That's why the second rule appears in TDD. » (p. 20)

Finalité :

> « By eliminating duplication before we go on to the next test, we maximize our chance of being able to get the next test running with one and only one change. » (p. 20)

## 5. Les trois stratégies d'implémentation

Définitions du livre (p. 23, p. 25) :

| Stratégie | Définition | Quand |
|---|---|---|
| **Fake It ('Til You Make It)** | « return a constant and gradually replace constants with variables until you have the real code » | Design non évident, doute, besoin de vert immédiat |
| **Obvious Implementation** | « type in the real implementation » | L'implémentation est sûre et simple |
| **Triangulate** | « we only generalize code when we have two or more examples » | Abstractions incertaines ; on ne sait pas quoi factoriser |

### Le pilotage réel

> « When I use TDD in practice, I commonly shift between these two modes of implementation. » (p. 23)

Quand tout va bien : enchaîner les Obvious Implementation en lançant les tests sans arrêt, « to ensure that what's obvious to me is still obvious to the computer ». Dès qu'une barre rouge inattendue apparaît : « I back up, shift to faking implementations, and refactor to the right code. When my confidence is back, I go back to obvious implementations » (p. 23).

### Le statut personnel de Triangulate

> « Triangulation feels funny to me. I only use it when I am completely unsure of how to refactor. If I can see how to eliminate duplication between code and tests and create the general solution, I just do it. Why would I need to write another test to give me permission to write what I probably could have written the first time? » (p. 25)

Mais : « when the design thoughts just aren't coming, triangulation gives you a chance to think about the problem from a slightly different direction » (p. 25).

### Le garde-fou d'Obvious Implementation

> « Keep track of how often you get surprised by red bars using Obvious Implementation. You want to maintain that red/green/refactor rhythm. Obvious Implementation is second gear. Be prepared to downshift if your brain starts writing checks your fingers can't cash. » (p. 104)

## 6. La taille des pas

C'est la question que le livre refuse de trancher par un chiffre.

### « Am I recommending that you actually work this way? No. »

> « **Am I recommending that you actually work this way? No. I'm recommending that you be able to work this way.** What I actually did just now was I worked in larger steps and made a stupid mistake half way through. I unwound a minute's worth of changes, shifted to a lower gear, and did it over with little steps. » (p. 42)

> « This is the kind of tuning you will be doing constantly with TDD. Are the teeny-tiny steps feeling restrictive? Take bigger steps. Are you feeling a little unsure? Take smaller steps. **TDD is a steering process—a little this way, a little that way. There is not right step size, now and forever.** » (p. 43 ; la coquille « There is not right step size » est dans le texte)

### La règle du « un cran au-dessus »

> « Do these steps seem too small to you? Remember, TDD is not about taking teensy tiny steps, it's about being able to take teensy tiny steps. Would I code day-to-day with steps this small? No. But when things get the least bit weird, I'm glad I can. » (p. 20)

### Le critère de choix du prochain test

> « find a test that will teach you something but which you have confidence you can make work » (p. 87)

Si ce test passe mais que le suivant bloque : « consider backing up two steps » (p. 87).

### Le signal de pas trop gros

Le **Child Test** (p. 111) : quand un test s'avère trop gros, écrire un test plus petit qui représente la partie cassée, le faire passer, puis réintroduire le grand test. Justification : « The red/green/refactor rhythm is so important for continuous success that when you are at risk of losing it, it is worth extra effort to maintain it. Even ten minutes with a red bar gives me the willies. »

## 7. Le coût, énoncé sans détour

> « You will likely end up with about the same number of lines of test code as model code when TDDing. For TDD to make economic sense, either you will have to be able to write twice as many lines per day as before, or write half as many lines for the same functionality. You'll have to measure and see what effect TDD has on your own practice. Be sure to factor debugging, integrating, and explaining time into your metrics, though. » (p. 68)

Mesures du livre (p. 73-75) :

- **125 appuis sur « Run »** pendant l'écriture de l'exemple Money ; environ **une exécution par minute** pendant les phases de programmation.
- **Une seule surprise** sur toute la période, et c'était « a refactoring done in haste ».
- Ratio lignes de test / lignes de modèle ≈ **1** (tableau p. 73-74, avec la mention « Replace these with the real numbers » : les valeurs absolues ne sont pas fiables, les ratios sont instructifs).
- Complexité cyclomatique des tests = **1** : « there are no branches or loops in test code ».
- Le nombre de changements par refactoring a une **« fat tail »** : quelques refactorings demandent beaucoup plus d'étapes que la médiane.

## 8. Les règles dures, rassemblées

1. Aucun code de production sans test rouge préalable (p. 9, p. 14).
2. Éliminer la duplication avant de passer au test suivant (p. 20, p. 55).
3. Ne pas changer du code de modèle sur une barre rouge ; revenir au vert, écrire le test manquant, refaire (p. 46-47).
4. Un test doit être **concret, déterministe, automatisé** ; sinon TDD ne s'applique pas (p. 11, p. 76).
5. Ne pas généraliser sans un test qui l'exige (p. 88).
6. Ne pas commenter ni désactiver un test pour faire passer la suite (p. 116).
7. Un test qui passe parfois est pire qu'aucun test : il donne de l'information négative (p. 76).
8. En solo, on peut laisser le dernier test cassé pour reprendre le fil ; en équipe, on ne checke qu'avec tous les tests verts (p. 115-116).
9. Si un test devient une charge parce que la structure qu'il vérifie n'existe plus, le supprimer (p. 49) — mais seulement après avoir constaté qu'on ne perd pas de confiance (p. 38).
10. Le compilateur est une liste de tâches : suivre ses erreurs pour propager un changement (p. 66, p. 127).
