# Chapitres 6 à 8 — Objets, erreurs et frontières (p. 93-120)

Ces trois chapitres répondent à une même question posée sous trois angles : **où placer une frontière, et que laisse-t-on filtrer à travers elle ?** Le chapitre 6 (Robert C. Martin) tranche entre objet et structure de données, et montre que le choix n'est pas esthétique mais déterminé par l'axe de changement futur. Le chapitre 7 (Michael Feathers) déplace la frontière vers l'extérieur du code métier : les erreurs doivent être un canal séparé, pas un entrelacs de `if` et de codes de retour. Le chapitre 8 (James Grenning) traite la frontière la plus concrète, celle du code qu'on ne contrôle pas — bibliothèques tierces, API non encore conçues — et propose de l'absorber derrière une interface étroite et testée. La thèse commune : **une frontière mal placée ne se voit pas à la lecture, elle se paie au changement** ; une frontière bien placée rend le changement local et le test possible. Les trois chapitres sont aussi des textes de méthode : ils raisonnent par coût de modification, pas par pureté de style.

## Comment lire ce document

- **Source** : PDF de *Clean Code*, pages imprimées 93-120 (chapitres 6, 7 et 8). Toutes les références `(p. N)` renvoient à la **page imprimée**, jamais au PDF. La page 102 est blanche (« This page intentionally left blank ») : le chapitre 6 s'achève en réalité p. 101, la bibliographie occupant la fin de cette page.
- Les chapitres 7 et 8 sont signés : Michael Feathers et James Grenning. Le chapitre 6 est de Robert C. Martin. Ce ne sont pas des voix interchangeables ; voir § tensions.
- Les listings sont **dégradés par l'extraction** (accolades manquantes, getters tronqués). Ils ne sont pas recopiables tels quels ; les raisonnements, eux, sont intacts. Les dégâts précis sont signalés au fil du texte.
- Les figures 8-1 et 8-2 sont traitées séparément : la première est reproduite en liste de méthodes dans le fichier, la seconde est un **schéma absent**.

**Repères de page** (pagination imprimée) :

| Pages | Contenu |
|---|---|
| 93-95 | Ouverture (variables privées, accesseurs réflexes) ; listings 6-1 à 6-4 (Point, Vehicle) ; politique d'accès ; anti-symétrie ; début de 6-5 |
| 96-97 | Fin de 6-5 ; polymorphisme (6-6) ; note sur VISITOR ; dichotomie et complément ; mythe de l'objet universel ; début Demeter |
| 98-99 | Liste blanche de Demeter ; train wreck ; objets vs structures ; accès direct ; beans ; hybrides ; hiding structure ; niveaux de détail |
| 100-102 | `createScratchFileStream` ; DTO ; beans et listing 6-7 (`address.java`) ; Active Record ; conclusion ; bibliographie ; page blanche |
| 103-105 | Ouverture de Feathers ; listing 7-1 (codes de retour) ; 7-2 (exceptions) ; séparation des préoccupations ; `try` comme transaction ; début du TDD |
| 106-107 | `retrieveSection` et resserrement du `catch` ; unchecked ; coût des checked (Open/Closed) ; contexte ; classes d'exception |
| 108-110 | `ACMEPort`, trois `catch`, wrapper `LocalPort` ; granularité ; `MealExpenses`, `PerDiemMealExpenses`, Special Case ; `registerItem` |
| 111-112 | `Collections.emptyList()` ; ne pas passer `null` ; `xProjection`, `InvalidArgumentException`, `assert` ; conclusion |
| 113-115 | Ouverture de Grenning ; tension fournisseur/utilisateur ; figure 8-1 (méthodes de `Map`) ; casts, génériques, Java 5 ; classe `Sensors` |
| 116-118 | Learning tests (Newkirk) ; trois boucles log4j ; listing 8-1 ; coût nul et ROI ; début du code inexistant |
| 119-120 | `Transmitter` ; figure 8-2 (schéma absent) ; `Adapter`, seam, `FakeTransmitter` ; Clean Boundaries ; bibliographie |

## Chapitre 6 — Objects and Data Structures (p. 93-101)

### Le problème posé d'entrée

Le chapitre s'ouvre sur une contradiction pratique : on déclare les variables `private` pour que personne n'en dépende, puis on ajoute mécaniquement un getter et un setter à chacune, ce qui revient à les rendre publiques avec deux appels de fonction d'écart. La motivation annoncée est explicite : « We want to keep the freedom to change their type or implementation on a whim or an impulse. » (p. 93). Si l'accesseur expose la représentation, la liberté est perdue et le `private` n'est plus qu'un décor.

C'est le fil rouge du chapitre : **l'encapsulation n'est pas une affaire de visibilité, c'est une affaire de choix d'abstraction**. Un getter qui rend `double x` est aussi bavard qu'un champ public ; il ajoute seulement une indirection.

### Data Abstraction (p. 93-95)

Deux représentations d'un point du plan sont comparées.

- **Listing 6-1, « Concrete Point »** (p. 94) : deux champs publics `double x; double y;`. La représentation cartésienne est le contrat lui-même.
- **Listing 6-2, « Abstract Point »** (p. 94) : une interface avec `getX()`, `getY()`, `getR()`, `getTheta()`, et deux setters seulement — `setCartesian(double x, double y)` et `setPolar(double r, double theta)`.

Le raisonnement est double, et c'est ce qui fait la valeur de l'exemple.

1. **Indécidabilité de la représentation.** En lisant l'interface, on ne peut pas dire si l'implémentation est cartésienne, polaire, ou ni l'une ni l'autre. L'interface expose donc l'essence (un point du plan) sans exposer le stockage.
2. **Politique d'accès.** Les coordonnées se lisent séparément mais ne s'écrivent que par paire, atomiquement : « The methods enforce an access policy. » (p. 94). Le point ne peut pas exister dans un état intermédiaire incohérent entre deux setters. C'est une invariante gratuite, portée par la signature.

Le second point est le plus souvent oublié. Une abstraction ne résume pas seulement des données : elle peut **interdire des séquences d'appels**. Deux setters indépendants `setX` / `setY` autorisent un état transitoire ; un setter unique ne l'autorise pas. Le choix d'interface est donc un choix de sûreté, pas de vocabulaire. La conclusion méthodologique est nette : cacher l'implémentation ne se réduit pas à interposer une couche de fonctions (p. 94) ; cette couche ne cache rien si les fonctions sont des miroirs des champs. Le chapitre va jusqu'à écrire que « Hiding implementation is about abstractions! » (p. 94).

Le même raisonnement est rejoué avec un véhicule (p. 94-95) :

| Listing | Interface | Ce qu'elle trahit |
|---|---|---|
| 6-3, « Concrete Vehicle » | `getFuelTankCapacityInGallons()`, `getGallonsOfGasoline()` | Deux unités concrètes, donc un réservoir jaugé en gallons et probablement un stockage brut |
| 6-4, « Abstract Vehicle » | `getPercentFuelRemaining()` | Rien sur la forme du stockage ; un pourcentage est un choix de présentation |

