# Chapitres 3 et 4 — Sensing, separation et le modèle des seams (p. 21-44)

Deux chapitres qui fournissent le vocabulaire de tout le reste du livre. Le premier distingue **pourquoi** on casse une dépendance ; le second explique **où** on peut la casser sans éditer l'endroit du comportement. Sans ces deux distinctions, un agent confond « rendre le code testable » avec « réécrire le code ».

## 1. Les deux raisons de casser une dépendance

« Generally, when we want to get tests in place, there are two reasons to break dependencies: sensing and separation » (p. 21).

| Raison | Définition | Symptôme |
|---|---|---|
| **Sensing** | On casse pour **observer** une valeur que le code calcule, mais qu'on ne peut pas atteindre. | Le code fait quelque chose, mais aucun retour ne permet de savoir quoi. |
| **Separation** | On casse pour **exécuter** un morceau de code isolément. | On ne peut même pas instancier l'objet ou lancer la méthode dans un harnais. |

Aucune des deux n'est plus difficile que l'autre : « There is no clear answer » (p. 22). En pratique, on a souvent besoin des deux, et le livre les traite ensemble.

### L'exemple qui montre les deux à la fois

`NetworkBridge` prend un tableau d'`EndPoint` et, à la construction, ouvre des sockets et parle à du matériel réseau (p. 22). Deux problèmes simultanés :

- **separation** : créer un `NetworkBridge` déclenche des appels au matériel, donc on ne peut pas l'isoler ;
- **sensing** : une fois créé, rien ne dit ce que le bridge a fait aux endpoints.

On pourrait monter un cluster de matériel local, sniffer le réseau, etc. « Those solutions could work, but they are an awful lot of work » (p. 22). Et surtout, la logique qu'on veut changer n'a peut-être besoin d'aucun de ces dispositifs : c'est juste qu'on n'y a pas accès.

La leçon : **le coût de la dépendance n'est pas proportionnel à l'importance du code qu'elle cache**.

## 2. Les fake objects : la technique dominante du sensing

« A fake object is an object that impersonates some collaborator of your class when it is being tested » (p. 23).

Le livre donne l'exemple d'un `Sale` dans un système de point de vente : `scan(barcode)` doit afficher le nom et le prix sur l'afficheur de la caisse (p. 23). Si l'appel à l'API de l'afficheur est enterré dans `Sale`, impossible de savoir ce qui a été affiché.

La transformation se fait en trois temps (p. 23-24) :

1. **Extraire** le code de l'afficheur dans une classe `ArtR56Display` — le système fait exactement la même chose qu'avant.
2. **Extraire une interface** `Display` avec `showLine(String)`.
3. **Injecter** l'afficheur par le constructeur : `Sale(Display display)`.

On peut alors passer un `FakeDisplay` qui enregistre la dernière ligne, et écrire :

```java
FakeDisplay display = new FakeDisplay();
Sale sale = new Sale(display);
sale.scan("1");
assertEquals("Milk $3.99", display.getLastLine());
```

Le `FakeDisplay` est volontairement minimal : un champ `lastLine`, un `showLine` qui l'assigne, un `getLastLine` qui le rend (p. 25). « This is pretty slim behavior, but it helps us a lot » (p. 25).

### Fake ou mock ?

Le livre mentionne les mocks (p. 28) mais ne les met pas au premier plan. Un mock **déclare ses attentes** puis les vérifie (`verify()`) ; un fake **enregistre** et se laisse interroger. Le conseil est pragmatique : « mock object frameworks are not available in all languages, and simple fake objects suffice in most situations » (p. 28).

Pour un agent, la différence est opérationnelle : un fake se relit comme du code de test ordinaire, un mock impose de connaître le framework et couple le test à la séquence exacte des appels.

## 3. Le seam : la notion centrale

« A seam is a place where you can alter behavior in your program without editing in that place » (p. 31).

La définition est contre-intuitive, et c'est tout son intérêt. Reprenons `CAsyncSslRec::Init()` (p. 30-31) : on veut exécuter toute la méthode **sauf** `PostReceiveError(SOCKETCALLBACK, SSL_FAILURE)`, qui parle à un autre sous-système. La solution évidente — supprimer la ligne — est interdite : le code de production doit rester le même.

