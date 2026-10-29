# Le premier exemple — le vidéo-club, pas à pas

Source : chapitre 1 (p. 13-45). C'est le cœur pédagogique du livre : un programme court, un objectif de changement réel, et seize petits pas. Les listings du fichier sont dégradés par l'OCR ; le code ci-dessous est reconstruit à partir de la prose et des mechanics, pas recopié.

---

## 1. Pourquoi commencer par un exemple (p. 13)

« It is with examples that I can see what is going on. With principles it is too easy to make generalizations, too hard to figure out how to apply things » (p. 13).

Dilemme assumé : un gros programme rendrait la description illisible (« even a slightly complicated example runs to more than a hundred pages ») ; un petit donne l'impression que le refactoring ne vaut pas la peine. D'où la demande au lecteur d'imaginer le code comme un fragment d'un système plus vaste : « Frankly it is not worth the effort to do the refactoring that I'm going to show you on a small program like the one I'm going to use. But if the code I'm showing you is part of a larger system, then the refactoring soon becomes important » (p. 13).

---

## 2. Le point de départ (p. 13-16)

Programme : calculer et imprimer un relevé (`statement`) des charges d'un client d'un vidéo-club, avec les points de fidélité. Trois types de films : `REGULAR`, `CHILDRENS`, `NEW_RELEASE`.

| Classe | Rôle | Champs / méthodes |
|---|---|---|
| `Movie` | « just a simple data class » (p. 13) | `_title`, `_priceCode` ; `getPriceCode()`, `setPriceCode(int)`, `getTitle()` |
| `Rental` | une location | `_movie`, `_daysRented` ; `getDaysRented()`, `getMovie()` |
| `Customer` | le client | `_name`, `_rentals` (`Vector`) ; `addRental`, `getName`, `statement()` |

`statement()` fait tout dans une seule boucle : calcul du montant par location (`switch` sur le code de prix), calcul des points, accumulation du total, construction de la chaîne.

Règles tarifaires :

- `REGULAR` : 2, puis 1,5 par jour au-delà de 2 ;
- `NEW_RELEASE` : 3 par jour ;
- `CHILDRENS` : 1,5, puis 1,5 par jour au-delà de 3.

Points : 1 par location, +1 si nouveauté louée plus d'un jour.

### Le diagnostic (p. 16-17)

« I would describe it as not well designed and certainly not object oriented » (p. 16). Nuance immédiate : pour un programme aussi simple, cela n'a pas d'importance — « There's nothing wrong with a quick and dirty simple program ». Mais comme fragment d'un système complexe, le problème est réel : la longue routine en fait trop, et beaucoup de ce qu'elle fait devrait être fait par les autres classes.

Réponse à l'objection esthétique : « The compiler doesn't care whether the code is ugly or clean. But when we change the system, there is a human involved, and humans do care » (p. 16).

### Les deux changements qui motivent tout

1. **Un relevé HTML.** Impossible de réutiliser `statement` : il faudrait écrire une méthode neuve qui en duplique l'essentiel. Quand les règles changeront, il faudra corriger les deux en cohérence. « If you are writing a program that you don't expect to change, then cut and paste is fine. If the program is long lived and likely to change, then cut and paste is a menace » (p. 17).
2. **Une reclassification des films.** Les utilisateurs n'ont pas décidé, mais le changement touchera tarification et points. « As an experienced developer you are sure that whatever scheme users come up with, the only guarantee you're going to have is that they will change it again within six months » (p. 17).

Le programme « may not be broken, but it does hurt » (p. 17).

> **Tip (p. 17)** — « When you find you have to add a feature to a program, and the program's code is not structured in a convenient way to add the feature, first refactor the program to make it easy to add the feature, then add the feature. »

---

## 3. Le premier pas est toujours le même : les tests (p. 17-18)

« Whenever I do refactoring, the first step is always the same. I need to build a solid set of tests for that section of code » (p. 17). Justification : les refactorings évitent la plupart des occasions de bug, mais « I'm still human and still make mistakes ».

Tests construits : quelques clients, des locations de types variés, génération des chaînes et comparaison avec des chaînes de référence vérifiées à la main. Exécution par une seule commande, quelques secondes, souvent.

Point méthodologique : les tests doivent être **self-checking** — soit « OK », soit la liste des lignes qui diffèrent. « It is vital to make tests self-checking. If you don't, you end up spending time hand checking some numbers from the test against some numbers of a desk pad, and that slows you down » (p. 17).

