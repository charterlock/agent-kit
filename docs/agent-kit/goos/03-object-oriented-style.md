# Style objet et design émergent — chapitres 6-8

Trois chapitres, une même question : **où passe la frontière d'un objet, et qu'est-ce qui la justifie ?** Le chapitre 6 expose la position esthétique des auteurs — ce qu'ils considèrent comme du bon design orienté objet, et pourquoi. Le chapitre 7 montre la mécanique : comment le test écrit d'abord, et en particulier le mock, pousse le code vers cette esthétique. Le chapitre 8 traite le cas où l'esthétique se heurte à du code qu'on ne contrôle pas : la seule frontière négociable est alors celle de l'intégration.

La thèse commune est inconfortable pour qui cherche des règles : **les principes du chapitre 6 ne sont pas des lois, ce sont des heuristiques de discernement**, et le chapitre 7 ne les applique pas mécaniquement — il s'en sert comme d'un signal. Là où le livre est le plus utile, c'est quand il nomme le symptôme (un test pénible à écrire, un nom en `Impl`, un constructeur obèse) et le geste qui y répond.

## Comment lire ce document

- **Source** : *Growing Object-Oriented Software, Guided by Tests*, pages imprimées 47-74 (chapitres 6, 7 et 8). Toutes les références `(p. N)` renvoient à la **page imprimée**, jamais au PDF. Correspondance : page imprimée = page PDF − 25.
- Les trois chapitres portent des épigraphes qui annoncent leur angle : Saarinen sur le contexte plus large (p. 47), Jefferson sur le style contre les principes (p. 57), Sussman sur la « science avec les pièces qu'on a » (p. 69).
- **Les six figures sont perdues à l'extraction** : les légendes subsistent (figures 6.1, 6.2, 7.1, 7.2, 8.1, 8.2), les schémas non. Elles sont signalées `[contenu manquant]` au fil du texte. Les raisonnements qu'elles illustrent restent lisibles dans la prose.
- **Les listings sont dégradés.** Le « train wreck » (p. 51) est reconstituable mais illisible tel quel ; le fragment jMock (p. 65) a une parenthèse non fermée ; le fragment de test du chapitre 3 (p. 58) est cité par le livre lui-même comme rappel, pas comme exemple neuf. Aucun listing n'est recopié ici.
- **Pagination** : p. 68 est blanche (PDF 93), p. 72 est blanche (PDF 97), p. 73 est l'ouverture de la partie III (PDF 98), p. 74 est blanche (PDF 99). Le chapitre 8 s'achève donc réellement p. 71.

**Repères de page** :

| Pages | Contenu |
|---|---|
| 47-48 | Ouverture ; maintenabilité contre facilité d'écriture ; séparation des préoccupations ; abstraction ; ports & adapters |
| 49-50 | Figure 6.1 ; encapsulation contre information hiding ; aliasing ; pratiques de codage |
| 50-51 | Internes contre pairs ; le train wreck |
| 51 | Niveaux de langage ; début de « No And's, Or's, or But's » |
| 52-53 | Stéréotypes de pairs : dépendance, notification, ajustement ; « New or new not » |
| 53-54 | Composite plus simple que la somme de ses parties |
| 54-55 | Indépendance au contexte ; un seul vocabulaire de domaine |
| 55-56 | Cacher la bonne information ; « An Opinionated View » |
| 57 | Ouverture du chapitre 7 ; trois apports du test écrit d'abord |
| 58 | Communication plutôt que classification ; interface contre protocole |
| 59-60 | Types valeur ; breaking out, budding off, bundling up |
| 60-61 | D'où viennent les objets ; breaking out en détail |
| 61-62 | Budding off : tirer une interface depuis le client |
| 62 | Bundling up : envelopper un cluster |
| 63-64 | Interfaces étroites ; `Impl` ; refactorer les interfaces |
| 64-66 | Composer pour décrire le comportement ; les deux couches |
| 67 | « And What about Classes? » |
| 69-70 | Ouverture du chapitre 8 ; ne pas mocker ce qu'on ne peut pas changer |
| 70-71 | Couche d'adaptation ; exceptions où mocker un tiers aide |
| 71 | Mocker les objets applicatifs dans les tests d'intégration |

## Chapitre 6 — Object-Oriented Style (p. 47-56)

### Le choix de valeur initial (p. 47)

La première phrase du chapitre est un arbitrage, pas une définition : « We value code that is easy to maintain over code that is easy to write. » (p. 47). Tout le reste en découle. La conséquence pratique est énoncée sans détour : implémenter une fonctionnalité de la façon la plus directe peut abîmer la maintenabilité, soit en rendant le code difficile à comprendre, soit en introduisant des dépendances cachées entre composants. Le livre ajoute un argument d'expérience, non de théorie : « we've seen too many teams that can no longer deliver because their system is too brittle » (p. 47).

Ce cadre explique le ton du chapitre. Les auteurs assument une part « opinionated » (p. 47) et la placent explicitement dans le chapitre 6, pas dans le chapitre 7 : le chapitre suivant ne fera qu'outiller ces opinions.

### Designing for Maintainability (p. 47-48)

Le système croît « une tranche de fonctionnalité à la fois ». À mesure qu'il grossit, la seule manière de continuer à le comprendre est de structurer : objets dans paquets, paquets dans programmes, programmes dans systèmes. Deux heuristiques principales guident ce découpage — et il faut noter qu'elles ne sont pas de même nature.

**Séparation des préoccupations (p. 48).** Le critère n'est pas thématique, il est causal : « we gather together code that will change for the same reason » (p. 48). L'exemple est choisi pour être incontestable : le code qui décode un protocole Internet et le code métier qui interprète les messages ne changeront pas pour les mêmes raisons, donc ils vont dans des paquets différents. La justification est économique — changer le moins de code possible, ne pas chercher dans tout le système — et assume une part d'ignorance : « we cannot predict when we will have to change any particular part ».

**Niveaux d'abstraction plus élevés (p. 48).** Formulation frappante : « The only way for humans to deal with complexity is to avoid it, by working at higher levels of abstraction. » L'analogie est culinaire : on commande des plats au menu, on ne détaille pas les recettes. Programmer par combinaison de composants utiles plutôt que par manipulation de variables et de flot de contrôle.

Appliquées ensemble, ces deux forces poussent vers l'architecture « ports and adapters » de Cockburn : le domaine métier est isolé de ses dépendances techniques (base de données, interface utilisateur). On écrit des interfaces qui décrivent les relations avec l'extérieur **dans la terminologie de l'application** (les ports), puis des ponts entre le cœur applicatif et chaque domaine technique (les adapters). Le livre rattache explicitement ce dispositif à la « couche anticorruption » d'Evans (p. 48). Les ponts implémentent les interfaces du modèle applicatif et font la correspondance entre objets applicatifs et objets techniques — par exemple mapper un objet carnet d'ordres vers des instructions SQL, en interrogeant ses valeurs ou via un outil objet-relationnel comme Hibernate.

