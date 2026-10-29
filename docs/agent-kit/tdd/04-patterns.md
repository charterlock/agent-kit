# Catalogue des patterns TDD

Section III du livre (p. 95-128). Beck la présente comme un recueil de **« greatest hits »**, pas comme un catalogue exhaustif :

> « Some of the patterns are TDD tricks, some are design patterns, and some are refactorings. » (p. 95)

Format invariant : **nom**, une ligne de définition posée comme réponse à une question, puis développement. Les patterns sont classés ici par **usage**, pas par ordre du livre.

**Avertissement de fidélité.** Plusieurs entrées du manuscrit n'ont **aucun corps de texte** : `Command`, `Template Method`, `Composite`, `Pluggable Object`, `Imposter` (p. 121-123), `Extract Method`, `Inline Method`, `Extract Interface`, `Move Method` (p. 126), et `Pluggable Selector` n'apparaît nulle part hors des mentions du chapitre xUnit. Ces entrées sont marquées `[texte illisible]` et ne sont **pas** documentées par extrapolation.

## Table de décision — quel pattern maintenant ?

| Situation | Pattern | Fichier / section |
|---|---|---|
| Je commence une fonctionnalité | **Test List**, puis **Starter Test** | ci-dessous |
| Je ne sais pas quel test prendre ensuite | **One Step Test** | ci-dessous |
| Mon test est trop gros et je perds le vert | **Child Test** | ci-dessous |
| Je ne sais pas comment implémenter | **Fake It** | ci-dessous |
| Le design n'est pas clair, j'ai besoin de deux exemples | **Triangulate** | ci-dessous |
| L'implémentation est évidente | **Obvious Implementation** | ci-dessous |
| Je dois gérer une collection | **One to Many** | ci-dessous |
| Je dépends d'une base, d'un service, d'une horloge | **Mock Object** | ci-dessous |
| Je veux vérifier qu'un objet **parle** à un autre | **Self Shunt** | ci-dessous |
| Je veux vérifier l'**ordre** des appels | **Log String** | ci-dessous |
| Je dois tester un chemin d'erreur rare | **Crash Test Dummy** | ci-dessous |
| Un défaut est signalé | **Regression Test** | ci-dessous |
| Une idée me distrait | **Another Test** | ci-dessous |
| Je suis bloqué ou fatigué | **Break**, puis **Do Over** | ci-dessous |
| Ma session se termine | **Broken Test** (solo) / **Clean Check-in** (équipe) | ci-dessous |
| Deux morceaux de code se ressemblent | **Reconcile Differences** | ci-dessous |
| Je dois changer une partie d'une méthode | **Isolate Change** | ci-dessous |
| Je change de représentation de données | **Migrate Data** | ci-dessous |
| Une méthode a trop de paramètres et de variables locales | **Method Object** | ci-dessous |
| Un paramètre traverse plusieurs méthodes | **Method Parameter to Constructor Parameter** | ci-dessous |

---

# A. Patterns de test

## Test (p. 96-97)

> « **How do you test your software? Write an automated test.** »

« No programmers release even the tiniest change without testing, except the very confident and the very sloppy. » La distinction posée est celle entre **tester un changement** et **avoir des tests**.

**Diagrammes d'influence** (voir `05-mastering-and-limits.md`) : la boucle vicieuse est Stress →(négatif) Testing →(négatif) Errors →(positif) Stress. La sortie de boucle consiste à remplacer « testing » par « **automated testing** » : Stress →(positif) Automated Testing →(négatif) Errors.

> « The second picture isn't guaranteed. If the stress level rises high enough, it breaks down. However, with the automated tests you have a chance to choose your level of fear. » (p. 97)

## Isolated Test (p. 97)

> « **How should the running of tests affect each other? Not at all.** »

Récit d'origine : des tests GUI par enregistrement/rejeu de frappes, exécutés la nuit, avec « a neat stack of paper on my chair » le matin. Bon jour : une feuille « nothing broke ». Mauvais jour : une feuille par test cassé. « I began to dread days when I saw a pile of paper on my chair. »

Deux leçons :

1. Rendre les tests **si rapides** qu'on les lance soi-même, souvent.
2. Une pile de papier ne signifiait pas beaucoup de problèmes : **un seul test cassé tôt** laissait le système dans un état imprévisible pour le suivant.

Contournement essayé et **abandonné** : redémarrer le système entre chaque test — trop long.

> « tests should be able to ignore each other completely. If I had one test broken, I wanted one problem. If I had two tests broken, I wanted two problems. » (p. 97)

**Conséquences de l'isolation** :

- **Order independence** : on peut prendre un sous-ensemble de tests.
- **Effort de conception** : « you have to work, sometimes work hard, to break your problem into little **orthogonal dimensions**, so setting up the environment for each test is easy and quick. »
- **Bénéfice de design** : « Isolating tests encourages you to compose solutions out of many highly cohesive, loosely coupled objects. I always heard this was a good idea… but I never knew exactly how to regularly achieve high cohesion and loose coupling until I started writing isolated tests. » (p. 97)

## Test List (p. 97-98)

> « **What should you test? Before you begin, write a list of all the tests you know you will have to write.** »

Principe : « never take a step forward unless we know where our foot is going to land ».

