# L'exemple Money — anatomie d'une session TDD

L'exemple Money occupe la première section du livre (p. 15-75). C'est le cœur pédagogique : Beck y programme un modèle multi-devises hérité de Ward Cunningham, en Java, avec JUnit, et **montre les erreurs autant que les réussites**.

**Avertissement de fidélité.** Le manuscrit est bruité : de nombreux tokens sont dupliqués (`public public`, `int int`, `Money Money`). Les extraits de code de ce fichier sont reconstitués sans cette duplication, qui n'est pas du texte de Beck. Les listings p. 105 sont corrompus au point que la graphie exacte est illisible. La rétrospective finale (p. 72) est tronquée après la section *Metaphor*.

## 1. Le problème et la Test List (p. 16)

Un rapport d'instruments financiers : actions, prix, total. En mono-devise, tout s'additionne. En multi-devises :

```
IBM       1000 × 25 USD = 25 000 USD
Novartis   400 × 150 CHF = 60 000 CHF
total                    75 000 USD
```

Plus une table de taux : CHF→USD = 1,5.

La question de Beck n'est pas « quel objet créer ? » mais :

> « what is the set of tests which, when passed, will demonstrate the presence of code we are confident will compute the report correctly? » (p. 16)

Deux comportements en ressortent : **additionner** des montants de deux devises avec conversion, et **multiplier** un montant par un nombre.

### La liste initiale

```
$5 + 10 CHF = $10 if CHF:USD is 2:1
$5 * 2 = $10
```

Rôle de la liste : « to remind us what all we need to do, keep us focused, and tell us when we are finished » (p. 16).

### Le choix du premier test

> « What object do we need first? Trick question. We don't start with objects, we start with tests (I keep having to remind myself of this, so I will pretend you are as dense as I am). » (p. 16)

Le premier item est trop gros. « Start small or not at all. » On prend la multiplication.

**Ce que ce choix enseigne** : la Test List n'est pas un plan d'implémentation, c'est une file d'attente de comportements. On la parcourt jusqu'à trouver un item qu'on est **sûr** de pouvoir faire passer.

## 2. Le premier test, et le Fake It (p. 17-21)

### Écrire le test comme on voudrait que l'API soit

```java
public void testMultiplication() {
    Dollar five = new Dollar(5);
    five.times(2);
    assertEquals(10, five.amount);
}
```

> « When we write a test, we imagine the perfect interface for our operation. We are telling ourselves a story about how the operation will look from the outside. Our story won't always come true, but better to start from the best possible API and work backwards than to make things complicated, ugly, and "realistic" from the get go. » (p. 17)

Trois odeurs sont immédiatement notées au lieu d'être corrigées : champ public, effet de bord, entier pour un montant. Elles entrent dans la liste :

```
Make "amount" private
Dollar side-effects?
Money rounding?
```

**Règle de méthode** : une odeur constatée pendant qu'on écrit un test se **note**, elle ne se corrige pas dans la foulée. La liste est le mécanisme qui permet de ne pas perdre le fil.

### Faire compiler avec des stubs

Le test ne compile pas : quatre erreurs (classe, constructeur, méthode, champ). Beck les traite une par une, « I always search for some numerical measure of progress », en ne faisant que le minimum :

```java
class Dollar
Dollar(int amount) { }
void times(int multiplier) { }
int amount;
```

### Le rouge, puis le Fake It

Barre rouge : attendu 10, obtenu 0.

> « No, no. Failure is progress. Now we have a concrete measure of failure. » (p. 18)

Le problème est reformulé : non plus « give me multi-currency », mais « make this test work, and then make the rest of the tests work ». « Much simpler. Much smaller scope for fear. »

Puis l'implémentation la plus petite possible :

```java
int amount = 10;
```

> « the goal right now is not to get the perfect answer, the goal is to pass the test. We'll make our sacrifice at the altar of truth and beauty later. » (p. 18)

### Pourquoi ce n'est pas fini

> « Oh joy, oh rapture! Not so fast, hacker boy (or girl). The cycle isn't complete. There are very few inputs in the world that will cause such a limited, such a smelly, such a naïve implementation to pass. We need to generalize before we move on. » (p. 19)