Le texte ajoute que dans le premier cas on devine presque à coup sûr des accesseurs de variables, alors que dans le second la forme des données reste entièrement inconnue (p. 94). La formule à retenir ferme la section : « The worst option is to blithely add getters and setters. » (p. 95). « Blithely » — sans réfléchir — est le mot important : le chapitre ne condamne pas les accesseurs, il condamne leur automaticité.

### Data/Object Anti-Symmetry (p. 95-97)

La section pose la définition la plus citée du chapitre, en deux temps :

- **Objet** : cache ses données derrière des abstractions et expose des fonctions qui opèrent sur ces données.
- **Structure de données** : expose ses données et n'a pas de fonctions significatives.

Le texte insiste : ces définitions sont opposées terme à terme (p. 95) — complémentaires, pas hiérarchisées. Tout le reste du chapitre découle de cette anti-symétrie, résumée dans le tableau ci-dessous.

| Critère | Objet | Structure de données |
|---|---|---|
| Ce qui est exposé | Des fonctions (comportements), nommées dans le langage du domaine | Des champs (ou des accesseurs qui les recopient) |
| Ce qui est caché | La représentation, le stockage, souvent l'existence même des champs | Rien : la forme des données *est* le contrat |
| Ce que l'ajout d'un **type** coûte | Rien aux fonctions existantes : une nouvelle classe implémente l'interface | Tout : chaque fonction qui traite les données doit être reprise |
| Ce que l'ajout d'une **fonction** coûte | Tout : chaque classe doit être modifiée | Rien aux données : une fonction de plus, les structures sont intactes |
| Ce que cela permet | Ajouter des types sans toucher aux comportements | Ajouter des comportements sans toucher aux données |
| Reconnaissance rapide | Interface sans champ, méthodes qui racontent des intentions | Champs publics ou beans, comportement ailleurs (classe de procédures) |
| Risque typique | Objets sur-abstraits ou hiérarchies rigides ; comportements éparpillés | Code procédural tentaculaire, `instanceof` en chaîne |
| Formes canoniques | Classe à invariants, entité, value object | DTO, Active Record, `struct`, tuple, bean |

#### L'exemple Shape (listings 6-5 et 6-6, p. 95-97)

**Version procédurale (6-5).** `Square`, `Rectangle` et `Circle` sont trois structures sans comportement (`topLeft`, `side`, `height`, `width`, `center`, `radius`). Une classe `Geometry` porte un `area(Object shape)` qui teste `instanceof` en cascade et lève `NoSuchShapeException` si aucun cas ne correspond. Le style fait froncer le nez aux programmeurs objets, et le texte concède que c'est procédural — mais il conteste le dédain.

Le raisonnement est un raisonnement de **coût comparé** : ajouter `perimeter()` à `Geometry` ne touche aucune classe de forme, ni les classes qui en dépendent ; ajouter une forme `Triangle` oblige au contraire à modifier **toutes** les fonctions de `Geometry`, et le `throw` final cesse d'être un cas impossible.

**Version polymorphe (6-6).** Chaque forme implémente `Shape` et porte son `area()`. Aucune classe `Geometry`. Les coûts s'inversent exactement : ajouter une forme ne touche aucune fonction existante ; ajouter une fonction oblige à modifier toutes les formes.

Le texte souligne que ces deux conditions sont exactement opposées (p. 96) — c'est une bascule, pas une amélioration. La conclusion est formulée comme une loi : le code procédural rend facile l'ajout de fonctions sans toucher aux structures ; le code OO rend facile l'ajout de classes sans toucher aux fonctions existantes.

> Procedural code (code using data structures) makes it easy to add new functions without changing the existing data structures. (p. 97)

Le complément est tout aussi important : le code procédural rend **difficile** l'ajout de structures, le code OO rend **difficile** l'ajout de fonctions (p. 97). La note de bas de page 1 (p. 96) est décisive et souvent omise : `VISITOR` ou le double dispatch permettent de contourner la difficulté, mais ces techniques ont leur propre coût et ramènent généralement la structure à celle d'un programme procédural. Autrement dit, on ne supprime pas l'anti-symétrie ; on déplace le coût, en complexité, vers le mécanisme.

La conséquence pratique est un critère de conception, pas une préférence : dans un système complexe, on ajoute **parfois des types** (alors objets), **parfois des fonctions** (alors structures + procédures). Choisir par zone du système, pas par dogme d'équipe. D'où la phrase la plus utile du chapitre : « Mature programmers know that the idea that everything is an object is a myth. » (p. 97).

### The Law of Demeter (p. 97-100)

La loi est présentée comme une heuristique : un module ne doit pas connaître les entrailles des objets qu'il manipule. Sa formulation opérationnelle est une **liste blanche de destinataires**. Une méthode `f` de la classe `C` ne peut appeler que les méthodes :

- de `C` ;
- d'un objet **créé** par `f` ;
- d'un objet **passé en argument** à `f` ;
- d'un objet **détenu dans une variable d'instance** de `C`.

Et surtout : la règle interdit d'appeler des méthodes sur les objets **retournés** par l'une de ces fonctions autorisées (p. 98). La formule mnémotechnique — « talk to friends, not to strangers » (p. 98) — est plus courte que la règle et à peu près aussi précise : un objet retourné est un inconnu, même s'il a été obtenu par un appel autorisé.

#### Train Wrecks (p. 98)

Le cas d'école, que la note de bas de page attribue au framework Apache :

```java
final String outputDir = ctxt.getOptions().getScratchDir().getAbsolutePath();
```

La métaphore est celle des wagons couplés. Le texte recommande de découper en variables intermédiaires (`Options opts = ...`, `File scratchDir = ...`), mais il précise aussitôt que **le découpage ne résout rien** : la fonction connaît toujours la chaîne `ctxt → options → scratchDir → absolutePath`. Le problème n'est pas la longueur de la ligne, c'est la quantité de structure connue par un seul bout de code.

Vient alors le geste analytique central de la section : **la violation dépend de la nature des objets traversés**.

- Si `ctxt`, `Options` et `ScratchDir` sont des **objets**, leur structure interne doit être cachée, et la navigation est une violation caractérisée.
- Si ce sont des **structures de données** sans comportement, elles exposent naturellement leur contenu, et la Law of Demeter ne s'applique pas (p. 98).

C'est pourquoi le chapitre affirme que **les accesseurs brouillent la question** : la même chaîne écrite en accès direct de champs (`ctxt.options.scratchDir.absolutePath`) ne déclencherait aucun soupçon. Le problème n'est donc pas la navigation en soi, mais la navigation dans des objets qui prétendent cacher leurs données. Le chapitre note que des cadres et standards (les « beans ») imposent des accesseurs même aux structures triviales, ce qui entretient la confusion (p. 98-99).

#### Hybrids (p. 99)

