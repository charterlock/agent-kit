# Grands refactorings, réalité industrielle, outils, rythme

Source : chapitres 12 à 15 et bibliographie (p. 293-337). Les quatre derniers chapitres ne sont pas un catalogue : ils traitent de la **conduite** d'un chantier, de la **résistance** des organisations, de l'**outillage** et du **savoir-faire**.

---

## 1. Big Refactorings (Kent Beck et Martin Fowler, p. 293-310)

### La nature du jeu (p. 293)

Les chapitres 6 à 11 donnaient « the individual "moves" of refactoring » ; il manque « a sense of the whole "game" ». Trois différences essentielles :

1. **Les étapes sont beaucoup moins détaillées.** « the steps aren't nearly as carefully spelled out as in the previous refactorings » — parce que les situations varient trop : « When you are adding a parameter to a method, the mechanics are clear because the scope is clear. When you are untangling an inheritance mess, every mess is different. »
2. **La durée.** Les petits refactorings tiennent en minutes ou une heure ; « We have worked at some of the big refactorings for months or years on running systems. » Conséquence : impossible d'arrêter la production pour ranger, il faut « make like Hansel and Gretel and nibble around the edges, a little today, a little more tomorrow ».
3. **La conduite.** « you should be guided by your need to do something else » ; « Do the refactorings as you need to add function and fix bugs. You don't have to complete the refactoring when you begin. » On s'arrête dès que la tâche réelle est atteinte.

Trois propriétés assumées, qui manquent aux petits refactorings :

- **Pas de gratification immédiate** : « You will have to have a little faith that you are making the world a little safer for your program each day » (p. 293).
- **Coordination d'équipe** : « The big refactorings require a degree of agreement among the entire programming team that isn't needed with the smaller refactorings » — toute l'équipe doit savoir qu'un grand refactoring est « in play ». Illustration par la blague des deux types qui poussent la voiture dans des directions opposées en haut d'une colline (p. 293).
- **Pas d'exemple complet** : montrer chaque grand refactoring en entier demanderait « easily … a hundred pages each. We know this, because Martin tried it » ; les exemples sont réduits à « a few sketchy diagrams ».

**Justification de fond** : « Accumulation of half-understood design decisions eventually chokes a program as a water weed chokes a canal » (p. 294). La métaphore file : les décisions à moitié comprises étendent leurs effets comme la mauvaise herbe ses vrilles, et « No one or two or even ten individual actions will be enough to eradicate the problem ».

**Réserve méthodologique** : « These are examples of the kind of thing, rather than any attempt to cover the whole ground » (p. 294). La recherche sur le refactoring s'est concentrée sur les petits ; parler des grands est « very new » et vient surtout de l'expérience de Kent Beck, « which is greater than anyone's with doing this on a large scale ».

---

### 1.1 Tease Apart Inheritance — p. 294-300

**Situation.** « You have an inheritance hierarchy that is doing two jobs at once. » → « Create two hierarchies and use delegation to invoke one from the other. »

**Motivation.** « Inheritance is great. It helps you write dramatically "compressed" code in subclasses » (p. 295) : une seule méthode peut peser plus que sa taille selon sa position dans la hiérarchie. Mais l'usage se dégrade insensiblement : une petite sous-classe, puis une autre, et une semaine plus tard « you are swimming in spaghetti. Without a paddle ».

Trois maux du fouillis : duplication de code, « the bane of the programmer's existence » ; changements plus difficiles, les stratégies de résolution étant dispersées ; code incompréhensible — on ne peut plus dire « This hierarchy here, it computes results » mais seulement décrire les sous-classes tabulaires et, sous chacune, les sous-classes par pays.

**Heuristique de détection (p. 296).** « If every class at a certain level in the hierarchy has subclasses that begin with the same adjective, you probably are doing two jobs with one hierarchy. »

**Mechanics.**
1. Identifier les tâches distinctes ; dessiner une grille à deux dimensions (ou trois, quatre, « if your hierarchy is a real mess and you have some really cool graph paper »), axes étiquetés par les tâches. Plus de deux dimensions ⇒ applications répétées, une à la fois.
2. Décider quelle tâche reste dans la hiérarchie courante et laquelle migre.
3. `Extract Class` sur la superclasse commune pour créer l'objet de la tâche secondaire + variable d'instance.
4. Créer des sous-classes de l'objet extrait pour chaque sous-classe d'origine ; initialiser la variable.
5. `Move Method` dans chaque sous-classe pour transférer le comportement.
6. Supprimer les sous-classes vidées.
7. Continuer jusqu'à disparition de toutes ; envisager ensuite `Pull Up Method` / `Pull Up Field`.

**Exemple.** `Deal` → `Active Deal`, `Passive Deal` → `Tabular Deal`. Genèse racontée : `Deal` affichait une seule transaction ; quelqu'un a voulu un tableau, d'où la sous-classe expérimentale ; puis « Oh, you want tables of passive deals, too? No problem, another little subclass ». Deux mois plus tard, « the deal logic is tangled with the presentation logic » (p. 297).

Grille : type de deal (actif/passif) × style de présentation (unitaire/tabulaire). Choix de l'axe : « The dealness of the object is far more important than the presentation style » (p. 298), donc `Deal` reste. Puis, immédiatement, un critère plus prosaïque : « Practically speaking, we should probably leave alone the job that has the most code associated with it, so there is less code to move. » **Deux critères coexistent sans être hiérarchisés.**

Objection anticipée : « Don't we have more classes now than we did before? How is this supposed to make my life better? » Réponse : « It is true that sometimes you have to take a step backward before you can take two steps forward » ; l'hiérarchie extraite peut presque toujours être simplifiée ensuite, mais « it is safer to take the refactoring one step at a time than to jump ten steps ahead to the already simplified design » (p. 299).