Un seam, c'est donc un endroit où **le comportement peut changer sans que le texte de cet endroit change**. Dans l'exemple, on ajoute une méthode virtuelle `PostReceiveError` à la classe, et une sous-classe de test la redéfinit (p. 31-33).

### L'enabling point

« Every seam has an enabling point, a place where you can make the decision to use one behavior or another » (p. 36).

C'est la moitié la plus utile de la notion. Un seam sans enabling point n'est pas exploitable. Dans l'exemple du préprocesseur, le seam est le `#include` ; l'enabling point est le `#define TESTING` (p. 36). Dans l'exemple Java de `FitFilter`, le seam est le `new Parse(...)` ; l'enabling point est le **classpath** (p. 38). Dans l'exemple objet, le seam est l'appel `cell.Recalculate()` ; l'enabling point est **l'argument passé à la méthode** (p. 42).

Un agent qui dit « j'ai trouvé le seam » sans nommer l'enabling point n'a rien trouvé.

## 4. Les trois familles de seams

Feathers les présente dans l'ordre où le texte du programme devient du code exécutable (p. 33) : avant compilation, à l'édition de liens, à l'exécution.

### 4.1 Seams de prétraitement

**Mécanisme** : le préprocesseur remplace du texte avant que le compilateur le voie (p. 33). En C et C++, on peut donc substituer un appel de fonction par une macro.

L'exemple canonique est `db_update` (p. 34-36) : une fonction qui parle directement à la base. On introduit un fichier `localdefs.h` qui, sous `#ifdef TESTING`, redéfinit `db_update` en macro qui enregistre ses arguments dans des variables globales :

```c
#ifdef TESTING
struct DFHLItem *last_item = NULL;
int last_account_no = -1;
#define db_update(account_no,item) \
  {last_item = (item); last_account_no = (account_no);}
#endif
```

| Propriété | Valeur |
|---|---|
| **Enabling point** | une définition de préprocesseur (`TESTING`) |
| **Avantage** | puissant, ne touche pas au code appelant |
| **Coût** | le code de test et le code de production divergent ; les macros masquent des bugs ; difficile à maintenir |
| **Quand l'utiliser** | C/C++ uniquement, quand les dépendances sont omniprésentes et qu'il n'y a pas mieux |

Feathers est explicite sur le coût : les directives de compilation conditionnelle « pretty much force you to maintain several different programs in the same source code » (p. 34).

### 4.2 Seams de link

**Mécanisme** : le linker (ou le chargeur de classes) résout les appels vers d'autres fichiers. En substituant la bibliothèque ou le classpath, on change l'implémentation sans toucher au source (p. 36-37).

Deux variantes :

- **Linkage dynamique** — en Java, on crée des classes de même nom dans un autre répertoire et on change le classpath (p. 37-38). Enabling point : le classpath.
- **Linkage statique** — en C/C++, on crée une bibliothèque de stubs et on modifie le script de build pour lier celle-ci en test (p. 38). Enabling point : le makefile ou la configuration de l'IDE.

L'exemple de la bibliothèque graphique est le plus parlant (p. 38-40) : `drawText`, `drawLine` et consorts sont remplacés par des stubs vides, ou par des stubs qui empilent les appels dans une file `actions` pour le sensing.

| Propriété | Valeur |
|---|---|
| **Enabling point** | hors du texte du programme : build, classpath, script de déploiement |
| **Avantage** | permet de remplacer une bibliothèque entière, y compris tierce |
| **Coût** | « somewhat hard to notice » (p. 40) ; il faut maintenir un build de test ; les stubs doivent renvoyer des valeurs plausibles |
| **Règle** | rendre la différence test/production **évidente** (p. 40) |

### 4.3 Seams d'objet

**Mécanisme** : en objet, un appel `cell.Recalculate()` ne dit pas **quelle** implémentation s'exécute. Si on peut changer l'objet pointé sans changer l'appel, l'appel est un seam (p. 40-41).