> **Tip (p. 18)** — « Before you start refactoring, check that you have a solid suite of tests. These tests must be self-checking. »

---

## 4. Phase 1 — découper et redistribuer `statement` (p. 18-35)

Objectif : découper `statement` et déplacer les morceaux vers de meilleures classes, afin d'écrire `htmlStatement` avec beaucoup moins de duplication. Convention d'exposé : code avant à gauche, code après à droite, en gras ce qui est extrait ou modifié de façon non évidente (p. 18).

### Pas 1 — `Extract Method` sur le `switch` (p. 18-21)

Premier geste : trouver un « logical clump ». Le `switch` est le candidat évident.

Méthode de sûreté : avant de refactorer, identifier ce qui peut mal tourner. On recense les variables locales et paramètres du fragment :

- `each` : non modifiée → passée en paramètre ;
- `thisAmount` : modifiée → si une seule variable l'est, on peut la **retourner**.

Ici `thisAmount` est initialisée à 0 à chaque tour et n'est plus modifiée après le `switch` : on peut affecter le résultat de l'appel.

Résultat : `statement()` appelle `thisAmount = amountFor(each);`, et `private double amountFor(Rental each)` contient le `switch`.

**Ce que le test révèle (p. 20-21).** « I didn't get off to a very good start—the tests blew up. A couple of the test figures gave me the wrong answer. » Cause : le type de retour avait été écrit `int` au lieu de `double`. « Foolishly I'd made the return type amountFor int instead of double. » Java convertit les `double` en `int` sans se plaindre, en arrondissant.

Leçon : « Here is the essence of the refactoring process illustrated by accident. Because each change is so small, any errors are very easy to find. You don't spend a long time debugging, even if you are as careless as I am » (p. 21).

> **Tip (p. 21)** — « Refactoring changes the programs in small steps. If you make a mistake, it is easy to find the bug. »

Comparaison avec l'outillage : en Smalltalk, le Refactoring Browser fait l'extraction en surlignant le code et en choisissant « Extract Method » dans un menu ; « the tool doesn't make silly mistakes like mine. I'm looking forward to a Java version! » (p. 21).

### Pas 2 — renommer (p. 21-22)

`each` → `aRental`, `thisAmount` → `result`. Compiler et tester.

« Good code should communicate what it is doing clearly, and variable names are a key to clear code. Never be afraid to change the names of things to improve clarity » (p. 22).

> **Tip (p. 22)** — « Any fool can write code that a computer can understand. Good programmers write code that humans can understand. »

Pratique annexe : « I often refactor just when I'm reading some code. That way as I gain understanding about the program, I embed that understanding into the code for later so I don't forget what I learned » (p. 22).

### Pas 3 — `Move Method` vers `Rental` (p. 22-23)

Observation déclenchante : `amountFor` utilise les données de la location mais aucune donnée du client. « This immediately raises my suspicions that the method is on the wrong object. In most cases a method should be on the object whose data it uses, thus the method should be moved to the rental » (p. 23).

Application : copier d'abord le code dans `Rental`, l'adapter à son nouveau foyer (suppression du paramètre, appels directs à `getMovie()` et `getDaysRented()`), compiler. La méthode est renommée `getCharge()` au moment du déplacement.

### Pas 4 — déléguer, remplacer les références, supprimer (p. 23-25)

1. `Customer.amountFor` devient `return aRental.getCharge();` — compiler et tester.
2. Chercher toutes les références à l'ancienne méthode et les remplacer : `thisAmount = each.getCharge();`. Facile ici parce que la méthode vient d'être créée et n'a qu'un point d'appel ; en général il faut chercher dans toutes les classes susceptibles de l'utiliser.
3. Supprimer l'ancienne méthode ; « The compiler should tell me whether I missed anything » ; tester.

Hésitation assumée : « Sometimes I leave the old method to delegate to the new method. This is useful if it is a public method and I don't want to change the interface of the other class » (p. 25).

Report volontaire : « There is certainly some more I would like to do to Rental.getCharge but I will leave it for the moment and return to Customer.statement » (p. 25).

### Pas 5 — `Replace Temp with Query` sur `thisAmount` (p. 26-27)

`thisAmount` est devenu redondant : affecté au résultat de `each.getCharge()`, jamais modifié ensuite. On remplace ses usages par `each.getCharge()`, on compile, on teste.