### Où est la duplication ?

Elle est entre **les données du test et celles du code** : le `10` vient d'un `5 * 2` fait de tête.

> « That "10" had to come from somewhere. » (p. 20)

Aucun pas unique ne supprime le 5 et le 2. Beck déplace l'affectation du constructeur vers `times()` :

```java
int amount;
void times(int multiplier) { amount = 5 * 2; }
```

Le test reste vert. Puis il récupère le 5 en le stockant dans le constructeur (`this.amount = amount`), ce qui permet `amount = amount * 2`, puis la substitution du paramètre à la constante (`amount = amount * multiplier`), puis `amount *= multiplier`.

**La leçon du chapitre n'est pas « fake it »** : c'est que le Fake It est un **point de départ pour éliminer une duplication de données**, pas une fin. La séquence complète est : constante → constante nommée → variable → paramètre.

### Dependency and Duplication (sidebar p. 19-20)

Voir `01-rules-and-rhythm.md` § 4. À retenir ici : l'implémentation `amount = 10` crée une **dépendance** entre le test et le code. Le but du refactoring est de rendre possible l'écriture d'un **second** test sans modifier le code.

## 3. Degenerate Objects — traduire un dégoût en test (p. 22-23)

Beck constate que `times()` modifie le `Dollar`. Il veut pouvoir écrire deux multiplications successives sur le même objet. Il ne corrige pas le code : il **écrit le test qui exprime le dégoût**.

Nouveau test, avec une nouvelle interface (`times()` retourne un objet) :

```java
Dollar five = new Dollar(5);
Dollar product = five.times(2);
assertEquals(10, product.amount);
product = five.times(3);
assertEquals(15, product.amount);
```

> « Our guesses about the right interface are no more likely to be perfect than our guesses about the right implementation. » (p. 22)

Puis `return null;` — « Now the test compiles, but it doesn't run. Progress! » — puis `return new Dollar(amount * multiplier);`.

### Le passage à Obvious Implementation

Ici Beck tape directement ce qu'il croit juste, « and prayed while the tests ran (short prayers, to be sure, because running the test takes a few milliseconds) » (p. 23).

### Le thème de fond

> « The translation of a feeling (disgust at side effects) into a test (multiply the same Dollar twice) is a common theme of TDD. » (p. 23)

Plus on pratique, plus on sait traduire ses jugements esthétiques en tests. La discussion de design devient alors plus précise : d'abord *si* le système doit se comporter ainsi, ensuite *comment* y parvenir. « We can speculate about truth and beauty all we want over beers, but while we are programming we can leave airy-fairy discussions behind and talk cases. »

## 4. Value Object, égalité, triangulation (p. 24-26)

### Le pattern Value Object

Un `Dollar` doit se comporter comme une valeur : ajouter 1 à un entier ne change pas l'entier d'origine ; toute opération retourne un nouvel objet.

> « the values of the instance variables of the object never change once they have been set in the constructor » (p. 24)

Bénéfice : pas d'**aliasing**. « If I have $5, I am guaranteed that it will always and forever be $5. If someone wants $7, they have to make an entirely new object. »

Deux implications : toute opération retourne un nouvel objet ; il faut implémenter `equals()` — « since one $5 is pretty much as good as another ». `hashCode()` est noté dans la liste, « and get to it when it's a problem » (p. 24).

### Le test d'égalité, avec Fake It

```java
public void testEquality() {
    assertTrue(new Dollar(5).equals(new Dollar(5)));
}
```

Implémentation factice : `return true;`. Commentaire décisif :

> « You and I both know that "true" is really "5 == 5" which is really "amount == 5" which is really "amount == dollar.amount". If I went through these steps, though, I wouldn't be able to demonstrate the third and most conservative implementation strategy, triangulation. » (p. 24)

### Triangulate

> « when we triangulate, we only generalize code when we have two more more examples [sic]. We briefly ignore the duplication between test and model code. When the second example demands a more general solution, then and only then do we generalize. » (p. 25)

Second exemple : `assertFalse(new Dollar(5).equals(new Dollar(6)));` — puis généralisation :

```java
public boolean equals(Object object) {
    Dollar dollar = (Dollar) object;
    return amount == dollar.amount;
}
```

