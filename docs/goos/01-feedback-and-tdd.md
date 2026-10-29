# Retour d'information et TDD — chapitres 1-3

Digest de lecture de Steve Freeman & Nat Pryce, *Growing Object-Oriented Software, Guided by Tests* (GOOS), chapitres 1 à 3 et ouverture de la partie I.

**Pagination** : toutes les références `(p. n)` renvoient à la page **imprimée** du livre, obtenue par `page PDF − 25`. Le fichier source couvre les pages imprimées 1 à 30.

**État du texte** : l'extraction est lisible mais amputée. Les **figures sont absentes** (seules les légendes subsistent : Figures 1.1 à 1.3, 2.1 à 2.6) ; leur contenu graphique n'est donc pas vérifiable et n'est pas commenté ici. Les **listings de code sont dégradés** (parenthèses manquantes, ellipses `[…]`), et ils ne sont pas recopiés : seuls les noms qui portent le raisonnement sont cités. Les renvois à l'annexe A (jMock) et à l'annexe B (matchers Hamcrest) sortent du périmètre de ce fichier.

---

## Ouverture de la partie I (p. 1)

La thèse est posée d'emblée comme un paradoxe : le TDD est « a deceptively simple idea: Write the tests for your code before writing the code itself » (p. 1). Le mot important est *deceptively* : la simplicité apparente masque un déplacement de fonction.

> « Testing is no longer just about keeping defects from the users; instead, it's about helping the team to understand the features that the users need and to deliver those features reliably and predictably. » (p. 1)

Le test cesse d'être un filtre en sortie de chaîne pour devenir un instrument de compréhension en entrée de conception. Le livre revendique deux effets : un changement radical de la façon de développer, et une amélioration de la « reliability » et de la « flexibility in response to new requirements » (p. 1). Ces deux effets sont **affirmés**, pas mesurés dans ces pages (voir la section finale).

Le TDD est situé historiquement : pratique centrale de l'Extreme Programming, recommandée par Crystal Clear, fréquente en Scrum (p. 1). Les auteurs l'ont aussi utilisé hors agile, y compris en recherche, « where the motivation is to explore ideas rather than deliver features » (p. 1) : le TDD n'est pas lié à un cadre de gestion de projet, mais à une situation épistémique — celle où l'on ne sait pas encore ce qu'on fait.

---

## Chapitre 1 — À quoi sert le TDD ?

Le chapitre s'ouvre sur Sophocle : « One must learn by doing the thing; for though you think you know it, you have no certainty, until you try. » (p. 3). L'épigraphe annonce le fil : le logiciel est un dispositif d'apprentissage, et le test est le moyen de cet apprentissage.

### Le développement logiciel comme processus d'apprentissage

> « Almost all software projects are attempting something that nobody has done before (or at least that nobody in the organization has done before). » (p. 3)

L'incertitude n'est pas un défaut de préparation : elle est structurelle. Elle porte sur les personnes, le domaine, la technologie, ou le plus souvent une combinaison. Les auteurs en tirent une conséquence contre-intuitive : « Interesting projects—those likely to provide the most benefit—usually have a lot of surprises » (p. 3). La surprise est corrélée à la valeur, pas à l'incompétence.

Trois sources d'ignorance sont nommées :

1. **Les technologies** — les développeurs doivent apprendre le fonctionnement des composants pendant le projet (p. 3).
2. **La complexité combinatoire** — un système agrégeant de nombreux composants « will be too complex for any individual to understand all of its possibilities » (p. 3).
3. **Le domaine côté client** — construire un système force les utilisateurs à regarder leur organisation de plus près qu'ils ne l'ont jamais fait, et à codifier des processus jusque-là fondés sur la convention et l'expérience (p. 3).

D'où la conclusion méthodologique : « Everyone involved in a software project has to learn as it progresses » (p. 3), et il faut « a process that will help them cope with uncertainty as their experience grows—to anticipate unanticipated changes » (p. 3). La formule est volontairement oxymorique : anticiper ce qui n'a pas été anticipé. On ne peut pas prédire le changement, seulement organiser la capacité à l'accueillir.

### Le feedback comme outil fondamental

La réponse est un empirisme organisé :

> « We think that the best approach a team can take is to use empirical feedback to learn about the system and its use, and then apply that learning back to the system. » (p. 4)

Le mécanisme est un cycle répété : ajouter des fonctionnalités, obtenir un retour sur la **quantité** et la **qualité** du travail déjà fait, dans des « time boxes » où l'on analyse, conçoit, implémente et déploie (p. 4).

Le point le plus tranchant du chapitre est le statut du **déploiement** :

> « Deploying completed work to some kind of environment at each cycle is critical. » (p. 4)
> « Without deployment, the feedback is not complete. » (p. 4)

Autrement dit : un test qui passe n'est pas encore du feedback complet ; le retour n'est bouclé que lorsque le travail rencontre la réalité d'un environnement. Les auteurs listent ce que le déploiement permet : vérifier les hypothèses contre la réalité, mesurer le progrès réel, détecter et corriger les erreurs, adapter le plan (p. 4).

### Les boucles imbriquées

> « In our work, we apply feedback cycles at every level of development, organizing projects as a system of nested loops ranging from seconds to months. » (p. 4)

Les boucles citées : programmation en binôme, tests unitaires, tests d'acceptation, réunions quotidiennes, itérations, releases (p. 4). Deux propriétés sont affirmées :

