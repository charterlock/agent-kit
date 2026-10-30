# Chapitres 11, 12 et 13 — Effets, points d'interception et characterization tests (p. 151-196)

Trois chapitres qui répondent à une seule question : **où écrire les tests ?** Le chapitre 11 donne le raisonnement (les effets), le chapitre 12 le raccourci (les pinch points), le chapitre 13 le contenu (les characterization tests). Ensemble, ils remplacent « je teste la méthode que je change » — insuffisant en legacy — par une méthode.

## 1. Le raisonnement sur les effets (p. 151-157)

« For every functional change in software, there is some associated chain of effects » (p. 151). Changer un `3` en `4` change le résultat de la méthode, puis celui de ses appelants, jusqu'à une frontière du système. Mais **la plupart du code n'aura pas de comportement différent**, parce qu'il n'appelle pas la méthode, directement ou indirectement.

### L'exercice de base

Sur `CppClass` (p. 152), la question est : *qu'est-ce qui peut changer après la création d'un objet et affecter le retour de ses méthodes ?* La réponse tient en deux points (p. 153) :

1. Quelqu'un peut **ajouter des éléments** à la liste `declarations` passée au constructeur — la liste est retenue **par référence**.
2. Quelqu'un peut **modifier ou remplacer** un élément de cette liste.

Et un contre-exemple qui compte : `getName()` ne peut pas changer, parce que les `String` Java sont **immuables** (p. 153). Une analyse d'effet qui ne connaît pas les invariants du langage produit de faux positifs.

### Remonter ou descendre

Le livre distingue deux directions (p. 157) :

| Direction | Question | Usage |
|---|---|---|
| **Raisonner vers l'arrière** | pourquoi ce résultat est-il celui-là ? | débogage |
| **Raisonner vers l'avant** | si je change ceci, qu'est-ce qui peut changer ensuite ? | **choix des points de test** |

C'est la seconde qui sert ici. Sur `InMemoryDirectory` (p. 157-163), Feathers part des **points de changement** (`generateIndex`, `addElement`), trace ce qu'ils touchent (`elements`), puis ce que `elements` touche (`getElementCount`, `getElement`). Le croquis montre que **tous les effets sont observables par deux méthodes**. C'est là qu'on écrit les tests.

### Les trois voies de propagation (p. 165)

1. **Valeur de retour** utilisée par un appelant.
2. **Modification d'un objet passé en paramètre**, utilisée plus tard.
3. **Modification d'une donnée statique ou globale**, utilisée plus tard.

Le livre ajoute une quatrième voie pour les langages qui en ont une : les **aspects** en AOP (p. 165). La leçon pour un agent : une méthode qui ne retourne rien n'est pas sans effet ; elle peut avoir modifié un paramètre ou un global.

### L'heuristique en six étapes (p. 165)

1. Identifier la méthode qui va changer.
2. Si elle retourne une valeur, regarder ses appelants.
3. Si elle modifie des valeurs, regarder les méthodes qui les utilisent, puis celles qui utilisent ces méthodes.
4. Vérifier les **superclasses et sous-classes** qui pourraient utiliser ces variables et méthodes.
5. Regarder les **paramètres** : eux-mêmes, et les objets que leurs méthodes retournent.
6. Chercher les **globals et données statiques** modifiés dans les méthodes identifiées.

L'étape 4 est celle qu'on oublie. Le livre insiste : « make sure that you have found all of the clients of the class you are examining » (p. 161).

## 2. Les pare-feux du langage (p. 165-167)

« The most important tool that we have in our arsenal is knowledge of our programming language » (p. 165). Chaque langage a des **pare-feux** : des mécanismes qui arrêtent la propagation. Les connaître, c'est savoir où arrêter l'analyse.

L'exemple est un `Coordinate` (p. 165-166) :

| Version | Visibilité de `x` et `y` | Ce qu'il faut analyser |
|---|---|---|
| `private double x, y` | privé | seulement `distance()` et ses appelants |
| `double x, y` (package) | paquetage | tout le paquetage peut les toucher ; il faut chercher |

Et le piège C++ (p. 166-167) : `const` après une méthode **ne garantit pas** l'absence de modification si un champ est déclaré `mutable` :

```cpp
class Coordinate {
protected:
    mutable double first, second;
};
```

> « Taking const to mean const in C++ without really checking can be dangerous. » (p. 167)

### Les règles « mais ce serait stupide »

Le meilleur code est celui où l'on peut dire, devant une propagation possible : « mais non, ce serait stupide ». Ces règles ne sont pas des dogmes de style, elles sont **contextuelles** (p. 167) :

- « la liste passée à `CppClass` ne sera pas modifiée après coup » ;
- « personne n'appelle `setSnapRegion` en dehors de `snap()` ».

