# Chapitres 15 à 19 — Architecture et frontières (p. 141-184)

Une architecture ne se juge pas à ce qu'elle impose, mais à ce qu'elle laisse ouvert. C'est la thèse des cinq chapitres, et elle est contre-intuitive : elle retire à l'architecture son rôle le plus flatteur — faire fonctionner le système — pour lui assigner un rôle plus modeste et plus difficile — permettre de le changer.

> « The architecture of a software system is the shape given to that system by those who build it. » (p. 142)

La forme, précise Martin, tient en trois choses : la division en composants, leur arrangement, leurs modes de communication. La fin de cette forme est de faciliter **développement, déploiement, fonctionnement et maintenance** (p. 142). La stratégie est unique : « leave as many options open as possible, for as long as possible » (p. 142).

Le parcours des chapitres est cohérent : le chapitre 15 définit la fin, le 16 en tire les indépendances, le 17 montre où tracer les lignes, le 18 classe les formes physiques de ces lignes, le 19 donne le critère qui décide du sens des flèches.

---

## 1. Ce qu'est l'architecture (p. 141-150)

### L'architecte reste un programmeur

Le premier point n'est pas technique : « a software architect is a programmer; and continues to be a programmer » (p. 141). Martin vise explicitement l'idée que l'architecte se retire du code pour penser aux « questions de haut niveau » : « Never fall for the lie » (p. 141). La raison n'est pas morale, elle est cognitive : l'architecte qui ne subit plus les problèmes qu'il crée aux autres programmeurs ne peut plus faire son travail (p. 142).

### Le rôle de l'architecture est passif

La précision est le cœur du chapitre. Beaucoup de systèmes ont une architecture déplorable et fonctionnent très bien : leurs ennuis ne sont pas dans l'opération, mais dans le déploiement, la maintenance et le développement courant (p. 142). D'où la formule : le rôle de l'architecture dans le comportement est « passive and cosmetic, not active or essential ».

Conséquence directe : « The primary purpose of architecture is to support the life cycle of the system. » Le but ultime est de minimiser le coût de vie et de maximiser la productivité (p. 142). Une bonne architecture rend le système facile à comprendre, à développer, à maintenir, à déployer.

### Les quatre dimensions et ce qui les raidit

| Dimension | Question posée | Ce qui la rend rigide | Page |
|---|---|---|---|
| **Développement** | Les équipes peuvent-elles avancer sans se gêner ? | architecture dictée par l'organigramme : un composant par équipe, interfaces non stabilisées ; ou l'inverse, un monolithe sans frontières dans une petite équipe | 143 |
| **Déploiement** | Le système part-il en **une seule action** ? | stratégie de déploiement jamais considérée au début : micro-services innombrables, ordre d'initialisation, configuration | 143-144 |
| **Fonctionnement** | Le système tient-il la charge et le temps de réponse ? | structure monolithique dont dépend le code : impossible de passer à plusieurs processus, threads ou services | 144, 152-153 |
| **Maintenance** | Où ajouter la fonctionnalité, avec quel risque ? | *spelunking* : fouiller le code pour trouver où poser le changement ; couplage qui propage les régressions | 145 |

Le déséquilibre est assumé. Le fonctionnement pèse moins : « Almost any operational difficulty can be resolved by throwing more hardware at the system » (p. 144), parce que le matériel est bon marché et les gens chers. Mais l'architecture a un second rôle opérationnel, plus fin : **révéler** l'opération.

> « Architecture should reveal operation. » (p. 144)

Traduction concrète : les cas d'usage, les fonctionnalités, les comportements requis doivent être des entités de première classe, des repères visibles pour le développeur. C'est l'annonce du chapitre 21.

Sur la maintenance, le coût se décompose en deux : le *spelunking* (temps de recherche du bon endroit) et le **risque** (probabilité de casser autre chose en le modifiant). Le remède est le même que partout : séparer en composants, isoler par des interfaces stables, « illuminate the pathways for future features » (p. 145).

### Garder les options ouvertes : politique et détails

Le logiciel a deux valeurs : celle de son comportement et celle de sa structure ; la seconde est supérieure parce qu'elle rend le logiciel *soft* (p. 145). Or cette souplesse dépend de la forme. Tout système se décompose en **policy** et **details** :

- la politique porte les règles et procédures métier : « The policy is where the true value of the system lives » ;
- les détails rendent la politique accessible aux humains, aux autres systèmes, aux programmeurs, sans affecter son comportement : IO, bases, web, serveurs, frameworks, protocoles.

> « They are the details that don't matter. » (p. 145)

Le but de l'architecte est de rendre ces détails **irrelevant** à la politique, donc de différer les décisions. Quatre exemples sont donnés (p. 146) :

