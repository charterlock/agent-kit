# Bad Smells in Code — catalogue de diagnostic

Source : chapitre 3, Kent Beck et Martin Fowler (p. 63-72). Épigraphe de Grandma Beck : « If it stinks, change it. »

---

## 1. Statut du diagnostic

Savoir *comment* refactorer ne dit pas *quand*. Décider quand commencer et quand s'arrêter est « just as important [...] as knowing how to operate the mechanics » (p. 63).

L'idée de « smell » — née chez Beck à Zurich — désigne des structures qui **suggèrent** le refactoring, pas des seuils. Avertissement : « no set of metrics rivals informed human intuition » (p. 63). Aucun critère précis de « refactoring en retard » : le lecteur doit développer son propre sens (combien de variables d'instance, combien de lignes par méthode).

Usage prévu : lire le chapitre ou le tableau de la couverture intérieure, identifier l'odeur, puis aller aux refactorings proposés.

**Lecture d'agent** : un smell n'est pas un défaut prouvé. C'est une **hypothèse de remaniement** à confirmer par la lecture du code et par un test. Ne jamais refactorer sur la seule base d'un compteur.

---

## 2. Les 22 smells

### 1. Duplicated Code (p. 63-64)

**Définition.** Même structure de code à plus d'un endroit.

**Signale.** Un programme unifiable, donc plus facile à modifier.

**Refactorings.**
- Même expression dans deux méthodes d'une classe → `Extract Method` + appels.
- Même expression dans deux sous-classes sœurs → `Extract Method` dans les deux, puis `Pull Up Field` / `Pull Up Method`.
- Code similaire mais non identique → `Extract Method` pour séparer le semblable du différent, puis éventuellement `Form Template Method`.
- Même chose avec algorithme différent → choisir le plus clair et `Substitute Algorithm`.
- Classes non liées → `Extract Class` dans l'une puis réutilisation du composant dans l'autre ; ou la méthode n'appartient qu'à une classe et est appelée par l'autre ; ou appartient à une troisième classe référencée par les deux. « You have to decide where the method makes sense and ensure it is there and nowhere else. »

### 2. Long Method (p. 64)

**Définition.** Méthode trop longue. Les programmes objet qui « live best and longest » ont des méthodes courtes ; les débutants croient qu'il ne se passe rien (délégations en série), l'expérience montre la valeur de ces petites méthodes.

**Signale.** La **distance sémantique** entre ce que fait la méthode et comment elle le fait. « The key here is not method length but the semantic distance between what the method does and how it does it. »

**Heuristique.** « whenever we feel the need to comment something, we write a method instead » — nommée d'après l'**intention**, pas la manière. Applicable à un groupe de lignes ou à une seule ; même si l'appel est plus long que le code remplacé, si le nom explique le but.

