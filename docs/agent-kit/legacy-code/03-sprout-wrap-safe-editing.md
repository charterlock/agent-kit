# Chapitre 6 et chapitre 23 — Ajouter du code testé, éditer sans casser (p. 57-76, 309-318)

Deux chapitres qui répondent à la même contrainte par deux bouts : **le chapitre 6** dit comment ajouter une fonctionnalité quand on n'a pas le temps de mettre l'existant sous test ; **le chapitre 23** dit comment éditer quand on n'a pas de test pour prouver qu'on ne casse rien. Ensemble, ils forment le mode d'emploi de l'urgence.

Avertissement liminaire, qui vaut pour tout le fichier : ces techniques **ajoutent du code testé, elles ne testent pas son usage**. « When you use them, you are adding tested code into your system, but unless you cover the code that calls it, you aren't testing its use. Use caution » (p. 59).

## 1. Le calcul honnête du temps

Le chapitre s'ouvre sur l'objection la plus fréquente : « je n'ai pas le temps d'écrire des tests, je dois livrer ». Feathers ne la balaie pas — il la prend au sérieux et la chiffre (p. 57).

Deux heures pour mettre un morceau sous test, quinze minutes pour le changement : « was it worth it? » (p. 57). La réponse dépend de trois choses qu'on ne connaît pas au moment de décider :

- le temps qu'aurait pris le changement sans tests ;
- le temps de débogage si une erreur s'était glissée ;
- le temps qu'on passera à **relire** ce code plus tard.

Et un argument qui n'est pas comptable : les changements se **regroupent**. « Typically, changes cluster in systems. If you are changing it today, chances are, you'll have a change close by pretty soon » (p. 57-58).

### L'expérience d'une itération

Feathers propose une expérience aux équipes : pendant une itération, **aucun changement sans test qui le couvre**. Si quelqu'un pense ne pas pouvoir écrire le test, il convoque une réunion rapide pour demander au groupe si c'est possible (p. 58).

Le début est « terrible » : l'équipe a l'impression de ne pas avancer. Puis elle découvre qu'elle revisite un meilleur code, que les changements deviennent plus faciles, et elle ne veut plus revenir en arrière (p. 58).

> « Remember, code is your house, and you have to live in it. » (p. 58)

### La décision reste mercenaire

Une fois l'expérience faite, il reste une décision froide, cas par cas : combien de temps pour ajouter la fonctionnalité ? En legacy, les estimations sont particulièrement difficiles (p. 58). Le livre ne prétend pas les rendre faciles ; il propose de **réduire l'inconnu** en essayant d'instancier la classe dans un harnais avant de décider (p. 59).

Si l'instanciation est possible, on teste. Si elle ne l'est pas et qu'on ne peut pas se payer le cassage de dépendance, on regarde si le changement peut s'écrire **en code neuf**. C'est tout l'objet des quatre techniques qui suivent.

## 2. Sprout Method — pousser une méthode neuve

**Définition** : « When you need to add a feature to a system and it can be formulated completely as new code, write the code in a new method. Call it from the places where the new functionality needs to be » (p. 59).

### L'exemple

`TransactionGate.postEntries(List entries)` poste les dates et ajoute les entrées au bundle (p. 59-60). La nouvelle règle : ne pas ajouter une entrée déjà présente. La version invasive mélange deux opérations dans la boucle et ajoute un temporaire :

```java
List entriesToAdd = new LinkedList();
for (Iterator it = entries.iterator(); it.hasNext(); ) {
  Entry entry = (Entry)it.next();
  if (!transactionBundle.getListManager().hasEntry(entry)) {
    entry.postDate();
    entriesToAdd.add(entry);
  }
}
transactionBundle.getListManager().add(entriesToAdd);
```

La version Sprout extrait une méthode `uniqueEntries(List)` développée en TDD, puis l'appelle :

```java
public void postEntries(List entries) {
  List entriesToAdd = uniqueEntries(entries);
  for (Iterator it = entriesToAdd.iterator(); it.hasNext(); ) {
    ((Entry)it.next()).postDate();
  }
  transactionBundle.getListManager().add(entriesToAdd);
}
```

