# Annexes — XP et réponses (pages 231-262)

Dernier bloc du livre : une présentation d'Extreme Programming (annexe A, p. 233-243), puis les corrigés des questions posées à la fin de chaque chapitre (annexe B, p. 245-257). Ni l'une ni l'autre n'ajoute de méthode nouvelle. L'annexe A donne le cadre d'origine des stories ; l'annexe B rejoue, en format question-réponse, les critères déjà exposés dans les chapitres 1 à 16.

**Provenance** : pages PDF 254-285, soit les pages imprimées 231-262. Pagination : page imprimée = page PDF − 23. Le filigrane d'export (`ptg`, « From the Library of www.wowebook.com ») est retiré des citations. Les pages 232, 244 et 258 sont blanches et ne portent aucune mention utile. La fin du fichier source (p. 259-262) est la bibliographie, hors périmètre de ce digest.

**Angle de lecture** : ce qui, dans ces deux annexes, sert à un agent qui doit **écrire, dimensionner, découper ou tester** une story. Les réponses portant sur la vélocité, les burndown charts, la planification de release ou les rituels Scrum sont volontairement laissées de côté : elles relèvent de l'organisation de projet, pas de la rédaction d'une story.

---

## Annexe A — XP en bref (p. 233-243)

Cohn ouvre par un avertissement de dosage : « You do not need to know much about Extreme Programming to read and benefit from this book » (p. 231). Les stories viennent de XP, mais le livre se lit sans XP. L'annexe est donc une mise en contexte, pas un prérequis.

L'annexe suit un plan annoncé explicitement (p. 233) : les rôles, les douze pratiques, les valeurs.

### Les rôles (p. 233-234)

**Le client XP** (`XP customer`). Il est responsable de trois choses, énumérées d'un bloc : écrire les stories, les prioriser, et écrire puis exécuter les tests qui montrent que les stories ont été développées comme attendu (p. 233). Ce n'est pas nécessairement un utilisateur : à défaut, c'est souvent un chef de produit, un chef de projet ou un analyste métier.

Le rôle peut être tenu par une **équipe cliente**, composée de plusieurs personnes fortement intéressées, souvent avec des testeurs pour aider à créer les tests d'acceptation. Règle dès qu'il y a plusieurs clients : « it is important that they speak with one voice », le plus souvent en désignant un individu comme *first among equals* (p. 233).

**Le programmeur XP**. Le rôle couvre un spectre technique large : XP ne distingue pas programmeurs, concepteurs, administrateurs de base de données. Tous travaillent en équipe et partagent des responsabilités qui, ailleurs, seraient attribuées à des individus. Sur les tests, la formulation est nette : presque tous les processus attendent des tests unitaires, « XP takes this expectation seriously and programmers are expected to develop automated unit tests for everything they write » (p. 234).

**Le coach et le chef de projet**. Rôles optionnels, parfois fusionnés. Le coach surveille l'usage des pratiques et « gently nudging them back on track when they stray » (p. 234). Le chef de projet est « more leader than manager » : il protège l'équipe de la bureaucratie et lève les obstacles.

Ce que cela implique pour une story : la responsabilité d'écriture n'est pas celle du développeur. Elle est côté client, avec des testeurs en renfort pour la partie vérification.

### Les douze pratiques (p. 234-240)

Cohn prévient avant de les lister : les pratiques sont « highly synergistic and interdependent » (p. 234). Elles se soutiennent mutuellement — le refactoring est facilité par le binôme, le design simple, la propriété collective, l'intégration continue et les tests. D'où la conséquence pratique : ce n'est pas un buffet où l'on prend ses préférées. « After becoming experienced with XP, you may choose to drop or alter a practice but you really should delay customizing XP until becoming experienced with standard XP » (p. 234).

La liste de la p. 234-235 comporte une coquille de composition : « team code ownership » y figure, alors que le corps du texte (p. 238) et le résumé (p. 242) disent « collective code ownership ». Même pratique, deux étiquettes.

