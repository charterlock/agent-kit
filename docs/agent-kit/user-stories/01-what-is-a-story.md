# Qu'est-ce qu'une story — chapitres 1-2

**Source** : Mike Cohn, *User Stories Applied for Agile Software Development*, Addison-Wesley, 2004. Chapitre 1 « An Overview » (p. 3-16) et chapitre 2 « Writing Stories » (p. 17-29). Les renvois `(p. N)` désignent la page **imprimée** du livre, déduite de la page PDF par `N = PDF − 23`. Couverture de ce fichier : PDF 24-53.

**Nature du texte** : ouvrage publié, texte continu, pas de manuscrit ni de trou signalé. Les seules marques parasites sont le filigrane de numérisation, retiré ici, et les césures de fin de ligne (`ana - lysts`, `under - stand`) qui ont été recollées.

---

# Chapitre 1 — An Overview

## Le problème de départ : communiquer

Cohn ouvre sur une phrase qui commande tout le reste :

> « Software requirements is a communication problem. » (p. 3)

Ceux qui veulent le logiciel — pour l'utiliser ou pour le vendre — doivent parler à ceux qui vont le construire. Le projet dépend d'informations détenues par des têtes très différentes : d'un côté les clients, les utilisateurs, parfois des analystes et des experts métier, qui regardent le logiciel depuis une perspective business ou organisationnelle ; de l'autre, l'équipe technique.

L'argument central du chapitre est un argument de **domination** : « If either side dominates these communications, the project loses » (p. 3). Les deux échecs sont symétriques et nommés.

- Quand le business domine, il impose des fonctionnalités et des dates sans se soucier que les développeurs puissent tenir les deux, ni qu'ils aient compris ce qui est demandé.
- Quand les développeurs dominent, le jargon technique remplace la langue du métier, et les développeurs perdent l'occasion d'apprendre ce qui est nécessaire en écoutant.

Ce qui est visé n'est donc pas la clarté du document mais un **mode de travail où aucun côté ne domine**, et où la répartition des ressources — question « emotionally-fraught and political » (p. 3) — devient un problème partagé.

Cohn décrit alors deux pathologies de la répartition des ressources. Si les développeurs portent seuls le problème (variante : « I don't care how you do it but do it all by June »), ils arbitrent en silence : ils échangent de la qualité contre des fonctionnalités, implémentent partiellement, ou prennent seuls des décisions qui revenaient aux clients et aux utilisateurs. Si les clients portent seuls le problème, on assiste à une longue série de réunions en début de projet où l'on retire progressivement des fonctionnalités — et le logiciel livré en contient encore moins que l'ensemble déjà réduit (p. 3).

## La décision répartie dans le temps

Le constat qui autorise la méthode : « we cannot perfectly predict a software development project » (p. 3). Trois raisons sont données, et elles ne sont pas de même nature.

1. Les utilisateurs voient des versions précoces, ont de nouvelles idées, changent d'avis : le besoin lui-même bouge.
2. Le logiciel est intangible, ce qui rend l'estimation notoirement difficile pour la plupart des développeurs.
3. Ces facteurs interdisent d'établir un PERT chart parfait.

La réponse n'est pas de mieux prédire, mais de **changer la forme de la décision** : « Rather than making one all-encompassing set of decisions at the outset of a project, we spread the decision-making across the duration of the project » (p. 4). Cela suppose un processus qui apporte de l'information tôt et souvent. Les user stories sont présentées comme le véhicule de cette information — pas comme un format de documentation.

## What Is a User Story?

Définition : une user story décrit une fonctionnalité qui aura de la valeur pour un utilisateur **ou un acheteur** d'un système ou d'un logiciel (p. 4). Le « ou » n'est pas décoratif : le chapitre 2 en fera un critère entier.

Une story est composée de **trois aspects** :

- une **description écrite**, utilisée pour planifier et comme rappel ;
- des **conversations** sur la story, qui servent à en étoffer les détails ;
- des **tests**, qui portent et documentent les détails et permettent de savoir quand la story est terminée.

Ron Jeffries a nommé ces trois aspects **CARD, CONVERSATION, CONFIRMATION** (Jeffries 2001, cité p. 4). Cohn ajoute immédiatement la hiérarchie : « The Card may be the most visible manifestation of a user story, but it is not the most important » (p. 4). Il appuie sur une formule de Rachel Davies (2001) : les cartes « represent customer requirements rather than document them » (p. 4). La carte contient le texte ; les détails se travaillent dans la conversation et s'enregistrent dans la confirmation.

Exemple fil rouge : le site hypothétique **BigMoneyJobs**, site d'offres et de recherche d'emploi, utilisé dans tout le livre pour la cohérence. Une story initiale sur carte (Story Card 1.1) et quelques voisines (p. 4-5) :

- un utilisateur peut poster son CV sur le site ;
- un utilisateur peut chercher des emplois ;
- une entreprise peut publier de nouvelles offres ;
- un utilisateur peut limiter qui voit son CV.

### Ce qui n'est pas une story

Le contre-exemple est aussi instructif que l'exemple. Pour BigMoneyJobs, ce ne sont pas de bonnes stories :

- « The software will be written in C++ » ;
- « The program will connect to the database through a connection pool » (p. 5).

Raison : les utilisateurs de ce système ne se soucient ni du langage ni du mode de connexion à la base. Mais Cohn pose aussitôt la nuance qui empêche d'en faire une règle mécanique : si l'application **était** une API, alors son utilisateur — un programmeur — pourrait parfaitement écrire « the software will be written in C++ ». Le critère n'est donc pas « ne parle pas de technique », c'est « **l'utilisateur ou l'acheteur peut-il valoriser cela ?** ».

Et il anticipe la objection du lecteur qui crie « mais le pool de connexions est une exigence chez moi ! » : « the key is that stories should be written so that the customer can value them » (p. 5). Il existe des façons d'exprimer ces besoins qui restent valorisables ; le chapitre 2 en donnera les exemples.

## Where Are the Details?

Passer de « A user can search for jobs » au code et aux tests demande des détails que la story ne contient pas. Cohn liste les questions laissées ouvertes (p. 5) : sur quels champs porte la recherche (État, ville, intitulé, mots-clés) ? faut-il être membre ? peut-on sauvegarder les paramètres ? qu'affiche-t-on pour chaque offre ?

La réponse de méthode est double.

**Premier mouvement : les détails peuvent devenir d'autres stories.** « In fact, it is better to have more stories than to have stories that are too large » (p. 5). L'exemple est frappant : le site BigMoneyJobs entier tiendrait, libéralement interprété, dans deux stories (« A user can search for a job », « A company can post job openings »). C'est trop gros pour servir à quoi que ce soit.

**Repère de taille** : une story doit pouvoir être codée et testée **entre une demi-journée et environ deux semaines** par un programmeur ou une paire (p. 6).

Une story trop grande s'appelle un **EPIC**. Un epic se découpe en deux stories ou plus. L'epic « A user can search for a job » devient ainsi (p. 6) : recherche par attributs (lieu, fourchette de salaire, intitulé, nom d'entreprise, date de publication) ; affichage des informations de chaque offre trouvée ; affichage du détail d'une entreprise ayant publié une offre.

**Second mouvement, et c'est le point de méthode** : on ne découpe pas jusqu'au dernier détail. « A user can view information about each job that is matched by a search » est une story raisonnable et réaliste ; il est inutile de la subdiviser en « voir la description », « voir la fourchette de salaire », « voir le lieu ». Et il est inutile de l'augmenter à la manière d'une spécification numérotée :

> 4.6) A user can view information about each job that is matched by a search.
> 4.6.1) A user can view the job description.
> 4.6.2) A user can view a job's salary range.
> 4.6.3) A user can view the location of a job. (p. 6)