- **Redondance** : « if a discrepancy slips through an inner loop, there is a good chance an outer loop will catch it » (p. 4). Les boucles se renforcent mutuellement.
- **Spécialisation** : les boucles internes portent sur le détail technique (« what a unit of code does, whether it integrates with the rest of the system ») ; les boucles externes portent sur l'organisation et l'équipe (« whether the application serves its users' needs, whether the team is as effective as it could be ») (p. 4).

Enfin, une règle de priorité sans nuance : « The sooner we can get feedback about any aspect of the project, the better » (p. 4). Le chapitre ne discute pas le coût de cette exigence — c'est une maxime, pas un arbitrage.

### Développement incrémental et itératif

Deux notions distinctes, souvent confondues :

- **Incrémental** : construire fonctionnalité par fonctionnalité, chaque fonctionnalité étant « an end-to-end "slice" through all the relevant parts of the system » ; le système reste « always integrated and ready for deployment » (p. 4).
- **Itératif** : « progressively refines the implementation of features in response to feedback until they are good enough » (p. 4).

L'incrémental attaque l'axe des fonctionnalités, l'itératif l'axe de la qualité. Le TDD est présenté comme le moyen de tenir les deux : la tranche verticale garantit l'intégration, la boucle de test garantit l'affinage.

### Les deux fondations techniques

> « We've found that we need two technical foundations if we want to grow a system reliably and to cope with the unanticipated changes that always happen. » (p. 5)

1. **Le test constant et automatisé**, pour attraper les régressions et pouvoir ajouter sans casser. Pour tout système d'une taille intéressante, « frequent manual testing is just impractical », d'où l'automatisation destinée à réduire les coûts de construction, de déploiement et de modification (p. 5).
2. **La simplicité du code**, parce que « Developers spend far more time reading code than writing it, so that's what we should optimize for » (p. 5). En note, les auteurs citent Begel et Simon : les jeunes diplômés chez Microsoft passent l'essentiel de leur première année à lire du code (p. 5, note 1).

La simplicité n'est pas un état initial mais un entretien : « Simplicity takes effort, so we constantly refactor our code as we work with it » — pour améliorer le design, supprimer la duplication, et faire que le code exprime clairement ce qu'il fait (p. 5). Et c'est ici que les deux fondations se rejoignent : « The test suites in the feedback loops protect us against our own mistakes as we improve (and therefore change) the code » (p. 5).

Le chapitre reconnaît un obstacle humain, sans le maquiller : « few developers enjoy testing their code », et dans beaucoup de groupes le test automatisé est perçu comme « not "real" work compared to adding features, and boring as well » (p. 5). La réponse n'est pas morale mais structurelle : changer le moment et la fonction du test.

> « Instead of just using testing to verify our work after it's done, TDD turns testing into a design activity. » (p. 5)

Les auteurs rapportent une formule de Kent Beck : « I was finally able to separate logical from physical design. I'd always been told to do that but no one ever explained how » (p. 5). Et ils ajoutent leur propre observation : « making code accessible for testing often drives it towards being cleaner and more modular » (p. 5). C'est le cœur de l'argument design-du-test — mais c'est un « often », pas une nécessité démontrée.

La section se clôt sur un titre emprunté au *Manifeste communiste* — « … you have nothing to lose but your bugs » (p. 5) — et sur un témoignage : travailler sur du code couvert permet de se concentrer sur la tâche, « confident that we're doing the right work and that it's actually quite hard to break the system—as long as we follow the practices » (p. 5). La clause conditionnelle est essentielle : la garantie est attachée à la discipline, pas au seul outillage.

### TDD in a Nutshell

> « The cycle at the heart of TDD is: write a test; write some code to get it working; refactor the code to be as simple an implementation of the tested features as possible. Repeat. » (p. 6)

La Figure 1.1 (« The fundamental TDD cycle ») est absente du fichier : on ne sait pas ce qu'elle ajoute au texte. Le cycle est justifié par un double gain, explicitement réparti entre design et implémentation.

**Écrire un test** (p. 6) :
- clarifie les critères d'acceptation du prochain travail — « we have to ask ourselves how we can tell when we're done » (design) ;
- encourage des composants faiblement couplés, testables isolément puis combinables (design) ;
- ajoute une description exécutable de ce que fait le code (design) ;
- alimente une suite de régression complète (implémentation).

**Exécuter un test** (p. 6) :
- détecte les erreurs pendant que le contexte est encore frais (implémentation) ;
- indique quand on a assez fait, en décourageant le « gold plating » et les fonctionnalités inutiles (design).

Le feedback porte donc sur deux questions distinctes : « Does it work? » et « Is it well structured? » (p. 6). Un seul dispositif, deux mesures.

La règle qui résume le tout :

> **The Golden Rule of Test-Driven Development** : « Never write new functionality without a failing test. » (p. 6)

Noter la formulation : ce n'est pas « écrire un test avant » mais « ne jamais écrire de fonctionnalité nouvelle sans un test qui échoue ». La règle porte sur l'état du test, pas sur l'ordre des gestes.

### Refactoring : penser local, agir local

> « Refactoring means changing the internal structure of an existing body of code without changing its behavior. » (p. 7)

Le but est représentationnel : rendre le code « a better representation of the features it implements, making it more maintainable » (p. 7). La méthode est une série de transformations petites et sûres — l'exemple donné est l'extraction d'un bloc dans une méthode d'aide — avec vérification après chaque pas, ce que les tests rendent possible (p. 7).

Deux distinctions sont posées :
- Le refactoring est une « microtechnique » pilotée par la recherche d'améliorations locales ; « applied rigorously and consistently, its many small steps can lead to significant structural improvements » (p. 7).
- Ce n'est **pas** du redesign : le redesign est une décision consciente de changer une structure à grande échelle. Mais une fois la décision prise, le refactoring permet d'y arriver « incrementally and safely » (p. 7).

### Le tableau d'ensemble : boucle externe, boucle interne

Le chapitre met en garde contre une lecture réductrice du TDD :

> « It is tempting to start the TDD process by writing unit tests for classes in the application. » (p. 7)

C'est mieux que rien, et cela attrape les erreurs de programmation classiques — « fencepost errors, incorrect boolean expressions, and the like » (p. 7). Mais un projet qui n'a que des tests unitaires « is missing out on critical benefits of the TDD process » (p. 7). La preuve empirique avancée est un cas concret : des projets avec du code bien testé unitairement, « that turned out not to be called from anywhere, or that could not be integrated with the rest of the system and had to be rewritten » (p. 7).

D'où la discipline des deux boucles :

1. **Boucle externe** : commencer par un test d'acceptation qui exerce la fonctionnalité. Tant qu'il échoue, il démontre que le système n'implémente pas la fonctionnalité ; quand il passe, c'est fini. Pendant le travail, il sert d'arbitre : « we only write code that's directly relevant » (p. 7).
2. **Boucle interne** : sous le test d'acceptation, dérouler le cycle unitaire tester/implémenter/refactorer (p. 7).

La Figure 1.2 (« Inner and outer feedback loops in TDD ») est absente. Son commentaire, lui, est présent :

> « The outer test loop is a measure of demonstrable progress, and the growing suite of tests protects us against regression failures when we change the system. » (p. 8)

Une asymétrie opérationnelle est précisée : les tests d'acceptation prennent du temps, « certainly more than one check-in episode », d'où la séparation entre ceux en cours (exclus du build) et ceux des fonctionnalités finies (inclus dans le build et devant toujours passer) (p. 8). Pour la boucle interne : « Failing unit tests should never be committed to the source repository » (p. 8). La règle est nette et sans exception formulée.

### Tester de bout en bout

> « Wherever possible, an acceptance test should exercise the system end-to-end without directly calling its internal code. » (p. 8)

Le test de bout en bout n'interagit que de l'extérieur : interface utilisateur, messages simulant des systèmes tiers, services web, parsing de rapports (p. 8). La justification est ontologique : « the whole behavior of the system includes its interaction with its external environment » (p. 8), et c'est « often the riskiest and most difficult aspect ». Les tests d'acceptation qui n'exercent que les objets internes sont à éviter, sauf besoin réel de vitesse et couverture déjà assurée par un ensemble stable de tests de bout en bout (p. 8).

**L'anecdote d'horreur (p. 8-9).** Une équipe pratique le TDD depuis l'origine, écrit des tests d'acceptation pour capturer les exigences et montrer le progrès au client, écrit des tests unitaires, garde des internes propres et faciles à changer. Les représentants du client valident toutes les fonctionnalités sur la base de tests d'acceptation qui passent. Mais ces tests n'étaient pas de bout en bout : ils instanciaient les objets internes et appelaient directement leurs méthodes. « The application actually did nothing at all. Its entry point contained only a single comment: `// TODO implement this` » (p. 9).

Le diagnostic des auteurs n'est pas technique mais systémique : « Additional feedback loops, such as regular show-and-tell sessions, should have been in place and would have caught this problem » (p. 9). C'est la démonstration par l'échec de la thèse des boucles imbriquées : une boucle interne verte peut coexister avec un produit inexistant, si aucune boucle externe ne regarde le système réel.

La définition s'affine ensuite : ce qui précède est plutôt de l'« edge-to-edge » testing. Le vrai bout en bout doit exercer « both the system and the process by which it's built and deployed » (p. 9). Le build automatisé décrit : extraire la dernière version, compiler et tester unitairement, intégrer et packager, déployer de façon réaliste, puis exercer le système par ses points d'accès externes (p. 9). Les auteurs assument le coût (« This sounds like a lot of effort (it is) ») et le justifient : ces étapes sont de toute façon répétées, et elles sont « fiddly and error-prone » (p. 9).

> « A system is deployable when the acceptance tests all pass. » (p. 9)

Mais déployable n'est pas déployé : la mise en production reste une étape, souvent longue dans les grandes organisations régulées (tests supplémentaires, passation aux opérations, coordination inter-équipes, coûts non techniques : formation, marketing, engagements de service) (p. 9). Conclusion : « we have to understand our whole technical and organizational environment » (p. 9).

### Les niveaux de test

Trois niveaux, formulés comme trois questions (p. 9) :

| Niveau | Question |
|---|---|
| **Acceptance** | « Does the whole system work? » |
| **Integration** | « Does our code work against code we can't change? » |
| **Unit** | « Do our objects do the right thing, are they convenient to work with? » |

Le vocabulaire est explicitement contesté : « functional tests », « customer tests », « system tests » circulent, et les définitions des praticiens du TDD ne coïncident pas avec celles des testeurs professionnels (p. 10). Les auteurs assument leur choix : le terme « acceptance tests » sert à s'accorder avec les experts métier sur ce qu'on construit ensuite, et à vérifier qu'on n'a rien cassé (p. 10). Leur implémentation préférée est le test de bout en bout, d'où l'usage interchangeable des termes — avec une réserve : « in some cases, acceptance tests might not be end-to-end » (p. 10).

Les **tests d'intégration** sont définis restrictivement : ils vérifient le code de l'équipe contre du code extérieur qu'elle ne peut pas modifier — framework public comme un mapper de persistance, ou bibliothèque d'une autre équipe. Le critère distinctif : « integration tests make sure that any abstractions we build over third-party code work as we expect » (p. 10). Leur double rôle : révéler les problèmes de configuration des paquets externes, et donner un feedback plus rapide que les tests d'acceptation, « inevitably slower » (p. 10).

Une remarque de périmètre : les techniques d'acceptation et d'intégration dépendent des technologies et de la culture de l'organisation, donc le livre n'en dira pas plus ; les techniques de test unitaire, elles, sont propres à un style de programmation — ici l'objet — et donc communes aux systèmes qui l'adoptent (p. 10).

### Qualité externe et qualité interne

Deux définitions symétriques : « External quality is how well the system meets the needs of its customers and users (is it functional, reliable, available, responsive, etc.), and internal quality is how well it meets the needs of its developers and administrators (is it easy to understand, easy to change, etc.). » (p. 10). La qualité externe se défend d'elle-même — elle fait partie du contrat. La qualité interne est plus difficile à vendre, et c'est précisément l'argument du chapitre :

> « Internal quality is what lets us cope with continual and unanticipated change. » (p. 10)
> « The point of maintaining internal quality is to allow us to modify the system's behavior safely and predictably, because it minimizes the risk that a change will force major rework. » (p. 10)

La qualité interne n'est donc pas esthétique : c'est une assurance contre le rework. Le lien avec les niveaux de test est ensuite cartographié (Figure 1.3, absente, p. 11) :

- Les tests de bout en bout renseignent sur la **qualité externe** et sur la compréhension du domaine par l'équipe — mais « don't tell us how well we've written the code » (p. 11).
- Les tests unitaires renseignent sur la **qualité du code** et sur la non-régression des classes — mais « don't give us enough confidence that the system as a whole works » (p. 11).
- Les tests d'intégration sont « somewhere in the middle » (p. 11).

Le mécanisme qui relie testabilité et design est explicité :

> « for a class to be easy to unit-test, the class must have explicit dependencies that can easily be substituted and clear responsibilities that can easily be invoked and verified. » (p. 11)

Ce qui se traduit en termes de génie logiciel : « loosely coupled and highly cohesive—in other words, well-designed » (p. 11). Le raisonnement est un test de qualité gratuit : quand une classe est fortement couplée à des parties distantes, a des dépendances implicites ou trop de responsabilités, le test devient difficile à écrire ou à comprendre — et cette difficulté est une information.

> « We use such difficulties as an opportunity to investigate why the test is hard to write and refactor the code to improve its structure. We call this "listening to the tests". » (p. 11)

### Couplage et cohésion

Définitions opérationnelles, attribuées à Larry Constantine via [Yourdon79] (p. 12) : « Elements are coupled if a change in one forces a change in the other » (p. 12).

L'exemple est un système audio combiné : passer de l'analogique au numérique oblige à reconstruire tout l'appareil. Assemblé en éléments séparés, il suffirait de remplacer le récepteur (p. 12).

> « An element's cohesion is a measure of whether its responsibilities form a meaningful unit. » (p. 12)

Deux erreurs symétriques : la classe qui parse à la fois des dates et des URL n'est pas cohérente (concepts sans rapport) ; la classe qui ne parse que la ponctuation d'une URL ne l'est pas non plus, car elle « doesn't represent a whole concept » — il faudra chercher ailleurs les parseurs de protocole, hôte, ressource (p. 12).

---

## Chapitre 2 — TDD avec des objets

Épigraphe de Debussy : « Music is the space between the notes. » (p. 13). Le chapitre l'applique littéralement : ce qui compte dans un système objet, c'est l'entre-deux, c'est-à-dire la communication.

### Une toile d'objets

> « Object-oriented design focuses more on the communication between objects than on the objects themselves. » (p. 13)

La référence est Alan Kay : « The big idea is "messaging" […] The key in making great and growable systems is much more to design how its modules communicate rather than what their internal properties and behaviors should be » (p. 13). Un objet reçoit des messages, y réagit en en envoyant d'autres, et éventuellement retourne une valeur ou une exception ; il a une méthode par type de message compris et encapsule en général un état interne (p. 13).

> « An object-oriented system is a web of collaborating objects. » (p. 13)

La conséquence est forte : « The behavior of the system is an emergent property of the composition of the objects » — ce sont le choix des objets et leur câblage qui déterminent le comportement (p. 13). On change donc le comportement en changeant la composition, non en écrivant du code procédural ; le code de composition est « a declarative definition of the how the web of objects will behave », ce qui permet de se concentrer sur le *quoi* (p. 13). La Figure 2.1 est absente.

### Valeurs et objets

La distinction la plus opérationnelle du chapitre : « it's important to distinguish between values that model unchanging quantities or measurements, and objects that have an identity, might change state over time, and model computational processes » (p. 13-14).

Le piège est syntaxique : dans les langages objet usuels, les deux concepts sont implémentés par le même constructeur de langage, la classe (p. 14).

**Les valeurs** sont immuables, sans identité individuelle : deux instances de valeur sont « effectively the same if they have the same state » (p. 14). Comparer leur identité n'a donc pas de sens et produit des bugs subtils — l'exemple est `new Integer(999)`, d'où la règle Java `equals` plutôt que `==` (p. 14).

**Les objets** utilisent un état mutable pour modéliser leur comportement dans le temps. Deux objets du même type ont des identités séparées même si leur état est identique maintenant, « because their states can diverge if they receive different messages in the future » (p. 14).

D'où la partition du système en « two "worlds" : values, which are treated functionally, and objects, which implement the stateful behavior of the system » (p. 14). Et une décision terminologique explicite : dans le livre, « object » désigne uniquement les instances avec identité, état et traitement — pas les valeurs ; les auteurs signalent qu'aucun autre terme accepté n'existe, « entity » et « process » étant surchargés (p. 14).

### Follow the Messages

> « We can benefit from this high-level, declarative approach only if our objects are designed to be easily pluggable. » (p. 14)

Cela suppose des « common communication patterns » et des dépendances explicites. Définition :

> « A communication pattern is a set of rules that govern how a group of objects talk to each other: the roles they play, what messages they can send and when, and so on. » (p. 14)

En Java, les rôles sont identifiés par des interfaces abstraites plutôt que des classes concrètes — « although interfaces don't define everything we need to say » (p. 14). La limite est honnêtement admise : le langage ne peut pas exprimer tout le pattern.

La thèse la plus spéculative du chapitre : « In our view, the domain model is in these communication patterns, because they are what gives meaning to the universe of possible relationships between the objects » (p. 15).

C'est un déplacement du modèle : non pas la classification statique des objets, mais la structure dynamique de communication. Les auteurs reconnaissent que c'est « a significant mental shift » par rapport à la classification statique enseignée, et que le modèle de domaine « isn't even obviously visible because the communication patterns are not explicitly represented in the programming languages we get to work with » (p. 15). D'où le rôle épistémique des tests et des mocks : « tests and mock objects help us see the communication between our objects more clearly » (p. 15).

**L'exemple du jeu vidéo (p. 15-16).** Les objets en jeu : acteurs (joueur, ennemis), décor survolé, obstacles, effets (explosions, fumée), scripts qui font apparaître des objets. Cette classification est bonne **du point de vue du joueur** : elle soutient ses décisions. Elle est inutile **du point de vue de l'implémenteur** : le moteur doit afficher ce qui est visible, signaler le temps qui passe à ce qui est animé, détecter les collisions entre objets physiques, et déléguer les décisions de résolution à des « collision resolvers » (p. 15).

Les rôles diffèrent donc des classes : un `Obstacle` est `Visible` et `Physical` ; un `Script` est `Collision Resolver` et `Animated` mais pas `Visible` (p. 15). « The objects in the game play different roles depending on what the engine needs from them at the time » (p. 16). Conclusion : « we're unlikely to come up with a tidy class hierarchy for the game objects that will also suit the needs of the engine » (p. 16).

Et une mise en garde générale contre l'héritage comme couteau suisse :

> « At best, a class hierarchy represents one dimension of an application, providing a mechanism for sharing implementation details between objects […]. At worst, we've seen too many codebases (including our own) that suffer complexity and duplication from using one mechanism to represent multiple concepts. » (p. 16)

### Rôles, responsabilités, collaborateurs

Cadre emprunté à Wirfs-Brock et McKean (p. 16) :
- un objet est l'implémentation d'un ou plusieurs **rôles** ;
- un rôle est un ensemble de **responsabilités** liées ;
- une responsabilité est « an obligation to perform a task or know information » ;
- une **collaboration** est une interaction d'objets ou de rôles (ou des deux).

La technique associée est celle des **CRC cards** (Candidates, Responsibilities, Collaborators) : des fiches cartonnées pour explorer la structure potentielle d'une application. Le bénéfice revendiqué est cognitif : elles permettent « to experiment with structure without getting stuck in detail or becoming too attached to an early solution » (p. 16). La Figure 2.3 (carte CRC pour le jeu vidéo) est absente.

### Tell, Don't Ask

> « the calling object should describe what it wants in terms of the role that its neighbor plays, and let the called object decide how to make that happen. » (p. 17)

C'est le style « Tell, Don't Ask », ou plus formellement la **Law of Demeter** : « Objects make their decisions based only on the information they hold internally or that which came with the triggering message; they avoid navigating to other objects to make things happen » (p. 17).

Bénéfice : « Followed consistently, this style produces more flexible code because it's easy to swap objects that play the same role » (p. 17). L'appelant ne voit ni la structure interne du voisin, ni celle du système derrière l'interface de rôle.

Le contre-exemple est le « train wreck » : une chaîne de getters « like the carriages in a train » (p. 17). L'extrait réel trouvé sur Internet enchaîne `getModelisable()`, `getDockablePanel()`, `getCustomizer()`, `getSaveItem()`, `setEnabled(...)` pour finalement dire `master.allowSavingOfCustomisations()` (p. 17). La version courte « wraps all that implementation detail up behind a single call » et réduit le risque qu'un changement de design produise des remous à distance (p. 17).

Deuxième bénéfice, plus subtil : « It forces us to make explicit and so name the interactions between objects, rather than leaving them implicit in the chain of getters » (p. 17).

Nommer l'interaction, c'est faire apparaître un concept qui était enfoui dans la mécanique d'accès. La version courte est « much clearer about what it's for, not just how it happens to be implemented » (p. 17).

### Mais parfois demander

Le style n'est pas absolutiste : « Of course we don't "tell" everything » (p. 17). On demande quand on lit des informations sur des **valeurs** et des **collections**, ou quand on utilise une **factory** pour créer des objets ; occasionnellement pour filtrer ou chercher des objets, à condition de rester expressif et d'éviter les train wrecks (p. 17-18).

L'exemple ferroviaire est le plus instructif. La version naïve, dans `Train.reserveSeats(ReservationRequest)`, parcourt les `Carriage` et teste `carriage.getSeats().getPercentReserved() < percentReservedBarrier` : elle expose la structure interne de `Carriage`, alors qu'il peut exister plusieurs types de voitures (p. 18). La version corrigée demande la question réellement voulue : `carriage.hasSeatsAvailableWithin(percentReservedBarrier)` (p. 18).

> « Adding a query method moves the behavior to the most appropriate object, gives it an explanatory name, and makes it easier to test. » (p. 18)

Nuance importante : « We try to be sparing with queries on objects (as opposed to values) because they can allow information to "leak" out of the object, making the system a little bit more rigid » (p. 18). Lorsqu'on écrit une query, elle doit décrire « the intention of the calling object, not just the implementation » (p. 18).

### Tester unitairement des objets qui collaborent

Le chapitre nomme lui-même la difficulté qu'il a créée : « We appear to have painted ourselves into a corner » (p. 18).

Si les objets sont focalisés, s'envoient des commandes et n'exposent aucun moyen d'interroger leur état, il ne reste rien à asserter dans un test unitaire. La Figure 2.4 montre un objet qui envoie des messages à trois voisins ; comment vérifier qu'il le fait correctement sans exposer son état ? (p. 18). La figure est absente, mais l'énoncé suffit.

La réponse est la substitution : « One option is to replace the target object's neighbors in a test with substitutes, or mock objects » (p. 18).

On spécifie comment l'objet cible doit communiquer avec ses voisins mockés pour un événement déclencheur ; ces spécifications sont appelées **expectations**. Pendant le test, les mocks vérifient qu'ils ont été appelés comme prévu et implémentent le comportement stubbé nécessaire au reste du test (p. 18-19).

Le point décisif est que les collaborateurs **n'ont pas besoin d'exister** au moment d'écrire le test :

> « We can use the test to help us tease out the supporting roles our object needs, defined as Java interfaces, and fill in real implementations as we develop the rest of the system. We call this interface discovery. » (p. 19)

C'est ici que les mocks deviennent un outil de **design** et non seulement de test : le test sert de sonde pour découvrir les rôles manquants. L'exemple annoncé est l'extraction d'un `AuctionEventListener` au chapitre 12 (p. 19) — hors périmètre.

La Figure 2.6 (« Testing an object with mock objects ») est absente, et la Figure 2.5 porte la même légende : le texte ne permet pas de savoir ce que les deux figures distinguent.

### Le mockery et la structure d'un test

Le terme **mockery** désigne « the object that holds the context of a test, creates mock objects, and manages expectations and stubbing for the test » (p. 20) — calembour d'Ivan Moore adopté, disent les auteurs, « in a fit of whimsy » (p. 20, note 2).

La structure essentielle d'un test est donnée en cinq gestes (p. 20) : créer les mocks nécessaires ; créer les objets réels, dont la cible ; spécifier comment les mocks doivent être appelés par la cible ; appeler la ou les méthodes déclenchantes ; asserter que les valeurs obtenues sont valides et que tous les appels attendus ont eu lieu.

Ce qui est asserté n'est donc pas un état mais une **relation** :

> « The unit test makes explicit the relationship between the target object and its environment. » (p. 20)

Le test crée tout le cluster d'objets et énonce les interactions entre la cible et ses collaborateurs. L'infrastructure peut être codée à la main ou fournie par un framework de mocks (p. 20). Et la consigne qui gouverne tout le reste :

> « The important point […] is to make clear the intention of every test, distinguishing between the tested functionality, the supporting infrastructure, and the object structure. » (p. 20)

---

## Chapitre 3 — Introduction aux outils

Épigraphe de Carlyle : « Man is a tool-using animal. Without tools he is nothing, with tools he is all. » (p. 21).

### Le choix des technologies

Le livre porte sur les techniques, pas sur les technologies ; mais il fallait du code exécutable. Choix assumé : Java avec **JUnit 4** (version 4.6 au moment de la rédaction), **Hamcrest** et **jMock2** (p. 21). Les auteurs espèrent rester transposables : « If you're using something else, we hope we've been clear enough so that you can apply these ideas in your environment » (p. 21). Le chapitre est explicitement sautable pour qui connaît déjà ces outils (p. 21).

### JUnit 4

Principe : « JUnit uses reflection to walk the structure of a class and run whatever it can find in that class that represents a test » (p. 21).

- **Cas de test** : toute méthode annotée `@Test`, sans valeur de retour ni paramètre (p. 22). L'exemple est une `CatalogTest` avec `containsAnAddedEntry()` et `indexesEntriesByName()` sur une classe `Catalog` gérant des `Entry` (p. 21).
- **Isolation** : JUnit crée une nouvelle instance de la classe de test pour chaque méthode, ce qui remplace les champs avant chaque test et rend les tests indépendants (p. 22). Les auteurs signalent explicitement la divergence de NUnit, qui réutilise la même instance et impose de réinitialiser les champs en `[Setup]`/`[TearDown]` ou de les rendre locaux (p. 22).
- **Assertions** : `assertTrue`, `assertNull`, `assertEquals` ; en cas d'échec, `assertEquals` rapporte la valeur attendue et la valeur réelle (p. 22).
- **Exceptions attendues** : le paramètre `expected` de `@Test` déclare le type d'exception ; le test échoue s'il n'y a pas d'exception ou si le type diffère (p. 22).
- **Fixtures** : « A test fixture is the fixed state that exists at the start of a test » (p. 23), dont la fonction est la répétabilité. La fixture vit dans les champs de la classe de test ; elle peut être initialisée par les initialiseurs de champs, le constructeur ou des blocs d'initialisation, et complétée par `@Before` / `@After` (p. 23). Beaucoup de tests n'ont pas besoin de démontage explicite, le garbage collector suffisant (p. 23).
- **Test runners** : la façon dont JUnit explore et exécute une classe est contrôlée par un runner, configurable via `@RunWith` (p. 23-24). Exemple donné : le runner `Parameterized` pour les tests pilotés par données, où les mêmes méthodes tournent sur des valeurs retournées par une méthode statique (p. 24). jMock utilise un runner custom pour vérifier automatiquement les mocks en fin de test, avant le démontage de la fixture (p. 24).

Les listings de ce chapitre sont dégradés par l'extraction (parenthèses fermantes manquantes dans les appels `new Entry(...)` et `not(containsString(...))`). Ils ne sont donc pas reproduits ; leur contenu n'apporte rien au raisonnement au-delà de ce qui est résumé ici.

### Hamcrest

> « Hamcrest is a framework for writing declarative match criteria. » (p. 24)

Ce n'est pas un framework de test, mais il est utilisé par plusieurs frameworks de test, dont JUnit, jMock et WindowLicker (p. 24). Un **matcher** a trois capacités : dire si un objet correspond à des critères, décrire ces critères, et décrire pourquoi un objet n'y correspond pas (p. 24).

Le mécanisme est double :
- Les matchers ne s'instancent normalement pas directement : des factories statiques rendent le code lisible — l'exemple est un matcher de sous-chaîne appliqué à une phrase contenant « bananas » (p. 24).
- Ils se combinent avec `assertThat()`, qui exploite l'auto-description pour rendre l'échec explicite (p. 24). L'exemple canonique est la négation : `not(containsString(...))` produit un message du type « Expected: not a string containing "bananas" / got: "Yes, we have no bananas" » (p. 25).

> « Instead of writing code to explicitly check a condition and to generate an informative error message, we can pass a matcher expression to assertThat() and let it do the work. » (p. 25)

Les matchers sont **extensibles** : on écrit un nouveau matcher en implémentant l'interface `Matcher` et une factory au nom approprié, et il se combine avec les expressions existantes (p. 25). Le livre renvoie à l'annexe B pour l'écriture de matchers custom (p. 25) — absente de ce fichier.

L'intérêt pour le design des tests est indirect mais réel : un matcher qui se décrit lui-même déplace l'effort du message d'erreur vers l'expression de l'intention.

### jMock2

> « jMock2 plugs into JUnit (and other test frameworks) providing support for the mock objects testing style introduced in Chapter 2. » (p. 25)

Deux apports : les mocks sont créés dynamiquement, « so you don't have to write your own implementations of the types you want to mock » ; et une API de haut niveau permet de spécifier comment l'objet sous test doit invoquer ses voisins, et comment ceux-ci doivent se comporter en retour (p. 25).

Le dessein est explicitement expressif :

> « jMock is designed to make the expectation descriptions as clear as possible. » (p. 25)

Les auteurs assument des pratiques Java inhabituelles pour y parvenir, et demandent au lecteur de suspendre son jugement jusqu'à avoir travaillé les exemples (p. 25).

Trois concepts (p. 25-26) :
- le **mockery** — le contexte de l'objet sous test et de ses voisins ;
- les **mock objects** — les substituts des voisins réels pendant le test ;
- les **expectations** — la description de la façon dont l'objet sous test doit invoquer ses voisins.

L'exemple du chapitre est un `AuctionMessageTranslatorTest` : un `AuctionMessageTranslator` reçoit un message brut de clôture et doit notifier son `AuctionEventListener` via `auctionClosed()`. La structure, décrite sans recopier l'API : le test est lancé avec le runner jMock ; un `JUnit4Mockery` est tenu dans un champ nommé `context`, par convention ; le mock `AuctionEventListener` est créé par le mockery ; le traducteur est instancié avec ce mock ; un bloc d'expectations déclare qu'un appel `auctionClosed()` est attendu exactement une fois ; puis `processMessage` est appelé avec le message brut (p. 26-27).

Deux points de raisonnement méritent d'être retenus :

> « The AuctionMessageTranslator does not distinguish between a real and a mock listener: It communicates through the AuctionEventListener interface and does not care how that interface is implemented. » (p. 26)

C'est la démonstration concrète de l'*interface discovery* du chapitre 2 : le mock n'est acceptable que parce que le code dépend d'un rôle, pas d'une implémentation.

> « Note that the test does not require any assertions. This is quite common in mock object tests. » (p. 27)

L'assertion est déplacée dans la vérification des expectations, faite par le runner à la fin du test (p. 26). Un test sans `assert` n'est donc pas un test sans vérification — mais cette lecture n'est valable que dans le cadre d'un framework qui vérifie les mocks.

L'API d'expectations permet de préciser (p. 27) : le nombre minimum et maximum d'invocations ; si une invocation est **attendue** (échec si absente) ou seulement **autorisée** (succès si absente) ; les valeurs de paramètres, littérales ou contraintes par des matchers Hamcrest ; les contraintes d'ordre entre expectations ; et le comportement à l'invocation (valeur de retour, exception, autre comportement).

Le bloc d'expectations est aussi un objet de design :

> « An expectation block is designed to stand out from the test code that surrounds it, making an obvious separation between the code that describes how neighboring objects should be invoked and the code that actually invokes objects and tests the results. » (p. 27)

Les auteurs le décrivent comme « a little declarative language » et renvoient à « Building Up to Higher-Level Programming » (p. 65) — hors périmètre (p. 27). Ils concluent sur la priorité : « What really matters […] is not the implementation we happened to come up with, but its underlying concepts and motivations » (p. 27).

---

## Ce que le livre affirme sans le prouver

Cette section distingue les affirmations **argumentées** dans le texte de celles qui sont **assertées** et renvoyées à l'expérience des auteurs. Aucune n'est fausse pour autant ; elles ne sont simplement pas étayées dans ces 30 pages.

1. **L'effet global du TDD sur la qualité.** « dramatically improves the quality of the systems we build, in particular their reliability and their flexibility » (p. 1). Aucune mesure, aucun cas comparatif. C'est un constat d'expérience professionnelle.
2. **Le lien testabilité → bon design.** « making code accessible for testing often drives it towards being cleaner and more modular » (p. 5) et, plus loin, testabilité facile ⇒ faible couplage et forte cohésion ⇒ « well-designed » (p. 11). Le raisonnement est cohérent, mais il suppose que la testabilité est un proxy fiable du design. Le livre ne discute pas les cas où la testabilité pousse à une structure artificielle.
3. **La redondance des boucles.** « if a discrepancy slips through an inner loop, there is a good chance an outer loop will catch it » (p. 4). « Good chance » n'est pas quantifié ; aucun taux de détection n'est donné.
4. **L'urgence du feedback.** « The sooner we can get feedback about any aspect of the project, the better » (p. 4). Présenté comme un principe sans coût. Le coût du déploiement fréquent n'est pas arbitré ici.
5. **La désaffection pour le test.** « few developers enjoy testing their code » (p. 5). Affirmation sociologique non sourcée dans le chapitre.
6. **La robustesse du code testé.** « it's actually quite hard to break the system—as long as we follow the practices » (p. 5). La clause conditionnelle rend l'énoncé infalsifiable en l'état : rien n'est dit sur ce que « suivre les pratiques » exclut.
7. **Les petits pas de refactoring et la non-sur-ingénierie.** « applied rigorously and consistently, its many small steps can lead to significant structural improvements » (p. 7) est un argument d'expérience ; le lien entre boucle externe et code strictement nécessaire (« we only write code that's directly relevant », p. 7) est posé comme conséquence du dispositif, pas démontré.
8. **L'anecdote d'horreur** (p. 8-9) est un cas unique, non daté, non instrumenté. Sa force est rhétorique : elle montre un mode de défaillance possible, pas sa fréquence.
9. **Le modèle de domaine dans les patterns de communication.** « In our view, the domain model is in these communication patterns » (p. 15). C'est une thèse ontologique assumée comme telle (« in our view »), pas un résultat.
10. **La supériorité de Tell, Don't Ask.** « Followed consistently, this style produces more flexible code » (p. 17). Aucun contre-exemple de code flexible obtenu autrement n'est examiné ; le « But Sometimes Ask » (p. 17) reconnaît seulement des exceptions d'usage.
11. **Les mocks comme outil de découverte d'interfaces.** L'*interface discovery* (p. 19) est présentée comme un bénéfice de pratique ; le chapitre ne montre pas de cas où elle produirait un mauvais rôle.

