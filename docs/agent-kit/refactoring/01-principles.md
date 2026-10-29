# Refactoring — principes, tests, limites

Source : chapitres 2, 4 et 5 (p. 46-88), plus les avertissements dispersés du reste du livre. Pagination du fichier source.

---

## 1. Deux définitions, un seul comportement

Fowler assume deux définitions, empruntées au groupe de Ralph Johnson, et trouve la situation « agaçante » mais inhérente au langage naturel (p. 46) :

- **Nom** : « Refactoring (noun): a change made to the internal structure of software to make it easier to understand and cheaper to modify without changing its observable behavior » (p. 46).
- **Verbe** : « Refactor (verb): to restructure software by applying a series of refactorings without changing its observable behavior » (p. 46).

Un refactoring est « usually a small change », mais peut en appeler d'autres : `Extract Class` implique typiquement `Move Method` et `Move Field` (p. 46). D'où « a couple of dozen individual refactorings » en quelques heures.

**Est-ce du nettoyage ?** Oui « in a way », mais le refactoring va plus loin : il fournit une **technique** de nettoyage « in a more efficient and controlled manner », parce qu'on sait quels refactorings appliquer, comment limiter les bugs, et qu'on teste à chaque occasion (p. 46).

### Les deux précisions qui verrouillent la définition (p. 47)

1. **Le but** est de rendre le logiciel plus facile à comprendre et à modifier. Beaucoup de changements ne modifient pas le comportement observable ; seuls ceux qui visent la compréhension sont des refactorings.
2. **Le comportement observable ne change pas** : « Any user, whether an end user or another programmer, cannot tell that things have changed. »

### Refactoring ≠ optimisation

L'optimisation change aussi la structure interne, mais « the purpose is different » : elle rend souvent le code plus difficile à comprendre, et on l'accepte pour obtenir la performance voulue (p. 47). Un refactoring qui dégrade la lisibilité pour gagner des cycles n'est pas un refactoring.

### Refactoring ≠ réécriture

La réécriture repart de zéro. Opdyke la présente comme un extrême, avec deux questions qu'elle laisse sans réponse : « Who will foot the bill? How can you be sure that the new system does everything the old system used to do? » (p. 313). Le refactoring est « a middle ground between the two extremes » — l'autre extrême étant le copier-modifier, qui propage les erreurs et corrompt le design (p. 313).

---

## 2. The Two Hats (p. 47)

Métaphore de Kent Beck. Le temps se partage entre deux activités **distinctes**, qu'on alterne parfois en quelques minutes, mais dont il faut toujours savoir laquelle on porte.

| Chapeau | Règle |
|---|---|
| **Ajout de fonctionnalité** | Ne pas modifier le code existant ; ajouter des capacités ; mesurer l'avancement par des tests ajoutés puis rendus verts. |
| **Refactoring** | Ne pas ajouter de fonctionnalité ; seulement restructurer. On n'ajoute pas de tests (« unless you find a case you missed earlier ») ; on ne change les tests que si une interface change. |

« You should always be aware of which hat you're wearing » (p. 47).

**Conséquence pour un agent** : un diff qui mélange un renommage, un déplacement et un nouveau comportement n'est pas relisible. Le livre est explicite au chapitre 15 : pendant un refactoring, « your goal is to leave the code computing exactly the same answers it was when you found it. Nothing more, nothing less » (p. 335).

---

## 3. Pourquoi refactorer (p. 47-49)

Fowler refuse le statut de remède : « It is no "silver bullet." Yet it is a valuable tool, a pair of silver pliers that helps you keep a good grip on your code » (p. 47).

**1. Améliorer le design.** Sans refactoring, le design pourrit : les changements à court terme ou faits sans comprendre la structure font perdre la structure, et « The harder it is to see the design in the code, the harder it is to preserve it, and the more rapidly it decays. » Le code mal conçu répète la même chose à plusieurs endroits ; éliminer la duplication est donc central. Nuance : réduire le volume de code **n'accélère pas** l'exécution ; cela accélère et sécurise la **modification**. « By eliminating the duplicates, you ensure that the code says everything once and only once, which is the essence of good design » (p. 48).