Un code base où ces règles existent et tiennent est beaucoup plus facile à analyser. Un code base où les règles ont des exceptions oblige à être paranoïaque (p. 167). Pour un agent, une règle non écrite est une hypothèse : elle doit être **vérifiée** avant d'être utilisée pour borner une analyse.

## 3. Simplifier un croquis d'effets (p. 168-171)

Le résultat contre-intuitif du chapitre : **un petit refactoring peut réduire le nombre de points de test**.

Dans la première version, `getInterface` lit `declarations` directement ; dans la seconde, elle appelle `getDeclaration(indices[n])` (p. 169). Le croquis change : `getInterface` couvre désormais `getDeclaration` par construction. Tester `getInterface` exerce les deux.

> « When we remove tiny pieces of duplication, we often end up getting effect sketches with a smaller set of endpoints. This often translates into easier testing decisions. » (p. 171)

Le corollaire est le **biais d'encapsulation** : plus les données sont privées et plus les accès passent par peu de méthodes, plus le croquis est étroit. Ce n'est pas seulement du bon design ; c'est ce qui rend le test possible.

## 4. Les points d'interception (p. 173-180)

### Définition

> « An interception point is simply a point in your program where you can detect the effects of a particular change. » (p. 174)

C'est une notion plus large que le point de test : tout endroit où l'effet est **détectable** est un point d'interception, mais ce n'est pas forcément le bon.

### L'exemple `Invoice` (p. 174-178)

On doit changer le calcul des frais de port pour New York, et l'on extrait la logique dans `ShippingPricer`. Les points de changement sont `getValue` et le constructeur. Le croquis montre une chaîne :

```
getValue → BillingStatement.makeStatement
constructeur → shippingPricer → getValue
```

Trois points d'interception possibles :

| Point | Accessible ? | Couvre quoi ? |
|---|---|---|
| `shippingPricer` | non, privé | la création dans le constructeur seulement |
| `BillingStatement.makeStatement` | oui | tous les effets, mais indirectement |
| `Invoice.getValue` | oui | les effets de `getValue`, directement |

Le choix retenu est `getValue` : **plus proche du point de changement, moins de travail**.

### Pourquoi préférer un point proche

Deux raisons (p. 178) :

- **Sécurité de l'argument** : chaque étape entre le changement et le point de test est une étape de raisonnement. Plus il y en a, plus il est facile de se tromper.
- **Coût de mise en place** : un point lointain demande souvent de « jouer à l'ordinateur » pour savoir si le test couvre vraiment le code.

Le test de vérification, quand on doute : écrire le test au point d'interception, puis **modifier légèrement le code au point de changement** et voir si le test échoue (p. 178). Si le test ne bronche pas, l'argument est faux.

### Le point d'interception de plus haut niveau

Quand plusieurs classes changent ensemble, il peut être plus efficace de tester **un cran au-dessus** (p. 178-180). Sur le système de facturation étendu (`Invoice`, `Item`, `BillingStatement`), le test de `BillingStatement.makeStatement` couvre les changements des trois classes :

```java
void testSimpleStatement() {
    Invoice invoice = new Invoice();
    invoice.addItem(new Item(0, new Money(10)));
    BillingStatement statement = new BillingStatement();
    statement.addInvoice(invoice);
    assertEquals("", statement.makeStatement());
}
```

Deux bénéfices : **moins de cassage de dépendances**, et **un plus gros morceau dans l'étau** — on peut ensuite refactorer `Invoice` et `Item` sous l'invariant du test de `BillingStatement` (p. 179).

Mais l'avertissement est net : les tests de haut niveau sont un **premier pas**, pas un substitut aux tests unitaires (p. 174).

## 5. Le pinch point (p. 180-184)

### Définition

> « A pinch point is a narrowing in an effect sketch, a place where tests against a couple of methods can detect changes in many methods. » (p. 180)

`BillingStatement.makeStatement` est un pinch point : un seul point détecte les effets d'un cluster de changements.

### Le point crucial : ils dépendent des points de changement

« The key thing to remember about pinch points is that they are determined by change points » (p. 180). Le même `Item` a une méthode `needsReorder` appelée par `InventoryControl` ; comme le changement (ajouter un champ `shippingCarrier`) ne l'affecte pas, `BillingStatement` **reste** un pinch point (p. 180).

Mais si le changement porte sur le fournisseur (`getSupplier`/`setSupplier`), utilisé par `InventoryControl` **et** `BillingStatement`, il n'y a plus **un** point unique : le pinch point est le **couple** `InventoryControl.run` + `BillingStatement.makeStatement` (p. 180-181). Deux méthodes au lieu de huit points de changement : c'est encore un rétrécissement acceptable.

