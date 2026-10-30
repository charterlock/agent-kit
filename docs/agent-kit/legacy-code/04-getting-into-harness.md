# Chapitres 9 et 10 — Entrer dans le harnais de test (p. 105-150)

Le cœur opératoire du livre. Tant qu'une classe ne peut pas être instanciée et qu'une méthode ne peut pas être exécutée dans un test, il n'y a pas de filet — et sans filet, pas de changement sûr. Ces deux chapitres sont un **catalogue de cas** : chaque situation concrète, la technique qui en sort, et le prix à payer.

La règle d'entrée est donnée au chapitre 9 (p. 105) : **essayer d'abord**. On écrit le test de construction, on laisse le compilateur dire ce qui manque, et on découvre le vrai obstacle au lieu de le supposer.

```java
public void testCreate() {
    CreditValidator validator = new CreditValidator();
}
```

> « The best way to see if you will have trouble instantiating a class in a test harness is to just try to do it. » (p. 107)

## 1. Les quatre problèmes du chapitre 9

Feathers les énumère dès la première page (p. 105) :

1. **Les objets de la classe ne peuvent pas être créés facilement.**
2. **Le harnais de test ne compile pas facilement avec la classe dedans.**
3. **Le constructeur qu'on doit utiliser a de mauvais effets de bord.**
4. **Un travail significatif se fait dans le constructeur, et il faut l'observer.**

Les sept cas qui suivent sont des instances de ces quatre problèmes. Un agent qui sait lequel des quatre il rencontre choisit plus vite sa technique.

## 2. Cas 1 — Le paramètre irritant (p. 106-112)

### Le problème

`CreditValidator` prend trois paramètres (p. 106) :

```java
public CreditValidator(RGHConnection connection,
                       CreditMaster master,
                       String validatorID)
```

- `CreditMaster` charge un fichier en lecture seule : **pas un problème** (p. 108).
- `RGHConnection` ouvre une connexion réseau vers un serveur : **le paramètre irritant**. Il est lent, le serveur n'est pas toujours disponible, et le test dépend d'un tiers.

### La sortie : `Extract Interface` puis un fake

On extrait `IRGHConnection` de `RGHConnection`, puis on écrit un fake minimal (p. 109) :

```java
public class FakeConnection implements IRGHConnection {
    public RFDIReport report;
    public void connect() {}
    public void disconnect() {}
    public RFDIReport RFDIReportFor(int id) { return report; }
    public ACTIOReport ACTIOReportFor(int customerID) { return null; }
}
```

Le fake **semble** violer toutes les règles du code de production — champ public, méthodes vides, `null` en retour. Et c'est acceptable, parce que **ce n'est pas du code de production** (p. 110) : les règles sont différentes pour une classe qui rend le test possible. La règle du livre : le code de test n'a pas à respecter les standards du code de production, mais il doit rester **propre et lisible** (p. 110). Les trois lignes dupliquées des tests vont dans `setUp()`.

### Les deux variantes

| Technique | Quand | Limite | Page |
|---|---|---|---|
| **`Pass Null`** | le paramètre n'est pas utilisé par le code testé | Java/C# uniquement : il faut que le runtime lève une exception. En C/C++, corruption mémoire silencieuse | 111 |
| **`Subclass and Override Method`** | la dépendance est créée par un appel de méthode dans le constructeur (`connect()`), pas par le constructeur lui-même | il faut être sûr de ne pas altérer le comportement testé | 112 |

`Pass Null` n'est **pas** une technique de production : « Don't pass null in production code unless you have no other choice » (p. 111). En production, le livre renvoie au **Null Object Pattern** (p. 112), avec l'avertissement qui va avec : un `NullEmployee` fausse un comptage (`employeesPaid++` compte les employés fantômes).

## 3. Cas 2 — La dépendance cachée (p. 113-116)

### Le problème

`mailing_list_dispatcher` crée son `mail_service` **dans l'initialiseur du constructeur** (p. 113) :