La bonne approche est que l'équipe et le client **discutent** ces détails, au moment où ils deviennent importants : « have a conversation about the details at the point when the details become important » (p. 6).

Quelques annotations sur la carte sont légitimes (Story Card 1.2 : « Marco says show description, salary, and location »). Mais la conversation est l'essentiel, pas la note. D'où la conséquence contractuelle, énoncée sans ambiguïté : ni les développeurs ni le client ne peuvent, trois mois plus tard, pointer la carte en disant « But, see I said so right there ». « Stories are not contractual obligations » (p. 7). Les accords sont documentés par les tests qui démontrent que la story a été correctement développée.

## « How Long Does It Have to Be? »

Cohn assume ici une anecdote personnelle : l'élève qui demandait toujours la longueur exigée d'une dissertation. La question était juste, parce qu'elle révélait les attentes du professeur. Pour un projet, les attentes des utilisateurs sont mieux capturées sous forme de **tests d'acceptation** (p. 7).

Concrètement, sur une carte papier : on retourne la carte et on y écrit des rappels de test (Story Card 1.3). Sur un système électronique, il y a en général un endroit pour ces rappels.

Exemples pour la story « voir les informations d'une offre » : essayer avec une description vide ; avec une description très longue ; avec un salaire manquant ; avec un salaire à six chiffres (p. 7).

Deux propriétés de ces descriptions de tests : elles sont **courtes et incomplètes**, et elles **peuvent être ajoutées ou retirées à tout moment** (p. 8). Le but n'est pas la couverture, c'est de transmettre l'information suffisante pour que les développeurs sachent quand ils ont fini — exactement ce que la longueur exigée par le professeur apportait à l'élève.

## The Customer Team

Le projet idéal aurait une seule personne qui priorise le travail, répond omnisciemment aux questions, utilisera le logiciel fini et écrit toutes les stories. « This is almost always too much to hope for » (p. 8). D'où une **équipe cliente**, définie par sa fonction : elle réunit ceux qui garantissent que le logiciel répondra aux besoins de ses utilisateurs visés. Sa composition possible : testeurs, chef de produit, utilisateurs réels, concepteurs d'interaction.

## What Will the Process Be Like?

Le contraste est posé avec le waterfall : écrire toutes les exigences, les analyser, concevoir, coder, tester. Dans ce cycle, clients et utilisateurs sont présents au début (pour écrire) et à la fin (pour accepter), et « may almost entirely disappear » entre les deux (p. 8). Cohn tranche : « By now, we've learned that this doesn't work » (p. 8).

Sur un projet piloté par les stories, le premier constat est l'inverse : clients et utilisateurs **restent impliqués pendant toute la durée du projet**. Ils ne sont ni censés ni autorisés à disparaître au milieu (p. 8). Cela vaut quel que soit le cadre : Extreme Programming (XP), version agile du Unified Process, Scrum, ou processus agile maison.

L'écriture des stories commence par une considération sur les **types d'utilisateurs** du système visé. Sur un site de réservation de voyage : grands voyageurs, organisateurs de vacances, etc. L'équipe cliente doit inclure des représentants du plus grand nombre possible de ces types ; quand ce n'est pas faisable, le **USER ROLE MODELING** prend le relais (renvoi au chapitre 3) (p. 9).

### Why Does the Customer Write the Stories?

Deux raisons, et elles sont d'ordre différent (p. 9) :

1. chaque story doit être écrite dans la **langue du métier**, pas en jargon technique, pour que l'équipe cliente puisse la prioriser dans les itérations et les releases ;
2. l'équipe cliente, qui porte la vision produit, est la mieux placée pour décrire le comportement du produit.

Le démarrage se fait souvent dans un **STORY WRITING WORKSHOP** : tout le monde brainstorme autant de stories que possible. Muni d'un premier jeu de stories, les développeurs estiment la taille de chacune. Puis client et développeurs choisissent ensemble une **durée d'itération, d'une à quatre semaines**, qui restera la même pendant tout le projet. À la fin de chaque itération, les développeurs sont responsables de code pleinement utilisable pour un sous-ensemble de l'application (p. 9).

