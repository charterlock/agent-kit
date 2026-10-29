# Exemple fil rouge, première partie — chapitres 9-13

Ce digest suit l'exemple fil rouge de *Growing Object-Oriented Software, Guided by Tests* des chapitres 9 à 13 : la commande, le WALKING SKELETON, le premier test d'acceptation, l'arrivée du marché et le premier enchérisseur. Pagination : page imprimée = page PDF − 25. Les listings Java sont dégradés à l'extraction, donc on décrit la séquence des décisions plutôt que le code ; les figures sont également absentes de l'extraction, seules leurs légendes subsistent — signalé au fil du texte par `[contenu manquant]`.

## 9. La commande — pp. 75-81

### Le problème commercial

L'équipe travaille pour Markup and Gouge, société qui achète des antiquités sur le marché professionnel. Ses acheteurs passent leur temps à surveiller manuellement les enchères en ligne chez Southabee's et ont raté des pièces faute de réactivité. La direction commande donc un **Auction Sniper** : une application qui surveille les enchères et enchérit automatiquement « slightly higher whenever the price changes, until it reaches a stop-price or the auction closes » (p. 75).

Avant de discuter fonctionnalités, l'équipe fixe un vocabulaire avec le groupe d'acheteurs — Item, Bidder, Bid, Current price, Stop price, Auction, Auction house (p. 75). Le livre présente cela comme une clarification pour « avoid confusion » (p. 75), pas comme une cérémonie de modélisation : c'est le premier acte de langage du projet, et il servira directement à nommer les tests.

La liste de besoins est longue (enchérir sur des groupes d'articles liés, par exemple). Elle est irréalisable dans un délai utile, donc les acheteurs acceptent une version de base d'abord (p. 76). Deux simplifications de périmètre sont actées : dans le système en ligne il y a une enchère par article, donc l'identifiant d'article sert à désigner l'enchère ; et le Sniper ne gère ni paiement ni livraison, d'autres systèmes s'en chargent (p. 76).

La cible technique est posée tôt : application Java Swing, sur poste de travail, plusieurs articles à la fois, affichant identifiant, stop price, prix courant et statut ; les valeurs changent à l'arrivée d'événements de la maison de ventes (p. 76). Une maquette grossière d'interface existe (Figure 9.1, `[contenu manquant]`), assumée incomplète : « close enough to get us started » (p. 76).

### Le protocole, découvert à l'extérieur

En parallèle, les techniciens de Southabee's fournissent un document décrivant leur protocole, qui repose sur XMPP (Jabber) (pp. 76-77). Le livre interrompt le récit pour expliquer XMPP : flux d'éléments XML, architecture décentralisée client/serveur, JID, ressources et priorités (p. 77). Ce n'est pas de la culture générale : c'est la matière première des contraintes que le code devra absorber.

Le protocole lui-même est minuscule (p. 78) :

- commandes du bidder : **Join** (l'expéditeur identifie le bidder, le nom de session identifie l'article) et **Bid** (un prix) ;
- événements de l'enchère : **Price** (prix accepté, incrément minimal, nom du bidder) et **Close** (l'enchère est finie, le dernier prix gagne).

Les messages tiennent sur une ligne en paires clé/valeur, préfixés par une version de protocole (`SOLVersion: 1.1; ...`), et l'identifiant d'article devient un nom de login (`auction-12793`) (p. 79). Une machine à états minimale est dégagée : rejoindre, quelques tours d'enchères, clôture, gagné ou perdu (Figure 9.3, `[contenu manquant]`, p. 78). Le stop price est volontairement laissé de côté « to keep things simple ; it'll turn up in Chapter 18 » (p. 79).

### Découper en incréments

Le chapitre nomme alors la compétence centrale : « A critical technique with incremental development is learning how to slice up the functionality so that it can be built a little at a time » (p. 79). Critère double : chaque tranche doit être assez significative et concrète pour qu'on sache quand elle est finie, et assez petite pour porter sur un seul concept et être atteignable vite. Le découpage sert aussi à gérer le risque : retours concrets réguliers, plan ajustable à mesure que l'équipe apprend le domaine et les technologies (p. 79).

La première tranche est le WALKING SKELETON, qui « will cut a minimum path through Swing, XMPP, and our application ; it's just enough to show that we can plug these components together » (p. 79). La séquence retenue (p. 80) :

1. article unique : rejoindre, perdre sans enchérir — c'est le sujet du chapitre 10 ;
2. article unique : rejoindre, enchérir et perdre ;
3. article unique : rejoindre, enchérir et gagner ;
4. afficher le détail des prix ;
5. plusieurs articles ;
6. ajouter des articles via l'interface ;
7. arrêter d'enchérir au stop price.

L'ordre n'est pas dicté par la technique mais par les acheteurs : ils priorisent l'interface avant le stop price, à la fois pour se sentir à l'aise avec l'application et parce qu'il n'y aura pas de moyen simple d'ajouter plusieurs articles avec leur stop price respectif sans interface (p. 80). Le plan est recopié sur une fiche bristol (Figure 9.4, `[contenu manquant]`) et reste explicitement provisoire : « We don't know if this is exactly the order of steps we'll take » (p. 81).

### Ce que le livre concède d'emblée

Une section entière, « This Isn't Real » (p. 81), désamorce les objections : l'architecture n'est pas réaliste (XMPP n'est « neither reliable nor secure », donc inadapté aux transactions), la planification n'est pas de la planification agile (une seule liste de tâches, pas de release plan), et le design d'usage n'est pas réaliste. Le livre revendique que les techniques décrites tiennent quel que soit le socle, et note au passage que des systèmes majeurs ont été bâtis sur un protocole aussi inapproprié que HTTP (p. 81). C'est une concession honnête, et elle borne ce que l'exemple peut prouver.

## 10. Le WALKING SKELETON — pp. 83-88

### On ne commence pas par un test unitaire

Le chapitre s'ouvre sur une question et sa réponse sèche : peut-on enfin écrire le premier test unitaire ? « Not yet. » (p. 83). La première tâche est de créer le WALKING SKELETON, dont le but est de comprendre les exigences assez bien pour proposer et valider une structure d'ensemble, de cartographier le terrain, et de rendre les décisions testables pour pouvoir les changer avec confiance plus tard (p. 83).

Le livre prévient que cela coûte « a surprising amount of effort », pour deux raisons distinctes (p. 83) : décider quoi faire fait remonter toutes sortes de questions sur l'application et sa place dans le monde ; et l'automatisation de la construction, du packaging et du déploiement vers un environnement proche de la production fait remonter des questions techniques et organisationnelles.

C'est l'**ITERATION ZERO** : une étape initiale d'analyse et de mise en place, time-boxée, avant le développement fonctionnel, dont la tâche importante est « to use the walking skeleton to test-drive the initial architecture » (p. 83). Et la règle tient quand même : « Of course, we start our walking skeleton by writing a test » (p. 83).

### Le premier test d'acceptation