**1. Petites releases** (p. 235). Le projet avance par itérations de une à trois semaines. Une fonctionnalité décrite par une story est livrée **entièrement** dans une seule itération : « A team is not allowed to deliver half of a feature. Similarly, a team is not allowed to deliver the full feature but at half the quality. » À la fin de chaque itération, du code fonctionnel et testé, immédiatement utilisable.

La durée d'itération est choisie au début et conservée ; typiquement une à deux semaines, jamais plus de quatre. Critère de choix : la plus courte possible qui livre encore une valeur tangible. En cas d'hésitation entre deux durées, prendre la plus courte (p. 235).

L'itération est une **boîte temporelle ferme** : on ne décale pas la fin parce qu'il manque deux jours. « The amount of work the team does (but not the quality of that work) is adjusted to accommodate the iteration » (p. 235). C'est l'arbitrage fondateur : c'est le périmètre qui cède, jamais la qualité.

**2. Le jeu de la planification** (p. 235-236). Nom XP de la planification de release et d'itération. Préalable : le client a écrit les stories sur des fiches, les développeurs ont porté l'estimation sur chaque fiche. Les développeurs estiment leur capacité pour l'itération ; le client choisit ses stories par priorité décroissante, à concurrence de cette capacité, sans la dépasser.

Le plan de release qui émerge « almost certainly does not accurately reflect what will be developed and in what order ». C'est une hypothèse, révisée à chaque début d'itération au fil des priorités, de la vitesse observée et de la vraie valeur des estimations (p. 236). La planification d'itération, elle, sélectionne les stories prioritaires puis identifie les tâches nécessaires.

**3. Refactoring** (p. 236). Restructurer ou réécrire le code pour améliorer sa structure sans changer son comportement externe. La dérive décrite est concrète : une méthode conçue pour un usage, retouchée pour un cas particulier, puis un autre, jusqu'à devenir « too fragile for further modification ».

La formulation sur l'obligation est volontairement appuyée : « She's not encouraged to refactor it; she's required to refactor it » (p. 236). Le refactoring est présenté comme le substitut XP du design initial : plutôt que de deviner le comportement à l'avance, on garde le système dans un état qui « perfectly meets known, implemented requirements ».

**4. Tests** (p. 236-237). Deux étages : tests unitaires automatisés côté développeurs, tests d'acceptation côté clients, souvent automatisés par les clients eux-mêmes ou avec de l'aide. Le renversement par rapport à la pratique traditionnelle est explicite : les tests passent devant, dans une pratique appelée *test-driven development*. Cycle court, « minutes, not hours », et une règle : aucun code opérationnel écrit sauf en réponse à un test qui échoue. On écrit le test, on vérifie qu'il échoue, puis seulement on écrit le code qui le fait passer.

Cohn en tire deux promesses fortes : le TDD « guarantees that code will remain well factored and testable », et il rend le code maintenable parce qu'il est « effectively in a maintenance mode right from the start » (p. 237). Voir plus bas ce qu'il faut en faire.

Côté client : pour chaque story, le client définit une série de tests qui déterminent si la story correspond à ses attentes et hypothèses. « In many ways, these customer-written acceptance tests replace the requirements documents of a waterfall process » (p. 237).

**5. Programmation en binôme** (p. 237-238). Deux programmeurs, un clavier, un écran, deux cerveaux. L'un tape en pensant quelques lignes devant, l'autre regarde le code se former et pense plus large : où cela mène, quels problèmes arrivent. Les rôles et les partenaires tournent souvent.

Cohn cite Cockburn et Williams (2001) : pour 15 % de temps de programmation en plus, moins de défauts, moins de code pour le même problème, des problèmes résolus plus vite, davantage de personnes qui comprennent chaque morceau, et une satisfaction au travail accrue (p. 237). L'argument XP spécifique est disciplinaire : refactoriser à chaque fois et écrire toujours le test d'abord demande « a tremendous amount of discipline » ; sans binôme, la tentation de sauter « Just this once… » est trop forte (p. 238).

