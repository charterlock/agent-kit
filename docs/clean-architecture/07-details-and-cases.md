# Chapitres 26 à 34 — Détails et cas (p. 219-292)

La première moitié du livre trace la règle et les frontières. Celle-ci applique la règle à tout ce qui n'est **pas** l'architecture : le point d'entrée, les services, les tests, le firmware, la base de données, le web, les frameworks. Le mouvement est chaque fois le même : prendre un élément que l'industrie croit structurant, montrer qu'il est un **mécanisme**, et le repousser dans les cercles externes. Le chapitre 33 fait la synthèse sur un cas complet ; le chapitre 34 examine ce que la règle devient une fois traduite en packages.

Deux chapitres sur neuf ne sont pas de Robert Martin, et cela change le ton : le chapitre 29, **Clean Embedded Architecture**, est signé **James Grenning** (p. 237) et applique les principes au firmware avec une autorité d'ingénieur embarqué ; le chapitre 34, **The Missing Chapter**, est signé **Simon Brown** (p. 275). Brown approuve SOLID, REP, CCP et CRP, mais tire une conclusion différente sur l'organisation du code — et propose une définition du **composant** qui n'est pas celle de Martin (p. 284-285). C'est la seule véritable divergence interne du livre.

Un fil commun : aucun de ces chapitres ne dit qu'il faut ignorer les services, les bases, le web ou les frameworks. Tous disent qu'il faut les **utiliser sans les laisser définir la structure**. La différence entre un détail et une architecture n'est pas l'importance technique ; c'est la direction des dépendances. Les figures ne sont pas reproduites dans l'extraction ; les descriptions viennent du texte.

---

## 1. The Main Component — « the ultimate detail » (p. 219-223)

> « The Main component is the ultimate detail—the lowest-level policy. » (p. 219)

Le paradoxe est apparent : `Main` est à la fois le point le plus **concret** du système et celui qui a le plus de **pouvoir**. Il crée les factories, les strategies et les facilities globales, puis passe la main aux portions abstraites de haut niveau. Rien, « other than the operating system » (p. 219), n'en dépend. C'est donc un composant de la couche la plus basse au sens de la politique, mais situé dans le cercle le plus externe.

### Ce que `Main` fait, et ce qu'il ne fait pas

| `Main` fait | `Main` ne fait pas |
|---|---|
| créer les factories, strategies, objets globaux | contenir les règles métier |
| recevoir l'injection du conteneur DI, puis distribuer les dépendances **sans** le conteneur (p. 219-220) | laisser le conteneur envahir les objets métier |
| charger la configuration, les chaînes, les paramètres concrets (p. 220-221) | laisser ces chaînes remonter dans le cœur |
| démarrer le flot et interpréter les entrées grossières (p. 221-222) | implémenter les cas d'usage |
| exister en plusieurs exemplaires, un par configuration (p. 223) | être unique |

L'exemple de *Hunt the Wumpus* (p. 220-223) est instructif parce qu'il est volontairement sale. `Main` charge les tableaux de chaînes (`environments`, `shapes`, `cavernTypes`, `adornments`) que le corps du programme ne doit pas connaître. Il appelle `HtwFactory.makeGame("htw.game.HuntTheWumpusFacade", new Main())` : le nom de la classe est passé **en chaîne** parce que cette classe est encore plus sale que `Main`, ce qui évite de recompiler et redéployer `Main` quand elle change (p. 221). Il crée le flux d'entrée, tient la boucle principale, traduit `e`, `w`, `n`, `s`, `r`, `sw`… en commandes, puis délègue tout le traitement aux composants de plus haut niveau (p. 221-222). Il construit aussi la carte (p. 222-223).

### La conclusion : un plugin, pas un étage

`Main` est « a plugin to the application—a plugin that sets up the initial conditions and configurations » (p. 223). Conséquence pratique : il peut y avoir **plusieurs** `Main`, un pour Dev, un pour Test, un pour Production, un par pays, par juridiction ou par client. Le problème de configuration cesse d'être un problème d'architecture : il devient un problème de choix de plugin derrière une frontière (p. 223).

**Lecture d'agent** : dans un dépôt, `main`, `bootstrap`, `App`, `Program` ou `cmd/` sont des zones franches. On peut y mettre du concret, des lectures d'environnement, des câblages. On ne peut pas y mettre une règle métier, ni faire dépendre un module de domaine de ce point d'entrée. Le test de propreté est simple : supprimer `Main` ne doit casser aucun test de règle métier.

---

## 2. Services: Great and Small (p. 224-232)

### 2.1 L'architecture de service n'est pas une architecture

> « The architecture of a system is defined by boundaries that separate high-level policy from low-level detail and follow the Dependency Rule. » (p. 224-225)

Martin attaque frontalement l'idée que « faire des services » soit une architecture : « This is patently untrue » (p. 224). Des services qui ne font que séparer des comportements applicatifs sont « little more than expensive function calls » (p. 225) et n'ont aucune signification architecturale. Il concède aussitôt que tous les services n'ont pas besoin d'être significatifs : séparer des fonctionnalités entre processus et plateformes a de vrais bénéfices, que la règle de dépendance soit respectée ou non. Simplement, ces bénéfices ne définissent pas une architecture. L'analogie est celle des appels de fonctions dans un monolithe : les services sont « just function calls across process and/or platform boundaries » (p. 225) ; certains comptent, d'autres non.

### 2.2 Les deux promesses et leur part de vérité

| Promesse | Ce que le livre répond | Page |
|---|---|---|
| Découplage fort | découplés au niveau des variables, mais **fortement couplés par les données partagées** et les ressources communes | 225-226 |
| Interfaces mieux définies | pas plus formelles, rigoureuses ou mieux définies que des interfaces de fonctions | 226 |
| Développement et déploiement indépendants | il faut coordonner dès qu'un couplage de données ou de comportement existe | 226 |
| Scalabilité par le nombre de services | les monolithes et les architectures à composants scalent aussi ; l'histoire le montre | 226 |
| Absence de préoccupations transverses | une feature comme la livraison de chatons traverse **tous** les services | 227-228 |