Le squelette doit couvrir les trois composants : interface, composant de sniping, communication avec un serveur d'enchères. La tranche la plus fine imaginable, première de la liste, est : rejoindre une enchère puis attendre sa clôture. Pas encore de bid : on veut seulement savoir que les deux côtés communiquent et qu'on peut tester le système de l'extérieur, via l'interface du client et en injectant des événements « as if from the external auction server » (p. 84).

La méthode de travail est nommée : écrire le test comme si l'implémentation existait déjà, puis combler — « programming by wishful thinking » [Abelson96] (p. 84). Justification : partir du test concentre sur ce que le système doit faire plutôt que sur la complexité de le faire, et on construit l'infrastructure pour tester comme on veut tester, au lieu d'écrire les tests pour s'adapter à l'infrastructure existante (p. 84).

Le scénario, en cinq étapes (p. 84) : une enchère vend un article ; un Sniper commence à enchérir ; l'enchère reçoit une demande Join ; l'enchère annonce Closed ; le Sniper affiche qu'il a perdu. C'est une transition de la machine à états (Figure 10.1, `[contenu manquant]`).

Le test d'acceptation porte un nom parlant, `AuctionSniperEndToEndTest`, et s'appuie sur deux auxiliaires : un `FakeAuctionServer("item-54321")` et un `ApplicationRunner` (p. 85). Le corps du test se lit comme le scénario : `startSellingItem()`, `startBiddingIn(auction)`, `hasReceivedJoinRequestFromSniper()`, `announceClosed()`, `showsSniperHasLostAuction()`, avec deux `@After` pour arrêter l'enchère et l'application.

Deux conventions de nommage sont posées, et elles portent du sens : les méthodes qui provoquent un événement sont à l'impératif (`startBiddingIn`), celles qui constatent sont à l'indicatif (`showsSniperHasLostAuction`), la seconde levant une exception si l'état attendu n'est pas affiché (p. 86 et note 1). Détail d'architecture déjà inscrit dans le test : `FakeAuctionServer` est lié à un article donné, ce qui reflète la maison de ventes hébergeant plusieurs enchères vendant chacune un article (p. 86).

### Une seule langue à la fois

Section courte mais décisive, « One Domain at a Time » (p. 86) : le test parle enchères et Snipers, jamais couches de messagerie ni composants d'interface, qui sont « all incidental detail here ». Garder la langue cohérente aide à voir ce qui est significatif, et protège le test quand l'implémentation change inévitablement. C'est l'énoncé le plus clair du principe : le test d'acceptation décrit le métier, pas la plomberie.

### Les choix d'infrastructure

Pour faire passer ce test, il faut trouver ou écrire quatre choses (p. 86) : un broker XMPP, une fausse maison de ventes parlant XMPP, un framework de test d'interface, et un harnais capable de supporter une architecture multithread et asynchrone — plus la mise sous gestion de versions et une chaîne build/deploy/test automatisée. Le livre assume le contraste : comparé au test unitaire d'une classe, « there is a lot to do—but it's essential » (p. 86), et l'écriture du test force déjà des décisions structurelles comme le packaging et le déploiement.

Choix retenus : Openfire comme broker et Smack comme bibliothèque cliente ; WindowLicker pour tester Swing, parce qu'il gère l'asynchronisme (pp. 86-87). La raison du choix de WindowLicker est explicite : Swing et la messagerie sont tous deux asynchrones et événementiels, et le framework doit composer avec.

### Ce que le bout-en-bout impose

« End-to-End Testing » (p. 87) énonce la différence avec le test unitaire : le test tourne en parallèle de l'application et ne sait pas quand elle est prête, alors qu'un test unitaire pilote un objet dans le même thread et peut affirmer directement sur son état. Un test de bout en bout ne peut pas regarder à l'intérieur : il doit attendre un effet visible (changement d'interface, ligne de log), typiquement en interrogeant périodiquement et en échouant au-delà d'un délai. Complexité supplémentaire : l'application doit rester stable assez longtemps après l'événement déclencheur pour que le test attrape le résultat ; une valeur qui ne fait que clignoter serait trop peu fiable. D'où la technique : piloter l'application et dérouler le scénario pas à pas, en attendant la réussite d'une assertion avant d'envoyer l'événement suivant (p. 87).

Conséquence assumée : ces tests sont plus lents et plus fragiles (« perhaps the test network is just busy today »), leurs échecs peuvent demander interprétation, et le livre rapporte des équipes où un test lié au timing doit échouer plusieurs fois de suite avant d'être signalé — à l'opposé des tests unitaires, qui doivent tous passer à chaque fois (p. 87).

### L'incertitude exposée tout de suite

« Ready to Start » (p. 88) reconnaît que ce premier test n'est pas réellement de bout en bout, puisqu'il n'inclut pas le vrai service d'enchères, indisponible. La formulation mérite d'être retenue : « An important part of the test-driven development skills is judging where to set the boundaries of what to test and how to eventually cover everything » (p. 88). Le faux serveur est bâti sur la documentation de Southabee's, laquelle « might or might not be correct ».

La réponse n'est pas de nier le risque mais de l'inscrire : le risque est noté dans le plan et un créneau est prévu pour tester contre le vrai serveur dès qu'il y aura assez de fonctionnalité pour boucler une transaction significative — « even if we end up buying a hideous (but cheap) pair of candlesticks in a real auction » (p. 88). Justification économique : plus la divergence est trouvée tôt, moins il y a de code fondé sur le malentendu et plus il reste de temps pour corriger. C'est le point où l'exemple expose son incertitude au lieu de la masquer.

## 11. Faire passer le premier test — pp. 89-103

### Le banc de test

Le script de test démarre Openfire, crée les comptes du Sniper et de l'enchère, puis lance les tests ; chaque test démarre une instance de l'application et une du faux serveur, qui communiquent via le serveur (p. 89). Réglages locaux : Openfire 3.6, comptes `sniper/sniper` et `auction-item-54321/auction` (plus un second article), pas de messages hors ligne donc pas d'état persistant, « System Name » à `localhost`, et politique de ressource « Never kick » (p. 89). Ce dernier réglage est un détail de configuration qui deviendra un personnage du chapitre 12.

Deux composants à écrire : `ApplicationRunner` et `FakeAuctionServer` (p. 89).

`ApplicationRunner` enveloppe la gestion de l'application Swing et la communication avec elle : il la lance comme depuis la ligne de commande, garde une référence à sa fenêtre principale pour interroger l'état et pour l'arrêter (p. 90). WindowLicker fournit le gros du travail via la notion de `ComponentDriver` : un objet qui manipule une fonctionnalité de l'interface et qui échoue par timeout s'il ne trouve pas le composant. Ici, on cherche une étiquette affichant une chaîne donnée.

Les détails du runner sont des décisions et pas seulement de la mécanique (p. 91) :