| Décision différée | Raison |
|---|---|
| Le SGBD | la politique de haut niveau ne doit pas savoir s'il est relationnel, distribué, hiérarchique ou en fichiers plats |
| Le serveur web | elle ne doit pas savoir qu'on livre sur le web — ni même **si** on livrera sur le web |
| REST, micro-services, SOA | elle doit être agnostique à l'interface extérieure |
| Le framework d'injection de dépendances | elle ne doit pas savoir comment les dépendances sont résolues |

Deux arguments justifient l'attente : plus on attend, plus on dispose d'information pour décider ; et l'on peut **expérimenter** — brancher la même politique sur plusieurs bases, plusieurs frameworks, comparer (p. 146). Et si la décision est déjà prise par l'entreprise ?

> « A good architect pretends that the decision has not been made » (p. 146)

D'où la maxime à retenir, la plus compacte du chapitre : « A good architect maximizes the number of decisions not made. »

### Indépendance des dispositifs : trois récits

**PDP-8 (p. 147-148).** Dans les années 1960, le code parlait directement aux périphériques. La routine `PRTCHR` boucle sur `TSF` jusqu'à ce que la télétype soit prête, puis `TLS` envoie le caractère. Cela marchait parfaitement — et c'était une erreur, invisible comme telle. Les cartes perforées se perdent, se mélangent, se dupliquent ; l'intégrité des données devient un problème. La bande magnétique résout cela, mais tout le logiciel devait être réécrit. Fin des années 1960 : les OS abstrayent les périphériques en services sur des *unit records* ; l'opérateur choisit la connexion. Le même programme lit cartes ou bandes « without any change ». Commentaire de Martin : « The Open–Closed Principle was born (but not yet named). »

**Junk mail (p. 148-149).** Imprimer des publipostages personnalisés : les clients envoyaient des bandes de *unit records*, l'entreprise imprimait par-dessus des rouleaux de 500 livres. Un IBM 360 loué des dizaines de milliers de dollars par mois imprimait quelques milliers de lettres par poste. En redirigeant l'OS vers la bande, le 360 produisait une bande en dix minutes, montée ensuite sur cinq imprimantes hors ligne tournant 24 h/24, des centaines de milliers de pièces par semaine. « The value of device independence was enormous! » (p. 149). La politique était le formatage du nom et de l'adresse ; le détail était le dispositif.

**Adressage physique (p. 149-150).** Un système comptable pour un syndicat de routiers, sur disque de 25 Mo. Les premiers cylindres étaient formatés à la taille des enregistrements `Agent`, puis `Employer`, puis `Member` ; le code connaissait 200 cylindres, 10 têtes, le nombre de secteurs, et l'emplacement de chaque index. Un `Member` portait en outre les coordonnées physiques du précédent et du suivant dans une liste doublement chaînée. Changer de disque exigeait un programme de conversion des coordonnées **et** la reprise de tout le câblage en dur : « that hard-wiring was everywhere ». Toutes les règles métier connaissaient le schéma cylindre/tête/secteur dans le détail (p. 150). Un collègue plus expérimenté conseilla l'adressage relatif : un tableau linéaire de secteurs, une routine de conversion, et une politique agnostique à la structure physique.

Conclusion du chapitre (p. 150) : les deux récits sont la version miniature d'un principe d'architecte. Séparer soigneusement détails et politique, puis découpler si complètement que la politique **ne connaît** ni ne **dépend de** aucun détail. « Good architects design the policy so that decisions about the details can be delayed and deferred for as long as possible. »

---

## 2. Indépendance (p. 151-160)

### Les quatre appuis, et le premier

Une bonne architecture doit soutenir : les cas d'usage et le fonctionnement, la maintenance, le développement, le déploiement (p. 151). Le chapitre 16 ajoute les cas d'usage en tête, ce que le chapitre 15 n'avait pas isolé.

L'architecture ne pèse guère sur le comportement, mais elle peut le **clarifier et l'exposer** : « A shopping cart application with a good architecture will look like a shopping cart application » (p. 152). Les comportements sont des éléments de premier niveau, nommés clairement — pas des choses à dénicher.

### Fonctionnement

Si le système doit tenir 100 000 clients par seconde, l'architecture doit le permettre, cas d'usage par cas d'usage (p. 152). Quatre arrangements sont possibles : un tableau de petits services parallèles, une profusion de threads légers dans un processus, quelques processus isolés, ou un simple monolithe. Le point essentiel : **ce choix aussi est une option à garder ouverte**.