« We still have a new temporary variable here, but the code is much less cluttered » (p. 61).

### Les six étapes

1. Identifier l'endroit du changement (p. 61).
2. Si le changement tient en une séquence d'instructions à un seul endroit, **écrire l'appel** à une nouvelle méthode et le commenter (p. 61).
3. Déterminer les variables locales nécessaires et les passer en arguments (p. 62).
4. Déterminer si la méthode doit retourner une valeur ; si oui, affecter l'appel (p. 62).
5. Développer la méthode en TDD (p. 62).
6. Décommenter l'appel (p. 62).

### Le statique comme aire de transit

Quand la classe est trop dépendante pour être instanciée, on peut faire de la méthode sproutée une **méthode statique publique** (p. 62). Feathers la décrit comme une « staging area » : au début c'est laid, puis plusieurs statiques partagent des variables, on découvre une classe, on les y déplace, et un jour on les remet en méthodes d'instance quand la classe est sous test (p. 62).

### Bilan

| Avantage | Coût |
|---|---|
| Sépare nettement le neuf de l'ancien (p. 62-63) | On « abandonne » la méthode source et sa classe pour l'instant (p. 62) |
| On voit toutes les variables affectées, donc on juge mieux le contexte (p. 63) | La méthode source reste dans un état bizarre, avec un seul morceau récent (p. 62) |
| La nouvelle méthode est testée, donc réutilisable (p. 62) | L'appel lui-même n'est pas testé tant qu'on n'a pas couvert la méthode source (p. 59) |

## 3. Sprout Class — pousser une classe neuve

**Quand** : quand `Sprout Method` ne suffit pas — dépendances de création trop nombreuses, dépendances cachées, refactoring trop invasif pour compiler la classe dans un harnais (p. 63).

**Définition** : « you can create another class to hold your changes and use it from the source class » (p. 63).

### L'exemple

`QuarterlyReportGenerator::generate()` produit du HTML à partir de résultats de base (p. 63-64). La demande : ajouter une ligne d'en-tête au tableau. La classe est énorme, la mettre sous test prendrait une journée.

On crée `QuarterlyReportTableHeaderProducer` (puis `…Generator`), développée en TDD, et on l'appelle :

```cpp
QuarterlyReportTableHeaderGenerator producer;
pageText += producer.generate();
```

Feathers assume la réaction du lecteur : « He can't be serious. It's ridiculous to create a class for this change! » (p. 64). Sa réponse est que la classe peut devenir un **concept** : `QuarterlyReportTableHeaderGenerator` et `QuarterlyReportGenerator` partagent `generate()` et peuvent implémenter une interface `HTMLGenerator` (p. 65). « Some sprouted classes never fold back into the main concepts in the application. Instead, they become new ones » (p. 65).

### Les deux cas qui mènent à Sprout Class

1. **Nouvelle responsabilité** : la vérification de date dans `TaxCalculator` n'est pas du calcul d'impôt, c'est une règle de calendrier (p. 66).
2. **Classe impossible à instancier** : le petit bout de fonctionnalité ne peut pas être testé dans la classe existante (p. 66).

La frontière entre les deux n'est pas nette, et c'est un jugement : « Whether a piece of functionality is strong enough to be a new responsibility is a judgment call » (p. 66).

### Les six étapes

1. Identifier l'endroit du changement (p. 66).
2. Nommer une classe qui ferait le travail ; écrire la création et l'appel, puis les commenter (p. 66).
3. Déterminer les variables locales nécessaires et les passer au constructeur (p. 66).
4. Déterminer si la classe doit retourner des valeurs ; ajouter une méthode et l'appel correspondant (p. 66).
5. Développer la classe en TDD (p. 66).
6. Décommenter (p. 67).

### Bilan