Le point le plus opérationnel est le couplage par les données : ajouter un champ à un enregistrement partagé oblige chaque service qui l'utilise à changer, et tous doivent s'accorder sur son interprétation (p. 225-226). L'interface « bien définie » ne protège de rien : elle est du même ordre qu'une signature de fonction.

### 2.3 Le problème des chatons

Le cas d'école (p. 226-228) : un agrégateur de taxis découpé en `TaxiUI`, `TaxiFinder`, `TaxiSuppliers`, `TaxiSelector`, `TaxiDispatcher`. Le marketing annonce une livraison de chatons : un taxi proche récupère le chaton à un point de collecte et le livre. Certains chauffeurs sont allergiques ; un véhicule ayant transporté un chaton dans les trois derniers jours ne doit pas être proposé à un client allergique. Combien de services changent ? « **All of them** » (p. 228). Développement et déploiement doivent être étroitement coordonnés : les services sont couplés.

C'est le problème des **préoccupations transverses**. Il n'est pas propre aux services : toute décomposition fonctionnelle y est vulnérable. Mais le découpage en services le rend plus visible et plus coûteux, parce qu'il ajoute la coordination des déploiements à la coordination du code.

### 2.4 La réponse objet, puis la réponse composant

Avec SOLID, on aurait créé des classes extensibles polymorphiquement (p. 228). Les classes correspondent aux services, mais les dépendances suivent la règle ; la logique commune reste dans les classes de base, et les parties spécifiques aux **courses** et aux **chatons** deviennent deux composants qui surchargent ces bases par Template Method ou Strategy. Les factories sont sous le contrôle de l'UI. Seul `TaxiUI` doit changer ; un nouveau `.jar`, `.gem` ou `.dll` est ajouté et chargé à l'exécution (p. 228-229).

Et l'on peut faire la même chose **à l'intérieur** d'un service : un service n'a pas besoin d'être un petit monolithe. On le conçoit avec SOLID et une structure de composants ; une nouvelle feature est un fichier de plus sur le load path, ce qui respecte l'Open-Closed Principle (p. 229-230).

### 2.5 Où passent les frontières

La phrase centrale du chapitre :

> « Architectural boundaries do not fall between services. Rather, those boundaries run through the services, dividing them into components. » (p. 231)

Autrement dit, un service peut être un seul composant entouré d'une frontière, ou plusieurs composants séparés par des frontières ; dans de rares cas, client et service sont si couplés que l'ensemble n'a aucune signification architecturale (p. 231-232). La note de bas de page est un avertissement de terrain : le nombre de micro-services sera à peu près égal au nombre de programmeurs (p. 232), et la rareté des cas sans signification est démentie par l'expérience (p. 232, n. 2).

**Lecture d'agent** : un service n'est pas une unité d'architecture, c'est une unité de **déploiement et de communication**. La question à poser n'est jamais « combien de services ? » mais « où sont les frontières qui séparent la politique du détail, et les dépendances les traversent-elles dans le bon sens ? ».

---
## 3. The Test Boundary (p. 233-236)

> « The tests are part of the system. » (p. 233)

Martin commence par la confusion ordinaire : les tests sont-ils dans le système ou hors de lui ? unitaires ou d'intégration ? d'acceptation, fonctionnels, Cucumber, TDD, BDD, de composant ? Il refuse le débat : « From an architectural point of view, all tests are the same » (p. 234). Un test TDD minuscule et un test FitNesse ou Cucumber de grande taille sont architecturalement équivalents.

### Les tests comme composant

| Propriété | Conséquence |
|---|---|
| Ils suivent la règle de dépendance | ils dépendent toujours vers l'intérieur, du code testé (p. 234) |
| Ils forment le cercle le plus externe | rien dans le système ne dépend d'eux (p. 234) |
| Ils sont déployables indépendamment | le plus souvent sur un système de test, pas en production (p. 234) |
| Ils sont le composant le plus isolé | inutiles au fonctionnement ; aucun utilisateur n'en dépend (p. 234) |
| Ils servent le développement, pas l'exploitation | et pourtant ce sont des composants à part entière (p. 234) |

La formule à retenir : « they represent the model that all other system components should follow » (p. 234). Un composant qui dépend vers l'intérieur, que personne ne connaît, et qu'on peut déployer seul : c'est la définition d'un bon composant externe.

### Design for testability

La vue catastrophique consiste à croire que les tests sont hors du design (p. 234). Des tests mal intégrés sont fragiles et rendent le système rigide. Le mécanisme est le couplage : un test fortement couplé au système doit changer avec lui, et un changement trivial peut casser des centaines ou des milliers de tests — le **Fragile Tests Problem** (p. 234).

L'exemple est une suite qui vérifie les règles métier à travers l'interface graphique : elle se connecte, navigue dans les pages, puis contrôle. Toute modification de la page de login ou de la navigation casse un nombre considérable de tests (p. 234-235). Effet pervers : les développeurs résistent aux changements légitimes parce qu'ils savent qu'ils vont déclencher une avalanche d'échecs. Le test fragile ne protège pas le système ; il le fige.

> « Don't depend on volatile things. » (p. 235)

C'est la première règle du design, pas seulement du test. Les GUI sont volatiles ; une suite qui passe par la GUI **doit** être fragile. Il faut donc concevoir le système et les tests pour que les règles métier se testent sans GUI.

### L'API de test

La solution est une API dédiée aux tests, dotée de « superpowers » : contourner les contraintes de sécurité, éviter les ressources coûteuses (bases de données), forcer le système dans un état testable (p. 235). Cette API est un sur-ensemble des **interactors** et des **interface adapters** utilisés par l'UI.

Son but n'est pas seulement de détacher les tests de l'UI, mais de découpler la **structure des tests** de la **structure de l'application** (p. 235). C'est le **couplage structurel**, « one of the strongest, and most insidious, forms of test coupling » (p. 235) : une classe de test par classe de production, une méthode de test par méthode de production. Le moindre changement de structure casse la suite.