Un monolithe *dépendant de sa structure monolithique* ne pourra pas devenir multi-processus, multi-threads ou micro-services quand le besoin apparaîtra. À l'inverse, une architecture qui isole ses composants sans présumer de leur moyen de communication traverse facilement le spectre threads → processus → services (p. 152-153).

### Développement : Conway

> « Any organization that designs a system will produce a design whose structure is a copy of the organization's communication structure. » (p. 153)

La conséquence pratique est un impératif de partition : des composants bien isolés, développables indépendamment, attribuables à des équipes qui ne se bloquent pas. Le chapitre 15 avait montré le risque : cinq équipes de sept produisent spontanément cinq composants, un par équipe — architecture dictée par le planning, pas par le déploiement, l'exploitation ou la maintenance (p. 143).

### Déploiement

L'objectif est le « immediate deployment » (p. 153) : pas de dizaines de scripts de configuration, pas de retouches de fichiers de propriétés, pas de création manuelle d'arborescences. Une bonne architecture rend le système déployable juste après le build, grâce au partitionnement et à l'isolation — y compris des composants maîtres qui démarrent, intègrent et supervisent les autres.

### L'aveu qui compte

Les objectifs sont mal connus et changeront : cas d'usage, contraintes opérationnelles, structure d'équipe, exigences de déploiement. « The goals we must meet are indistinct and inconstant. Welcome to the real world » (p. 154). D'où le recours à des principes peu coûteux, qui partitionnent en composants isolés et laissent les options ouvertes.

> « A good architecture makes the system easy to change, in all the ways that it must change, by leaving options open. » (p. 154)

### Découpler les couches

L'architecte ne connaît pas tous les cas d'usage, mais il connaît l'intention du système — panier, nomenclature, traitement de commandes. Il applique alors SRP et CCP : séparer ce qui change pour des raisons différentes, réunir ce qui change pour les mêmes raisons (p. 154).

| Ce qui change séparément | Pourquoi |
|---|---|
| Interface utilisateur / règles métier | raisons étrangères l'une à l'autre, même si un cas d'usage touche les deux |
| Validation de saisie / calcul d'intérêts, inventaire | l'une est liée à l'application, les autres au domaine ; rythmes différents |
| Base, langage de requête, schéma / règles et UI | détails techniques, rythmes indépendants |

Résultat : des **couches horizontales** découplées — UI, règles propres à l'application, règles indépendantes de l'application, base (p. 155).

### Découpler les cas d'usage

Les cas d'usage changent aussi les uns indépendamment des autres : `addOrder` et `deleteOrder` n'évoluent ni au même rythme ni pour les mêmes raisons. Ce sont des **tranches verticales** qui traversent les couches horizontales ; chacune consomme un peu d'UI, de règles applicatives, de règles de domaine, de base. D'où la règle : séparer l'UI de `addOrder` de celle de `deleteOrder`, et faire de même pour les règles et la base (p. 155). Le bénéfice est cumulatif : ajouter un cas d'usage n'interfère plus avec les anciens.

### Découpler le mode

Le découplage obtenu pour les cas d'usage sert aussi le fonctionnement : l'UI et la base peuvent tourner sur d'autres serveurs, être répliquées. Mais cela exige le **mode** adéquat : des composants qui ne présument pas du partage d'espace d'adressage, donc des services communicant par le réseau (p. 156). Martin nomme services ou micro-services, avec une réserve explicite : il ne dit pas que SOA est la meilleure architecture ni que les micro-services sont l'avenir. Il dit que parfois il faut découpler jusqu'au service — et que « the decoupling mode is one of those options » (p. 156).

### Développement et déploiement indépendants

Le découplage des couches et des cas d'usage rend l'architecture compatible avec toute organisation d'équipes : par fonctionnalité, par composant, par couche (p. 156). Et il rend le déploiement souple au point de permettre le **hot-swap** de couches et de cas d'usage dans un système en marche : ajouter un cas d'usage revient à ajouter quelques jars ou services (p. 157).

### La duplication : vraie et fausse

Le piège est nommé : la peur de la duplication. La définition opératoire est nette :

| Type | Critère | Traitement |
|---|---|---|
| **Vraie** | tout changement de l'une impose le même changement à toutes les copies | réduire et éliminer |
| **Fausse / accidentelle** | les deux sections évoluent sur des chemins différents, à des rythmes et pour des raisons différents | ne pas unifier ; les séparer |

Deux écrans qui se ressemblent, deux algorithmes voisins, deux requêtes proches : la probabilité de divergence est forte, et l'unification rend la séparation ultérieure coûteuse (p. 157). Même logique horizontalement : un enregistrement de base ressemble à une vue, il est tentant de le passer tel quel à l'UI. C'est presque sûrement une duplication accidentelle ; créer un *view model* coûte peu et garde les couches découplées (p. 158).