### Le statut de Triangulate

Voir `01` § 5. Deux réserves à conserver : Beck l'utilise **seulement** quand le refactoring n'est pas visible ; et les règles de la triangulation créent une **boucle infinie** (p. 104) : une fois deux assertions écrites et l'abstraction faite, on peut supprimer une assertion comme redondante, ce qui permet de simplifier l'implémentation en constante, ce qui exige de rajouter une assertion.

## 5. Privacy — faire parler le test (p. 27-28)

Le test doit se lire comme une affirmation, pas comme une séquence d'opérations. Beck remplace les comparaisons d'entiers par des comparaisons de `Dollar`, puis **inline** la variable temporaire :

```java
public void testMultiplication() {
    Dollar five = new Dollar(5);
    assertEquals(new Dollar(10), five.times(2));
    assertEquals(new Dollar(15), five.times(3));
}
```

> « This test speaks to us more clearly, as if it were an assertion of truth, not a sequence of operations. » (p. 27)

Conséquence : `Dollar` est la seule classe à utiliser `amount` → `private int amount;`.

### Le risque assumé

> « Notice that we have opened ourselves up to a risk. If the test for equality fails to accurately check that equality is working, the test for multiplication could also fail to accurately check that multiplication is working. » (p. 28)

> « That is a risk you actively manage in TDD. We aren't striving for perfection. By saying everything two ways, as both code and tests, we hope to reduce our defects enough to move forward with confidence. » (p. 28)

## 6. Franc-ly Speaking — le copier-coller assumé (p. 29-31)

Le premier item (`$5 + 10 CHF = $10`) reste trop gros. Prérequis plus petit : `5 CHF * 2 = 10 CHF`. Test copié-édité, puis **code de modèle copié-édité** :

> « Stop. Hold on. I can hear the aesthetically inclined among you sneering and spitting. Copy and paste reuse? The death of abstraction? The killer of clean design? » (p. 29)

Les quatre phases et leur esthétique (p. 29-30) sont énoncées ici. La règle qui sauve le chapitre :

> « Now I'm sure you won't show anyone except your partner your code until you've removed the duplication. » (p. 30)

To-do ajoutée : `Dollar/Franc duplication`, `Common equals`.

## 7. Equality for All, Redux — la migration vers une superclasse (p. 32-34)

Citation de Stegner (*Crossing to Safety*) : un atelier parfaitement rangé où le personnage n'a jamais rien fabriqué. « Preparing has been his life's work. He prepares, then he cleans up. » Le lien : « We have avoided this trap in the last chapter. We actually got a new test case working. However, we sinned mightily so we could do it quickly. Now it is time to clean up. » (p. 32)

### La migration en micro-pas

1. Créer une classe vide `class Money` → tests verts.
2. `class Dollar extends Money` → tests verts.
3. Remonter le champ : `protected int amount;` dans `Money`, suppression dans `Dollar`.
4. Préparer `equals()` au transfert en trois micro-pas, chacun validé : changer le **type** de la variable temporaire, puis le **cast**, puis le **nom** (« To be communicative »).
5. Déplacer `equals()` dans `Money`.

Chaque étape est un changement **qui ne peut pas casser** : « If Dollar extends Money, that can't possibly break anything. […] Can it? No, the tests still all run » (p. 32).

### Les tests manquants

Les tests d'égalité ne couvrent pas Franc/Franc.

> « Our sins in copying code are catching up with us. Before we change the code, we'll write the tests that should have been there in the first place. » (p. 33)

Puis la règle générale : « write the tests you wish you had » / « retroactively test before refactoring » (p. 33).

### La réconciliation

`Franc extends Money`, suppression du champ, puis **reconcile** de `equals()` : type, cast, nom. Les deux implémentations étant identiques, celle de `Franc` est supprimée.

## 8. Apples and Oranges — le smell assumé (p. 35-36)

```java
assertFalse(new Franc(5).equals(new Dollar(5)));
```

Le test échoue : « Dollars are Francs. Before you Swiss shoppers get all excited, let's try to fix the code. » Correctif :

```java
public boolean equals(Object object) {
    Money money = (Money) object;
    return amount == money.amount && getClass().equals(money.getClass());
}
```