**Boucle vicieuse de la mémoire** : garder la liste en tête → plus d'expérience → plus de choses à faire → moins d'attention → moins accompli → plus de choses à faire. « Just ignoring random items on the list and programming at whim did not appear to work to break this cycle. »

**Pratique réelle** : une feuille à côté de l'ordinateur pour les prochaines heures, une liste à plus long terme épinglée au mur. Chaque nouvel item est arbitré consciemment : liste **now**, liste **later**, ou « doesn't really need to be done at all ».

**Contenu en trois passes** (p. 98) :

1. « examples of **every operation** that you know you need to implement » ;
2. « for those operations that don't already exist, put the **null version** of that operation » ;
3. « list all the **refactorings** that you think you will have to do to have clean code at the end of this session ».

**Pourquoi ne pas simplement implémenter au fil de l'eau** :

- chaque test implémenté est « **a bit of inertia** » au moment de refactorer ;
- avec dix tests cassés, « you are a long way from the green bar ».

**Analogie décisive** : les alpinistes prudents gardent « three out of your four hands and feet attached at any one time ». « The extreme form of TDD, where you are **never more than one change away from a green bar**, is like that three out of four rule. »

**Vie de la liste** : l'implémentation suggère de nouveaux tests → on les note. Idem pour les refactorings : « "This is getting ugly." "<sigh> Put it on the list. We'll get to it before we check in." » En fin de session, ce qui reste doit être traité.

> « I can't recall ever moving a test case to the "later" list. If I can think of a test that might not work, nothing is more important than getting it to work. » (p. 98)

## Test-First (p. 98-99)

> « **When should you write your tests? Before you write the code that is to be tested.** »

Affirmation abrupte : « **You won't test after.** » Deux besoins non développés : « You need a way to think about design / You need a method for scope control ».

Diagramme « habituel » : Stress →(négatif) testing →(négatif) Stress. « The more stress you feel, the less likely you are to test enough. When you know you haven't tested enough, you add to your stress. Positive feedback loop. »

Inversion : avec la règle « always test first », le diagramme devient un **cercle vertueux**. Réserve honnête : « There are lots of other elements feeding into stress, however, so the tests must live in other virtuous cycles or they will be abandoned when stress increases enough. » (p. 99)

## Assert First (p. 99-100)

> « **When should you write the asserts? Try writing them first.** »

Auto-similarité en trois niveaux :

- « Where should you start building a system? With the **stories** that you will be able to tell about the system when it is done. »
- « Where should you start writing a bit of functionality? With the **tests** that will run when it is done. »
- « Where should you start writing a test? With the **asserts** that will pass when it is done. »

Origine : **Jim Newkirk**. Effet « a powerful **simplifying** effect ». Un test résout plusieurs problèmes à la fois :

- Où va la fonctionnalité ?
- Quels noms ?
- Comment vérifier la bonne réponse ?
- **Quelle est la bonne réponse ?**
- Quels autres tests ce test suggère-t-il ?

Les deux problèmes **séparables** sont « what is the right answer? » et « how am I going to check? ».

**Exemple du socket** (p. 99-100), construit en remontant depuis l'assertion :

```java
testCompleteTransaction() {
    ...
    assertTrue(reader.isClosed());
    assertEquals("abc", reply.contents());
}
```

Puis `Buffer reply = reader.contents();`, puis `Socket reader = Socket("localhost", defaultPort());`, puis `Server writer = Server(defaultPort(), "abc");` en tête.

> « Now we may have to adjust the names based on actual usage, but we have created the outlines of the test in teensy tiny steps, informing each decision with feedback within seconds. »

## Test Data (p. 100-101)

> « **What data do you use for test-first tests? Use data that makes the tests easy to read and follow.** »

> « You are writing tests to an audience. Don't scatter data values around just to be scattering data values around. If there is a difference in the data, it should be meaningful. If there isn't a conceptual difference between 1 and 2, use 1. »

Garde-fou : « Test Data isn't a license to stop short of full confidence. If your system has to handle multiple inputs, your tests should reflect multiple inputs. »

**Alternative : Realistic Data**, utile dans trois cas :

- tests de systèmes temps réel à partir de **traces d'événements externes** ;
- comparaison avec un système précédent (**Parallel Testing**) ;
- refactoring d'une **simulation** dont on attend exactement les mêmes réponses, « particularly if floating point accuracy may be a problem ».

## Evident Data (p. 101)

> « **How do you represent the intent of the data? Include expected and actual results in the test itself, and try to make their relationship apparent.** »

> « You are writing tests **for a reader, not just the computer**. »

**Exemple du change** : commission de 1,5 %, taux USD→GBP de 2:1, 100 USD → 49,25 GBP.

Version opaque :

```java
bank.addRate("USD", "GBP", STANDARD_RATE);
bank.commission(STANDARD_COMMISSION);
Money result = bank.convert(new Note(100, "USD"), "GBP");
assertEquals(new Note(49.25, "GBP"), result);
```

Version évidente :

```java
bank.addRate("USD", "GBP", 2);
bank.commission(0.0015);
Money result = bank.convert(new Note(100, "USD"), "GBP");
assertEquals(new Note(100 / 2 * (1 - 0.0015), "GBP"), result);
```