**2. Rendre le logiciel compréhensible.** Le programmeur est un lecteur du code, et « that user is actually the most important » : peu importent quelques cycles de compilation de plus, ce qui compte est qu'un changement d'une heure ne prenne pas une semaine. Passer de « saying exactly what you want » (parler à la machine) à « saying exactly what you mean » (parler au futur lecteur). Le refactoring sert aussi à **comprendre du code inconnu** : au lieu de prendre une note mentale, on modifie le code pour refléter sa compréhension, puis on la teste en réexécutant. Ralph Johnson : ces refactorings précoces sont comme « wiping the dirt off a window so you can see beyond » (p. 48).

**3. Trouver les bugs.** En refactorant, on approfondit la compréhension, on la réinjecte dans le code, et les hypothèses devenues explicites rendent les bugs difficiles à ignorer. Kent Beck : « I'm not a great programmer; I'm just a good programmer with great habits » (p. 49).

**4. Programmer plus vite.** Apparemment contre-intuitif. Réponse : « a good design is essential for rapid software development ». Sans bon design, on avance un moment puis on ralentit (recherche de bugs, compréhension, contournements, rustines). Le refactoring empêche le design de se dégrader et peut l'améliorer (p. 49).

### L'argument de Beck : deux valeurs d'un programme (p. 51)

« Programs have two kinds of value: what they can do for you today and what they can do for you tomorrow. » On sait ce qu'il faut faire aujourd'hui, pas demain : « I know enough to do today's work. I don't know enough to do tomorrow's. But if I only work for today, I won't be able to work tomorrow at all. »

Quatre choses rendent un programme difficile à modifier (p. 51) :

- il est illisible ;
- sa logique est dupliquée ;
- il exige de modifier du code en cours d'exécution pour ajouter un comportement ;
- sa logique conditionnelle est complexe.

Donc on veut : lisible, logique en un seul endroit, changements sans danger pour l'existant, conditionnelles simples. Définition de Beck : « Refactoring is the process of taking a running program and adding to its value, not by changing its behavior but by giving it more of these qualities that enable us to continue developing at speed » (p. 51).

---

## 4. Quand refactorer (p. 49-51)

### Pas de créneau dédié

À la question « faut-il réserver deux semaines tous les deux mois ? » : « In almost all cases, I'm opposed to setting aside time for refactoring. [...] Refactoring is something you do all the time in little bursts. You don't decide to refactor, you refactor because you want to do something else, and refactoring helps you do that other thing » (p. 49).

### The Rule of Three (Don Roberts, p. 49)

La première fois, on fait. La deuxième fois, on grimace devant la duplication mais on duplique quand même. La troisième fois, on refactore. « Three strikes and you refactor. »

### Les quatre déclencheurs légitimes

**En ajoutant une fonctionnalité** (p. 49-50) — le plus fréquent. Deux signaux : (a) il faut comprendre du code à modifier : « Whenever I have to think to understand what the code is doing, I ask myself if I can refactor the code to make that understanding more immediately apparent » ; (b) le design gêne l'ajout : « If only I'd designed the code this way, adding this feature would be easy. » On ne se lamente pas sur le passé, on corrige — « mostly I do it because I've found it's the fastest way ».

**En corrigeant un bug** (p. 50). Le refactoring rend le code compréhensible, et le processus actif aide à localiser le bug. « If you do get a bug report, it's a sign you need refactoring, because the code was not clear enough for you to see there was a bug. »

**Pendant une revue de code** (p. 50). Les revues diffusent la connaissance et multiplient les idées. Le refactoring transforme une suggestion en implémentation immédiate : on voit le code « with the suggestions in place » au lieu de l'imaginer, ce qui permet un **second niveau** d'idées. Condition : de petits groupes — « one reviewer and the original author work on the code together ». Pour les revues de **design**, préférer un groupe plus large, des diagrammes UML et des scénarios avec cartes CRC : « So I do design reviews with groups and code reviews with individual reviewers » (p. 50). Aboutissement : le pair programming XP, revue continue intégrée au développement, refactoring inclus (p. 51).

**En lisant du code** (p. 22). « I often refactor just when I'm reading some code. That way as I gain understanding about the program, I embed that understanding into the code for later so I don't forget what I learned. »