### Quand il n'y en a pas

Trois issues, dans l'ordre (p. 181) :

1. **Revisiter les points de changement** : on essaie peut-être d'en faire trop à la fois.
2. **Chercher un pinch point pour un ou deux changements** seulement.
3. **Tester chaque changement au plus près** possible.

### Le pinch point comme outil de design

« A pinch point is a natural encapsulation boundary » (p. 182). Un point où tous les effets d'un gros morceau passent est aussi le point où l'on n'a pas besoin de connaître les internes pour appeler, et où l'on n'a pas besoin de regarder les externes pour comprendre. C'est la définition de l'encapsulation.

Conséquence pratique : chercher les pinch points fait **apparaître les responsabilités mal réparties** (p. 182). Un pinch point est donc à la fois un point de test et un indice de découpage.

### Le piège

« But be careful — it could be a trap » (p. 183). Un pinch point donne une oasis : on a investi pour rendre un cluster instanciable ensemble, on a écrit les characterization tests, et l'on change « with impunity ». Le piège est de croire que l'oasis est le système. Le pinch point couvre **les changements qu'on a identifiés**, pas les suivants.

## 6. Les characterization tests (p. 185-189)

### Ce qu'ils ne sont pas

Le chapitre commence par désarmer une attente : **trouver des bugs n'est pas le but** (p. 185). Les tests automatisés servent à spécifier un objectif ou à préserver un comportement. Les bugs se trouvent **plus tard**, quand un test échoue sur un changement inattendu.

En legacy, si l'objectif devient « trouver et corriger tous les bugs », « we'll never finish » (p. 186).

### Définition

> « A characterization test is a test that characterizes the actual behavior of a piece of code. » (p. 186)

Pas de « ça devrait faire », pas de « je pense que ça fait ». Le test **documente ce que le système fait réellement**.

### L'algorithme en cinq étapes (p. 186)

1. Mettre le code dans un harnais de test.
2. Écrire une assertion **dont on sait qu'elle va échouer**.
3. Laisser l'échec dire quel est le comportement.
4. Changer le test pour attendre le comportement observé.
5. Répéter.

L'exemple est minimal (p. 186-187) :

```java
void testGenerator() {
    PageGenerator generator = new PageGenerator();
    assertEquals("fred", generator.generate());  // échoue
}
```

L'échec dit `expected:<fred> but was:<>`. On remplace `"fred"` par `""`. Puis on ajoute une entrée et on recommence : l'échec dit `"<node><carry>1.1 vectrai</carry></node>"`, qui devient l'attendu.

### « Aucune autorité morale »

C'est la formule qui lève l'objection « mais si le code a un bug, j'inscris le bug dans le test » (p. 188) :

> « They don't have any moral authority; they just sit there documenting what pieces of the system really do. »

Un characterization test n'est pas un gold standard. C'est un **capteur de différence**. Si le comportement est clairement faux, on le marque comme suspect et on escalade (p. 188) — mais on ne l'efface pas du test.

### Comment caractériser une classe

Quatre heuristiques (p. 189) :

1. **Chercher les zones de logique embrouillée** ; introduire une *sensing variable* pour vérifier qu'on exécute bien la zone.
2. **Lister ce qui peut mal tourner** au fur et à mesure qu'on découvre les responsabilités, et écrire les tests qui le déclenchent.
3. **Tester les valeurs extrêmes** des entrées.
4. **Tester les invariants** — les conditions qui doivent être vraies pendant toute la vie de l'objet ; souvent il faut refactorer pour les découvrir, et ce refactoring apprend le design.

Et la règle de rédaction : se mettre à la place du lecteur. Commencer par les cas simples qui montrent l'intention, puis aller vers les idiosyncrasies (p. 190). L'ordre des tests est une documentation.

### La Method Use Rule (p. 189)

> Before you use a method in a legacy system, check to see if there are tests for it. If there aren't, write them.

C'est une règle de **communication** autant que de sécurité : les tests disent ce qu'on peut attendre d'une méthode. Et rendre une classe testable améliore déjà sa qualité.

## 7. Le targeted testing (p. 190-195)

Écrire des tests pour comprendre ne suffit pas. Il faut vérifier qu'ils **couvrent le changement**.

### L'exemple `FuelShare`

On veut extraire un `if` vers `ZonedHawthorneLease.computeValue` (p. 190-191). Ce qui ne change pas : la branche `gallons < Lease.CORP_MIN`. Ce qui change : la branche `else`, où `priceForGallons(gallons)` devient `totalPrice` (p. 191-192).

La conclusion est un principe de ciblage : **on n'a pas besoin de tester ce qui ne bouge pas ; on a besoin d'exercer ce qui bouge**. Un test « sunny day » qui passe par la mauvaise branche ne prouve rien.