**Résultat.** « When we've done this refactoring, we've always been able to dramatically simplify the extracted class and often further simplify the original object » (p. 300). Actif/passif et unitaire/tabulaire finissent portés par « a couple of variables » ; « You don't need subclasses at all ».

**Coût.** Passage transitoire par plus de classes ; rythme d'une étape à la fois ; durée de la catégorie : « months or years ». L'exemple demande explicitement au lecteur d'« imagine it happening » : il n'est pas déroulé.

---

### 1.2 Convert Procedural Design to Objects — p. 300-302

**Situation.** « You have code written in a procedural style. » → « Turn the data records into objects, break up the behavior, and move the behavior to the objects. »

**Motivation.** Anecdote : un client impose deux principes absolus à ses développeurs — « (1) you must use Java, (2) you must not use objects » (p. 301). « although Java is an object-oriented language, there is more to using objects than calling a constructor. Using objects well takes time to learn. »

Situation visée : « long procedural methods on a class with little data and dumb data objects with nothing more than accessors ». Nuance souvent oubliée : « We are not saying that you should never have objects with behavior and little or no data » — les petits objets stratégie sont légitimes quand on veut faire varier un comportement, mais ils restent petits et répondent à un besoin précis.

**Mechanics.**
1. Chaque type d'enregistrement devient un « dumb data object » avec accesseurs ; en base relationnelle, une table → un objet.
2. Regrouper tout le code procédural dans une seule classe — singleton « for ease of reinitialization » ou méthodes statiques.
3. Découper chaque longue procédure par `Extract Method` et associés ; `Move Method` place chaque morceau dans la classe de données muette appropriée.
4. Continuer jusqu'à ce que la classe d'origine n'ait plus de comportement. « If the original class was a purely procedural class, it's very gratifying to delete it. »

**Exemple.** Aucun exemple propre : renvoi à l'exemple du chapitre 1, « particularly the first stage, in which the statement method is broken up and distributed ».

**Limite.** Le refactoring ne dit rien du choix des responsabilités ; il ne garantit pas un bon découpage, seulement un déplacement du comportement vers les données.

---

### 1.3 Separate Domain from Presentation — p. 302-306

**Situation.** « You have GUI classes that contain domain logic. » → « Separate the domain logic into separate domain classes. »

**Motivation.** MVC (Smalltalk-80) comme référence : « The gold at the heart of MVC is the separation between the user interface code (the view, these days often called the presentation) and the domain logic (the model) » (p. 303). Bénéfices : deux parties complexes rendues plus modifiables ; présentations multiples d'une même logique.

Constat de terrain : « this is not how most people who work with GUIs do their design ». La plupart des environnements client-serveur imposent un « logical two-tier design : the data sits in the database and the logic sits in the presentation classes », et « The environment often forces you toward this style of design, making it hard for you to put the logic anywhere else ».

**Mechanics.**
1. Une classe de domaine par fenêtre.
2. Pour une grille, une classe représentant les lignes, tenue dans une collection sur la classe de domaine.
3. Examiner les données de la fenêtre : usage purement UI → restent ; usage domaine sans affichage → `Move Method` ; usage mixte → `Duplicate Observed Data`.
4. Examiner la logique : `Extract Method` pour séparer affichage et métier, puis `Move Method`.
5. Résultat : « presentation classes that handle the GUI and domain objects that contain all the business logic. The domain objects will not be well factored, but further refactorings will deal with that » (p. 303). **Le refactoring livre une séparation, pas un modèle propre.**

**Exemple.** Programme de saisie et de tarification de commandes, base relationnelle, tout le comportement dans `Order Window`. Création de `Order` et `OrderLine`. Choix directeur : « We work from the window rather than the database » (p. 305) — partir de la base est « a reasonable strategy, but our biggest risk is mixing presentation and domain logic ». Astuce de lecture : examiner les instructions SQL embarquées, « Data pulled back from SQL statements is domain data » (p. 305).

Cas simple : le champ `codes` n'est pas affiché directement et n'est pas un composant AWT → `Move Field` direct. Cas difficiles : les composants AWT à la fois affichés et utilisés par le domaine → `Duplicate Observed Data` obligatoire. « This is a slow process. » Indicateur de fin concret et vérifiable : « You can get a nice sense of completion by removing the import of java.sql from the order window. »

**Règle d'arbitrage par le risque (p. 305-306), formulation décisive** : « you have to pay attention to where your risk is ». Si le mélange présentation/domaine est le risque principal, tout séparer avant le reste ; si autre chose prime (ex. stratégies de tarification), sortir d'abord la logique de la zone à haut risque. « If you can refactor and leave some logic in the window, do so to address your biggest risk first. »

**Limite.** Le modèle obtenu est « a long way from being well factored » (p. 306) ; aucune mesure de coût.

---

### 1.4 Extract Hierarchy — p. 306-310

**Situation.** « You have a class that is doing too much work, at least in part through many conditional statements. » → « Create a hierarchy of classes in which each subclass represents a special case. »

**Motivation.** Récit typique : on croit qu'une classe implémente une idée, puis on découvre « that it is really implementing two or three or ten ». On ajoute « a flag and a couple of tests », encore un mois plus tard, et « A year later you have a real mess: flags and conditional expressions all over the place » (p. 307). Métaphore du couteau suisse qui finit par ouvrir des boîtes, couper de petits arbres, « shine a laser point at reluctant presentation bullet items, and, oh yes, I suppose cut things ».

**Condition d'applicabilité, restrictive.** « The strategy here works only if your conditional logic remains static during the life of the object. If not, you may have to use Extract Class before you can begin separating the cases from each other » (p. 307). Un état qui varie dans la vie de l'objet invalide l'approche par sous-classes.

**Avertissement de rythme.** « Don't be discouraged if Extract Hierarchy is a refactoring that you can't finish in a day. It can take weeks or months to untangle a design that has become snarled. Do the steps that are easy and obvious, then take a break. Do some visibly productive work for a few days. When you've learned something, come back and do a few more easy and obvious steps » (p. 307). C'est l'énoncé le plus net du grignotage.