> « Make sure the duplication is real. » (p. 157)

### Les modes, encore : source, déploiement, service

| Mode | Ce qu'on contrôle | Communication | Coût typique |
|---|---|---|---|
| **Source** | dépendances entre modules source ; un changement n'oblige pas à recompiler les autres | appels de fonction, même espace d'adressage, un seul exécutable | le moins cher ; aucune isolation à l'exécution |
| **Déploiement** | dépendances entre unités déployables (jar, DLL, Gem, shared library) | appels de fonction ou IPC, selon le cas | rebuild/redéploiement par unité ; liaison dynamique |
| **Service** | dépendances réduites aux structures de données, par paquets réseau | réseau uniquement | temps de développement et ressources ; découplage grossier |

Le choix par défaut au service est critiqué pour deux raisons : il est cher et il encourage un découplage **grossier** — « No matter how "micro" the micro-services get, the decoupling is not likely to be fine-grained enough » (p. 159) ; et il fait payer des frontières là où il n'y en a pas besoin.

La préférence de Martin est un déplacement progressif : pousser le découplage jusqu'au point où un service **pourrait** être formé, puis garder les composants dans le même espace d'adressage aussi longtemps que possible (p. 159). Une bonne architecture permet de naître monolithe, de croître en unités déployables, d'atteindre les services, puis de **revenir** en arrière si les besoins opérationnels diminuent (p. 159-160).

Conclusion : le mode de découplage n'est pas une option de configuration triviale — parfois si — mais une chose qui change avec le temps, que l'architecte prévoit et facilite (p. 160).

---

## 3. Frontières : tracer des lignes (p. 161-173)

> « Software architecture is the art of drawing lines that I call boundaries. » (p. 161)

Une frontière sépare des éléments et interdit à ceux d'un côté de connaître ceux de l'autre. Certaines sont tracées avant la première ligne de code, pour différer des décisions et les empêcher de polluer la logique métier. D'autres viennent bien plus tard.

Le critère économique du chapitre : l'architecte minimise les ressources humaines nécessaires. Ce qui les consomme, c'est le **couplage** — « and especially coupling to premature decisions » (p. 161). Une décision prématurée est une décision sans rapport avec les exigences métier : framework, base, serveur web, bibliothèque utilitaire, injection de dépendances (p. 162). Une bonne architecture rend ces décisions ancillaires, différrables, et surtout **non structurantes**.

### Les deux histoires tristes

**Entreprise P (p. 162-163).** Application desktop monolithique, succès dans les années 1980-1990, puis la mode du web. Des développeurs Java rêvent de *server farms* et adoptent une « architecture » trois tiers : serveurs GUI, middleware, base. Décision précoce : chaque objet du domaine existe en **trois** instantiations, une par tier. Les invocations inter-tiers deviennent des objets sérialisés et marshallés sur le réseau.

Le calcul de Martin est cruel et vaut d'être retenu comme unité de mesure : ajouter **un champ** à un enregistrement exige de le mettre dans trois classes et plusieurs messages ; les données circulant dans les deux sens, quatre protocoles ; chaque protocole a un émetteur et un récepteur, donc huit gestionnaires ; trois exécutables à reconstruire. Pendant des années, l'équipe a fait tourner ces trois exécutables dans trois processus sur une seule machine, en conservant toute la sérialisation, tout le marshalling, toute la construction de messages et toutes les sockets. P n'a jamais vendu un système exigeant une ferme de serveurs : chaque déploiement a tenu sur un serveur, qui a continué d'exécuter le rituel complet.

La note de bas de page est une leçon à part entière : le mot « architecture » est entre guillemets parce que le trois tiers **n'est pas une architecture, c'est une topologie** — exactement le genre de décision qu'une bonne architecture s'efforce de différer (p. 162, note 1).

**Entreprise W (p. 163-164).** Un « Architecte » engagé pour reprendre un parc logiciel improvisé. Diagnostic : il faut de l'*enterprise-scale service-oriented* « ARCHITECTURE ». Modèle de domaine gigantesque, suite de services, et tous les développeurs sur le chemin de l'enfer. Ajouter le nom, l'adresse et le téléphone d'un contact à une vente impose d'interroger le `ServiceRegistry` pour l'ID du `ContactService`, d'envoyer `CreateContact` avec des dizaines de champs que le programmeur ne possède pas — donc de **fabriquer** des données —, de coller l'ID dans la vente, puis d'envoyer `UpdateContact` au `SaleRecordService`. Tester exige de démarrer les services un par un, le bus de messages, le serveur BPel ; puis d'attendre les délais de propagation entre files.