- l'application est appelée par son `main()`, pour vérifier que les pièces sont correctement assemblées, avec la convention d'une classe `Main` dans le paquet racine ;
- WindowLicker ne pilote que des composants du même JVM, donc le Sniper tourne dans un nouveau thread — « Ideally, the test would start the Sniper in a new process, but that would be much harder to test ; we think this is a reasonable compromise » (p. 91) ;
- un seul article à ce stade, l'identifiant est passé à `main()` ;
- les exceptions de `main()` sont simplement imprimées, en attendant mieux ;
- le timeout est abaissé à une seconde pour ne pas ralentir les échecs ;
- on attend le statut `Joining` avant de continuer, ce qui prouve que l'application a tenté de se connecter ;
- `dispose()` en fin de test pour que la fenêtre ne soit pas ramassée par un autre test.

`AuctionSniperDriver` étend `JFrameDriver` avec un `GesturePerformer`, une recherche de fenêtre de premier niveau nommée et affichée, et un `AWTEventQueueProber` à 100 ms (p. 91). La mécanique importe moins que le contrat : si la fonctionnalité attendue n'est pas trouvée, le test échoue.

`FakeAuctionServer` a trois responsabilités (p. 92) : se connecter au broker et accepter la demande de Join ; recevoir les messages du Sniper ou échouer si rien n'arrive dans le délai ; permettre au test de renvoyer des messages conformes au protocole. Smack étant événementiel, il faut écouter à deux niveaux : les événements de chat (quelqu'un rejoint) et les événements dans le chat (message reçu).

L'implémentation minimale assume d'être minimale (p. 93) : une seule variable pour le chat courant, là où un vrai serveur gérerait un chat par bidder — « this is a fake ; its only purpose is to support the test, so it only needs one chat ». Un `SingleMessageListener` encapsule une file bloquante à un élément ; `receivesAMessage()` attend cinq secondes puis échoue. `hasReceivedJoinRequestFromSniper()` se contente de vérifier qu'un message est arrivé, puisque le Sniper n'envoie que des Join pour l'instant ; `announceClosed()` envoie d'abord un message vide, faute d'événement à représenter (pp. 93-94).

Le broker, lui, ne demande aucun code : une instance d'Openfire en local, avec des logins correspondant aux identifiants d'articles utilisés par les tests (p. 95).

### L'aveu de compromis

« A Working Compromise » (p. 95) : l'équipe triche un peu pour avancer. Chaque développeur doit avoir son environnement pour ne pas gêner les autres — le livre cite des équipes qui se sont compliqué la vie en refusant une base de données par développeur. Mais dans une organisation professionnelle, on attendrait au moins un banc de test représentant l'environnement de production, avec répartition des traitements sur le réseau et un cycle de build qui l'utilise (p. 95). Le local n'est donc pas le modèle réduit du réel ; c'est un pis-aller reconnu.

### La discipline des petits pas

Avant de coder, la build : un script ant, et surtout « a single command that reliably compiles, builds, deploys, and tests the application », exécutée en boucle ; on ne commence à coder qu'une fois build et tests automatisés opérationnels (p. 95).

Puis vient la confession méthodologique : au début, la technique a paru trop méticuleuse (« Just write the code, we know what to do! ») ; avec le recul, elle ne prend pas plus de temps et rend le progrès beaucoup plus prévisible, parce que se concentrer sur un aspect à la fois garantit qu'on le comprend — « as a rule, when we get something working, it stays working » (p. 95). Certains pas s'expliquent plus longtemps qu'ils ne se codent.

### Quatre échecs, quatre ajouts

Le chapitre déroule ensuite quatre cycles, chacun avec son message d'échec et son implémentation minimale. C'est la partie la plus utile pour comprendre le rythme.

**1. Pas de fenêtre.** Le test ne trouve aucun composant nommé « Auction Sniper Main » ; l'échec survient dans le `@After` qui arrête l'application, avant même le corps du test (p. 96). WindowLicker est bavard et lisible : il dit ce qu'il cherchait, ce qu'il a trouvé, et d'où vient l'appel. Ajout : une classe `MainWindow` étendant `JFrame`, appelée depuis `main()`, avec le bon nom. L'implémentation est qualifiée de « a little messy » parce que Swing impose de créer l'interface sur son thread de dispatch, et le code complique un peu pour garder la référence à la fenêtre (pp. 96-97). Bénéfice : « our harness is working, which is one less thing to worry about » (p. 97).

**2. Pas d'état affiché.** La fenêtre existe, mais pas l'étiquette « sniper status » attendue en `Joining` (p. 97). Ajout : une étiquette dans `MainWindow`, nommée, initialisée à `Joining`, avec `pack()` (p. 98).

**3. Pas de Join.** L'interface fonctionne mais l'enchère ne reçoit rien : `Expected: is not null / got: null`, message « a bit cryptic », mais la pile d'appels nomme le problème (p. 98). Ajout : une connexion XMPP dans `Main`, la lecture des arguments (hôte, utilisateur, mot de passe, article), la construction de l'identifiant d'enchère, la création d'un chat avec un `MessageListener` vide et l'envoi d'un message vide (pp. 99-100). Le livre associe à ce pas deux remarques : la connexion est tenue hors de l'`invokeAndWait()` qui crée la fenêtre, pour laisser l'interface se stabiliser ; et assumer un code franchement naïf est parfois rentable — « we've often found it worth writing a small amount of ugly code and seeing how it falls out. It helps us to test our ideas before we've gone too far, and sometimes the results can be surprising. The important point is to make sure we don't leave it ugly » (p. 100).

**4. Pas de Lost.** L'étiquette affiche toujours `Joining` alors que l'enchère a annoncé la clôture (p. 100). Ajout : un vrai `MessageListener` qui met à jour le statut via `invokeLater()` pour ne pas bloquer Smack, et renommage de `connect()` en `connection()` pour la lisibilité (p. 100). Le test passe.

### L'astuce du chat retenu

Interlude utile, « Why the Chat Field? » (p. 101) : le chat créé est stocké dans un champ nommé `notToBeGCd`. La documentation de `ChatManager` est citée : le gestionnaire garde des références à tous les chats courants mais n'en détient aucune lui-même, il faut donc conserver la référence. Sans cela, le ramasse-miettes peut collecter le chat et Smack remettra le message à un nouveau chat. Le nom du champ est volontairement maladroit « to highlight in the code why we're doing it », avec l'aveu qu'une meilleure solution viendra (p. 101). C'est un exemple rare où un détail de bibliothèque est rendu visible dans le code plutôt que caché.

### Le minimum nécessaire

La conclusion du chapitre (p. 102) est une leçon de dosage : Steve était décrit dans un bulletin scolaire comme « a fine judge of the necessary minimum », compétence qu'il retrouve dans l'écriture de logiciel pendant l'iteration zero. Le point n'est pas de livrer peu, mais de valider la structure initiale du système de bout en bout — déploiement compris — pour prouver que les paquets, bibliothèques et outils choisis fonctionnent réellement. D'où l'urgence de réduire la fonctionnalité au minimum suffisant pour tester les hypothèses, et l'absence de contenu dans les messages du Sniper : remplir les messages aurait été une diversion. Le design détaillé du code est volontairement négligé à ce stade : « that effort will come soon enough » (p. 102).