### Ce qu'il faut dire à son manager (p. 52)

- Manager techniquement averti : parler **qualité**, s'appuyer sur les études montrant que les revues techniques réduisent les bugs et accélèrent le développement, présenter le refactoring comme le moyen d'**appliquer les commentaires de revue dans le code**.
- Manager piloté par le planning : conseil assumé comme controversé — « **Don't tell!** » L'argument : des professionnels doivent livrer vite ; si le design ne convient pas, refactorer d'abord est plus rapide ; si un bug doit être corrigé, comprendre est nécessaire. « A schedule-driven manager wants me to do things the fastest way I can; how I do it is my business » (p. 52).

**Lecture d'agent** : ce « Don't tell! » est un conseil de circonstance, pas une norme de transparence. Ne pas le transformer en règle de communication.

---

## 5. Indirection et refactoring (encadré Beck, p. 52-54)

Épigraphe de Dennis DeBruler : « Computer Science is the discipline that believes all problems can be solved with one more layer of indirection. »

La plupart des refactorings **ajoutent** de l'indirection (gros objets → petits objets, grosses méthodes → petites méthodes). L'indirection est « a two-edged sword » : chaque découpage crée une chose de plus à gérer, et une chaîne de délégations peut rendre la lecture plus difficile. Il faut donc la **minimiser**, mais elle se rentabilise dans quatre cas (p. 53) :

1. **Partage de logique** : une sous-méthode appelée à deux endroits, une méthode de superclasse partagée.
2. **Séparation de l'intention et de l'implémentation** : le nom dit l'intention, l'intérieur dit comment ; si l'intérieur est exprimé en intentions plus petites, le code communique sa structure.
3. **Isolation du changement** : une sous-classe pour le cas qui change, l'autre cas intact.
4. **Encodage de la logique conditionnelle** : les messages polymorphes remplacent les conditionnels, souvent en réduisant la duplication, en ajoutant clarté et flexibilité.

« The refactoring game : Maintaining the current behavior of the system, how can you make your system more valuable, either by increasing its quality or by reducing its cost? » (p. 53).

**Deux usages** :

- **Ajouter une indirection manquante** sans changer le comportement. Contraste avec le design spéculatif descendant : tout prévoir avant d'écrire, puis « hang » le code sur le squelette — défaut : « too easy to guess wrong ». Avec le refactoring, « you are never in danger of being completely wrong ».
- **Retirer une indirection parasite** (plus rare) : méthodes intermédiaires devenues inutiles, composant cru partagé ou polymorphe mais utilisé à un seul endroit. « When you find parasitic indirection, take it out » (p. 53-54).

---

## 6. Les problèmes du refactoring (p. 54-56)

Avertissement introductif : une technique qui accroît fortement la productivité cache ses limites. « We know the benefits of refactoring. [...] But we haven't had broad enough experience to see where the limitations apply. » La section est « shorter than I would like and [...] more tentative » (p. 54).

### Bases de données

Couplage fort au schéma, et surtout **migration des données**, « which can be a long and fraught task ». Pour les bases non objet : couche logicielle séparée entre modèle objet et modèle de données, isolant les changements ; elle ajoute de la complexité mais donne de la flexibilité, indispensable avec plusieurs bases ou un schéma complexe hors de son contrôle. On peut la créer **progressivement**, quand des parties du modèle objet deviennent volatiles. Bases objet : migration automatique = effort réduit mais **coût temporel** ; sinon migration manuelle lourde.

Conséquence : on peut déplacer librement le **comportement**, mais il faut être plus prudent sur le déplacement des **champs**. Utiliser des accesseurs pour simuler le déplacement, puis déplacer et migrer en une seule fois quand la cible est sûre (seuls les accesseurs changent) (p. 54).

### Interfaces publiées

Les objets permettent de changer l'implémentation sans changer l'interface ; or beaucoup de refactorings changent l'interface (`Rename Method` en est l'exemple minimal). Pas de problème si l'on atteint **tous** les appelants. Problème seulement quand l'interface est utilisée par du code introuvable ou non modifiable : elle devient une **published interface** — « a step beyond a public interface » (p. 55).

