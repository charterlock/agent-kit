# L'exemple xUnit — écrire l'outil avec lui-même

Deuxième section du livre (p. 76-94). Beck implémente un framework de test en **Python**, en le pilotant par des tests — donc en utilisant le framework qu'il est en train d'écrire. La métaphore annoncée : « performing brain surgery on yourself » ; « It will get weird from time to time » (p. 78).

**Avertissement de fidélité.** Beck annonce qu'il coupe les tâtonnements et les erreurs : « I'll skip all the backtracking and boo-boos » (p. 78). Il en avoue néanmoins deux plus loin : deux redémarrages à zéro sur le bootstrap (p. 81). Les marqueurs `WasRun WasRun`, `W WasRun asRun` sont des annotations de révision, pas du code.

## 1. Ce qu'un test doit être (p. 76-77)

TDD « requires not just any tests, but a special kind of test ». Les onze propriétés exigées, avec leur justification :

| Propriété | Justification du texte |
|---|---|
| **Easy to write for programmers** | « The basic value system of TDDs is that code is king. » La question de fin de journée : combien de fonctionnalité as-tu fait marcher ? |
| **Easy to read for programmers** | « Unsynchronized documentation is scarce. » Un test lisible est une seconde perspective sur le code. |
| **Quick to execute** | « if the tests don't run fast, they won't get written ». Tout outil qui exige de démarrer l'application est « probably doomed before we start ». |
| **Order independent** | Un test cassé ne doit pas entraîner les autres. |
| **Deterministic** | Un test qui passe parfois donne de l'**information négative**. Conséquence : TDD n'est pas adapté aux parties de synchronisation multi-thread. |
| **Piecemeal** | On doit pouvoir écrire les tests quelques-uns à la fois. |
| **Composable** | On doit pouvoir les exécuter dans n'importe quelle combinaison. |
| **Versionable** | La source des tests cohabite avec le code. |
| **A priori** | On doit pouvoir écrire un test **avant** qu'il puisse tourner. |
| **Automatic** | Sans intervention humaine. La boucle qui tue : stress ↑ → erreurs ↑ → stress ↑. L'automatisation casse la boucle. |
| **Helpful when thinking about design** | Un outil qui opère **dans** les concepts du système aide au design ; un outil boîte noire ne peut pas aider à structurer l'intérieur. |

**Éliminations** (p. 77) : les outils GUI, les outils en langage de script et les bricolages sur le source s'éliminent « on one or more counts ». Ils ont leur place dans la panoplie du testeur, mais **ne conviennent pas à TDD**.

### Les cinq décisions de conception de JUnit

1. « Tests are expressed in ordinary source code »
2. « The execution of each test is centered on an instance of a TestCase object »
3. « Each TestCase, before it executes the test, has the opportunity to create an environment for the test, and to destroy that environment when the test finishes »
4. « Groups of tests can be collected together, and their results of running them all will be reported collectively »
5. « We use the language's exception handling mechanism to catch and report errors »

## 2. Le problème d'amorçage (p. 78)

On écrit des cas de test pour tester un framework qui servira à écrire les cas de test. Donc :

> « we will have to verify the operation of the first tiny step **by hand** » (p. 78)

Interface visée : `TestCase("testMethod").run()`.

### Étape 0 — le proto-test manuel

```python
test = WasRun("testMethod")
print test.wasRun
test.testMethod()
print test.wasRun
```

Attendu : `None` puis `1`. Échoue : la classe n'existe pas. Beck commente : « (test-first, test-first) ».

### Étape 1 — la classe vide

```python
class WasRun:
    pass
```

### Étape 2 — l'attribut

```python
class WasRun:
    def __init__(self, name):
        self.wasRun = None
```

Exécution : `None`, puis erreur « `testMethod` n'existe pas ». Commentaire : « (wouldn't it be great if your IDE noticed this, provided you with a stub, and opened up an editor on it? Nah, too useful…) » (p. 79)

### Étape 3 — la méthode vide

```python
def testMethod(self): pass
```