C'est la famille la plus utile en POO, et le livre le dit sans détour : « Object seams are pretty much the most useful seams available in object-oriented programming languages » (p. 40).

Mais **tous les appels de méthode ne sont pas des seams**. Le contre-exemple est net (p. 41) :

```java
Cell cell = new FormulaCell(this, "A1", "=A2+A3");
cell.Recalculate();
```

L'objet est créé dans la même méthode : aucun enabling point, donc aucun seam. Le même appel devient un seam dès que `cell` arrive en paramètre (p. 42) :

```java
public Spreadsheet buildMartSheet(Cell cell) {
  ...
  cell.Recalculate();
}
```

L'enabling point est **la liste d'arguments**.

Le cas de la méthode statique privée est plus subtil (p. 42-43) : `Recalculate(cell)` statique n'est pas un seam ; mais si on retire `static` et qu'on la rend `protected`, on peut la redéfinir dans une sous-classe de test — le seam est créé par le changement de visibilité, l'enabling point est la création d'une instance de la sous-classe.

## 5. Choisir son seam

Le livre termine par une hiérarchie de préférence (p. 44) :

> « In general, object seams are the best choice in object-oriented languages. Preprocessing seams and link seams can be useful at times but they are not as explicit as object seams. In addition, tests that depend upon them can be hard to maintain. I like to reserve preprocessing seams and link seams for cases where dependencies are pervasive and there are no better alternatives. »

| Situation | Seam à privilégier | Pourquoi |
|---|---|---|
| Classe dont on contrôle le source | **objet** | explicite, local, lisible dans le test |
| Appel à une méthode d'une classe qu'on peut modifier | **objet** (méthode `protected`, sous-classe de test) | pas de build séparé |
| Paramètre d'une API tierce scellée | **objet** via `Adapt Parameter` (p. 326) | on ne peut pas extraire d'interface d'une classe `final` |
| Bibliothèque entière, dépendance omniprésente | **link** | remplacer la bibliothèque coûte moins cher que wrapper chaque appel |
| C/C++ sans objet, macro déjà présente | **prétraitement** | dernier recours, maintenable seulement si localisé |

### Le test de décision

```
Je veux changer un comportement en test sans éditer cet endroit.
├─ Puis-je passer un autre objet ?           → seam d'objet (le meilleur)
├─ Puis-je changer une visibilité / sous-classer ? → seam d'objet
├─ Puis-je changer le classpath ou le build ? → seam de link (coûteux)
└─ Puis-je définir une macro ?               → seam de prétraitement (dernier recours)
```

Si aucune réponse n'est oui, ce n'est pas un seam : il faut d'abord **créer** l'enabling point, ce qui est précisément le travail du catalogue (`06`).

## 6. Ce que ces chapitres interdisent

| Erreur | Pourquoi elle est refusée | Page |
|---|---|---|
| « Je supprime la ligne pour tester, je la remets après » | Le source doit être identique en production et en test ; sinon on ne teste pas le code livré | 31 |
| « J'ai trouvé le seam » (sans enabling point) | Un seam sans enabling point n'est pas exploitable | 36 |
| « Tous les appels de méthode sont des seams » | Un objet créé localement n'offre aucun enabling point | 41 |
| « J'utilise le préprocesseur parce que c'est plus rapide » | Coût de maintenance élevé, bugs masqués ; réservé aux cas désespérés | 34, 44 |
| « Le seam de link est invisible, donc pratique » | Justement : « somewhat hard to notice » ; il faut rendre la différence évidente | 40 |

## 7. Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| On ne peut pas dire si le test observe ou exécute | On n'a pas nommé sensing vs separation, donc on ne sait pas quoi casser | 21 |
| Un fake connaît la séquence exacte des appels | C'est un mock ; plus fragile qu'un fake qui enregistre | 28 |
| Un test dépend d'un `#define` ou d'un classpath | Seam peu explicite, à réserver aux dépendances omniprésentes | 44 |
| Un seam est créé par un objet construit dans la méthode testée | Ce n'est pas un seam : pas d'enabling point | 41 |
| Le code de test duplique une définition de production | C'est un `Definition Completion` ou un stub de link : dette de maintenance explicite | 38, 130 |