```cpp
mailing_list_dispatcher::mailing_list_dispatcher()
  : service(new mail_service), status(MAIL_OKAY)
{
    const int client_type = 12;
    service->connect();
    if (service->get_status() == MS_AVAILABLE) {
        service->register(this, client_type, MARK_MESSAGES_OFF);
        service->set_param(client_type, ML_NOBOUNCE | ML_REPEATOFF);
    }
    ...
}
```

On peut créer l'objet, mais le test envoie du vrai courrier. La dépendance n'est pas dans la signature : elle est **cachée dans le corps**.

### La sortie : `Parameterize Constructor` (p. 114)

On extrait le corps dans un constructeur qui accepte le service, et l'ancien constructeur délègue :

```cpp
mailing_list_dispatcher::mailing_list_dispatcher()
  : mailing_list_dispatcher(new mail_service) {}

mailing_list_dispatcher::mailing_list_dispatcher(mail_service *service)
  : status(MAIL_OKAY)
{ ... }
```

Le point que Feathers souligne : **les clients existants n'ont pas à changer** (p. 114). C'est ce qui rend la technique utilisable sans tests. Ensuite seulement, `Extract Interface` sur `mail_service` permet un fake.

## 4. Cas 3 — Le « construction blob » (p. 116-118)

### Le problème

`WatercolorPane` construit `Panel`, `FocusWidget` et consorts dans son constructeur, avec des appels en cascade (p. 117). Le constructeur fait un travail significatif qu'on veut observer, et les objets créés sont difficiles à fabriquer.

### La sortie : `Supersede Instance Variable` (p. 117)

On ajoute un setter qui remplace l'instance **après** construction :

```cpp
void supersedeCursor(FocusWidget *newCursor) {
    delete cursor;
    cursor = newCursor;
}
```

| Langage | Piège |
|---|---|
| **C++** | il faut `delete` l'ancien objet : le destructeur peut détruire des choses passées au constructeur. « we can introduce some subtle bugs » (p. 117) |
| **Java/C#** | le GC s'en occupe, mais **ne jamais utiliser la méthode en production** : les objets remplacés peuvent gérer des ressources (p. 117) |

Feathers est explicite sur son propre usage : « I don't like to use Supersede Instance Variable unless I can't avoid it » (p. 118). Il l'utilise en C++ parce que `Extract and Override Factory Method` **ne marche pas dans un constructeur C++** (un constructeur de base ne peut pas appeler une fonction virtuelle de la classe dérivée).

## 5. Cas 4 — La dépendance globale irritante (p. 118-127)

### Le problème

Le constructeur de `Facility` appelle un singleton (p. 119) :

```java
Permit associatedPermit =
    PermitRepository.getInstance().findAssociatedPermit(notice);
```

Le test compile, mais il faut initialiser le dépôt avec les bons permis. Et ce n'est pas isolé : « There are 10 other classes that have roughly the same line of code » (p. 119), dans des constructeurs, des méthodes et des méthodes statiques.

### Pourquoi les globals gênent

Deux raisons, énoncées p. 120 :

- **Opacité** : on ne peut pas savoir, en lisant un appel, quels états extérieurs il touche.
- **Mise en place** : il faut trouver quels globals la classe utilise et leur donner le bon état **avant chaque test**.

Un singleton est un global déguisé (p. 120). Et un test doit être « a mini-application » isolée des autres (p. 120) : la propriété « une seule instance » est exactement ce qui empêche l'isolation.

### La sortie : `Introduce Static Setter` (p. 121-122)

On ajoute un setter statique qui remplace l'instance :

```java
public static void setTestingInstance(PermitRepository newInstance) {
    instance = newInstance;
}
```

Mais le constructeur est privé. Le livre propose deux issues :