Le livre précise aussi ce qu'il coupe : les diversions, les lectures de documentation et de listes de discussion, et les débats sur la finalité du projet. L'iteration zero fait remonter des questions de charte projet, et les commanditaires doivent s'attendre à des questions profondes sur le but (p. 102). Le premier élément de la liste est coché (Figure 11.5, `[contenu manquant]`).

## 12. Se préparer à enchérir — pp. 105-121

### Le test suivant

« An Introduction to the Market » (p. 105) rappelle le cœur du comportement : enchérir plus haut quand le prix change. Deux éléments de la liste sont regroupés en une tranche cohérente : join/bid/lose, où l'enchère monte du minimum indiqué par l'enchère, et join/bid/win, où il faut distinguer qui gagne pour ne pas enchérir contre soi-même.

Le livre pose ici une hypothèse de distribution qu'il ne démontre pas : l'application ne traite que le côté client du protocole, et on s'appuie sur XMPP pour les problèmes classiques du distribué, « in particular, we expect it to ensure that messages between a bidder and an auction arrive in the same order in which they were sent » (p. 105). C'est une attente, pas une vérification.

À partir d'ici, le rôle des tests change : le premier a servi à dégager la structure ; désormais les tests d'acceptation montrent le progrès incrémental (p. 105). Principe de calibrage : « Each acceptance test we write should have just enough new requirements to force a manageable increase in functionality » (p. 106).

Le nouveau test, `sniperMakesAHigherBidButLoses`, ajoute trois étapes au scénario : l'enchère envoie un prix, on vérifie que le Sniper affiche qu'il enchérit, on vérifie que l'enchère a reçu une enchère incrémentée (p. 106). Pour le faire passer, il faudra distinguer Price et Close, afficher le prix courant, générer une enchère, et étendre le faux serveur. Le test complet enchaîne : `reportPrice(1000, 98, "other bidder")`, `hasShownSniperIsBidding()`, `hasReceivedBid(1098, SNIPER_XMPP_ID)`, `announceClosed()`, puis le statut perdu (p. 106). Le premier `hasReceivedJoinRequestFromSniper()` sert de point de synchronisation entre le Sniper et l'enchère (p. 106). La constante `SNIPER_XMPP_ID` vaut en pratique `sniper@localhost/Auction`, parce que la couche XMPP construit un nom plus long que l'identifiant de base (p. 107).

Deux simplifications sont signalées : l'argent est représenté par des entiers, « imagine that auctions are conducted in Japanese Yen » ; un vrai système aurait un type de domaine monétaire en décimal fixe, mais l'exemple privilégie la place sur la page (p. 107).

### Le faux serveur devient précis

`reportPrice()` envoie un message Price formaté. `hasReceivedBid()` est plus intéressant : plutôt que d'analyser le message entrant, le faux serveur construit le message attendu et compare des chaînes (p. 107). Le `Matcher` de Hamcrest remonte de `SingleMessageListener` vers `FakeAuctionServer` pour rendre le critère paramétrable.

Cette première version crée une asymétrie : la vérification du Join est bien plus laxiste que celle du Bid, sur le contenu comme sur l'émetteur. Le livre l'identifie et la corrige tout de suite, avec une maxime utile : « We defer a great many decisions when developing incrementally, but sometimes consistency and symmetry make more sense » (p. 108). Les formats de messages sont extraits vers `Main`, puisque le Sniper doit désormais les construire.

Détail d'ordonnancement fin : l'identifiant du Sniper est vérifié *après* le contenu du message, ce qui force le serveur à attendre l'arrivée du message — donc à avoir accepté une connexion et établi `currentChat` (p. 108). Vérifier l'identifiant d'abord ferait échouer le test prématurément.

### La duplication assumée

« Double-Entry Values » (p. 109) pose un dilemme que tout test de contrat rencontre : la même constante sert à construire le Join et à le vérifier. Avantage : pas de duplication, et le lien entre les deux côtés du système est exprimé dans le code. Risque : se tromper des deux côtés sans qu'aucun test ne détecte le contenu invalide. La question posée est la bonne — « The critical question is, what do we think we're testing? » — et la réponse est située : ici, ce sont les fonctions de communication qui importent, les messages sont assez simples pour reposer sur des constantes de chaîne, et on veut retrouver les formats via l'IDE. Le livre ajoute que d'autres développeurs pourraient conclure autrement « and be right for their project » (p. 109). Il étend d'ailleurs la question aux couches de persistance : même framework pour écrire et lire ? cache ? requêtes SQL directes pour vérifier ?

### L'échec surprise

C'est le moment le plus instructif du chapitre. En ajoutant la méthode de vérification `hasShownSniperIsBidding()`, l'équipe attend un échec sur le texte de l'étiquette et obtient autre chose : `Expected: is not null / got: null`, plus, sur la sortie d'erreur, `conflict(409)` dans `SASLAuthentication.bindResourceAndEstablishSession()` (p. 110).

Diagnostic : le second test se connecte avec le même compte et le même nom de ressource que le premier ; le serveur, configuré comme celui de Southabee's, refuse les connexions multiples, et croit la première encore ouverte. En production, cela fonctionnerait, puisque fermer l'application tuerait le processus et donc la connexion. Mais le compromis du chapitre 11 — lancer l'application dans un thread plutôt que dans un processus — « has caught us out » (p. 111). Correction : un rappel de déconnexion à la fermeture de la fenêtre (`disconnectWhenUICloses`, via un `WindowAdapter`). Le test échoue alors comme prévu : l'étiquette affiche `Lost` au lieu de `Bidding` (p. 111).

Deux leçons se superposent. La première est que le prix d'un compromis de test peut être payé plusieurs chapitres plus tard, et que le message d'échec ne désigne pas toujours la cause. La seconde est exposée dans « Infinite Attention to Detail? » (p. 112) : le conflit a été attrapé « by luck or insight », parce que la configuration du serveur ressemblait à celle du vrai. Avec l'option inverse — une nouvelle connexion éjecte l'ancienne — les tests seraient passés, avec seulement un message de conflit sur la sortie d'erreur, et le défaut serait apparu en production. D'où la position du livre : on ne peut pas couvrir toutes les options de configuration d'un système entier, « At some level we can't, and this is at the heart of what professional testers do » ; ce qu'on peut faire, c'est exercer le plus de système possible, le plus tôt possible, et de façon répétée, tout en gardant la qualité des composants et en poussant à simplifier (p. 112).

### La descente dans la boucle unitaire

« Outside-In Development » (p. 112) nomme la stratégie : partir de l'événement extérieur qui déclenche le comportement, entrer dans le code objet par objet jusqu'à un effet visible (message envoyé, ligne de log) qui prouve que le but est atteint. Le test de bout en bout donne les deux extrémités ; il reste à explorer l'espace intermédiaire. Le livre précise qu'il suit ici strictement les règles du TDD, tout en admettant que sur un vrai projet l'équipe conçoit parfois un peu plus loin pour garder une vue d'ensemble (p. 112).