L'API de test cache la structure. Elle permet deux évolutions séparées : le code de production se refactorise sans casser les tests, les tests se refactorisent sans toucher au code. Cette séparation est nécessaire parce que les tests deviennent avec le temps de plus en plus **concrets et spécifiques**, tandis que le code de production devient de plus en plus **abstrait et général** (p. 236). Le couplage structurel empêche cette double maturation.

**Sécurité** : les superpouvoirs de l'API de test seraient dangereux en production ; si c'est une préoccupation, l'API et les parties dangereuses vivent dans un composant séparé, déployable indépendamment (p. 236).

---

## 4. Clean Embedded Architecture (p. 237-253) — par James Grenning

Le chapitre s'ouvre sur une citation de Doug Schmidt : « Although software does not wear out, firmware and hardware become obsolete, thereby requiring software modifications » (p. 237). Grenning en tire une phrase qui vaut pour tout le livre :

> le logiciel peut être « destroyed from within by unmanaged dependencies on firmware and hardware » (p. 238).

### 4.1 Le firmware est un détail

Les définitions courantes — firmware = code en ROM, EPROM ou flash ; programme gravé sur un dispositif — sont fausses ou obsolètes pour Grenning. Le firmware n'est pas défini par son lieu de stockage, mais par **ce dont il dépend** et par la difficulté de le changer quand le matériel évolue (p. 238). Le matériel évolue : il faut structurer le code embarqué en conséquence.

La thèse pratique : « what we really need is less firmware and more software » (p. 238). Et le firmware n'est pas l'affaire des seuls embarqués : un développeur non embarqué écrit du firmware quand il enfouit du SQL dans son code, quand il répand des dépendances de plateforme, quand un développeur Android ne sépare pas la logique métier de l'API Android (p. 238).

Deux exemples d'école (p. 239) :

- un sous-système de communications passant de TDM à VoIP, dont le code legacy entremêlé servait de **spécification** au nouveau produit : l'implémentation ne séparait pas la technologie d'appel de la logique métier, tout le produit était devenu firmware ;
- un processeur de messages qui connaît le format, parse et distribue — mais vit dans le même fichier que le code du contrôleur UART. Le processeur de messages est pollué par les détails du matériel : « The message processor is denied the opportunity to become software » (p. 239).

### 4.2 L'App-titude test

Grenning reprend les trois activités de Kent Beck (p. 240) :

1. « First make it work. » — sans ça, l'entreprise est morte.
2. « Then make it right. » — refactorer pour que les autres comprennent et puissent faire évoluer.
3. « Then make it fast. » — pour la performance **nécessaire**, pas pour la micro-optimisation systématique.

Le code embarqué qu'il observe s'arrête souvent à l'étape 1, avec une obsession de l'étape 3 ajoutée sous forme de micro-optimisations partout (p. 240). L'**App-titude test** est le test que passe un programmeur qui se contente de faire marcher l'application : il le passe, mais cela ne dit rien de la qualité de l'architecture.

La démonstration est un fichier unique où se mélangent `ISR(TIMER1_vect)`, `calc_RPM`, `btn_Handler`, `Read_RawData`, `Load_FLASH_Setup`, `bytes2float`, `Sensor_init`… (p. 240-241). Grenning les regroupe par préoccupation : logique de domaine, initialisation matérielle, réaction au bouton, lecture A/D, stockage persistant. Et il relève une fonction qui ne fait pas ce que son nom annonce : `Sensor_init` (p. 241). Le fichier, et la structure des fichiers, impliquent que le seul endroit où tester est la cible embarquée (p. 242).

### 4.3 Le goulot du matériel cible

C'est le **target-hardware bottleneck** (p. 242) : quand le code est structuré sans les principes, on ne peut tester que sur la cible. Or la cible arrive tard, elle a ses propres défauts, et le cycle de test devient le facteur limitant. L'embarqué est spécial — mémoire limitée, temps réel, IO limitées, capteurs — mais pas au point que les principes du livre ne s'appliquent pas (p. 242).

### 4.4 Les couches et la HAL

La séparation matériel / reste du système est une donnée, pas un choix (p. 243). Le problème commence quand la connaissance du matériel pollue tout le code : le mélange logiciel/firmware est un **anti-pattern** ; il résiste au changement, rend les changements dangereux, exige des régressions complètes pour des modifications mineures (p. 244).

La frontière entre logiciel et firmware s'appelle la **hardware abstraction layer** (HAL). Elle existe pour le logiciel au-dessus d'elle, et son API doit être taillée pour **ses** besoins, pas pour ceux du matériel (p. 245) :

| Ce que le firmware sait faire | Ce que la HAL expose au logiciel |
|---|---|
| stocker des octets et des tableaux d'octets en flash | stocker et lire des paires nom/valeur, sans dire où |
| piloter un bit GPIO | `Led_TurnOn(5)`, puis `Indicate_LowBattery()` |
| gérer un contrôleur de stockage | une persistance, que ce soit flash, disque, cloud ou mémoire centrale |

Le mouvement est celui d'une abstraction qui **monte** : du registre vers la LED, de la LED vers « batterie faible ». Et les couches contiennent des couches : « It is more of a repeating fractal pattern than a limited set of predefined layers » (p. 245). Le titre de section est l'exigence : **Don't Reveal Hardware Details to the User of the HAL** (p. 246). Une HAL réussie fournit la couture, ou l'ensemble de points de substitution, qui rend le test hors cible possible.

### 4.5 Le processeur et l'OS sont des détails

Les chaînes d'outils embarquées ajoutent des mots-clés au C, exposent des variables globales pour les registres, ports, timers, bits d'IO et contrôleurs d'interruption. Le code ressemble à du C, « but it is no longer C » (p. 246) : il ne compile plus pour un autre processeur, parfois pas avec un autre compilateur. L'exemple `acmetypes.h` (p. 246-247) montre le piège : l'inclure lie le code à une famille de DSP. La réponse est de passer par `stdint.h`, quitte à écrire un `stdint.h` local qui s'appuie sur `acmetypes.h` pour la cible (p. 247-248).