→ `None`, `None`.

### Étape 4 — le corps

```python
def testMethod(self): self.wasRun = 1
```

→ vert. « Now we have a bunch of refactoring to do, but as long as we maintain the green bar, we know we have made progress. » (p. 79)

### Étape 5 — la vraie interface `run()`

```python
def run(self):
    self.testMethod()
```

> « Lots of refactoring has this feel—separating two parts so you can work on them separately. If they go back together when you are finished, fine, if not, you can leave them separate. » (p. 79)

### Étape 6 — l'invocation dynamique

```python
exec "self." + self.name + "()"
```

Pattern : **Pluggable Selector**, avec un avertissement immédiat : « should be used sparingly, and only if there are no reasonable alternatives » (p. 79).

Généralisation formulée comme un pattern de refactoring :

> « take code that works in one instance and generalize it to work in many by replacing constants with variables. Here the constant was hardwired code, not a data value, but the principle is the same. » (p. 79)

Et la justification du test-first : « Test-first makes this work well by giving you running concrete examples from which to generalize, instead of having to generalize purely with reasoning. »

### Étape 7 — la séparation en deux responsabilités

`WasRun` fait deux métiers : mémoriser qu'une méthode a été invoquée, et invoquer dynamiquement. La « mitose » se fait en quatre micro-pas :