Le verdict n'est pas contre les services : « There's nothing intrinsically wrong with a software system that is structured around services » (p. 164). L'erreur est l'adoption **prématurée** et l'imposition d'une suite d'outils. Le coût se compte en heures-humaines englouties.

### FitNesse : le contre-exemple

2001, avec Micah Martin. Un wiki simple enveloppant FIT. Règle de conception : « Download and Go » — un seul jar à télécharger (p. 164). Trois décisions en découlent :

1. **Écrire leur propre serveur web**, minimal, pour ne pas choisir de framework web. Un serveur nu est simple ; le framework sera choisi bien plus tard, et effectivement remplacé par Velocity des années après (p. 164, note 2).
2. **Ne pas penser à la base.** Tous les accès données passent par une interface, `WikiPage` : trouver, charger, sauvegarder. D'abord des stubs, avec `MockWikiPage` ; pendant trois mois, seul le rendu wiki → HTML est développé (p. 165).
3. **Passer au stockage réel par étapes** : `InMemoryPage` sur table de hachage, ce qui suffit à écrire des fonctionnalités pendant un an — créer des pages, lier, formater, exécuter FIT — sauf sauvegarder. Puis `FileSystemWikiPage` sur fichiers plats. Trois mois plus tard, la conclusion tombe : les fichiers plats suffisent, MySQL est abandonné — « We deferred that decision into nonexistence » (p. 165).

Un client exige MySQL : on lui montre l'architecture des `WikiPages` ; il revient **le lendemain** avec `MySqlWikiPage` et le système fonctionnel (p. 165). Dix-huit mois de développement sans base : ni schéma, ni requêtes, ni serveur, ni mots de passe, ni temps de connexion — et des tests rapides, parce qu'aucune base ne les ralentit (p. 166).

### Quelles lignes, et quand

On trace entre ce qui compte et ce qui ne compte pas : l'UI n'importe pas aux règles métier ; la base n'importe pas à l'UI ; la base n'importe pas aux règles métier (p. 166).

La troisième affirmation est celle que les développeurs refusent le plus, souvent parce qu'on leur a appris que la base **est** l'expression des règles. Martin la corrige : la base est un outil que les règles utilisent **indirectement**. Les règles n'ont besoin ni du schéma, ni du langage de requête ; seulement d'un ensemble de fonctions pour charger et sauvegarder. D'où la base derrière une interface.

| Élément | Contenu | Sens de la dépendance |
|---|---|---|
| `BusinessRules` | règles ; utilise `DatabaseInterface` | ne connaît pas la base |
| `DatabaseAccess` | implémente l'interface, pilote la base | dépend des règles |
| `Database` | composant base | dépend du composant règles |

La frontière se trace **sur la relation d'héritage**, juste sous l'interface (p. 167-168). Les flèches partent de l'implémentation et ne sont connues de personne : aucune classe ne sait que `DatabaseAccess` existe. Au niveau composant, `Database` connaît `BusinessRules`, l'inverse est faux — parce que le code de traduction des appels vers le langage de requête, lui, connaît les règles (p. 169). Conséquence : Oracle, MySQL, Couch, Datomic ou des fichiers plats, les règles ne font pas la différence.

### Et les entrées-sorties ?

> « The IO is irrelevant. » (p. 169)

Le malentendu est banal : le client voit la GUI et croit voir le système ; il veut donc que la GUI marche tout de suite. Le contre-exemple du jeu vidéo est efficace : l'expérience est dominée par l'écran, la souris, les sons, mais derrière il y a un modèle qui n'a pas besoin de l'interface et continuerait à dérouler ses événements sans aucun affichage (p. 169). Même frontière, même sens : `GUI` dépend de `BusinessRules`, jamais l'inverse ; l'interface est remplaçable sans que les règles s'en aperçoivent.

### Architecture à plugins

Les deux décisions — base et GUI en plugins — dessinent un modèle général : garder le cœur métier séparé et indépendant de tout ce qui est optionnel ou implémentable de plusieurs façons (p. 170). C'est le modèle des systèmes à plugins tiers. L'UI peut être web, client-serveur, SOA, console ; la base peut être SQL, NoSQL, fichiers. Le remplacement n'est pas gratuit — une UI web vers client-serveur demande de retravailler des communications — mais il devient **praticable** (p. 171).

**L'argument du plugin (p. 171-172).** ReSharper est produit par JetBrains, en Russie, Visual Studio par Microsoft, à Redmond. Quelle équipe peut nuire à l'autre ? Le code source de ReSharper dépend de celui de Visual Studio : l'équipe ReSharper ne peut rien faire qui dérange Visual Studio ; l'inverse est possible. C'est une relation **profondément asymétrique**, et c'est exactement celle qu'on veut dans ses propres systèmes : que les règles métier ne cassent pas quand une page web change de format ou que le schéma de base évolue.