Le cas `say_hi()` (p. 248-249) écrit directement dans `IE`, `SBUF0`, `TI_0` : registres du microcontrôleur, notation binaire non standard, attentes actives. « Anything that knows about these registers becomes firmware » (p. 249). Il faut confiner ces accès à quelques endroits, tout dans le firmware, et isoler les fonctions bas niveau derrière un **processor abstraction layer** (PAL). Le firmware au-dessus du PAL peut être testé hors cible, donc devenir « a little less firm » (p. 249).

Même raisonnement pour l'OS : un RTOS ou un Linux embarqué est un détail. Un changement de fournisseur, de royalties, de qualité ou de capacités ne doit pas obliger à réécrire le logiciel. L'**operating system abstraction layer** (OSAL) isole le logiciel (p. 249-250). Le choix est présenté sans ambiguïté : « modify a bunch of complex existing code, or write new code to a defined interface and behavior? » (p. 250) — il choisit la seconde. L'OSAL isole aussi la duplication, impose une structure commune (passage de messages plutôt que concurrence bricolée par thread) et fournit des points de test hors cible et hors OS (p. 251).

### 4.6 Interfaces et compilation conditionnelle

Utiliser les en-têtes comme définitions d'interface, sans y exposer les structures, constantes ou typedefs de l'implémentation : ce serait du bruit, et surtout des dépendances non voulues (p. 251). Le cas `#ifdef BOARD_V2` répété « several thousand times » — six mille fois dans une application télécom (p. 252) — viole DRY. Une HAL rend le type de matériel invisible ; on relie alors le logiciel au matériel par l'éditeur de liens ou une liaison à l'exécution, au lieu de parsemer le code de conditions de compilation (p. 252).

**Conclusion** : laisser tout le code devenir firmware n'est pas bon pour la santé du produit ; ne pouvoir tester que sur la cible non plus ; une architecture embarquée propre, si (p. 252-253).

---

## 5. The Database Is a Detail (p. 255-260)

> « The database is a non-entity—it is a detail that does not rise to the level of an architectural element. » (p. 255)

La comparaison assumée : le rapport de la base à l'architecture est celui d'un **bouton de porte** à l'architecture d'une maison (p. 255). Martin sait que la formule est provocatrice — « these are fighting words » — et pose immédiatement la distinction qui la rend défendable : il ne parle pas du **modèle de données**. La structure donnée aux données dans l'application est hautement significative. La base, elle, est un logiciel, une utilité qui donne accès aux données, un mécanisme de bas niveau. Un bon architecte ne laisse pas les mécanismes polluer l'architecture.

### 5.1 Le modèle relationnel est une technologie

Codd définit le modèle relationnel en 1970 ; il domine le stockage depuis le milieu des années 1980, à juste titre : il est élégant, discipliné, robuste (p. 256). Mais « no matter how brilliant, useful, and mathematically sound a technology is, it is still just a technology. And that means it's a detail » (p. 256). Il n'y a rien d'architectural à ranger des données en lignes dans des tables ; les cas d'usage ne doivent ni le savoir ni s'en soucier. La connaissance de la structure tabulaire est confinée aux fonctions utilitaires les plus basses, dans les cercles externes.

Corollaire : les frameworks qui permettent de faire circuler des lignes et des tables comme des objets commettent une **erreur d'architecture** (p. 256). Ils couplent les cas d'usage, les règles métier et parfois l'UI à la structure relationnelle.

### 5.2 Pourquoi les bases dominent : les disques

La réponse tient en un mot : « disks » (p. 256). Le disque magnétique tournant a été le support dominant pendant cinq décennies ; il est lent. Lire un octet oblige à déplacer la tête, attendre le secteur, lire 4 Ko en RAM, puis indexer : des millisecondes, soit un million de fois le cycle d'un processeur (p. 256-257). D'où les index, caches, schémas de requêtes optimisés, et un moyen régulier de représenter les données pour que ces mécanismes sachent sur quoi travailler. D'où, en somme, un système de gestion d'accès aux données.

Deux familles (p. 257) :

| Famille | Force | Faiblesse |
|---|---|---|
| Systèmes de fichiers | documents entiers, accès par nom | recherche de contenu lente |
| SGBD relationnels | recherche par contenu, associations entre enregistrements | stockage et récupération de documents opaques |

Les deux organisent les données sur le disque pour leur usage, avec leurs index, puis les ramènent en RAM pour les manipuler.

### 5.3 Et s'il n'y avait pas de disque ?

L'expérience de pensée (p. 257-258) : quand tous les disques auront disparu et que les données vivront en RAM, les organisera-t-on en tables interrogées en SQL ? En fichiers et répertoires ? Non : en listes chaînées, arbres, tables de hachage, piles, files, avec des pointeurs. « Because that's what programmers do » (p. 258). Et c'est déjà ce qu'on fait : on lit la base, puis on réorganise en RAM pour son propre confort. Il est très improbable de laisser les données sous forme de tables ou de fichiers.

La conclusion intermédiaire : la base est « a big bucket of bits » (p. 258) où l'on stocke à long terme, mais on l'utilise rarement sous cette forme. Du point de vue de l'architecture, on ne devrait pas se soucier de la forme des données sur un disque tournant ; « we should not acknowledge that the disk exists at all » (p. 258). La performance, elle, est une préoccupation architecturale, mais pour le stockage elle peut être **entièrement encapsulée** et séparée des règles métier (p. 258) : aller vite est une affaire de mécanismes d'accès, pas d'architecture globale.

### 5.4 L'anecdote et la vraie leçon

Fin des années 1980, une startup de gestion de réseau T1 stocke ses données dans des fichiers à accès direct, en arbres et listes chaînées, parce que les relations par contenu sont rares (p. 258-259). Le directeur marketing exige un SGBD relationnel : ce n'est pas une option technique, c'est un argument commercial. Un ingénieur matériel milite dans le même sens, avec la métaphore de la maison sur un poteau. Martin se bat, perd, et le SGBD est installé. « In the end, they were absolutely right and I was wrong » (p. 259) — pas pour des raisons d'ingénierie : les clients **attendaient** une base relationnelle, case à cocher sur leur liste d'achat, sans usage réel (p. 259-260).