> « **Draw lines from the source data to the assertion data.** » (p. 101)

**Effet secondaire bénéfique** : « it makes programming easier. Once we've written the expression in the assertion, **we know what we need to program**. »

**Question laissée ouverte** : « Evident Data seems to be an exception to the rule that you don't want magic numbers in your code. Why is this? » (p. 101)

---

# B. Stratégies d'implémentation

Cadrage : « TDD is **not** about blindly following a set of rules for how to program. It is about **intelligently choosing the size of your programming steps and the amount of feedback** depending on conditions. The patterns in this section are all ways of **taking small steps forwards**. » (p. 102)

Avertissement : « programmers practicing TDD consistently report that they take smaller and smaller steps over time. Your brain is likely to suffer the same rot if you continue. »

## Fake It ('Til You Make It) (p. 102-103)

> « **What is your first implementation once you have a broken test? Return a constant.** Once you have the test running, gradually transform the constant into an expression using variables. »

Séquence xUnit :

```java
return "1 run, 0 failed"
// →
return "%d run, 0 failed" % self.runCount
// →
return "%d run, %d failed" % (self.runCount, self.failureCount)
```

**Métaphore de l'escalade** : « Fake It is a bit like **driving a piton above your head** when you are climbing a rock. You haven't really gotten there yet (the test is there but the code structure is wrong). However, when you do get there, you know you will be safe. »

**Deux effets** :

- **Psychologique** — « Having a green bar is completely different than not having a green bar. When the bar is green, you know where you stand. »
- **Contrôle du périmètre** — « Starting with one concrete example and generalizing from there prevents you from prematurely confusing yourself with extraneous concerns. »

**Légitimité** : « Does Fake It violate the rule that says you don't write any code that isn't needed? I don't think so, because in the refactoring step you are eliminating duplication of data between the test case and the code. » (p. 102)

**Exemple `MyDate`** (crédité à Dierk König) :

```java
assertEquals(new MyDate("28.2.02"), new MyDate("1.3.02").yesterday());
public MyDate yesterday() { return new MyDate("28.2.02"); }
```

Déplacement de la duplication :

```java
return new MyDate(new MyDate("31.1.02").days() - 1);
return new MyDate(this.days() - 1);
```

> « **Not everyone is convinced by this bit of sophistry**, which is why you can Triangulate, at least until you are sick of it. » (p. 103)

## Triangulate (p. 103-104)

> « **How do you most conservatively drive abstraction with tests? Only abstract when you have two or more examples.** »

```java
public void testSum() { assertEquals(4, plus(2, 2)); }
private int plus(int augend, int addend) { return 4; }
```

Puis second exemple, avec précaution explicite : « We were careful to give **the two parameters different values** in the second example, so we couldn't self-righteously claim we only needed one parameter. »

```java
assertEquals(7, plus(3, 4));
private int plus(int augend, int addend) { return augend + addend; }
```

**Attrait et faille** :

> « Triangulation is attractive because the rules for it seem so clear. The rules for Fake It… seem a bit vague and subject to interpretation. » Mais : « While they seem simple, **the rules for triangulation create an infinite loop**. Once we have the two assertions and we have abstracted the correct implementation for plus, we can delete one of the assertions on the grounds that it is completely redundant with the other. If we do that, however, we can simplify the implementation of plus() to just return a constant, which requires us to add an assertion. » (p. 104)

Usage réel : « I only use triangulation when I'm really, really unsure about the correct abstraction for the calculation. Otherwise I rely on either Obvious Implementation or Fake It. »

## Obvious Implementation (p. 104)

> « **How do you implement simple operations? Just implement them.** »

> « Fake It and Triangulation are teensy-weensy tiny steps. Sometimes **you are sure** you know how to implement an operation. **Go ahead.** »

Garde-fou : « **If I noticed I was getting surprised by red bars, I would go to smaller steps.** »

> « Keep track of how often you get surprised by red bars using Obvious Implementation. You want to maintain that red/green/refactor rhythm. Obvious Implementation is **second gear**. Be prepared to **downshift** if your brain starts writing checks your fingers can't cash. »

## One to Many (p. 104)

> « **How do you implement an operation that works with collections of objects? Implement it without the collections first, then make it work with collections.** »

Le développement est **tronqué** à la p. 104 : « We can start with one: » `[texte illisible]`. L'exemple annoncé (somme d'un tableau) n'est pas dans ce fichier.

---

# C. Patterns de processus

Chapeau : « These patterns are about when you write a test, where you write tests, and when you stop. » (p. 106)

## One Step Test (p. 106)

> « **Pick a test that will teach you something and that you are confident you can implement.** »

Chaque test représente **un** pas. Liste d'exemple : Plus, Minus, Times, Divide, Plus like, Equals, Equals null, Null exchange, Exchange one currency, Exchange two currencies, Cross rate.

> « There is no right answer. » Ce qui est un pas pour Beck est « one tenth of a step » pour un lecteur expérimenté. Le critère est idiosyncrasique : Beck parcourt la liste en pensant « that's obvious, that's obvious, I have no idea, obvious, what was I thinking about with that one, ah, this one I can do » — et implémente celui-là.