**Refactorings.** `Extract Method` dans 99 % des cas. Contre les nombreux paramètres et temporaires qui gênent l'extraction : `Replace Temp with Query`, `Introduce Parameter Object`, `Preserve Whole Object` ; en dernier recours `Replace Method with Method Object`. Signaux d'extraction : les **commentaires** (un bloc commenté devient une méthode nommée d'après le commentaire, même une ligne), les conditionnelles (`Decompose Conditional`), les boucles (extraire la boucle et son contenu).

### 3. Large Class (p. 65)

**Définition.** Classe qui en fait trop, souvent repérable à ses trop nombreuses variables d'instance — et « duplicated code cannot be far behind ».

**Signale.** Responsabilités multiples, duplication, chaos.

**Refactorings.** `Extract Class` pour regrouper des variables qui vont ensemble (ex. `depositAmount` et `depositCurrency`) ; préfixes/suffixes communs comme indice ; `Extract Subclass` si le composant a du sens comme sous-classe ; si la classe n'utilise pas toutes ses variables tout le temps, répéter. Trop de code : éliminer d'abord la redondance interne (cinq méthodes de 500 lignes → cinq de 10 + dix de 2), puis `Extract Class`/`Extract Subclass` ; astuce : examiner les usages par les clients et faire `Extract Interface` pour chacun. Classe GUI : déplacer données et comportement vers un objet de domaine, avec `Duplicate Observed Data` ; avec AWT, envisager ensuite Swing.

### 4. Long Parameter List (p. 65-66)

**Définition.** Liste de paramètres longue.

**Signale.** Une conception « traditionnelle » (tout passer, car l'alternative était les données globales, « evil and usually painful ») inadaptée aux objets, où l'on passe « enough so that the method can get to everything it needs ». Listes longues : difficiles à comprendre, incohérentes, instables.

**Refactorings.** `Replace Parameter with Method` (donnée obtenue par un objet déjà connu) ; `Preserve Whole Object` (remplacer un faisceau de données extraites par l'objet) ; `Introduce Parameter Object` (données sans objet logique).

**Exception explicite.** Quand on **ne veut pas** créer de dépendance de l'objet appelé vers le plus gros objet, déballer les données est raisonnable, mais « pay attention to the pain involved » ; si la liste est trop longue ou change trop souvent, revoir la structure de dépendances.

### 5. Divergent Change (p. 66)

**Définition.** Une classe est modifiée de façons différentes pour des raisons différentes : « I will have to change these three methods every time I get a new database; [...] these four methods every time there is a new financial instrument. »

**Signale.** Deux objets vaudraient mieux qu'un ; chaque objet ne changerait que pour une sorte de changement.

**Règle.** « Any change to handle a variation should change a single class, and all the typing in the new class should express the variation. »

**Refactorings.** Identifier tout ce qui change pour une même cause, `Extract Class`.

### 6. Shotgun Surgery (p. 66)

**Définition.** Inverse de *Divergent Change* : un type de changement impose beaucoup de petites modifications dans beaucoup de classes.

**Signale.** Changements dispersés, difficiles à trouver, risque d'en oublier.

**Refactorings.** `Move Method` et `Move Field` pour regrouper dans une seule classe ; en créer une si aucune ne convient ; souvent `Inline Class` pour rassembler un comportement (on obtient alors une petite dose de *Divergent Change*, traitable).

**Idéal commun aux deux smells.** Un lien **un-à-un** entre changements courants et classes.

### 7. Feature Envy (p. 66-67)

**Définition.** Une méthode « more interested in a class other than the one it actually is in » ; l'envie porte le plus souvent sur les **données** (appels à une demi-douzaine de getters d'un autre objet).

**Signale.** Comportement mal placé.

**Refactorings.** `Move Method` ; si seule une partie est envieuse, `Extract Method` sur la partie jalouse puis `Move Method`. Cas ambigu (méthode utilisant plusieurs classes) : heuristique = la classe qui détient **le plus de données** ; `Extract Method` pour découper en morceaux allant à des endroits différents.

**Exceptions assumées.** `STRATEGY` et `VISITOR` (Gang of Four), `Self Delegation` de Beck, combattent *Divergent Change*. Règle de fond : « put things together that change together ». On déplace parfois le comportement pour garder les changements au même endroit ; STRATEGY et VISITOR isolent le peu de comportement à surcharger, au prix de plus d'indirection.

### 8. Data Clumps (p. 67)

**Définition.** Les mêmes trois ou quatre données traînent ensemble partout (champs de plusieurs classes, paramètres de nombreuses signatures).

**Signale.** Un objet à naître. Test décisif : supprimer une des valeurs — les autres ont-elles encore un sens ? Si non, « it's a sure sign that you have an object that's dying to be born ».

**Refactorings.** Repérer d'abord les champs, `Extract Class` ; puis `Introduce Parameter Object` ou `Preserve Whole Object` sur les signatures. Ne pas s'inquiéter si l'objet n'utilise que certains champs : remplacer deux champs ou plus suffit à y gagner. Chercher ensuite les *Feature Envy* pour y déplacer du comportement.

### 9. Primitive Obsession (p. 67-68)

**Définition.** Refus d'utiliser de petits objets pour de petites tâches (argent = nombre + devise, plages, chaînes spéciales comme téléphones ou codes postaux), au profit des primitifs. En Java, `String` et les dates sont des classes, ce qui brouille la frontière.

**Signale.** Code plus verbeux et moins expressif ; conditionnels sur des codes de type.

**Refactorings.** `Replace Data Value with Object` pour une valeur ; code de type sans effet sur le comportement → `Replace Type Code with Class` ; conditionnels dépendant du code → `Replace Type Code with Subclasses` ou `Replace Type Code with State/Strategy` ; groupe de champs → `Extract Class` ; primitifs en paramètres → `Introduce Parameter Object` ; tableau décortiqué → `Replace Array with Object`.

### 10. Switch Statements (p. 68)

**Définition.** Abondance de `switch`/`case`. « One of the most obvious symptoms of object-oriented code is its comparative lack of switch (or case) statements. »

**Signale.** Duplication (le même `switch` dispersé ; ajouter une clause oblige à tous les retrouver) ; polymorphisme manquant.

**Refactorings.** `Extract Method` sur le `switch`, puis `Move Method` vers la classe qui porte le code de type ; choisir `Replace Type Code with Subclasses` ou `Replace Type Code with State/Strategy` ; une fois la hiérarchie en place, `Replace Conditional with Polymorphism`.

**Exception.** Peu de cas, une seule méthode concernée, pas de changement attendu → le polymorphisme est « overkill » ; `Replace Parameter with Explicit Methods` ; un cas `null` → `Introduce Null Object`.

### 11. Parallel Inheritance Hierarchies (p. 68)

**Définition.** Cas particulier de *Shotgun Surgery* : chaque sous-classe d'une hiérarchie impose une sous-classe dans une autre. Repérable aux **préfixes de noms de classes identiques** entre les deux hiérarchies.

**Refactorings.** Faire référencer les instances d'une hiérarchie par l'autre ; `Move Method` et `Move Field` font disparaître la hiérarchie de la classe référente.

### 12. Lazy Class (p. 68)

**Définition.** Classe qui ne fait pas assez pour payer son coût de maintenance et de compréhension (classe autrefois utile puis réduite par refactoring, ou ajoutée pour des changements jamais faits).

**Refactorings.** `Collapse Hierarchy` pour les sous-classes ; `Inline Class` pour les composants « nearly useless ». « Either way, you let the class die with dignity. »

### 13. Speculative Generality (p. 68-69)

**Définition** (nom proposé par Brian Foote). Crochets et cas spéciaux ajoutés pour un besoin hypothétique : « Oh, I think we need the ability to this kind of thing someday ».

**Signale.** Machinerie inutilisée qui gêne. « If all this machinery were being used, it would be worth it. But if it isn't, it isn't. »

**Refactorings.** Classes abstraites inutiles → `Collapse Hierarchy` ; délégation inutile → `Inline Class` ; paramètres inutilisés → `Remove Parameter` ; noms abstraits bizarres → `Rename Method`.

**Indice fort.** Les seuls utilisateurs d'une méthode/classe sont des **cas de test** → supprimer la méthode/classe **et** le test qui l'exerce ; sauf si c'est un helper d'un test exerçant une fonctionnalité légitime.

### 14. Temporary Field (p. 69)

**Définition.** Variable d'instance renseignée seulement dans certaines circonstances.

**Signale.** Code difficile à comprendre, car on attend d'un objet qu'il ait besoin de toutes ses variables. « Trying to understand why a variable is there when it doesn't seem to be used can drive you nuts. »

**Refactorings.** `Extract Class` pour héberger les variables orphelines avec le code qui les concerne ; `Introduce Null Object` pour éliminer le conditionnel quand les variables ne sont pas valides. Cas fréquent : un algorithme complexe dont l'auteur a mis les variables en champs pour éviter une grosse liste de paramètres → `Extract Class` avec ces variables et les méthodes requises, l'objet obtenu étant un **method object** [Beck].

### 15. Message Chains (p. 69)

**Définition.** Le client demande un objet à un objet, puis un objet à cet objet, etc. (`a.getB().getC().getD()`, ou suite de temporaires).

**Signale.** Le client est couplé à la **structure de navigation** ; tout changement des relations intermédiaires casse le client.

**Refactorings.** `Hide Delegate`, à divers points de la chaîne — mais le faire partout transforme chaque intermédiaire en *Middle Man*. Souvent mieux : regarder l'usage de l'objet final, `Extract Method` sur le code qui l'utilise puis `Move Method` pour le pousser dans la chaîne ; si plusieurs clients veulent naviguer, ajouter une méthode qui fait le trajet.

**Nuance.** Certains considèrent toute chaîne comme une abomination ; les auteurs se disent « known for our calm, reasoned moderation. Well, at least in this case we are. »

### 16. Middle Man (p. 69-70)

**Définition.** Classe dont une grande partie des méthodes ne fait que déléguer (l'encapsulation s'accompagne souvent de délégation ; l'exemple du directeur qui délègue à son agenda).

**Signale.** Délégation excessive. « You look at a class's interface and find half the methods are delegating to this other class. »

**Refactorings.** `Remove Middle Man` pour parler à l'objet qui sait ; quelques méthodes seulement → `Inline Method` dans l'appelant ; comportement additionnel → `Replace Delegation with Inheritance` (le middle man devient sous-classe de l'objet réel).

### 17. Inappropriate Intimacy (p. 70)

**Définition.** Classes trop intimes, qui fouillent les « private parts » les unes des autres.

**Refactorings.** `Move Method` et `Move Field` pour séparer ; `Change Bidirectional Association to Unidirectional` ; intérêts communs → `Extract Class` pour mettre le commun « in a safe place » et rendre les classes honnêtes ; `Hide Delegate` pour un intermédiaire. L'héritage favorise l'intimité (une sous-classe en sait trop sur son parent) : pour « quitter la maison », `Replace Inheritance with Delegation`.

### 18. Alternative Classes with Different Interfaces (p. 70)

**Définition.** Classes faisant la même chose avec des signatures/protocoles différents.

**Refactorings.** `Rename Method` sur les méthodes équivalentes ; souvent insuffisant : `Move Method` répété pour aligner les protocoles ; si l'on doit déplacer du code de façon redondante, `Extract Superclass` « to atone ».

### 19. Incomplete Library Class (p. 70)

**Définition.** Classe de bibliothèque à laquelle il manque ce dont on a besoin.

**Contexte.** « Reuse is often touted as the purpose of objects. We think reuse is overrated (we just use). » Les auteurs de bibliothèques ne sont pas omniscients — on ne stabilise un design qu'en l'ayant presque construit. Modifier la classe est souvent de mauvais goût et généralement impossible, donc `Move Method` est inopérant.

**Refactorings.** Quelques méthodes manquantes → `Introduce Foreign Method` ; beaucoup de comportement supplémentaire → `Introduce Local Extension`.

### 20. Data Class (p. 70-71)

**Définition.** Classe avec des champs, des getters/setters, et rien d'autre ; « dumb data holders » manipulés de trop près par les autres classes.

**Refactorings.** Champs publics → `Encapsulate Field` immédiatement ; collections → vérifier et `Encapsulate Collection` ; champ qui ne doit pas changer → `Remove Setting Method` ; examiner les usages des accesseurs, `Move Method` pour amener du comportement dans la classe de données ; si la méthode entière ne peut être déplacée, `Extract Method` pour en créer une déplaçable ; ensuite `Hide Method` sur getters et setters.

**Formule.** « Data classes are like children. They are okay as a starting point, but to participate as a grownup object, they need to take some responsibility. »

### 21. Refused Bequest (p. 71)

**Définition.** Une sous-classe n'utilise qu'une partie de ce qu'elle hérite.

**Lecture traditionnelle.** Hiérarchie erronée → nouvelle classe sœur, `Push Down Method` et `Push Down Field` pour y pousser l'inutile, le parent ne gardant que le commun ; d'où le conseil que toutes les superclasses soient abstraites.

**Position des auteurs.** Ils n'appliquent pas ce conseil « all the time » ; sous-classer pour réutiliser un peu de comportement est « a perfectly good way of doing business ». Le smell existe mais « usually it isn't a strong smell » ; « Nine times out of ten this smell is too faint to be worth cleaning. »

**Cas fort.** La sous-classe réutilise le comportement mais refuse l'**interface** du parent. « We don't mind refusing implementations, but refusing interface gets us on our high horses. » Alors ne pas bricoler la hiérarchie : `Replace Inheritance with Delegation`.

### 22. Comments (p. 71-72)

**Statut particulier.** « comments aren't a bad smell; indeed they are a sweet smell ». Le commentaire est mentionné parce qu'il sert souvent de **déodorant** : « It's surprising how often you look at thickly commented code and notice that the comments are there because the code is bad. »

**Méthode.** Les commentaires mènent aux mauvais smells ; premier geste = refactorer pour les supprimer, après quoi ils sont souvent superflus.

**Refactorings.** Commentaire expliquant un bloc → `Extract Method` ; méthode déjà extraite mais encore à expliquer → `Rename Method` ; règles sur l'état requis du système → `Introduce Assertion`.

**Tip.** « When you feel the need to write a comment, first try to refactor the code so that any comment becomes superfluous » (p. 71-72).

**Bons usages.** Quand on ne sait pas quoi faire (le commentaire signale les zones d'incertitude) et pour dire **pourquoi** on a fait quelque chose — information utile aux futurs modificateurs, « especially forgetful ones ».

---

## 3. Tableau de triage

| Smell observé | Premier geste | Refactorings principaux |
|---|---|---|
| Même code à deux endroits | Localiser la duplication exacte | `Extract Method`, `Pull Up Method` |
| Méthode qui exige un commentaire | Nommer l'intention | `Extract Method`, `Decompose Conditional` |
| Classe à trop de champs | Chercher les groupes qui vont ensemble | `Extract Class`, `Extract Subclass` |
| Signature à rallonge | Vérifier si les données existent déjà ailleurs | `Preserve Whole Object`, `Introduce Parameter Object`, `Replace Parameter with Method` |
| Une classe change pour plusieurs raisons | Séparer les causes de changement | `Extract Class` |
| Un changement touche dix classes | Regrouper le comportement | `Move Method`, `Move Field`, `Inline Class` |
| Méthode qui utilise surtout les données d'un autre objet | La déplacer | `Move Method`, `Extract Method` |
| Les mêmes 3-4 données voyagent ensemble | Créer l'objet manquant | `Extract Class`, `Introduce Parameter Object` |
| Primitifs partout, conditions sur des codes | Enrichir le type | `Replace Data Value with Object`, `Replace Type Code with Class` |
| `switch` sur un type | Construire la hiérarchie | `Replace Type Code with Subclasses` / `State/Strategy`, puis `Replace Conditional with Polymorphism` |
| Deux hiérarchies qui grandissent ensemble | Casser le parallélisme | `Move Method`, `Move Field` |
| Classe presque vide | La supprimer | `Collapse Hierarchy`, `Inline Class` |
| Machinerie pour un besoin hypothétique | Vérifier l'usage réel | `Collapse Hierarchy`, `Inline Class`, `Remove Parameter` |
| Champ utilisé seulement parfois | Isoler l'algorithme | `Extract Class`, `Introduce Null Object` |
| Chaîne `a.getB().getC()` | Regarder l'usage final | `Hide Delegate`, `Extract Method` + `Move Method` |
| Classe qui ne fait que déléguer | Décider du bon dosage | `Remove Middle Man`, `Inline Method`, `Replace Delegation with Inheritance` |
| Deux classes se connaissent trop | Séparer | `Move Method`, `Move Field`, `Change Bidirectional Association to Unidirectional` |
| Même comportement, interfaces différentes | Aligner les noms | `Rename Method`, `Move Method`, `Extract Superclass` |
| Bibliothèque incomplète | Ne pas la modifier | `Introduce Foreign Method`, `Introduce Local Extension` |
| Classe qui n'a que des accesseurs | Lui donner des responsabilités | `Move Method`, `Encapsulate Field`, `Encapsulate Collection`, `Hide Method` |
| Sous-classe qui refuse l'interface du parent | Vérifier si c'est l'implémentation ou l'interface qui est refusée | `Push Down Method/Field`, `Replace Inheritance with Delegation` |
| Commentaire qui explique le code | Le remplacer par du code | `Extract Method`, `Rename Method`, `Introduce Assertion` |

---

## 4. Ce que le chapitre ne donne pas

- **Aucun seuil.** Pas de nombre de lignes, de champs ou de paramètres. « No set of metrics rivals informed human intuition » (p. 63).
- **Aucune priorité entre smells.** Le livre ne dit pas lequel traiter d'abord ; il renvoie au contexte et au besoin fonctionnel.
- **Aucune garantie.** Un smell peut être assumé : `Refused Bequest` est « usually [...] too faint to be worth cleaning » (p. 71) ; un `switch` peut être légitime (p. 68).
- **Aucun smell de sécurité, de concurrence ou de performance.** Le catalogue est orienté conception objet ; il ne remplace pas une revue de sécurité.