Le point d'entrée est identifié : un objet qui reçoit le message brut de Smack doit le traduire en un événement d'enchère exploitable, qui déclenchera une action du Sniper et un changement d'interface (p. 112). L'objet existant est la classe anonyme `MessageListener` dans `Main`, qui « implicitly accepts a Close message (the only kind of message we have so far) » (p. 113). On veut rendre cela explicite avant d'ajouter des fonctionnalités.

Première décision : promouvoir la classe anonyme en classe de premier niveau, ce qui l'oblige à avoir un nom. Le mot « translate » du paragraphe précédent donne `AuctionMessageTranslator` (p. 113). Deuxième problème : la classe anonyme capturait le champ `ui`. La solution évidente — passer la `MainWindow` — est écartée pour deux raisons. La première est la testabilité : il faudrait interroger l'état d'un composant vivant sur le thread Swing (p. 113). La seconde est plus structurante : « such a dependency would break the 'single responsibility' principle which says that unpacking raw messages from the auction is quite enough for one class to do, without also having to know how to present the Sniper status » (p. 113). Le principe est ici un outil de découpe, pas un slogan.

Décision : le traducteur délègue le traitement d'un événement interprété à un collaborateur représenté par une interface `AuctionEventListener`, passée au constructeur. Et le livre assume l'ignorance : « We don't yet know what's in this interface and we haven't yet begun to think about its implementation. Our immediate concern is to get the message translation to work ; the rest can wait » (p. 113). C'est un point à retenir pour un agent : l'interface est découverte par le test, pas spécifiée à l'avance.

### Le premier test unitaire

On commence par l'événement le plus simple : Close n'a aucune valeur, c'est un simple déclencheur (p. 114). Le test est construit très lentement. D'abord le nom, très long et descriptif, avec la justification que JUnit sélectionne les méthodes par réflexion et qu'on n'a donc jamais à les appeler dans le code (p. 114). Le test s'appelle `notifiesAuctionClosedWhenCloseMessageReceived`.

Ensuite l'action : construire un `Message` Smack et lui donner un corps `SOLVersion: 1.1; Event: CLOSE;`, puis appeler `processMessage`. Convention de paquet : les tests vivent dans un paquet différent de celui du code testé, pour être forcé de passer par les interfaces publiques « like any other client, rather than opening up a package-scoped back door for testing », avec un bénéfice secondaire de navigation dans l'IDE (p. 114).

Puis la constante `UNUSED_CHAT = null`, avec une explication qui vaut d'être conservée : le constructeur de `Chat` est de portée paquet et exigerait une chaîne de dépendances ; on passe `null` pour satisfaire le compilateur, mais avec un nom qui dit sa signification. Et une distinction nette : « this null is not a null object [Woolf98] which may be called and will do nothing in response. This null is just a placeholder and will fail if called during the test » (p. 115).

Le squelette de `AuctionMessageTranslator` est généré depuis `MessageListener`, avec un `TODO`. Puis vient l'attente, avec JMock : un `Mockery`, un mock de `AuctionEventListener`, et l'assertion `oneOf(listener).auctionClosed()` (p. 115). Le livre désigne cette ligne comme « the most significant line in the test, our declaration of what matters about the translator's effect on its environment » (p. 116).

L'échec est explicite : `expected once, never invoked: auctionEventListener.auctionClosed()` (p. 116). Deux choses pour passer : brancher traducteur et listener, en passant le listener au constructeur — « it's simple and ensures that the translator is always set up correctly with a listener—the Java type system won't let us forget » (p. 116) — puis appeler `auctionClosed()`. Le test passe.

Le livre désarme l'objection évidente : « This might feel like cheating since we haven't actually unpacked a message. What we have done is figured out where the pieces are and got them into a test harness—and locked down one piece of functionality that should continue to work as we add more features » (p. 116). C'est une définition opérationnelle du progrès en TDD : on n'a pas parsé, mais on a fixé un contrat et une position.

### Le cadre de test comme structure

« Simplified Test Setup » (p. 117) explique le choix de déclarer tous les champs du test `final` et de les initialiser à la construction : JUnit crée une nouvelle instance par méthode de test, donc les champs sont recréés à chaque fois, et cette contrainte « flushes out any circular dependencies ». L'image proposée est celle d'un treillis d'objets qui sert de cadre au test. Les exceptions attirent l'attention sur une éventuelle boucle de dépendances ; le livre note que NUnit, qui réutilise l'instance, imposerait de renouveler explicitement les valeurs et objets de support (p. 117).

### Refermer la boucle sur l'interface

Le traducteur est réintégré dans l'application : `Main` implémente `AuctionEventListener`, la logique de statut migre dans `auctionClosed()`, le chat est créé avec `new AuctionMessageTranslator(this)`, le Join est envoyé via un format constant, et le chat reste retenu (p. 117). La structure correspond à la Figure 12.2 (`[contenu manquant]`).

Bilan du pas, « What Have We Achieved? » (p. 118) : une fonctionnalité extraite dans une classe à part, donc nommée et testable unitairement ; `Main` simplifié puisqu'il n'interprète plus le texte des messages. Le livre annonce que l'intérêt grandira avec l'application, en gardant responsabilités et relations claires.

### Deuxième test : parser un prix

Avant d'écrire le test, une tentation est examinée : modéliser les messages comme des types, en bons object-oriented enthusiasts. Elle est repoussée, faute de comportement assez clair pour justifier une structure : « so we back off the idea » (p. 118). On part d'une solution simpliste et on adaptera. C'est un exemple d'EMERGENT DESIGN appliqué au modèle lui-même, pas seulement au code.

Le second test a la même structure que le premier, avec une autre chaîne d'entrée et une autre méthode attendue : `notifiesBidDetailsWhenCurrentPriceMessageReceived`, avec `exactly(1).of(listener).currentPrice(192, 7)` et un corps `SOLVersion: 1.1; Event: PRICE; CurrentPrice: 192; Increment: 7; Bidder: Someone else;` (pp. 118-119). Pour compiler, on ajoute `currentPrice(int price, int increment)` à l'interface — « a keystroke in the IDE » (p. 119).

L'échec est d'une autre nature que le précédent : `unexpected invocation: auctionEventListener.auctionClosed()` face à `expected once, never invoked: currentPrice(<192>, <7>)` (p. 119). Le code appelle la mauvaise méthode ; le mock échoue immédiatement et la pile montre la ligne fautive, avec `$Proxy6.auctionClosed()` comme substitut d'exécution. Le livre souligne que le diagnostic est ici évident, ce qui n'est pas toujours le cas.