Règle : conserver l'ancienne et la nouvelle interface, au moins jusqu'à réaction des utilisateurs ; l'ancienne **appelle** la nouvelle ; ne jamais recopier le corps (« that leads you down the path to damnation by way of duplicated code ») ; marquer `@deprecated`. Coût : méthodes supplémentaires à maintenir, interface alourdie. Alternative : **ne pas publier prématurément**.

« Tip — Don't publish interfaces prematurely. Modify your code ownership policies to smooth refactoring » (p. 55). Cas observé : une équipe de trois où chacun publiait des interfaces aux deux autres, avec des contorsions évitables ; les organisations à propriété du code trop stricte tendent à cela ; le pair programming aide.

**Cas Java** (p. 56) : ajouter une exception au `throws` n'est pas un changement de signature, donc la délégation ne couvre pas ; le compilateur refuse. Options : nouveau nom de méthode + ancienne qui appelle + conversion de l'exception vérifiée en non vérifiée ; ou lever une exception non vérifiée en prévenant les appelants qu'elle deviendra vérifiée plus tard. Préférence de l'auteur : définir une **exception superclasse par paquet** (ex. `SQLException` pour `java.sql`) et ne déclarer que celle-ci dans les méthodes publiques.

### Designs difficiles à refactorer

Données « very incomplete » (p. 56). Un projet a rendu possible mais difficile le passage d'un système sans exigences de sécurité à un système sécurisé. Méthode pragmatique : **imaginer le refactoring** entre alternatives ; si c'est facile, choisir le design le plus simple même s'il ne couvre pas tous les besoins prévisibles ; sinon, investir davantage dans le design. « I do find such situations are in the minority. »

---

## 7. Quand ne pas refactorer (p. 56-57)

- **Quand il faut réécrire.** Si le code est un tel désordre que repartir de zéro est plus simple. « I admit that I don't really have good guidelines for it. » Signe clair : le code **ne fonctionne pas** — souvent découvert en testant, quand il est trop buggé pour être stabilisé. « Remember, code has to work mostly correctly before you refactor » (p. 56).
- **Compromis** : refactorer un gros logiciel en composants fortement encapsulés, puis décider composant par composant. « a promising approach, but I don't have enough data to write good rules. »
- **Près d'une échéance.** Le gain de productivité arriverait après l'échéance. Métaphore de Ward Cunningham : le refactoring inachevé est une **dette** ; un peu de dette est parfois nécessaire, mais elle porte des **intérêts** (coût de maintenance et d'extension), et trop d'intérêts submergent. Il faut gérer la dette en la remboursant par du refactoring (p. 56).
- **Mais** : hors échéance imminente, ne pas repousser le refactoring « because you haven't got time ». « Not having enough time usually is a sign that you need to do some refactoring » (p. 57).

### Le seuil du chapitre 15

« You may even want to jump in and clean up every problem in sight. Don't. No manager wants to hear the team say it has to stop for three months to clean up the mess it has created. And, well, they shouldn't. A big refactoring is a recipe for disaster » (p. 335).

À la place : « discipline yourself to nibble away at the problem ». Nettoyer quelques minutes la zone où l'on va ajouter une fonctionnalité ; ajouter des tests si nécessaire. « Refactoring first is less dangerous than adding new code. Touching the code will remind you how it works. You'll get done faster » (p. 335).

---

## 8. Refactoring et design (p. 57-58)

Le refactoring est « a complement to design », pas un substitut. Beaucoup considèrent le design *upfront* comme l'essentiel et la programmation comme de la mécanique (analogie du plan d'ingénieur et du chantier), mais le logiciel est « much more malleable, and it is all about thinking ». Alistair Cockburn : « With design I can think very fast, but my thinking is full of little holes » (p. 57).

Le refactoring **seul** (coder la première idée, la faire marcher, puis la mettre en forme) peut produire un bon design ; c'est l'image souvent prêtée à XP, mais « Although doing only refactoring does work, it is not the most efficient way to work » (p. 57). Même les extrêmes font un premier design (cartes CRC) avant de coder et refactorer.