Si aucun test ne représente un pas, **en ajouter** qui feraient progresser vers les éléments existants.

**Conséquence sur les métaphores** (p. 106-107) : ni top-down ni bottom-up ne décrivent utilement le processus. La formulation retenue est **known-to-unknown** : on s'appuie sur un savoir et une expérience, et on s'attend à apprendre en cours de route.

## Starter Test (p. 107)

> « **Start by testing a variant of an operation that doesn't do anything.** »

Raisonnement : la première question sur une opération neuve est « Where does it belong? ». Un test « réaliste » fait résoudre plusieurs problèmes à la fois :

- où va l'opération ;
- quelles entrées sont correctes ;
- quelle sortie correspond à ces entrées.

> « Answering these questions will leave you too long without feedback. Red/green/refactor, red/green/refactor. You want that loop to be minutes. »

**Cas du polygon reducer** : entrée = maillage de polygones ; sortie = maillage décrivant la même surface avec moins de polygones. « How can I test-drive this problem since getting a test to work requires reading Ph.D. theses? » Réponse :

- la sortie doit être identique à l'entrée (certaines configurations sont déjà normalisées) ;
- l'entrée doit être aussi petite que possible : un seul polygone, voire une liste vide.

> « Bing! First test is running. »

**Articulation avec One Step Test** : choisir un Starter Test instructif mais dont on est **certain** qu'il passera vite. Si c'est la N-ième implémentation du même genre, prendre un test exigeant « an operation or two ». Si c'est la première fois et que c'est « hairy and complicated », prendre « a little courage pill immediately » — un pas minuscule pour obtenir du vert tout de suite.

## Explanation Test (p. 108)

> « **Ask for and give explanations in terms of tests.** »

Être seul à faire du TDD est frustrant ; avec le temps, moins de problèmes d'intégration et de défauts dans le code testé, des designs plus simples.

> « Beware the enthusiasm of the newly converted. Nothing will stop the spread of TDD faster than pushing it in people's faces. »

Deux gestes :

- **demander** : « Let me see if I understand what you're saying. For example, if I have a Foo like this and a Bar like that then the answer should be 76? »
- **donner** : décrire l'existant par un cas, puis le comportement souhaité par un autre.

Applicable à un niveau supérieur : convertir un diagramme de séquence, avec permission, en un cas de test contenant tous les objets et messages extérieurement visibles.

## Another Test (p. 108)

> « **When a tangential idea arises, add a test to the list and go back to the topic.** »

La digression peut être une méthode de découverte, mais le plus souvent elle est une **fuite** : « Retreating to hummingbird conversation is a way of avoiding work (and maybe the fear that goes along with it.) »

Règle : les idées neuves sont accueillies « with respect, but not allowed to divert my attention » ; on les écrit sur la liste et on reprend.

## Regression Test (p. 108-109)

> « **Write the smallest possible test that fails, and that once it runs, the defect will be repaired.** »

Les tests de régression sont ceux que, « with perfect foreknowledge, you would have written when coding originally ». À chaque test de régression, se demander comment on aurait pu savoir l'écrire dès le départ.

Deux niveaux de valeur :

- au niveau application, le test donne aux utilisateurs un moyen de parler concrètement de ce qui ne va pas ;
- au niveau fin, il améliore **votre** pratique : le rapport parle d'un « bizarre large negative number » → la leçon est de penser au dépassement d'entier dès la Test List.

Coût : « You may have to refactor the system before you can easily isolate the defect. » Le défaut est alors un message du système : « You aren't quite done designing me yet. »

## Break (p. 109-110)

> « **Take a break.** »

> « Take a drink, take a walk, take a nap. Wash your hands clean of your emotional commitment to the decisions you just made and the characters you typed. »

Souvent la distance suffit : l'idée arrive (« I haven't tried it with the parameters reversed! ») — prendre la pause quand même.

**Shower Methodology** (Dave Ungar) : « If you know what to type, type. If you don't know what to type, take a shower. » Beck : beaucoup d'équipes seraient « happier, more productive, and smell a whole lot better ».

**Boucle de rétroaction positive** : « Fatigue negatively affects judgement which negatively affects fatigue. » On en sort par un élément extérieur, à quatre échelles : bouteille d'eau (heures), engagements du soir (jour), engagements de week-end (semaine), congés obligatoires (année). Beck cite l'exemple français : deux semaines contiguës ne suffisent pas ; « three weeks, or better four, are necessary for you to be your most effective the rest of the year ».

**Revers assumé** : parfois il faut « press on, push through it ». Mais la culture macho rend le conseil inutile.

## Do Over (p. 110)

> « **Throw away the code and start over.** »

Signes : le code qui allait bien il y a une heure est un désastre, impossible de faire passer le test suivant, vingt tests de plus identifiés.

> « The one time I pressed on regardless, I had to throw away 25 pages of manuscript because it was based on an obviously stupid programming decision. »

Changer de partenaire de pair est un bon déclencheur : le nouveau partenaire, « completely uninvested in the mistakes you've made », peut dire « I'm terribly sorry for being so dense, but what if we started like this… ».

## Cheap Desk, Nice Chair (p. 110-111)

> « **Get a really nice chair, skimping on the rest of the furniture if necessary.** »

> « You can't program well if your back hurts. »

