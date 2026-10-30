# Chapitre 25 — Le catalogue des techniques de cassage de dépendance (p. 325-414)

Le chapitre le plus dense du livre : **24 refactorings** pour rendre du code testable. C'est un catalogue, pas un cours. Chaque technique a une mécanique, un *enabling point* et un coût. Un agent doit y entrer par le problème, pas par le nom.

## 1. L'avertissement d'entrée

Trois phrases du chapitre 25 cadrent tout le reste.

> « These techniques do not immediately make your design better. In fact, if you have good design sense, some of these techniques will make you flinch. » (p. 325)

> « Technically, these techniques are refactorings — each of them preserves behavior. But unlike most refactorings written up in the industry so far, these refactorings are intended to be done without tests, to get tests in place. » (p. 325)

> « This doesn't mean that they are completely safe. » (p. 325)

Le mode d'emploi est donc : **faire le pas le plus petit possible**, avec `Preserve Signatures` (p. 312) et `Lean on the Compiler` (p. 315), puis nettoyer sous les tests. Le catalogue produit du **testable**, pas du **beau**. Le beau vient après, avec des tests (p. 325).

Deux avertissements spécifiques à retenir avant de lire le catalogue :

| Avertissement | Où |
|---|---|
| `Adapt Parameter` **ne préserve pas les signatures** : « Use extra care » | p. 328 |
| `Supersede Instance Variable` peut casser la gestion des ressources | p. 117, 404 |
| `Lean on the Compiler` rate les usages masqués par l'héritage | p. 316 |
| `Extract and Override Factory Method` ne marche pas dans un constructeur C++ | p. 350 |
| `Definition Completion` et `Link Substitution` imposent un **build séparé** | p. 338, 377 |

## 2. Choisir par le problème

```
Qu'est-ce qui m'empêche d'écrire le test ?
├─ Un paramètre que je ne peux pas construire
│  ├─ je contrôle sa classe            → Extract Interface (362)
│  ├─ je ne la contrôle pas / scellée  → Adapt Parameter (326)
│  └─ seules quelques valeurs servent  → Primitivize Parameter (385)
├─ Le constructeur crée l'objet gênant
│  ├─ je peux ajouter un paramètre     → Parameterize Constructor (379)
│  ├─ la création est dans une méthode → Parameterize Method (383)
│  ├─ c'est dans le constructeur, Java → Extract and Override Factory Method (350)
│  ├─ c'est dans le constructeur, C++  → Extract and Override Getter (352)
│  └─ le constructeur fait trop de choses → Supersede Instance Variable (404)
├─ Un appel précis a un effet de bord
│  ├─ c'est un appel de méthode        → Extract and Override Call (348)
│  ├─ c'est un appel statique/global   → Extract and Override Call (348)
│  └─ beaucoup d'appels au même global → Replace Global Reference with Getter (399)
├─ La méthode est privée ou dépend de l'instance
│  ├─ elle n'utilise pas l'instance    → Expose Static Method (345)
│  ├─ elle est longue et utilise l'instance → Break Out Method Object (330)
│  ├─ le cluster est indépendant des dépendances → Pull Up Feature (388)
│  └─ les dépendances sont dispersées  → Push Down Dependency (392)
├─ Un global / singleton bloque l'isolation
│  ├─ un seul singleton                → Introduce Static Setter (372)
│  ├─ des tableaux/globals groupés     → Encapsulate Global References (339)
│  └─ des méthodes statiques utilitaires → Introduce Instance Delegator (369)
├─ La classe de bibliothèque est scellée → Adapt Parameter (326)
└─ Aucun seam objet disponible (C, C++)
   ├─ je peux redéfinir la définition  → Definition Completion (337)
   ├─ je peux remplacer la bibliothèque → Link Substitution (377)
   ├─ j'ai des pointeurs de fonction   → Replace Function with Function Pointer (396)
   ├─ le langage a des génériques      → Template Redefinition (408)
   └─ le langage est interprété        → Text Redefinition (412)
```

