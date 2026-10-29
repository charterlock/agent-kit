# Annexe A — Architecture Archaeology (p. 294-334)

Martin termine par une archéologie de ses propres projets, de la fin des années 1960 au début des années 1990, et non par un récapitulatif de principes. Il prévient : l'annexe est en partie autobiographique (p. 294). Le choix est argumenté. Les principes du livre n'ont pas été déduits d'une théorie ; ils ont été payés par des échecs observés sur des machines qui n'avaient ni système d'exploitation, ni système de fichiers, ni langage de haut niveau.

Ce que l'archéologie prouve, en trois temps :

- les frontières qui ont tenu n'étaient pas des frontières de **technologie**, mais de **politique** ;
- les innovations que Martin croyait inventer — dispatch polymorphe, plugins, micro-services, XML — existaient déjà sous contrainte ;
- les erreurs sont toujours les mêmes : coupler le métier au matériel, à la base ou à un framework ; sur-architecturer ; croire qu'un framework est réutilisable dès sa première application.

La traversée s'arrête volontairement au début des années 1990, Martin réservant la suite à un autre livre (p. 334).

---

## 1. Le fil des projets (p. 294-334)

| Projet | Période | Machine / contexte | Décision ou leçon | Page |
|---|---|---|---|---|
| Union Accounting (ASC) | fin 1960s-1971 | GE Datanet 30, 16K | remplacement par un Varian 620/f | 294-299 |
| Minicomputer Orphanage | 1971 | Varian 620/f, 32K | overlay et superviseur ; deux frontières | 299-301 |
| Laser Trim | 1973 | M365 (PDP-8), bandes | frontières floues ; DSL métier | 301-304 |
| Aluminum die-cast | mi-1970s | IBM System/7 | `SPI` = `Thread.yield()` ; code brut | 304-305 |
| 4-Tel COLT/SAC | 1976- | M365, 300 bauds | séparation mesure/analyse | 305-307 |
| 4-Tel Micro | fin 1970s | 8085, EPROM | vectorisation, chips déployables | 307-309 |
| SAC | 1976-1980s | M365, 60 000 lignes | code verrouillé ; hack modem | 309-311 |
| Grand redesign | 1980s | 8086/80286, C/UNIX | échec du Tiger Team ; fork Europe | 311-313 |
| C, BOSS, pCCU | fin 1970s-80s | PDP-11, 8085 | cross-compilation ; OS minimal | 313-318 |
| DLU/DRU | début 1980s | 8085, 9600 bps | deux architectures également efficaces | 318-319 |
| VRS | 1980s | UNIX, C, UNIFY | SQL partout ; fournisseur annulé | 320-322 |
| Electronic Receptionist | 1983 | 80286, MP/M-86 | services par fichiers disque | 322-324 |
| CDS | 1985 | MP/M-86, 3DBB | machine à états, micro-services, FLD | 324-326 |
| Clear Communications | 1988-1991 | Sun, C, C++ | pas d'architecture ; dettes | 326-329 |
| ROSE | 1990-1991 | C++, base objet | couches réelles, dépendances vers la base ; sur-architecture | 329-331 |
| Architects Registry | début 1990s | C++ statique | framework réutilisable après plusieurs applications | 331-333 |

Deux projets servent de pivot. Le **Minicomputer Orphanage** invente, sans le vocabulaire, l'inversion de dépendance. **ROSE** montre l'inverse : de vraies couches, mais des dépendances dirigées vers la base, et une sur-architecture qui tue le produit.

---

## 2. Les contraintes matérielles