Critique des organisations qui dépensent 100 000 $ par mois pour une équipe et pas 10 000 $ en chaises. Pour le pair programming : dégager le bureau, chaque partenaire assis confortablement quand il pilote. Manfred Lange : machines « cheap/slow/old » pour le mail, « the hottest possible machines for shared development ».

---

# D. Techniques de test

## Child Test (p. 111)

> « **Write a smaller test case that represents the broken part of the bigger test case. Get the smaller test case running. Reintroduce the larger test case.** »

> « The red/green/refactor rhythm is so important for continuous success that when you are at risk of losing it, it is worth extra effort to maintain it. Even ten minutes with a red bar gives me the willies. »

Procédure : apprendre la leçon (« Why was it too big? What could I have done differently that would have made it smaller? How am I feeling right now. »), puis supprimer le test fautif et repartir.

**Aveu** : « Sometimes I don't even bother to delete the offending test. Shhhhh… Do as I say, not as I do. » Beck vit avec deux tests cassés quelques minutes ; il concède que c'est peut-être « a holdover from my bad old test-last-if-ever days ».

## Mock Object (p. 111-112)

> « **Create a fake version of the resource that answers constants.** »

> « There is at least a book's worth of material in Mock Object, but this will serve as an introduction. »

Exemple canonique : la base de données — lente à démarrer, difficile à garder propre, dépendante d'un emplacement réseau si distante, « a fertile source of error in development ».

Forme : `MockDatabase` avec `expectQuery(...)` et `returnResult(new String[] {"Order 2", "Order 3"})`. Si la requête attendue n'arrive pas, exception ; sinon, renvoie un faux résultat construit sur des constantes.

**Quand** : dépendance coûteuse, lente, non déterministe ou éloignée.

**Bénéfices** : performance, fiabilité, **lisibilité**. « You can read the test above from one end to another. » Contre-exemple : une base de test pleine de données réalistes où « when you see that a query should have resulted in 14 replies, you have no idea why 14 is the right answer ».

**Coût 1** : « One of the costs of using mocks is you can't easily store expensive resources in global variables (even if they masquerade as singletons). » Il faut passer la ressource en paramètre partout. Récit : avec Massimo Arnoldi, des taux de change dans une variable globale ; décision un matin de passer l'objet `Exchange` partout ; « we added a parameter to ten or fifteen methods, and cleaned up other aspects of the design along the way ».

**Effet de bord revendiqué** : « Mocks will encourage you down the path of carefully considering the visibility of every object, reducing the coupling in your designs. »

**Coût 2 (risque)** : « what if the mock doesn't behave like the real object? » Atténuation : un jeu de tests du mock, réappliqué au vrai objet quand il est disponible.

## Self Shunt (p. 112-113)

> « **Have the object under test communicate with the test case instead of with the object it expects.** »

Contexte : mise à jour dynamique de la barre verte ; un objet branché sur le `TestResult` serait notifié (test lancé, échec, début/fin de suite).

Première version : une classe `ResultListener` avec un compteur, puis un test qui crée le listener, l'attache, lance un test et vérifie `1 == listener.count`.

Version Self Shunt : le cas de test **est** le listener (`result.addListener(self)`, `self.count`, plus une méthode `startTest` sur la classe de test).

**Bénéfice** : lisibilité et **symétrie**. « The count was 0, and then it was 1. How did it get to be 1? Someone must have called startTest(). » Dans la première version, le 0 est posé dans une classe et le 1 attendu dans une autre.

**Coût / condition** : « Self Shunt may require that you use Extract Interface to get an interface to implement. » Observation : « interfaces extracted for shunts tend to get their third and subsequent implementations soon thereafter ».

**Coût en typage statique** : en Java, il faut implémenter **toutes** les opérations de l'interface, même vides, d'où l'intérêt d'interfaces étroites ; en typage optimiste, seules les opérations utilisées sont nécessaires.

## Log String (p. 114)

> « **Keep a log in a string, and append to the string when a message is called.** »

Beck relativise : « This is just a handy little trick, hardly worth a pattern of its own, but I like it when the alternative is a bunch of flags getting set. »

Exemple xUnit : `WasRun` journalise dans `self.log` ; l'assertion compare `"setUp testMethod tearDown " == test.log`.

**Quand** : implémentation d'Observer avec notifications ordonnées. Si l'ordre n'importe pas, tenir un **ensemble** de chaînes et comparer des ensembles.

**Combinaison** : fonctionne bien avec Self Shunt.

## Crash Test Dummy (p. 114-115)

> « **Invoke it anyway with a special object that throws an exception instead of doing real work.** »

Prémisse : « Code that isn't tested doesn't work. This seems to be the safe assumption. » Faut-il tester les conditions d'erreur ? « Only if you want them to work. »

Exemple : disque plein. Plutôt que remplir le système de fichiers, simuler. « "Fake it" doesn't sound dignified, does it? We'll simulate it. »

Implémentation : `FullFile extends File` dont `createNewFile()` lance `IOException`. Test : `saveAs(f)` dans un `try`, `fail()` ensuite, `catch (IOException e) {}`.

**Différence avec Mock Object** : « A Crash Test Dummy is like a Mock Object, except you don't need to Mock up the whole object. »