> « Using classes like this in model code is a bit smelly. We would like to use a criteria that made sense in the domain of finance, not the domain of Java objects. However, we don't currently have anything like a currency, and this doesn't seem like sufficient reason to introduce one, so this will have to do for the moment. » (p. 35)

To-do ajoutée : `Common times`, `Francs != Dollars`, `Currency?`.

**Leçon** : une solution imparfaite mais **motivée par un test** est préférable à un design prématuré. L'item `Currency?` garde la dette visible.

## 9. Makin' Objects — les factory methods (p. 37-39)

Les deux `times()` sont quasi identiques ; les sous-classes « aren't doing enough work to justify their existence ». Mais :

> « we can't do it with one big step, because that wouldn't make a very effective demonstration of TDD » (p. 37)
> « The next step forward is not obvious. » (p. 37)

### Les pas

1. **Réconcilier les signatures** : les deux `times()` renvoient `Money`.
2. **Factory Method** : `Money.dollar(int)`.
3. **Suivre le compilateur** : `times()` n'est pas défini sur `Money` → rendre `Money` abstraite.
4. **Généraliser la fabrique dans les tests** : plus aucun client ne connaît `Dollar`.
5. **Le test suspect** : `testFrancMultiplication` ne teste rien que le test Dollar ne teste déjà. « If we delete the test, will we lose any confidence in the code? Still a little, so we leave it there. But it's suspicious. » (p. 38)
6. **`Money.franc`** symétrique.

**Critère de suppression d'un test, formulé ici** : la confiance qu'on perdrait en le supprimant. Pas la couverture, pas le nombre d'assertions.

## 10. Times We're Livin' In — le vocabulaire et la devise (p. 40-44)

### Le glissement de vocabulaire

Beck écrit d'abord « How do we want to implement currencies at the moment? » puis se corrige :

> « I blew it, again. Before the ruler comes out, I'll rephrase. How do we want to **test** for currencies at the moment? » (p. 40)

**Règle** : on ne se demande pas *comment implémenter*, on se demande *comment tester*.

### La représentation minimale

Des objets devise sophistiqués avec flyweight factories sont évoqués, puis écartés : « However, for the moment Strings will do. »

```java
public void testCurrency() {
    assertEquals("USD", Money.dollar(1).currency());
    assertEquals("CHF", Money.franc(1).currency());
}
```

### Le refactoring en petits pas

Stocker la devise dans un champ → push up dans `Money` → déplacer les constantes vers les fabriques → corriger l'appel direct de `Franc.times()` à la fabrique.

### La règle sur les interruptions

> « The dogmatic answer is that we'll wait, not interrupting what we're doing. The answer in my practice is that I will entertain a brief interruption, but only a brief one, and I will never interrupt an interruption (rule thanks to Jim Coplien). » (p. 42)

### La taille des pas, encore

> « What I actually did just now was I worked in larger steps and made a stupid mistake half way through. I unwound a minute's worth of changes, shifted to a lower gear, and did it over with little steps. » (p. 42)

> « TDD is a steering process—a little this way, a little that way. » (p. 43)

## 11. The Root of all Evil — revenir en arrière pour avancer (p. 45-50)

Objectif : une seule classe `Money`.

### La manœuvre de régression volontaire

Les deux `times()` ne peuvent pas être rendus identiques directement.

> « Sometimes you have to go backwards to go forwards, a little like a Rubik's Cube. » (p. 45)