Ce qui change : le design initial doit être **raisonnable**, pas **le** bon. On sait que la meilleure solution émergera avec la compréhension du problème, et que le changement ne coûte plus cher. Conséquence : **simplicité** accrue. Avant, on cherchait des solutions flexibles pour absorber les changements prévus ; la flexibilité coûte, et « it's impossible to predict which pieces » en auront besoin, donc on en met beaucoup plus que nécessaire. Avec le refactoring : « How difficult is it going to be to refactor a simple solution into the flexible solution? » Si la réponse est « pretty easy » — le cas habituel —, on implémente le simple. « You build the simplest thing that can possibly work » (p. 58).

**Lecture d'agent** : ce passage autorise à ne pas anticiper toutes les variations, **pas** à ignorer les invariants du domaine. Le livre parle de flexibilité de design, pas de correction fonctionnelle.

---

## 9. Refactoring et performance (p. 59-60)

Position explicite : pas d'école qui ignore la performance au nom de la pureté du design ou de machines plus rapides ; des logiciels ont été rejetés pour lenteur et « faster machines merely move the goalposts ». Le refactoring ralentit, mais rend le logiciel **réglable**. « The secret to fast software, in all but hard real-time contexts, is to write tunable software first and then to tune it for sufficient speed » (p. 59).

Trois approches :

1. **Time budgeting** (temps réel dur) : budget temps/empreinte par composant, échanges autorisés ; indispensable pour un stimulateur cardiaque (« late data is always bad data ») ; surdimensionné ailleurs.
2. **Constant attention** : chaque programmeur optimise en permanence. Courant et intuitif mais « it does not work very well » : les changements qui accélèrent compliquent le travail, ralentissent le développement, et le gain est souvent nul car les améliorations sont dispersées et faites avec une perspective étroite.
3. **Profilage tardif** : la plupart des programmes passent l'essentiel de leur temps dans une petite fraction du code ; optimiser uniformément gaspille environ « 90 percent of the optimizations ». On construit donc bien factorisé, puis on ouvre une phase d'optimisation : profiler, cibler les points chauds, optimiser par **petits pas**, avec compilation, tests et nouveau profilage après chaque pas ; si pas d'amélioration, revenir en arrière. Répéter.

Un code bien factorisé aide doublement : il libère du temps que le profilage concentre au bon endroit ; et il donne une **granularité plus fine** d'analyse (le profiler pointe des unités plus petites, plus faciles à régler). « It slows the software in the short term while I'm refactoring, but it makes the software easier to tune during optimization. I end up well ahead » (p. 60).

### Les deux anecdotes de mesure

**Ron Jeffries — « It Takes Awhile to Create Nothing » (p. 58-59).** Le système de paie Chrysler ralentit. Beck, Fowler et Jeffries échafaudent de bonnes idées ; le profiler montre qu'elles sont toutes hors sujet : la moitié du temps passe à créer des `date` avec les mêmes deux valeurs, via une conversion de chaîne faite « for convenience of typing ». La plupart servaient à créer des `date range`, et la plupart de ces plages étaient vides. Le comportement avait été extrait dans une **factory method** pour la clarté : d'où la possibilité de retourner une constante de plage vide au lieu de créer à chaque fois. « That change doubled the speed of the system », en cinq minutes. Morale : « Even if you know exactly what is going on in your system, measure performance, don't speculate. You'll learn something, and nine times out of ten, it won't be that you were right! » (p. 59).

**Rich Garzaniti — Optimizing a Payroll System (p. 61-62).** Migration vers GemStone. Le profiler `ProfMonitor` révèle la création de chaînes de 12 000 octets, trop grosses pour le ramasse-miettes, donc **paginées sur disque** à chaque création, construites trois à la fois par enregistrement de sortie. Correction par cache, puis par écriture directe dans un flux. Résultats : prévision de plus de 1 000 heures, 40 heures au démarrage, ~18 après un mois, 12 au lancement, 9 après un an. Enfin : « The system wasn't designed with threads in mind, but because it was so well factored, it took us only three days to run in multiple threads » (p. 61-62).

---

## 10. Origine historique (p. 60-62)

Impossible de dater la naissance du terme ; les bons programmeurs ont toujours nettoyé leur code. Ce livre promeut le refactoring comme **élément clé du processus**.