| Contrainte | Chiffre | Conséquence d'architecture | Page |
|---|---|---|---|
| Mémoire centrale, Datanet 30 | 16K × 18 bits, cycle ~7 µs | tout tenir dans 16K ; recours à l'overlay ensuite | 295, 298 |
| Mémoire, Varian 620/f | 32K × 16, cycle ~1 µs | overlay et swap préemptif | 299 |
| Disque | 20 Mo, plateaux de 36 pouces, seek 0,5-1 s | accès par piste, plateau et secteur ; pas de fichier | 295-296, 298 |
| Absence d'OS et de FS | un assembleur, rien d'autre | écrire les drivers disque, terminal, bande, et le superviseur | 297, 299-300 |
| Terminaux | 30 caractères/s, modems 300 bauds | buffers de sortie, swap pendant l'attente | 297, 300 |
| Bande magnétique | cartouche en boucle, sans rembobinage, ~1 pied/s | édition linéaire, double écriture, compilation de 30 min | 302-303 |
| ROM / EPROM | 30 chips de 1K par installation | changer une adresse oblige à remplacer les 30 chips | 307-308 |
| Mémoire de développement | 64K de RAM, pas de ROM | binaire téléchargé en RAM pour tester | 307 |
| Partitions MP/M | pas de pointeurs entre processus | 3DBB indexé par nom ; FLD sérialisé | 325-326 |
| Modem | 300 bps, puis 9600 conditionné | DLU/DRU, protocole maison | 318 |
| GUI | X-Windows naissant, Macintosh vieux de cinq ans | choix Sun, C, UNIX | 326 |

La contrainte n'explique pas tout, mais elle explique le **sens** des décisions. Quand la mémoire coûte cher, on découpe pour tenir ; quand le disque est lent, on bufferise ; quand la ROM est le seul support, on rend les chips indépendants. Le principe reste, le mécanisme change.

---
## 3. Les décisions d'architecture

### 3.1 Minicomputer Orphanage : deux frontières, deux directions (p. 299-301)

32K de mémoire, pas de système d'exploitation, pas de fichier, un assembleur. Plutôt que de tout faire tenir, l'équipe écrit un **overlay** : les applications sont chargées dans un bloc réservé, exécutées, puis échangées préemptivement avec leur RAM locale. Un programme remplit son tampon de sortie, puis laisse la place. À 30 caractères par seconde, l'attente du terminal finance le swap.

Le superviseur gère les interruptions et les entrées-sorties ; les applications comme les pilotes disque, terminal et bande sortent de la même équipe. « There was not a single bit in that system that we did not write. » (p. 300). Cette autonomie rend l'architecture lisible : deux frontières seulement.

| Frontière | Sens des dépendances | Mécanisme | Ce qu'elle cache | Page |
|---|---|---|---|---|
| Sortie caractères | applications → superviseur, dans le sens du contrôle | appels d'écriture et tampons | le terminal à 30 cps et le swap | 300-301 |
| Démarrage des applications | superviseur → applications, dépendance inversée | saut à une adresse fixe dans l'overlay | l'identité et le code des applications | 301 |

La seconde frontière est une inversion de dépendance sans le vocabulaire. L'interface polymorphe tient en une convention : « Every application was started by jumping to the exact same memory address within the overlay area. » (p. 301). Le superviseur ne connaît des applications que leur point d'entrée. Le mécanisme — une adresse fixe — mourra avec la machine ; la direction des dépendances, elle, est définitive.

### 3.2 COLT/SAC : la frontière qui a payé (p. 305-307)

Les COLT sont dans les centraux téléphoniques, le SAC au centre de service, reliés par modem à 300 bauds. Au départ, le COLT fait tout, y compris menus et rapports ; le SAC n'est qu'un multiplexeur. Deux coûts apparaissent : 30 cps est pénible pour le testeur, et la mémoire à tores est chère pour un gros programme.

La séparation est économique avant d'être technique : le **dialing et la mesure** restent dans le COLT, l'**analyse et les rapports** migrent dans le SAC. Écrans rapides, empreinte mémoire du COLT réduite. « The boundary was very clean and highly decoupled. » (p. 306). Les échanges sont de courts paquets, une DSL primitive : `DIAL XXXX`, `MEASURE`.

C'est la meilleure frontière du portfolio, et celle dont l'absence coûtera le plus cher. Quand le cuivre se raccourcit jusqu'au point de distribution local, le dialing doit rester au central et la mesure doit sortir : « We could have saved ourselves a fortune had we recognized that obvious architectural boundary a few years earlier! » (p. 316). Une frontière juste à une époque peut être incomplète pour la suivante ; il faut la dessiner sur la politique, pas sur la topologie du moment.

### 3.3 Vectorisation : les chips comme plugins (p. 307-309)