La leçon n'est pas « la base est inutile ». C'est que la demande est externe, irrationnelle et réelle. Ce qu'il aurait dû faire : « bolt an RDBMS on the side of the system and provide some narrow and safe data access channel to it », tout en gardant les fichiers à accès direct au cœur (p. 260). Autrement dit : satisfaire le client à la périphérie sans laisser le mécanisme entrer dans le noyau.

**Conclusion** : « The data is significant. The database is a detail. » (p. 260)

---
## 6. The Web Is a Detail (p. 261-264)

> « The web didn't change anything. Or, at least, it shouldn't have. » (p. 261)

Le web est la dernière d'une série d'oscillations qui remontent aux années 1960 : le pouvoir de calcul va des serveurs centraux aux terminaux, puis revient. Martin en énumère les épisodes récents avec une lassitude visible : serveurs fermes et navigateurs stupides, applets, contenu dynamique renvoyé aux serveurs, Web 2.0 et Ajax/JavaScript, puis Node qui ramène JavaScript au serveur — « (Sigh.) » (p. 261-262).

### Le pendule sans fin

Avant le web : client-serveur ; avant : mini-ordinateurs centraux et terminaux passifs ; avant : mainframes et écrans verts intelligents, analogues aux navigateurs ; avant : salles machines et cartes perforées (p. 262). « We can't seem to figure out where we want the computer power » (p. 262). À l'échelle de l'histoire de l'informatique, le web n'a rien changé : il est une oscillation de plus.

C'est précisément pourquoi l'architecte doit regarder loin : ces oscillations sont des affaires de **court terme**, à repousser hors du noyau des règles métier (p. 262).

### Les deux histoires de « marketing genius »

- **Société Q** (p. 262-263) : un logiciel de finances personnelles pour poste de travail, avec une GUI utile. À l'arrivée du web, la nouvelle version imite l'apparence et le comportement d'un navigateur ; les clients détestent, et après quelques versions le produit revient à une GUI de bureau. Ce qu'il aurait fallu faire **avant** : découpler les règles métier de l'UI, « because you never know what the marketing geniuses will do next » (p. 263).

### La thèse

> « The GUI is a detail. The web is a GUI. So the web is a detail. » (p. 263)

Et l'image qui commande tout : « The WEB is an IO device » (p. 263). Dans les années 1960, on a appris à écrire des applications indépendantes du périphérique ; la motivation n'a pas changé.

### L'objection honnête, et la frontière qui reste

Martin concède l'argument adverse : une GUI web est riche, l'interaction est « chatty », le ballet navigateur/application diffère du ballet GUI de bureau/application ; abstraire ce ballet comme UNIX abstrait les périphériques semble improbable (p. 263-264).

Mais une autre frontière, elle, peut être abstraite : celle des **cas d'usage**. La logique métier est une suite de cas d'usage, chacun décrit par ses données d'entrée, son traitement et ses données de sortie. À un moment du ballet, les données d'entrée sont complètes ; le cas d'usage s'exécute ; les données de sortie reviennent dans le ballet. On peut donc traiter chaque cas d'usage comme opérant le dispositif d'IO qu'est l'UI, de façon indépendante du dispositif (p. 264).

**Conclusion** : l'abstraction n'est pas facile et demandera plusieurs itérations, mais elle est possible — et souvent nécessaire dans un monde plein de génies du marketing (p. 264).

---

## 7. Frameworks Are Details (p. 265-268)

> « Frameworks are not architectures—though some try to be. » (p. 265)

Martin commence par un éloge : beaucoup de frameworks sont gratuits, puissants, utiles. Puis il retourne la bienveillance en soupçon structurel : les auteurs offrent leur travail pour de bonnes raisons, mais « they do not have **your** best interests at heart » (p. 265). Ils ne peuvent pas : ils ne vous connaissent pas, ni vos problèmes. Ils résolvent **leurs** problèmes, ceux de leurs collègues et amis. L'utilité vient du recouvrement entre ces problèmes et les vôtres (p. 265-266).

### Un mariage asymétrique

Le rapport est extraordinairement déséquilibré : vous vous engagez massivement, l'auteur ne s'engage à rien (p. 266). La documentation — écrite par l'auteur et par les autres utilisateurs — conseille d'envelopper votre architecture autour du framework, de dériver des classes de base, d'importer ses facilités dans vos objets métier, de coupler aussi étroitement que possible. Pour l'auteur, ce couplage n'est pas un risque : il contrôle le framework. Pour vous, c'est un engagement à sens unique.

> « It's a one-directional marriage. » (p. 266)

### Les risques

| Risque | Ce que cela produit | Page |
|---|---|---|
| Architecture du framework souvent peu propre | il viole la règle de dépendance et demande d'hériter dans les **Entities**, au cercle le plus interne ; « once in, that framework isn't coming back out » | 267 |
| Dépassement de maturité | le produit grandit au-delà des facilités du framework, qui le combat de plus en plus | 267 |
| Évolution subie | montées de version inutiles, fonctionnalités utilisées qui disparaissent ou changent | 267 |
| Meilleur framework disponible | on ne peut plus changer sans réécrire | 267 |

L'image du mariage revient : « The wedding ring is on your finger; and it's going to stay there » (p. 267).

### La solution

> « Don't marry the framework! » (p. 267)

On peut **utiliser** le framework, pas s'y coupler. Le garder à distance, le traiter comme un détail des cercles externes. S'il demande de dériver vos objets métier de ses classes de base, refuser : dériver des **proxies**, et garder ces proxies dans des composants qui sont des **plugins** de vos règles métier. L'intégration se fait dans des composants qui se branchent sur le cœur, en suivant la règle de dépendance (p. 267).