Un hybride est à moitié objet, à moitié structure : il a des fonctions qui font un vrai travail **et** des variables publiques (ou des accesseurs qui équivalent à des variables publiques). Conséquence : il est difficile d'y ajouter des fonctions *et* difficile d'y ajouter des structures. Le verdict est sans appel : c'est le pire des deux mondes (p. 99).

Le diagnostic proposé est plus intéressant que l'interdiction : un hybride signale un auteur qui **ne sait pas de quoi il veut se protéger** — des fonctions ou des types. La note de bas de page 4 (p. 99) rapproche ce défaut du *Feature Envy* de Fowler : la méthode d'un objet envie les données d'un autre et va les manipuler chez lui. Un hybride est donc moins une erreur de style qu'un symptôme d'indécision sur la frontière.

#### Hiding Structure (p. 99-100)

Question légitime : si `ctxt` est un vrai objet, comment obtenir le chemin absolu du répertoire temporaire sans violer la loi ? Deux réponses sont examinées et **rejetées toutes les deux** :

1. `ctxt.getAbsolutePathOfScratchDirectoryOption()` — mène à une explosion de méthodes dans `ctxt`, une par besoin de chaque appelant.
2. `ctx.getScratchDirectoryOption().getAbsolutePath()` — suppose que le premier appel retourne une structure de données, ce qui contredit l'hypothèse « `ctxt` est un objet ». Le texte juge les deux options insatisfaisantes (p. 99).

La sortie est un changement de question, et c'est la leçon méthodologique du chapitre : **ne pas demander l'information, demander l'action**. Le code un peu plus loin dans le même module révèle l'intention réelle — construire un flux vers un fichier de classe dont le nom est dérivé du nom de classe (p. 99). La bonne demande devient donc :

```java
BufferedOutputStream bos = ctxt.createScratchFileStream(classFileName);
```

Le chapitre en profite pour signaler, en passant, un mélange de niveaux de détail (points, slashes, extensions, objets `File`) qui rend le code illisible même une fois la loi respectée (p. 99, renvois [G34] et [G6]). C'est un rappel utile : respecter Demeter ne dispense pas d'écrire du code propre.

La règle opérationnelle qui se dégage n'est donc pas « un point maximum par ligne » — le chapitre ne dit jamais cela — mais : **si vous devez traverser un objet, c'est que l'opération que vous alliez faire appartient à cet objet**.

### Data Transfer Objects (p. 100-101)

Le DTO est la forme canonique de la structure de données : des champs publics, aucune fonction. Usages typiques : communiquer avec une base, parser des messages sur une socket ; le DTO est souvent le **premier étage** d'une chaîne de traduction entre données brutes et objets applicatifs (p. 100).

Le chapitre traite ensuite le cas du **bean** (listing 6-7, `address.java`, p. 100-101) : champs privés manipulés par des accesseurs. Son jugement est mesuré et un peu ironique : la « quasi-encapsulation » des beans rassure les puristes objets mais n'apporte généralement aucun autre bénéfice (p. 100). Autrement dit, c'est un DTO avec de la cérémonie.

**État du listing** : `address.java` est fortement dégradé par l'extraction — le constructeur est tronqué, plusieurs accolades fermantes manquent, les getters s'enchaînent sans séparation nette. Le contenu (cinq champs, constructeur à cinq paramètres, cinq getters, pas de setters) est reconstituable, mais le code n'est pas compilable tel quel. Ne pas s'en servir comme modèle de style.

### Active Record (p. 101)

Un Active Record est un DTO augmenté de méthodes de navigation (`save`, `find`), généralement la traduction directe d'une table. Le danger est nommé sans détour : on y met des règles métier, ce qui produit exactement l'hybride condamné plus haut (p. 101).

La solution recommandée est architecturale et vaut d'être notée : traiter l'Active Record **comme une structure de données**, et placer les règles métier dans des objets séparés qui cachent leurs données — ces objets contenant probablement des instances de l'Active Record (p. 101). C'est la première apparition dans ces chapitres d'une séparation nette entre persisté et métier, qui préfigure les architectures en couches.

### Conclusion du chapitre 6 (p. 101)

Le résumé est un couple de phrases symétriques : les objets facilitent l'ajout de types et gênent l'ajout de comportements ; les structures facilitent l'ajout de comportements et gênent l'ajout de structures. La prescription n'est pas de choisir un camp mais de **choisir par zone** : objets là où l'on prévoit de nouveaux types, structures + procédures là où l'on prévoit de nouvelles fonctions. Et la qualité attendue est explicitement une absence de préjugé : les bons développeurs comprennent ces questions sans parti pris (p. 101).

## Chapitre 7 — Error Handling (p. 103-112)

### Le cadrage : quand le traitement d'erreur devient le problème

Feathers commence par une concession : un chapitre sur les erreurs dans un livre sur le code propre peut surprendre. Puis il pose le diagnostic qui justifie le chapitre : dans beaucoup de bases de code, le traitement d'erreur **domine** au point qu'on ne voit plus ce que le code fait. La phrase clé : « Error handling is important, but if it obscures logic, it's wrong. » (p. 103). Le critère n'est donc pas la robustesse seule, mais la **lisibilité de l'algorithme une fois les erreurs retirées**. Les sections suivantes sont autant de moyens de rendre les erreurs invisibles dans le flot principal, sans les supprimer.

### Use Exceptions Rather Than Return Codes (p. 104-105)

**Listing 7-1 (p. 104)** : `DeviceController.sendShutDown()` en style « code de retour ». Un handle invalide est représenté par une constante sentinelle (`DeviceHandle.INVALID`), l'état de l'appareil est testé, et chaque échec produit un `logger.log`. Résultat : des `if` imbriqués sur deux niveaux, et l'algorithme (mettre en pause, vider la file, fermer) noyé dans la vérification.

Le problème est double, et le second est le plus grave :

1. L'appelant est encombré : chaque appel doit être suivi d'un test.
2. **Il est facile d'oublier le test** — et rien dans le type ne le rappelle.

**Listing 7-2 (p. 104-105)** : la version avec exceptions. `sendShutDown()` se réduit à un `try` / `catch (DeviceShutDownError e)`, et `tryToShutDown()` enchaîne les opérations d'arrêt les unes après les autres, sans aucun test. `getHandle()` lève l'exception à la source. Le gain n'est pas cosmétique : les deux préoccupations qui étaient mêlées — l'algorithme d'arrêt et le traitement de l'erreur — sont désormais séparées et se lisent indépendamment (p. 105).

**Note sur le listing** : `record` est utilisé dans le test de statut sans affectation visible dans l'extrait (`retrieveDeviceRecord(handle)` est appelé sans que son retour soit affecté). C'est une lacune d'extraction, pas nécessairement du code d'origine ; ne pas en tirer de conclusion sur l'auteur.

### Write Your Try-Catch-Finally Statement First (p. 105-106)

L'argument est technique avant d'être stylistique : une exception **définit une portée**. Entrer dans un `try`, c'est déclarer que l'exécution peut s'interrompre n'importe où et reprendre dans le `catch`.