Motivation générale : les temporaires « cause a lot of parameters to be passed around when they don't have to be », on les perd de vue, et ils sont « particularly insidious in long methods » (p. 27).

Coût assumé : « Of course there is a performance price to pay; here the charge is now calculated twice. But it is easy to optimize that in the rental class, and you can optimize much more effectively when the code is properly factored » (p. 27).

### Pas 6 — extraire puis déplacer les points de fidélité (p. 27-28)

Même schéma : la responsabilité est jugée mieux placée sur la location (« It seems reasonable to put the responsibility on the rental », p. 27).

Analyse des variables : `each` peut être passé en paramètre ; `frequentRenterPoints` a déjà une valeur avant, mais le corps extrait ne la **lit** pas — inutile de la passer, à condition d'utiliser une affectation cumulée (`+=`) au point d'appel.

Séquence : extraction, compilation, test ; puis déplacement, compilation, test — « With refactoring, small steps are the best; that way less tends to go wrong » (p. 28).

Résultat : `frequentRenterPoints += each.getFrequentRenterPoints();` et, dans `Rental` :

```java
int getFrequentRenterPoints() {
  if (getMovie().getPriceCode() == Movie.NEW_RELEASE && getDaysRented() > 1)
    return 2;
  else
    return 1;
}
```

### Pas 7 — supprimer les deux totaux (p. 30-34)

Raisonnement : les temporaires n'ont de sens que dans leur routine et encouragent donc les routines longues ; les deux totaux (`totalAmount`, `frequentRenterPoints`) sont nécessaires aux versions ASCII **et** HTML. Fowler applique `Replace Temp with Query` aux deux, car les requêtes sont accessibles à toute méthode de la classe et « thus encourage a cleaner design without long, complex methods » (p. 30).

1. `totalAmount` → `Customer.getTotalCharge()`.
   Difficulté : « This isn't the simplest case of Replace Temp with Query; totalAmount was assigned to within the loop, so I have to copy the loop into the query method » (p. 31).
2. Compiler et tester, puis même traitement pour `frequentRenterPoints` → `Customer.getTotalFrequentRenterPoints()`.

**Bilan critique (p. 34).**

- La plupart des refactorings réduisent le code ; celui-ci l'**augmente**, parce que Java 1.1 exige beaucoup d'instructions pour une boucle de sommation (« Even a simple summing loop with one line of code per element needs six lines of support around it »).
- Performance : l'ancien code exécutait la boucle une fois, le nouveau trois fois ; une boucle coûteuse « might impair performance ». « Many programmers would not do this refactoring simply for this reason. But note the words if and might » (p. 34). Sans profilage, impossible de savoir. « Don't worry about this while refactoring » : l'optimisation vient après, avec plus d'options.

Bénéfice : les requêtes sont disponibles pour tout code de `Customer`, et peuvent être exposées dans l'interface si le reste du système en a besoin.

### Pas 8 — `htmlStatement` : changer de chapeau (p. 34-35)

« I am now at the point where I take off my refactoring hat and put on my adding function hat » (p. 34).

`htmlStatement()` est écrit en réutilisant `each.getCharge()`, `getTotalCharge()` et `getTotalFrequentRenterPoints()` ; des tests sont ajoutés.

Bénéfice : pas de copier-coller, donc un seul endroit à modifier si les règles changent ; tout autre type de relevé devient rapide à produire. « The refactoring did not take long. I spent most of the time figuring out what the code did, and I would have had to do that anyway » (p. 35).

Reste de duplication assumé : du code est encore copié de la version ASCII, surtout la mise en place de la boucle. D'autres refactorings pourraient nettoyer, par exemple extraire l'en-tête, le pied et la ligne de détail — comme dans `Form Template Method`. Ce chantier n'est **pas** fait ici (p. 35).

---

## 5. Phase 2 — remplacer le conditionnel de prix par du polymorphisme (p. 35-44)

Déclencheur : les utilisateurs s'apprêtent à changer la classification des films. Modifier cela oblige aujourd'hui à entrer dans `getCharge` et `getFrequentRenterPoints` et à toucher le code conditionnel.

Diagnostic d'ouverture : « It is a bad idea to do a switch based on an attribute of another object. If you must use a switch statement, it should be on your own data, not on someone else's » (p. 35).

### Pas 9 — `Move Method` de `getCharge` vers `Movie` (p. 35-36)