---

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

### Ce qui est suffisamment établi pour être appliqué

- **La boucle de base est définie sans ambiguïté** : test qui échoue → code qui le fait passer → refactoring vers l'implémentation la plus simple → recommencer (p. 6). La règle d'or est opérationnelle : « Never write new functionality without a failing test » (p. 6).
- **Il y a deux boucles, pas une.** Un agent qui ne produit que des tests unitaires rate la boucle externe ; le cas d'horreur montre qu'un système peut être intégralement vert et ne rien faire (p. 7-9). Toute tâche doit donc être ancrée dans un test qui exerce le comportement visible de l'extérieur.
- **Chaque niveau de test a une question propre** (p. 9) et un type de qualité associé (p. 11) : accepter = le système marche ; intégrer = nos abstractions tiennent contre du code immuable ; unité = nos objets font ce qu'ils doivent et sont commodes à manipuler.
- **La difficulté à tester est une information de design**, pas un obstacle à contourner : « listening to the tests » (p. 11). La réaction prescrite est d'enquêter puis de refactorer, pas de renoncer au test.
- **Valeurs et objets ne se testent pas de la même façon** (p. 13-14). Sur une valeur, on compare l'état. Sur un objet, l'identité et l'évolution comptent : il faut observer les messages, ce qui rend les mocks pertinents.
- **Le sens est dans la communication.** Suivre les messages (p. 14-16) et nommer les interactions (p. 17) sont des critères de revue directement utilisables : un enchaînement de getters signale une interaction non nommée.
- **Les mocks servent d'abord à découvrir des rôles.** Les collaborateurs peuvent ne pas exister quand le test est écrit (p. 19) ; le test définit l'interface, l'implémentation vient après. C'est la justification la plus solide de l'usage des mocks dans un flux TDD.
- **L'outillage a des rôles distincts** (p. 21-27) : JUnit structure et exécute ; Hamcrest exprime des critères auto-descriptifs ; jMock2 crée les substituts et vérifie les interactions. Un test sans assertion explicite peut être complet si le runner vérifie les expectations (p. 27).