| Option | Mécanisme | Quand |
|---|---|---|
| **`setTestingInstance`** | on injecte une instance construite dans le test | quand les méthodes publiques ne suffisent pas à mettre l'état en place |
| **`resetForTesting()`** | on remet `instance = null` dans `setUp`/`tearDown` | quand les méthodes publiques permettent de tout configurer (p. 122) |

### Faut-il garder le singleton ?

Feathers distingue **pourquoi on veut une instance unique** de **pourquoi on utilise un singleton** (p. 122-123) :

1. Le monde réel n'en contient qu'un (une base de permis, une carte matérielle).
2. Deux instances seraient un accident grave (deux contrôleurs de barres de contrôle).
3. Deux instances consommeraient trop de ressources (disque, mémoire, licences).

Si la raison est « c'est pratique d'avoir un global », il n'y a **aucune raison de garder la propriété singleton** (p. 123). On peut ouvrir le constructeur en `protected`, sous-classer pour les tests (`TestingPermitRepository`, p. 124), ou extraire une interface et `Lean on the Compiler` pour changer les références (p. 125).

### Le coût des alternatives

Le livre chiffre les deux refactorings de fond (p. 126) :

| Technique | Coût |
|---|---|
| **`Parameterize Method`** | beaucoup de méthodes supplémentaires qui distraient le lecteur |
| **`Parameterize Constructor`** | un champ supplémentaire dans chaque objet, donc la mémoire, et le constructeur du créateur doit avoir accès à l'instance |

Et l'observation qui vaut comme diagnostic : « variables that are global are globally accessible, but they really aren't globally used » (p. 126). Un global est presque toujours utilisé dans **peu d'endroits**. S'il est vraiment utilisé partout, ce n'est pas un problème de global : c'est un problème d'absence de couches (p. 127).

## 6. Cas 5 — Les dépendances d'include horribles (p. 127-130)

### Le problème

En C++, une déclaration de classe **inclut textuellement** les déclarations dont elle a besoin (p. 127). `Scheduler` a plus de 200 méthodes et inclut `Meeting.h`, `MailDaemon.h`, `SchedulerDisplay.h`, `DayTime.h`… Pour compiler un `Scheduler` dans un test, il faut satisfaire toute la chaîne transitive.

### La sortie : redéfinir la définition manquante

On fournit une définition de remplacement pour la méthode gênante, dans le fichier de test (p. 129) :

```cpp
#include "TestHarness.h"
#include "Scheduler.h"

void SchedulerDisplay::displayEntry(const string& entryDescription) {}

TEST(create, Scheduler) {
    Scheduler scheduler("fred");
}
```

C'est une forme de **`Definition Completion`** (p. 337). Trois conséquences, toutes coûteuses :

- il faut un **programme de test séparé** (une seule définition par méthode dans un programme) ;
- on ne casse **pas** la dépendance au niveau du langage : le code ne devient pas plus propre ;
- les définitions dupliquées doivent être **maintenues** aussi longtemps que les tests existent (p. 130).

Feathers le réserve aux classes énormes aux dépendances sévères (p. 130) : « It is not a technique to use often or lightly. »

## 7. Cas 6 — Le paramètre en oignon (p. 130-133)

### Le problème

`SchedulingTaskPane` a besoin d'un `SchedulingTask`, qui a besoin d'un `Scheduler` et d'un `MeetingResolver`, qui ont besoin d'autres objets… « Objects inside of other objects — it seems like a big onion » (p. 131).

Le livre donne le seul réconfort logique : il existe forcément **une classe qui ne demande aucun objet** en argument, sinon le système n'aurait jamais compilé (p. 131).

### La sortie : couper au niveau le plus immédiat

Trois options, dans l'ordre (p. 131) :

1. **`Pass Null`** si les paramètres ne servent pas au test.
2. **`Extract Interface`** ou **`Extract Implementer`** sur la dépendance **la plus immédiate** — ici `SchedulingTask`, pas `Scheduler`.
3. En Java, l'interface peut inclure les méthodes héritées de `SerialTask`. En C++, il faut fournir un corps qui délègue (`virtual void run() { SerialTask::run(); }`, p. 132).