**Mechanics — variante A, variations encore incertaines (p. 308).**
1. Identifier une variation ; si elle peut changer pendant la vie de l'objet, `Extract Class` pour l'isoler.
2. Créer une sous-classe pour ce cas et appliquer `Replace Constructor with Factory Method` sur l'original.
3. Copier une à une les méthodes contenant la logique conditionnelle dans la sous-classe, puis les simplifier grâce à ce qu'on peut affirmer des instances de la sous-classe ; `Extract Method` dans la superclasse si nécessaire.
4. Continuer jusqu'à pouvoir déclarer la superclasse abstraite.
5. Vider les méthodes redéfinies et les déclarer abstraites.

**Mechanics — variante B, variations claires d'emblée.**
1. Une sous-classe par variation.
2. `Replace Constructor with Factory Method`. Si les variations sont marquées par un type code : `Replace Type Code with Subclasses` ; si elles peuvent changer pendant la vie de l'objet : `Replace Type Code with State/Strategy`.
3. `Replace Conditional with Polymorphism` sur les méthodes conditionnelles ; isoler par `Extract Method` la partie qui varie seule.

**Exemple.** Programme de facture d'électricité : `Customer` et `Billing Scheme`, ce dernier concentrant des conditionnelles — tarifs été/hiver, plans résidentiel, petite entreprise, « lifeline », handicap. On choisit un aspect récurrent, le plan handicap, on crée la sous-classe, on fait dépendre la fabrique du handicap, puis on copie `createBill` dans la sous-classe et on simplifie : `if (disabilityScheme()) doSomething` devient `doSomething` (p. 309-310). Et « If disabilities are exclusive of the business scheme we can eliminate any code that is conditional on the business scheme ».

Hygiène recommandée : séparer le code variable du stable via `Extract Method` et `Decompose Conditional`. Puis passer à une deuxième variation (lifeline) et **comparer** : chercher les méthodes de même intention mais d'implémentation différente, leur donner la même signature, quitte à retoucher la première variation. « as we do more variations, the pattern of similar and varying methods tends to stabilize, making additional variations easier » (p. 310).

**Limite.** Pas d'exemple complet ; l'extrait s'arrête au milieu du processus, sans consolidation finale ni discussion du coût. Le refactoring suppose un jeu de tests solide, jamais mentionné ici.

---

## 2. Refactoring, Reuse, and Reality (William Opdyke, p. 311-327)

Chapitre d'un autre auteur, avec une thèse explicite : les obstacles au refactoring ne sont pas techniques mais **culturels et économiques**, et ils valent pour toute évolution logicielle.

### 2.1 Origine et malentendu (p. 311-312)

Rectification historique : « At first glance, it might appear that refactoring began in academic research labs. In reality, it began in the software development trenches » — chez les programmeurs Smalltalk confrontés au développement de frameworks.

Contexte Bell Labs, systèmes de commutation : « Most of the cost of developing these systems comes not in developing the initial release but in changing and adapting the systems over time » (p. 311). C'est la justification économique du sujet.

Retour de thèse (1993) : « a strange thing happened. The people around me were not nearly as excited about refactoring as I was » (p. 312). Exposé de 45 minutes, très peu de questions, un seul participant intéressé. « People just didn't seem to get it. »

Leçon de Ralph Johnson, formulée comme une règle : « if someone (a reviewer of a paper, an attendee at a talk) comments, "I don't understand" or just doesn't get it, it's our fault. It is our responsibility to work hard to develop and communicate our ideas » (p. 312).

Deux causes du malentendu : la nouveauté de l'OO — « the typical researcher's dilemma — the state of the art was beyond the state of common practice » ; et « another, troubling cause » : des raisons de bon sens rendaient les développeurs réticents même convaincus des bénéfices.

### 2.2 Les deux extrêmes et les quatre réticences (p. 312-313)

Scénario idéal écarté : projet neuf, sans compatibilité descendante, problème compris, financeur patient — « for most of us such a scenario is only a dream ».

- **Réécrire** valorise l'expérience de conception, mais « Who will foot the bill? How can you be sure that the new system does everything the old system used to do? »
- **Copier-modifier** paraît expédient, peut même passer pour de la réutilisation, « you don't even have to understand what you are reusing ». Conséquence : « errors propagate themselves, programs become bloated, program design becomes corrupted, and the incremental cost of change escalates ».

« Refactoring is a middle ground between the two extremes » (p. 313).

**Les quatre raisons de ne pas refactoriser**, toutes présentées comme « all valid concerns » :

1. Ne pas savoir comment faire.
2. Bénéfices à long terme, et « In the long term, you might not be with the project to reap the benefits. »
3. « Refactoring code is an overhead activity; you're paid to write new features. »
4. « Refactoring might break the existing program. »

Elles sont techniques et managériales, et toutes doivent être traitées avant adoption. **Lecture d'agent** : ce sont les quatre objections à traiter dans une proposition de refactoring, pas des sophismes à balayer.

### 2.3 Bas niveau, haut niveau, détection (p. 313-314)

Approche « minimalist » du Software Refactory project : un jeu réduit de refactorings, dérivé de l'expérience.

- **Bas niveau** : créer/supprimer classe, variable, fonction ; changer attributs et droits d'accès ; déplacer variables et fonctions entre classes.
- **Haut niveau** : créer une superclasse abstraite, simplifier une classe par sous-classage et simplification des conditionnelles, détacher une partie d'une classe en composant réutilisable (souvent conversion entre héritage et délégation/agrégation).
- « The more complex refactorings are defined in terms of the low-level refactorings » (p. 313) — pour l'automatisation et la sûreté.