D'où l'analogie, qui porte tout le raisonnement : « try blocks are like transactions » (p. 105). Le `catch` doit laisser le programme dans un état cohérent quoi qu'il arrive dans le `try`. Écrire le `try-catch-finally` **en premier**, c'est donc fixer le contrat de l'appelant avant de savoir comment l'implémentation échoue.

La démonstration est menée en TDD, ce qui est cohérent avec le propos :

1. Un test attend `StorageException` sur un nom de fichier invalide.
2. Un stub retourne une liste vide : le test échoue, comme prévu.
3. L'implémentation ouvre un `FileInputStream` et attrape `Exception` pour la traduire en `StorageException` : le test passe.
4. **Refactoring** : on resserre le `catch` sur `FileNotFoundException`, le type réellement levé.
5. Le reste de la logique s'écrit ensuite **entre** la création du flux et sa fermeture, en supposant que rien ne va mal (p. 106).

Le point 4 est le plus instructif : attraper large est un échafaudage temporaire, pas une destination. Et le point 5 est la récompense : la zone `try` devient un espace où l'on code normalement.

**Tension interne que le chapitre ne résout pas** : le titre dit *try-catch-finally*, mais l'exemple ne contient **aucun `finally`**, et `stream.close()` est placé dans le `try`, donc jamais exécuté si l'ouverture réussit et que la suite échoue. Le texte ne discute ni try-with-resources, ni la libération de ressource en cas d'exception — alors que c'est précisément le rôle du `finally` qu'il met en avant. À traiter comme une lacune de l'exemple, pas comme une recommandation.

### Use Unchecked Exceptions (p. 106-107)

Le ton est péremptoire : « The debate is over. » (p. 106). L'argument historique est rappelé honnêtement : à l'introduction de Java, les exceptions *checked* semblaient excellentes, puisqu'elles inscrivent dans la signature tous les échecs possibles et font échouer la compilation en cas de désaccord. Puis l'argument empirique : ni C#, ni C++, ni Python, ni Ruby n'ont d'exceptions checked, et l'on écrit du logiciel robuste dans tous ces langages. Donc la question n'est pas « est-ce utile ? » mais « est-ce que ça vaut son prix ? ».

**Le prix** est nommé précisément : une violation du principe Open/Closed. Une exception checked levée en bas de pile oblige **chaque** méthode intermédiaire à déclarer `throws` ou à attraper. Une modification locale force une cascade de changements de signatures jusqu'au sommet, avec recompilation et redéploiement de modules qui n'ont rien changé. Et la conséquence est plus grave qu'un coût de build : « Encapsulation is broken because all functions in the path of a throw must know about details of that low-level exception. » (p. 107). L'exception, censée permettre de traiter une erreur **à distance**, oblige au contraire tout le trajet à connaître le détail local.

La nuance finale est importante et souvent caricaturée : les exceptions checked peuvent être utiles dans une **bibliothèque critique**, où l'appelant *doit* les attraper ; en développement applicatif, le coût de dépendance l'emporte (p. 107).

### Provide Context with Exceptions (p. 107)

Une section courte, un principe simple : une exception doit permettre de déterminer **la source et la localisation** de l'erreur. La stack trace donne la localisation mais pas l'intention : elle ne dit pas quelle opération a échoué ni pourquoi on l'essayait. Il faut donc un message qui nomme l'opération et le type d'échec, et assez d'information pour journaliser dans le `catch`. Le critère est **l'usage en aval** : on n'écrit pas un message pour soi, on l'écrit pour la personne (ou le système) qui attrapera.

### Define Exception Classes in Terms of a Caller's Needs (p. 107-109)

Trois classifications d'erreurs sont possibles : par source (quel composant), par type (device, réseau, bug), ou **par la façon dont on les attrape**. Le chapitre tranche : en application, c'est la troisième qui compte.

**Le mauvais exemple** (p. 108) : un appel à une bibliothèque tierce (`ACMEPort`) dont trois exceptions distinctes — `DeviceResponseException`, `ATM1212UnlockedException`, `GMXError` — sont attrapées par trois blocs qui font **la même chose** : `reportPortError`, un log, et on continue. La duplication n'est pas un accident de copier-coller : elle révèle que le découpage des exceptions appartient au fournisseur, pas à l'appelant.

**La correction** (p. 108-109) : une classe `LocalPort` enveloppe `ACMEPort` et **traduit** les trois exceptions en une seule, `PortDeviceFailure`. Le code appelant devient un `try` / `catch (PortDeviceFailure e)` unique. Le wrapper ne supprime pas l'information : l'exception d'origine est passée en cause.

Le chapitre généralise : envelopper les API tierces est une **best practice**, pour trois raisons cumulatives (p. 109) — on minimise la dépendance (donc on peut changer de bibliothèque), on facilite le mock en test, et on n'est pas lié aux choix de conception du fournisseur.

Puis la règle de granularité, qui est le vrai contenu de la section : « Often a single exception class is fine for a particular area of code. » (p. 109). Les informations portées par l'exception distinguent les cas. On ne crée une classe distincte que si l'on veut **attraper l'une et laisser passer l'autre**. C'est un critère d'usage, pas de taxonomie.

### Define the Normal Flow (p. 109-110)

Conséquence logique des sections précédentes : si l'on enveloppe les API et qu'on place un handler au-dessus, la détection d'erreur migre vers les **bords** du programme et le cœur redevient un algorithme nu. C'est souhaitable la plupart du temps — mais pas toujours, car il arrive qu'on ne veuille pas interrompre le calcul.

**L'exemple** (p. 109) : le calcul de notes de frais. Si des repas sont dépensés, leur total s'ajoute ; sinon, l'employé perçoit un forfait journalier. Écrit avec une exception, cela donne un `try` / `catch (MealExpensesNotFound e)` qui ajoute le forfait. Techniquement correct, mais l'exception **est** un cas métier normal : elle perturbe la lecture pour signaler l'absence de données.

**La solution** (p. 110) : `ExpenseReportDAO` retourne toujours un `MealExpenses` ; en l'absence de dépenses, il retourne un `PerDiemMealExpenses` dont `getTotal()` renvoie le forfait. Le code client redevient deux lignes sans `try`.

C'est le **Special Case Pattern** (renvoi à Fowler) : une classe ou un objet configuré pour traiter le cas particulier à la place du client, le comportement exceptionnel étant encapsulé dans l'objet spécial (p. 110).

La distinction à conserver : l'exception reste justifiée pour ce qui est **vraiment anormal** (handle invalide, fichier absent) ; elle ne l'est pas pour une **branche prévue du métier**. Le test est simple : si le cas est documenté dans la règle de gestion, ce n'est pas une exception, c'est une valeur.

### Don't Return Null (p. 110-111)

Le chapitre attaque ensuite ce qu'il appelle les choses « qui invitent les erreurs », la première étant le retour de `null`.