1. `class TestCase: pass` ; `class WasRun(TestCase): …`
2. `name` remonte dans `TestCase.__init__` ; `WasRun.__init__` fixe `wasRun` puis appelle `TestCase.__init__(self, name)`.
3. `run()` ne dépend plus que d'attributs de la superclasse → il monte dans `TestCase`. « I'm always looking to put the operations near the data. »
4. « (Between every one of these steps I run the tests to make sure I'm getting the same answer.) »

### Étape 8 — automatiser la vérification

```python
class TestCaseTest(TestCase):
    def testRunning(self):
        test = WasRun("testMethod")
        assert(not test.wasRun)
        test.run()
        assert(test.wasRun)
TestCaseTest("testRunning").run()
```

Lecture rétrospective : « The body of the test is just the print statements turned into assertions, so you could just see what we have done as a complicated form of Extract Method. » (p. 80-81)

### L'aveu central sur la taille des pas

> « I'll let you in on a little secret. I look at the size of the steps in the development above and it looks ridiculous. On the other hand, I tried it with bigger steps, probably six hours in all (I had to spend a lot of time looking up Python stuff), starting from scratch twice, and both times I thought I had the code working when I didn't. This is about the worst possible case for TDD, because we are trying to get over the bootstrap step. However, the promise stands—you can work absolutely confidently in little tiny steps and go fast as a result. » (p. 81)

Nuance de maîtrise : « Once you've mastered TDD, you will be able to work in much bigger leaps of functionality between test cases. However, to master TDD you need to be able to work in such tiny steps when they are called for. »

Bilan en quatre puces (p. 81) :

- « After a couple of **hubris-fueled false starts**, figured out how to begin with a tiny little step »
- « Implemented functionality **hardwired**, then made it more general by **replacing constants with variables** »
- « Used **Pluggable Adaptor**, which we promise not to use again for four months, minimum, because it makes code hard to statically analyze »
- « **Bootstrapped** our testing framework, all in tiny steps »

**Incohérence du manuscrit** : le texte dit « Pluggable Adaptor » p. 81 alors qu'il dit « Pluggable Selector » p. 79. Les deux termes ne sont pas équivalents ; ne pas les fusionner.

## 3. Set the Table — fixture, setUp, tearDown (p. 82-86)

### Le pattern en trois temps

> « 1. Create some objects / 2. Stimulate them / 3. Check the results » (p. 82)

Exemple : deux objets, somme attendue 5, différence −1, produit 6. La stimulation et les attentes sont uniques ; **« the 2 and the 3 don't change »**.

### Le conflit de contraintes

- **Performance** : créer les objets (la **fixture**) une fois et enchaîner beaucoup de tests.
- **Isolation** : que le succès ou l'échec d'un test soit indifférent aux autres.

### Test coupling — deux effets

1. L'effet évident : casser un test fait échouer les dix suivants alors que le code est correct.
2. L'effet « subtle really nasty » : **l'ordre compte**. A avant B → tout passe ; B avant A → A échoue. Pire : le code exercé par B est faux, mais A passé en premier **masque** le défaut.

> « Test coupling—don't go there. » (p. 82)

Hypothèse de travail : rendre la création d'objets assez rapide pour **recréer la fixture à chaque test**.

### `testSetUp`

```python
def testSetUp(self):
    test = WasRun("testMethod")
    test.run()
    assert(test.wasSetUp)
```

`wasSetUp` n'existe pas → on l'ajoute dans `WasRun.setUp`, mais rien ne l'appelle : « Calling setUp is the job of the TestCase ». D'où un `setUp` no-op dans `TestCase` et son appel en tête de `run()`.

Aveu : « That's **two steps** to get a test case running, which is too many in such ticklish circumstances. Perhaps it will work. We'll see. Yes, it does pass. » (p. 83) Puis le défi : « if you want to learn something, try to figure out how we could have gotten the test to pass by changing no more than one method at a time. »

### Simplifications en cascade

- `wasRun = None` déplacé dans `setUp` de `WasRun`.
- `testRunning` allégé. Prix explicite : « Are we willing to give up this much confidence in our code? Only if testSetUp is in place. » → **règle** : « one test can be simple iff another test is in place and running correctly » (p. 83).
- La fixture `WasRun` remonte dans `TestCaseTest.setUp`. Isolation garantie par le fait que « each test method is run in a clean instance of TestCaseTest ».

### tearDown — le besoin reconnu avant la démonstration

Les garbage collectors libèrent les objets, mais un test qui alloue une **ressource externe** dans `setUp()` doit la libérer.

> « Am I violating the "don't code it until you need it" rule? Yes, a little. However, symmetry also cries for a tearDown() to go with setUp(), and I have a cool testing idea in mind I want to show you, so away we go. » (p. 84)

### Des flags au journal

« All those flags are starting to bug me, and they are missing an important aspect of the methods—setUp() is called before the test method is run, and tearDown() afterwards » (p. 84).

Nouvelle stratégie : un **Log String**, concaténé dans l'ordre d'appel.

- `setUp` pose `self.log = "setUp "`.
- `testSetUp` vérifie `assert("setUp " == self.test.log)`.
- `testMethod` ajoute `"testMethod "` → le test casse ; on corrige **l'attendu**, pas le code.
- `testSetUp` couvre désormais les deux tests → `testRunning` supprimé, `testSetUp` renommé **`testTemplateMethod`**.
- `TestCaseTest.setUp` ne sert plus qu'à un seul test → **défaire le hack**.

Doctrine assumée :

> « Doing a refactoring based on a couple of early uses, then having to undo it soon after is fairly common. Some folks wait until they have three or four uses before refactoring because they don't like undoing work. I prefer to spend my thinking cycles on design, so I just reflexively do the refactorings without worrying about whether I will have to undo them immediately. » (p. 85)

### tearDown, test-first

> « Now we are ready to implement tearDown(). **Got you!** We are ready to **test for** tearDown. » (p. 85)

L'assertion devient `assert("setUp testMethod tearDown " == test.log)`. Elle échoue ; le code vient ensuite : `TestCase.run()` enchaîne `result.testStarted()`, `setUp()`, l'exécution dynamique, `tearDown()`.

**Erreur révélatrice** (p. 86) : l'erreur ne survient pas dans `WasRun` mais dans `TestCaseTest`, faute d'un `tearDown()` no-op dans `TestCase`. « This time we got value out of using the same testing framework we are developing. »

## 4. Counting — `TestResult` (p. 87-89)

### L'impasse documentée

Beck voulait garantir l'appel de `tearDown()` même en cas d'exception :

> « if we make a mistake implementing this, we won't be able to see it because we have to catch Exceptions to make the test work (I know, I just tried it, and backed it out.) » (p. 87)

### La règle d'ordre des tests

> « In general, the order of implementing the tests is important. The best general advice I can give on picking the next test is to find a test that will teach you something but which you have confidence you can make work. If you get that test working but get stuck on the next one, consider backing up two steps. » (p. 87)

Souhait d'outillage : des snapshots de l'état du monde à chaque suite verte, pour avancer ou reculer dans le temps.

### `testResult`

```python
def testResult(self):
    test = WasRun("testMethod")
    result = test.run()
    assert("1 run, 0 failed" == result.summary())
```

Première implémentation : `return "1 run, 0 failed"` — **Fake It** pur.

Réalisation progressive :

1. La constante de chaîne devient une **constante symbolique** : `self.runCount = 1`, puis `"%d run, 0 failed" % self.runCount`.
2. `runCount` doit être **compté** : initialisé à 0, incrémenté par `testStarted()`, appelé par `TestCase.run()`.

### Refus d'anticiper

> « We could turn the constant string "0" for the number of failed tests into a variable in the same way… However, **the tests don't demand it**. So, we write another test. » (p. 88)

### `testFailedResult` — mise en échec assumée

```python
def testFailedResult(self):
    test = WasRun("testBrokenMethod")
    result = test.run()
    assert("1 run, 1 failed", result.summary)   # virgule : tuple ; summary sans ()
```

`WasRun.testBrokenMethod` lève une exception. Elle n'est pas attrapée.

> « We'll put this test on the shelf for the moment. » (p. 88)

### `testFailedResultFormatting` — découper le problème

```python
def testFailedResultFormatting(self):
    result = TestResult()
    result.testStarted()
    result.testFailed()
    assert("1 run, 1 failed" == result.summary())
```

Raisonnement :

> « These are the messages we expect to send to the result. If we can get the summary correct, then our problem is reduced to how to get these messages sent. Once they are sent, we expect the whole thing to work. » (p. 89)

Aveu de raccourci : « With the count correct (which I suppose we could have tested for, if we were taking teensy, weensy, tiny steps, but I won't bother, the coffee has kicked in now) ». Le texte nomme ensuite l'attribut `failureCount` alors qu'il a été créé sous le nom `errorCount` : incohérence du manuscrit.

### Le `try/except` et ce qui reste ouvert

`result.testFailed()` est appelé dans le `except` autour de l'exécution dynamique. Subtilité **explicitement laissée ouverte** :

> « if a disaster happens during setUp(), the exception won't be caught. That can't be what we mean—we want our tests to run independently of each other. However, we need another test before we can change the code. » (p. 89)

Test et implémentation « left as an exercise for the reader ». Anecdote : sa fille aînée, formée en TDD comme premier style, « thinks the browser won't work for new code unless there is a test broken ».

## 5. How Suite It Is — `TestSuite` (p. 90-93)

### La motivation

Quatre lignes de `print …run().summary()` répétitives.

> « Duplication is always a bad thing, unless you look at it as motivation to find the missing design element. » (p. 90)

Deux raisons d'implémenter `TestSuite` : composer et exécuter ensemble ; obtenir « a **pure example of Composite**—we want to be able to treat single tests and groups of tests exactly the same from a programmatic perspective ».

### Le test

```python
def testSuite(self):
    suite = TestSuite()
    suite.add(WasRun("testMethod"))
    suite.add(WasRun("testBrokenMethod"))
    result = suite.run()
    assert("2 run, 1 failed" == result.summary())
```

Problème : **un seul `TestResult` doit être partagé** par tous les tests exécutés.

### La contrainte de Composite

> « the collection has to respond to the same messages as the individual items » (p. 90)

Ajouter un paramètre à `TestCase.run()` oblige à l'ajouter à `TestSuite.run()`. Trois alternatives :

| Alternative | Verdict |
|---|---|
| Paramètre par défaut de Python | Rejeté : « the default value is evaluated at compile time, not run time, and we don't want to be reusing the same TestResult » |
| Scinder la méthode en deux | Rejeté par manque de noms : « I can't think of good names for the two parts of the method » |
| Allouer le `TestResult` chez l'appelant | Retenu. « This pattern is called **Collecting Parameter**. » |

Conséquence : `run()` n'a plus de retour explicite, ni dans `TestSuite` ni dans `TestCase`.

### Nettoyage et rouge attendu

Une suite unique agrège les cinq tests, puis un `print result.summary()`.

> « There is substantial duplication here, which we could eliminate if we had a way of constructing a suite automatically given a test class. However, first we have to fix the 4 failing tests (they use the old no-argument run interface). » (p. 91-92)

Les quatre tests sont réécrits avec `result = TestResult()` local et `test.run(result)` ; l'assertion fautive de `testFailedResult` est corrigée en `result.summary()`.

### Factorisation de la fixture

« Notice that now each test allocates a result, exactly the problem solved by setUp() » (p. 92). Le `TestResult` remonte dans `setUp`, au prix assumé d'une **lisibilité légèrement moindre**. Les cinq tests deviennent homogènes (`self.result`).

Note de langage : les `self.` explicites sont « a bit ugly, but that's Python » ; dans un vrai langage objet, `self` serait implicite.

## 6. La rétrospective xUnit (p. 94)

> « If the time comes for you to implement your own testing framework, the above sequence can serve as your guide. **The details of the implementation are not nearly as important as the test cases.** If you can support a set of test cases like the ones above, you can write tests that are **isolated and composeable**, and you will be on your way to being able to develop test-first. »

xUnit est porté dans **plus de 30 langages**. Deux raisons de le réimplémenter :

- **Mastery** — « The spirit of xUnit is simplicity. » Citation de Martin Fowler : « Never in the annals of software engineering was so much owed by so many to so little code. »
- **Exploration** — face à un nouveau langage, « by the time you have implemented the first 8-10 test cases, you will have explored many of the facilities you will be using in daily programming ».

### Failure vs error

Les **failures** sont des échecs d'assertion ; les **errors** sont des exceptions. « assertion failures consistently take much longer to debug » ; la plupart des GUI les présentent différemment, « often with the errors on top » (p. 94).

### L'interface `Test` de JUnit

```java
public interface Test {
  public abstract int countTestCases();
  public abstract void run(TestResult result);
}
```

`TestCase` et `TestSuite` l'implémentent. En typage optimiste, pas besoin de déclarer l'allégeance à une interface : il suffit d'implémenter les opérations. Un `Script` peut implémenter `countTestCases()` renvoyant 1 et `run` notifiant le `TestResult` en cas d'échec, et cohabiter avec les `TestCase` ordinaires.

## 7. Ce que l'exemple xUnit ajoute à la méthode

1. **Les qualités d'un test sont des contraintes de conception** : rapide, isolé, déterministe, automatique, lisible. Un outil qui en sacrifie une est disqualifié (p. 76-77).
2. **On peut se vérifier à la main au tout début**, à condition de le savoir et de le dire (p. 78).
3. **Le hardwired est légitime** : on écrit la fonctionnalité en dur, puis on généralise en remplaçant les constantes par des variables (p. 79).
4. **Une fixture est un compromis** : performance contre lisibilité ; l'isolation n'est pas négociable (p. 82).
5. **Un test peut être simple si un autre test porte la garantie** (p. 83).
6. **Un refactoring peut être fait puis défait** sans que ce soit un échec (p. 85).
7. **Le message d'échec fait partie du test** : le découper en deux moitiés (formatage d'un côté, envoi des messages de l'autre) réduit le problème (p. 89).
8. **Composite se reconnaît à ce que l'élément et la collection répondent aux mêmes messages** (p. 90).
9. **Le Collecting Parameter** évite de dupliquer l'allocation d'un résultat (p. 91).
10. **Les détails d'implémentation d'un framework comptent moins que les cas de test qu'il permet d'écrire** (p. 94).