Le programme COLT tient en un binaire de 30K, gravé sur 30 EPROM de 1K réparties sur trois cartes. Toute modification décale toutes les adresses : il faut remplacer les 30 chips à chaque site. Les étiquettes tombent, les ingénieurs se trompent de slot, cassent une broche, et doivent transporter 30 rechanges.

La solution prend trois mois et six gestes :

1. découper le programme en 32 fichiers sources indépendants, chacun sous 1K ;
2. fixer l'adresse de chargement de chaque fichier (`ORG C400` pour le slot C4) ;
3. placer en tête de chaque fichier une table fixe de 40 octets, soit au plus 20 adresses de sous-routines ;
4. réserver en RAM 32 tables de 40 octets, les **vecteurs** ;
5. transformer chaque appel en appel indirect par le vecteur RAM ;
6. au boot, recopier la table de chaque chip dans les vecteurs, puis sauter au programme principal.

Un correctif ne touche plus qu'un ou deux chips. Les sockets libres deviennent des emplacements de fonctionnalités : on insère le chip, le menu apparaît, le binding se fait seul. Le patch à distance devient possible : on détourne un vecteur vers de la RAM vide et on tape la sous-routine en hexadécimal (p. 309).

« We had made the chips independently deployable. We had invented polymorphic dispatch. We had invented objects. » (p. 308). Martin ajoute aussitôt la limite : aucune connaissance des principes objet, aucune séparation de l'interface et des règles métier (p. 309). Le motif a précédé le principe. La contrainte — une EPROM que l'on ne peut pas réécrire — a imposé le **late binding**, et le late binding est l'essence de l'architecture.

### 3.4 SAC : le code verrouillé et le hack modem (p. 309-311)

Le SAC est un monolithe de 60 000 lignes d'assembleur M365, sur un ordonnanceur maison non préemptif et à polling, MPS. Le M365 n'a pas de pile matérielle : les variables de tâche sont échangées à chaque contexte, les variables partagées sont protégées par verrous et sémaphores ; réentrance et races sont permanentes (p. 310). Le contrôle des périphériques et de l'interface n'est isolé nulle part : le code modem est répandu dans tout le métier, au niveau du bit.

Le code qui décide quel corps de métier envoyer — central office, câble, drop — est écrit par « someone who was very bright, but a terrible communicator » (p. 310). Personne ne le comprend ; chaque évolution le casse ; il porte un bénéfice économique majeur. La direction le verrouille : « That code became officially rigid. » (p. 310). La leçon n'est pas esthétique. Un module que l'on n'ose plus modifier signale une frontière qui a échoué, et le verrouillage est l'aveu que le produit ne peut plus évoluer à cet endroit.

Le second désastre est le modem. L'équipe obtient du matériel neuf, mais le concepteur ignore la supplique : le nouveau modem est « entirely, and completely, different » (p. 311). Anciens et nouveaux coexistent, et des centaines d'endroits dans le code manipulent les modems. Faute de mieux, une seule sous-routine d'écriture sur le bus série apprend à reconnaître les motifs de l'ancien modem et à les traduire en séquences d'adresses, de timings et de positions de bits pour le nouveau. « It was the worst hack imaginable. » (p. 311).

Le hack est centralisé, ce qui lui donne l'apparence d'un adaptateur ; mais il est placé trop bas, dans le transport, et doit comprendre des **séquences** de commandes. La frontière est tracée après coup, au mauvais niveau. La leçon explicite : isoler le matériel des règles métier et abstraire les interfaces (p. 311).

### 3.5 Le grand redesign et le fork européen (p. 311-313)

Les minicomputers maison passent de mode, et l'architecture du SAC est mauvaise. La direction lance une réécriture en C sous UNIX sur 8086. La première « Tiger Team » échoue entièrement après deux ou trois années-homme et ne livre rien. La seconde tentative, vers 1982, vise un 80286 maison, « Deep Thought ». Le projet dure des années ; Martin pense avoir quitté l'entreprise avant tout déploiement, et n'est pas sûr qu'il ait eu lieu (p. 312).