L'implémentation grossière découpe le corps en paires clé/valeur, lit le champ `Event`, et dispatch : `CLOSE` appelle `auctionClosed()`, `PRICE` appelle `currentPrice()` avec `Integer.parseInt` sur `CurrentPrice` et `Increment` (p. 120). Il faut aussi corriger `FakeAuctionServer` pour qu'il envoie un vrai événement Close au lieu d'un message vide, sinon les tests de bout en bout échoueront pour de mauvaises raisons. Relancer le test de bout en bout rappelle qu'il reste du travail : l'étiquette affiche encore `Joining` plutôt que `Bidding` (p. 120).

### Ce qu'on découvre en passant

« Discovering Further Work » (p. 120) consigne deux dettes plutôt que de les régler tout de suite, pour ne pas casser le flux : le code suppose un message bien formé et à la bonne version, ce qui est risqué pour une entrée venue d'un système externe — l'ajout d'un traitement d'erreur va sur la liste (Figure 12.3, `[contenu manquant]`) ; et le traducteur mélange parsing et dispatch, ce qui le rend moins clair qu'il pourrait l'être — à reprendre dès le test d'acceptation passé. La formulation compte : les deux problèmes sont vus, nommés, différés, pas oubliés.

### Le statut du code de première main

« Finish the Job » (p. 121) tire la morale du chapitre : l'essentiel du travail consiste à décider quoi dire et comment le dire — un test de bout en bout de haut niveau, des noms de tests unitaires longs, des classes extraites pour séparer des aspects fins, de petites méthodes pour garder chaque couche au même niveau d'abstraction. Mais d'abord on écrit une implémentation grossière pour prouver qu'on sait faire fonctionner le code, puis on remanie.

Et l'avertissement, qui vaut pour tout agent tenté de livrer le premier jet : « 'first-cut' code is not finished. It's good enough to sort out our ideas and make sure we have everything in place, but it's unlikely to express its intentions cleanly... It's like carpentry without sanding—eventually someone ends up with a nasty splinter » (p. 121).

## 13. Le Sniper enchérit — pp. 123-137

### Une nouvelle classe, et la question de l'interface

L'application accepte les Price mais ne sait pas les interpréter. Il faut, à la réception d'un prix, envoyer une enchère plus haute et mettre à jour le statut. `Main` pourrait être étendu, mais la classe est déjà encombrée : « it's already doing too many things at once » (p. 123). D'où `AuctionSniper`, le composant au cœur de l'application, qui implémentera `AuctionEventListener` à la place de `Main`.

La question suivante est celle de l'interface graphique. Déplacer la méthode `auctionClosed()` telle quelle dans le Sniper ferait-il sens ? Faut-il qu'un `AuctionSniper` connaisse les détails d'implémentation de l'interface, comme l'usage du thread Swing ? Le livre répond par la négative, au nom du même principe, et formule l'exigence de façon nette : « Surely an AuctionSniper ought to be concerned with bidding policy and only notify status changes in its terms » (p. 123).

Solution : une nouvelle relation, `SniperListener`, avec `sniperLost()`. Le premier test unitaire de `AuctionSniper`, `reportsLostWhenAuctionCloses`, attend `one(sniperListener).sniperLost()` après `sniper.auctionClosed()` (p. 124). L'échec (`expected exactly 1 time, never invoked`) est résolu par une implémentation triviale, puis `Main` implémente `SniperListener` et la mise à jour d'interface migre dans `sniperLost()` (pp. 124-125).

Le test de bout en bout qui passait passe toujours, celui qui échouait échoue au même endroit : « so we haven't made things worse » (p. 125). C'est la fonction du filet : autoriser un déplacement de responsabilité sans changer le comportement observable.

### Plaidoyer pour le remaniement précoce

« Focus, Focus, Focus » (p. 125) répond à l'objection de la dorure inutile : la complexité d'une classe a servi à faire émerger un concept. `sniperLost()` est jugé plus clair que `auctionClosed()`, parce que le nom correspond mieux à ce que la méthode fait. Et le livre assume la position économique : « There are teams that overdo their design effort, but our experience is that most teams spend too little time clarifying the code and pay for it in maintenance overhead » (p. 125). Les développeurs ne devraient pas hésiter à créer de nouveaux types (p. 126). `Main` en fait encore trop, mais l'équipe ne sait pas encore comment le découper : elle pousse plus loin et verra où le code la mène.

### Notification ou dépendance

Pour envoyer une enchère, à qui le Sniper doit-il parler ? Étendre `SniperListener` est jugé faux : cette relation concerne le suivi de ce qui arrive au Sniper, pas la prise d'engagements extérieurs. Le livre mobilise sa typologie : dans les termes d'« Object Peer Stereotypes » (p. 52), `SniperListener` est une NOTIFICATION, pas une DÉPENDANCE (p. 126).

D'où un nouveau collaborateur, `Auction`, qui incarne un autre domaine : `Auction` traite des transactions financières, accepte des enchères pour des articles du marché ; `SniperListener` renvoie un retour à l'application sur l'état courant du Sniper. `Auction` est une dépendance — un Sniper ne peut pas fonctionner sans — tandis que le listener n'en est pas une (p. 126). La distinction n'est pas cosmétique : elle détermine qui doit être fourni à la construction et qui peut être facultatif ou multiple.

### Le test du bid, et l'asymétrie des attentes

Le test `bidsHigherAndReportsBiddingWhenNewPriceArrives` fixe prix 1001 et incrément 25, et attend deux choses : `one(auction).bid(price + increment)` et `atLeast(1).of(sniperListener).sniperBidding()` (p. 127). L'échec liste les deux attentes non satisfaites.

Le raisonnement sur les cardinalités est le vrai contenu : peu importe que le listener soit notifié plusieurs fois, c'est un simple statut, d'où `atLeast(1)` ; en revanche une enchère doit partir exactement une fois, d'où `one()`. « The test says that the listener is a more forgiving collaborator, in terms of how it's called, than the Auction » (p. 127). Le `atLeast(1)` est rétroactif sur l'autre test, par cohérence.

Deux notes de méthode accompagnent ce test. Sur les valeurs attendues : littéraux ou calcul ? Le calcul est plus lisible mais risque de réimplémenter le code cible, et parfois il est trop compliqué à reproduire ; ici il est trivial, donc il est écrit dans le test (p. 127). Sur JMock : l'ordre de déclaration des attentes n'a pas à correspondre à l'ordre des appels, sauf si l'ordre compte, auquel cas il faut une clause de séquence (p. 128). L'implémentation ajoute `void bid(int amount)` à `Auction` et fait `auction.bid(price + increment)` puis `sniperListener.sniperBidding()`.

### Boucle de dépendance et NULL IMPLEMENTATION

Réintégrer le tout révèle un problème de construction : pour créer le chat il faut un traducteur, le traducteur a besoin d'un Sniper, le Sniper a besoin d'une `Auction`, et l'`Auction` a besoin du chat pour envoyer une enchère. Boucle (p. 129).