- **Ward Cunningham et Kent Beck**, Smalltalk depuis les années 1980. Smalltalk est « particularly hospitable to refactoring » : environnement dynamique, cycle court, interfaces bien définies limitant l'impact du changement. Ils en ont fait un élément de leur processus (aujourd'hui XP).
- **Ralph Johnson** (Univ. Illinois, Gang of Four) : frameworks, rôle du refactoring dans un framework efficace et flexible.
- **Bill Opdyke**, doctorant de Johnson, vient des commutateurs téléphoniques (complexité accumulée, changements difficiles). Recherche du point de vue **constructeur d'outils** : refactorings utiles au C++, sémantique préservée, preuve, outillage. « Bill's doctoral thesis [Opdyke] is the most substantial work on refactoring to date » (p. 61).
- **John Brant et Don Roberts** : le **Refactoring Browser** pour Smalltalk (chapitre 14).
- **Fowler** : un projet avec Kent lui montre l'écart de productivité et de qualité ; frustration devant l'absence de livre destiné au programmeur en activité — « So, with their help, I did » (p. 61).

Anecdote OOPSLA 1992 : Opdyke expose ses travaux, Fowler pense « Interesting, but not really that important. Boy was I wrong! » (p. 61).

---

## 11. Construire le filet de tests (ch. 4, p. 73-84)

### La précondition

« If you want to refactor, the essential precondition is having solid tests » (p. 73). Même avec un outil d'automatisation, les tests restent nécessaires : « It will be a long time before all possible refactorings can be automated ».

### Le code auto-testé

Constat : écrire du code est une petite fraction du temps ; l'essentiel passe en **débogage**. Déclencheur : OOPSLA '92, « Classes should contain their own tests ». Interprétation : chaque classe a sa méthode `test`, ajoutée à chaque incrément. Problème : les tests produisent une sortie console à vérifier — « boring ». Solution : mettre la sortie attendue dans le code et comparer ; la méthode n'affiche plus que « OK ». La classe est **self-testing**.

> « Make sure all tests are fully automatic and that they check their own results » (p. 73).

Les tests deviennent aussi simples à lancer qu'une compilation. Lancés à chaque compilation, ils font grimper la productivité : un bug introduit est attrapé tout de suite, donc localisé dans le travail des dernières minutes. « Bugs that once had taken an hour or more to find now took a couple of minutes at most » (p. 74). Puis les tests sont écrits immédiatement après chaque bout de fonctionnalité, et non en fin d'incrément : « These days I hardly ever spend more than a few minutes debugging. »

> « A suite of tests is a powerful bug detector that decapitates the time it takes to find bugs » (p. 74).

**Le meilleur moment pour écrire un test est avant de programmer** : cela force à se demander ce qu'il faut faire, concentre sur l'**interface** plutôt que l'implémentation, et donne un critère de fin clair — « when the test works » (p. 74).

Cadrage : le livre porte sur le refactoring, pas sur le test ; le chapitre ne donne qu'un départ pour Java. « Refactoring requires tests. If you want to refactor, you have to write tests » (p. 74).

### JUnit, minimalement (p. 74-79)

- **Classe de test** : `FileReaderTester extends TestCase`, constructeur prenant le nom de la méthode. Le framework utilise le **COMPOSITE** : des suites contiennent des cas bruts ou d'autres suites.
- **Fixture** : objets échantillons. `setUp()` crée, `tearDown()` défait ; méthodes nulles dans `TestCase`. Chaque cas exécute `setUp`, le corps, puis `tearDown` : « It is important to run setUp and tearDown each time so that the tests are isolated from each other » (p. 82).
- **Suite** : `suite()` construit un `TestSuite` et y ajoute des cas ; le nom de méthode est lié par **réflexion** — « I just treat it as magic » (p. 76).
- **Sortie** : un point par test, la durée, « OK » et le nombre de tests. « This simple feedback is essential to self-testing code. Without it you'll never run the tests often enough » (p. 77).
- **Échec** : `.F` / `!!!FAILURES!!!` / `Run: 1 Failures: 1 Errors: 0`. `assertEquals` fournit `expected:"m" but was:"d"`.
- **Provoquer l'échec volontairement** : Fowler commence souvent par faire échouer le test, soit en modifiant le code testé, soit avec une valeur attendue fausse, pour prouver que le test s'exécute et teste bien ce qu'il croit. « This may be paranoia, but you can really confuse yourself when tests are testing something other than what you think they are testing » (p. 78).
- **Failures vs errors** : un échec d'assertion n'est pas une exception. « they tend to turn up differently and the debugging process is different » (p. 78).