La raison est structurelle : « it is very difficult for a redesign team to catch up with a large staff of programmers who are actively maintaining the old system » (p. 312). Le legacy bouge pendant que la réécriture avance ; la cible se déplace plus vite que le nouveau système.

L'Europe ajoute une seconde divergence. Les ventes précèdent la réécriture ; les vieux M365 sont déployés au Royaume-Uni, où les centraux, l'organisation des corps de métier et les bureaucraties diffèrent. Faute de réseau transatlantique, un bon programmeur forke le code. Les bugs se corrigent des deux côtés, les modules ont divergé, les correctifs ne se transportent plus. Une ligne haut débit est installée ; la réunification échoue « the first, second, and third times » (p. 313), malgré des bases « remarkably similar ». La Tiger Team doit elle aussi gérer la dichotomie.

Un fork n'est pas une frontière d'architecture : c'est une frontière d'organisation devenue frontière de code. Elle se paie en intérêts composés, et la similarité ne suffit pas à réunifier ce que la divergence continue a séparé.

### 3.6 DLU/DRU : deux architectures également efficaces (p. 318-319)

Les terminaux doivent être éloignés du SAC, qui présume un bus série propriétaire local ; les modems à 300 bps ne suffisent pas, et les modems rapides exigent une ligne conditionnée. La DLU se fait passer pour une carte gestionnaire de terminaux dans le châssis du SAC et multiplexe les caractères sur une liaison conditionnée à 9600 bps ; la DRU démultiplexe sur le site distant. Protocole maison : les standards de communication n'étaient pas librement disponibles à l'époque.

Deux développeurs, deux styles. La DLU est un **dataflow** : chaque tâche fait un travail étroit et passe sa sortie à la suivante par une file ; les files se divisent et se rejoignent, comme une ligne d'assemblage. La DRU est l'inverse : une tâche par terminal, aucune file, chaque tâche fait tout le travail de son terminal, comme autant d'artisans complets. Les deux fonctionnent.

« Software architectures can be wildly different, yet equally effective. » (p. 319). La leçon porte sur l'organisation locale des composants, pas sur la direction des dépendances. Le livre ne dit pas que la règle des dépendances est optionnelle ; il dit que la forme des composants n'est pas unique.

### 3.7 ER et CDS : services, état externalisé, FLD (p. 322-326)

ER, en 1983, est un réceptionniste téléphonique automatique : 80286 « Deep Thought », C, MP/M-86 ; les cartes voix sont des 80186 en assembleur, une par ligne, reliées par mémoire partagée. L'architecture est **service oriented** avant le terme : un processus d'écoute par ligne, un processus gestionnaire par état, les messages passant par des fichiers disque. Les services sont déployables indépendamment, avec leur domaine de responsabilité ; processus de haut et de bas niveau, dépendances souvent dans le bon sens. Ce n'est pourtant ni un plugin ni du « clean » au sens du livre (p. 323). La demande de brevet est abandonnée ; le concurrent qui avait déposé trois mois après eux la reprend, et le marché de la messagerie vocale est perdu.

CDS reprend ER pour la répartition des réparateurs. La machine à états d'un ticket est bien plus riche : elle est **externalisée** dans un fichier texte, chaque transition démarre un processus, et le flux change sans code — l'Open-Closed Principle en acte. Martin y voit du hot-swapping et un BPEL avant l'heure (p. 325). Les fichiers disque étant trop lents, les services échangent par une mémoire partagée indexée par nom, la **3DBB**. Comme chaque processus MP/M vit dans sa partition, les données ne peuvent contenir de pointeurs : seules les chaînes passent.

Les tickets arrivent en texte semi-libre, avec des milliers de codes `/`, des fautes et des formats humains. Il faut analyser, corriger et lire le résultat au téléphone. Martin invente en avion le **FLD**, Field Labeled Data : des arbres binaires associant des noms à des données, hiérarchiques et récursifs, interrogeables par une API simple et sérialisables en chaînes pour la 3DBB (p. 326). « So, micro-services communicating through shared memory analog of sockets using an XML analog—in 1985. » Et la conclusion : « There is nothing new under the Sun. » (p. 326).