Les frontières créent des pare-feu que le changement ne traverse pas. Et le critère de tracé est explicite :

> « Boundaries are drawn where there is an axis of change. » (p. 172)

Les composants de part et d'autre changent à des rythmes et pour des raisons différents. GUI et règles, règles et framework d'injection : deux frontières. « This is simply the Single Responsibility Principle again » — le SRP dit où tracer (p. 173).

Conclusion : partitionner en composants, distinguer cœur métier et plugins, arranger les flèches dans **une seule direction**, vers le cœur. C'est le Dependency Inversion Principle et le Stable Abstractions Principle : les flèches vont des détails de bas niveau vers les abstractions de haut niveau (p. 173).

---

## 4. Anatomie d'une frontière (p. 174-179)

L'architecture d'un système est un ensemble de composants et des frontières qui les séparent. Ces frontières prennent des formes physiques différentes, et le chapitre les classe par force croissante.

### La traversée

> « nothing more than a function on one side of the boundary calling a function on the other side and passing along some data » (p. 174)

Une traversée de frontière transporte des données. Ce qui est difficile n'est pas l'appel, c'est la **gestion des dépendances de code source** : quand un module change, d'autres doivent être modifiés, recompilés, redéployés. Les frontières sont des pare-feu contre cette propagation.

### Le monolithe « threadé »

La forme la plus simple n'a aucune représentation physique : une ségrégation disciplinée de fonctions et de données dans un seul processeur et un seul espace d'adressage — le mode de découplage **source**. Le déploiement est un exécutable unique. Que les frontières soient invisibles au déploiement ne signifie pas qu'elles sont absentes ou inutiles : pouvoir développer et assembler les composants indépendamment garde sa valeur (p. 175).

Ces architectures reposent presque toujours sur du **polymorphisme dynamique** pour gérer leurs dépendances internes — l'une des raisons du succès de l'OO. Sans lui, il faut des pointeurs de fonction, jugés trop risqués par la plupart des architectes, ce qui conduit à abandonner tout partitionnement (p. 175). La note précise la limite du polymorphisme statique (génériques, templates) : il ne protège pas du besoin de recompiler et redéployer.

Deux configurations d'appel, à ne pas confondre :

| Configuration | Flux de contrôle | Dépendances de code | Où est définie la structure de données | Figure |
|---|---|---|---|---|
| Client bas niveau → service haut niveau | gauche → droite | même sens, vers le haut niveau | côté **appelé** | 18.1, p. 175-176 |
| Client haut niveau → implémentation bas niveau | gauche → droite | sens **inverse**, vers le haut niveau | côté **appelant** | 18.2, p. 176 |

Le second cas est l'inversion de dépendance : l'interface appartient au client, l'implémentation obéit. C'est le motif qui rend possible tout le reste du livre.

Dans un monolithe, les communications sont des appels de fonction : très rapides, donc le dialogue peut être bavard. Les composants sont généralement livrés en source, puisque le déploiement recompile et lie (p. 177).

### Composants de déploiement

La première représentation physique d'une frontière est la bibliothèque dynamique : DLL .NET, jar Java, Gem Ruby, shared library UNIX. Le déploiement ne compile plus : les composants sont livrés en binaire, et déployer consiste à les rassembler — war, répertoire (p. 177). Hormis cette différence, tout est comme le monolithe : même processeur, même espace d'adressage le plus souvent, mêmes stratégies de ségrégation, communications par appels de fonction, coût ponctuel de liaison dynamique.

### Threads

Point négatif important : les threads **ne sont pas** une frontière architecturale ni une unité de déploiement. Ce sont un moyen d'organiser l'ordonnancement et l'ordre d'exécution ; ils peuvent être contenus dans un composant ou traverser plusieurs composants (p. 177).

### Processus locaux

Frontière physique bien plus forte. Un processus local naît d'une ligne de commande ou d'un appel système ; il partage le processeur (ou le multicœur) mais vit dans un espace d'adressage séparé, protégé par la mémoire — sauf partitions partagées. Communication par sockets, boîtes aux lettres, files de messages (p. 177-178).

Un processus local est un « uber-component » : il contient des composants de plus bas niveau gérés par polymorphisme dynamique, et il peut être un monolithe lié statiquement ou un assemblage de composants dynamiques. La règle de dépendance ne change pas : le code source du processus de haut niveau ne doit contenir **ni les noms, ni les adresses physiques, ni les clés d'annuaire** des processus de bas niveau (p. 178). Les processus bas niveau doivent être des plugins. Coût : appels système, marshalling, changements de contexte — modérément cher, donc bavardage à limiter.