### La question qui sauve : le test peut-il passer autrement ?

> « When you write a test for a branch, ask yourself whether there is any other way that the test could pass, aside from executing that branch. » (p. 192)

Le contre-exemple est un piège de conversion (p. 193). Si `cost` est un `double` et qu'on extrait une méthode qui retourne un `long`, le runtime **tronque silencieusement**. Le test suivant passe pourtant :

```java
share.addReading(1, new Date());
assertEquals(12, share.getCost());
```

Parce que `1 < 10`, on ajoute `12.0` à `0` : aucun arrondi n'est exercé. Le test ne prouve pas que la conversion est correcte.

Quatre parades (p. 194) :

1. Calculer les valeurs attendues **à la main**, en vérifiant chaque conversion.
2. Utiliser un débogueur pour voir les conversions déclenchées.
3. Utiliser une **sensing variable** pour prouver que le chemin est couvert.
4. **Caractériser un morceau plus petit** : extraire des méthodes et tester les pièces.

### L'heuristique finale (p. 195)

1. Écrire des tests sur la **zone** où l'on va changer, autant que nécessaire pour comprendre le comportement.
2. Ensuite, regarder **ce qu'on va changer précisément** et écrire les tests correspondants.
3. Si l'on extrait ou déplace de la fonctionnalité, vérifier **cas par cas** que le comportement existe et qu'il est **connecté correctement** — et exercer les conversions.

> « The most valuable characterization tests exercise a specific path and exercise each conversion along the path. » (p. 194)

## 8. Le tableau de bord du praticien

| Question | Réponse | Page |
|---|---|---|
| Par où commencer une analyse d'effet ? | les points de changement, puis vers l'avant | 157 |
| Combien de voies de propagation ? | trois (retour, paramètre, global), plus les aspects | 165 |
| Quand arrêter l'analyse ? | aux pare-feux du langage (privé, immuable, `const` vérifié) | 165-167 |
| Où écrire le test ? | au point d'interception le plus proche du changement | 178 |
| Plusieurs classes changent ? | chercher un point d'interception de plus haut niveau | 178-180 |
| Un seul point couvre tout ? | c'est un pinch point — mais il dépend des changements | 180 |
| Pas de pinch point ? | réduire le lot de changements, ou tester au plus près | 181 |
| Que contient le test ? | le comportement **réel**, pas le comportement souhaité | 186 |
| Le test couvre-t-il la branche ? | se demander s'il pourrait passer autrement | 192 |
| Que faire d'un bug trouvé ? | le marquer suspect, escalader, ne pas l'effacer | 188, 190 |

## 9. Ce que ces chapitres interdisent

| Erreur | Pourquoi elle est refusée | Page |
|---|---|---|
| « Je teste la méthode que je change, ça suffit » | Un changement peut affecter loin ; il faut tracer les effets | 151 |
| « Une méthode qui ne retourne rien n'a pas d'effet » | Elle peut modifier un paramètre ou un global | 165 |
| « `const` garantit que rien ne change » | Faux avec `mutable` en C++ | 167 |
| « J'écris les tests d'après les specs » | En legacy, ce que le système **fait** prime sur ce qu'il **devrait** faire | 186 |
| « Ce test est faux, je le corrige » | Un characterization test n'a pas d'autorité morale : il documente | 188 |
| « Le test passe, donc la branche est couverte » | Il peut passer par un autre chemin | 192 |
| « Je teste tout le système, ce sera plus sûr » | Un point lointain coûte cher et l'argument est fragile | 178 |
| « J'ai trouvé le pinch point, je suis tranquille » | Il ne couvre que les changements identifiés | 183 |

## 10. Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| On ne sait pas quelles méthodes peuvent changer | Faire un croquis d'effets depuis les points de changement | 157 |
| L'analyse d'effet ne s'arrête jamais | Connaître les pare-feux du langage | 165 |
| Un test dépend d'une règle non écrite | « Mais ce serait stupide » est une hypothèse à vérifier | 167 |
| Le point de test est à cinq classes du changement | L'argument est fragile et la mise en place coûteuse | 178 |
| Un seul test couvre huit points de changement | C'est un pinch point, pas une preuve de couverture | 180 |
| Le test attend la valeur produite par le code, sans la comprendre | Acceptable pour caractériser, à marquer si suspect | 188 |
| Un test de branche passe sans exécuter la branche | Chercher un autre chemin de succès | 192 |
| Une conversion `double` → `int` n'est jamais exercée | Choisir des entrées qui forcent la troncature | 193 |
| On écrit des tests sans jamais les voir échouer | On ne sait pas s'ils testent quelque chose | 186 |