### Ce que ces pages ne permettent pas de conclure

- **Rien sur les métriques.** Aucune donnée de productivité, de densité de défauts ou de coût. Les affirmations d'efficacité (p. 1, p. 5) restent programmatiques.
- **Rien sur la quantité de tests.** Le livre ne dit pas combien de tests unitaires par classe, ni quand arrêter la couverture. La seule borne donnée est qualitative : le test d'acceptation dit quand la fonctionnalité est finie (p. 7), et le test qui passe dit quand on a assez fait (p. 6).
- **Rien sur les cas où les mocks nuisent.** Le chapitre 2 les présente comme la réponse au problème de l'assertion ; il ne discute pas les tests fragiles, le couplage aux interactions, ni les cas où un test d'état serait préférable. Un agent ne peut donc pas déduire de ces pages une doctrine « mocker systématiquement ».
- **Rien sur le refactoring concret.** La définition et le statut de microtechnique sont posés (p. 7), mais aucun catalogue de transformations n'apparaît.
- **Rien sur les pratiques des chapitres suivants.** Le texte renvoie à de nombreuses reprises hors périmètre : chapitre 10 (build de bout en bout), chapitre 12 (`AuctionEventListener`), chapitre 20 (patterns de « listening to the tests »), page 65 (« Building Up to Higher-Level Programming »), annexes A et B. Ces renvois sont des **trous assumés** : ils ne doivent pas être comblés par inférence.
- **Rien de visuel.** Les six figures du périmètre sont absentes du fichier. On connaît leurs légendes, pas leur contenu ; toute description graphique serait une invention.
- **Rien sur les performances ou la concurrence.** Absents de ces pages.
- **Rien qui permette de dire que le TDD *cause* un bon design.** Le livre établit une boucle de feedback entre testabilité et structure (p. 5, p. 11) ; il n'établit pas de causalité univoque, et le mot « often » (p. 5) invite précisément à ne pas la postuler.

### Conséquence pratique pour un agent

La lecture utilisable est donc **procédurale et critique** : appliquer la boucle des deux niveaux, traiter la difficulté de test comme un signal, distinguer valeur et objet avant d'écrire une assertion, nommer les interactions plutôt que d'enchaîner les accesseurs. Mais ne pas présenter comme prouvé ce que le livre présente comme son expérience, ni combler les chapitres absents par des reconstructions plausibles.