La leçon transférable : **on ne casse pas l'oignon entier, on coupe la première couche**.

## 8. Cas 7 — Le paramètre aliasé (p. 133-136)

### Le problème

`IndustrialFacility` accepte un `OriginationPermit` et le passe à `PermitRepository`, qui renvoie un `Permit`. Or `OriginationPermit` hérite de `FacilityPermit` qui hérite de `Permit` (p. 134). On ne peut pas extraire une interface de `OriginationPermit` et l'affecter au champ `Permit` : en Java, une interface ne peut pas hériter d'une classe.

La solution « propre » — extraire une interface pour **chaque** classe de la hiérarchie — est jugée sévèrement : « Yuck. That is a ridiculous amount of work » (p. 134). Un rapport presque un-pour-un entre classes et interfaces encombre le design.

### La sortie : `Subclass and Override Method` (p. 135)

On regarde **pourquoi** la dépendance est mauvaise. Ici, `OriginationPermit.validate()` parle à la base de données. On sous-classe uniquement ce point :

```java
class AlwaysValidPermit extends FakeOriginationPermit {
    public void validate() { becomeValid(); }
}
```

La classe anonyme locale est acceptable **en test** (p. 136), pas en production. Et la limite est nommée : si les dépendances ne sont pas isolées dans une seule méthode, il faut d'abord extraire des méthodes — ce qui renvoie au chapitre 22 (non distillé).

## 9. Les trois problèmes du chapitre 10

Le chapitre 10 part d'un constat : instancier la classe n'est que la moitié du travail (p. 137). Quatre obstacles possibles (p. 137) :

- la méthode n'est **pas accessible** (privée) ;
- ses **paramètres** sont difficiles à construire ;
- elle a de **mauvais effets de bord** ;
- il faut **observer** à travers un objet qu'elle utilise.

Trois cas sont traités.

## 10. Cas 8 — La méthode cachée (p. 138-141)

### La première question

« The first question to ask is whether we can test through a public method » (p. 138). Tester à travers l'API publique a deux vertus : c'est moins de travail, et cela garantit qu'on teste la méthode **telle qu'elle est utilisée**. Cela évite aussi de rendre la méthode plus générale qu'elle ne doit l'être.

### La réponse directe

Si l'on veut vraiment tester la méthode privée : **la rendre publique** (p. 138). Et si cela gêne, c'est en général le symptôme d'une classe qui fait trop de choses :

> « Good design is testable, and design that isn't testable is bad. » (p. 139)

Deux raisons de rechigner, et leurs réponses (p. 138) :

| Raison | Réponse |
|---|---|
| « c'est un détail utilitaire, pas une affaire de client » | une méthode publique en trop est pardonnable ; envisager de la déplacer |
| « un client pourrait perturber les autres méthodes » | déplacer les méthodes privées dans une nouvelle classe, publique sur celle-ci |

### La sortie graduée : `protected` + sous-classe

Sur `CCAImage::setSnapRegion`, rendre public est dangereux : un appel externe perturberait le suivi caméra (p. 139). La solution est **`protected` + sous-classe de test** (p. 140) :

```cpp
class TestingCCAImage : public CCAImage {
public:
    void setSnapRegion(int x, int y, int dx, int dy) {
        CCAImage::setSnapRegion(x, y, dx, dy);
    }
};
```

Feathers assume la violation d'encapsulation : « For me, getting the tests in place is a fair trade » (p. 140). C'est un pas temporaire, pas un état final.

## 11. Cas 9 — La « gentille » fonctionnalité du langage (p. 141-144)

### Le problème