L'exemple (p. 110) est un `registerItem` à trois `if (x != null)` imbriqués. Le texte concède que cela peut sembler normal dans une base de code habituée, puis assène que c'est mauvais. Le raisonnement est un raisonnement de charge transférée : retourner `null`, c'est se créer du travail et refiler le problème aux appelants (p. 110). Un seul contrôle oublié suffit.

La démonstration par l'absurde est bien construite : dans l'exemple, `persistentStore` n'est **pas** testé. S'il est nul, l'application lève une `NullPointerException`. Et la question rhétorique ferme le débat : que peut bien faire un handler de `NullPointerException` venu des profondeurs ? Rien d'utile.

D'où le retournement : le problème n'est pas le contrôle manquant, c'est qu'il y a trop de contrôles (p. 110) — le défaut est le régime de `null` qui les rend nécessaires. Deux remèdes : lever une exception, ou retourner un objet *special case* ; et si l'API tierce retourne `null`, l'envelopper pour convertir ce `null` en l'un des deux.

**Le cas de la liste** (p. 111) généralise le remède : `getEmployees()` peut retourner `null`, ce qui force un `if` avant la boucle. En retournant `Collections.emptyList()`, on supprime le test et on rend la boucle inconditionnelle. La collection vide est le *special case* naturel des collections : itérer sur rien est un comportement bien défini.

### Don't Pass Null (p. 111-112)

Le pendant, plus sévère : « Returning null from methods is bad, but passing null into methods is worse. » (p. 111). La raison est structurelle : un argument nul **contamine** toutes les méthodes appelées en aval, alors qu'un retour nul ne contamine que l'appelant immédiat.

L'exemple `MetricsCalculator.xProjection(Point p1, Point p2)` (p. 111-112) est un cas d'école de l'impasse. Que faire si l'on passe `null` ?

1. **Laisser la NPE** : information pauvre, diagnostic tardif.
2. **Lever une `InvalidArgumentException`** : un peu mieux, mais le texte objecte qu'il faut alors définir un handler — et se demande quelle action utile il pourrait bien prendre (p. 112). Une exception sur un bug d'appel ne se répare pas à l'exécution.
3. **Des `assert`** : bonne documentation, mais le texte constate que le problème n'est pas résolu (p. 112) : si quelqu'un passe `null`, l'erreur d'exécution reste.

La conclusion est un constat d'impuissance assumé, aussitôt converti en règle : « In most programming languages there is no good way to deal with a null that is passed by a caller accidentally. » (p. 112). Donc on **interdit** le `null` en argument par défaut. Bénéfice : un `null` dans une liste d'arguments devient un signal de bug, et non un cas à traiter.

C'est une règle de convention, pas de langage : le chapitre ne discute aucun mécanisme de type qui l'imposerait, et ne propose que la discipline collective. Elle ne tient que si toute l'équipe l'applique.

### Conclusion du chapitre 7 (p. 112)

Lisibilité et robustesse ne s'opposent pas : elles s'obtiennent ensemble **si** le traitement d'erreur est traité comme une préoccupation séparée, visible et raisonnable indépendamment de la logique principale. Le critère de réussite est donc double : le code nominal se lit comme s'il ne pouvait pas échouer, et le code d'erreur se lit comme une politique, pas comme un patch.

### Tableau de synthèse — erreurs