Beck **inline** les factory methods qu'il vient d'introduire (« I know, I know, we just called the factory method for the first time just one chapter ago. Frustrating, isn't it? »), puis remplace les constantes par des variables. Les deux corps deviennent identiques.

**Leçon** : un refactoring peut défaire un refactoring précédent. Ce n'est pas une erreur de trajectoire, c'est la trajectoire.

### L'expérience plutôt que le raisonnement

> « We could carefully reason about this given our knowledge of the system. However, we have clean code and we have tests that give us confidence. Rather than apply minutes of suspect reasoning, we can just ask the computer by making the change and running the tests. In teaching TDD I see this situation all the time—excellent programmers spending 5-10 minutes reasoning about a question that can be answered by the computer in 15 seconds. » (p. 45)

> « Sometimes you should just ask the computer. » (p. 46)

### Le `toString()` sans test

Pour lire le message d'échec, Beck ajoute `toString()` sans test :

> « Whoa! Code without a test? Can you do that? We could certainly have written a test for toString() before we coded it. However: • We are about to see the results on the screen • Since toString() is only used for debug output, the risk of it failing is low • We already have a red bar, and we'd prefer not to write a test when we have a red bar. Exception noted. » (p. 46)

### La barre rouge inattendue et le retour au vert

Le message `expected:<10 CHF> but was:<10 CHF>` révèle que `equals()` compare les **classes** au lieu des **devises**.

> « we can't change model code without a test. The conservative course is to back out the change that caused the red bar so we're back to green. Then we can change the test for equals(), fix the implementation, and re-try the original change. » (p. 46)

Séquence effective :

1. **Back out** → vert.
2. **Nouveau test** `testDifferentClassEquality` → rouge.
3. **Correction** : `equals()` compare `currency()`.
4. **Reprise de l'expérience** → vert.
5. **Push up** de `times()`.
6. **Suppression des sous-classes**.
7. **Suppression des tests devenus structurellement obsolètes** : `testDifferentClassEquality` (« a test to ensure that the system works if there is a Franc class is a burden, not a help », p. 49), `testFrancMultiplication`, deux assertions de `testEquality`.

**Leçon de revue** : un test peut devenir nuisible quand la structure qu'il protège n'existe plus. Le supprimer est un acte de design, pas une perte de couverture.

## 12. Addition, Finally — les métaphores (p. 51-54)

### Le petit test d'abord

Le scénario complet est trop gros ; Beck écrit `$5 + $5 = $10` :

```java
public void testSimpleAddition() {
    Money sum = Money.dollar(5).plus(Money.dollar(5));
    assertEquals(Money.dollar(10), sum);
}
```

### Accélérer, puis ralentir volontairement

> « We could fake the implementation by just return "Money.dollar(10)", but the implementation seems obvious. » (p. 51)

Puis, sur le **test** cette fois :

> « Having said that I was going to go much faster, I will immediately go much slower, not in getting the tests working, but in writing the test itself. There are times and tests that call for careful thought. » (p. 51)

### Le raisonnement de design

Contrainte dominante : « the most difficult design constraint is that we would like most of the code in the system to be unaware that it is (potentially) dealing with multiple currencies » (p. 51).

Stratégie rejetée : convertir immédiatement tout dans une devise de référence — « this doesn't allow exchange rates to vary easily ».

Stratégie retenue : représenter plusieurs taux, tout en laissant l'arithmétique ressembler à de l'arithmétique.

> « When the object you have doesn't behave like you want, make another object with the same external protocol (an Imposter), but a different implementation. » (p. 51)

Sur l'origine de l'idée :

> « How do you know to think of creating an imposter here? I won't kid you—there is no formula for flashes of design insight. Ward came up with the "trick" a decade ago and I haven't seen it independently duplicated yet, so it must be a pretty tricky trick. TDD can't guarantee that you will have flashes of insight at the right moment. However, confidence-giving tests and carefully factored code give you preparation for insight, and preparation for applying that insight when it comes. » (p. 52)

### Les deux métaphores

- **Wallet** : plusieurs billets de valeurs et devises différentes dans le même portefeuille.
- **Expression** : `($2 + 3 CHF) * 5`. `Money` est la forme atomique, les opérations produisent des `Expression` (dont `Sum`), et le résultat peut être **reduced** en une seule devise via des taux.

« What in the real world applies exchange rates? A bank. » → `Bank`.

Beck note l'incohérence littéraire : « It's a little weird to be mixing the "bank" metaphor and the "expression" metaphor. We'll get the whole story told, and then we'll see what we can do about literary value. » (p. 52)

### Le test construit ligne par ligne

```java
public void testSimpleAddition() {
    Money five = Money.dollar(5);
    Expression sum = five.plus(five);
    Bank bank = new Bank();
    Money reduced = bank.reduce(sum, "USD");
    assertEquals(Money.dollar(10), reduced);
}
```

Chaque concept est ajouté parce que le test en a besoin : `Expression`, `Money.plus()`, `Bank`, `Bank.reduce()` stub.

## 13. Make It — travailler en avant (p. 55-59)

### On ne coche pas tant que la duplication n'est pas éliminée

> « We can't mark our test for $5 + $5 done until we've removed all the duplication. We don't have code duplication, but we do have data duplication. » (p. 55)

Le `10` codé en dur dans la banque est la même donnée que le `5 + 5` du test.

### Travailler en avant

> « Before when we've had a fake implementation, it's been obvious how to work backwards to the real implementation. It's just been a matter of replacing constants with variables. This time, though, it's not obvious to me how to work backwards. So, even though it feels a little speculative, we'll work forwards. » (p. 55)

### Le test d'implémentation assumé

`testPlusReturnsSum` vérifie que `five.plus(five)` renvoie un `Sum` dont `augend` et `addend` valent `five`.

> « The test above is not one I would expect to live a long time. It is deeply concerned with the implementation of our operation, not its externally visible behavior. However, if we make it work, we expect we've moved one step closer to our goal. » (p. 55)

**Règle** : un test d'implémentation est une **marche**, pas un contrat. Il doit être supprimé ou remplacé dès que le comportement externe est testable.

### Les paramètres choisis pour casser le fake

`testReduceSum` utilise `3 + 4 = 7`.

> « I carefully chose parameters that would break the existing test. » (p. 56)

**Règle** : un nouveau test doit rendre l'ancien fake **impossible**, sinon il ne force aucune généralisation.

### La laideur temporaire, puis le polymorphisme

```java
if (source instanceof Money) return (Money) source;
```

> « Ugly, ugly, ugly. However, we now have a green bar, and refactoring is possible. Any time you are checking classes explicitly, you should be using polymorphism instead. » (p. 58)

Le refactoring : `reduce(String)` sur `Sum`, puis sur `Money` (`return this;`), puis dans l'interface `Expression`. `Bank.reduce` devient `return source.reduce(to);`.

### La dette de nommage

`Bank.reduce` et `Expression.reduce` portent le même nom avec des paramètres différents. Beck n'a pas de solution satisfaisante en Java positionnel. L'item reste dans la liste (p. 59).

## 14. Change — les taux de change (p. 60-63)

### Le test de conversion

```java
public void testReduceMoneyDifferentCurrency() {
    Bank bank = new Bank();
    bank.addRate("CHF", "USD", 2);
    Money result = bank.reduce(Money.franc(2), "USD");
    assertEquals(Money.dollar(1), result);
}
```

### La laideur, puis le déplacement de responsabilité

Première implémentation : `Money.reduce` connaît le taux.

> « Now, suddenly, Money knows about exchange rates. Yuck. The Bank should be the only place we care about exchange rates. » (p. 60)

Correction : passer `Bank` en paramètre. Ordre des changements : l'appelant, puis l'interface, puis les implémentations. « The methods have to be public because methods in interfaces have to be public (for some excellent reason, I'm sure.) »

### Éliminer le `2` dupliqué

Il faut une table de taux, donc une clé paire de devises. Beck teste d'abord si un tableau Java peut servir de clé :

```java
public void testArrayEquals() {
    assertEquals(new Object[] {"abc"}, new Object[] {"abc"});
}
```

> « Nope. The test fails, so we have to create a real object for the key. » (p. 61)

→ classe privée `Pair` avec `equals()` et `hashCode()`, **sans tests dédiés**, car écrite pendant un refactoring. `hashCode()` renvoie `0` : « "0" is a terrible hash value, but it has the advantage that it's easy to implement and it will get us running quickly » (p. 62).

### La barre rouge imprévue

Le taux USD→USD devrait valoir 1, mais la table ne le contient pas.

> « Since this was a surprise, let's write a test to communicate what we discovered. » (p. 63)

```java
public void testIdentityRate() { assertEquals(1, new Bank().rate("USD", "USD")); }
```

> « Now we have three errors, but we expect them all to be fixed with one change. » (p. 63)

**Règle** : une découverte faite en cours de route se transforme en test, même si le correctif est d'une ligne. Le test documente l'hypothèse.

## 15. Mixed Currencies — la cascade (p. 64-67)

### Le test voulu d'abord

```java
Expression fiveBucks = Money.dollar(5);
Expression tenFrancs = Money.franc(10);
Bank bank = new Bank();
bank.addRate("CHF", "USD", 2);
Money result = bank.reduce(fiveBucks.plus(tenFrancs), "USD");
assertEquals(Money.dollar(10), result);
```

> « This is what we'd like to write. Unfortunately, there are a host of compile errors. When we were generalizing from Money to Expression, we left a lot of loose ends laying around. I was worried about them, but I didn't want to disturb you. It's disturbing time, now. » (p. 64)

### Les deux voies

« We can make it work quickly by writing a more specific test and then generalizing, or we can trust our compiler not to let us make mistakes. » Beck choisit la version spécifique d'abord.

Elle échoue fonctionnellement : **15 USD au lieu de 10**. `Sum.reduce` additionne les `amount` bruts.

```java
int amount = augend.reduce(bank, to).amount + addend.reduce(bank, to).amount;
```

### Généraliser des feuilles vers la racine

> « To avoid the ripple effect, we'll start at the edges and work our way back to the test case. » (p. 65)

1. `Sum.augend` / `Sum.addend` deviennent des `Expression`.
2. `Money.plus(Expression)` et `Money.times()` renvoient `Expression`.
3. `Expression` doit inclure `plus()` et `times()`.
4. Le test passe `tenFrancs` en `Expression` → ça marche encore.
5. Le test passe `fiveBucks` en `Expression` → erreurs en cascade.
6. « Fortunately we have the compiler's to-do list to keep us focused. » (p. 66)

Le compilateur devient la Test List : chaque erreur indique le prochain stub ou la prochaine déclaration à ajouter.

## 16. Abstraction, Finally — ce qu'on livre (p. 68-70)

### `Sum.plus`

```java
Expression sum = new Sum(fiveBucks, tenFrancs).plus(fiveBucks);
```

> « You are writing these tests not just to make your experience of programming more fun and rewarding, but also as a Rosetta Stone for future generations to appreciate your genius. Think, oh, think, of your readers. » (p. 68)

### Le coût du TDD

Voir `01` § 7. C'est ici que Beck l'énonce.

### `Sum.times`

```java
Expression times(int multiplier) {
    return new Sum(augend.times(multiplier), addend.times(multiplier));
}
```

Comme `augend`/`addend` sont des `Expression`, `times()` doit être déclarée dans l'interface **avant** que ça compile, ce qui force la visibilité `public` sur `Sum.times()` et `Money.times()`.

### L'expérience finale, et son échec

```java
public void testPlusSameCurrencyReturnsMoney() {
    Expression sum = Money.dollar(1).plus(Money.dollar(1));
    assertTrue(sum instanceof Money);
}
```

> « This test is a little ugly, because it is testing the guts of the implementation, not the externally visible behavior of the objects. However, it will drive us to make the changes we need to make, and this is only an experiment, after all. » (p. 70)

Verdict : « There is no obvious, clean way […] to check the currency of the argument if and only if it is a Money. The experiment fails, we delete the test (which we didn't like much anyway), and away we go. » (p. 70)

### Le design imparfait qu'on livre

> « Our design can only reflect our understanding. Less than perfect understanding implies a less than perfect design, and there is no such thing as perfect understanding. We still have to ship. » (p. 70)

## 17. La rétrospective (p. 72) — tronquée

Le plan annoncé : *Metaphor*, *JUnit Usage*, *Code Metrics*, *Process*, *Test Quality*. Seule la section *Metaphor* figure dans le fichier, et elle s'interrompt.

> « Then, while I was writing this, I thought of using Expression as the metaphor and the design went in a completely different direction than it has gone before. » (p. 72)

> « I really didn't expect the metaphor to be so powerful. A metaphor should just be a source of names, shouldn't it? Apparently not. » (p. 72)

Généalogie : **vector** (Ward), **MoneySum**, **MoneyBag**, **Wallet**, puis **Expression**. Les quatre premières métaphores impliquent une collection **plate** de `Money` ; `Expression` libère de la fusion des devises dupliquées. « The code came out cleaner and clearer than I've ever seen it before. I'm concerned about the performance of Expressions, but I'm happy to wait until I see some usage statistics before I start optimizing. »

Questions finales, sans réponse : « What if I got to rewrite everything I ever wrote 20 times? Would I keep finding insight and surprise every time? Is there some way to be more mindful as I program so I can squeeze all the insight out of the first three times? The first time? »

## 18. Trajectoire du design, en une table

| Étape | Page | Ce qui est introduit | Ce qui est retiré |
|---|---|---|---|
| Multiplication | 17-21 | `Dollar`, `times()` | la constante `10` |
| Objets dégénérés | 22-23 | `times()` retourne un objet | la mutation en place |
| Égalité | 24-26 | `equals()` | l'identité par référence |
| Privacy | 27-28 | assertion par objets | les champs publics |
| Franc | 29-31 | `Franc` | — |
| Superclasse | 32-34 | `Money` | `Dollar.equals`, `Franc.equals` |
| Devise | 35-36 | `getClass()` (provisoire) | — |
| Factory | 37-39 | `Money.dollar`, `Money.franc` | les `new` dans les tests |
| Champ devise | 40-44 | `currency`, constructeur commun | les constantes dans les sous-classes |
| Classe unique | 45-50 | `Money` concrète | `Dollar`, `Franc` |
| Expression | 51-54 | `Expression`, `Bank`, `Sum` | le calcul scalaire |
| Polymorphisme | 55-59 | `reduce` sur `Expression` | `instanceof`, casts |
| Taux | 60-63 | `Pair`, table de taux | le taux codé dans `Money` |
| Multi-devises | 64-67 | `Expression` partout | les `Money` typés en dur |
| Livraison | 68-70 | `Sum.plus`, `Sum.times` | l'expérience ratée |

## 19. Les impasses et erreurs assumées

| Page | Erreur | Traitement |
|---|---|---|
| 2 | « Deadend in Money. Where, oh where? » | Annoncée, non atteinte dans ce fichier |
| 3 | Deux tests USD→USD et USD→GBP qui l'auraient fait dérailler | Question laissée ouverte : quand ajouter une assertion à un test existant ? |
| 30-31 | Copier-coller du code de modèle | Assumé, avec promesse de nettoyage immédiat |
| 33 | Tests Franc/Franc manquants | Écrits rétroactivement avant refactoring |
| 35 | `getClass()` dans le modèle | Smell reconnu, design supplémentaire refusé faute de motivation |
| 42 | Pas trop grands, erreur au milieu | Déroulés, refaits en plus petits |
| 46 | `toString()` sans test | Exception documentée |
| 46-47 | Expérience lancée sur barre rouge | Retrait, test manquant, reprise |
| 57 | Paramètre `Bank` ajouté par anticipation | « shame, shame on me » |
| 58-63 | Code laid (`instanceof`, casts, `hashCode` = 0) | Toléré sous barre verte, avec note |
| 63 | Barre rouge imprévue (USD→USD) | Test d'isolation |
| 70 | Expérience `testPlusSameCurrencyReturnsMoney` | Supprimée avec le test |
| 70 | Item de nommage `Reduce(Bank, String)` vs `reduce(...)` | Jamais résolu |

## 20. Ce que l'exemple enseigne, en dix règles

1. **Commencer par le test le plus petit qui représente un progrès**, pas par le scénario complet (p. 16).
2. **Écrire le test comme on voudrait que l'API soit** (p. 17).
3. **Noter les odeurs, ne pas les corriger dans la foulée** (p. 17).
4. **Faire compiler avec des stubs**, puis seulement faire échouer pour la bonne raison (p. 17-18).
5. **Fake It est un début, pas une fin** : la constante doit devenir une expression (p. 18-21).
6. **Un nouveau test doit invalider le fake précédent** (p. 56).
7. **Un test peut être une marche d'implémentation** s'il est reconnu comme tel et retiré ensuite (p. 55).
8. **La duplication de données entre test et code est une duplication** (p. 20, p. 55).
9. **Une barre rouge inattendue se traite en revenant au vert, puis en écrivant le test manquant** (p. 46).
10. **Un test qui protège une structure disparue est une charge, pas une aide** (p. 49).