### Services

La frontière la plus forte. Un service est un processus, généralement lancé depuis la ligne de commande ; il ne dépend pas de sa localisation physique, et **présume** que toute communication passe par le réseau (p. 178). Les temps de réponse vont de quelques dizaines de millisecondes à des secondes : le bavardage doit être évité, la latence traitée. Pour le reste, mêmes règles : les services bas niveau se branchent sur les services haut niveau, dont le code ne doit contenir aucune connaissance physique — par exemple une URI — d'un service inférieur (p. 179).

### Tableau des modes de frontière

| Mode | Coût | Ce qui est préservé | Page |
|---|---|---|---|
| **Source** (monolithe) | le plus faible : appels de fonction, aucune administration de composants | l'indépendance de développement et de test ; pas l'indépendance de déploiement | 175-177 |
| **Composant de déploiement** (jar, DLL, Gem) | liaison dynamique, gestion des versions et des releases | l'absence de recompilation chez le client ; le déploiement séparé | 177 |
| **Thread** | ordonnancement, synchronisation | rien au sens architectural : ce n'est pas une frontière | 177 |
| **Processus local** | appels système, marshalling, changements de contexte | l'espace d'adressage et la protection mémoire ; le bavardage reste possible mais coûteux | 177-178 |
| **Service** | réseau, latence de dizaines de ms à des secondes, développement et ressources | l'indépendance à la localisation physique ; la frontière la plus forte | 178-179 |

Conclusion (p. 179) : la plupart des systèmes non monolithiques combinent plusieurs modes. Un service est souvent la façade d'un ensemble de processus locaux, eux-mêmes monolithes ou assemblages de composants. Les frontières d'un système forment donc un mélange de frontières bavardes et de frontières dominées par la latence.

---

## 5. Politique et niveau (p. 180-184)

> « Software systems are statements of policy. » (p. 180)

Un programme est la description détaillée de la politique qui transforme des entrées en sorties. Dans tout système non trivial, cette politique se décompose : calcul des règles métier, formatage des rapports, validation des entrées.

L'art de l'architecte consiste à séparer ces politiques et à les **regrouper selon leur mode de changement** : même raisons et mêmes moments → même niveau, même composant ; raisons ou moments différents → niveaux différents, composants différents (p. 180-181). Les composants forment alors un graphe orienté acyclique : nœuds = politiques de même niveau, arêtes = dépendances de compilation entre niveaux (`import`, `using`, `require`).

Règle de direction : « In every case, low-level components are designed so that they depend on high-level components » (p. 181).

### Ce que veut dire « niveau »

> « The distance from the inputs and outputs » (p. 181)

Plus une politique est loin des entrées et des sorties, plus elle est de haut niveau. Les politiques qui gèrent les entrées-sorties sont les plus basses.

L'exemple est un programme de chiffrement : lire des caractères, les traduire par une table, écrire les caractères. `Translate` est le composant le plus haut, le plus éloigné des IO (p. 181-182). Et le point crucial : **les flux de données et les dépendances de code ne pointent pas dans le même sens**. C'est l'art de l'architecture.

> « We want source code dependencies to be decoupled from data flow and coupled to level. » (p. 182)

La version fautive est montrée en quatre lignes : une boucle `encrypt()` qui appelle directement `readChar()` et `writeChar()`. La fonction de haut niveau dépend alors de fonctions de bas niveau : architecture incorrecte. La version correcte place `Encrypt` derrière une frontière, avec `CharReader` et `CharWriter` en interfaces ; toutes les dépendances qui traversent la frontière pointent vers l'intérieur. `ConsoleReader` et `ConsoleWriter` sont concrets et bas, parce que proches des IO (p. 182-183).

### Le rythme du changement

Le regroupement par SRP et CCP prend ici tout son sens : les politiques de haut niveau changent **moins souvent** et pour des raisons **plus importantes** ; les politiques de bas niveau changent fréquemment, avec urgence, pour des raisons moins importantes (p. 183). Les périphériques changeront bien plus probablement que l'algorithme de chiffrement — et si l'algorithme change, ce sera pour une raison plus substantielle.

Séparer ces politiques, avec toutes les dépendances dirigées vers le haut, réduit l'impact : un changement trivial mais urgent au plus bas niveau n'atteint pas les niveaux supérieurs. Vue par composants, la règle devient : les composants bas niveau sont des **plugins** des composants haut niveau ; `Encryption` ignore `IODevices`, qui dépend de `Encryption` (p. 184).