Pendant l'itération, l'équipe cliente reste fortement impliquée : elle parle avec les développeurs des stories en cours, spécifie les tests, participe à leur automatisation et à leur exécution, et veille à ce que le projet avance vers le produit voulu (p. 9).

### Vélocité et piles

Une fois la durée d'itération fixée, les développeurs estiment la quantité de travail qu'ils pourront abattre par itération : c'est la **VELOCITY**. La première estimation sera fausse — « there's no way to know velocity in advance » — mais elle suffit à esquisser un **RELEASE PLAN** : ce qui se fera dans chaque itération, et combien d'itérations seront nécessaires (p. 9).

La mécanique de planification est délibérément physique : on **trie les stories en piles**, chaque pile représentant une itération. Une pile contient des stories dont les estimations additionnées ne dépassent pas la vélocité estimée. Les plus prioritaires vont dans la première pile ; quand elle est pleine, on passe à la deuxième, et ainsi de suite — jusqu'à manquer de temps ou jusqu'à ce que les piles représentent une release désirable (p. 9-10).

Avant chaque itération, l'équipe cliente peut corriger le plan en cours de route. Au fil des itérations, on remplace la vélocité estimée par la vélocité réelle, ce qui oblige à ajouter ou retirer des stories des piles. Certaines se révèlent plus faciles que prévu (l'équipe réclame alors une story supplémentaire) ; d'autres plus difficiles (du travail glisse vers des itérations ultérieures, ou hors de la release) (p. 10).

## Planning Releases and Iterations

Définitions (p. 10), les deux activités impliquant client et développeurs :

- une **RELEASE** est faite d'une ou plusieurs itérations ;
- le **RELEASE PLANNING** consiste à trouver un équilibre entre un calendrier projeté et un ensemble de fonctionnalités désiré ;
- l'**ITERATION PLANNING** consiste à sélectionner les stories de l'itération courante.

### Prioriser

L'équipe cliente priorise en considérant (p. 10) :

- l'attrait de la fonctionnalité pour une **large base** d'utilisateurs ou de clients ;
- son attrait pour un **petit nombre** d'utilisateurs ou de clients importants ;
- la **cohésion** avec d'autres stories — une story « zoom out » peut n'avoir aucun intérêt seule mais devenir prioritaire parce qu'elle complète « zoom in ».

Les développeurs ont souvent d'autres priorités. Ils peuvent proposer de changer la priorité pour raison de **risque technique** ou de complémentarité. L'équipe cliente écoute, puis « prioritizes stories in the manner that maximizes the value delivered to the organization » (p. 10). La décision reste au client ; l'avis technique est une entrée, pas un vote.

### Le coût, sans lequel la priorité n'existe pas

Cohn illustre par une anecdote de vacances : sa destination prioritaire était Tahiti, jusqu'à ce qu'il en considère le coût — après quoi d'autres destinations sont remontées (p. 10-11). Le coût d'une story est **l'estimation donnée par les développeurs**. Cette estimation s'exprime en **STORY POINTS**, qui indiquent taille et complexité **relatives** aux autres stories : une story à quatre points est censée prendre deux fois plus longtemps qu'une story à deux points (p. 11). C'est une échelle relative, pas une durée.

### Construire le plan

Le plan de release s'obtient en affectant les stories aux itérations. Les développeurs annoncent leur vélocité attendue (nombre de points par itération) ; le client répartit les stories en veillant à ne jamais dépasser cette vélocité (p. 11).

Cohn déroule un exemple chiffré (Tableaux 1.1 à 1.3, p. 11-12) avec une vélocité de treize points. Trois enseignements valent d'être retenus, plus que les chiffres :

1. **Les itérations peuvent être sous-remplies.** Avec des stories de 3, 5, 5, 3, 1, 8, 5, 5, 5 et 2 points, les deuxième et troisième itérations tombent à douze points. Ce n'est pas grave : « estimation is rarely precise enough for this difference to matter », et si les développeurs vont plus vite, ils demanderont une ou deux petites stories de plus (p. 11-12).
2. **Une grosse story peut être sautée temporairement.** Dans l'exemple, le client choisit une story de 2 points plutôt qu'une story de priorité supérieure mais de 5 points, parce que celle-ci ne rentre pas dans l'itération (p. 12).
3. **Mieux : découper la grosse story.** Si la story de 5 points se scinde en une de 3 (les parties les plus importantes) et une de 2, la partie importante entre dans l'itération et la seconde glisse (p. 12). Le découpage est un outil de planification, pas seulement de rédaction.

## What Are Acceptance Tests?

> « Acceptance testing is the process of verifying that stories were developed such that each works exactly the way the customer team expected it to work. » (p. 12)

Le déclenchement est simultané : l'itération commence, les développeurs codent, l'équipe cliente **spécifie les tests**. Selon la compétence technique de ses membres, cela va de l'écriture au dos de la carte jusqu'à la saisie dans un outil d'automatisation. Un testeur dédié et compétent devrait faire partie de l'équipe cliente pour les tâches les plus techniques (p. 12).

Les tests doivent être écrits **le plus tôt possible dans l'itération**, voire juste avant si l'on accepte de deviner un peu le contenu à venir. Raison : davantage d'hypothèses et d'attentes du client sont communiquées plus tôt aux développeurs (p. 12-13).

L'exemple est celui du paiement par carte. Story : « A user can pay for the items in her shopping cart with a credit card. » Au dos de la carte (p. 13) :

- tester Visa, MasterCard et American Express (succès) ;
- tester Diner's Club (échec) ;
- tester une carte de débit Visa (succès) ;
- tester des numéros de contrôle bons, mauvais et absents ;
- tester des cartes expirées ;
- tester différents montants, dont un au-delà du plafond de la carte.