## Broken Test (p. 115)

> « **Leave the last test broken.** »

Source : Richard Gabriel et l'astuce de finir une séance d'écriture **au milieu d'une phrase**. Application : terminer en écrivant un cas de test et en le lançant pour être sûr qu'il **échoue**. Au retour : point de départ évident, marque-page concret, et faire passer ce test est rapide.

> « It doesn't [bother me], I think because I know that the program isn't finished. A broken test doesn't make the program any less finished, it just makes the status of the program manifest. »

## Clean Check-in (p. 116)

> « **Leave all the tests running.** »

Épigraphe : « "Do I contradict myself? Tough." –Bubba Whitman, Walt's stevedore brother » — contradiction assumée avec Broken Test.

En équipe, on ne sait pas ce qui est arrivé au code depuis la dernière fois ; il faut repartir « from a place of confidence and certainty ».

> « **Therefore**, always make sure all the tests are running before you check in your code. »

Le script Ant annoncé est **absent** du fichier, remplacé par « Help!!! ». `[texte illisible]`

Que faire si un test de la suite d'intégration est cassé au moment du check-in ?

- « The simplest rule is to just throw away your work and start over. » Le test cassé prouve qu'on ne savait pas assez pour programmer ce qu'on vient de programmer. Effet secondaire : on checke plus souvent.
- Variante « slightly more libertine » : laisser une chance de corriger, abandonner après quelques minutes.
- Interdit : « commenting out tests to make the suite pass is strictly verboten, and grounds for some serious beer purchasing at that Friday late afternoon's offsite planning meeting. »

---

# E. Using xUnit

## Assertion (p. 116-117)

> « **Write boolean expressions that automate your judgment about whether the code worked.** »

> « If we are going to make the tests fully automated, every bit of human judgment has to be taken out of the evaluation of the results. »

> « **Be specific**—assertNotNull(result) can be satisfied by almost any code. »

**Boîte noire** : exemple d'un `Contract` dont le `Status` vaut `Offered` ou `Running`. Tester `assert(contract.status.class = Running)` teste l'implémentation courante ; si le statut devenait un booléen, le test casserait. Alternative : demander la date de début réelle, qui lève une exception si le statut est `Offered`.

Position assumée : « I'm aware that I am swimming against the tide in insisting that all tests be written using only unprotected protocol. »

> « **Wishing for white box testing is not a testing problem, it is a design problem.** Any time I want to use a variable as a way of checking to see whether code ran correctly or not, I have an opportunity to improve the design. »

Revers : « if the design idea doesn't come, it doesn't come. I'll check the variable, shed a tear, make a note to come back on one of my smarter days, and move on. »

**Messages d'échec** : en JUnit, le message est un **premier** paramètre optionnel. « I know, optional parameters are supposed to come at the end, but we tried it that way and it didn't work. » Certaines équipes imposent un message sur chaque assertion ; « Try it both ways ».

## Fixture (p. 117-118)

> « **Convert the local variables in the tests into instance variables. Override setUp() and initialize those variables.** »

**Compromis explicite**, rédigé comme une note de révision : « Talk about the tradeoff, where you have a bunch of implicit state, so you can't just read the tests in isolation any more. Writing tests is faster, but reading them requires establishing context first. »

**Point « one of the most confusing parts of xUnit »** : la relation classes / instances de `TestCase`. Chaque nouveau type de fixture = une nouvelle sous-classe de `TestCase`. Chaque instance est créée, utilisée une fois, puis jetée. Conséquence : « there is no simple relationship between test classes and model classes ». En pratique, à peu près autant de classes de test que de classes modèles, « but not because for each and every model class you write one and only one test class ».

## External Fixture (p. 118-119)

> « **Override tearDown() and release the resources.** »

Objectif : « the goal of each test is to leave the world in exactly the same state as before it ran ».

Version naïve avec `try/finally` dans chaque test, puis dans la fixture. Trois reproches :

1. « that pesky duplication of the finally clause telling us that we are missing something in the design » ;
2. méthode sujette à erreur — oubli facile ;
3. « three lines of noise in the test ».

Solution : xUnit garantit l'appel de `tearDown()` après la méthode de test, **sauf** si `setUp()` échoue, auquel cas `tearDown()` n'est pas appelé. D'où `setUp` ouvre, `tearDown` ferme.

## Test Method (p. 119)

> « **As a method (whose name begins with "test" by convention.)** »

## Exception Test (p. 119)

> « **Catch expected exceptions and ignore them, failing only if the exception isn't thrown.** »

```java
try { findRate("USD", "GBP"); fail(); }
catch (IllegalArgumentException expected) {}
```

> « Notice that we are careful only to catch the particular exception we expect, so if the wrong kind of exception is thrown, we will also be notified. »

## AllTests (p. 119-120)

> « **Make a suite of all the suites, one for each package and one aggregating the package tests for the whole application.** »

> « This is really a JUnit idiom, and one that is only necessary because the version of JUnit (3.7 at the time of this writing) doesn't support collecting bunches of tests automatically. »

Chaque paquet déclare une classe `AllTests` avec une méthode statique `suite()` renvoyant un `TestSuite`, plus un `main()`.

---

# F. Design patterns