**6. Rythme soutenable** (p. 238). L'idée : un rythme régulier mais soutenu produit plus sur la durée qu'un rythme non tenable. Ce n'est pas une prescription de quarante heures : chaque équipe détermine son rythme, et il varie probablement selon les individus. Ordre de grandeur donné : environ six heures par jour de binôme, le reste en autres activités, parce que peu de gens tiennent cette intensité longtemps. Le coach surveille l'épuisement.

**7. Propriété collective du code** (p. 238-239). Toute paire peut modifier n'importe quel code ; avec le refactoring, les paires sont même *attendues* à modifier du code qu'elles n'ont pas écrit. La propriété individuelle visait à garantir la cohérence du design ; en XP, « this burden is borne by test-driven development » : une bonne suite de tests unitaires empêche les effets de bord imprévus.

**8. Standard de codage** (p. 239). Puisque le code est collectif, il faut des conventions : nommage des variables et méthodes, formatage des lignes. Une petite équipe soudée peut s'en passer et les faire vivre par folklore ; au-delà de quelques développeurs, mieux vaut les écrire, en restant bref et essentiel.

**9. Design simple** (p. 239). Le design le plus simple qui livre les fonctionnalités demandées. Quatre contraintes, attribuées à Beck (2000) : le code opérationnel et le code de test expriment pleinement l'intention du programmeur ; pas de duplication ; le moins de classes possible ; le moins de méthodes possible.

**10. Métaphore** (p. 239). Une image qui sert de cadre de référence pour tout le système. Exemple vécu par Cohn : le système comme un tableau noir, où diverses parties écrivent ; à la fin, l'utilisateur sauve le contenu ou l'efface. La métaphore simplifie la façon de penser le comportement.

**11. Intégration continue** (p. 240). Les équipes XP intègrent au moins quotidiennement — Cohn répond à un dirigeant qui intègre une fois par mois. Le mécanisme décrit : un développeur termine une petite modification, la commit, un processus déclenche un build complet puis une suite de tests automatisés ; en cas d'échec, le développeur est prévenu par courriel. Les problèmes d'intégration sont traités un par un, par très petits lots, dès qu'ils apparaissent.

**12. Client sur site** (p. 240). Le client s'assoit avec l'équipe, écrit les stories et les tests d'acceptation, et répond aux questions dès qu'elles se posent. Le mur entre exigences, développement et test disparaît. Cohn lie explicitement cette pratique à la méthode des stories : elle est « essential to successful use of the user story approach because of the many conversations that must occur between the customer and the developers » ; sans client sur site, les délais « will disrupt the predictable progress » (p. 240).

### Les quatre valeurs (p. 240-241)

**Communication.** Tous les modes ne se valent pas : le plus souhaitable est le face-à-face, où l'on parle, répond, gestualise et dessine au tableau ; les documents écrits viennent après. Le binôme est une pratique de communication.

**Simplicité.** Rester focalisé sur le problème d'aujourd'hui, pas sur celui anticipé pour demain. Pas d'architecture prévue pour des fonctionnalités au-delà de l'itération courante : « doing the simplest thing that could possibly work » (p. 241).

**Feedback.** Le plus immédiat possible : du binôme qui signale un problème, des tests automatisés, de l'intégration continue, et du client présent qui interagit et écrit les tests d'acceptation.

**Courage.** Courage de refactoriser — adossé aux tests automatisés ; courage d'avancer sans architecture maître — adossé à la métaphore, au design simple, au refactoring et au TDD (p. 241).

### Les cinq principes (p. 241-242)

Cohn ajoute une couche : rapid feedback, assuming simplicity, incremental change, embracing change, doing quality work, attribués à Beck (2000).

C'est là qu'il tranche un débat interne à la communauté : une équipe qui ne pratique que onze des douze pratiques fait-elle encore du XP ? Sa réponse est oui, à condition de vivre par les principes — retour rapide et apprentissage, simplicité d'abord, petits changements incrémentaux, acceptation du changement, exigence constante de qualité. « I think the answer is yes » (p. 241) : c'est une opinion assumée, pas un critère mesuré.