Ces tests **capturent une décision** (trois cartes acceptées, les autres refusées). Et ils produisent un effet que Cohn souligne : ils rappellent au programmeur des cas qu'il aurait oubliés — ici, les cartes expirées. Écrire le test avant de coder fait gagner du temps (p. 13).

## Why Change?

La question est posée frontalement : pourquoi des cartes et des conversations plutôt que des documents d'exigences ou des cas d'utilisation ? Les raisons avancées (p. 13-14), développées au chapitre 13 :

- les stories privilégient la communication **verbale** plutôt qu'écrite ;
- elles sont compréhensibles à la fois par le client et par les développeurs ;
- elles ont la **bonne taille pour planifier** ;
- elles fonctionnent pour le développement itératif ;
- elles encouragent à **différer le détail** jusqu'au moment où l'on comprend le mieux le besoin réel.

Le déplacement d'accent (« shift emphasis toward talking and away from writing », p. 14) a une conséquence précise : les décisions importantes ne sont plus capturées dans des documents que personne ne lira ; elles sont capturées dans des tests d'acceptation automatisés et exécutés fréquemment.

L'exemple d'ambiguïté documentaire est choisi pour être incontestable :

> The system must store an address and business phone number or mobile phone number. (p. 14)

Deux lectures possibles : (adresse **et** téléphone professionnel) **ou** mobile ; ou bien adresse **et** (professionnel **ou** mobile). Le document ne tranche pas. Une conversation, si.

Trois autres arguments, qui sont des critères de conception et pas des slogans :

- **Pas de jargon** : parce que c'est l'équipe cliente qui écrit, la story est lisible des deux côtés (p. 14).
- **Fonctionnalité discrète** : chaque story représente « something a user would be likely to do in a single setting », ce qui la rend apte à la planification. On évalue bien mieux l'effet de déplacer une story entre deux releases que l'effet d'omettre quelques phrases en « The system shall… » (p. 14).
- **Itération sur les stories elles-mêmes** : un processus itératif progresse par raffinements successifs. Les stories s'y prêtent parce qu'on peut les raffiner : pour une fonctionnalité voulue plus tard, on écrit d'abord un epic ; le moment venu, on « déchire » l'epic et on le remplace par des stories plus petites et plus maniables (p. 14).

C'est cette capacité d'itérer sur **le jeu de stories** qui autorise le report du détail. Un epic sert de placeholder : rien n'oblige à écrire les stories d'une partie du système avant d'en être proche. Le report évite de passer du temps à penser à une fonctionnalité tant qu'on n'est pas certain qu'elle est nécessaire. Conclusion du chapitre : les stories nous dissuadent de prétendre savoir et écrire tout à l'avance ; elles installent un processus où le logiciel se raffine par discussions entre l'équipe cliente et les développeurs (p. 14).

## Résumé du chapitre 1 (p. 15)

Les points que Cohn retient lui-même :

- une carte contient une **courte** description de fonctionnalité valorisable par l'utilisateur ou le client ;
- la carte est la partie visible, mais l'essentiel est la **conversation** ;
- l'équipe cliente réunit ceux qui garantissent l'adéquation aux besoins ;
- c'est elle qui écrit les cartes, parce qu'elle est la mieux placée pour exprimer les fonctionnalités, pour en travailler les détails ensuite, et pour prioriser ;
- la priorisation se fait sur la **valeur pour l'organisation** ;
- les releases et itérations se planifient en plaçant des stories dans des itérations ;
- la vélocité est la quantité de travail abattue par itération ;
- la somme des estimations d'une itération ne peut dépasser la vélocité prévue ;
- une story qui ne rentre pas peut être découpée ;
- les tests d'acceptation valident que la story a été développée avec la fonctionnalité que l'équipe cliente avait en tête.

Les questions de fin de chapitre (p. 15-16) servent de test de compréhension : les trois parties d'une story, la composition de l'équipe cliente, le tri de dix énoncés en bonnes et mauvaises stories, le procès des conversations contre les documents. Le tri est l'exercice le plus utile : il contient des pièges — « The user can run the system on Windows XP and Linux », « All graphing and charting will be done using a third-party library », « The user can undo up to fifty commands », « The software will be released by June 30 ».

---

# Chapitre 2 — Writing Stories

Le chapitre remplace le tour d'horizon par six attributs. « A good story is » (p. 17) :

- **I**ndependent
- **N**egotiable
- **V**aluable to users or customers
- **E**stimatable
- **S**mall
- **T**estable

L'acronyme **INVEST** est de Bill Wake, auteur de *Extreme Programming Explored* et *Refactoring Workbook* (Wake 2003a, cité p. 17). Le livre écrit « Estimatable » — forme non standard, conservée ici parce que c'est elle qui donne le E.

## Independent

Le principe : éviter autant que possible d'introduire des dépendances entre stories (p. 17). Deux conséquences pratiques sont nommées : les dépendances créent des problèmes de **priorisation** (le client choisit en haute priorité une story qui dépend d'une story de basse priorité) et des problèmes d'**estimation**.

L'exemple est le paiement sur BigMoneyJobs. Trois stories écrites naturellement :

1. une entreprise peut payer une offre avec une carte Visa ;
2. … avec une MasterCard ;
3. … avec une American Express.

Les développeurs estiment trois jours pour le **premier** type de carte, quel qu'il soit, puis un jour pour chacun des deux autres. Avec des stories aussi dépendantes, « you don't know what estimate to give each story — which story should be given the three day estimate? » (p. 18). L'estimation dépend de l'ordre d'exécution, et l'ordre est précisément ce que la priorisation est censée décider.

Deux issues sont proposées (p. 18) :

- **fusionner** les stories dépendantes en une seule story plus grande mais indépendante ;
- **trouver une autre façon de découper**.

La fusion donne ici « A company can pay for a job posting with a credit card », ce qui marche parce que l'ensemble ne coûte que cinq jours. Si le total était beaucoup plus long, il faudrait changer de dimension de découpage :