| Avantage | Coût |
|---|---|
| Avance avec plus de confiance qu'un changement invasif (p. 67) | **Complexité conceptuelle** : on évide les abstractions existantes (p. 67) |
| En C++, aucun en-tête existant à modifier (p. 67) | Les choses qui auraient dû rester dans la classe finissent dans des sprouts (p. 67) |
| Le nouvel en-tête allège la compilation de la classe source (p. 67) | La classe peut rester un concept orphelin (p. 65) |

## 4. Wrap Method — envelopper une méthode existante

**Problème** : ajouter du comportement à une méthode existante sans le mélanger à la logique existante. Le livre nomme le piège : « temporal coupling » — grouper deux choses **seulement** parce qu'elles doivent s'exécuter au même moment (p. 67). Plus tard, on voudra l'une sans l'autre, et elles auront fusionné.

### Forme 1 — garder le nom public

On renomme la méthode originale (`pay()` → `dispatchPayment()`, privée) et on crée une nouvelle `pay()` qui appelle le nouveau comportement puis l'ancien (p. 68) :

```java
public void pay() {
  logPayment();
  dispatchPayment();
}
```

« Clients who used to call `pay()` don't have to know or care about the change » (p. 68).

### Forme 2 — ajouter un nom explicite

Si le logging doit être optionnel, on ajoute une méthode qui n'est appelée par personne d'existant (p. 69) :

```java
public void makeLoggedPayment() {
  logPayment();
  pay();
}
```

### Les étapes

**Forme 1** (p. 70) :

1. Identifier la méthode à changer.
2. Si le changement tient en une séquence, **renommer** la méthode et créer une nouvelle méthode de même nom et même signature — en respectant `Preserve Signatures` (p. 312).
3. Placer l'appel à l'ancienne méthode dans la nouvelle.
4. Développer la nouvelle fonctionnalité en TDD et l'appeler depuis la nouvelle méthode.

**Forme 2** (p. 70) : développer la nouvelle méthode en TDD, puis créer une méthode qui appelle la nouvelle et l'ancienne.

### Bilan

| Avantage | Coût |
|---|---|
| N'augmente pas la taille des méthodes existantes (p. 70) | Le nouveau comportement ne peut pas être **entrelacé** avec l'ancien : il passe avant ou après (p. 69) |
| Rend explicite l'indépendance des deux fonctionnalités (p. 70) | Oblige à inventer un nouveau nom pour l'ancien code — souvent mauvais (p. 70) |

Le livre assume le mauvais nom : `dispatchPayment()` calcule aussi la paie. Avec des tests, on extrairait `calculatePay()` et `dispatchPayment(amount)` séparément (p. 69-70). Sans tests, on accepte le nom provisoire.

## 5. Wrap Class — envelopper une classe

**Définition** : le pendant classe de `Wrap Method`. On crée une classe qui accepte l'originale en constructeur, fait le nouveau travail, puis délègue (p. 71).

### Deux formes

**Décorateur** — la classe wrapper implémente la même interface que l'originale, donc les clients ne voient pas la différence (p. 71-72). Le livre détaille le pattern sur `ToolController` : `raise`, `lower`, `step`, `on`, `off`, et des décorateurs empilables (`StepNotifyingController`, `AlarmingController`, `ACMEController`) (p. 72-73).

**Wrapper non décorateur** — une classe qui accepte l'objet, fait le travail, puis appelle l'original, utilisée seulement aux endroits où le comportement est voulu (p. 73-74).

### Quand choisir Wrap Class plutôt que Wrap Method

Deux cas, énoncés sans ambiguïté (p. 75) :

1. **Le comportement ajouté est complètement indépendant**, et on ne veut pas polluer la classe existante avec du comportement bas niveau ou sans rapport.
2. **La classe est devenue trop grosse** : on enveloppe pour « planter un pieu » et fournir une feuille de route aux changements futurs.

Le second cas est difficile à faire accepter : « if you can't present a compelling case to your coworkers, you might get beat up in the parking lot » (p. 75). L'argument de Feathers est que le plus gros obstacle à l'amélioration d'une grosse base, c'est **ce que le code existant fait croire** : si on travaille tous les jours dans du code laid, on croit qu'il le restera et que les petits gestes ne servent à rien (p. 75). Or, accumulés, ils changent le système en quelques mois (p. 75-76).