### Tests unitaires vs fonctionnels (p. 79-80)

| | Unitaires | Fonctionnels |
|---|---|---|
| Pour qui | la productivité du programmeur ; « Making the quality assurance department happy is just a side effect » | le client ; vérifient le logiciel entier |
| Portée | une classe, un paquet ; suppose le reste correct | bout en bout, boîte noire autant que possible |
| Équipe | le développeur | une autre équipe, qui prend plaisir à trouver des bugs |
| Outils | JUnit | outils GUI, outils maison |

**Boucle de correction** : changer le code de production **et** ajouter un test unitaire qui expose le bug. « When you get a bug report, start by writing a unit test that exposes the bug » (p. 80).

### Ajouter des tests (p. 80-84)

- **Risk driven**, pas « test every public method » : on cherche les bugs d'aujourd'hui ou de demain. Pas de test des accesseurs triviaux.
- **Paradoxe** : trop vouloir tester conduit à ne pas tester assez. « You get many benefits from testing even if you do only a little testing. » Cibler les zones les plus inquiétantes.
  > « It is better to write and run incomplete tests than not to run complete tests » (p. 80).
- **Conditions limites** : premier caractère, dernier, fin de fichier, lecture après la fin.
  > « Think of the boundary conditions under which things might go wrong and concentrate your tests there » (p. 82).
- **État d'esprit** : « I'm playing the part of an enemy to code. I'm actively thinking about how I can break it » (p. 83).
- **Erreurs attendues** : « Don't forget to test that exceptions are raised when things are expected to go wrong » (p. 83).
- **Quand s'arrêter** : on ne peut pas prouver l'absence de bugs ; les règles de couverture exhaustive existent, « but don't let them get to you » : rendements décroissants, risque de découragement.
  > « Don't let the fear that testing can't catch all bugs stop you from writing the tests that will catch most bugs » (p. 84).
- **Héritage** : trois classes abstraites avec trois sous-classes chacune donnent neuf alternatives mais **vingt-sept combinaisons**. Fowler ne teste pas toutes les combinaisons mais chaque alternative, selon le risque et l'indépendance.
- **Différence avec le code de production** : « it is okay to copy and edit test code ». On part d'un cas de base et on décline, puis on factorise ce qui est réellement commun.

> « Build a good bug detector and run it frequently. It is a wonderful tool for any development and is a precondition for refactoring » (p. 84).

### Fréquence

« Run your tests frequently. Localize tests whenever you compile—every test at least every day » (p. 77). En refactoring, on ne lance qu'un sous-ensemble pour la zone travaillée, parce qu'ils doivent être **rapides** ; sinon on est tenté de ne pas les lancer — « Don't give in to that temptation—retribution will follow ».

---

## 12. Lire une fiche du catalogue (ch. 5, p. 85-88)

Cinq parties :

1. **Name** — « The name is important to building a vocabulary of refactorings. »
2. **Summary** — situation + action, avec croquis avant/après en code ou UML.
3. **Motivation** — pourquoi, et **quand ne pas** le faire.
4. **Mechanics** — procédure concise, « somewhat terse, usually without explanations of why the steps are done that way ». Chaque étape « as small as possible » ; Fowler prend souvent des pas plus grands, mais « if I run into a bug, I back out the step and take the smaller steps » (p. 85). Les étapes servent aussi de **checklist**.
5. **Examples** — « of the laughably simple textbook kind », volontairement minimaux, « certainly not examples of good business object design » (p. 85).

**Avertissements de lecture** : le catalogue est « by no means comprehensive or watertight » (p. 85) ; les exemples laissent souvent le code imparfait, pour que chaque fiche soit autonome ; le `double` pour l'argent est là pour simplifier et « I strongly advise against using doubles for money in commercial software » (p. 85). Les exemples sont en Java 1.1, avec explicitation Java 2 quand le refactoring diffère.