1. un client peut payer avec **un** type de carte ;
2. un client peut payer avec **deux** types supplémentaires.

Troisième recours, présenté comme le plus simple quand les deux premiers échouent : **deux estimations sur la carte** — une si la story est faite avant l'autre, une plus basse si elle est faite après (p. 18). C'est un aveu utile : l'indépendance est un idéal, pas une condition d'entrée.

## Negotiable

> « Stories are negotiable. They are not written contracts or requirements that the software must implement. » (p. 18)

Une carte est une courte description dont les détails se négocient en conversation entre le client et l'équipe. Parce qu'elle est un rappel de conversation et non une exigence complète, elle n'a pas à contenir tous les détails pertinents. Mais si des détails importants sont **déjà connus** au moment de l'écriture, ils doivent figurer en annotation. « The challenge comes in learning to include just enough detail » (p. 18).

Le livre oppose deux cartes pour la même story de paiement.

**Story Card 2.1 — le bon calibrage.** La story, plus deux notes : accepter Visa, MasterCard et American Express ; envisager Discover. Cela fonctionne parce que le développeur qui attaque le code est rappelé qu'une décision a été prise sur les trois cartes principales, et peut demander au client si Discover a été tranché. Les notes permettent de **reprendre la conversation là où elle s'était arrêtée** — idéalement, que ce soit avec les mêmes interlocuteurs ou non (p. 18-19). C'est la règle à retenir pour doser le détail : la carte doit suffire à rouvrir la discussion, pas à la clore.

**Story Card 2.2 — le trop-plein.** Même story, surchargée de notes : numéro de contrôle demandé au-delà de 100 $, déduction du type de carte depuis les deux premiers chiffres, stockage du numéro pour usage futur, collecte du mois et de l'année d'expiration. Deux défauts distincts sont pointés (p. 19) : le niveau de détail est excessif (« Collect the expiration month and date of the card »), et la carte **mélange** ce qui devrait être une story séparée (« The system can store a card number for future use »).

Pourquoi est-ce nocif ? Parce que la plupart des lecteurs « will mistakenly associate the extra detail with extra precision ». Or, dans beaucoup de cas, spécifier trop tôt **crée du travail supplémentaire**. À l'inverse, deux développeurs qui discutent et estiment une story volontairement abstraite ne peuvent pas oublier que leur discussion est abstraite : il manque trop de détails pour croire que l'estimation est exacte. Avec une carte comme 2.2, la discussion « feel concrete and real », et l'on en vient à croire que la carte contient tout et qu'il n'y a plus besoin de parler au client (p. 20). Le détail excessif ne produit pas de la précision : il produit de la fausse confiance.

D'où la décomposition que Cohn propose pour la carte (p. 20) :

- une ou deux phrases qui servent de **rappel** pour tenir la conversation ;
- des **notes sur les questions à résoudre** pendant la conversation.

Et le déplacement décisif : « Details that have already been determined through conversations become tests » (p. 20). Les cartes 2.3 et 2.4 montrent la migration : au recto, la story et les questions ouvertes (« acceptera-t-on Discover ? », note d'interface : pas de champ « type de carte », il se déduit des deux premiers chiffres) ; au verso, la liste des tests (Visa/MasterCard/Amex passent, Diner's Club échoue, numéros de contrôle bons/mauvais/absents, cartes expirées, montant supérieur ou inférieur à 100 $). Le recto porte le **doute**, le verso porte le **su** (p. 20).

## Valuable to Purchasers or Users

La tentation à écarter est explicitement formulée : dire « chaque story doit être valorisée par les utilisateurs » serait faux. Beaucoup de projets comportent des stories que les utilisateurs ne valorisent pas. D'où la distinction, qui structure toute la section, entre **user** (celui qui utilise le logiciel) et **purchaser** (celui qui l'achète) (p. 20).

Exemple : un logiciel déployé sur 5 000 postes dans une entreprise. L'acheteur se soucie que les 5 000 machines partagent la même configuration ; d'où une story « All configuration information is read from a central location ». « Users don't care where configuration information is stored but purchasers might » (p. 21). Même logique pour une documentation conforme à un audit ISO 9001, ou un développement conforme au niveau 3 du CMM (p. 21).

Ce qu'il faut éviter, en revanche, est plus étroit : les stories **valorisées uniquement par les développeurs**. Les deux exemples donnés (p. 21) :

- « All connections to the database are through a connection pool » ;
- « All error handling and logging is done through a set of common classes ».

Cohn concède que les idées derrière ces stories sont souvent bonnes. Le problème est leur **formulation** : elles sont centrées sur la technologie et sur l'avantage pour les programmeurs, donc le client ne peut pas les prioriser intelligemment. Il faut les réécrire pour rendre le bénéfice visible (p. 21) :

- « Up to fifty users should be able to use the application with a five-user database license » ;
- « All errors are presented to the user and logged in a consistent manner ».

Le principe se généralise : de même qu'on tient les hypothèses d'**interface** hors des stories, on tient les hypothèses de **technologie** hors des stories — les réécritures ci-dessus ont précisément retiré le pool de connexions implicite et la fabrique de classes d'erreur (p. 22).