### Ce que le résumé retient (p. 242-243)

Trois points sur les rôles : le client écrit stories et tests d'acceptation et siège avec l'équipe ; la frontière programmeur/testeur est floue, les programmeurs testent leur propre code, les testeurs programment les tests d'acceptation ; coach et chef de projet guident et lèvent les obstacles. Puis les douze pratiques, les quatre valeurs, les cinq principes — sans ajout.

---

## Annexe B — réponses choisies (p. 245-257)

L'annexe B reprend les questions de fin de chapitre. Elle est utile moins par ses réponses — souvent déjà dans le corps du texte — que par les **cas concrets** qu'elle tranche. Sélection ci-dessous, limitée à l'écriture, la taille, la découpe et les tests.

### Écrire une story

**« What are the three parts of a user story? »** — Réponse : « Card, Conversation, and Confirmation » (p. 245). Rappel sec des trois aspects, sans développement.

**« Who is on the customer team? »** — Ceux qui garantissent que le logiciel répondra aux besoins des utilisateurs visés : testeurs, chef de produit, utilisateurs réels, concepteurs d'interaction (p. 245).

**Le tri de dix stories** (question 1.3, p. 245-246). C'est l'exercice le plus directement réutilisable, parce qu'il montre le raisonnement sur des cas limites plutôt que la règle :

| Story | Verdict de Cohn |
|---|---|
| L'utilisateur peut exécuter le système sous Windows XP et Linux | Bonne story |
| Tout graphique et diagramme sera fait avec une bibliothèque tierce | Pas bonne : les utilisateurs ne se soucient pas de *comment* c'est fait |
| L'utilisateur peut annuler jusqu'à cinquante commandes | Bonne story |
| Le logiciel sera livré avant le 30 juin | Pas bonne : c'est une contrainte, à traiter en planification de release |
| Le logiciel sera écrit en Java | Probablement pas bonne, mais cela dépend du produit : pour une bibliothèque vendue à des programmeurs Java, les utilisateurs s'en soucient |
| L'utilisateur choisit son pays dans une liste déroulante | Bonne, mais peut-être un peu petite |
| Le système utilisera Log4J pour journaliser les erreurs | Pas bonne telle qu'écrite : ne doit pas imposer Log4J |
| L'utilisateur est invité à sauvegarder après 15 minutes sans sauvegarde | Bonne story |
| L'utilisateur peut sélectionner une fonction « Export to XML » | Bonne story |
| L'utilisateur peut exporter des données en XML | Bonne story |

Deux enseignements. D'abord, la frontière n'est pas « fonctionnel / technique » mais **« ce dont l'utilisateur se soucie »** : le choix de la langue ou de la bibliothèque passe si et seulement si c'est l'utilisateur qui en subit ou en recherche l'effet. Ensuite, une même intention peut s'écrire avec ou sans le mot « fonctionnalité » : « Export to XML » et « exporter des données en XML » sont toutes deux acceptées (p. 246).

**« What advantages do requirements conversations have over requirements documents? »** — Les documents écrits « imply a precision that they can't back ». Les stories, avec les fiches comme rappel pour tenir des conversations, évitent cette fausse apparence de précision. Écrire ne garantit pas que le client obtienne ce qu'il veut : « at best customers will get what was written down ». Les conversations fréquentes, surtout proches du développement de la fonctionnalité, produisent une compréhension plus grande et partagée (p. 246).

**« Why would you want to write tests on the back of a story card? »** — Parce que c'est un excellent moyen pour le client de communiquer ses attentes et ses hypothèses sur la story (p. 246).

**Le tri de cinq stories** (question 2.1, p. 246-247) :