La nuance compte : ces services tournent sur une seule machine MP/M, pas sur un réseau. L'analogie est structurelle — décomposition, état externalisé, échange par messages — et les contraintes sont celles des partitions, non celles d'un réseau distribué. Ce qui a vieilli, c'est le transport ; ce qui reste, c'est le découpage.

### 3.8 ROSE : les couches ne suffisent pas (p. 329-331)

En 1990, Martin rejoint Rational pour ROSE, l'outil de dessin des diagrammes de Booch. Le produit a une vraie architecture : des couches authentiques, des dépendances contrôlées, un système livrable, développable et déployable indépendamment (p. 329).

Mais la règle n'est pas celle du livre : « We did not point our dependencies toward high-level policies. » (p. 330). Les dépendances suivent le flux de contrôle — l'interface graphique pointe la représentation, qui pointe les règles de manipulation, qui pointe la base. La base devait être un détail ; elle devient une base **orientée objet**, « a big, slow, intrusive, expensive third-party framework » (p. 330-331), qui entrave le projet à tous les niveaux.

La faute principale est la sur-architecture : trop de couches, chacune avec son surcoût de communication, et une productivité qui s'effondre. Après des années-homme et deux versions tièdes, l'outil est abandonné et remplacé par une petite application écrite par une équipe du Wisconsin. « Great architectures sometimes lead to great failures. » « Architecture must be flexible enough to adapt to the size of the problem. » (p. 331).

ROSE est le contre-exemple indispensable. Il prouve que des couches bien faites ne suffisent pas : sans la règle des dépendances, la hiérarchie des couches devient une hiérarchie de causes, et la base devient la politique. Il prouve aussi qu'une architecture doit être dimensionnée au problème, pas à l'entreprise imaginaire.

### 3.9 Architects Registry : réutilisable après utilisable (p. 331-333)

ETS et NCARB veulent automatiser l'examen d'architecte : 18 vignettes, chacune avec une application graphique de conception et une application de notation, soit 36 programmes. Les gestes des 18 GUI se ressemblent, les mathématiques des 18 applications de notation aussi. Martin et Jim Newkirk promettent un framework réutilisable : un long travail sur la première application, puis une toutes les quelques semaines.

« Vignette Grande », la plus complexe, prend un an : 45 000 lignes de framework et 6 000 lignes d'application. Le framework ne se réutilise pas ; il y a des « subtle frictions » (p. 332). La livraison est renégociée. Nouvelle tentative : le framework est mis de côté, quatre vignettes sont écrites simultanément, en reprenant idées et code de l'ancien. Encore un an, encore 45 000 lignes de framework, plus quatre applications de 3 000 à 6 000 lignes. Ensuite, les quatre suivantes sortent toutes les quelques semaines, comme promis.

Les dépendances sont conformes à la règle, même en C++ lié statiquement, où la notion de plugin n'existe pas dans les esprits : les vignettes GUI sont des plugins du framework, la politique GUI de haut niveau est dans le framework, le code de vignette n'est que de la colle. Pour la notation, la relation s'inverse : la politique de notation est dans la vignette, et le framework de notation se branche dans la vignette (p. 333). La direction compte, pas le mécanisme de chargement.

« You can't make a reusable framework until you first make a usable framework. » Et : « Reusable frameworks require that they be built in concert with several reusing applications. » (p. 333). Le premier framework n'est pas un pur gaspillage : des idées et du code ont été repris. C'est une tuition. La réutilisabilité est une propriété empirique, constatée sur plusieurs applications, pas une intention déclarée sur la première.

---

## 4. Ce qui a survécu, ce qui a été jeté