Beck prévient : cette section n'est pas un cours de design patterns.

## Null Object (p. 120-121)

> « **Create an object representing the special case. Give it the same protocol as the regular objects.** »

Exemple `java.io.File.setReadOnly()` : `SecurityManager security = System.getSecurityManager(); if (security != null) { security.checkWrite(path); }`. Beck note **18** endroits dans `java.io.File` où le même test apparaît. « While I appreciate their diligence in making files safe for the world, I'm also a bit nervous. Are they careful to always check for a null? »

Solution : une classe `LaxSecurity` dont `checkWrite(String path)` ne fait rien. `getSecurityManager()` renvoie `security != null ? security : new LaxSecurity()`. Le code client se simplifie.

**Coût, chiffré par Erich Gamma** : lors d'un débat OOPSLA sur JHotDraw, Beck « was ahead on points » jusqu'à ce que Gamma objecte que le Null Object coûtait « around 10 lines of code, for which we would get to eliminate 1 conditional ». « I hate those late round TKOs. »

## Collecting Parameter (p. 121)

> « **Add a parameter to the operation in which the results will be collected.** »

Exemple : `java.io.Externalizable`, dont `void writeExternal(ObjectOutput out)` écrit un objet **et tous les objets qu'il référence**. Le paramètre `ObjectOutput` sert de collecteur.

## Value Object (p. 122-123)

> « **Set their state when they are created and never change it. Operations on the object always return a new object.** »

Contexte : « Objects are wonderful. I can say that here, can't I? » Mais le problème d'**aliasing** : je calcule l'aire d'un `Rectangle`, je prête le rectangle, il est modifié en douce, mon aire est périmée.

Deux issues écartées avec leur coût :

1. toujours copier — « can get expensive in time and space », et ignore les cas où l'on **veut** partager les changements ;
2. Observer — « can make control flows difficult to follow, and the logic for setting up and removing the dependencies gets ugly ».

Troisième issue : supprimer le « change over time ». « There can be no hidden changes to a shared object if there are no changes. »

**Illustration Smalltalk** : `a := 2. b := a. a := a bitAt: 2 put: 1.` donne `a => 6`, `b => 2`. « Because Integers are really values masquerading as objects. »

**Coût** : « every operation has to return a fresh object, leaving the original unchanged. Users have to be aware they are using a Value Object and store the result. » Les allocations peuvent poser des problèmes de performance, à traiter « like all performance problems, when you have realistic data sets, realistic usage patterns, profiling data, and complaints about performance ».

**Quand** : « whenever I have a situation that looks like algebra—geometric shapes being intersected and unioned, unit values where units are carried around with a number, symbolic arithmetic ». Et : « Any time Value Object makes the least sense I try it, because it makes reading and debugging so much easier. »

**Contrainte** : « All Value Objects have to implement equality (and in many languages by implication they have to implement hashing.) »

## Entrées sans corps de texte (p. 121-123)

`Command`, `Template Method`, `Composite`, `Pluggable Object`, `Imposter` : **titres seuls**, contenu absent. `[texte illisible]`

`Pluggable Selector` est mentionné dans le chapitre xUnit (p. 79) mais n'a **pas** d'entrée dans cette section.

---

# G. Refactorings

Chapeau : « There is a brief description of how to accomplish each refactoring in small steps. More importantly, each refactoring discusses why you might want to use it. » (p. 123)

## La redéfinition du refactoring en TDD (p. 123)

> « In TDD we use "refactoring" in an interesting way. Usually, a refactoring cannot change the semantics of the program under any circumstances. In TDD, the circumstances we care about are the tests that are already passing. »

Conséquence : remplacer des constantes par des variables peut être appelé un refactoring, parce que cela ne change pas **l'ensemble des tests qui passent**.

> « The only circumstance under which semantics are preserved may actually be our one test case. Any other test case that was passing would fail. However, we don't have those tests yet, so we don't worry about them. »

**Contrepartie (devoir)** : « This kind of weird "refactoring with respect to tests" places a burden on you to have enough tests that as far as you know, a refactoring with respect to the tests is the same as a refactoring with respect to all possible tests, at least by the time you're done. »

**Interdit explicite** : « It's no excuse to say, "I knew there was a problem, but the tests all passed so I checked the code in." **Write more tests.** »

## Reconcile Differences (p. 123-124)

> « **Gradually bring them closer. Unify them only when they are absolutely identical.** »

Différenciation des refactorings : les faciles sont « obvious » ; d'autres obligent à examiner flux de contrôle et valeurs : « A long chain of reasoning leads you to believe that the change you are about to make won't change any answers. Those are the refactorings that enhance your hairline. »

> « Such a leap of faith refactoring is exactly what we're trying to avoid with our strategy of small steps and concrete feedback. »

**Principe général** : « if you want to make a big change, think about how the last step of the change could be trivial, then work backwards. »

Exemple : pour supprimer plusieurs sous-classes, le dernier pas trivial est qu'une sous-classe soit **vide** ; alors elle est remplaçable par la superclasse. « One by one, empty out the subclasses and, when they are empty, replace references to them by references to the superclass. »

**Note de manuscrit** : l'exemple de code est remplacé par « I'm having trouble finding an example ». `[texte illisible]`