Le `switch` porte sur `getMovie().getPriceCode()` : il implique que `getCharge` doit aller sur `Movie`. La méthode devient `double getCharge(int daysRented)` : il faut passer la durée, donnée de la location.

Justification du sens du déplacement, passage décisif :

> « The method effectively uses two pieces of data, the length of the rental and the type of the movie. Why do I prefer to pass the length of rental to the movie rather than the movie type to the rental? It's because the proposed changes are all about adding new types. Type information generally tends to be more volatile. If I change the movie type, I want the least ripple effect, so I prefer to calculate the charge within the movie » (p. 36).

`Rental.getCharge()` devient `return _movie.getCharge(_daysRented);`.

### Pas 10 — même déplacement pour les points (p. 37)

`Rental.getFrequentRenterPoints()` délègue à `_movie.getFrequentRenterPoints(_daysRented)`, et `Movie` porte le test sur `NEW_RELEASE`. Raison : « That keeps both things that vary with the type together on the class that has the type » (p. 37).

### L'impasse de l'héritage (p. 37-39)

« At last … Inheritance » : plusieurs types de films répondent différemment à la même question, ce qui suggère des sous-classes de `Movie` (`RegularPrice`, `ChildrensPrice`, `NewReleasePrice`), chacune avec sa version de `charge`.

Échec explicite :

> « This allows me to replace the switch statement by using polymorphism. Sadly it has one slight flaw—it doesn't work. A movie can change its classification during its lifetime. An object cannot change its class during its lifetime » (p. 38).

Solution retenue : le pattern **STATE** (Gang of Four) — on sous-classe l'objet qui porte le code de prix, ce qui permet de changer de prix quand il faut.

Hésitation STATE vs STRATEGY, laissée ouverte : « Is this a state, or is it a strategy? » La classe de prix représente-t-elle un algorithme de calcul (`Pricer`, `PricingStrategy`) ou un état du film (`Star Trek X` est une nouveauté) ?

> « At this stage the choice of pattern (and name) reflects how you want to think about the structure. At the moment I'm thinking about this as a state of movie. If I later decide a strategy communicates my intention better, I will refactor to do this by changing the names » (p. 38-39).

Plan annoncé en trois refactorings : `Replace Type Code with State/Strategy`, `Move Method` pour amener le `switch` dans la classe de prix, `Replace Conditional with Polymorphism` pour éliminer le `switch` (p. 39).

### Pas 11 — `Self Encapsulate Field` sur le type (p. 39)