L'exemple Spring est le plus concret : utiliser Spring pour l'injection de dépendances est légitime, mais il ne faut pas saupoudrer `@autowired` dans les objets métier. Les objets métier ne doivent pas connaître Spring. En revanche, `Main` peut connaître Spring : c'est le composant le plus sale et le plus bas de l'architecture (p. 267-268).

### Les mariages inévitables

Certains frameworks doivent être épousés : STL en C++, la bibliothèque standard en Java (p. 268). Ce n'est pas une raison pour que ce soit inconscient. « It should still be a **decision** » : on reste marié pour tout le cycle de vie de l'application, « for better or for worse, in sickness and in health, for richer, for poorer » (p. 268). Conclusion : fréquenter le framework avant de s'engager, le garder derrière une frontière aussi longtemps que possible, et peut-être « get the milk without buying the cow » (p. 268).

---

## 8. Case Study: Video Sales (p. 269-274)

Le chapitre applique les règles à un produit complet, volontairement simple : un site qui vend des vidéos, inspiré de cleancoders.com (p. 269).

### 8.1 Le produit (p. 269-270)

| Acteur | Ce qu'il fait |
|---|---|
| Particulier | paie pour diffuser en streaming, ou plus cher pour télécharger et posséder |
| Entreprise | achète des licences de streaming par lots, avec remises sur quantité |
| Auteur | fournit les fichiers vidéo, les descriptions, les examens, problèmes, solutions, code source et matériel annexe |
| Administrateur | ajoute des séries, ajoute ou retire des vidéos, fixe les prix des licences |

### 8.2 Analyse des cas d'usage

Première étape : identifier acteurs et cas d'usage (p. 270). Les quatre acteurs sont les quatre **sources de changement** primaires, au sens du Single Responsibility Principle. Chaque nouvelle fonctionnalité ou modification sert l'un d'eux ; il faut donc partitionner le système pour qu'un changement destiné à un acteur n'affecte pas les autres (p. 271). La liste des cas d'usage de la figure n'est pas complète : l'ouvrage omet volontairement login et logout pour ne pas doubler de taille (p. 271-272), et les cas en pointillés du centre (`View Catalog as Viewer`, `View Catalog as Purchaser`) sont abstraits, héritant de `View Catalog` (p. 272).

### 8.3 Architecture de composants

La figure 33.2 répartit les **views**, **presenters**, **interactors** et **controllers**, chaque catégorie découpée par acteur (p. 272). Chaque composant est un `.jar` ou `.dll` potentiel. Deux composants spéciaux, `Catalog View` et `Catalog Presenter`, portent le cas d'usage abstrait : les vues et presenters concrets héritent de classes abstraites qui y vivent (p. 272-273).

Faut-il vraiment livrer tous ces composants séparément ? « Yes and no » (p. 273). Martin découperait certainement la compilation et le build ainsi, pour **pouvoir** produire des livrables indépendants, mais se réserve le droit de regrouper : cinq jars (views, presenters, interactors, controllers, utilities) ; ou views + presenters d'un côté, le reste de l'autre ; ou deux jars seulement (p. 273). Garder ces options ouvertes permet d'adapter le déploiement à la façon dont le système change.

### 8.4 Gestion des dépendances

Le flux de contrôle va de droite à gauche : l'entrée arrive aux controllers, les interactors la traitent, les presenters formatent, les views affichent (p. 274). Mais la plupart des flèches de dépendance vont de gauche à droite : elles traversent les frontières dans un seul sens, vers les composants de plus haute politique. Les relations d'**utilisation** (flèches ouvertes) suivent le flux de contrôle ; les relations d'**héritage** (flèches fermées) vont contre le flux. C'est l'Open-Closed Principle qui maintient les dépendances dans le bon sens et empêche les détails bas niveau de remonter (p. 274).

**Conclusion** : le diagramme porte deux dimensions de séparation — les acteurs (SRP) et la règle de dépendance. La première sépare ce qui change pour des **raisons** différentes ; la seconde, ce qui change à des **rythmes** différents (p. 274). Une fois le code structuré ainsi, le regroupement en livrables est libre et révisable.

---
## 9. The Missing Chapter — Simon Brown (p. 275-292)

Brown prévient : tout ce qui précède aide à concevoir de meilleurs composants, mais « the devil is in the implementation details » et il est très facile d'échouer à la dernière haie (p. 275). Son cas fil rouge est un site de vente de livres, avec le cas d'usage « consulter le statut de ses commandes ». Le langage est Java, les principes valent pour les autres.

### 9.1 Un désaccord de définition, pas de principes

Brown approuve « wholeheartedly » SOLID, REP, CCP, CRP et l'essentiel du livre, mais arrive à une conclusion légèrement différente sur l'organisation du code (p. 281-282). La divergence est explicite :

| | Martin | Brown |
|---|---|---|
| Définition | « Components are the units of deployment » ; en Java, des jars (p. 284) | « A grouping of related functionality behind a nice clean interface, which resides inside an execution environment like an application » (p. 285) |
| Conséquence | le composant est une unité de **déploiement** | le composant est une **frontière de module** ; le jar séparé est « an orthogonal concern » (p. 285-286) |

C'est ce qui rend « package by component » possible dans un seul arbre de sources et un seul jar. Brown ne trahit pas Martin sur la règle de dépendance ; il en déplace le support, du fichier déployé vers la visibilité compilée.

### 9.2 Package by layer