## Isolate Change (p. 124)

> « **First, isolate the part that has to change.** »

> « If you want to be absolutely sure you aren't changing anything accidentally (not that you'll be right always), before you change it, make a place for it. »

Exemple Money : `return new Note(source.amount / rate, currency)` devient `return new Note(source.amount / findRate(), currency)` avec `private int findRate() { return rate; }`.

**Métaphore chirurgicale** : « all of the patient except the part to be operated on is draped ». Beck concède que l'analogie est discutable, mais qu'au moment de l'opération il est content que le chirurgien puisse se concentrer.

**Réversibilité** : si le résultat est trivial, envisager d'inliner et de supprimer. « Don't make these changes automatically, however. Balance the cost of an additional method with the value of having an additional concept explicit in the code. »

**Moyens** : « Extract Method (the most common), Extract Object, and Method Object. »

## Migrate Data (p. 125-126)

> « **Temporarily duplicate the data.** »

**Version interne → externe** :

1. ajouter une variable d'instance au nouveau format ;
2. l'affecter partout où l'ancien format est affecté ;
3. utiliser la nouvelle variable partout où l'ancienne est utilisée ;
4. supprimer l'ancien format ;
5. changer l'interface externe pour refléter le nouveau format.

**Version API d'abord** :

1. ajouter un paramètre au nouveau format ;
2. traduire du nouveau paramètre vers l'ancienne représentation interne ;
3. supprimer l'ancien paramètre ;
4. remplacer les usages de l'ancien format par le nouveau ;
5. supprimer l'ancien format.

**Pourquoi** : « One to Many creates a data migration problem every time. » Exemple : implémenter `TestSuite` en One to Many. On part d'un `self.test` unique. Puis : initialiser `self.tests = []` ; dans `add`, faire à la fois `self.test = test` et `self.tests.append(test)` ; faire boucler `run` sur `self.tests`. « For purposes of the current test cases this is a refactoring (it preserves semantics) because there is only ever one element in the collection. » Enfin supprimer `self.test`.

**Note de manuscrit** : « You can also use stepwise data migration when moving between equivalent formats with different protocols […] Would this make a better example, since the above example is duplicated elsewhere in the text? » — question laissée ouverte.

## Method Object (p. 126-127)

> « **Make an object out of the method.** »

**Comment** :

1. créer un objet avec les mêmes paramètres que la méthode ;
2. faire des variables locales des variables d'instance ;
3. créer une méthode `run()` dont le corps est celui de la méthode d'origine ;
4. dans la méthode d'origine, créer l'objet et invoquer `run()`.

**Pourquoi** :

- préparer l'ajout d'un **nouveau type de logique** : extraire d'abord un Method Object du premier style de calcul, écrire le nouveau style avec ses propres tests à plus petite échelle, puis brancher — « a single step » ;
- simplifier du code qui ne cède pas à Extract Method : trop de variables temporaires et de paramètres, signature si longue que la méthode extraite « doesn't look any better than the original code ». Le Method Object donne « a new namespace in which you can extract methods without having to pass anything ».

## Add Parameter (p. 127)

> « **Adding a parameter to a method.** »

**Comment** :

1. si la méthode est dans une interface, ajouter d'abord le paramètre à l'interface ;
2. « Use the compiler errors to tell you what other code you need to change. »

**Pourquoi** : c'est souvent une **étape d'extension** — le premier cas de test passait sans le paramètre, mais la nouvelle circonstance exige plus d'information. Cela peut aussi faire partie d'une migration de représentation.

## Method Parameter to Constructor Parameter (p. 127-128)

> « **Move a parameter or parameters from a method to the constructor.** »

**Comment** :

1. ajouter un paramètre au constructeur ;
2. ajouter une variable d'instance du même nom ;
3. l'affecter dans le constructeur ;
4. convertir une à une les références au paramètre en `this.parameter` ;
5. quand plus aucune référence ne subsiste, supprimer le paramètre de la méthode et de tous les appelants ;
6. retirer les `this.` devenus superflus ;
7. renommer correctement.

**Pourquoi** : si le même paramètre est passé à plusieurs méthodes du même objet, « you can simplify the API by passing the parameter once (eliminating duplication) ». Réversible si la variable d'instance n'est utilisée que dans une seule méthode.

## Entrées sans corps de texte (p. 126)

`Extract Method`, `Inline Method`, `Extract Interface`, `Move Method` : **titres seuls**. `[texte illisible]`

`Extract Interface` n'est documenté ici que par renvoi depuis Self Shunt (p. 113).

---

# H. Ce que le catalogue ne dit pas

- **Aucune règle de choix définitive entre Fake It, Triangulate et Obvious Implementation.** Beck donne des signaux : surprise fréquente par les rouges → descendre d'un cran ; refactoring invisible → Fake It ; abstraction incertaine → Triangulate.
- **Aucun pattern de test d'intégration**, de contrat, de propriété, ou de bout en bout. Le livre s'arrête aux tests de programmeur.
- **Aucun traitement de la concurrence.** Voir `05-mastering-and-limits.md`.
- **Aucune définition complète des patterns de design** cités : Null Object, Collecting Parameter et Value Object sont traités ; les autres sont renvoyés à la littérature.