| Élément | Projet | Sort | Raison | Page |
|---|---|---|---|---|
| Overlay et swap préemptif | Minicomputer | jeté | la mémoire cesse d'être la contrainte | 299-300 |
| Frontière de sortie caractères | Minicomputer | survécu | le principe, pas le mécanisme | 300 |
| Démarrage par adresse fixe | Minicomputer | jeté | remplacé par linkers et ABIs | 301 |
| DSL de trim | Laser Trim | survécu comme idée | un langage métier vaut mieux que l'assembleur | 303-304 |
| `SPI` assimilé à `Thread.yield()` | Aluminum | survécu comme équivalent | primitive de scheduling réutilisée | 305 |
| Séparation COLT/SAC | 4-Tel | survécu | frontière de déploiement et d'économie | 306 |
| Tables de vecteurs en RAM | 4-Tel Micro | survécu | dispatch polymorphe et late binding | 308 |
| Chips plugins et patch dial-up | 4-Tel Micro | survécu | déploiement indépendant des fonctionnalités | 308-309 |
| Code de dispatch verrouillé | SAC | jeté | incompréhensible, donc non modifiable | 310 |
| Hack de traduction modem | SAC | jeté | la leçon d'abstraction du matériel demeure | 311 |
| Monolithe de 60 000 lignes | SAC | jeté | aucune isolation du matériel ni de l'UI | 309-311 |
| Tiger Team et « Deep Thought » | SAC | jeté | rien livré, puis des années de retard | 312 |
| Fork britannique | SAC | jeté | réunification échouée trois fois | 313 |
| SQL embarqué UNIFY | VRS | jeté | couplage au fournisseur et à son API | 321-322 |
| Services par fichiers disque | ER | remplacé | trop lents pour des transitions rapides | 323-325 |
| 3DBB | CDS | jeté | partitions sans pointeurs, chaînes seulement | 325 |
| FLD | CDS | survécu | équivalent d'XML ou JSON avant l'heure | 326 |
| Couches de ROSE | ROSE | jeté | dépendances vers la base, sur-architecture | 330-331 |
| Framework des 36 vignettes | Architects Registry | survécu après réécriture | réutilisable à partir de quatre applications | 332-333 |

Le partage n'est pas entre le bon et le mauvais matériel. Ce qui survit est toujours une **direction** ou une **contrainte de conception** ; ce qui est jeté est toujours un **mécanisme lié à une machine, à un fournisseur ou à une mode**. Les lignes « survécu » et « jeté » ne disent pas la même chose : l'une conserve une direction, l'autre abandonne un mécanisme.

---

## 5. Tableau de décision

| Décision d'époque | Contrainte | Ce qui la rendait juste | Ce qui l'a rendue obsolète | Page |
|---|---|---|---|---|
| Tout écrire : superviseur, pilotes, applications | ni OS ni système de fichiers | contrôle total, système livré en 8 ou 9 mois | OS, bibliothèques et frameworks standard | 299-300 |
| Overlay et swap préemptif | 32K de mémoire | faire tourner plusieurs terminaux dans 32K | mémoire devenue abondante | 300 |
| Saut à une adresse fixe | pas de linker ni d'ABI | inversion de dépendance sans type | linkers, ABIs, chargeurs dynamiques | 301 |
| Séparer dialing/mesure de l'analyse/rapports | 300 bauds, mémoire chère | écrans rapides, COLT allégé | CPU et réseaux locaux rapides | 306 |
| 32 chips de moins de 1K et vecteurs RAM | 30 EPROM à remplacer | correction d'un ou deux chips seulement | flash, mise à jour OTA | 307-308 |
| Verrouiller le code de dispatch | revenu critique, code incompréhensible | protéger la fonction existante | le produit ne peut plus évoluer | 310 |
| Traduire les bits de l'ancien modem | deux modems coexistent | éviter des centaines de flags | une vraie abstraction du matériel | 311 |
| Forker le code pour l'Europe | pas de réseau transatlantique | livrer vite sur un marché nouveau | ligne haut débit et configuration | 312-313 |
| Services communicant par fichiers disque | MP/M, pas de mémoire partagée | simplicité et découplage | latence des transitions d'état | 323 |
| 3DBB indexé par nom | partitions MP/M sans pointeurs | échange rapide de chaînes entre processus | mémoire partagée réelle, objets | 325 |
| FLD sérialisé | la 3DBB ne stocke que des chaînes | structures riches transportables | JSON et XML natifs | 326 |
| Base de données orientée objet | l'idéal objet de l'époque | persistance transparente des objets | lenteur, coût, intrusion | 330-331 |
| Un framework pour 36 applications | 36 applications très similaires | factoriser gestes et mathématiques | il faut quatre applications pour le rendre réutilisable | 332-333 |