Conclusion : la discussion a mobilisé SRP, OCP, CCP, DIP, SDP et SAP. Martin laisse au lecteur le soin d'identifier où et pourquoi chacun a servi (p. 184) — exercice de lecture utile, et bon test de compréhension du chapitre.

---

## Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| L'architecte ne code plus et ne subit plus ses propres décisions | Il ne peut plus faire son travail correctement | 141-142 |
| On justifie l'architecture par le fait que « ça marche » | Le rôle de l'architecture dans le comportement est passif ; les ennuis sont ailleurs | 142 |
| Le schéma d'architecture reproduit l'organigramme | Architecture par équipe, dictée par le planning, pas par le cycle de vie | 143, 153 |
| Déployer demande des scripts, des propriétés, des répertoires à créer | L'objectif est le déploiement immédiat, en une action | 143, 153 |
| Une petite fonctionnalité traverse trois exécutables et huit gestionnaires de messages | Coût multiplié par une décision précoce ; cas de l'entreprise P | 162-163 |
| Choisir la base, le serveur web ou le framework DI avant les règles | Décision prématurée : elle n'a rien à voir avec les cas d'usage | 146, 162 |
| La politique métier connaît le schéma, les cylindres, les têtes, les secteurs | Câblage en dur partout ; la politique doit être agnostique | 150 |
| Une même donnée est recopiée à l'identique entre base et écran, sans view model | Duplication presque certainement accidentelle ; garder le découplage | 158 |
| Deux cas d'usage partagent du code parce que leurs écrans se ressemblent | Duplication probablement accidentelle ; ne pas unifier par réflexe | 157 |
| Le découplage par défaut est le service, partout | Cher, et trop grossier quoi qu'on fasse des « micro » services | 159 |
| Un thread est présenté comme une frontière architecturale | Les threads organisent l'ordonnancement, rien de plus | 177 |
| Le code de haut niveau nomme une URI, une adresse ou une clé d'annuaire | La connaissance physique d'un service inférieur est interdite | 178-179 |
| Les dépendances de code suivent les flux de données | Elles doivent être découplées du flux et couplées au niveau | 182 |
| Les politiques de bas niveau changent souvent et cassent le haut niveau | La direction des flèches est inversée | 183-184 |
| Une duplication est éliminée « au cas où » | « Make sure the duplication is real » | 157 |

## Ce que le livre interdit

- **Croire que l'architecture fait fonctionner le système** : son rôle dans le comportement est passif et cosmétique (p. 142).
- **Retirer l'architecte du code** : il reste programmeur, sinon il ne ressent plus les problèmes qu'il crée (p. 141-142).
- **Choisir tôt la base, le serveur web, REST, SOA, les micro-services ou le framework DI** : la politique de haut niveau ne doit pas en dépendre (p. 146).
- **Laisser la politique connaître les détails d'un dispositif** : lier le code aux IO, ou aux cylindres/têtes/secteurs, est l'erreur que le chapitre 15 raconte deux fois (p. 147-150).
- **Adopter une topologie comme architecture** : le trois tiers n'est pas une architecture (p. 162, note 1).
- **Imposer une suite de services avant d'en avoir besoin** : le mal n'est pas le service, c'est l'adoption prématurée et l'imposition (p. 164).
- **Éliminer toute duplication par réflexe** : la duplication accidentelle doit être **préservée**, pas supprimée (p. 157).
- **Découpler par défaut au niveau service** : cher, et le découplage reste grossier (p. 159).
- **Traiter les threads comme une frontière** (p. 177).
- **Laisser le code de haut niveau nommer une implémentation, une adresse ou une URI de bas niveau** (p. 169, 178-179).
- **Faire suivre aux dépendances le flux de contrôle ou le flux de données** : elles suivent le niveau (p. 182).

## Note sur les figures

Les figures de ces chapitres (17.1 à 19.3) sont des **images** dans le fichier source. Elles ne sont pas décrites ici au-delà de ce que le texte en dit : 17.1 la base derrière une interface, 17.2 la frontière tracée sur l'héritage, 17.3 les composants règles/base, 17.4 la frontière GUI/règles, 17.5 le branchement des plugins, 17.6 ReSharper dépendant de Visual Studio, 18.1 et 18.2 les deux sens de traversée, 19.1 à 19.3 le chiffrement et ses composants.

Un point de vocabulaire à ne pas confondre : la « threaded monolith » du chapitre 18 désigne un monolithe en mode de découplage **source**, pas un système organisé autour de threads. Le chapitre 15, lui, parle du « junk mail » comme d'un cas d'indépendance des dispositifs, pas comme d'un patron d'architecture.