| Pratique | Raison | Page |
|---|---|---|
| Lever une exception au lieu de retourner un code | Supprime le test obligatoire après chaque appel et l'oubli qui va avec ; sépare algorithme et erreur | 104-105 |
| Écrire `try-catch-finally` en premier | Une exception définit une portée de type transactionnel ; le contrat de l'appelant est fixé avant l'implémentation | 105 |
| Piloter ce choix par un test qui force l'exception | Construit la portée avant la logique ; permet de resserrer le `catch` ensuite | 105-106 |
| Préférer les exceptions unchecked | Les checked violent Open/Closed et cassent l'encapsulation sur tout le trajet de la levée | 106-107 |
| Nuancer : checked utiles en bibliothèque critique | L'appelant *doit* alors traiter l'échec ; coût acceptable, voire requis | 107 |
| Donner un contexte (opération + type d'échec) | La stack trace localise mais n'explique pas l'intention ; le message sert au `catch` | 107 |
| Classer les exceptions par besoin de l'appelant | C'est la seule classification qui réduit la duplication chez celui qui attrape | 107-108 |
| Envelopper les API tierces et traduire les exceptions | Une seule classe pour une zone ; dépendance minimisée ; mock facilité | 108-109 |
| Une seule classe d'exception par zone, sauf besoin de filtrer | La distinction se fait par le contenu ; une sous-classe ne se justifie que si l'on veut attraper l'une et laisser passer l'autre | 109 |
| Modéliser un cas métier normal comme un objet *special case* | Évite une exception pour une branche prévue ; le client n'a plus de `try` | 109-110 |
| Ne pas retourner `null` | Transfère la charge à l'appelant ; un oubli suffit à faire tomber l'application | 110-111 |
| Retourner une collection vide plutôt que `null` | Rend la boucle inconditionnelle ; itérer sur rien est défini | 111 |
| Ne pas passer `null` | Contamine tout l'aval ; aucun handler utile n'existe pour un bug d'appel | 111-112 |
| Ne pas compter sur les `assert` pour cela | Documente l'intention mais ne change pas le comportement à l'exécution | 112 |

## Chapitre 8 — Boundaries (p. 113-120)

### Le cadrage : on ne contrôle presque rien

Grenning part d'un constat d'économie du logiciel : on achète des paquets, on utilise de l'open source, on dépend d'autres équipes. Il faut donc intégrer du code étranger **proprement**. La frontière est ici au sens littéral : l'endroit où notre code rencontre celui d'un autre, avec ses conventions, son rythme de version et ses défauts.

### Using Third-Party Code (p. 114-115)

La section commence par une tension d'intérêts, formulée avec précision :

- le **fournisseur** cherche l'applicabilité large, donc une interface générique ;
- l'**utilisateur** veut une interface étroite, taillée pour son besoin.

C'est cette tension qui produit les problèmes de frontière. L'exemple est `java.util.Map` (figure 8-1, p. 114).

**La figure 8-1** n'est pas une image dans le fichier source : c'est une liste de méthodes (`clear`, `containsKey`, `entrySet`, `get`, `put`, `putAll`, `remove`, `size`, `values`, plus les méthodes héritées d'`Object` : `equals`, `hashCode`, `getClass`, `notify`, `wait`…). Elle est donc intégralement disponible, mais sous forme de liste, sans la mise en page du livre.

Le raisonnement sur `Map` est un raisonnement par **capacités non désirées** :

- on veut qu'aucun destinataire ne supprime d'entrées — mais `clear()` et `remove()` sont dans l'interface ;
- on veut restreindre les types stockés — mais `Map` ne contraint pas réellement les objets qu'on y place (p. 114).

Le cas concret : un `Map sensors` et, partout, `Sensor s = (Sensor) sensors.get(sensorId)`. Le cast est répété, le type est une convention implicite, et la lecture est moins bonne. Les génériques (`Map<Sensor>`) améliorent la lisibilité (p. 115), **mais ne règlent pas le problème de fond** : `Map<Sensor>` offre toujours plus de capacité que nécessaire, et le type `Map` fuit partout dans le système.

L'argument décisif est un argument de coût de changement, appuyé sur un précédent réel : quand les génériques sont arrivés avec Java 5, l'interface a changé ; des systèmes entiers ont été empêchés d'en profiter à cause du nombre de sites à reprendre (p. 115). Une frontière qui fuit se paie des années plus tard.

**La solution** (p. 115) : une classe `Sensors` qui garde le `Map` privé et n'expose que `getById(String id)` (avec le cast à l'intérieur). Trois bénéfices :

1. l'interface de frontière (`Map`) est **cachée** et peut évoluer sans impact ;
2. l'usage des génériques redevient un **détail d'implémentation** ;
3. l'interface est **taillée et contrainte** pour l'application, donc « easier to understand and harder to misuse » (p. 115), et peut porter des règles de conception et de gestion.

La prescription finale est plus étroite que « encapsulez tout » : ne faites pas circuler un `Map` (ou toute interface de frontière) dans le système ; gardez-la dans la classe, ou la famille de classes, qui l'utilise ; évitez de la retourner ou de l'accepter dans une API publique (p. 115).

### Exploring and Learning Boundaries (p. 116)

Constat de méthode : ce n'est pas notre travail de tester le code tiers, mais il peut être de notre intérêt d'écrire des tests **sur** le code tiers qu'on utilise.

Le problème est posé comme une addition de difficultés : apprendre la bibliothèque est difficile, l'intégrer est difficile, et faire les deux en même temps l'est doublement (p. 116). La conséquence habituelle : de longues sessions de débogage à chercher si le bug est chez nous ou chez eux.

**L'alternative** : écrire des tests pour explorer notre compréhension de l'API, avant de l'utiliser dans le code de production. Jim Newkirk les appelle **learning tests** (p. 116). Leur définition est opérationnelle : on appelle l'API **comme on compte l'utiliser**, on fait des expériences contrôlées, et les tests portent sur ce qu'on veut **obtenir** de l'API, pas sur la totalité de son comportement.

### Learning log4j (p. 116-118)

1. **Premier test** : `Logger.getLogger("MyLogger")` puis `logger.info("hello")`. Résultat : une erreur réclamant un `Appender`. Leçon : le logger ne suffit pas, il faut un canal de sortie.
2. **Deuxième test** : on ajoute un `ConsoleAppender`. Résultat : l'appender n'a pas de flux de sortie. Leçon contre-intuitive : un appender « console » ne sait pas qu'il écrit sur la console.
3. **Troisième test** : `new ConsoleAppender(new PatternLayout("%p %t %m%n"), ConsoleAppender.SYSTEM_OUT)`, après `removeAllAppenders()`. Résultat : ça marche. Puis l'expérimentation continue : retirer `SYSTEM_OUT` fonctionne encore, retirer le `PatternLayout` casse à nouveau.

Le diagnostic est un jugement sur la bibliothèque, pas sur l'apprenant : le constructeur par défaut est « unconfigured », ce qui n'est ni évident ni utile, et l'auteur conclut : « This feels like a bug, or at least an inconsistency, in log4j. » (p. 117). C'est un point de méthode : un learning test documente aussi les **bizarreries** de l'API, et les rend discutables au lieu de les laisser devenir du folklore d'équipe.

**Listing 8-1** (`LogTest.java`, p. 117-118) : trois tests — `basicLogger` via `BasicConfigurator.configure()`, `addAppenderWithStream`, `addAppenderWithoutStream` — et un `@Before` qui remet l'état à zéro (`removeAllAppenders()` sur le logger **et** sur le root logger). Ce `@Before` est la partie la plus importante du listing : il montre que l'état global de la bibliothèque est un piège de test, et que l'isolement se paie par une réinitialisation explicite.

La conclusion pratique : une fois le savoir acquis, on l'**encapsule** dans sa propre classe de logger, pour que le reste de l'application soit isolé de la frontière log4j (p. 118). Le learning test n'est pas un livrable ; c'est le matériau d'une abstraction.

### Learning Tests Are Better Than Free (p. 118)

Trois arguments, de force croissante :

1. **Coût nul** : il fallait apprendre l'API de toute façon ; le test est un moyen isolé et précis de le faire (p. 118).
2. **Rendement positif** : aux montées de version, on rejoue les tests pour détecter les différences de comportement. On obtient une alerte immédiate au lieu d'une régression lointaine.
3. **Contrat de frontière** : même sans besoin d'apprentissage, une frontière propre devrait être bordée de tests sortants qui exercent l'interface **comme le fait le code de production**. Sans eux, on repousse la migration plus longtemps qu'il ne faudrait (p. 118).

Ce troisième point est le plus fort et le moins pratiqué : il transforme des tests d'apprentissage en **tests de conformité** du fournisseur, exécutables à chaque nouvelle version. Le coût de maintenance est réel mais le chapitre ne le chiffre pas (voir § limites).

### Using Code That Does Not Yet Exist (p. 118-119)

Troisième type de frontière : celle qui sépare le **connu de l'inconnu**. Parfois l'autre côté est inconnaissable pour l'instant, parfois on choisit de ne pas regarder plus loin.

**Le récit** (p. 118-119) : une équipe développe un système de radiocommunication ; le sous-système « Transmitter » est mal connu et son interface n'est pas définie. L'équipe refuse de se bloquer et commence loin de la zone inconnue.

Deux idées se combinent ici.

- **L'interface comme expression du besoin.** En butant sur la frontière, l'équipe découvre ce qu'elle **veut** dire au transmitter : le syntoniser sur la fréquence fournie et émettre une représentation analogique des données du flux (p. 119). Elle en fait une interface à elle, `Transmitter`, avec une méthode `transmit(frequency, dataStream)`. C'est « the interface we wished we had » (p. 119).
- **Le contrôle comme bénéfice.** Écrire l'interface qu'on aurait voulu avoir la met sous notre contrôle, ce qui garde le code client lisible et centré sur son objectif.

**La figure 8-2** (« Predicting the transmitter ») est un **schéma absent** du fichier : on n'en a que la légende et le commentaire. Le texte permet néanmoins de reconstituer l'architecture : `CommunicationsController` est isolé de l'API du transmitter par l'interface maison ; quand l'API réelle est définie, un `TransmitterAdapter` (pattern ADAPTER, [GOF]) fait le pont et concentre en un seul endroit ce qu'il faudra changer quand l'API évoluera (p. 119).

Le bénéfice secondaire est un **seam** de test ([WELC]) : un `FakeTransmitter` permet de tester `CommunicationsController` sans le matériel, et des tests de frontière pourront vérifier, une fois l'API connue, qu'on l'utilise correctement (p. 119).

Le raisonnement est celui d'un **pari explicite** : on parie sur la forme du besoin, pas sur l'implémentation. Le coût du pari est l'adaptateur à écrire et le risque d'un écart avec l'API réelle ; le bénéfice est de ne pas être bloqué et de découvrir ses propres exigences plus tôt.

### Clean Boundaries (p. 120)

La conclusion ramène tout à une économie du changement :

- aux frontières, il se passe des choses intéressantes — dont le changement ;
- un bon design absorbe le changement sans investissement massif ;
- quand le code n'est pas sous notre contrôle, il faut protéger l'investissement.

Deux prescriptions : **séparation claire** et **tests qui définissent les attentes** ; et surtout, éviter que trop de code connaisse les particularités du tiers. La formule finale mérite d'être retenue comme critère de conception : « It's better to depend on something you control than on something you don't control, lest it end up controlling you. » (p. 120). Le mécanisme est volontairement banal : très peu d'endroits dans le code référencent la frontière ; on enveloppe (comme `Sensors` pour `Map`) ou on adapte (comme `TransmitterAdapter`). Dans les deux cas : le code parle notre langue, l'usage est cohérent à travers la frontière, et les points de maintenance se réduisent (p. 120).

### Tableau de synthèse — frontières

| Situation | Technique | Coût |
|---|---|---|
| `Map` (ou toute interface large) circule dans le système | Classe dédiée (`Sensors`) qui garde la `Map` privée et expose une méthode métier | Une classe à écrire ; cast et génériques confinés ; l'interface peut évoluer sans propagation |
| Type de frontière accepté/retourné par une API publique | Interdire : le garder dans la classe ou la famille de classes qui l'utilise | Discipline de revue ; parfois une couche de conversion |
| API tierce inconnue, documentation opaque | Learning tests : appeler l'API comme on compte l'utiliser, encoder ce qu'on apprend | Temps d'écriture, jugé nul car l'apprentissage était de toute façon nécessaire |
| Nouvelle version d'une dépendance | Rejouer les learning tests comme tests de conformité | Maintenance des tests ; alerte immédiate sur les écarts |
| API tierce dont les exceptions sont trop fines | Wrapper qui traduit vers une exception unique de la zone | Indirection ; gain : un seul `catch`, dépendance minimisée, mock facilité |
| API qui n'existe pas encore | Définir l'interface désirée (`Transmitter`), puis un `Adapter` quand l'API arrive | Un adaptateur à écrire ; risque d'écart avec l'API réelle ; gain : pas de blocage, meilleur test |
| Besoin de tester du code qui dépend d'un tiers | Seam : interface maison + fake | Un double de test à maintenir |
| Frontière absente (le tiers partout) | C'est le cas à corriger : quelques points de contact seulement | Le coût est différé, jamais évité : il apparaît à la montée de version |
| Frontière prématurée (abstraire tout par précaution) | Rien dans le chapitre ne le recommande ; encapsuler ce qui est **utilisé** à la frontière | Sur-abstraction : classes sans contenu, adaptateurs inutiles |

## Tensions

### Encapsulation vs accès direct

Le chapitre 6 ne dit pas « cachez tout ». Il dit que **l'accès doit être une décision**, pas un réflexe. La tension est réelle : cacher les données protège la liberté de changer la représentation ; exposer des accesseurs donne un point d'extension et rassure les cadres qui les exigent (beans) ; mais un accesseur par champ est un aveu — la structure est publique, seulement déguisée.

Le chapitre 6 assume l'inconfort et le nomme : si les structures avaient des champs publics et les objets des champs privés, la lecture serait claire ; ce sont les conventions intermédiaires qui brouillent le diagnostic (p. 98). Sa position pratique : accepter la convention locale, mais **savoir** laquelle des deux natures on est en train d'écrire, parce que c'est elle qui détermine les coûts de changement.

### Exceptions checked vs unchecked

Feathers tranche, mais la tension reste vive dans le texte lui-même : les checked **documentent** l'échec dans le type et forcent l'appelant à traiter ; elles **cassent** l'encapsulation en imposant la connaissance du détail local sur tout le trajet ; elles sont utiles dans une **bibliothèque critique**, nuisibles en applicatif.

La position n'est donc pas « unchecked partout », mais « unchecked par défaut, checked quand l'appelant doit réellement décider ». Le vrai critère, commun avec la section sur les classes d'exception, est **le besoin de l'appelant**. Le débat « le langage aurait-il dû… » est tranché par l'usage, pas par la théorie.

### Frontière prématurée vs frontière absente

Le chapitre 8 penche visiblement pour l'encapsulation, mais son argument est un argument de **coût de changement**, pas de pureté. Cela laisse une zone grise que le texte n'explore pas. D'un côté, la **frontière absente** : le tiers est partout, et le coût apparaît à la première rupture (Java 5 et les génériques, p. 115). De l'autre, la **frontière prématurée** : on enveloppe une API qu'on utilise deux fois, on écrit un adaptateur pour une interface qui n'arrivera jamais, on abstrait avant de savoir quel besoin existe.

Le chapitre donne un critère implicite : on enveloppe ce qui est **déjà utilisé à plusieurs endroits** (`Map` passé libéralement), et on invente une interface seulement quand **le besoin est clair mais l'API inconnue** (le `Transmitter`). Entre les deux — usage unique, API stable — le texte ne dit rien. Le `Sensors` n'est d'ailleurs pas une obligation : le chapitre précise qu'il ne demande pas d'encapsuler chaque usage de `Map` de cette façon (p. 115).

### `null` vs Special Case

Les deux remèdes au `null` ne sont pas équivalents, et le chapitre 7 les présente sans les hiérarchiser :

| Situation | Remède | Pourquoi |
|---|---|---|
| Absence **anormale** (bug d'appel, handle invalide) | Lever une exception | L'appelant ne peut rien réparer ; il faut remonter |
| Absence **normale et prévue** (pas de dépenses, pas d'employés) | Objet *special case* / collection vide | Le client n'a pas de branche à écrire ; le cas est dans le type |
| API tierce qui retourne `null` | Wrapper qui convertit en exception ou en special case | On ne peut pas changer le tiers ; on change la frontière |

Le point commun est une **règle de localisation** : le cas particulier ne doit pas être traité par chaque appelant, il doit être traité une fois, dans un objet ou dans un wrapper. La différence est le **sens du cas** : anomalie ou branche du domaine. Le test proposé plus haut — « est-ce documenté dans la règle de gestion ? » — suffit à trancher la plupart des cas.

## Ce que les chapitres ne disent pas

- **Aucune mesure.** Les trois chapitres raisonnent par coût de changement, mais ne donnent ni métrique, ni seuil, ni étude. Les preuves sont des anecdotes (Apache, log4j, Java 5) et des raisonnements de coût. C'est cohérent avec le genre, mais un lecteur qui cherche une règle de décision chiffrée ne la trouvera pas.
- **Aucun critère de « assez d'abstraction ».** Le chapitre 6 dit qu'il faut « serious thought » (p. 95) sans dire comment reconnaître une bonne abstraction. Le lecteur doit fournir son jugement ; c'est la limite la plus gênante pour un agent.
- **Pas de traitement des ressources.** Le titre parle de `try-catch-finally`, l'exemple n'a pas de `finally` et ferme le flux dans le `try` (p. 106). Rien sur try-with-resources, les fuites de descripteurs, la libération en cas d'erreur partielle, les constructeurs à moitié initialisés.
- **Pas de concurrence.** Aucune section sur les erreurs en contexte multithread, les *special case* partagés et immuables, la visibilité, les exceptions asynchrones. Le chapitre 6 parle d'atomicité d'un setter sans discuter le sens concurrent du mot.
- **Pas d'`Optional` ni de nullabilité typée.** Le chapitre 7 interdit de passer `null` par convention, mais ne discute aucun mécanisme de type qui l'imposerait (le livre précède leur généralisation). La règle reste donc sociale.
- **Pas de granularité pour les learning tests.** Le texte affirme un rendement positif (p. 118) sans dire combien de temps on garde ces tests, quand on les supprime, ni comment les distinguer de tests de non-régression. Le coût de maintenance n'est pas discuté.
- **Pas de gestion de version ni de sécurité.** Le chapitre 8 parle de « nouvelles versions » et de rupture de compatibilité, mais pas de politique de mise à jour, de licences, de chaîne d'approvisionnement, ni du risque qu'un code tiers soit malveillant. Le périmètre est la propreté de la frontière, pas la gouvernance de dépendance.
- **Pas de frontière architecturale.** `Map`, `ACMEPort` et `Transmitter` sont des frontières de code. Les frontières de modules, de services, de contextes ne sont pas traitées ; le mot « boundary » reste local.
- **Pas de règle pour les API fluides.** La Law of Demeter, prise à la lettre, condamne les builders et les DSL en chaîne. Le chapitre ne mentionne pas ce cas, alors que ce sont des objets qui retournent des objets **exprès**.
- **Peu sur la validation.** Ni le chapitre 6 ni le chapitre 7 ne dit où placer la validation d'un DTO ou d'un Active Record (format dans la structure ? règle dans l'objet métier ?). La séparation est recommandée, la répartition n'est pas donnée.

## Lecture d'agent

Pour un agent qui écrit ou relit du code, ces chapitres se traduisent en **gestes vérifiables**, pas en principes.

### Avant d'écrire

1. **Nommer la nature de ce qu'on crée.** Objet (invariants, comportement, données cachées) ou structure (données exposées, comportement ailleurs) ? Si la réponse est « un peu des deux », c'est l'hybride de la p. 99 : il faut trancher avant d'écrire.
2. **Identifier l'axe de changement.** Va-t-on ajouter des **types** (→ objet, polymorphisme) ou des **fonctions** (→ structure + procédures) ? Si l'on ne sait pas, choisir l'option qui garde la porte ouverte localement, pas globalement.
3. **Écrire le `try-catch` avant le corps.** Fixer ce que l'appelant doit voir, puis remplir la zone protégée en supposant que rien n'échoue.
4. **Décider du contrat `null` avant la signature.** Pas de `null` en retour, pas de `null` en argument ; si le cas est normal, prévoir le *special case* dès la conception.
5. **Dessiner la frontière avant d'appeler le tiers.** Une classe ou une interface à nous, même minuscule, plutôt qu'un type tiers dans la signature publique.

### Pendant la relecture — signaux et actions

| Signal dans le code | Diagnostic | Action | Page |
|---|---|---|---|
| Un getter et un setter par champ, générés | Structure déguisée en objet ; abstraction non pensée | Se demander quelle opération le client veut vraiment ; la nommer à sa place | 93-95 |
| Deux setters pour des champs liés (`setX`, `setY`) | Pas de politique d'accès ; état intermédiaire possible | Un setter atomique, ou une méthode métier qui porte l'invariante | 94 |
| Chaîne `a.getB().getC().getD()` | Train wreck ; navigation dans des objets | Demander à `a` de faire l'action, pas de fournir le chemin | 98-100 |
| Objet avec du comportement **et** des accesseurs qui exposent tout | Hybride | Séparer : structure + objet métier, ou fermer les accès | 99 |
| `instanceof` en cascade dans une classe de service | Procédural assumé ; acceptable si l'axe est « nouvelles fonctions » | Vérifier l'axe ; si les types changent souvent, passer au polymorphisme | 95-97 |
| `catch (Exception e)` générique qui traîne | Échafaudage non resserré | Réduire au type réel ; traduire vers l'exception de la zone | 105-106 |
| Trois `catch` qui font la même chose | Découpage dicté par le fournisseur | Wrapper + exception unique | 108-109 |
| `throws` checked qui remonte toute la pile | Violation d'Open/Closed, encapsulation cassée | Passer en unchecked, ou traiter au plus près | 106-107 |
| Exception utilisée pour une branche métier normale | Exception comme flux de contrôle | *Special case* | 109-110 |
| `if (x != null)` en série | Régime de `null` contaminant | Retourner un objet vide/spécial, ou lever | 110-111 |
| `assert p != null` en production | Documentation sans effet | Interdire le `null` par convention, ou typer l'absence | 112 |
| `Map`, `List` ou type tiers dans une signature publique | Frontière qui fuit | Envelopper, restreindre, cacher | 114-115 |
| Aucun test sur une bibliothèque qu'on vient d'adopter | Compréhension non vérifiée | Learning test avant intégration | 116-118 |
| Adaptateur écrit pour une API qui n'existe pas encore | Pari explicite, pas une erreur | Documenter l'interface désirée ; prévoir le seam de test | 118-119 |

### Ce qu'un agent ne doit pas conclure

- **« Il faut toujours encapsuler. »** Faux : le chapitre 6 recommande explicitement des structures de données nues quand l'axe est fonctionnel (p. 97), et le chapitre 8 refuse d'imposer un wrapper à chaque `Map` (p. 115).
- **« Un point par ligne. »** Ce n'est pas la Law of Demeter ; c'est une caricature. La règle porte sur la connaissance de la structure interne des **objets**, pas sur le nombre d'appels (p. 98).
- **« Les exceptions checked sont mauvaises. »** Le texte les juge utiles dans une bibliothèque critique (p. 107). La règle est contextuelle.
- **« Renvoyer `null`, c'est acceptable si on documente. »** Non : le remède proposé est structurel (*special case*, exception, collection vide), pas documentaire (p. 110-111).
- **« Toute dépendance tierce doit être adaptée. »** Le chapitre 8 vise les frontières **utilisées largement** ou **exposées au changement** ; il ne demande pas une couche pour chaque appel.

### Trois questions à poser à une revue

1. **Quel axe de changement ce code sert-il ?** Si la réponse est floue, le design l'est aussi.
2. **Où le cas particulier est-il traité ?** S'il l'est chez chaque appelant, il est au mauvais endroit.
3. **Combien d'endroits connaissent le tiers ?** Si le compte dépasse « quelques-uns », la frontière est déjà trouée.