Chaque ligne est juste dans son contexte et fausse hors de lui. La décision n'est pas condamnée parce qu'elle a vieilli ; elle est condamnée quand elle survit à la contrainte qui la justifiait. C'est pourquoi la question utile n'est pas « quelle est la bonne architecture ? » mais « quelle contrainte cette décision sert-elle encore ? ».

---

## Signaux d'alerte

- La frontière recopie le matériel, le service ou l'organigramme au lieu de séparer les politiques (p. 300-301, 316).
- Un module est « verrouillé » parce que plus personne ne le comprend (p. 310).
- Le contrôle d'un périphérique est répété à des centaines d'endroits, au niveau du bit (p. 310-311).
- Le SQL et les appels propriétaires sont répandus dans le corps du code (p. 321).
- Deux bases de code ont divergé et l'on croit qu'elles sont réunissables parce qu'elles se ressemblent (p. 313).
- Un redesign total commence par échouer entièrement, puis dure des années (p. 312).
- Il y a plus de couches que le problème n'en demande, chacune avec son coût de communication (p. 331).
- Un framework est déclaré réutilisable avant d'avoir servi à plusieurs applications (p. 332).
- Une frontière est découverte trop tard, quand la topologie du produit change (p. 316).
- Une technologie est choisie parce qu'elle est « cool » — SQL, base objet — et non parce qu'elle sert la politique (p. 321, 330).

## Ce que l'annexe interdit

- Appeler « frontière » une simple séparation de machines ou de technologies.
- Laisser le matériel, la base ou un fournisseur dicter la politique métier.
- Accepter qu'un module reste incompréhensible : le verrouillage est un échec, pas une gestion du risque.
- Lancer une réécriture totale pour fuir un legacy qui continue de bouger.
- Sur-architecturer un problème dont la taille ne demande qu'un outil de bureau.
- Promettre la réutilisabilité d'un framework avant de l'avoir éprouvé sur plusieurs applications.
- Croire qu'une frontière dessinée pour la topologie d'aujourd'hui restera juste quand la topologie changera.

## Ce que l'annexe enseigne

1. **Une frontière est une décision politique.** (p. 300-301) Les deux frontières du Minicomputer ne suivent pas le matériel : l'une suit le flux de contrôle, l'autre l'inverse. Ce sont des décisions sur ce que chaque partie a le droit de savoir.

2. **Une frontière manquée se paie en années.** (p. 316) Le COLT mêlait dialing et mesure dès 1976 ; la séparation devient évidente quand le cuivre se raccourcit. Le coût n'est pas le redesign, c'est le temps pendant lequel la mauvaise frontière a été exploitée.

3. **La direction des dépendances survit au mécanisme.** (p. 301, 308) L'adresse fixe et les vecteurs RAM sont morts ; l'inversion et le late binding restent. Le mécanisme est un détail d'époque, la direction est l'architecture.

4. **Le matériel et la base sont des détails.** (p. 311, 322) Le hack modem et le SQL embarqué d'UNIFY montrent la même chose : coupler le métier à un détail finit par donner au détail le rôle de politique. La facture arrive quand le détail change.

5. **Le code incompréhensible devient rigide.** (p. 310) Le verrouillage du dispatch n'est pas une mesure de sécurité ; c'est la reconnaissance que le code a cessé d'être modifiable. La propreté du code est une propriété économique.

6. **Un redesign total perd contre la maintenance.** (p. 312) L'ancien système continue d'avancer avec une équipe nombreuse ; le nouveau doit rattraper une cible mobile. La réécriture n'est pas interdite, mais elle doit être plus rapide que la dérive du legacy.

7. **La sur-architecture est un échec de dimensionnement.** (p. 331) ROSE avait de vraies couches, mais des dépendances tournées vers la base et trop de niveaux. Une architecture doit être assez souple pour la taille du problème, pas pour l'entreprise rêvée.

8. **Réutilisable se constate après usage.** (p. 333) Deux frameworks de 45 000 lignes, la seconde fois avec quatre applications écrites ensemble. On ne conçoit pas la réutilisation dans l'abstrait ; on la découvre en réutilisant.