La figure 6.1 (« An application's core domain model is mapped onto technical infrastructure », p. 49) illustre ce mapping. `[contenu manquant]`

Cette section pose la cible architecturale, mais laisse ouverte la question opérationnelle : **où exactement placer les interfaces ?** C'est l'objet des heuristiques de second niveau qui suivent.

### Encapsulation et information hiding (p. 49-50)

Le livre insiste sur une distinction que l'usage courant confond : les deux termes désignent des qualités « séparées et largement orthogonales ».

- **Encapsulation** : le comportement d'un objet ne peut être affecté que par son API. Elle contrôle l'ampleur de l'impact d'un changement et garantit qu'il n'existe pas de dépendances inattendues entre composants sans rapport.
- **Information hiding** : l'objet dissimule *comment* il implémente sa fonctionnalité derrière l'abstraction de son API. Elle permet de travailler à un niveau plus haut en ignorant les détails bas niveau sans rapport avec la tâche.

La différence est donc dans ce qui est protégé : l'encapsulation protège **l'effet** (qui peut me changer), le hiding protège **le détail** (ce que je cache). Un objet peut avoir l'un sans l'autre — c'est précisément ce que la fin du chapitre exploite (p. 55-56).

Le signe diagnostique est donné sans ambiguïté : « We're most aware of encapsulation when we haven't got it. » (p. 49). Sur du code mal encapsulé, on passe son temps à tracer les effets possibles d'un changement : où les objets sont créés, quelles données ils partagent, où leurs contenus sont référencés.

Point important et souvent négligé : **les modificateurs de visibilité ne suffisent pas** (p. 50). Un objet peut casser l'encapsulation en partageant des références vers des objets mutables — l'**aliasing**. Le livre concède que l'aliasing est indispensable (sans lui, aucun objet ne communiquerait), mais distingue l'aliasing accidentel, qui couple des parties sans rapport et rend le comportement « mystérieux » et rigide. Les pratiques énoncées : définir des types valeur immuables, éviter variables globales et singletons, copier collections et valeurs mutables au passage entre objets.

### Internals vs. Peers (p. 50-51)

Décider ce qui est dedans et dehors est un acte de design, pas de modélisation. Un objet communique par envoi et réception de messages ; **les objets avec lesquels il communique directement sont ses pairs**. La figure 6.2 (« Objects communicate by sending and receiving messages », p. 50) matérialise ce graphe. `[contenu manquant]`

Le critère de jugement est explicitement utilitaire : la décision affecte la facilité d'usage de l'objet, donc la qualité interne du système. Exposer trop d'internes a une conséquence nommée : **les clients finissent par faire une partie du travail de l'objet**. Le comportement se distribue sur trop d'objets, ils se couplent, et toute modification ruine en cascade. C'est le « train wreck » déjà vu p. 17, dont l'extrait est reproduit p. 51 : une chaîne de getters partant de `master` pour atteindre un `SaveItem` et le désactiver, avec un cast en tête. La phrase à retenir : « Every getter in this example exposes a structural detail. » (p. 51). Chaque getter est une fuite de structure ; changer la manière dont les customisations sont activées obligerait à modifier toute la chaîne intermédiaire.

### Different Levels of Language (p. 51)

Section brève mais structurante. Les auteurs assument d'écrire de très petites méthodes destinées à rendre le code lisible, nommées pour que **le code appelant** se lise naturellement, sans se conformer aux conventions externes, puisque ces méthodes n'existent que pour servir d'autres lignes. L'exemple cité vient d'un test : `allowing(sniperListener).sniperStateChanged(with(aSniperThatIs(BIDDING)))`. `aSniperThatIs()` construit une valeur passée à `with()` ; son nom décrit son intention dans ce contexte. Le livre parle d'« a very small embedded language ».

Puis l'observation la plus utile du chapitre, parce qu'elle lève une contradiction apparente : **le style change avec l'échelle**. Entre objets, style « message passing » ; à l'intérieur d'un objet, style plutôt fonctionnel — comportement construit à partir de méthodes et de valeurs sans effet de bord. L'immuabilité locale est présentée comme un choix de sûreté : « a little immutability within the implementation of a class leads to much safer code » (p. 51).

Cette double échelle reviendra au chapitre 7 avec les deux couches (implémentation / déclarative) : le livre admet explicitement plusieurs régimes de style selon le niveau où l'on écrit.

### No And's, Or's, or But's (p. 51-52)

L'heuristique est un test de formulation : on doit pouvoir décrire ce que fait un objet **sans conjonction**. Si l'on ajoute des propositions à la description, l'objet est probablement à découper en objets collaborateurs, « usually one for each clause ». Le principe invoqué est la single responsibility de Martin.

Deux remarques de fidélité. D'abord, le titre annonce trois conjonctions mais le corps n'en cite que deux — « and », « or » (p. 52) ; le « but » du titre n'est pas repris explicitement. Ensuite, le test porte sur **la description**, pas sur le code : c'est un test de langage, ce qui le rend praticable en revue sans instrument.

Le principe s'applique aussi quand on **regroupe** : si l'on empaquette le comportement de plusieurs objets dans une construction unique, il faut encore pouvoir en décrire la responsabilité clairement. Le livre renvoie ici au composite et à l'indépendance au contexte — les deux sections qui suivent.

### Object Peer Stereotypes (p. 52-53)

Question posée : puisque les objets ont une responsabilité unique et communiquent par messages, **que se disent-ils ?** La réponse est une typologie lâche en trois relations.

**Dépendances.** Services requis pour s'acquitter de ses responsabilités ; l'objet ne peut pas fonctionner sans. Deux exigences fortes : il ne doit pas être possible de créer l'objet sans elles, et il ne doit pas exister de valeur par défaut sûre. Exemple : un paquet graphique a besoin d'un écran ou d'un canevas ; cela n'a pas de sens sans.

**Notifications.** Pairs à tenir au courant de l'activité de l'objet, notifiés à chaque changement d'état ou action significative. « Fire and forget » : l'objet ne sait pas et ne se soucie pas de qui écoute. Leur intérêt est le découplage — un bouton promet de notifier ses listeners sans savoir ce qu'ils feront, et les listeners attendent d'être appelés sans rien connaître du dispatch d'événements de l'interface.

**Ajustements.** Pairs qui adaptent le comportement de l'objet aux besoins plus larges du système : objets de politique qui décident à sa place (le pattern STRATEGY), et parties constitutives si l'objet est un COMPOSITE. Exemple : un `JTable` Swing demande à un `TableCellRenderer` de dessiner une valeur de cellule ; changer le renderer change la présentation (RGB plutôt que HSB).

Trois précautions, toutes explicitement formulées, empêchent de lire ce tableau comme une classification :

1. Ce sont « only heuristics to help us think about the design, not hard rules » — il ne faut pas s'obséder sur la bonne catégorie (p. 53).
2. **Le contexte décide.** Un journal d'audit peut être une dépendance là où l'audit est une obligation légale (aucun objet ne doit exister sans trace), et une notification là où l'audit est un choix de l'utilisateur (les objets fonctionnent parfaitement sans) (p. 53). Le même type de collaborateur change de stéréotype selon l'application.
3. La différence opérationnelle est la **directionnalité** : « notifications are one-way » (p. 53). Un listener de notification ne peut ni retourner de valeur, ni rappeler l'appelant, ni lever d'exception, car d'autres listeners suivent dans la chaîne. Une dépendance ou un ajustement, relation directe, peut faire les trois.

C'est le point le plus exploitable de la section : le stéréotype n'est pas une étiquette décorative, il contraint une signature. Si un listener doit retourner une valeur, ce n'est pas une notification.

### « New or new not. There is no try. » (p. 53)

Formule attribuée à Yoda en note. Règle : **toujours créer un objet valide**. Pour les dépendances, cela signifie les passer au constructeur — elles sont requises, il est inutile de créer une instance avant qu'elles soient disponibles, et le constructeur inscrit la contrainte dans la définition de l'objet.

La justification est un scénario de maintenance précis : créer partiellement un objet puis le compléter par des setters est fragile, car le programmeur doit se souvenir de tout initialiser. Quand l'objet gagne une dépendance, **le code client existant compile toujours** alors qu'il ne construit plus une instance valide — au mieux `NullPointerException`, au pire un échec trompeur (p. 53). C'est l'argument le plus concret du chapitre contre l'injection par propriétés.

Pour les deux autres stéréotypes, la contrainte se relâche : notifications et ajustements peuvent passer au constructeur par commodité, ou être initialisés à des défauts sûrs puis remplacés — un ajustement à une valeur courante, une notification à un objet nul (null object) ou à une collection vide. Le livre souligne la dissymétrie : **il n'existe pas de défaut sûr pour une dépendance** (p. 53). On ajoute ensuite des méthodes pour changer ces défauts et pour ajouter ou retirer des listeners.

### Composite Simpler Than the Sum of Its Parts (p. 53-54)

Tout objet, sauf les primitifs du langage, est composé d'autres objets. La règle : le nouveau type doit exhiber un comportement **plus simple** que l'ensemble de ses parties prises ensemble. Son API doit cacher l'existence des composants et leurs interactions, et exposer une abstraction plus simple à ses pairs. L'analogie mécanique est précise : une horloge a deux ou trois aiguilles en sortie, une molette en entrée, et empaquette des dizaines de pièces mobiles.

Le cas logiciel est un éditeur de montants avec deux sous-composants, montant et devise. Trois versions de l'API sont comparées :

1. Deux getters puis deux setters sur les champs internes : le client pilote explicitement la structure, et l'API est aussi compliquée que celle des composants réunis.
2. Des setters de champs (`setAmountField`, `setCurrencyField`) : la convention « Tell, Don't Ask » est respectée à la lettre, **et pourtant la structure interne reste exposée** — le client doit toujours gérer deux valeurs.
3. `moneyEditor.setValue(money)` : tout ce qui concerne l'affichage et l'édition du montant est caché, et le code client se réduit à une ligne.

Le livre en tire une règle de pouce encadrée : « The API of a composite object should not be more complicated than that of any of its components. » (p. 54). L'étape 2 est la plus instructive : elle montre qu'obéir à Tell, Don't Ask ne suffit pas — le livre le dit explicitement, la convention « is not a strong enough rule by itself » (p. 54). Ce qui compte est le **nombre de concepts** que le client doit manipuler, pas la forme grammaticale de l'appel.

Les composites peuvent eux-mêmes servir de composants dans des composites plus vastes : la règle contribue alors à élever le niveau d'abstraction à mesure que le code grandit.

### Context Independence (p. 54-55)

Règle complémentaire, et symétrique : là où « composite plus simple » dit si l'objet cache assez, l'indépendance au contexte dit s'il cache **trop, ou la mauvaise chose** (p. 54). Un objet indépendant du contexte n'a aucune connaissance inscrite en dur du système dans lequel il s'exécute ; on peut donc le transporter dans de nouvelles situations.

Conséquence mécanique : tout ce que l'objet doit savoir de son environnement doit être **passé en entrée**, de façon « permanente » (à la construction) ou « transitoire » (à la méthode qui en a besoin). Le livre qualifie cette approche de « paternaliste » : chaque objet reçoit juste assez d'information pour faire son travail, enveloppée dans une abstraction qui correspond à son vocabulaire. La chaîne d'objets finit par rencontrer une **frontière de processus**, seul endroit où le système trouve les détails externes : noms d'hôtes, ports, événements d'interface.

Effet sur la structure : les relations deviennent explicites et définies **séparément des objets**. Double bénéfice — les objets sont simplifiés (ils ne gèrent pas leurs relations), et la gestion des relations est simplifiée (les objets de même échelle sont souvent créés et composés aux mêmes endroits, typiquement dans des fabriques de la couche de mapping).

**One Domain Vocabulary (p. 55).** Corollaire : une classe qui emploie des termes de plusieurs domaines viole probablement l'indépendance au contexte, sauf si elle fait partie d'une couche de pont. C'est le critère de détection le plus simple de tout le chapitre, et il est vérifiable par simple lecture des noms.

La conclusion de la section est un programme de maintenance : l'indépendance au contexte conduit à des objets cohérents réutilisables dans d'autres contextes, et à des systèmes qu'on modifie « en reconfigurant la façon dont leurs objets sont composés » (p. 55).

### Hiding the Right Information (p. 55-56)

Section de synthèse, et la plus fine. L'encapsulation est presque toujours bonne, mais l'information peut être cachée au mauvais endroit, ce qui rend le code difficile à comprendre, à intégrer, ou à composer. La défense proposée est **langagière** : distinguer les deux concepts dans la discussion de design. Deux énoncés apparemment raisonnables sont reformulés :

- « Encapsulate the data structure for the cache in the `CachingAuctionLoader` class » devient « Hide the data structure used for the cache in the `CachingAuctionLoader` class » — le recadrage tient.
- « Encapsulate the name of the application's log file in the `PricingPolicy` class » devient « Hide the name of the application's log file in the `PricingPolicy` class » — et le recadrage révèle l'absurdité.

Le raisonnement : l'indépendance au contexte dit qu'on n'a « no business » de cacher les détails du fichier de log dans `PricingPolicy` — ce sont des concepts de niveaux différents dans la structure « poupée russe » des domaines imbriqués (p. 56). Si le nom du fichier est nécessaire, il faut l'empaqueter et le passer depuis un niveau qui comprend la configuration externe.

La leçon méthodologique vaut d'être isolée : **renommer le verbe révèle l'erreur**. « Encapsuler » sonne toujours vertueux ; « cacher » force à demander *cacher quoi, à qui, à quel niveau*. C'est un test de vocabulaire, pas de code.

### An Opinionated View (p. 56)

Clôture brève : le livre a décrit ce qu'il tient pour du bon design orienté objet parce que cela sous-tend son approche de développement et permet d'écrire du code qui grandit et s'adapte. Le chapitre 7 montrera comment le TDD sert ces principes.

## Chapitre 7 — Achieving Object-Oriented Design (p. 57-67)

### How Writing a Test First Helps the Design (p. 57)

Rappel du cadre : les principes du chapitre 6 servent à trouver les bonnes frontières pour qu'un objet « plays well with its neighbors » — l'appelant veut savoir ce que l'objet fait et de quoi il dépend, pas comment il marche. Un système bâti sur de tels composants reste reconfigurable.

Trois aspects du TDD produisent cet effet, et il faut les distinguer parce qu'ils n'agissent pas au même moment :

1. **Décrire avant de considérer le comment.** Écrire le test oblige à formuler l'intention avant l'implémentation, ce qui maintient le bon niveau d'abstraction. Test de salubrité : « If the intention of the unit test is unclear then we're probably mixing up concepts and not ready to start coding » (p. 57). Le test forcé aide aussi au hiding, puisqu'il faut décider ce qui doit être visible de l'extérieur.
2. **La taille du test comme mesure de la taille du composant.** Pour rester compréhensible, un test unitaire doit rester court. Des tests de dizaines de lignes qui enterrent leur objet sous le montage signalent un composant trop gros : « Such tests tell us that the component they're testing is too large » (p. 57). Le découpage fait apparaître la structure implicite et permet des tests plus simples pour les objets extraits.
3. **Le montage force la déclaration des dépendances.** Construire l'objet pour le test oblige à connaître ses dépendances, ce qui pousse à l'indépendance au contexte : « a unit test is just another context » (p. 57). Un objet aux dépendances implicites ou trop nombreuses est pénible à préparer — et cette pénibilité est traitée comme un défaut à corriger, pas comme un coût à absorber.

Ce troisième point est le pont conceptuel du chapitre : **la difficulté de test est une mesure de couplage**, pas une fatalité de l'outillage.

### Communication over Classification (p. 58)

Le système en marche est un réseau d'objets communicants ; l'effort de design porte donc sur la collaboration, pas sur la hiérarchie. Le livre ne méprise pas la structure de classes — il la juge moins importante : « we think the communication patterns between objects are more important » (p. 58).

Les interfaces Java décrivent les messages disponibles, mais **pas les protocoles** : ni les relations entre interfaces, ni les contraintes entre méthodes d'une même interface. Le langage laisse donc une partie significative du design implicite. C'est le vide que le mock vient combler.

**Interface et protocole (p. 58).** Steve Freeman rapporte une distinction entendue en conférence : « an interface describes whether two components will fit together, while a protocol describes whether they will work together. » L'image est mécanique et juste : la forme du connecteur ne dit rien de la séquence d'usage.

Le TDD avec mocks rend ces protocoles visibles, à la fois comme outil de découverte pendant le développement et comme description en relecture. L'exemple cité est un test du chapitre 3 : étant donné un message de clôture, le traducteur doit appeler `listener.auctionClosed()` exactement une fois — et rien d'autre. L'interface a d'autres méthodes ; le test dit que le protocole exige cet appel seul. **Le test est plus précis que le type**, et c'est précisément ce que le type ne peut pas exprimer.

La section referme la boucle avec le hiding : on mocke les pairs — dépendances, notifications, ajustements — mais pas les internes. Un test maladroit ou obscur est un indice : trop d'implémentation exposée, responsabilités mal réparties entre l'objet et ses voisins (p. 58). Le critère de répartition reste celui du chapitre 6.

### Value Types (p. 59-60)

Rappel de la distinction de la p. 13 : les valeurs sont immuables, plus simples, sans identité signifiante ; les objets ont un état, donc une identité et des relations.

Thèse : plus on écrit de code, plus on est convaincu qu'il faut **définir des types pour représenter les concepts valeur du domaine, même s'ils ne font presque rien**. Trois bénéfices :

1. Un modèle de domaine cohérent et auto-explicatif.
2. La recherche : un type `Item` plutôt qu'une `String` permet de trouver tout le code concerné par un changement sans remonter les appels. Argument de navigation, pas d'élégance.
3. La sûreté de sens : l'exemple est le Mars Climate Orbiter, détruit en 1999 parce que, entre autres, la navigation confondait unités métriques et impériales — pieds et mètres sont tous deux des nombres, mais ce ne sont pas la même chose (p. 59).

Quatrième bénéfice, le plus orienté design : dès qu'un type existe pour un concept, il devient un **endroit naturel pour accrocher du comportement**, ce qui évite de disperser le comportement lié dans le code.

Trois techniques d'introduction, nommées avec une allitération assumée :

- **Breaking out (p. 59).** Quand le code d'un objet devient complexe, c'est souvent le signe qu'il implémente plusieurs préoccupations : on extrait des unités de comportement cohérentes dans des types auxiliaires. Exemple annoncé : découper un traducteur de messages en un analyseur de chaîne et un interpréteur du résultat (p. 135).
- **Budding off (p. 59).** Pour marquer un nouveau concept du domaine, on introduit un type *placeholder* qui enveloppe un seul champ, ou aucun. Le type se remplit à mesure que le code grandit ; chaque type ajouté élève le niveau d'abstraction.
- **Bundling up (p. 59-60).** Quand un groupe de valeurs est toujours utilisé ensemble, c'est une suggestion qu'il manque une construction. Premier pas : un type à champs publics fixes — **donner un nom au groupe suffit à révéler le concept manquant**. Ensuite on y migre du comportement, ce qui peut aboutir à cacher les champs derrière une interface propre et satisfaire la règle du composite.

Une asymétrie est signalée explicitement et mérite d'être retenue : « the discovery of value types is usually motivated by trying to follow our design principles, rather than by responding to code stresses when writing tests » (p. 60). Les types valeur viennent du design ; les objets, de la pression des tests. Les deux moteurs ne sont pas interchangeables.

### Where Do Objects Come From? (p. 60)

Les catégories de découverte d'objets sont les mêmes — le livre parle de les avoir « shoehorned » dans les mêmes noms — mais la guidance vient cette fois du test unitaire, et elle pèse davantage. Les trois sections suivantes reprennent donc breaking out, budding off et bundling up, cette fois pour les objets.

#### Breaking Out : d'un gros objet vers un groupe de collaborateurs (p. 60-61)

Situation de départ : on démarre une zone de code neuve en **suspendant temporairement le jugement de design**, pour acquérir de l'expérience et tester sa compréhension des API externes contre lesquelles on développe. Puis le code devient trop complexe, et on extrait des unités cohérentes en objets collaborateurs testables indépendamment. Effet secondaire utile : extraire un objet force à regarder ses dépendances.

Deux réserves sur le report du nettoyage, toutes deux formulées comme des risques :

1. **Combien de temps attendre.** Sous pression, il est tentant de laisser le code non structuré (« after all, it works and it's just one class… »). Le livre a vu trop de code dont l'intention n'était pas claire, et dont le coût de nettoyage est arrivé au pire moment.
2. **Le code comme spike.** Parfois mieux vaut traiter ce code comme une exploration : une fois qu'on sait quoi faire, on le jette et on le réimplémente proprement. « Code isn't sacred just because it exists, and the second time won't take as long » (p. 60).

Encadré « The Tests Say… » : découper un objet s'il devient trop gros pour être testé facilement, ou si ses échecs de test deviennent difficiles à interpréter ; puis tester les nouvelles parties séparément (p. 60). Noter le critère : **l'interprétation des échecs**, pas seulement la taille.

Exemple annoncé (p. 61) : en extrayant `AuctionMessageTranslator`, on évite d'y inclure l'interaction avec `MainWindow`, qui lui donnerait trop de responsabilités. L'examen du comportement du nouveau type révèle une dépendance manquante, `AuctionEventListener`, définie pendant l'écriture des tests ; `Main` fournit ensuite une implémentation. Le résultat satisfait les deux heuristiques du chapitre 6 : séparation des préoccupations (traduction des messages séparée de l'affichage) et abstraction d'un concept du domaine.

#### Budding Off : définir un service et l'objet qui le fournit (p. 61-62)

Quand le code est plus stable, on découvre des types en les « tirant » (pulling) à l'existence. En ajoutant du comportement à un objet, on constate — principes en main — que la fonctionnalité n'a pas sa place dedans.

Réponse : créer une interface qui définit le service **du point de vue de l'objet client**. On écrit les tests du nouveau comportement comme si le service existait déjà, avec des mocks pour décrire la relation entre l'objet cible et son nouveau collaborateur. C'est ainsi qu'a été introduit `AuctionEventListener`.

Le cycle est décrit pas à pas : implémenter un objet → découvrir qu'il a besoin d'un service rendu par un autre → nommer le service et le mocker dans les tests du client pour clarifier la relation → écrire un objet qui fournit ce service et découvrir, ce faisant, ce dont *il* a besoin → suivre cette chaîne (ou graphe orienté) de collaborations jusqu'à rejoindre des objets existants, les siens ou ceux d'une API tierce. C'est la mise en œuvre de « Develop from the Inputs to the Outputs » (p. 43).

Le nom donné à la démarche est le plus important : **« on-demand » design** — on tire les interfaces et leurs implémentations à partir des besoins du client, plutôt que de pousser (pushing) les fonctionnalités qu'on imagine qu'une classe devrait offrir (p. 61).

Encadré « The Tests Say… » : en écrivant un test, se demander « If this worked, who would know? » Si la bonne réponse n'est pas dans l'objet cible, il est probablement temps d'introduire un collaborateur (p. 61). Question remarquablement opérationnelle : elle déplace la décision de *qui possède le comportement* vers *qui en observerait l'effet*.

Exemple annoncé (p. 62) : `Auction` est introduite au chapitre 13, parce que « faire une enchère » serait une responsabilité supplémentaire pour `AuctionSniper`. On crée un service de mise — une interface sans implémentation — puis un test montrant la relation entre `AuctionSniper` et `Auction`, puis une implémentation concrète, d'abord classe anonyme dans `Main`, ensuite `XMPPAuction`. L'ordre des étapes est significatif : **type d'abord, implémentation jetable ensuite, implémentation réelle en dernier**.

#### Bundling Up : cacher des objets liés dans un contenant (p. 62)

Application directe de la règle du composite (p. 53). Quand un groupe d'objets liés travaille ensemble, on l'empaquette dans un objet contenant, qui cache la complexité derrière une abstraction permettant de programmer plus haut.

Trois effets secondaires bénéfiques sont nommés : il faut **donner un nom**, ce qui aide à comprendre le domaine ; on **délimite les dépendances**, puisqu'on voit les frontières du concept ; on gagne en **précision de test**, car on peut tester le composite directement et utiliser une implémentation mock pour simplifier les tests du code dont il a été extrait — l'interface du rôle ayant bien sûr été ajoutée.

Encadré « The Tests Say… » : quand le test d'un objet devient trop compliqué à monter — trop de pièces mobiles pour atteindre l'état pertinent — envisager d'empaqueter certains collaborateurs (p. 62).

Exemple annoncé (p. 62) : `XMPPAuctionHouse` empaquette tout ce qui touche à l'infrastructure de messagerie, `SniperLauncher` construit et attache un Sniper. Une fois l'extraction faite, les références au comportement Swing dans `SniperLauncher` **ressortent comme inappropriées**, ce qui conduit à `SniperCollector` pour découpler les domaines. C'est un cas où le découpage révèle une faute de vocabulaire de domaine — exactement le critère de la p. 55.

### Identify Relationships with Interfaces (p. 63)

Position assumée : les auteurs utilisent les interfaces Java « more liberally than some other developers », ce qui reflète l'accent mis sur les relations définies par les protocoles de communication. Les interfaces servent à **nommer les rôles** que les objets peuvent jouer et à décrire les messages qu'ils acceptent.

Préférence nette pour des interfaces **aussi étroites que possible, même au prix d'en avoir plus**. Trois raisons :

1. Le rôle est plus évident pour l'objet appelant : moins de méthodes, moins d'ambiguïté sur ce qui est pertinent pour un appel donné et ce qui n'était là que par commodité.
2. Adapters et decorators sont plus faciles à écrire : moins à implémenter.
3. La composition d'objets en est facilitée.

Le lien avec le budding off est explicite : tirer une interface depuis son client évite de divulguer des informations sur ses implémenteurs, ce qui minimise le couplage implicite et garde le code malléable (p. 63). Autrement dit, **l'interface se conçoit côté appelant, pas côté implémenteur** — c'est le même renversement que le « on-demand design ».

**Impl Classes Are Meaningless (p. 63).** Une classe nommée en ajoutant `Impl` à l'unique interface qu'elle implémente est jugée à peine meilleure que le préfixe `I` sur l'interface. « A name like `BookingImpl` is duplication » : il dit exactement la même chose que `implements Booking`, ce qui est un code smell. Le livre traite cette duplication comme il traiterait n'importe quelle autre : à refactorer.

Le remède proposé est de nommer **ce qu'il y a de spécifique** dans l'implémentation : collection bornée, communication HTTP, persistance en base. Une classe de pont est encore plus facile à nommer, puisqu'elle appartient à un domaine et implémente des interfaces d'un autre.

Le cas d'échec est le plus instructif : s'il n'existe vraiment pas de bon nom d'implémentation, c'est peut-être que **l'interface est mal nommée ou mal conçue** — trop de responsabilités, ou nommée d'après son implémentation plutôt que d'après son rôle chez le client, ou encore qu'il s'agit d'une valeur et non d'un objet. Le livre renvoie au symptôme « Don't Mock Values » (p. 237). Le nom d'implémentation devient donc un test de qualité de l'interface.

**Refactor Interfaces Too (p. 63-64).** Une fois les interfaces en place, il faut les traiter comme du code : repérer similarités et différences. Trois situations :

- **Interfaces similaires qui sont un seul concept** : les fusionner. Le bénéfice est la « plug-compatibility » — plus de composants interchangeables, donc un travail à plus haut niveau d'abstraction — avec un avantage secondaire pour le développeur : moins de concepts à comprendre.
- **Interfaces similaires qui sont des concepts différents** : les rendre explicitement distinctes, pour que **le compilateur** garantisse qu'on ne combine pas n'importe quoi. Le moment est aussi propice à reconsidérer les noms : au moins l'une des deux mérite probablement un meilleur nom.
- **Au moment d'implémenter** : si la structure de la classe d'implémentation est confuse, si elle a trop de responsabilités, c'est peut-être que l'interface est elle aussi mal focalisée et devrait être découpée.

La deuxième situation mérite d'être soulignée : le livre fait du **système de types un garde-fou de composition**, pas seulement un document. Rendre deux interfaces distinctes est un acte de design défensif.

### Compose Objects to Describe System Behavior (p. 64-65)

Le TDD unitaire décompose le système en types valeur et en objets de calcul faiblement couplés ; les tests donnent une compréhension de chaque objet et de ses combinaisons possibles. On utilise ensuite les objets de bas niveau comme briques d'objets plus capables — le réseau d'objets du chapitre 2.

L'exemple est jMock, choisi parce qu'il est aussi l'outil : un `Mockery` (contexte de test) contient les attentes ; à l'exécution, il passe les appels faits aux objets mockés à ses `Expectations`, chacune tentant de faire correspondre l'appel. Si une attente correspond, cette partie du test réussit ; si aucune ne correspond, chaque attente rapporte son désaccord et le test échoue. La figure 7.1 (« jMock Expectations are assembled from many objects », p. 64) montre l'assemblage. `[contenu manquant]`

L'avantage revendiqué : une structure applicative **flexible, bâtie avec peu de code**, particulièrement adaptée quand « the code has to support many related scenarios » (p. 64). Pour chaque scénario, on fournit un assemblage différent de composants, soit en pratique un sous-système à brancher sur le reste. Ces designs s'étendent facilement : écrire un composant compatible et l'ajouter — le livre annonce plusieurs nouveaux matchers Hamcrest en partie III.

Le fragment de code montre le montage direct d'une `InvocationExpectation` avec son matcher de paramètres, sa cardinalité, son matcher de méthode et son matcher d'objet. Le listing est dégradé (parenthèse non fermée après `IsInstanceOf(String.class))`) et n'est pas recopié ici.

**Building Up to Higher-Level Programming (p. 65-66).** Le livre anticipe la critique : ce fragment n'explique pas bien ce que l'attente teste. Assemblages d'objets et setters noient l'information qui compte — les objets et leurs relations — dans « a morass of keywords, setters, punctuation ». Relier des objets n'exprime pas l'intention. Le livre écarte au passage l'alternative du fichier XML de configuration, qui ne résout rien (note 2, p. 65).

La réponse est une architecture en **deux couches** :

- **Couche d'implémentation** : le graphe d'objets ; son comportement est le résultat combiné des réponses de ses objets aux événements. C'est le *comment*.
- **Couche déclarative** : construit les objets de la couche d'implémentation à l'aide de petites méthodes « sucre » et d'une syntaxe qui décrivent le but de chaque fragment. C'est le *quoi*. En pratique, un petit langage spécifique au domaine embarqué dans Java — constat tiré de l'expérience jMock (note 3, p. 65).

Point crucial, et cohérent avec « Different Levels of Language » (p. 51) : **les deux couches ont des styles différents, volontairement**. La couche d'implémentation suit les règles objets du chapitre 6 ; la couche déclarative est plus libre — chaînage « train wreck » ou méthodes statiques y sont acceptés s'ils font passer le sens (p. 65). Le train wreck n'est donc pas condamné en soi : il est condamné comme style d'implémentation, pas comme style de description.

L'exemple jMock réécrit (`oneOf(example).doSomething(with(any(String.class)))`) est présenté comme un `Expectations` qui agit en BUILDER : il définit des méthodes sucre qui construisent l'assemblage d'attentes et de matchers et le chargent dans le `Mockery`. La figure 7.2 (« A syntax-layer constructs the interpreter », p. 66) schématise cette couche syntaxique construisant l'interpréteur. `[contenu manquant]`

**Comment cette couche apparaît (p. 66).** Le plus souvent, elle **émerge** d'un refactoring continu et « sans pitié » : on écrit d'abord du code qui compose directement les objets, on extrait la duplication, on ajoute des méthodes auxiliaires pour pousser le bruit syntaxique hors du corps principal et ajouter de l'explication. On surveille les zones obscures et on déplace de la structure jusqu'à ce que ce soit clair. Parfois, on part de la couche déclarative désirée et on descend remplir l'implémentation — comme pour le premier test de bout en bout du chapitre 10.

La finalité est énoncée comme un objectif d'économie : « Our purpose, in the end, is to achieve more with less code » — passer de la programmation en termes de flot de contrôle et de manipulation de données à la composition de programmes à partir de programmes plus petits, l'objet étant la plus petite unité de comportement. Le livre rattache explicitement cela aux pipes Unix et aux couches de langage en Lisp, et regrette de ne pas le voir plus souvent sur le terrain (p. 66).

### And What about Classes? (p. 67)

Le livre reconnaît l'anomalie : dans un ouvrage sur l'objet, il a peu parlé de classes et d'héritage. L'explication est cohérente avec tout ce qui précède : le domaine applicatif a été poussé « dans les interstices entre les objets », c'est-à-dire dans les protocoles de communication.

Trois affirmations à retenir :

1. Les interfaces sont mises en avant parce que **ce sont elles que les autres objets voient**.
2. « an object's type is defined by the roles it plays » (p. 67) — le type n'est pas la classe.
3. Les classes sont un « implementation detail », une manière d'implémenter des types, pas les types eux-mêmes.

Sur l'héritage : les hiérarchies de classes se découvrent en factorisant le comportement commun, mais le livre préfère **refactorer vers la délégation** quand c'est possible, pour la flexibilité et la lisibilité. Nuance importante : les **types valeur** sont moins susceptibles d'utiliser la délégation, puisqu'ils n'ont pas de pairs (p. 67). La règle n'est donc pas « toujours déléguer » ; elle est indexée sur l'existence de pairs.

Une note concède que les forces de design diffèrent dans les langages qui gèrent bien l'héritage multiple, comme Eiffel (note 5, p. 67).

## Chapitre 8 — Building on Third-Party Code (p. 69-71)

### Le problème (p. 69)

Le processus du chapitre 7 — découvrir ce dont les objets ont besoin, écrire interfaces et objets pour y répondre — fonctionne pour de la fonctionnalité neuve. Il finit par rencontrer un besoin mieux servi par du code tiers : API standard, bibliothèque libre, produit éditeur.

Le point critique est énoncé en une ligne : **on ne contrôle pas ce code, donc on ne peut pas guider son design par notre processus**. Le travail se déplace : ce n'est plus le design du tiers, c'est **l'intégration** entre notre design et le code externe. On a une abstraction à implémenter, découverte en développant le reste de la fonctionnalité ; l'API tierce « pushes back » ; il faut trouver le meilleur équilibre entre élégance et usage pratique des idées d'autrui, vérifier qu'on utilise l'API correctement, et ajuster l'abstraction si les hypothèses se révèlent fausses (p. 69).

Ce paragraphe est une concession méthodologique rare dans le livre : le design cesse d'être autonome et devient une négociation.

### Only Mock Types That You Own (p. 69-70)

Titre de section doublé d'un sous-titre plus tranchant : **Don't Mock Types You Can't Change**. L'argument est un empilement de raisons pratiques :

- On n'a pas une compréhension profonde du tiers. Même avec les sources, on n'a rarement le temps de les lire assez pour explorer toutes leurs bizarreries.
- La documentation est souvent incomplète ou fausse.
- Le logiciel peut avoir des bugs qu'il faudra contourner.

Conséquence logique : on sait comment on *veut* que notre abstraction se comporte, mais on ne sait pas si elle le fait vraiment avant de l'avoir testée **en combinaison** avec le code tiers (p. 69).

Second argument, plus structurel : on préfère ne pas modifier le code tiers, même avec les sources, car appliquer des patches privés à chaque version est trop coûteux. Et **si l'on ne peut pas changer une API, on ne peut pas répondre au retour de design des tests unitaires** qui la touchent. Les sonnettes d'alarme sur la lourdeur d'une API externe doivent être supportées telles quelles (p. 69-70).

Trois risques concrets du mock de type tiers :

1. **Complexité du test.** Mocker une bibliothèque externe demande souvent de mettre le code dans un état précis, ce qui produit des tests alambiqués. Le désordre dit que le design n'est pas bon, mais on ne peut pas le corriger : on transporte la complexité dans le code **et** dans le test (p. 70).
2. **Fidélité du double.** Il faut être sûr que le comportement simulé correspond à ce que la bibliothèque fera réellement. Cela dépend de la qualité de la bibliothèque — est-elle spécifiée et implémentée assez bien pour que les tests unitaires soient valides ?
3. **Durabilité.** Même juste une fois, il faut que les tests restent valides lors des montées de version (p. 70).

### Write an Adapter Layer (p. 70-71)

La solution découle du processus déjà décrit : les interfaces des services ont été conçues par TDD **dans le vocabulaire du domaine**, pas dans celui de la bibliothèque. On écrit donc une couche d'objets **ADAPTER** qui implémentent ces interfaces au moyen de l'API tierce. La figure 8.1 (« Mockable adapters to third-party objects », p. 70) montre les adaptateurs mockables devant les objets tiers. `[contenu manquant]`

Deux règles d'économie :

- **Garder la couche aussi mince que possible**, pour minimiser la quantité de code potentiellement fragile et difficile à tester.
- **Tester les adaptateurs par des tests d'intégration ciblés**, pour confirmer la compréhension du fonctionnement de l'API. Ces tests sont peu nombreux relativement aux tests unitaires, donc ils ne doivent pas gêner le build même s'ils sont plus lents que les tests en mémoire (p. 70).

Le bénéfice cumulé est double : un ensemble d'interfaces qui définissent la relation entre l'application et le reste du monde **dans les termes de l'application**, et une pression contre la fuite des concepts techniques bas niveau dans le modèle de domaine. Le livre renvoie au chapitre 25 pour le cas de la persistance.

**Exceptions assumées (p. 71).** Mocker un tiers peut aider dans deux cas précis :

- simuler un comportement difficile à déclencher avec la vraie bibliothèque, par exemple une levée d'exception ;
- vérifier une **séquence** d'appels, par exemple qu'une transaction est annulée en cas d'échec.

Le livre ajoute une limite quantitative : « There should not be many tests like this in a test suite. » Une exception encadrée, pas une porte ouverte.

**Types valeur tiers (p. 71).** Le pattern ne s'applique pas aux valeurs, puisqu'on n'a pas besoin de les mocker. Reste une décision de design : jusqu'où utiliser les types valeur du tiers ? Ils peuvent être si fondamentaux qu'on les emploie directement ; souvent, on veut appliquer les mêmes principes d'isolation que pour les services et **traduire** entre les valeurs du domaine applicatif et celles du domaine externe. La décision n'est donc pas tranchée par le livre — seul le critère (« si fondamentaux ») est donné.

### Mock Application Objects in Integration Tests (p. 71)

Cas particulier, et le plus subtil du chapitre. Les adaptateurs sont normalement passifs, réagissant aux appels de notre code. Mais certains doivent **rappeler** des objets de l'application : les bibliothèques à événements attendent généralement un objet de callback pour notifier.

Le montage est précis : le code applicatif fournit à l'adaptateur son propre callback d'événement, défini dans les termes du domaine applicatif ; l'adaptateur passe à la bibliothèque externe un **callback adaptateur** qui reçoit les événements externes et les traduit pour le callback applicatif (p. 71).

Dans ce cas — et seulement dans ce cas — on utilise des mocks en test d'intégration, et **uniquement pour les interfaces de callback définies dans l'application**, afin de vérifier que l'adaptateur traduit correctement les événements entre domaines. La figure 8.2 (« Using mock objects in integration tests », p. 71) montre ce montage. `[contenu manquant]`

La règle « ne mocker que ce qu'on possède » n'est donc pas « ne jamais mocker en test d'intégration » : elle est **« le mock porte sur notre côté de la frontière, jamais sur le côté tiers »**. C'est la formulation qui rend les deux sections compatibles.

Dernière remarque, qui ouvre le chapitre 26 : le multithreading complique ces tests, car les bibliothèques peuvent démarrer des threads d'arrière-plan pour livrer les événements. La synchronisation est alors un aspect **du design de la couche d'adaptation**, pas un détail de test (p. 71).

## Ce que le livre affirme sans le prouver

- **Le choix de valeur initial n'est pas argumenté.** « We value code that is easy to maintain over code that is easy to write » (p. 47) est posé comme un axiome. Aucune mesure, aucun cas chiffré, aucune discussion du coût de la maintenabilité différée (dette assumée, prototypage, code jetable).
- **Les heuristiques sont invérifiables en tant que telles.** « No And's » demande de juger une *description*, pas du code. Deux personnes peuvent décrire le même objet avec ou sans conjonction selon leur habileté rédactionnelle : l'heuristique mesure le rédacteur autant que le design.
- **Les stéréotypes de pairs sont explicitement des heuristiques** — le livre le concède (p. 53) — et l'exemple de l'audit montre qu'un même collaborateur change de catégorie selon l'application. Ce qui reste solide est la contrainte de directionalité, pas la nomenclature.
- **« Composite plus simple » n'a pas de métrique de simplicité.** L'API ne doit pas être « plus compliquée » que celle des composants : le livre ne dit pas si cela se compte en méthodes, en concepts, en paramètres. L'exemple du `moneyEditor` suggère le nombre de concepts, sans le formaliser.
- **La testabilité comme mesure du couplage** est une inférence, pas un résultat. « Un test pénible = composant trop gros ou mal découpé » (p. 57) ignore les causes alternatives : outillage défaillant, absence de fixtures, domaine intrinsèquement combinatoire.
- **Le spike et la réécriture** reposent sur « the second time won't take as long » (p. 60), assertion d'expérience non étayée, et sans discussion du risque de perte de connaissance tacite.
- **L'économie de code de la couche déclarative** est affirmée (« achieve more with less code », p. 66) sans comptage : la couche ajoute des classes, des méthodes sucre et un langage à maintenir. Le livre ne pèse pas ce coût.
- **« Seuls les types qu'on possède »** est un principe de prudence, pas un théorème. Aucune donnée sur le taux de dérive des mocks de tiers ; les trois risques (p. 70) sont plausibles et bien décrits, mais restent des raisonnements.
- **L'asymétrie types valeur / objets** (« motivée par les principes » contre « motivée par les tests », p. 60) est une observation d'auteurs, sans mécanisme explicatif.
- **Les coûts de l'indépendance au contexte ne sont pas traités.** Plus d'interfaces, plus de fabriques, plus de paramètres à propager : le livre ne discute ni la verbosité, ni le coût de navigation, ni le risque de sur-abstraction.
- **Rien sur la performance, la mémoire, ni le profiling.** Le seul passage sur les threads est un renvoi (p. 71). Rien sur les équipes, la taille du code existant, la migration d'un système hérité — sauf allusions.
- **Le vocabulaire de domaine est supposé disponible.** « One Domain Vocabulary » (p. 55) exige de savoir quel mot appartient à quel domaine ; le livre ne dit pas comment acquérir ce discernement, sinon par l'expérience.

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

### Ce qu'un agent peut vérifier mécaniquement

| Signal dans le code ou le test | Diagnostic que le livre autorise | Geste | Page |
|---|---|---|---|
| Chaîne de getters pour atteindre un objet lointain | Structure interne exposée ; comportement distribué | Demander l'action à l'objet racine | 50-51 |
| Deux setters pour des valeurs qui vont ensemble | API de composite aussi complexe que ses parties | Un setter de valeur complète | 54 |
| Setter appelé après le constructeur pour une dépendance requise | Objet partiellement construit ; pas de défaut sûr possible | Passer la dépendance au constructeur | 53 |
| Listener qui retourne une valeur ou lève une exception | Ce n'est pas une notification | Reclasser en dépendance ou ajustement | 53 |
| Classe nommée `XxxImpl` | Duplication de `implements Xxx` | Nommer la spécificité de l'implémentation | 63 |
| Interface à nombreuses méthodes | Rôle flou ; adapters et decorators coûteux | Scinder ; tirer l'interface depuis le client | 63 |
| Deux interfaces quasi identiques | Un concept ou deux, jamais « un peu » | Fusionner, ou distinguer pour que le compilateur garde | 63-64 |
| Classe mêlant deux lexiques de domaine | Violation probable de l'indépendance au contexte | Déplacer dans un pont, ou paramétrer | 55 |
| Nom de fichier de log, hôte, port en dur dans une classe métier | Information cachée au mauvais niveau | Passer depuis la frontière de processus | 55-56 |
| Test de plusieurs dizaines de lignes, montage illisible | Composant trop gros, ou responsabilités mêlées | Extraire et tester séparément | 57, 60 |
| Mock d'un type de bibliothèque tierce dans un test unitaire | Frontière manquante | Écrire un ADAPTER et tester l'adaptateur en intégration | 69-70 |
| Mock en test d'intégration d'un type tiers | Le mock est du mauvais côté de la frontière | Mocker le callback applicatif | 71 |

### Ce qu'un agent peut conclure avec prudence

- **Qu'une extraction est probablement justifiée** quand un test devient difficile à interpréter ou à monter (p. 57, 60, 62). C'est un indice convergent, pas une preuve.
- **Qu'un objet doit être découpé** quand sa description exige une conjonction (p. 52). L'agent peut produire la description, pas trancher seul sur la frontière métier.
- **Qu'un collaborateur manque** en posant « si cela marchait, qui le saurait ? » (p. 61) — à condition de connaître le domaine.
- **Qu'un type valeur est sous-représenté** quand des `String` ou des `double` portent des concepts distincts (p. 59). Le livre autorise le constat ; il n'autorise pas à décider lesquels.
- **Qu'une couche d'adaptation est absente** quand du vocabulaire technique apparaît dans les signatures du domaine (p. 70).

### Ce qu'un agent ne peut pas conclure

- **« Ce code viole le SRP. »** L'heuristique porte sur la description, pas sur une norme mesurable (p. 52). L'agent peut signaler une description chargée, pas prononcer une violation.
- **« Il faut toujours passer par le constructeur. »** Faux pour les notifications et les ajustements, qui admettent des défauts sûrs — objet nul, collection vide, valeur courante (p. 53).
- **« Tell, Don't Ask suffit. »** Le livre le réfute explicitement : des setters respectent la convention et exposent quand même la structure (p. 54).
- **« Il ne faut jamais mocker un tiers. »** Deux exceptions sont nommées : comportement difficile à déclencher, vérification de séquence d'appels — en petit nombre (p. 71).
- **« Il ne faut jamais mocker en test d'intégration. »** Faux : on mocke le callback applicatif pour vérifier la traduction d'événements (p. 71).
- **« Le train wreck est toujours une faute. »** Le chaînage est admis dans la couche déclarative, où il sert la lisibilité (p. 65). La condamnation vise la couche d'implémentation.
- **« Une interface étroite est meilleure. »** Le livre préfère les interfaces étroites (p. 63) mais ne quantifie pas ; une interface d'une méthode peut être un éclatement excessif du même concept.
- **« L'héritage est mauvais. »** Le livre préfère la délégation « quand c'est possible » (p. 67), et rappelle que les types valeur n'ont pas de pairs, donc pas de raison de déléguer.
- **« Le design doit être décidé avant d'écrire. »** Le livre assume au contraire de suspendre le jugement au démarrage d'une zone neuve, puis de nettoyer — avec deux réserves explicites sur le délai (p. 60).
- **« Un test qui mocke beaucoup est un bon test. »** Le livre juge un test maladroit comme un signal de design, pas comme une garantie (p. 58).

### Trois questions à poser à une revue

1. **Qui sait quoi ?** Pour chaque donnée en dur dans l'objet (nom d'hôte, chemin, politique), se demander depuis quel niveau elle devrait être passée (p. 56).
2. **Qui parle à qui, et dans quel sens ?** Si un « listener » rend une valeur, le stéréotype est faux et la signature le trahit (p. 53).
3. **Qu'est-ce qui n'est pas à nous dans ce test ?** S'il y a un mock de type tiers, la frontière est au mauvais endroit — sauf callback applicatif (p. 69-71).