Deux gestes la dénouent. D'abord, garder le code compilable : `sniperBidding()` est implémenté sur `Main`, et un `Auction` anonyme vide est passé au Sniper — « to avoid having code that doesn't compile for too long » (p. 128). Ensuite, une découverte dans l'API de Smack : `ChatManager` n'exige pas de `MessageListener` pour créer un chat, malgré ce que suggèrent les signatures de `createChat()`. En termes du livre, le listener est une notification, donc on peut passer `null` puis ajouter l'écouteur plus tard (p. 129).

Le livre en tire une remarque sur les API : la possibilité n'était visible que parce que le code source de Smack était disponible ; l'API ne le dit pas, les auteurs voulaient sans doute imposer le bon comportement, et l'alternative — des méthodes de création sans listener — aurait gonflé l'API. « There isn't an obvious best approach here, except to note that including well-structured source code with the distribution makes libraries much easier to work with » (p. 129).

La structure finale de `joinAuction()` crée le chat sans listener, le retient dans `notToBeGCd`, fabrique une `Auction` anonyme qui envoie `BID_COMMAND_FORMAT` en avalant l'exception XMPP avec `printStackTrace()`, ajoute le traducteur qui enveloppe le Sniper, puis envoie le Join (p. 130).

Le vocabulaire s'enrichit d'une distinction utile : la NULL IMPLEMENTATION ressemble au NULL OBJECT [Woolf98] — les deux répondent à un protocole en ne faisant rien — mais l'intention diffère. Le null object est généralement une implémentation parmi d'autres, introduite pour réduire la complexité de l'appelant ; la null implementation est une implémentation vide temporaire, introduite pour permettre d'avancer en différant l'effort, et destinée à être remplacée (p. 130).

### Deux tests verts, et une dette de plus

Le test de bout en bout passe : le Sniper peut perdre sans enchérir, et perdre après avoir enchéri (p. 130). Un élément de la liste est coché. Mais le code inclut le fait d'attraper et d'imprimer `XMPPException`, ce que le livre qualifie de « very bad practice » : il assume l'avoir fait pour voir les tests passer et obtenir une structure, en s'appuyant sur le fait que les tests de bout en bout échoueront de toute façon si l'envoi échoue. Une tâche est ajoutée pour ne pas l'oublier (Figure 13.3, `[contenu manquant]`).

### Nettoyage 1 : XMPPAuction

« Tidying Up the Implementation » (p. 131) part d'un constat : `joinAuction()` traverse plusieurs domaines — gérer des chats, envoyer des enchères, créer des snipers. Et les commandes d'enchère partent de deux niveaux différents, au sommet et depuis l'`Auction`. Puisque envoyer des commandes à une enchère est le métier de l'objet `Auction`, on ajoute `join()` à l'interface, on étend l'implémentation anonyme, puis on l'extrait en classe imbriquée provisoire. Le nom vient du trait distinctif : cette implémentation repose sur l'infrastructure de messagerie, donc `XMPPAuction` (p. 131).

Effet immédiat sur la lisibilité : `auction.join()` exprime l'intention mieux que l'envoi d'une chaîne dans un chat (p. 132). La classe est promue au premier niveau. `joinAuction()` reste jugée peu claire, et l'équipe veut sortir le détail XMPP de `Main` sans être encore prête : « Another point to keep in mind » (p. 132).

### Nettoyage 2 : SniperStateDisplayer

Le second gêneur est le fait que `Main` implémente `SniperListener` : démarrer l'application et répondre aux événements sont deux responsabilités (p. 133). Le comportement est extrait dans une classe imbriquée, `SniperStateDisplayer`, décrite comme le pont entre deux domaines : elle traduit les événements du Sniper en une représentation affichable par Swing, ce qui inclut la gestion du thread. Elle expose `sniperBidding()`, `sniperLost()`, `sniperWinning()` et factorise `showStatus()` avec `invokeLater()` (pp. 133-134).

`Main` est alors réduit au point de ne plus participer à l'application en marche : « It has one job which is to create the various components and introduce them to each other » (p. 134). `MainWindow` est marqué comme externe sur le schéma, pour représenter le framework Swing (Figure 13.5, `[contenu manquant]`). C'est la forme la plus aboutie du principe de dépendance : le cœur ne connaît que des interfaces, la plomberie est en périphérie.

### Nettoyage 3 : AuctionEvent

Reste la promesse faite au chapitre 12 : revenir au traducteur (p. 135). Première passe : constantes, imports statiques, méthodes d'aide pour réduire le bruit. Puis le constat que beaucoup de code manipule une map de paires nom/valeur de façon procédurale. Extraction d'une classe interne `AuctionEvent` qui encapsule le dépaquetage, avec `type()`, `currentPrice()`, `increment()` et une fabrique `from(String)`.

Le livre justifie la confiance dans ce remaniement : la classe est protégée par ses tests unitaires (p. 135). Et il identifie la nature de l'objet extrait : c'est une valeur au sens du chapitre sur les VALUE OBJECTS — immuable, sans différence intéressante entre deux instances de même contenu (p. 136). Le remaniement sépare deux préoccupations : le niveau supérieur traite des événements et des listeners, l'objet interne du parsing de chaînes.

Règle générale associée, « Encapsulate Collections » (p. 136) : emballer les types courants, notamment les collections, dans ses propres classes même quand les generics évitent les casts, parce qu'on cherche à parler la langue du problème et non celle des constructions Java. La première version de `processMessage()` charrie du bruit incident (recherche, parsing) ; la seconde s'exprime en événements d'enchère. Règle empirique : limiter le passage de types génériques, et voir dans une collection générique « a form of duplication » et le signe qu'un concept de domaine mérite d'être extrait.

### Deux disciplines de chantier

« Defer Decisions » (p. 136) revient sur la technique déjà utilisée deux fois : introduire une null implementation d'une méthode ou d'un type pour franchir l'étape suivante. L'`Auction` nulle a permis de brancher une relation découverte par un test unitaire sans se laisser entraîner dans les problèmes de messagerie, et donc de réfléchir aux dépendances entre objets sans la pression d'une compilation cassée.

« Keep the Code Compiling » (p. 136) en donne la raison pratique : tant que le code ne compile pas, on ne sait pas où sont les frontières du changement, puisque le compilateur ne peut pas le dire ; on ne peut pas non plus committer, ce que l'équipe aime faire souvent ; et plus on a de code ouvert, plus on en garde en tête, ce qui ralentit. D'où la conclusion : « One of the great discoveries of test-driven development is just how fine-grained our development steps can be » (p. 136).

### Design émergent

La clôture du chapitre, « Emergent Design » (p. 137), décrit l'alternance : ajouter des fonctionnalités, puis réfléchir et nettoyer. Le nettoyage est présenté comme indispensable, sous peine de finir dans un désordre immaintenable. Le livre se donne le droit de différer un remaniement quand il n'est pas clair, avec la confiance de le faire quand il sera prêt, tout en gardant le code aussi propre que possible, en petits incréments, avec des techniques comme la null implementation pour minimiser le temps de casse.