Outils d'analyse : détecter les fonctions à trop d'arguments ou trop longues, les similarités structurelles (deux fonctions quasi identiques issues d'un copier-modifier), les variables homonymes pouvant devenir une variable héritée. Réserve : « These structural abnormalities or structural similarities don't always mean that you'd want to apply a refactoring, but often they do. »

**Analogie avec lint, avec limite assumée** : « The tool isn't smart enough to understand the meaning of the program. Only some of the suggestions it makes on the basis of structural program analysis may be changes you really want to make. As a programmer, you make the call. » Enseignement : « There is no substitute for experience » (p. 314).

### 2.4 Ce que le C++ change (p. 314-318)

**Ce qui aide** : le typage statique borne les références ; l'héritage et le contrôle d'accès réduisent les sites possibles (privé → classe et amis ; protégé → plus les sous-classes ; public → plus les opérations sur instances) ; les homonymes sont plus faciles à distinguer qu'en Smalltalk ; l'environnement signale souvent les bugs introduits ; les bonnes pratiques (membres privés/protégés, héritage modélisant généralisation/spécialisation) facilitent le refactoring.

**Ce qui complique** :

- compatibilité C : « a double-edged sword » ; C++ autorise des styles qui violent les principes d'une conception saine ;
- pointeurs, casts, `sizeof(object)` : alias rendant indéterminables toutes les références, et exposition de la représentation interne ;
- disposition mémoire (V-table) : les membres hérités précèdent les membres locaux. Déplacer une variable vers une superclasse est « generally safe » si toutes les références passent par l'interface ; ça ne l'est plus avec de l'arithmétique de pointeurs ;
- test conditionnel sur la taille : `if (sizeof(object)==15)` ; retirer une variable non référencée change la taille et inverse le test ;
- résolution à la compilation → recompilation et édition de liens avant test : « the cost per iteration (in terms of recompilation and retesting) is higher for C++ programs; thus programmers tend to be less willing to make these small changes » (p. 317). Smalltalk et CLOS offrent interprétation et compilation incrémentale ;
- bases de données : un changement de structure d'objet peut exiger un changement de schéma ;
- pas de protocole métaobjet comparable à CLOS : « Fortunately, the cases in which I wanted or needed these features were few and far between » (p. 318).

Jugement assumé sur les pratiques extrêmes : « My point is that these features … are provided in C++, and there are programmers experienced in using them. Migrating from C to C++ does not an object-oriented programmer or designer make » (p. 317).

### 2.5 Bénéfices à court terme (p. 318-320)

Contexte : les organisations sont jugées sur la performance à court terme. « Can refactoring make a difference in the near term? » Le refactoring est pratiqué avec succès depuis plus de dix ans dans une culture Smalltalk qui valorisait clarté, simplicité et réutilisation, où l'on refactorisait « because it was the right thing to do ». Mais ces groupes avaient des valeurs différentes de celles de l'industrie : « Martin and I are both aware that for refactoring to be embraced by the mainstream software development community, at least some of its benefits must be near term » (p. 318).

**Étude de cas : le framework de systèmes de fichiers Choices.** Implémente BSD Unix, puis System V, MS-DOS, persistant, distribué. Méthode initiale : cloner l'implémentation BSD et modifier le clone — « The resultant implementation worked, but there was lots of duplicate code » (p. 318-319). Puis refactoriser : superclasses abstraites pour le commun, variables et fonctions remontées ; quand deux fonctions sont presque identiques, définir dans chaque sous-classe des fonctions contenant les différences et remplacer les segments correspondants par des appels ; rendre le code progressivement plus semblable ; remonter quand elles deviennent identiques.

Bénéfices observés :

- **court terme** : bug corrigé en un seul endroit, taille de code réduite, séparation nette du spécifique et du commun ;
- **moyen terme** : les abstractions servent aux formats suivants ; le « commun » n'est pas forcément commun au troisième format, mais constitue « a valuable starting point » ; « the framework development team found that over time it took less effort to incrementally add support for a new file system format. Even though the newer formats were more complex, development was done by less experienced staff » (p. 319).

**Analogie santé.** Le refactoring est comme l'exercice et une alimentation équilibrée : certains vivent dans des cultures qui encouragent ces habitudes, d'autres s'en passent un temps sans effet visible, « We can always make excuses, but we are only fooling ourselves » ; certains ne se motivent qu'au point de crise. Précautions : consulter un expert — médecin pour la santé, livre, articles et collègues expérimentés pour le refactoring. Mention de « role models » positifs et de « Negative models » dont « their future and the future of the software systems they produce may not be rosy ».

Formule de clôture : « Refactoring can achieve near-term benefits and make the software easier to modify and maintain. Refactoring is a means rather than an end » (p. 320).

### 2.6 Réduire le surcoût (p. 320)

Objection citée en style direct : « "Refactoring is an overhead activity. I'm paid to write new, revenue-generating features." » Réponse en trois points : outils et techniques permettent un refactoring rapide et relativement indolore ; les expériences rapportées suggèrent que le surcoût est « more than compensated by reduced efforts and intervals in other phases » ; et « Although refactoring may seem a bit awkward and an overhead item at first, as it becomes part of a software development regimen, it stops feeling like overhead and starts feeling like an essential » (p. 320).

Honnêteté méthodologique sur les témoignages : « This statement is easy to make but difficult to substantiate. To the skeptics among you, my advice is just do it, then decide for yourself. Give it time, though. »

### 2.7 Refactoriser en sécurité (p. 320-323)

Contexte : enjeux financiers, légaux et éthiques de services continus et fiables. Observation ironique : « many of us preach safety first to our children … but in our roles as programmers scream for freedom, a hybrid of the Wild West gunslinger and teenage driver ».

**Position de l'auteur, explicite** : une approche « somewhat more structured and rigorous » que celle de Fowler, capable d'éliminer beaucoup d'erreurs (p. 320). C'est le point de désaccord du livre.

**Quatre paris possibles pour la sûreté** (p. 321) : faire confiance à ses capacités de codage ; au compilateur ; à la suite de tests ; à la revue de code. Fowler privilégie les trois premiers ; les organisations moyennes et grandes ajoutent la revue.

**Limites de chacun**, énumérées sans concession :

- « Programmers are fallible, even you (I know I am). »
- erreurs subtiles invisibles au compilateur, « especially scoping errors related to inheritance » ;
- Perry et Kaiser (et d'autres) ont montré que l'idée reçue selon laquelle l'héritage simplifie le test est fausse ; « Unless your test designer is omniscient or pays great attention to detail, there are likely to be cases your test suite won't cover. Testing all possible execution paths in a program is a computationally undecidable problem » ;
- les relecteurs sont faillibles et peuvent être trop occupés.

**Approche par outil.** Un analyseur de programme répond à des questions de portée, de typage et de sémantique. Exemple : supprimer une variable — l'outil vérifie les références ; s'il en existe, l'opération laisserait des références pendantes, donc « this refactoring would not be safe ».

**Définition formelle.** La sûreté s'exprime en termes de propriétés du programme (portée, typage) devant rester vraies après refactoring ; ces propriétés sont comparables aux contraintes d'intégrité d'un changement de schéma de base de données. Chaque refactoring a des **préconditions nécessaires** ; l'outil n'exécute que si tout est sûr (p. 322).

**Sûreté par construction.** Les refactorings bas niveau sont triviaux à vérifier ; les haut niveau sont *définis* en termes de bas niveau. « By showing that each step of a more complicated refactoring is safe, we can know by construction that the refactoring is safe » (p. 322).

**Faux négatifs assumés.** « There are some (relatively rare) cases in which a refactoring might actually be safe to apply to a program but a tool can't be sure. In these cases the tool takes the safe route and disallows the refactoring » (p. 322). Exemple : référence à une variable à supprimer, située dans une branche jamais exécutée. « The tool makes the user aware of the implications of the reference rather than blindly applying the change. »

**Praticité.** Toute la vérification peut être enfouie sous le capot ; « Many levels of safety can be applied to refactoring. Some are easy to apply but don't guarantee a high level of safety » (p. 322).

**Effets de bord.** L'outil n'élimine pas la compilation, les tests et la revue, « particularly in the development or evolution of real-time systems ». Certains refactorings accélèrent le programme et peuvent déplacer un goulot d'étranglement ; « Conversely, some refactorings may slow overall performance a bit, but in general such effects on performance are minimal » (p. 323).

**Portée exacte.** « These approaches don't detect or fix bugs that were in the program before it was refactored. However, refactoring may make it easier to spot such bugs and correct them » (p. 323).

### 2.8 Deux préoccupations supplémentaires (p. 323)

- **Propriété collective du code** : mécanismes classiques de gestion du changement ; si le logiciel est bien conçu et refactorisé, les sous-systèmes sont assez découplés pour que beaucoup de refactorings n'affectent qu'une petite partie du code.
- **Versions ou lignes de code multiples** : si le refactoring concerne toutes les versions, chacune doit être vérifiée ; s'il n'en concerne que certaines, la vérification est simplifiée ; le refactoring peut aider à fusionner variantes et versions.

Aveu de distance culturelle : « persuading software professionals of the practical value of refactoring is quite different from persuading a doctoral committee that refactoring research is worthy of a Ph.D. It took me some time after completing my graduate studies to fully appreciate these differences » (p. 323).

### 2.9 Transfert de technologie (p. 324-325)

Les préoccupations réelles ne sont pas propres au refactoring : elles valent pour l'évolution et la réutilisation logicielles. Quatre préoccupations analogues pour un programme de réutilisation : le personnel peut ne pas savoir quoi réutiliser ni comment ; il peut ne pas être motivé sans bénéfice à court terme ; surcoût, courbe d'apprentissage et coût de découverte doivent être traités ; l'adoption ne doit pas être disruptive.

**Modèle de Geoffrey Moore** : courbe en cloche — innovateurs et *early adopters* en tête, *early* et *late majority* dans la bosse, retardataires en queue. « many ideas that appeal to the innovators and early adopters ultimately fail because they never make it across the chasm to the early and late majorities » (p. 324). Le clivage tient aux motivations : les premiers cherchent nouveauté et visions de rupture ; les majorités cherchent maturité, coût, support et preuves d'application réussie chez des pairs comparables.

Application : « Software researchers are most often what Moore refers to as innovators. Software developers and especially software managers often are part of the early and late majorities » ; il faut donc « reach software development professionals on their terms » (p. 325).

Validation par Ralph Johnson, directeur de thèse : ces principes ne valent pas seulement pour le refactoring et la réutilisation, « they are generic issues of technology transfer » ; « Technology transfer is difficult, but it can be done » (p. 325).

---

## 3. Refactoring Tools (Don Roberts et John Brant, p. 328-332)

### 3.1 Le constat (p. 328)

« One of the largest barriers to refactoring code has been the woeful lack of tool support for it. » Même en Smalltalk, longtemps, « most of the work is still being done by hand ».

Le changement est d'abord économique : le refactoring manuel est « time consuming », et « This simple fact prevents programmers from making refactorings they know they should, simply because refactoring costs too much ». Rendre le refactoring aussi peu coûteux que reformater du code permet de nettoyer de la même façon qu'on nettoie l'apparence.

**Témoignage de Kent Beck, décisif** :

> « [The Refactoring Browser] completely changes the way you think about programming. All those niggling little "well, I should change this name but …" thoughts go away, because you just change the name because there is always a single menu item to just change the name. »

> « When I started using this tool, I spent about two hours refactoring at my old pace. I would do a refactoring, then just kind of stare off into space for the five minutes it would have taken me to do the refactoring by hand, then do another and stare into space again. After a while, I caught myself and realized that I had to learn to think bigger refactoring thoughts and think them faster. Now I use probably half refactoring and half entering new code, all at the same speed. »

Conséquence : le refactoring cesse d'être une activité séparée. « Very rarely do we say, "Now I'm programming" and "Now I'm refactoring" » ; on enchaîne dans une même phrase : extraire, remonter, ajouter l'appel. Et : « Because I don't have to test after the automated refactorings, the activities flow into each other, and the process of switching hats becomes much less evident, although it is still occurring » (p. 328). **Les deux chapeaux subsistent : ils deviennent seulement moins visibles.**

**Déroulé outillé de `Extract Method`.** Sélection du texte, item de menu ; l'outil juge la légalité de la sélection (sélection partielle d'un identifiant, affectations à une variable sans toutes ses références) ; calcul du nombre de paramètres ; demande du nom et de l'ordre ; extraction, remplacement par un appel, création de la méthode. « The entire process takes about 15 seconds » — à comparer aux étapes manuelles du catalogue.

### 3.2 Deux conséquences de méthode (p. 329)

**Sur la conception** :

- « As refactoring becomes less expensive, design mistakes become less costly. Because it is less expensive to fix design mistakes, less design needs to be done up front. »
- « Upfront design is a predictive activity because the requirements will be incomplete. »
- Avant : on vivait avec la conception initiale car le changement coûtait trop cher. Avec l'outil : « we can allow the design to be more fluid » ; on conçoit pour le problème courant, en sachant qu'on pourra étendre.
- « No longer do we need to attempt to predict every possible way the system might change in the future. »
- Si le code devient awkward selon les smells du chapitre 3, on change la conception rapidement.

**Sur les tests.** Moins de tests nécessaires puisque beaucoup de refactorings sont automatiques, mais « There will always be refactorings that cannot be automated, so the testing step will never be eliminated ». Observation contre-intuitive : « the tests are run the same number of times per day as in environments without automatic testing tools but that more refactoring is done » (p. 329) — le gain ne se voit pas en tests évités, mais en refactorings supplémentaires.

### 3.3 Trois critères techniques (p. 329-331)

Le but premier d'un outil : « allow the programmer to refactor code without having to retest the program » ; le test, même automatisé, coûte du temps, et l'éliminer « can accelerate the refactoring process by a significant factor ».

**1. Base de programme.** Pouvoir chercher toute entité à l'échelle du programme : tous les appels potentiels à une méthode, toutes les méthodes qui lisent ou écrivent une variable d'instance. En environnement intégré (Smalltalk), l'information est maintenue en permanence, grâce à la compilation dynamique en bytecodes : « This is not a database as traditionally understood, but it is a searchable repository ». En environnement statique (Java, fichiers texte), la mise à jour exige un traitement des fichiers, « similar to compilation ».

**Limite de l'approche naïve.** `grep` « breaks down quickly because it cannot differentiate between a variable named foo and a function named foo ». Il faut de l'analyse sémantique pour déterminer « the "part of speech" of every token », au niveau de la classe et au niveau de la méthode (p. 330).

**2. Arbres de syntaxe.** Beaucoup de refactorings manipulent des éléments sous la méthode (renommage de variable d'instance) ou sont entièrement inférieurs à la méthode (extraire une portion). « Any update to a method has to be able to manipulate the structure of the method. To do this requires parse trees. »

**3. Exactitude.** « The refactorings implemented by a tool must reasonably preserve the behavior of programs. Total preservation of behavior is impossible to achieve » (p. 331). Deux cas de rupture :

- **performance** : un refactoring qui rend le programme quelques millisecondes plus lent ou plus rapide est généralement sans effet, « but if the program requirements include hard real-time constraints, this could cause a program to be incorrect » ;
- **réflexion** : si le programme construit une chaîne et invoque via l'API Reflection de Java la méthode que la chaîne nomme, renommer provoque une exception absente auparavant.

Position : « refactorings can be made reasonably accurate for most programs », à condition d'**identifier les cas qui cassent**, pour que l'utilisateur évite le refactoring ou corrige à la main.

### 3.4 Critères pratiques (p. 331-332)

Principe : « Tools are created to support a human in a particular task. If a tool does not fit the way a person works, the person will not use it. »

**Vitesse.** « If a refactoring takes too long, a programmer will never use the automatic refactoring but will just perform it by hand and live with the consequences. » Dans le Refactoring Browser, certains refactorings n'ont pas été implémentés « simply because we could not implement them safely in a reasonable amount of time ».

**Critique de la posture académique, à retenir** : « Computer scientists tend to focus on all of the boundary cases that a particular approach will not handle. The fact is that most programs are not boundary cases and that simpler, faster approaches work amazingly well » (p. 331).

**Stratégie de repli** : **demander l'information au programmeur** quand l'analyse serait trop lente. Cela « puts the responsibility for accuracy back into the hands of the programmer », n'est pas prouvablement sûr, mais « Ironically, this makes programmers more likely to use the tool because they are not required to rely on a program's heuristic to find information ».

**Annulation.** L'inverse d'un refactoring est lui-même un refactoring préservant le comportement, donc l'annulation est théoriquement gratuite — mais pas en pratique. Les premières versions n'avaient pas d'undo : « This made refactoring a little more tentative because undoing some refactorings, although behavior preserving, was difficult. Quite often we would have to find an old version of the program and start again. This was annoying » (p. 331). Avec undo : « yet another fetter was thrown off », « we can explore with impunity, knowing that we can roll back to any prior version ».

**Intégration à l'outillage — échec documenté.** Une première version du Refactoring Browser était un outil séparé des outils Smalltalk standard : « What we found was that no one used it. We did not even use it ourselves. Once we integrated the refactorings directly into the Smalltalk Browser, we used them extensively. Simply having them at our fingertips made all the difference » (p. 332). La leçon pratique est plus importante que les critères techniques.

**Wrap Up.** Méthode d'évolution de l'outil : tout refactoring général fait à la main est implémenté ; ce qui est trop lent est accéléré ; ce qui n'est pas assez exact est amélioré — « One of the reasons for its success is that we are programmers and we have tried constantly to make it fit the way we work ».

Thèse finale : « We believe that automatic refactoring tools are the best way to manage the complexity that arises as a software project evolves. Without tools to deal with this complexity, software becomes bloated, buggy, and brittle » (p. 332).

---

## 4. Putting It All Together (Kent Beck, p. 333-335)

### 4.1 Le catalogue n'est que le seuil

« Now you have all the pieces of the puzzle. … Now you may think you know how to refactor. Not yet » (p. 333). Les techniques sont « only the beginning », « the gate you must pass through » : sans elles on ne peut pas manipuler la conception d'un programme en marche ; avec elles « you still can't, but at least you can start ».

Pourquoi seulement un début : « you don't yet know when to use them and when not to, when to start and when to stop, when to go and when to wait. It is the rhythm that makes for refactoring, not the individual notes. »

Signe qu'on a compris : « You'll know when you start to calm down. When you feel absolute confidence that no matter how screwed up someone left it, you can make the code better, enough better to keep making progress. »

### 4.2 Savoir s'arrêter

« Mostly, though, you'll know you're getting it when you can stop with confidence. Stopping is the strongest move in the refactorer's repertoire » (p. 333).

Scénario type : objectif clair — éliminer une nuée de sous-classes —, petits pas sûrs, tests verts, il ne reste que deux méthodes à unifier… puis « You run out of gas ». Causes possibles : fatigue, erreur d'analyse initiale, tests insuffisants. « Whatever the cause, your confidence is gone. You can't make the next step with certainty. You don't think you will screw anything up, but you're not sure. »

Conduite : « That's when you stop. If the code is already better, integrate and release what you've done. If it isn't better, walk away. Flush it. Glad to have learned a lesson, pity it didn't work out. »

Reprise différée : « Tomorrow or the next day or the next month or maybe even next year (my personal record is nine years waiting for the second half of a refactoring), the insight comes. »

Métaphore du sentier : progresser sur un chemin étroit au-dessus d'un vide de mille pieds tant que la lumière tient ; « As soon as the sun sets, though, you'd better stop. You bed down for the night, sure the sun will rise again in the morning. »

### 4.3 Une compétence qui s'apprend (p. 334)

Le propos peut sembler « mystical and vague » : c'est « a new kind of relationship with your program », où la conception devient « as fluid and plastic and moldable to you as the individual characters in a source code file ». Mais : « Refactoring is a learnable skill », faite de composants décrits dans le livre.

**1. Se donner un objectif.** « Somewhere your code smells bad. Resolve to get rid of the problem. Then march toward that goal. » On ne refactorise pas pour « truth and beauty » : « You are trying to make your world easier to understand, to regain control of a program that is flapping loose. »

**2. S'arrêter en cas de doute.** « As you move toward your goal, a time may come when you can't exactly prove to yourself and others that what you are doing will preserve the semantics of your program. Stop. »

**3. Revenir en arrière.** « The discipline of refactoring is hard to learn and easy to lose sight of, even if only for a moment. I still lose sight more often than I care to admit. » Récit : deux, trois, quatre refactorings sans relancer les tests, « Of course I can get away with it. I'm confident. I've practiced. Boom! A test fails, and I can't see which of my changes caused the problem. »

Tentation à refuser : déboguer pour sortir du pétrin. « Stop. You are out of control, and you have no idea what it will take to get back in control by going forward. Go back to your last known good configuration. Replay your changes one by one. Run the tests after each one » (p. 334).

Arithmétique de la décision : une heure de refactoring se rejoue en une dizaine de minutes ; avancer à l'aveugle peut coûter « five seconds or two hours » de débogage. Aveu : « It is easy for me to tell you what to do now. It is brutally hard to actually do it. I think my personal record for failing to follow my own advice is four hours and three separate tries. » « It is no fun. That's why you need help. »

**4. En binôme (« Duets »).** « For goodness'sake, refactor with someone. » Les bénéfices du binôme « work in spades for refactoring » : le partenaire fait avancer pas à pas, voit les conséquences lointaines, sait ce qu'on ignore. Test de lucidité : « When your partner doesn't understand what you are doing, it is a sure sign that you don't either » (p. 334). Et surtout : « in refactoring there is an absolute premium on quiet confidence. Your partner is there to gently encourage you when you might otherwise stop » (p. 335).

La parole comme outil : parler de ce qu'on croit qui va arriver (alignement), de ce qu'on croit qui arrive (détection précoce), de ce qui vient d'arriver (apprentissage). « All that talking cements in your mind exactly where the individual refactorings fit into the rhythm of refactoring. »

### 4.4 Ne pas tout nettoyer (p. 335)

« You may even want to jump in and clean up every problem in sight. Don't. No manager wants to hear the team say it has to stop for three months to clean up the mess it has created. And, well, they shouldn't. A big refactoring is a recipe for disaster. »

À la place : « discipline yourself to nibble away at the problem ». Quand on va ajouter une fonctionnalité dans une zone, la nettoyer d'abord quelques minutes ; ajouter des tests si nécessaire. « Refactoring first is less dangerous than adding new code. Touching the code will remind you how it works. You'll get done faster. »

**Contradiction assumée avec le chapitre 12** : les grands refactorings existent, mais ne se décrètent pas comme un chantier. La conciliation implicite est le grignotage guidé par un besoin fonctionnel — elle n'est jamais formulée comme une règle unique.

### 4.5 Les deux chapeaux, une dernière fois

« Never forget the two hats. » Pendant le refactoring, on découvre forcément des bugs ; « You'll be absolutely certain of it. Resist temptation. When you are refactoring, your goal is to leave the code computing exactly the same answers it was when you found it. Nothing more, nothing less » (p. 335).

Dispositif concret : une liste — « I always have an index card beside my computer » — des choses à faire plus tard : tests à ajouter ou modifier, refactorings sans rapport, documents, schémas. « That way you won't lose those thoughts, but you won't let them mess up what you are doing now. »

Le chapitre s'arrête là : pas de synthèse finale, pas de checklist récapitulative.

---

## 5. Bibliographie commentée (p. 336-337)

| Référence | Intérêt pour un agent |
|---|---|
| **[Opdyke]** thèse, « Refactoring Object-Oriented Frameworks » (1992) | « The first decent-length writing on refactoring » ; angle académique et outillé, pour la théorie. |
| **[Beck, hanoi]** « Make it Run, Make it Right: Design Through Refactoring » (1997) | « The first published writing that really gets the sense of how the process of refactoring works » ; source du chapitre 1. |
| **[Beck]** *Smalltalk Best Practice Patterns* (1997) | Self-encapsulation, method object, constant method, collecting temporary. |
| **[Fowler, AP]** *Analysis Patterns* (1997) | Patron *range*, cité pour `Introduce Parameter Object`. |
| **[Gang of Four]** *Design Patterns* (1995) | « Probably the single most valuable book on object-oriented design » ; STATE, STRATEGY, VISITOR, COMPOSITE, TEMPLATE METHOD. |
| **[Meyer]** *Object Oriented Software Construction* (1997) | Design by contract ; source de la règle « une query ne modifie pas l'état ». |
| **[Lea]** *Concurrent Programming in Java* (1997) | Avertissement sur les listes de paramètres en concurrence (p. 220). |
| **[JUnit]** Beck et Gamma | « Essential tool for working in Java. » |
| **[McConnell]** *Code Complete* (1993) | Style et construction. |
| **[Woolf]** « Null Object » (PLoP 3, 1998) | Source du pattern `Introduce Null Object`. |
| **[Bäumer and Riehle]** « Product Trader » (1998) | Créer des objets sans connaître la classe ; alternative au `switch` de fabrique. |
| **[Refactoring Browser]** Brant et Roberts | « The future of software development tools. » |
| **[Jackson, 1993]** *Michael Jackson's Beer Guide* | Plaisanterie privée assumée. |

---

## 6. Erreurs, impasses et désaccords

### Compression et angles morts

- Les quatre grands refactorings ne sont **pas démontrés de bout en bout**. `Tease Apart Inheritance` demande au lecteur d'« imagine » le déplacement des méthodes (p. 299) ; `Separate Domain from Presentation` s'arrête sur un modèle « a long way from being well factored » (p. 306) ; `Extract Hierarchy` s'interrompt au milieu de la deuxième variation (p. 310). **Aucun ne donne de mesure de coût.**
- `Convert Procedural Design to Objects` ne fournit aucun critère pour décider *quoi* mettre dans quel objet : le refactoring déplace, il ne conçoit pas.
- `Extract Hierarchy` n'est valide que si « your conditional logic remains static during the life of the object » (p. 307) — restriction forte, souvent ignorée.
- Deux critères de choix concurrents dans `Tease Apart Inheritance` : importance conceptuelle vs volume de code (p. 298), sans arbitrage.

### Le désaccord central sur la sûreté

C'est la tension la plus exploitable du livre.

| | Opdyke (ch. 13) | Roberts & Brant (ch. 14) |
|---|---|---|
| Position | approche « somewhat more structured and rigorous » que celle de Fowler (p. 320) | vitesse et usage réel priment |
| Confiance dans les tests | limitée : « Testing all possible execution paths in a program is a computationally undecidable problem » (p. 321) | suffisante pour la majorité des cas |
| Confiance dans l'analyse | préconditions formelles, sûreté par construction (p. 322) | « most programs are not boundary cases and that simpler, faster approaches work amazingly well » (p. 331) |
| Repli | refuser le refactoring si un doute subsiste | demander l'information au programmeur (p. 331) |

Aucun des deux ne tranche. **Pour un agent, la règle praticable est celle du chapitre 15** : avancer tant qu'on peut prouver la préservation du comportement, s'arrêter sinon. C'est plus proche d'Opdyke que de Roberts & Brant, mais sans outil ni preuve formelle.

### Autres limites explicites

- « Total preservation of behavior is impossible to achieve » (p. 331) ; les outils prennent parfois la voie sûre et refusent un refactoring valide (p. 322) ; ils ne détectent pas les bugs préexistants (p. 323).
- Le premier Refactoring Browser séparé de l'IDE n'a été utilisé par personne, « We did not even use it ourselves » (p. 332).
- Opdyke reconnaît que son exposé de 1993 n'a pas convaincu et que la faute était de son côté (p. 312) ; il reconnaît que la démonstration des bénéfices à court terme est « easy to make but difficult to substantiate » (p. 320).
- La contradiction de ton entre chapitres 12 et 15 : le chapitre 12 légitime des chantiers de plusieurs mois, le chapitre 15 affirme « A big refactoring is a recipe for disaster ».

### Coquilles et artefacts du fichier

| Page | Problème |
|---|---|
| p. 300 | Figures 12.5 et 12.6 inversées ; renvois incohérents |
| p. 313 | Numérotation cassée des quatre raisons de ne pas refactoriser |
| p. 320 | URL `st-www.cs.vivc.edu` (lire `uiuc.edu`, correcte p. 324 et 337) |
| p. 325 | « Luaren Wiener » pour Lauren Wiener |
| p. 326 | *Design Patterns* daté 1985, contre 1995 en bibliographie p. 336 |
| p. 327 | « Cross the Chasm » pour *Crossing the Chasm* |

**Règle de travail** : ces chapitres ne se recopient pas comme des procédures. Ils se lisent comme des **récits de conduite** — quoi faire quand le catalogue ne suffit plus, comment reconnaître qu'on a perdu le contrôle, et pourquoi un outil ne remplace ni le jugement ni les tests.