### Trouver les références (p. 86-87)

« Enlist the computer to help you. »

- **Recherche textuelle** : la plupart des langages voient les programmes comme des fichiers texte. Le niveau d'accès indique l'étendue à couvrir.
- **Ne pas remplacer aveuglément** : inspecter chaque référence ; homonymes et signatures différentes sont les pièges.
- **Aide du compilateur** : retirer l'ancien élément et laisser le compilateur signaler les références pendantes. Trois limites : (a) il se trompe quand un élément est déclaré plusieurs fois dans une hiérarchie ; (b) il peut être trop lent ; (c) il ne voit pas la **réflexion** — « If you use reflection, all such bets are off » (p. 87).
- **Environnements à base de mémoire** : recherche de références par menus, souvent supérieure à la recherche textuelle.

### Maturité (p. 87-88)

La **technique de base** — petits pas, tests fréquents — est éprouvée depuis des années : « I'm confident that the basic idea of refactoring is very stable ». Les refactorings du livre sont ses notes personnelles ; « I have used them all ». Mais usage personnel ≠ réduction en étapes mécaniques : « be aware of what you are doing », adapter comme une recette.

Limites déclarées : refactorings décrits pour le **mono-processus** ; patterns non exhaustifs — « not even for all the Gang of Four patterns » ; catalogue « a starting point », pas un aboutissement : « You will doubtless find gaps in them » (p. 88).

---

## 13. Errata et artefacts relevés dans le fichier

À ne **jamais** recopier tels quels :

| Page | Problème |
|---|---|
| p. 20 | Type de retour `int` au lieu de `double` dans `amountFor` ; Java arrondit silencieusement, les tests échouent. Erreur **réelle** de l'auteur, corrigée ensuite. |
| p. 94 | `result = each.getAmount();` au lieu de `+=` dans la seconde version de `getOutstanding()`. |
| p. 99 | Étape tautologique : « Use Replace Temp with Query on the temp ». |
| p. 101 | Exemple d'`Introduce Explaining Variable` déchiqueté par l'OCR. |
| p. 118 | « pass the 0source object as a parameter » — caractère parasite. |
| p. 125 | Liste d'options d'exposition d'`Extract Class` tronquée (`[texte illisible]`). |
| p. 128 | Figure 7.1 « Simple delegation » absente. |
| p. 143 | `setCustomer(String arg) { _customer = new Customer(customer); }` utilise le champ au lieu du paramètre. Bug réel. |
| p. 150 | « biwise xor » pour *bitwise*. |
| p. 171 | Phrase altérée : « If the client [were to] modify the set after passing it in ». |
| p. 176 | `Replace Record with Data Class` n'a **pas** de section *Example*. |
| p. 180-181 | Liste présentée comme « code à supprimer » imprimée sans rature. |
| p. 195 | `isNotEligableForDisability()` dans le croquis vs `isNotEligible...` dans le code. |
| p. 205 | « polymorphsim » pour *polymorphism*. |
| p. 235 | Exemple `Preserve Whole Object` avec un bloc avant/après dupliqué : les temporaires supposés supprimés subsistent. |
| p. 262 | `Pull Up Method` s'arrête après les suppressions, sans état final. |
| p. 266 | « Pull Down Method » employé pour `Push Down Method`. |
| p. 281-286 | Artefacts d'extraction dans `Form Template Method` : `+ "\n";` orphelin, chaînes coupées. |
| p. 289 | `class MyStack extends Vector` reste affiché à l'étape où la déclaration doit être supprimée. |
| p. 290 | « flip side of Replace Delegation with Inheritance » : lire *Replace Inheritance with Delegation*. |
| p. 300 | Figures 12.5 et 12.6 inversées. |
| p. 313 | Numérotation cassée des quatre raisons de ne pas refactorer. |
| p. 320 | URL `st-www.cs.vivc.edu` (lire `uiuc.edu`). |
| p. 326-336 | *Design Patterns* daté 1985 dans les endnotes, 1995 en bibliographie. |

**Règle de travail** : une citation de code extraite de ce fichier doit être reconstruite depuis les mechanics et les tests, jamais copiée du listing OCR.