`HttpPostedFile` et `HttpFileCollection` sont **`sealed`** (C#) ou **`final`** (Java), sans constructeur public : impossible d'en dériver, impossible d'en extraire une interface. Et ce n'est pas un caprice : `sealed` et `final` protègent des classes sensibles (sécurité des chaînes, des fichiers postés) (p. 141-142).

### La sortie : `Adapt Parameter` + `Skin and Wrap the API`

On ne peut pas extraire d'interface depuis une classe scellée, et en Java on ne peut pas extraire d'interface depuis une interface standard (p. 142). On **enveloppe** donc le paramètre derrière une interface étroite :

```java
public interface IHttpPostedFile {
    int ContentLength { get; }
    string FileName { get; }
    Stream InputStream { get; }
}
```

Puis un wrapper de production (`HttpPostedFileWrapper`) et un fake de test (`FakeHttpPostedFile`) (p. 143). La méthode de production prend désormais l'interface. Le prix : il faut **itérer la collection d'origine et envelopper chaque élément** avant l'appel (p. 143-144). « That's the price of security. »

La règle de fond n'est pas contre `sealed` : elle est contre **la dépendance directe à une bibliothèque qu'on ne contrôle pas** (p. 144). Un wrapper donne la marge de manœuvre.

## 12. Cas 10 — L'effet de bord indétectable (p. 144-150)

### Le problème

`AccountDetailFrame.actionPerformed` crée une fenêtre, l'affiche, attend une interaction, récupère un symbole, puis écrit dans un champ texte (p. 144-145). « There is no decent place to sense what this code does » (p. 145). Le test ouvrirait une fenêtre et attendrait un humain.

### La sortie en trois temps

**1. Séparer le hook GUI du travail** — extraire le corps dans `performCommand(String source)`, ce qui coupe la dépendance à `ActionEvent` (p. 145).

**2. Extraire les accès à l'autre fenêtre** — faire de `detailDisplay` un champ, puis extraire des méthodes nommées **par ce qu'elles calculent pour cette classe**, pas par le composant qu'elles manipulent (p. 147) :

```java
void setDescription(String description) { ... }
String getAccountSymbol() { ... }
void setDisplayText(String description) { ... }
```

**3. `Subclass and Override Method`** — la sous-classe de test remplace les méthodes extraites et enregistre ce qui aurait été affiché (p. 148-149) :

```java
public void testPerformCommand() {
    TestingAccountDetailFrame frame = new TestingAccountDetailFrame();
    frame.accountSymbol = "SYM";
    frame.performCommand("project activity");
    assertEquals("SYM: basic account", frame.displayText);
}
```

### Ce que la technique produit, et ce qu'elle ne produit pas

Le résultat est **laid** : `setDescription` crée et affiche une fenêtre (p. 149). Feathers l'assume : « doing these coarse extractions is a decent first step ». On obtient un test qui exécute la logique métier ; on n'obtient pas un bon design.

La suite est nommée : `SymbolSource` représente la décision de créer une fenêtre pour obtenir un symbole, et pourrait devenir une interface (p. 150). Mais **on n'y va pas tant que les tests ne sont pas en place**.

Le principe de nommage est important pour un agent : **nommer d'après la responsabilité, pas d'après le widget**. `getAccountSymbol()` peut cacher un `DetailFrame` aujourd'hui et autre chose demain ; `getDetailFrameSymbol()` fige l'implémentation dans le nom.

### Le principe qui justifie l'extraction

L'encadré **Command/Query Separation** (p. 147) : une méthode est une commande **ou** une requête, pas les deux. Une commande modifie l'état sans retourner de valeur ; une requête retourne une valeur sans modifier l'état. La raison première est la **communication** : si une méthode est une requête, on ne devrait pas avoir à lire son corps pour savoir si on peut l'appeler plusieurs fois de suite.

C'est ce qui rend `setDescription` / `getAccountSymbol` testables séparément.

## 13. Tableau de décision

| Symptôme observé | Technique | Page | Coût principal |
|---|---|---|---|
| Un paramètre ouvre une connexion, parle à un serveur | `Extract Interface` + fake | 108 | une interface de plus |
| Un paramètre n'est pas utilisé par le code testé | `Pass Null` (test seulement) | 111 | aucun, mais interdit en production |
| Le constructeur crée sa dépendance | `Parameterize Constructor` | 114 | un paramètre, mais les clients existants sont préservés |
| Le constructeur fait un travail qu'on doit observer | `Supersede Instance Variable` | 117 | gestion des ressources ; à éviter |
| Un singleton bloque l'isolation | `Introduce Static Setter` / `resetForTesting` | 121-122 | relâche la propriété singleton |
| Un include C++ tire toute la chaîne | `Definition Completion` + build séparé | 129 | définitions dupliquées à maintenir |
| Les paramètres forment un oignon | couper la dépendance la plus immédiate | 131 | jugement sur la couche à couper |
| L'interface extraite ne s'affecte pas au champ | `Subclass and Override Method` ciblé | 135 | il faut que la dépendance soit isolée |
| La méthode est privée | public, ou `protected` + sous-classe | 138-140 | violation d'encapsulation temporaire |
| La classe est `sealed` / `final` | `Adapt Parameter` + `Skin and Wrap the API` | 143 | wrapper à écrire, collection à ré-envelopper |
| L'effet est indétectable (GUI, I/O) | `Extract Method` puis `Subclass and Override Method` | 145-148 | extractions grossières, noms provisoires |

## 14. Ce que ces chapitres interdisent

| Erreur | Pourquoi elle est refusée | Page |
|---|---|---|
| « Je passe `null` en production, ça marche » | `Pass Null` est une technique de test ; en production, Null Object | 111 |
| « En C/C++, `null` lèvera une exception » | Non : corruption mémoire silencieuse, tests faux sans le dire | 111 |
| « J'utilise `Supersede Instance Variable` partout » | Risque de ressources ; l'auteur lui-même l'évite | 118 |
| « Je garde le singleton parce que c'est le design » | Souvent un global déguisé ; la propriété n'apporte rien | 123 |
| « Je casse l'oignon couche par couche » | On coupe la dépendance la plus immédiate, pas l'arbre entier | 131 |
| « J'extrais une interface pour chaque classe de la hiérarchie » | « Yuck » : rapport un-pour-un, design encombré | 134 |
| « Je nomme la méthode d'après le widget » | Le nom doit dire la responsabilité, pas l'implémentation | 147 |
| « Le code extrait est laid, donc je le jette » | Le premier pas peut être laid ; les tests viennent d'abord | 149-150 |
| « Je dépends directement d'une API tierce scellée » | On s'isole derrière un wrapper avant d'en dépendre | 144 |

## 15. Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| On analyse longuement avant d'écrire le test de construction | Il suffit d'essayer : le compilateur dit ce qui manque | 107 |
| Le test ouvre une connexion réseau ou attend un serveur | Paramètre irritant : extraire une interface, faire un fake | 108 |
| Un test passe `null` et le code ne lève rien | En langage non sûr, le test est peut-être faux | 111 |
| Le constructeur contient `new` sur un collaborateur | Dépendance cachée : `Parameterize Constructor` | 114 |
| Un test doit initialiser un singleton avant chaque cas | Le singleton empêche l'isolation ; setter ou reset | 120-122 |
| Le build de test inclut des dizaines d'en-têtes | Dépendances d'include ; build séparé, dernier recours | 129 |
| Une méthode privée est testée par une sous-classe `public` | Acceptable, mais c'est le signe d'une classe trop grosse | 140 |
| On ne peut pas dériver d'une classe de bibliothèque | `sealed`/`final` : wrapper avant de dépendre | 142 |
| Un test ne peut rien observer après l'appel | Effet indétectable : extraire des méthodes, puis override | 145 |
| Une méthode extraite porte le nom d'un composant GUI | Nommer par responsabilité, sinon le nom ment | 147 |