### Les étapes

1. Identifier la méthode à changer (p. 74).
2. Créer une classe qui accepte la classe à envelopper en argument du constructeur. Si l'instanciation du wrapper est difficile, utiliser `Extract Implementer` (p. 356) ou `Extract Interface` (p. 362) sur la classe enveloppée (p. 74).
3. Créer en TDD une méthode qui fait le nouveau travail, puis une méthode qui appelle la nouvelle et l'ancienne (p. 74).
4. Instancier le wrapper à l'endroit où le comportement est voulu (p. 74).

## 6. Sprout ou Wrap ? La règle de choix

Le livre réduit la différence à une phrase (p. 74-75) :

| Technique | Ce qu'on fait | Quand |
|---|---|---|
| **Sprout Method** | nouvelle méthode, appelée depuis l'existante | quand la méthode existante **communique un algorithme clair** au lecteur (p. 75) |
| **Wrap Method** | on renomme l'existante et on la remplace par une nouvelle qui fait le neuf puis appelle l'ancienne | quand la nouvelle fonctionnalité est **aussi importante** que l'ancienne (p. 75) |

Après un Wrap, on obtient souvent un nouvel algorithme de haut niveau (p. 75) :

```java
public void pay() {
  logPayment();
  Money amount = calculatePay();
  dispatchPayment(amount);
}
```

Et pour le niveau classe :

| Technique | Quand |
|---|---|
| **Sprout Class** | la classe source est impossible à instancier, ou la responsabilité est nouvelle (p. 63, 66) |
| **Wrap Class** | le comportement est indépendant et on ne veut pas polluer, ou la classe est trop grosse (p. 75) |

## 7. Chapitre 23 — Éditer sans filet

Le chapitre part d'une observation qui devrait arrêter tout agent : **le code ne casse pas tout seul**. « If you leave it alone, it never breaks. Short of the stray cosmic ray flipping a bit on your storage media, the only way it gets a fault is for someone to edit it » (p. 309).

Donc la seule source de défaut, c'est l'édition. Et le livre propose quatre disciplines pour réduire ce risque.

### 7.1 Hyperaware editing

Chaque frappe change le comportement ou ne le change pas (p. 310). Taper dans un commentaire : non. Taper dans un littéral de chaîne : oui, si le code est appelé. Changer un littéral numérique : oui, c'est un changement fonctionnel, pas un refactoring (p. 310).

« This is the meat of programming, knowing exactly what each of our keystrokes does » (p. 310). L'état visé n'est pas l'épuisement, c'est le **flow** : « a state in which you can just shut out the world and work sensitively with the code » (p. 310).

Ce qui rend cet état possible : un retour en moins d'une seconde. TDD et le pair programming le favorisent (p. 310).

### 7.2 Single-goal editing

La description du désastre est savoureuse : on commence une modification, on voit un nettoyage à faire, on saute dans une autre méthode, on découvre qu'elle doit changer aussi, et « the last three quarters of it involve fixing all of the code they broke in the previous quarter » (p. 311). Parfois c'est amusant. Ce n'est pas efficace.

La discipline est un mantra : « **Programming is the art of doing one thing at a time** » (p. 312). En binôme, la question rituelle est « What are you doing? » — si la réponse contient plus d'une chose, on en choisit une (p. 312).

Le dispositif concret : une **feuille de papier** à côté de l'écran où noter la méthode à traiter ensuite, et on finit l'édition en cours (p. 312).

### 7.3 Preserve Signatures

Les refactorings de cassage de dépendance sont « particularly error-prone » : ils copient, déplacent, créent des classes et des méthodes (p. 312). Et ils sont faits **sans tests**. D'où la règle : **ne pas changer les signatures**.

L'exemple est un aveu : Feathers a voulu « améliorer le design » en cassant une dépendance, en créant `OrderBatch` et `CompensationTarget` au passage, et a introduit des erreurs trouvées bien plus tard (p. 313). La version sûre garde les paramètres tels quels :