Le moyen le plus sûr d'obtenir cette valeur est que **le client écrive les stories**. Cohn note une résistance initiale fréquente, et en donne la cause : les développeurs ont appris aux clients à considérer tout ce qu'ils écrivent comme opposable plus tard (« Well, the requirements document didn't say that… »). La plupart se mettent à écrire d'eux-mêmes une fois acquis le principe que la carte est un rappel de conversation, non un engagement formel ni une description définitive (p. 22).

## Estimatable

Les développeurs doivent pouvoir estimer — ou au moins deviner — la taille d'une story ou le temps nécessaire pour en faire du code qui marche (p. 22). Trois causes fréquentes de non-estimabilité, traitées dans l'ordre :

**1. Manque de connaissance du domaine.** Si les développeurs ne comprennent pas la story telle qu'écrite, ils doivent en parler au client qui l'a écrite. Il n'est pas nécessaire de comprendre tous les détails, mais il faut une compréhension générale (p. 22).

L'encadré du livre donne l'exemple d'un site de soins de longue durée pour maladies chroniques. La cliente, infirmière hautement qualifiée, écrit : « New users are given a diabetic screening. » Les développeurs ne savent pas ce que cela couvre — cela peut aller d'un simple questionnaire web à l'envoi d'un kit de dépistage à domicile, comme cela se faisait pour le produit destiné aux patients asthmatiques. La conversation révèle qu'elle pensait à un formulaire web avec une poignée de questions (p. 23).

**2. Manque de connaissance technique.** Exemple vécu : une équipe Java doit fournir une interface CORBA, personne ne l'a jamais fait, aucune estimation n'est possible. La solution est le **SPIKE** au sens d'Extreme Programming : une brève expérimentation pour apprendre sur une zone de l'application, juste assez pour pouvoir estimer. Le spike reçoit toujours une durée maximale définie — un **TIMEBOX** — ce qui rend le spike lui-même estimable. « In this way an unestimatable story turns into two stories: a quick spike to gather information and then a story to do the real work » (p. 22-23).

**3. Story trop grande.** « A Job Seeker can find a job » est trop gros pour BigMoneyJobs ; il faut le désagréger en stories constituantes (p. 23).

Nuance importante : même trop gros pour être estimés de façon fiable, les epics sont parfois utiles **comme placeholders**, pour ne pas oublier de grandes parties du système à discuter. Si l'on choisit consciemment de survoler temporairement de grandes zones, on écrit un ou deux epics qui les couvrent, et on leur donne « a large, pulled-from-thin-air estimate » — une estimation tirée du chapeau, assumée comme telle (p. 23).

## Small

L'image est celle de Boucles d'or : trop grande, trop petite, ou juste bien. « Story size does matter because if stories are too large or too small you cannot use them in planning » (p. 23).

Les epics sont difficiles à manier parce qu'ils contiennent souvent plusieurs stories. Dans un système de réservation de voyage, « A user can plan a vacation » est un epic : réserver un voyage est une fonctionnalité importante, mais elle implique beaucoup de tâches. L'epic doit être découpé. Et surtout : « The ultimate determination of whether a story is appropriately sized is based on the team, its capabilities, and the technologies in use » (p. 23). Il n'y a donc pas de taille absolue — le repère d'une demi-journée à deux semaines est un ordre de grandeur, pas une norme.

### Splitting Stories

Les epics se rangent en deux catégories (p. 24) : la **COMPOUND STORY** et la **COMPLEX STORY**.

**La compound story** est un epic composé de plusieurs stories plus courtes. Exemple : « A user can post her resume » convient en planification initiale, mais la conversation révèle que cela signifie : un CV peut contenir formation, emplois antérieurs, historique de salaire, publications, présentations, service communautaire et objectif ; les utilisateurs peuvent marquer un CV inactif ; en avoir plusieurs ; les modifier ; les supprimer (p. 24).

Chacun de ces points peut devenir une story, mais l'excès inverse guette : une série de stories trop petites, par exemple (p. 24) :

- un chercheur d'emploi peut saisir une date pour chaque entrée de service communautaire ;
- … peut modifier cette date ;
- … peut saisir une plage de dates pour chaque emploi antérieur ;
- … peut modifier cette plage.

Le regroupement proposé est plus sain : créer un CV (avec tous ses composants), modifier un CV, supprimer un CV, avoir plusieurs CV, activer/désactiver un CV (p. 24-25).

Cohn souligne qu'il y a **normalement plusieurs façons** de désagréger une compound story, et il en montre deux, ce qui est le point de méthode :

- **par opération** — créer / modifier / supprimer. C'est le découpage le plus courant, et il fonctionne si la story de création reste assez petite pour être laissée entière (p. 25).
- **par frontière de données** — chaque composant du CV étant ajouté et modifié individuellement : formation, historique d'emploi, historique de salaire, publications, présentations, service communautaire, objectif (p. 25).

Le choix entre les deux dépend de la taille obtenue, pas d'une préférence abstraite.

**La complex story** est une story intrinsèquement grande qui ne se décompose pas facilement en stories constituantes. Le remède dépend de la cause : si la complexité vient de l'**incertitude**, on scinde en une story d'investigation et une story de réalisation. Exemple : « A company can pay for a job posting with a credit card », alors qu'aucun développeur n'a jamais fait de traitement de carte. Découpage (p. 25) :

- enquêter sur le traitement des cartes de crédit sur le web ;
- un utilisateur peut payer par carte.

La première envoie un ou plusieurs développeurs en spike. « When complex stories are split in this way, always define a timebox around the investigative story, or spike » (p. 25) — même si la story ne peut pas être estimée avec une précision raisonnable, on peut toujours borner le temps maximal passé à apprendre.

Second cas de complex story : les algorithmes nouveaux ou étendus. Une équipe d'une société de biotechnologie devait ajouter des extensions inédites à une approche statistique standard, l'**expectation maximization**. La story fut réécrite en deux : rechercher et déterminer la faisabilité de l'extension ; puis ajouter la fonctionnalité au produit. Cohn note l'asymétrie : dans ce genre de cas, « it is difficult to estimate how long the research story will take » (p. 26).

Un encadré ajoute un conseil de séquencement : mettre la story d'investigation dans une itération et les autres dans une ou plusieurs itérations suivantes. Normalement, seule l'investigation est estimable ; la mettre dans la même itération que les stories non estimables accroît anormalement l'incertitude sur ce qui sera accompli (p. 26).

Le **bénéfice clé** de cette séparation est de nature politique, pas technique : elle permet au client de prioriser la recherche **séparément** de la fonctionnalité. Avec une seule story complexe et son estimation, le client risque de croire que la fonctionnalité sera livrée dans ce délai. Avec deux stories, il doit choisir entre une story d'investigation qui n'apporte aucune fonctionnalité cette itération, et une autre story qui en apporte (p. 26). Le découpage rend le compromis visible.

### Combining Stories

Symétriquement, certaines stories sont trop petites. Le symptôme est donné du point de vue du développeur : « a story that the developer says she doesn't want to write down or estimate because doing that may take longer than making the change » (p. 26). Les rapports de bug et les changements d'interface en sont les exemples typiques.

L'approche, courante chez les équipes XP : **combiner** ces micro-stories en une story plus grande représentant d'une demi-journée à plusieurs jours de travail, lui donner un nom, puis la planifier et la traiter comme n'importe quelle autre (p. 26). Sur papier, on agrafe les cartes sous une carte de couverture : cinq bugs et une demande de changement de couleurs sur l'écran de recherche deviennent une seule story, estimée globalement (p. 26-27).

## Testable

> « Stories must be written so as to be testable. Successfully passing its tests proves that a story has been successfully developed. » (p. 27)

L'argument est un argument de terminaison : si la story n'est pas testable, comment les développeurs savent-ils qu'ils ont fini ?

Les stories non testables apparaissent typiquement sur les **exigences non fonctionnelles** — celles qui portent sur le logiciel sans porter directement sur sa fonctionnalité. Deux exemples (p. 27) :

- « A user must find the software easy to use » ;
- « A user must never have to wait long for any screen to appear ».

Aucune des deux n'est testable en l'état.

La règle générale : **automatiser autant que possible** — « strive for 99% automation, not 10% » — et toujours automatiser plus qu'on ne le croit pouvoir. Justification : en développement incrémental, les choses changent vite et du code qui marchait hier peut cesser de marcher aujourd'hui ; on veut des tests automatiques qui le détectent au plus tôt (p. 27-28).

Une petite catégorie de tests ne peut réalistement pas être automatisée. Exemple : « A novice user is able to complete common workflows without training. » La story **est** testable, mais le test demande qu'un expert en facteurs humains conçoive une observation d'un échantillon aléatoire d'utilisateurs novices représentatifs. C'est coûteux et long, mais légitime pour certains produits (p. 28). La distinction à garder : **testable** n'égale pas **automatisable**.

Le contre-exemple de la latence est analysé mot par mot. « A user never has to wait long » échoue pour deux raisons : le mot « never » et l'absence de définition de « wait long ». Démontrer qu'une chose n'arrive **jamais** est impossible ; démontrer qu'elle arrive **rarement** est accessible. Réécriture proposée : « New screens appear within two seconds in 95% of all cases » — et, mieux encore, un test automatique peut le vérifier (p. 28). Le passage d'une intention à un critère est un passage de « jamais » à un pourcentage et une durée.

## Résumé et responsabilités (p. 28)

Le résumé du chapitre :

- idéalement les stories sont indépendantes, développables dans n'importe quel ordre ;
- les détails se négocient entre utilisateur et développeurs ;
- la valeur pour l'utilisateur ou le client doit être claire — le meilleur moyen étant que le client écrive ;
- les annotations sont permises, mais trop de détail obscurcit le sens et suggère qu'aucune conversation n'est nécessaire ;
- l'un des meilleurs types d'annotation est le cas de test ;
- les stories compound et complex trop grandes se découpent ;
- les stories trop petites se combinent ;
- les stories doivent être testables.

Cohn termine par une répartition explicite des responsabilités, formulée à la deuxième personne. **Développeurs** : aider le client à écrire des stories qui sont des **promesses de conversation** plutôt que des spécifications détaillées, qui ont de la valeur pour les utilisateurs ou le client, qui sont indépendantes, testables et correctement dimensionnées. Et : si la tentation vient de demander une story sur l'usage d'une technologie ou d'une brique d'infrastructure, il faut décrire le **besoin** en termes de valeur pour l'utilisateur ou le client (p. 28).

**Client** : écrire des stories qui sont des promesses de conversation, valorisables, indépendantes, testables et correctement dimensionnées (p. 28). La symétrie des deux listes est volontaire : les six critères INVEST sont une responsabilité partagée, pas un contrôle qualité exercé par un seul camp.

Les questions de fin de chapitre (p. 29) demandent de juger cinq stories — dont « A user can quickly master the system » (non testable), « A user can add, edit and delete multiple resumes » (probablement trop grosse) et « All runtime errors are logged in a consistent manner » (valorisable par l'acheteur, pas par l'utilisateur) — puis de découper l'epic « A user can make and change automated job search agents ».
---

## Ce que le livre affirme sans le prouver

Cette section isole les affirmations qui portent le raisonnement mais reposent sur l'expérience d'auteur, l'anecdote ou la conviction, sans donnée à l'appui dans ces deux chapitres.

1. **La causalité « conversation plutôt que document → meilleures décisions ».** Cohn affirme que les décisions importantes ne sont plus enfouies dans des documents illisibles (p. 14), mais ne mesure ni la fréquence de lecture des documents, ni la qualité des décisions prises en conversation. L'exemple de la phrase ambiguë sur l'adresse et le téléphone prouve qu'un document peut être ambigu ; il ne prouve pas que la conversation produise moins d'ambiguïté.

2. **Le repère d'une demi-journée à deux semaines.** Avancé comme « a good starting point » (p. 6), puis immédiatement relativisé par « the ultimate determination … is based on the team, its capabilities, and the technologies in use » (p. 23). Aucune donnée n'établit que cette fourchette optimise quoi que ce soit ; c'est une convention de travail.

3. **« 99 % d'automatisation, pas 10 % »** (p. 27). Chiffre d'intention, présenté sans justification ni définition du dénominateur. Il fonctionne comme un slogan directionnel, pas comme un objectif mesuré.

4. **La supériorité de la vélocité réelle sur la vélocité estimée.** Affirmé comme un apprentissage (« as iterations are completed, we learn the development team's actual velocity », p. 10) ; le livre ne traite pas ici les cas où la vélocité elle-même dérive pour des raisons externes, ni la manipulation de la vélocité comme indicateur.

5. **L'absence de dépendances comme idéal atteignable.** Le chapitre concède aussitôt que ce n'est pas toujours possible et fournit des contournements (fusion, autre découpage, double estimation). La formulation « Ideally, stories are independent » (p. 28) est honnête, mais le bénéfice réel d'un découpage indépendant n'est jamais quantifié.

6. **Le lien entre valeur affichée et priorisation juste.** L'affirmation que réécrire une story technique en bénéfice visible « will allow the customer to intelligently prioritize » (p. 21) suppose un client capable d'arbitrer sur cette base. Aucun contre-exemple de client incapable de le faire n'est examiné dans ces chapitres.

7. **Le coût de la conversation.** Les bénéfices sont détaillés ; le coût (temps de client disponible, disponibilité continue, coût des allers-retours) n'est traité nulle part dans ces trente pages. L'équipe cliente est décrite comme un idéal (« This is almost always too much to hope for », p. 8) sans analyse de ce qui se passe quand elle n'existe pas.

8. **L'effet des cartes sur le comportement.** Cohn observe que les clients résistent puis se mettent à écrire (p. 22) : c'est une généralisation d'expérience, sans échantillon ni condition de réfutation.

9. **Les tableaux de planification.** Les tableaux 1.1 à 1.3 illustrent une arithmétique cohérente, mais le lecteur doit noter que l'exemple est **construit** pour fonctionner : une vélocité de treize, des tailles choisies, un découpage qui tombe juste. Cela démontre la mécanique, pas la fréquence des cas favorables.

10. **Le vocabulaire « promesse de conversation ».** Belle formule, jamais définie opérationnellement : rien ne dit ce qui distingue une promesse tenue d'une promesse vague.

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

### Ce qu'un agent peut conclure

- **Écrire une story, ce n'est pas écrire une spécification.** Si la consigne demande de tout spécifier d'avance, elle contredit la méthode : le détail doit rester différé jusqu'au moment où il devient utile, et les décisions déjà prises migrent vers les tests (p. 7, p. 20).
- **Un énoncé technique n'est pas disqualifié par sa technicité, mais par l'absence de valeur identifiable.** « Le logiciel sera écrit en C++ » est une bonne story si l'utilisateur est un programmeur consommant une API (p. 5). Le test opérationnel est : qui valorise cela, et peut-il le prioriser ?
- **Les six critères INVEST sont des tests de recevabilité, pas des cases à cocher.** Chacun admet une exception documentée dans le livre : la dépendance se contourne par fusion, redécoupage ou double estimation (p. 18) ; le détail déjà connu s'annote (p. 18-19) ; la non-estimabilité se traite par spike timeboxé (p. 22-23) ; la taille se corrige dans les deux sens (p. 24-26) ; la non-automatisabilité n'empêche pas la testabilité (p. 28).
- **La taille est un instrument de planification, pas une propriété intrinsèque.** Découper sert à faire entrer une story dans une itération (p. 12) ; combiner sert à éviter que l'écriture coûte plus que le changement (p. 26-27). Un agent qui découpe doit donc savoir **pourquoi** il découpe : par opération, par frontière de données, ou en investigation + réalisation (p. 25).
- **Une story sans test n'a pas de critère de fin.** Le livre est net : les tests sont l'un des trois aspects, et les accords sont documentés par les tests, pas par la carte (p. 4, p. 7). Un agent qui produit une story sans acceptance tests produit un tiers de story.
- **Le découpage d'une story complexe est aussi un acte de priorisation.** Séparer l'investigation de la réalisation rend visible le fait qu'une itération peut n'apporter aucune fonctionnalité (p. 26). C'est une information pour le client, pas une perte.

### Ce qu'un agent ne peut pas conclure

- **Il ne peut pas décider seul de la valeur.** Le livre attribue l'écriture et la priorisation à l'équipe cliente (p. 8-9, p. 28). Un agent peut proposer une reformulation orientée valeur, pas arbitrer entre deux valeurs concurrentes.
- **Il ne peut pas transformer INVEST en score.** Aucun des six critères n'a de métrique dans le livre : ni seuil de dépendance, ni plafond de points, ni pourcentage d'automatisation vérifiable. Noter « 4/6 INVEST » serait une invention.
- **Il ne peut pas déduire la bonne taille d'une story du seul énoncé.** « Appropriately sized » dépend de l'équipe, de ses compétences et des technologies (p. 23) — trois variables que l'agent ne connaît pas en général.
- **Il ne peut pas remplacer la conversation par une annotation plus riche.** Le livre désigne explicitement le détail excessif comme un producteur de fausse précision et un obstacle à la conversation (p. 19-20). Un agent qui « complète » une story pour la rendre autosuffisante va contre le texte.
- **Il ne peut pas conclure qu'une story non automatisable est une mauvaise story.** Le test d'utilisabilité par observation reste valide (p. 28) ; la conclusion correcte est « coûteux », pas « interdit ».
- **Il ne peut pas généraliser les exemples.** BigMoneyJobs, le site de soins chroniques, l'interface CORBA, l'expectation maximization en biotech : quatre contextes, aucun échantillon. Ces cas montrent que la méthode **s'applique**, pas qu'elle **réussit**.
- **Il ne peut pas tirer de ces deux chapitres une méthode complète.** Les chapitres 3 à 7 (user role modeling, acceptance testing, estimation, guidelines) et 9-10 (planification) sont annoncés à plusieurs reprises et absents d'ici ; les chapitres 13 et 15 sont également renvoyés. Toute synthèse qui prétendrait clore le sujet à partir de ces trente pages dépasserait la source.