Le découpage horizontal traditionnel : une couche web, une couche « business logic », une couche persistance. Dans une architecture en couches **stricte**, une couche ne dépend que de la couche immédiatement inférieure. En Java, les couches sont des packages ; toutes les flèches pointent vers le bas (p. 275-276). Les types typiques : `OrdersController` (contrôleur web), `OrdersService` (interface métier), `OrdersServiceImpl`, `OrdersRepository` (interface d'accès), `JdbcOrdersRepository` (p. 276).

Fowler présente ce type de découpage comme un bon départ, et Brown le confirme : c'est rapide, sans grande complexité. Le problème arrive avec l'échelle : « having three large buckets of code isn't sufficient », il faut modulariser davantage (p. 277). Deuxième problème, plus profond : « a layered architecture doesn't scream anything about the business domain » (p. 278). Deux applications de domaines très différents, mises côte à côte, se ressemblent étrangement : web, services, repositories.

### 9.3 Package by feature

Découpage vertical par fonctionnalité, concept métier ou racine d'agrégat (vocabulaire DDD) : tous les types vont dans un seul package nommé d'après le concept. C'est un refactoring très simple depuis « package by layer », et le niveau supérieur du code **crie** enfin le domaine : on voit qu'il s'agit de commandes, pas de web, services et repositories. On trouve aussi plus facilement tout le code à modifier quand le cas d'usage change (p. 278) ; mais Brown ne valide pas pour autant : « both are suboptimal » (p. 278), car le découpage par feature règle le cri du domaine, pas l'encapsulation.

### 9.4 Ports and adapters

Les approches « ports and adapters », « hexagonal architecture », « boundaries, controllers, entities » visent la même chose : un cœur métier indépendant et séparé des détails techniques (frameworks, bases). Le code se compose d'un **inside** (domaine) et d'un **outside** (infrastructure : UI, bases, intégrations tierces). La règle majeure : l'outside dépend de l'inside, jamais l'inverse (p. 279-280).

Dans l'exemple, `com.mycompany.myapp.domain` est l'inside. `OrdersRepository` y devient simplement `Orders` : en DDD, le nom des choses de l'inside doit être dit dans la langue ubiquitaire du domaine — on parle de commandes, pas de dépôt de commandes (p. 280). Le diagramme est simplifié : il omet les interactors et les objets qui transportent les données à travers les frontières (p. 281).

### 9.5 Package by component

L'approche hybride de Brown : regrouper toutes les responsabilités liées à un composant **grossier** dans un seul package Java. C'est une vue orientée service du système, comme les micro-services ; et, de même que ports and adapters traite le web comme un simple mécanisme de livraison, package by component garde l'UI séparée de ces composants grossiers (p. 284).

L'idée : englober la logique métier **et** la persistance dans une seule chose, le composant. La séparation des préoccupations à l'intérieur est maintenue, mais elle devient un détail d'implémentation que les consommateurs n'ont pas à connaître (p. 286). Un seul endroit où aller pour tout ce qui touche aux commandes : `OrdersComponent`. C'est proche d'un `OrdersService` de micro-service ou de SOA, à une différence près : le **mode de découplage**. Des composants bien définis dans un monolithe sont « a stepping stone to a micro-services architecture » (p. 286).

### 9.6 La « relaxed layered architecture »

C'est le moment le plus utile du chapitre. Une architecture en couches stricte doit avoir un graphe de dépendances acyclique, avec des flèches qui descendent. Mais on peut **tricher** et garder un graphe acyclique (p. 282). Scénario : un nouveau venu doit implémenter un cas d'usage sur les commandes. Il trouve `OrdersController`, y met la page web, puis découvre `OrdersRepository` déjà prêt et l'injecte directement dans le contrôleur. Le tout compile, les flèches pointent toujours vers le bas, et `OrdersController` contourne `OrdersService` (p. 282-283).

C'est une **relaxed layered architecture** : les couches peuvent sauter leurs voisines. Parfois c'est voulu — CQRS, par exemple. Souvent c'est indésirable, surtout si la couche métier porte l'autorisation d'accès aux enregistrements (p. 283). Brown voit ce schéma régulièrement chez ses clients, généralement révélé quand l'équipe visualise pour la première fois ce que son code est vraiment.

Le principe manquant serait : « Web controllers should never access repositories directly » (p. 284). Reste l'application. Beaucoup d'équipes répondent : discipline et revues de code, « because we trust our developers ». Brown concède la confiance, puis rappelle les budgets et les échéances. D'autres utilisent des outils d'analyse statique (NDepend, Structure101, Checkstyle) avec des règles du type « les types de `**/web` ne doivent pas accéder aux types de `**/data` », exécutées après compilation. C'est « a little crude », mais ça peut marcher (p. 284). Les deux approches sont faillibles et la boucle de retour est plus longue qu'elle ne devrait ; laissées sans contrôle, elles mènent au « big ball of mud ». Brown préfère utiliser le **compilateur** pour appliquer l'architecture.

### 9.7 Le diable est dans `public`

Le défaut qu'il observe partout : l'usage libéral de `public`, par réflexe, dans les exemples de livres, tutoriels et frameworks open source (p. 286). Si tous les types sont publics, les packages ne servent plus qu'à **organiser** — comme des dossiers — et non à encapsuler. On peut alors ignorer les packages, donc ignorer le style d'architecture : les quatre approches deviennent **syntaxiquement identiques** (p. 286-287, figure 34.7 p. 288). Brown résume : ce ne sont plus que quatre façons de décrire une architecture en couches horizontale traditionnelle.

Le retour aux modificateurs d'accès change tout (p. 288-289) :

| Approche | Types qui doivent rester publics | Ce qui peut être package-protected |
|---|---|---|
| Package by layer | `OrdersService`, `OrdersRepository` (dépendances entrantes) | `OrdersServiceImpl`, `JdbcOrdersRepository` |
| Package by feature | `OrdersController`, seul point d'entrée | tout le reste — mais tout accès externe doit alors passer par le contrôleur |
| Ports and adapters | `OrdersService`, `Orders` | les implémentations, injectées à l'exécution |
| Package by component | `OrdersComponent` | tout le reste, y compris `OrdersRepository` |

La règle est quantitative : moins de types publics, moins de dépendances potentielles. Dans package by component, plus rien hors du package ne peut utiliser `OrdersRepository` directement : le compilateur applique le principe (p. 289). En .NET, on obtient l'équivalent avec `internal`, à condition de créer un assembly par composant.

### 9.8 Conclusion

> « Your best design intentions can be destroyed in a flash if you don't consider the intricacies of the implementation strategy. » (p. 291)

Il faut penser la correspondance entre le design voulu et les structures de code, l'organisation des sources, les modes de découplage à l'exécution et à la compilation. Laisser des options ouvertes, mais rester pragmatique : taille de l'équipe, niveau de compétence, complexité de la solution, temps et budget (p. 292). Brown mentionne aussi les modules (OSGi, Java 9), la distinction entre types publics et publiés, et les arbres de sources séparés — avec l'anti-pattern du « Périphérique » quand toute l'infrastructure vit dans un seul arbre et peut contourner le domaine (p. 290-291). Utiliser le compilateur pour faire respecter le style choisi, et surveiller les autres couplages, notamment les modèles de données.

> « The devil is in the implementation details. » (p. 292)

---

## Tableau — ces choses ne sont pas votre architecture

| Détail | Pourquoi ce n'est pas de l'architecture | Page |
|---|---|---|
| `Main` | point d'entrée, politique la plus basse, plugin ; rien d'autre que l'OS n'en dépend | 219, 223 |
| Les services | appels de fonctions coûteux à travers processus ; les frontières passent **à travers** eux, pas entre eux | 225, 231 |
| Les tests | composant le plus externe, non déployé en production ; ils suivent la règle, ils ne la définissent pas | 234 |
| Le firmware, le matériel | détail qui change avec le silicium ; la frontière utile est la HAL, pas le composant physique | 237-238, 244 |
| La base de données | mécanisme de stockage ; c'est le **modèle de données** qui est significatif | 255, 260 |
| Le web, la GUI | dispositif d'IO, dernière oscillation d'un pendule qui dure depuis les années 1960 | 261, 263 |
| Les frameworks | résolvent les problèmes de leur auteur ; à garder dans les cercles externes | 265-267 |
| Le schéma relationnel et SQL | technologie de déplacement de données sur un disque tournant | 256, 260 |

## Tableau — les quatre organisations de code du chapitre 34

| Approche | Ce qu'elle encapsule | Ce qu'elle laisse fuiter | Page |
|---|---|---|---|
| **Package by layer** | une fonction technique : web, métier, persistance | le domaine, absent du premier niveau ; les interfaces de service et de dépôt doivent être publiques ; la couche métier peut être contournée (relaxed) | 275-278, 282-283 |
| **Package by feature** | tout le code d'une fonctionnalité, d'un concept ou d'une racine d'agrégat dans un package | l'accès aux données de la feature depuis l'extérieur : il faut passer par le contrôleur, seul point d'entrée public | 278-279, 288 |
| **Ports and adapters** | le domaine à l'intérieur, l'infrastructure à l'extérieur | les interfaces du domaine (`OrdersService`, `Orders`) restent publiques ; la variante à deux arbres laisse l'infrastructure se parler en contournant le domaine | 279-281, 290-291 |
| **Package by component** | la logique métier **et** la persistance derrière l'interface d'un composant grossier | l'interface du composant ; l'intérieur est un détail d'implémentation, ce qui est le but — au prix d'un grain plus grossier | 281-289 |

## Signaux d'alerte

**Frontières**
- Un service est présenté comme une frontière architecturale : une feature comme les chatons oblige à modifier **tous** les services (p. 227-228).
- Le conteneur d'injection apparaît dans les objets métier, ou `@autowired` parsème le domaine (p. 220, 267-268).
- Un contrôleur web injecte directement un repository, en sautant la couche métier (p. 282-283).
- L'équipe justifie l'application de l'architecture par « discipline et revues de code », sans règle de build (p. 284).
- La majorité des types sont `public` : les packages n'encapsulent plus rien (p. 286-289).

**Données**
- Des lignes ou des tables de la base circulent comme objets dans les cas d'usage, et le schéma relationnel dicte la structure des règles métier (p. 255-256).
- Du SQL est enfoui dans le code applicatif, ou des appels d'API spécifiques à un fournisseur sont répandus partout (p. 238, 321-322).

**Tests**
- Les règles métier sont vérifiées à travers la GUI, le login et la navigation (p. 234-235).
- Une classe de test par classe de production, et un changement trivial casse des centaines de tests (p. 235).

**Embarqué**
- Les registres du processeur ou des bits GPIO apparaissent ailleurs que dans le firmware, ou la HAL expose des octets de flash au lieu de services métier (p. 245-246, 249).
- `#ifdef BOARD_V2` se répète des milliers de fois (p. 252).

**Frameworks**
- Les `Entities` héritent de classes de base du framework, ou la documentation du framework dicte la structure du cœur (p. 266-267).

## Ce que le livre interdit

- **Faire dépendre le cœur du framework.** Les objets métier ne doivent pas connaître Spring, ni hériter des classes de base d'un framework (p. 267-268). Un mariage reste possible, mais il doit être une décision explicite, jamais un glissement (p. 268).
- **Faire circuler les lignes et les tables de la base comme objets.** C'est « an architectural error », qui couple cas d'usage, règles et parfois UI au schéma relationnel (p. 256).
- **Tester les règles métier à travers la GUI.** Une suite qui dépend d'éléments volatils **doit** être fragile (p. 235).
- **Traiter le découpage en services comme une architecture.** Les services sont des appels de fonctions à travers processus ; l'architecture est définie par les frontières et les dépendances qui les traversent (p. 224-225, 231).
- **Laisser le firmware contaminer le logiciel.** Le mélange logiciel/firmware est un anti-pattern ; il rend les changements dangereux et exige des régressions complètes (p. 244).
- **Révéler les détails matériels à l'utilisateur de la HAL.** La HAL expose des services taillés pour le logiciel, pas des registres, des bits GPIO ou des octets de flash (p. 245-246).
- **Ensevelir du SQL dans le code applicatif.** C'est écrire du firmware sans le savoir (p. 238), et s'enfermer chez un fournisseur (p. 321-322).
- **Laisser les types `public` par défaut.** Les packages deviennent de simples dossiers, et les quatre styles d'architecture deviennent syntaxiquement identiques (p. 286-289).
- **Compter sur la discipline seule pour tenir une frontière.** Brown préfère le compilateur ; les revues et l'analyse statique après compilation sont faillibles et tardives (p. 284).