```java
public void process(List orders, int dailyTarget,
                    double interestRate, int compensationPercent) {
  processOrders(orders, dailyTarget, interestRate, compensationPercent);
}

private static void processOrders(List orders, int dailyTarget,
                                  double interestRate, int compensationPercent) {
  ...
}
```

La mécanique est un copier-coller de la liste d'arguments, en six gestes (p. 314) :

1. Copier toute la liste d'arguments dans le presse-papier.
2. Taper la déclaration de la nouvelle méthode avec `()`.
3. Coller la liste entre les parenthèses.
4. Taper l'appel avec `()`.
5. Coller la liste dans l'appel.
6. Supprimer les types, ne garder que les noms.

« When you do these moves over and over again, they become automatic and you can feel more confidence in your changes » (p. 314).

### 7.4 Lean on the Compiler

Dans un langage typé statiquement, on peut **provoquer** des erreurs de compilation pour trouver tous les endroits à changer. Deux étapes (p. 316) :

1. Altérer une déclaration pour causer des erreurs.
2. Naviguer vers les erreurs et corriger.

L'exemple : deux variables globales `domestic_exchange_rate` et `foreign_exchange_rate`. On crée une classe `Exchange` qui les contient, puis on compile ; chaque erreur indique un usage à réécrire en `exchange.domestic_exchange_rate` (p. 315).

**La limite est dangereuse** : l'héritage. Si on commente une méthode `getX()` dans une classe, le compilateur peut ne rien dire parce qu'une méthode `getX()` existe dans la superclasse (p. 316). On croit avoir trouvé tous les usages, et on n'a rien trouvé.

> « Lean on the Compiler is a powerful technique, but you have to know what its limits are; if you don't, you can end up making some serious mistakes. » (p. 316)

### 7.5 Le binôme n'est pas une option

« I insist that you pair when you use the dependency-breaking techniques I've described in this book » (p. 317). La raison est simple : « working in legacy code is surgery, and doctors never operate alone » (p. 317).

## 8. Ce que ces chapitres interdisent

| Erreur | Pourquoi elle est refusée | Page |
|---|---|---|
| « J'ai ajouté la méthode testée, donc la fonctionnalité est testée » | L'appel n'est pas couvert tant que la méthode source ne l'est pas | 59 |
| « Je fais le changement en ligne, c'est plus rapide » | Mélange deux opérations, attire le code suivant dans la même méthode | 60 |
| « Je renomme et je change le comportement dans le même pas » | Deux chapeaux ; en cas d'erreur, on ne sait pas lequel est en cause | 312 |
| « Je profite du cassage de dépendance pour améliorer le design » | C'est exactement l'erreur racontée p. 313 : erreurs trouvées tard, sans tests | 313 |
| « Le compilateur a tout trouvé » | Faux en présence d'héritage : une méthode homonyme dans la superclasse masque l'oubli | 316 |
| « Je ferai le tour des autres méthodes après » | Single-goal editing : on note, on finit, puis on y va | 312 |
| « Le binôme ralentit » | Il est exigé pour les techniques sans tests ; c'est la seule seconde paire | 317 |

## 9. Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| Une méthode contient un bloc neuf au milieu d'un ancien | Sprout Method ou Wrap Method, pas d'insertion en ligne | 60, 67 |
| Une classe de 15 responsabilités reçoit « juste une petite méthode » | Wrap Class, cas 2 : planter un pieu | 75 |
| Un diff renomme, déplace et ajoute | Trois choses ; single-goal editing interdit | 312 |
| Un refactoring sans test change une signature | Preserve Signatures : copier-coller la liste d'arguments | 312-314 |
| Un `#ifdef` ou une macro apparaît dans le code de production | Seam de prétraitement : coût de maintenance, dernier recours | 34 |
| Personne ne relit l'édition | Hyperaware editing suppose un feedback en secondes ou une seconde paire | 310, 317 |