Objectif : garantir que tout usage du code de prix passe par les accesseurs. La plupart des méthodes le faisaient déjà (le code venait d'autres classes), sauf le constructeur : `_priceCode = priceCode;` devient `setPriceCode(priceCode);`. Compiler et tester.

### Pas 12 — les classes de prix (p. 39)

```java
abstract class Price {
  abstract int getPriceCode();
}
```

Trois sous-classes retournant respectivement `Movie.CHILDRENS`, `Movie.NEW_RELEASE`, `Movie.REGULAR`. Compilation possible à ce stade.

### Pas 13 — remplacer `_priceCode` par `_price` (p. 40)

`getPriceCode()` retourne `_price.getPriceCode()`. `setPriceCode(int arg)` devient un `switch` qui instancie `RegularPrice`, `ChildrensPrice` ou `NewReleasePrice`, avec `default: throw new IllegalArgumentException("Incorrect Price Code")`. Le champ devient `private Price _price;`.

Compile et test : « the more complex methods don't realize the world has changed » (p. 40) — c'est l'intérêt de l'indirection.

### Pas 14 — `Move Method` de `getCharge` vers `Price` (p. 40-41)

`Movie.getCharge(int daysRented)` devient `return _price.getCharge(daysRented);` et le `switch` complet est transplanté dans `Price.getCharge(int daysRented)`.

### Pas 15 — `Replace Conditional with Polymorphism` (p. 41-42)

« I do this by taking one leg of the case statement at a time and creating an overriding method » (p. 42).

Ordre : `RegularPrice` d'abord (le `switch` du parent reste en place), compilation et test ; puis `ChildrensPrice` ; puis `NewReleasePrice` ; compilation et test à chaque branche.

Astuce de vérification : « To make sure I'm executing the subclass code, I like to throw in a deliberate bug and run it to ensure the tests blow up. Not that I'm paranoid or anything » (p. 42).

Quand toutes les branches sont couvertes, `Price.getCharge` est déclarée abstraite : `abstract double getCharge(int daysRented);`.

### Pas 16 — même traitement pour les points (p. 42-43)

Le `switch` devient un simple `if` dans `Price` ; la méthode est déplacée de `Rental`/`Movie` vers `Price` (`Movie` délègue à `_price`).

Différence assumée : « In this case, however, I don't make the superclass method abstract. Instead I create an overriding method for new releases and leave a defined method (as the default) on the superclass » (p. 43).

Résultat : `NewReleasePrice` retourne `(daysRented > 1) ? 2 : 1`, `Price` retourne `1` par défaut.

### Verdict sur le STATE (p. 43)

« Putting in the state pattern was quite an effort. Was it worth it? »

Gain : tout changement de comportement de prix, ajout d'un prix ou comportement dépendant du prix devient beaucoup plus facile ; le reste de l'application ignore l'usage du pattern. Pour le peu de comportement actuel, l'enjeu est faible ; « In a more complex system with a dozen or so price-dependent methods, this would make a big difference » (p. 43).

Coût et bénéfice de méthode : « All these changes were small steps. It seems slow to write it this way, but not once did I have to open the debugger, so the process actually flowed quite quickly. It took me much longer to write this section of the book than it did to change the code » (p. 43).

---

## 6. Ce qu'il faut retenir du chapitre (p. 44-45)

« This is a simple example, yet I hope it gives you the feeling of what refactoring is like » (p. 44).

Refactorings employés, cités explicitement : `Extract Method`, `Move Method`, `Replace Conditional with Polymorphism`. Tous conduisent à une meilleure répartition des responsabilités et à du code plus facile à maintenir. Le résultat « does look rather different from procedural style code, and that takes some getting used to. But once you are used to it, it is hard to go back to procedural programs » (p. 44).

> « The most important lesson from this example is the rhythm of refactoring: test, small change, test, small change, test, small change. It is that rhythm that allows refactoring to move quickly and safely » (p. 45).

### Relevé des erreurs, impasses et coûts assumés

| Page | Élément |
|---|---|
| p. 20-21 | Bug réel : `int` au lieu de `double`, silencieux pour le compilateur, détecté par les tests. |
| p. 38 | Impasse de conception : une hiérarchie `Movie` par type ne marche pas, un objet ne change pas de classe ; détour par STATE. |
| p. 34 | Refactoring qui **augmente** le code (`Replace Temp with Query` sur les totaux), à cause de la verbosité Java 1.1. |
| p. 34 | Coût de performance accepté sans mesure : boucle exécutée trois fois au lieu d'une. Fowler refuse de conclure sans profilage. |
| p. 35 | Duplication résiduelle dans `htmlStatement` ; nettoyage possible mais non fait. |
| p. 38-39 | Choix STATE vs STRATEGY indécis, tranché provisoirement par le vocabulaire, révisable par renommage. |
| p. 13 | L'exemple ne justifie pas le refactoring en soi : il faut l'imaginer dans un système plus vaste. |
| p. 31 | `Replace Temp with Query` sur `totalAmount` n'est pas le cas simple : affectation dans une boucle, donc recopie de la boucle. |

---

## 7. Les gestes élémentaires visibles dans l'exemple

| Geste | Où | Ce qu'il montre |
|---|---|---|
| `Extract Method` | p. 18, 27 | Isoler un « logical clump », nommer par l'intention |
| `Move Method` | p. 22-23, 35-37, 40-41 | Mettre la méthode sur l'objet dont elle utilise les données |
| Délégation temporaire | p. 23-25 | Laisser l'ancienne méthode appeler la nouvelle, puis supprimer |
| `Replace Temp with Query` | p. 26, 30-32 | Rendre l'information accessible à toute la classe |
| `Self Encapsulate Field` | p. 39 | Forcer tous les accès par les accesseurs avant de changer la représentation |
| `Replace Type Code with State/Strategy` | p. 39-40 | Remplacer un code par un objet quand le code peut changer |
| `Replace Conditional with Polymorphism` | p. 41-42 | Déplacer une branche à la fois dans une sous-classe |
| Bug délibéré | p. 42 | Prouver que le test exécute bien la nouvelle branche |
| Changement de chapeau | p. 34 | Refactorer d'abord, ajouter la fonctionnalité ensuite |

**Ce que l'exemple ne montre pas** : la concurrence, le distribué, les inner classes, la réflexion, les threads (p. 10) ; ni les cas où le refactoring échoue faute de tests.