| Story | Verdict |
|---|---|
| « L'utilisateur peut rapidement maîtriser le système » | À changer : ni « rapidement » ni « maîtriser » ne sont définis |
| « L'utilisateur peut modifier l'adresse d'un CV » | Probablement trop petite, mais acceptable selon le temps d'implémentation |
| « L'utilisateur peut ajouter, modifier et supprimer plusieurs CV » | Story composée : à découper |
| « Le système calcule des approximations de point-selle pour des distributions de formes quadratiques en variables normales » | Si le client l'a écrite, il sait probablement ce que cela veut dire ; si les développeurs ne comprennent pas, le client doit la réécrire — ou au moins avoir une bonne conversation — pour qu'ils puissent l'estimer |
| « Toutes les erreurs d'exécution sont journalisées de manière cohérente » | Acceptable telle quelle |

Le quatrième cas est le plus intéressant pour un agent : le critère n'est pas la simplicité du vocabulaire, mais **la capacité des développeurs à estimer**. Une story illisible pour l'équipe est un défaut, même si elle est exacte pour le client.

**« What is wrong with the requirements statement, “All multipage reports should be numbered”? »** — « should be numbered » est ambigu : est-ce que les programmeurs doivent coder la fonctionnalité sans y être obligés ? Est-ce que les pages doivent être numérotées s'il reste de la place ? (p. 255). Le défaut n'est pas le « devrait » en soi, mais ce qu'il laisse indécidable.

### Dimensionner et fermer une story

**« Which of these stories is appropriately sized and can be considered a closed story? »** (question 7.2, p. 250) :

| Story | Verdict |
|---|---|
| « L'utilisateur peut sauvegarder ses préférences » | Fermée ou non selon le système ; plutôt du côté petit, mais probablement acceptable selon le système et l'équipe |
| « L'utilisateur peut changer la carte bancaire utilisée par défaut » | Fermée et correctement dimensionnée |
| « L'utilisateur peut se connecter au système » | Non fermée et probablement trop petite |

Trois remarques. La fermeture n'est pas une propriété intrinsèque de la phrase : elle dépend du système (« depending on the system »). La taille non plus : le même énoncé peut être acceptable pour une équipe et trop petit pour une autre. Enfin, « se connecter » est l'exemple type de la story trop petite, non fermée.

**« What simple changes could improve the story “Users can post their resumes”? »** — Le problème est qu'on ne sait pas si un utilisateur peut poster plusieurs CV. La conversation le ferait probablement émerger, mais mieux vaut écrire : « A Job Seeker can post one or more resumes » (p. 250). Leçon : un pluriel implicite est une ambiguïté, pas un détail.

**« What should the team do if they are consistently running out of room to write on the story cards? »** — Utiliser des fiches plus petites, pour s'imposer la discipline de laisser les détails hors de la description (p. 255). La contrainte matérielle est ici un outil de rédaction, pas une gêne.

**« What could cause the customer to have a difficult time prioritizing stories? »** — Les stories sont peut-être de la mauvaise taille, trop grandes ou trop petites, ou n'expriment pas clairement de valeur pour les utilisateurs ou les clients (p. 255). La difficulté à prioriser est donc un symptôme de rédaction ou de dimensionnement, pas seulement de gouvernance.

**« What should you do if the team is consistently finding it difficult to plan the next iteration? »** — Envisager que trop de stories soient interdépendantes, ou trop petites, ou trop grandes (p. 255).

**« Do you prefer to write stories on note cards or in a software system? »** — Les fiches papier l'emportent souvent par leur simplicité : leur espace limité aide à garder les stories brèves, et on peut les déplacer sur une table ou un mur pour planifier. Une équipe non colocalisée ou soumise à de strictes exigences de traçabilité préférera un logiciel (p. 256).

### Découper

**« Break this epic up into appropriately sized component stories: “A user can make and change automated job search agents.” »** — Minimum deux stories, une pour créer, une pour modifier. Mais la découpe peut prendre plusieurs formes, « depending on how long the stories are likely to take to implement » (p. 246-247). Exemple donné :

- créer un agent de recherche automatique ;
- éditer les paramètres de recherche de l'agent ;
- changer les heures d'exécution de l'agent ;
- changer la façon dont les résultats de l'agent sont rapportés.