## 3. Groupe A — Les paramètres

### `Adapt Parameter` (p. 326)

**Problème** : le paramètre est d'un type bas niveau ou d'une API tierce, et `Extract Interface` est impossible (on ne peut pas extraire une interface d'une interface standard comme `HttpServletRequest`) ou contre-productif.

**Mécanique** : créer une interface étroite qui exprime **le besoin du code**, pas l'API. `populate(HttpServletRequest)` devient `populate(ParameterSource)` avec `getParameterForName` qui retourne **un** `String` au lieu d'un tableau (p. 327). Un adaptateur de production enveloppe l'API (`ServletParameterSource`), un fake de test l'implémente.

| Élément | Valeur |
|---|---|
| **Enabling point** | le type du paramètre (on passe l'interface) |
| **Avantage** | coupe la dépendance à l'API **et** améliore la communication : « interfaces that communicate responsibilities rather than implementation details » (p. 327) |
| **Risque** | **ne préserve pas les signatures** ; si l'interface simplifiée s'éloigne trop de l'originale, bugs subtils (p. 328) |
| **Quand** | paramètre scellé, API à 23 méthodes, dépendance à une technologie |

### `Primitivize Parameter` (p. 385)

**Problème** : les classes du domaine ont des dépendances transitives monstrueuses ; instancier un `Sequence` « suck the world into our test harness ».

**Mécanique** : extraire une fonction libre qui travaille sur une **représentation primitive** — ici `vector<unsigned int>` de durées — et faire déléguer la méthode d'origine :

```cpp
bool Sequence::hasGapFor(Sequence& pattern) const {
    vector<unsigned int> base = getDurationsCopy();
    vector<unsigned int> pat = pattern.getDurationsCopy();
    return SequenceHasGapFor(base, pat);
}
```

| Élément | Valeur |
|---|---|
| **Enabling point** | une fonction libre sur des primitives |
| **Avantage** | on teste l'algorithme sans le domaine |
| **Coût** | il faut écrire la conversion domaine → primitives, et la maintenir |
| **Quand** | le calcul ne dépend que de quelques valeurs simples |

## 4. Groupe B — La création d'objets

### `Parameterize Constructor` (p. 379)

**Problème** : le constructeur fait `new MailReceiver()`.

**Mécanique** : ajouter un constructeur qui accepte l'objet, et garder l'ancien qui délègue :

```java
public MailChecker(int checkPeriodSeconds) {
    this(new MailReceiver(), checkPeriodSeconds);
}
public MailChecker(MailReceiver receiver, int checkPeriodSeconds) { ... }
```

| Élément | Valeur |
|---|---|
| **Enabling point** | la liste d'arguments du constructeur |
| **Avantage** | **les clients existants ne changent pas** (p. 379) ; c'est ce qui rend la technique sûre sans tests |
| **Coût** | les clients peuvent devenir dépendants d'un type qui n'était pas dans l'interface (p. 384) |
| **Quand** | la dépendance est créée dans le constructeur et on contrôle la classe |

### `Parameterize Method` (p. 383)

**Problème** : la création est dans une méthode ordinaire, pas dans un constructeur.

**Mécanique** : même principe, avec une méthode de transfert qui garde l'ancienne signature :

```cpp
void TestCase::run() { run(new TestResult); }
void TestCase::run(TestResult *result) { ... }
```

| Élément | Valeur |
|---|---|
| **Enabling point** | la liste d'arguments de la méthode |
| **Coût** | méthodes supplémentaires qui distraient (p. 126) ; nouveaux types exposés à l'interface |
| **Alternative** | `Extract and Override Factory Method` si le nouveau type ne doit pas fuiter |

### `Extract and Override Factory Method` (p. 350)

**Problème** : la création est dans le constructeur, et on ne veut pas changer la signature publique.

**Mécanique** : extraire la création dans une méthode `protected` (`makeTransactionManager()`), puis sous-classer pour la redéfinir (p. 351).

| Élément | Valeur |
|---|---|
| **Enabling point** | la sous-classe de test |
| **Avantage** | ne change pas l'interface publique |
| **Limite** | **impossible en C++** : un constructeur de base ne peut pas appeler une fonction virtuelle de la classe dérivée (p. 350) |
| **Alternative C++** | `Extract and Override Getter` ou `Supersede Instance Variable` |

### `Extract and Override Getter` (p. 352)

**Problème** : même chose, en C++, ou l'objet n'est créé qu'à la demande.

**Mécanique** : introduire un **getter paresseux** qui crée l'objet au premier appel, remplacer tous les usages du champ par le getter, puis sous-classer pour retourner un fake (p. 353) :

```cpp
TransactionManager *getTransactionManager() const {
    if (tm == 0) { tm = new TransactionManager(reader, persister); }
    return tm;
}
```

| Élément | Valeur |
|---|---|
| **Enabling point** | la sous-classe qui redéfinit le getter |
| **Risque** | un usage du champ **avant** initialisation ; d'où la règle : tout le code doit passer par le getter (p. 354) |
| **Quand** | C++, création dans le constructeur, pas de travail après la création |

### `Supersede Instance Variable` (p. 404)

**Problème** : le constructeur construit plusieurs objets et fait un travail qu'on veut observer.

**Mécanique** : ajouter un setter qui remplace l'instance après construction (p. 117).

| Élément | Valeur |
|---|---|
| **Enabling point** | l'appel au setter après construction |
| **Risque** | **élevé** : en C++ il faut `delete` l'ancien, et le destructeur peut détruire des objets passés au constructeur ; en Java/C#, les objets remplacés peuvent gérer des ressources (p. 117) |
| **Règle** | ne **jamais** utiliser le setter en production |
| **Quand** | dernier recours, surtout en C++ quand les autres techniques ne s'appliquent pas |

## 5. Groupe C — Les méthodes et les classes

### `Extract Interface` (p. 362)

**Problème** : une dépendance sur une classe concrète qu'on contrôle.

**Mécanique** : créer une interface avec les méthodes utilisées dans ce contexte, la faire implémenter par la classe, passer l'interface. Trois façons : outil automatique, extraction incrémentale, copier-coller des déclarations (p. 362).

| Élément | Valeur |
|---|---|
| **Enabling point** | le type déclaré (interface au lieu de classe) |
| **Avantage** | **l'une des plus sûres** : « If you get a step wrong, the compiler tells you immediately » (p. 362) |
| **Coût** | une interface de plus ; le rapport un-pour-un encombre le design (p. 134) |
| **Quand** | par défaut, quand la classe est sous contrôle |

### `Extract Implementer` (p. 356)

**Problème** : on veut une interface, mais **le nom parfait est déjà celui de la classe**.

**Mécanique** : copier la classe en `ProductionModelNode`, vider la classe d'origine de ses données et méthodes concrètes, rendre ses méthodes publiques **pures virtuelles** (p. 356-357). La classe d'origine devient l'interface ; l'implémenteur porte le nom de production.

| Élément | Valeur |
|---|---|
| **Enabling point** | le type déclaré |
| **Avantage** | garde le bon nom pour l'interface, sans préfixe `I` artificiel (p. 356) |
| **Coût** | deux déclarations à maintenir ; en C++, destructeur virtuel pur à définir |
| **Quand** | pas d'outil de refactoring, et le nom de classe est le bon nom d'interface |

### `Subclass and Override Method` (p. 401)

**Problème** : un appel précis a un effet de bord, ou la méthode est privée.

**Mécanique** : rendre la méthode `protected` (ou publique), puis la redéfinir dans une sous-classe de test (p. 401).

> « Subclass and Override Method is a core technique for breaking dependencies in object-oriented programs. In fact, many of the other dependency-breaking techniques in this chapter are variations on it. » (p. 401)

| Élément | Valeur |
|---|---|
| **Enabling point** | la sous-classe instanciée dans le test |
| **Avantage** | modification minimale : changer une visibilité (p. 402) |
| **Limite** | dépend du **découpage** de la classe : si l'effet de bord est mêlé à la logique, il faut d'abord extraire (p. 136) |
| **Quand** | la dépendance est isolée dans une méthode identifiable |

### `Extract and Override Call` (p. 348)

**Problème** : **un seul** appel de méthode ou de fonction statique gêne.

**Mécanique** : extraire l'appel dans une méthode `protected` locale, puis la redéfinir (p. 348) :

```java
protected List formStyles(StyleTemplate template, int id) {
    return StyleMaster.formStyles(template, id);
}
```

| Élément | Valeur |
|---|---|
| **Enabling point** | la sous-classe qui redéfinit la méthode extraite |
| **Avantage** | « very useful » ; idéal pour un appel statique isolé (p. 349) |
| **Quand ne pas** | s'il y a **beaucoup** d'appels au même global → `Replace Global Reference with Getter` (p. 349) |

### `Expose Static Method` (p. 345)

**Problème** : la classe est impossible à instancier, mais la méthode **n'utilise ni données ni méthodes d'instance**.

**Mécanique** : rendre la méthode `public static` (p. 345).

| Élément | Valeur |
|---|---|
| **Enabling point** | l'appel statique depuis le test |
| **Avantage** | aucun objet à construire |
| **Argument de légitimité** | « the static area of a class isn't really part of the class » (p. 346) ; une méthode statique prouve qu'elle ne touche pas aux données privées |
| **Quand** | méthode courte, sans état |

### `Break Out Method Object` (p. 330)

**Problème** : méthode longue, qui **utilise** l'instance, dans une classe impossible à instancier.

**Mécanique** : déplacer la méthode dans une nouvelle classe « method object ». Le constructeur prend une référence à l'original **et** les arguments de la méthode, en `Preserve Signatures` (p. 331). Les variables locales deviennent des champs. Puis on compile et on corrige les erreurs une à une.

Sept étapes (p. 335-336) : créer la classe, le constructeur, les champs, une méthode d'exécution vide, copier le corps, `Lean on the Compiler`, puis remplacer le corps de la méthode d'origine par la création de l'objet.

| Élément | Valeur |
|---|---|
| **Enabling point** | la nouvelle classe, instanciable |
| **Coût** | des détails privés deviennent publics ; structure « odd » au départ (p. 334) |
| **Quand** | méthode longue, dépendante de l'instance, classe non instanciable |

### `Pull Up Feature` (p. 388)

**Problème** : un **cluster** de méthodes est indépendant des mauvaises dépendances de la classe.

**Mécanique** : remonter le cluster dans une superclasse abstraite ; les dépendances gênantes restent dans la classe fille (p. 389).

| Élément | Valeur |
|---|---|
| **Enabling point** | la sous-classe de test de la superclasse |
| **Avantage** | pas besoin de casser chaque dépendance |
| **Coût** | une classe abstraite de plus ; les champs protégés remontent |
| **Quand** | les méthodes à tester n'utilisent **aucune** dépendance gênante |

### `Push Down Dependency` (p. 392)

**Problème** : les dépendances gênantes sont **dispersées** dans la classe, pas isolées dans un appel.

**Mécanique** : rendre la classe **abstraite**, pousser les dépendances dans une sous-classe de production, et sous-classer l'abstraite pour les tests (p. 392).

```cpp
class OffMarketTradeValidator : public TradeValidator {
protected:
    virtual void showMessage() = 0;   // poussé en bas
    ...
};
class WindowsOffMarketTradeValidator : public OffMarketTradeValidator { ... };
```

| Élément | Valeur |
|---|---|
| **Enabling point** | la sous-classe de test de la classe abstraite |
| **Avantage** | sépare l'UI/le matériel du domaine |
| **Coût** | une classe abstraite et une classe de production ; le nom de la classe change de rôle |
| **Quand** | dépendances omniprésentes, `Subclass and Override Method` insuffisant |

## 6. Groupe D — Statiques, globals, singletons

### `Encapsulate Global References` (p. 339)

**Problème** : des globals (ici deux tableaux de frames) sont utilisés par plusieurs classes et ne peuvent pas devenir des champs d'une seule.

**Mécanique** : créer une classe « intelligente » qui contient les globals, puis y déplacer les méthodes qui les manipulent (p. 339-340).

> « If several globals are always used or are modified near each other, they belong in the same class. » (p. 339)

| Élément | Valeur |
|---|---|
| **Enabling point** | l'instance de la nouvelle classe |
| **Avantage** | nomme un concept et prépare le déplacement des méthodes |
| **Coût** | refactoring plus large que les autres ; il faut trouver le bon nom |
| **Quand** | plusieurs globals vont ensemble |

### `Replace Global Reference with Getter` (p. 399)

**Problème** : **beaucoup** d'appels au même global ou à la même méthode statique.

**Mécanique** : introduire un getter `protected` qui retourne le global, remplacer **tous** les accès par le getter, puis sous-classer pour retourner un fake (p. 399-400) :

```java
protected Inventory getInventory() { return Inventory.getInventory(); }
```

| Élément | Valeur |
|---|---|
| **Enabling point** | la sous-classe qui redéfinit le getter |
| **Avantage** | un seul point à override pour de nombreux appels |
| **Coût** | il faut remplacer **chaque** accès ; oubli = dépendance résiduelle |
| **Quand** | plusieurs appels au même global (sinon `Extract and Override Call`) |

### `Introduce Static Setter` (p. 372)

**Problème** : un singleton bloque l'isolation des tests.

**Mécanique** : ajouter un setter statique qui remplace l'instance (`setTestingInstance`), ou un `resetForTesting()` (p. 121-122). Si besoin, rendre le constructeur `protected` et sous-classer (p. 124), ou extraire une interface du singleton (p. 125).

| Élément | Valeur |
|---|---|
| **Enabling point** | l'appel au setter dans `setUp` |
| **Avantage** | débloque les dépendances globales étendues |
| **Limite** | « it doesn't do much to get past the global dependencies » (p. 126) : on rend testable, on ne corrige pas le design |
| **Quand** | singleton, plusieurs classes dépendantes |

### `Introduce Instance Delegator` (p. 369)

**Problème** : une classe **utilitaire** ne contient que des méthodes statiques (« static cling »), et on ne peut pas substituer un comportement.

**Mécanique** : ajouter une méthode d'instance qui délègue à la méthode statique, puis remplacer les appels statiques par des appels sur une instance passée (p. 369-370) :

```java
public void updateBalance(int userID, Money amount) {
    updateAccountBalance(userID, amount);
}
```

| Élément | Valeur |
|---|---|
| **Enabling point** | l'instance de la classe utilitaire |
| **Avantage** | ouvre un seam objet là où il n'y en avait pas |
| **Coût** | il faut pouvoir créer et passer l'instance (p. 370) |
| **Quand** | classe de méthodes statiques, comportement à substituer |

## 7. Groupe E — Langages et build

### `Definition Completion` (p. 337)

**Problème** : en C/C++, la déclaration est séparée de la définition ; une méthode déclarée dans l'en-tête tire ses dépendances.

**Mécanique** : inclure l'en-tête dans le fichier de test et fournir **une définition de remplacement** pour les méthodes gênantes (p. 337) :

```cpp
void CLateBindingDispatchDriver::BindName(int id, OLECHAR FAR *name) {}
```

| Élément | Valeur |
|---|---|
| **Enabling point** | le fichier de test qui complète la définition |
| **Coût** | **build séparé obligatoire** (conflit à l'édition de liens), deux jeux de définitions à maintenir, débogueur à configurer (p. 338) |
| **Quand** | C/C++, classe énorme, dépendances sévères ; « I don't recommend using Definition Completion » en général (p. 338) |

### `Link Substitution` (p. 377)

**Problème** : en procédural (C), on ne peut pas substituer une fonction par une autre.

**Mécanique** : créer une bibliothèque de doublures avec les mêmes signatures, et lier celle-ci en test (p. 377). Les doublures peuvent enregistrer leurs arguments pour le sensing.

| Élément | Valeur |
|---|---|
| **Enabling point** | le script de build / l'édition de liens |
| **Avantage** | remplace une bibliothèque entière, y compris tierce |
| **Coût** | seam peu visible ; build de test à maintenir ; stubs à faire plausibles (p. 40) |
| **Quand** | C, dépendance de bibliothèque omniprésente |

### `Replace Function with Function Pointer` (p. 396)

**Problème** : en C, on veut substituer une fonction sans changer le build.

**Mécanique** : remplacer l'appel direct par un appel à travers un pointeur de fonction, et initialiser le pointeur différemment en test (p. 396).

| Élément | Valeur |
|---|---|
| **Enabling point** | l'initialisation du pointeur de fonction |
| **Avantage** | pas de changement de build ; permet aussi de varier l'implémentation en production |
| **Coût** | les pointeurs de fonction sont considérés comme risqués par certaines équipes (p. 396) |
| **Quand** | C, quelques fonctions à substituer |

### `Template Redefinition` (p. 408)

**Problème** : en C++, une classe utilise un type concret (`CSocket`) qu'on ne peut pas instancier en test.

**Mécanique** : transformer la classe en template sur ce type, puis instancier avec un fake dans le test ; un `typedef` garde l'ancien nom (p. 408-409) :

```cpp
template<typename SOCKET> class AsyncReceptionPortImpl { ... };
typedef AsyncReceptionPortImpl<CSocket> AsyncReceptionPort;
```

| Élément | Valeur |
|---|---|
| **Enabling point** | le paramètre de type du template |
| **Avantage** | le `typedef` évite de changer toutes les références |
| **Coût** | la classe devient un template ; compilation plus lourde |
| **Quand** | C++ avec génériques, dépendance sur un type concret |

### `Text Redefinition` (p. 412)

**Problème** : dans un langage interprété, une méthode a un effet de bord.

**Mécanique** : rouvrir la classe dans le fichier de test et redéfinir la méthode (p. 412) :

```ruby
class Account
  def report_deposit(value)
  end
end
```

| Élément | Valeur |
|---|---|
| **Enabling point** | la redéfinition dans le fichier de test |
| **Risque** | la redéfinition **persiste jusqu'à la fin du programme** ; un test peut hériter de la redéfinition d'un autre (p. 413) |
| **Quand** | Ruby ou langage interprété ; en C/C++, c'est le seam de prétraitement (p. 413) |

## 8. Tableau récapitulatif des 24 techniques

| # | Technique | Page | Enabling point | Risque principal |
|---|---|---|---|---|
| 1 | `Adapt Parameter` | 326 | type du paramètre | ne préserve pas les signatures |
| 2 | `Break Out Method Object` | 330 | nouvelle classe | expose des détails privés |
| 3 | `Definition Completion` | 337 | fichier de test | build séparé, définitions dupliquées |
| 4 | `Encapsulate Global References` | 339 | instance de la classe | refactoring large, nom à trouver |
| 5 | `Expose Static Method` | 345 | appel statique | change la visibilité publique |
| 6 | `Extract and Override Call` | 348 | sous-classe | un seul appel à la fois |
| 7 | `Extract and Override Factory Method` | 350 | sous-classe | impossible en C++ |
| 8 | `Extract and Override Getter` | 352 | sous-classe | usage avant initialisation |
| 9 | `Extract Implementer` | 356 | type déclaré | deux déclarations à maintenir |
| 10 | `Extract Interface` | 362 | type déclaré | une interface de plus |
| 11 | `Introduce Instance Delegator` | 369 | instance utilitaire | il faut pouvoir la créer |
| 12 | `Introduce Static Setter` | 372 | setter dans `setUp` | ne corrige pas le design |
| 13 | `Link Substitution` | 377 | build / link | seam invisible |
| 14 | `Parameterize Constructor` | 379 | arguments du constructeur | expose de nouveaux types |
| 15 | `Parameterize Method` | 383 | arguments de la méthode | méthodes en trop |
| 16 | `Primitivize Parameter` | 385 | fonction libre | conversion à maintenir |
| 17 | `Pull Up Feature` | 388 | sous-classe de l'abstraite | classe abstraite de plus |
| 18 | `Push Down Dependency` | 392 | sous-classe de l'abstraite | deux classes, rôle renommé |
| 19 | `Replace Function with Function Pointer` | 396 | init du pointeur | pointeurs jugés risqués |
| 20 | `Replace Global Reference with Getter` | 399 | sous-classe | chaque accès à remplacer |
| 21 | `Subclass and Override Method` | 401 | sous-classe | dépend du découpage |
| 22 | `Supersede Instance Variable` | 404 | setter après construction | gestion des ressources |
| 23 | `Template Redefinition` | 408 | paramètre de type | compilation plus lourde |
| 24 | `Text Redefinition` | 412 | redéfinition dans le test | persiste jusqu'à la fin |

## 9. Ce que le catalogue interdit

| Erreur | Pourquoi elle est refusée | Page |
|---|---|---|
| « Je choisis la technique qui donne le plus beau design » | Le catalogue sert à tester, pas à embellir ; le design vient après | 325 |
| « Ces refactorings sont sûrs puisqu'ils préservent le comportement » | Faits **sans tests** : « not completely safe » | 325 |
| « J'utilise `Adapt Parameter` comme les autres » | Il ne préserve pas les signatures ; risque de bug subtil | 328 |
| « `Supersede Instance Variable` est pratique, je l'utilise partout » | Fuites de ressources, destructeurs ; l'auteur l'évite | 117 |
| « `Lean on the Compiler` a trouvé tous les usages » | Faux avec l'héritage : une méthode homonyme masque l'oubli | 316 |
| « `Definition Completion` est plus simple qu'une interface » | Build séparé + définitions dupliquées à maintenir | 338 |
| « Je redéfinis la méthode en Ruby et j'oublie » | La redéfinition persiste pour tout le programme | 413 |
| « J'applique `Extract Interface` à chaque classe de la hiérarchie » | Rapport un-pour-un, design encombré | 134 |

## 10. Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| On cherche la « bonne » technique avant d'avoir écrit le test | Essayer d'abord ; le compilateur révèle l'obstacle | 107 |
| La technique choisie change une signature | Vérifier qu'elle n'est pas `Adapt Parameter`, ou accompagner d'un binôme | 328 |
| Un setter de test est appelé en production | `Supersede`/`Static Setter` sont des techniques de test | 117, 123 |
| Le build de test exige un exécutable séparé | `Definition Completion`/`Link Substitution` : coût de maintenance assumé | 338, 377 |
| Un test dépend d'une redéfinition globale | `Text Redefinition` fuit entre les tests | 413 |
| On empile les interfaces une-pour-une | Signe qu'on aurait dû utiliser `Adapt Parameter` ou `Subclass and Override` | 134 |
| La classe devient abstraite juste pour tester | `Push Down Dependency` : vérifier que la séparation UI/domaine a du sens | 392 |
| Un `protected` apparaît uniquement pour le test | Acceptable, mais c'est une dette à rembourser après les tests | 140, 402 |