Le schéma d'ensemble montre une couche qui se construit autour du cœur pour le protéger de ses dépendances externes. Et la méthode revendiquée est de suivre ce que le code dit plutôt que d'imposer ses préconceptions : « Sometimes, when we do this, we find that the domain takes us in the most surprising directions » (p. 137).

## La séquence des décisions, en une table

| Étape | Test écrit d'abord | Échec observé | Ajout minimal |
|---|---|---|---|
| Walk. skeleton | `sniperJoinsAuctionUntilAuctionCloses` | pas de fenêtre « Auction Sniper Main » (p. 96) | `MainWindow`, `Main.main()` |
| Squelette | même test | pas d'étiquette de statut (p. 97) | `JLabel` nommée, `Joining` |
| Squelette | même test | aucun Join reçu (p. 98) | connexion XMPP, chat, message vide |
| Squelette | même test | statut reste `Joining` (p. 100) | listener qui affiche `Lost` |
| Bid | `sniperMakesAHigherBidButLoses` | conflit 409, puis `Lost` au lieu de `Bidding` (pp. 110-111) | déconnexion à la fermeture, puis statut |
| Unitaire | `notifiesAuctionClosedWhenCloseMessageReceived` | `auctionClosed()` jamais appelé (p. 116) | `AuctionMessageTranslator` + listener au constructeur |
| Unitaire | `notifiesBidDetailsWhenCurrentPriceMessageReceived` | `auctionClosed()` appelé à tort (p. 119) | parsing clé/valeur + dispatch |
| Unitaire | `reportsLostWhenAuctionCloses` | `sniperLost()` jamais appelé (p. 124) | `AuctionSniper` + `SniperListener` |
| Unitaire | `bidsHigherAndReportsBiddingWhenNewPriceArrives` | ni `bid(1026)` ni `sniperBidding()` (p. 127) | `Auction.bid()`, `sniperBidding()` |

## Ce que le livre affirme sans le prouver

- **Le découpage en incréments serait le bon.** La liste des sept tranches est présentée comme un plan provisoire (p. 81) ; aucune donnée ne montre qu'un autre ordre aurait échoué, et le livre concède qu'il ne sait pas si c'est l'ordre réellement suivi.
- **Le coût du remaniement précoce serait nul ou négligeable.** « It didn't take any longer and our progress was much more predictable » (p. 95) et « most teams spend too little time clarifying the code » (p. 125) sont des affirmations d'expérience, sans mesure ni échantillon. Le livre reconnaît d'ailleurs que certaines équipes sur-conçoivent.
- **Le design émergent serait supérieur au design planifié.** Le chapitre 13 revendique de « suivre ce que le code dit » (p. 137), mais l'équipe est explicitement influencée par son expérience de bases de code similaires ; le résultat n'est donc pas une preuve que la méthode produit ce design, seulement qu'elle l'a accompagné.
- **Les tests de bout en bout fragiles resteraient utiles.** Le livre admet des échecs liés au timing et des équipes qui exigent plusieurs échecs consécutifs avant de signaler (p. 87), sans établir de seuil de fiabilité acceptable.
- **La couverture par le bas serait suffisante.** L'argument sur le `XMPPException` avalé repose sur « les tests de bout en bout échoueront de toute façon » (p. 130), ce qui suppose que le chemin d'erreur est toujours observable par ce test — non démontré.
- **L'ordre des messages serait garanti par XMPP.** C'est posé comme une attente (p. 105), jamais vérifié dans l'exemple.
- **La fidélité du faux serveur serait acceptable.** Le livre lui-même inscrit le risque au plan et prévoit un test contre le vrai serveur (p. 88) : la validité du modèle n'est donc pas établie au moment où le code est écrit.
- **La chasse aux détails de configuration serait sans fin mais gérable.** « At some level we can't » (p. 112) est une concession honnête, mais la stratégie proposée — exercer tôt et souvent — n'est pas quantifiée.
- **La duplication des constantes de message serait un compromis sûr ici.** L'argument (« les messages sont simples ») est explicitement présenté comme un jugement situé, que d'autres pourraient contredire à bon droit (p. 109).

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

**Ce qu'il peut conclure, avec le texte :**

1. Un projet peut légitimement refuser d'écrire un test unitaire en premier : le premier artefact est un test d'acceptation de bout en bout qui force la structure (pp. 83-84). « Not yet » est une réponse argumentée, pas un contournement.
2. Un WALKING SKELETON se juge à sa capacité à traverser toutes les couches réelles — interface, logique, transport, déploiement — pas à sa richesse fonctionnelle (pp. 83, 102). Le contenu des messages peut rester vide à ce stade.
3. La testabilité d'un objet se décide au moment où on choisit ses dépendances : refuser de passer une `MainWindow` à un traducteur est une décision de conception, pas une préférence de test (p. 113).
4. Les cardinalités d'un mock sont un moyen d'exprimer le contrat : `one()` pour un engagement extérieur, `atLeast(1)` pour une notification d'état (p. 127).
5. Une NULL IMPLEMENTATION est un outil de progression daté et assumé, distinct d'un NULL OBJECT, et destiné à disparaître (p. 130).
6. Le cycle revendiqué est : test qui échoue → ajout grossier → test vert → remaniement protégé par les tests, en alternance avec l'ajout de fonctionnalités (pp. 121, 135, 137).
7. Un échec de test peut désigner autre chose que ce qu'on croit : le conflit 409 (p. 110) vient d'un compromis d'infrastructure (application dans un thread), pas de la fonctionnalité testée.

**Ce qu'il ne peut pas conclure :**

1. Que cette séquence soit optimale, ou qu'un autre découpage aurait échoué : le livre ne fournit aucun contre-exemple mesuré.
2. Que le design obtenu soit le seul possible : `AuctionSniper`, `Auction`, `SniperListener` et `AuctionMessageTranslator` sont des choix situés, et le livre insiste sur le fait qu'ils découlent du code et de l'expérience de l'équipe (p. 137).
3. Que les nombres cités (timeout d'une seconde, cinq secondes d'attente de message, 100 ms de sondage) soient des valeurs recommandées : ce sont des réglages locaux justifiés par le confort d'exécution (pp. 91, 94).
4. Qu'un test de bout en bout remplace les tests unitaires, ou l'inverse : le livre montre les deux niveaux coexister, avec des rôles et des fragilités différents (p. 87).
5. Que la technique fonctionne à l'identique sur un système distribué réel : l'architecture est explicitement déclarée non réaliste, et la fiabilité comme la sécurité sont hors périmètre (p. 81).
6. Qu'un agent puisse sauter l'iteration zero et obtenir les mêmes informations : le livre affirme que c'est là que se révèlent les questions sur l'application et sur l'outillage (p. 83), sans proposer de raccourci.
7. Que la dette consignée (gestion d'erreurs, clarification du traducteur, exception avalée) soit effectivement remboursée dans ces chapitres : elle est nommée et reportée (pp. 120, 130), la vérification appartient à la suite du livre.