La découpe suit donc les **axes de variation fonctionnelle**, et son grain est calibré sur la durée d'implémentation, pas sur une nomenclature.

**« Assume the story “A Job Seeker can search for open jobs” is too large to fit into one iteration. How would you split it? »** — Découpe possible selon les paramètres de recherche (lieu, mots-clés, intitulé de poste, salaire), et selon la présentation des résultats. Cohn propose une première story avec une liste très simple des postes trouvés, puis des stories d'enrichissement : plus de détails par poste, tri choisi par l'utilisateur, champs affichés, lien vers une fiche complète (p. 249-250). La première tranche est volontairement minimale ; les suivantes ajoutent de la valeur sans refaire la première.

**« How do you know if you are splitting too many stories? »** — Il faut s'en remettre à son intuition (« you have to rely on your gut feel »). Découper souvent est légitime quand la story a été écrite exprès comme une épopée, ou quand elle est trop grosse pour une itération. Si l'on découpe fréquemment pour d'autres raisons, c'est probablement trop (p. 255). Cohn ne fournit aucun seuil.

### Tester

**« Who specifies the tests? Who helps? »** — Le client spécifie les tests. Il travaille généralement avec un programmeur ou un testeur pour les créer, mais « minimally the customer needs to specify the tests that will be used to know when a story has been correctly developed » (p. 249).

**« Why specify tests before the stories are coded? »** — Parce que c'est « a useful and effective method for communicating the customer's assumptions about the new functionality » (p. 249). La justification est celle de la communication, pas de la prévention des bugs.

**« How would you test the constraint “The software will be easy to use”? »** — Il faut d'abord définir « facile à utiliser » : un utilisateur expérimenté qui fait les tâches courantes en un minimum de frappes, ou un nouvel utilisateur qui atteint vite un niveau de maîtrise ? Le plus souvent, c'est la seconde lecture. D'où un test possible : un nouvel utilisateur peut chercher un emploi, s'inscrire et poster son CV dans les trente minutes suivant sa première exposition au système (p. 250). Ces tests ne passent pas dans les builds nocturnes ; ils se vérifient par des tests d'utilisabilité occasionnels, en observant de nouveaux utilisateurs.

**« How should you handle a requirement for a system to scale up to use by 1,000 concurrent users? »** — L'écrire comme une contrainte, puis l'accompagner des tests adéquats : commencer par un test à 100 utilisateurs simultanés dans une itération, et monter progressivement jusqu'à 1 000 sur plusieurs itérations (p. 256). La contrainte n'est pas une story, mais elle se vérifie par paliers.

---

## Ce que le livre affirme sans le prouver

Cette section isole les affirmations que Cohn énonce comme des évidences et qui, dans ces deux annexes, ne sont adossées à aucune mesure.

- **La synergie des douze pratiques.** « highly synergistic and interdependent », et l'interdiction de choisir ses préférées (p. 234) : c'est un argument de conception, pas un résultat. Aucune donnée sur ce que coûte l'omission d'une pratique.
- **Le TDD garantit un code bien structuré et testable** (p. 237). « Guarantees » est un mot fort, sans preuve ni condition. Le livre ne discute ni les cas où la suite de tests survit au code qu'elle ne décrit plus, ni le coût de maintenance des tests.
- **Le chiffre de 15 % pour le binôme** (p. 237) vient d'une seule étude citée (Cockburn et Williams, 2001), résumée en cinq bénéfices. Les conditions de l'étude ne sont pas discutées, pas plus que leur transférabilité.
- **Le client sur site est essentiel** au succès de l'approche stories, faute de quoi les délais perturbent la progression (p. 240). L'affirmation est catégorique ; aucun cas de client distant qui fonctionne n'est examiné.
- **Le rythme soutenable produit plus sur la durée** (p. 238). C'est présenté comme une croyance d'équipe (« The belief is »), et le livre ne va pas plus loin.
- **La propriété collective est sûre parce que les tests unitaires empêchent les effets de bord** (p. 239). Cela suppose une suite de tests exhaustive, hypothèse jamais quantifiée.
- **Onze pratiques sur douze suffisent si l'on vit les principes** (p. 241). Cohn le dit lui-même comme une opinion (« I think »), et les cinq principes sont assez généraux pour être invoqués par presque n'importe quelle équipe.
- **Les verdicts de l'annexe B.** « Probablement trop petite », « peut ou non être fermée », « dépend du système » : ce sont des jugements pédagogiques sur des exemples choisis, pas des règles issues d'un corpus. La réponse sur la découpe excessive l'avoue : « you have to rely on your gut feel » (p. 255).
- **Le lien entre difficulté à prioriser et taille des stories** (p. 255) est une inférence plausible, pas une observation.

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

**Ce qu'il peut conclure.**

1. **Le rôle d'écriture est côté client.** Si l'agent rédige une story, il le fait en tenant le rôle du client ou en préparant sa décision — pas en se substituant silencieusement à lui. La story doit rester vérifiable par des tests que le client reconnaît (p. 233, 237, 249).
2. **Le critère de bonne story est l'effet pour l'utilisateur, pas la pureté technique.** Une contrainte de plateforme, de langue ou de bibliothèque peut être acceptable si les utilisateurs visés s'en soucient (p. 245-246) ; sinon elle sort de la story et va en contrainte ou en décision technique.
3. **Une story doit pouvoir être estimée par l'équipe.** Si les développeurs ne comprennent pas l'énoncé, la bonne action est de réécrire ou de converser, pas de forcer l'estimation (p. 246). C'est un critère opérationnel utilisable avant toute estimation.
4. **La fermeture et la taille sont contextuelles.** « Se connecter » est l'exemple canonique de la story trop petite et non fermée (p. 250) ; « modifier la carte bancaire par défaut » est l'exemple de la story correctement dimensionnée. Mais Cohn répète « depending on the system » : aucun seuil universel n'est donné.
5. **La découpe suit des axes fonctionnels et se calibre sur la durée.** Les exemples donnés découpent par paramètre, par opération (créer / modifier), par mode de présentation, et livrent d'abord la version la plus simple (p. 246-247, 249-250). Découper horizontalement par couche technique n'apparaît nulle part.
6. **Écrire les tests avant le code est d'abord un acte de communication.** La raison invoquée est de rendre explicites les hypothèses du client (p. 249), pas d'améliorer la couverture.
7. **Une contrainte non fonctionnelle se traite par paliers testables**, pas par une story unique : commencer bas et progresser par itérations (p. 256).
8. **La contrainte matérielle est un outil.** Des fiches petites forcent la brièveté (p. 255) ; le support n'est pas neutre sur le niveau de détail.

**Ce qu'il ne peut pas conclure.**

- **Aucun seuil de taille.** Le livre ne dit jamais « une story doit tenir en X jours » ni « au-delà de Y points, découper ». Les exemples sont jugés au cas par cas, avec des « probablement ».
- **Aucune recette de découpe exhaustive.** Quatre exemples dans l'annexe B, pas un catalogue. Un agent qui prétend appliquer « la méthode Cohn » de découpe extrapole.
- **Aucune preuve que ces pratiques produisent les résultats annoncés.** Ni les 15 %, ni la garantie TDD, ni l'effet du client sur site ne sont étayés dans ces pages.
- **Aucune obligation d'adopter XP en entier.** Cohn lui-même ouvre la porte à onze pratiques sur douze (p. 241) ; l'annexe A est un contexte, pas un cahier des charges pour un agent.
- **Rien sur le format contemporain des stories.** Pas de « En tant que… je veux… afin de… », pas de Given/When/Then, pas de definition of ready. L'annexe parle de fiches, de conversations et de tests d'acceptation.
- **Rien sur l'usage de l'IA ou d'un agent rédacteur.** Le livre suppose un client humain présent, une équipe colocalisée et des conversations synchrones ; le cas d'un agent qui écrit seul une story n'est pas traité et ne peut pas être couvert par analogie sans le dire.
