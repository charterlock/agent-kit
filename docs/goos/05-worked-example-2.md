# Exemple fil rouge, seconde partie — chapitres 14-19

Cette seconde partie de l'exemple couvre six chapitres qui vont d'une fonctionnalité minuscule (savoir si l'on a gagné) à une architecture en trois composants, puis à la gestion d'échec. Le fil n'est pas une suite de patterns : c'est une suite de **décisions rendues visibles par un test rouge**, chacune entraînant un remaniement de responsabilités. Les auteurs le formulent ainsi : « nothing shakes out a design like trying to implement it » (p. 160). Ce digest suit l'ordre du livre et s'attache à ce que chaque test révèle, pas au code final.

**Note de pagination.** La plage du fichier (pages 139-225) couvre les chapitres 14 à 19. Le chapitre 14, « The Sniper Wins the Auction », occupe les pages imprimées 139-148 (PDF 164-173) et est traité ci-dessous. La règle `imprimée = PDF − 25` est vérifiée sur les six chapitres. Les figures sont absentes de l'extraction, seules leurs légendes subsistent : `[contenu manquant]` pour les images, et quelques listings sont dégradés par l'OCR. Les références aux figures ci-dessous s'appuient donc sur le texte et les légendes, jamais sur le dessin.

**État à l'entrée.** Le Sniper sait enchérir : à chaque prix d'un autre enchérisseur, il propose `prix + incrément`. L'interface est un simple `JLabel` de statut. Une seule enchère est suivie, l'article est passé en argument de la ligne de commande, aucun échec réseau ou message malformé n'est traité. Les chapitres 14 à 19 ajoutent successivement : la victoire, une table, plusieurs articles, la séparation de `Main`, le prix plafond, puis l'échec.

---

## 1. Chapitre 14 — Gagner l'enchère (p. 139-148)

### 1.1 Le test qui décrit la victoire

Le nouveau test de bout en bout, `sniperWinsAnAuctionByBiddingHigher()`, reprend le scénario de perte et change la conclusion : l'enchérisseur reçoit un prix de 1000 avec un incrément de 98, enchérit à 1098, reçoit ensuite un prix de 1098 dont il est lui-même l'auteur, puis l'enchère se ferme. Le test attend « Winning » puis « Won » (p. 139-140).

Le premier échec est un diagnostic de haut niveau, lisible sans lire le code : le label porte « Bidding » là où le test attend « Winning » (p. 140). C'est le premier enseignement de méthode : **le test de bout en bout ne dit pas où est le défaut, il dit que le système ne raconte pas encore la bonne histoire**. La localisation vient ensuite, en remontant le flux d'événements.

### 1.2 Qui sait qui a enchéri ?

La question de conception est explicitement posée : où décider que le Sniper est gagnant ? Une option est écartée d'emblée : faire transiter l'identifiant de l'enchérisseur jusqu'au Sniper, ce qui introduirait dans le domaine une connaissance du format d'identification XMPP que les chapitres précédents se sont efforcés d'isoler. La réponse retenue est plus étroite : « did this price come from me? » (p. 140). C'est un **choix binaire**, pas une identité.

D'où `PriceSource`, énumération `FromSniper` / `FromOtherBidder`, imbriquée dans `AuctionEventListener`. Le livre la qualifie de VALUE TYPE : du code qui décrit le domaine plutôt qu'un booléen à réinterpréter à chaque lecture (p. 141). La décision d'attribution revient au traducteur de messages, qui compare l'identifiant de l'enchérisseur à celui du Sniper.

Le test unitaire du traducteur est dédoublé : un message d'un autre enchérisseur, un message du Sniper lui-même. L'échec du premier est instructif parce que jMock pointe le paramètre fautif : « parameter 2 did not match: <FromSniper>, because was <FromOtherBidder> » (p. 142). La correction est localisée dans `AuctionEvent.isFrom()`, et le livre note que le découpage antérieur du traducteur (« Tidying Up the Translator », p. 135) a rendu l'ajout quasi gratuit : deux méthodes supplémentaires, une solution lisible.

### 1.3 Le Sniper acquiert un état

Le test unitaire `reportsIsWinningWhenCurrentPriceComesFromSniper()` n'a besoin ni de prix ni d'incrément : « they're just details to get us to the interesting behavior » (p. 143). Le Sniper doit simplement notifier `sniperWinning()` quand le prix vient de lui.

Une fois cette notification branchée, le test de bout en bout progresse et échoue sur « Won » attendu, « Lost » obtenu (p. 144). Pour décider entre gagné et perdu à la fermeture, le Sniper doit se souvenir de son état. Deux tests précèdent l'implémentation : perdre si l'enchère se ferme immédiatement, perdre si elle se ferme pendant qu'il enchérit. Ils passent avec le code existant ; ils sont écrits pour **ne pas casser** le comportement au moment d'ajouter la transition.

C'est ici qu'apparaît `States` de jMock. Le test n'inspecte pas un champ privé : il enregistre l'état au moment où le Sniper notifie ses voisins (`sniperBidding()` puis `sniperLost()`), et l'assertion porte sur l'état au moment de l'appel significatif. Le livre revendique le bénéfice : une représentation « logique » de l'état, indépendante de l'implémentation, qui autorisera plus tard des changements radicaux sans toucher aux tests (p. 146). L'encadré sur les *allowances* fixe la distinction : une expectation doit arriver, une allowance peut arriver ; les allowances servent la mise en place, les expectations portent l'assertion (p. 146).

L'implémentation ajoute un booléen `isWinning`. Les auteurs assument l'incohérence apparente avec `PriceSource` : ils ont essayé une énumération, l'ont trouvée trop compliquée pour un champ privé d'une petite classe, et le code se lit bien (p. 148). C'est un aveu utile : **la cohérence stylistique passe après la lisibilité locale**, à condition que la portée reste petite.

### 1.4 Ce que le chapitre installe

- Un test de bout en bout décrit la fonctionnalité ; les tests unitaires localisent la décision.
- Un VALUE TYPE remplace un booléen ou une chaîne dès qu'un concept du domaine est en jeu.
- L'état interne se teste par ses **notifications**, pas par introspection.
- Les transitions non encore implémentées sont laissées en exercice (bidding → winning → bidding), ce qui est un manque assumé, pas une couverture complète.

---

## 2. Chapitre 15 — Vers une vraie interface (p. 149-173)

### 2.1 Remplacer le label par un tableau, en une seule petite étape

Le besoin suivant (afficher les prix, puis plusieurs articles) rend le label insuffisant. La décision est de passer à un `JTable` associé à un `TableModel` : le tableau interroge le modèle, le modèle notifie le tableau. La classe est nommée `SnipersTableModel` « because we want it to support multiple Snipers » (p. 149) — le nom anticipe une capacité que le code n'a pas encore.

La première étape est volontairement minuscule : remplacer le label par un tableau à **une seule cellule**. Le test de haut niveau change de cible (un driver de table au lieu d'un driver de label), échoue parce qu'il n'y a aucun `JTable`, puis passe avec un modèle minimal : une colonne, une ligne, un texte de statut. Résultat : toujours aussi laid, avec en plus un en-tête de colonne par défaut « A » (p. 151).

C'est la pratique que le chapitre nommera « keyhole surgery » (p. 172) : une fonctionnalité à la fois, à travers toutes les couches, sans arracher l'application. Le livre justifie le choix par le coût d'un gros remaniement : une fois commencé, on ne peut plus s'arrêter, on ne peut plus intégrer sans créer de branche, et la fusion avec l'équipe devient plus difficile.

### 2.2 Afficher les prix : le test tire la structure

Le test de bout en bout est enrichi, pas dupliqué : il vérifie désormais une ligne complète — identifiant d'article, dernier prix, dernière enchère, statut (p. 152). Le driver cherche une ligne de tableau dont les cellules portent ces valeurs. L'échec est précis : la ligne n'a qu'une cellule, et « component 0 text was "Bidding" » (p. 153).

La remontée se fait de l'événement vers l'affichage. `AuctionMessageTranslator` n'a pas besoin de changer. `AuctionSniper` doit transmettre son état : plutôt que d'ajouter les mêmes arguments aux quatre méthodes de `SniperListener`, les auteurs introduisent un VALUE TYPE, `SniperState` (ensuite renommé), qui regroupe identifiant, dernier prix et dernière enchère. C'est le « bundling up » décrit p. 59. Les champs sont `public final` : l'immutabilité est évidente, les accesseurs ne sont pas encore justifiés, l'ambition est de les remplacer plus tard par des méthodes d'action (p. 154). `equals()`, `hashCode()` et `toString()` sont générés par réflexion, ce qui est admis comme prématuré mais immédiatement utile aux tests.

Décision annexe : l'identifiant d'article est passé au constructeur d'`AuctionSniper`. Il est disponible, et le Sniper ne doit pas dépendre de l'objet `Auction` pour le retrouver, car celui-ci pourrait avoir sa propre forme d'identifiant (p. 155).

Le premier test unitaire touché est celui du Sniper, `bidsHigherAndReportsBiddingWhenNewPriceArrives()`, qui attend désormais `sniperBidding(new SniperState(...))`. Vient ensuite un test du modèle de table, `setsSniperValuesInColumns`, qui introduit une exception assumée à la règle « Only Mock Types That You Own » : il mocke `TableModelListener`, parce que le design du `TableModel` de Swing s'y prête (p. 157). Les tests vérifient le nombre de colonnes, la notification d'un changement de ligne, et les valeurs par colonne. Comme `TableModelEvent` n'a pas d'`equals()`, un matcher compare réflexivement les propriétés (`samePropertyValuesAs`). L'énumération `Column` remplace les index entiers, « more meaningful than just using integers » (p. 156).

L'implémentation utilise un `switch` sur `Column`, avec un `default` qui lève une exception pour satisfaire le compilateur. Les auteurs notent qu'ils n'aiment pas le `switch`, « as it's not object-oriented » (p. 158), et le gardent à l'œil. Un `SniperState` vide (`STARTING_UP`) permet d'afficher quelque chose avant la connexion.

Le test de bout en bout progresse alors d'un cran et échoue sur le dernier prix : « component 1 text was "1000" » au lieu de 1098, alors que la colonne de statut affiche déjà correctement « Winning » (p. 159). **Un test de bout en bout qui avance par échecs successifs donne une carte de progression** : chaque colonne correcte est une preuve partielle, chaque colonne fausse est la prochaine tâche.

### 2.3 Simplifier les événements : détecter la duplication par l'ennui

Le programme doit maintenant traiter Winning, Lost et Won comme Bidding. Le livre décrit l'ennui : trop de travail répétitif pour faire passer chaque cas à travers les couches. Puis vient le diagnostic : si l'on continue, l'état du Sniper sera transmis par **deux mécanismes** — le choix de la méthode de listener et l'objet d'état. « That's one mechanism too many » (p. 159).

La décision est de tout ramener à une seule notification, `sniperStateChanged(SniperSnapshot)`, qui porte à la fois les prix et le statut. Pour rendre les noms justes, l'ancien `SniperState` devient `SniperSnapshot` — « a description of the Sniper's relationship with the auction at this moment in time » (p. 159) — et le nom libéré `SniperState` devient l'énumération JOINING, BIDDING, WINNING, LOST, WON. La colonne `SNIPER_STATUS` devient `SNIPER_STATE`.

L'encadré « 20/20 Hindsight » (p. 160) est important pour la thèse du livre : les auteurs ne présentent pas ces renommages comme des erreurs évitables par plus de design initial. Ils affirment que « nothing shakes out a design like trying to implement it », que peu de développeurs savent concevoir juste du premier coup, et que leur mécanisme est d'aller tôt dans les zones critiques, de prendre de petits pas et de compter sur les tests pour protéger les changements.

Conséquence sur les tests : comme la méthode ne distingue plus les événements, il faut regarder l'objet. Un matcher `aSniperThatIs(BIDDING)` extrait le champ `state` via `FeatureMatcher` (p. 161). Le livre présente ces petites méthodes comme des **extensions du langage d'expression de jMock** : « creating new nouns in jMock's expectation language » (p. 162).

### 2.4 Remplir les nombres, puis convertir Won et Lost

Le test `reportsIsWinningWhenCurrentPriceComesFromSniper()` est réécrit pour appeler `currentPrice()` deux fois : une fois pour déclencher l'enchère, une fois pour signaler que le prix vient du Sniper. Le Sniper conserve son dernier `SniperSnapshot` et le fait évoluer par des méthodes dédiées : `joining()`, `bidding(prix, enchère)`, `winning(prix)`. `winning()` conserve la dernière enchère, ce qui explique que le snapshot gagnant porte deux fois 135 dans le test (p. 162).

Le livre parle d'un « nearly a state machine » (p. 163) : les transitions sont exprimées par des constructeurs nommés, ce qui offre un mécanisme propre pour changer d'état et packager la lecture/écriture des champs, mais les transitions illégales ne sont pas interdites.

La conversion de Won et Lost simplifie encore : le champ `isWinning` disparaît, la décision passe dans `SniperSnapshot.closed()`, qui interroge `state.whenAuctionClosed()`. L'énumération implémente cette méthode par constante : JOINING et BIDDING donnent LOST, WINNING donne WON ; les constantes LOST et WON héritent de l'implémentation par défaut, qui lève un `Defect` (« Auction is already closed »). Les auteurs préféreraient un champ, mais le compilateur Java ne permet pas à une constante d'en référencer une autre définie plus bas (p. 165).

L'encadré « Not Too Small to Test » (p. 165) est un des points de méthode les plus nets du chapitre. `SniperState` semblait trop simple pour mériter un test, puisqu'il est exercé à travers `AuctionSniper`. Le test écrit quand même a révélé que la fermeture d'une enchère déjà fermée n'était pas gérée. La correction est une exception de défaut, pas un comportement métier. Deux choses s'y disent : **la simplicité apparente n'est pas une dispense de test**, et les erreurs de programmation doivent être distinguées des échecs d'environnement. Le livre reconnaît qu'il vaudrait mieux rendre le cas impossible, sans voir comment.

### 2.5 Nettoyer ce que la simplification a rendu inutile

Trois nettoyages suivent, tous mécaniques et tous guidés par ce qui vient d'être unifié.

1. **Le modèle de table** : `setStatusText()` disparaît, les chaînes de statut migrent de `MainWindow` vers `SnipersTableModel`, avec un helper `textFor(SniperState)` (p. 166).
2. **La colonne objet** : le `switch` est remplacé par une méthode abstraite `valueIn(SniperSnapshot)` implémentée par chaque constante de `Column`. `getValueAt()` devient une ligne. Un test unitaire de `Column` est écrit, « it may seem unnecessary now, but it will protect us when we make changes » (p. 167).
3. **Le chemin d'événement** : `MainWindow` ne fait plus que relayer, ce qui ne vaut plus une méthode. `SnipersTableModel` implémente `SniperListener`. `SniperStateDisplayer` devient un DECORATOR renommé `SwingThreadSniperListener`, dont le seul rôle restant est de pousser les mises à jour sur le thread Swing. `Main` branche le Sniper directement sur le modèle de table.

Le livre note que `SniperStateDisplayer` « still serves a useful purpose » (p. 168) : le threading n'est pas une traduction de domaine, c'est une contrainte technique, et le DECORATOR l'isole. La figure 15.4 montre le modèle de table comme listener du Sniper.

### 2.6 Les titres de colonnes

Le dernier détail visible est l'en-tête « A ». Le test de bout en bout est enrichi via `driver.hasColumnTitles()` et vérifie aussi le titre de la fenêtre. L'échec est explicite : « component 0 text was "A" » (p. 169). L'implémentation ajoute un champ `name` à chaque constante de `Column` et `getColumnName()` dans le modèle. Le test unitaire boucle sur toutes les valeurs de l'énumération (p. 170).

Le livre s'arrête là sur l'esthétique : bordures, alignement, `CellRenderer`, `TableColumnModel` sont laissés au lecteur, car ils n'ajoutent rien au processus (p. 171).

### 2.7 Observations du chapitre

- **Responsabilité unique** : `SnipersTableModel` représente l'état de l'enchère dans l'interface, et rien d'autre. Il aurait pu décider d'enchérir « because that would be simpler », mais la politique d'enchère serait alors introuvable et couplée à l'interface (p. 171).
- **Keyhole surgery** : des tranches minces de comportement à travers tout le système, plutôt qu'un remplacement global (p. 172).
- **Hypersensibilité du programmeur** : repérer l'ennui du copier-coller comme signal de conception, tout en sachant différer quand le code n'est pas encore compris (p. 172). Le livre avertit : il n'y a pas de technique reproductible, cela demande du jugement.
- **Célébrer le changement d'avis** : citer Keynes — « When the facts change, I change my mind. What do you do, sir? » (p. 172) — et considérer le renommage comme une preuve de compréhension, pas de faiblesse.
- **Ce n'est pas la seule solution** : `AuctionSniper` n'a peut-être pas besoin de savoir s'il a gagné ; seule l'interface s'en soucie. Les auteurs le disent explicitement et ne le font pas, faute de savoir si c'est le bon choix (p. 173).

---

## 3. Chapitre 16 — Enchérir sur plusieurs articles (p. 175-189)

### 3.1 Le test, et le piège des faux positifs

Le test `sniperBidsForMultipleItems()` démarre deux serveurs d'enchère, `item-54321` et `item-65432`, et fait enchérir l'application sur les deux. Il faut aussi déclarer un second utilisateur XMPP, `auction-item-65432`, côté serveur de test (p. 176).

Un détail de méthode mérite d'être retenu : les vérifications d'affichage sont **regroupées** à la fin, au lieu d'être placées juste après le déclencheur correspondant. La raison est un faux positif rencontré dans une version antérieure : chaque vérification attrapait le changement le plus récent, celui que l'on venait de provoquer. Grouper les assertions garantit qu'elles sont vraies **en même temps** (p. 176). C'est une leçon sur les tests asynchrones : une assertion qui réussit peut ne prouver que la fraîcheur d'un état, pas sa persistance.

### 3.2 Adapter l'outillage

`ApplicationRunner` passe de un à plusieurs serveurs (`FakeAuctionServer...`), reconstruit la ligne de commande (hôte, identifiant, mot de passe, puis les articles) et vérifie une ligne « Joining » par article (p. 177). Le test échoue alors sur un message cryptique : `Expected: is not null / got: null` dans `SingleMessageListener.receivesAMessage()`.

Le livre s'arrête pour améliorer le diagnostic : fusionner les deux assertions en `assertThat(message, hasProperty("body", messageMatcher))`, ce qui produit « Expected: hasProperty("body", "SOLVersion: 1.1; Command: JOIN;") / got: null » (p. 178). Le prétexte est l'occurrence répétée du message ; la leçon est générale : **un test dont l'échec ne dit pas ce qui manque coûte du temps à chaque exécution**. Une variante par `FeatureMatcher` serait mieux typée ; elle n'est pas retenue.

### 3.3 Séparer la connexion de l'enchère

`Main` est restructuré : la connexion XMPP est créée une fois, puis une boucle parcourt les arguments à partir de l'index 3 et appelle `joinAuction(connection, itemId)`. `notToBeGCd` passe d'une valeur à une collection. Le livre commente : « This is ugly, but it does show us a separation between the code for the single connection and multiple auctions » (p. 179). La laideur est acceptée provisoirement, avec la mention qu'elle sera nettoyée ; c'est exactement le genre de compromis que le chapitre 17 traitera.

Le test échoue ensuite sur l'affichage : une seule ligne est attendue pour `item-65432`, mais la ligne 0 contient `item-54321`, donc un des articles est ignoré (p. 179). Le livre signale au passage que l'ordre d'arrivée des deux enchères est indéterminé, ce qui rend le test dépendant du timing : il peut échouer en cherchant l'un ou l'autre.

### 3.4 Étendre le modèle de table

`SnipersTableModel` reçoit `addSniper(SniperSnapshot)`. Comme l'appel vient de la boucle de `Main`, hors du thread Swing, il est encapsulé dans `SwingUtilities.invokeAndWait()` (p. 180). Le modèle lui-même reste mono-thread, ce qui permet des tests unitaires directs.

Les tests ajoutés dessinent les règles du modèle :

| Test | Ce qu'il fixe |
|---|---|
| `notifiesListenersWhenAddingASniper` | une insertion notifie un événement de type insertion, la ligne apparaît et contient le snapshot |
| `setsSniperValuesInColumns` (adapté) | l'insertion est une infrastructure tolérée (`allowing`), seule la mise à jour de la ligne 0 est assertée |
| `holdsSnipersInAdditionOrder` | les lignes conservent l'ordre d'ajout |
| `updatesCorrectRowForSniper` | une mise à jour vise la bonne ligne |
| `throwsDefectIfNoExistingSniperForAnUpdate` | une mise à jour sans ligne correspondante est une erreur de programmation |

Deux décisions de conception y apparaissent. D'abord, `SniperSnapshot.isForSameItemAs()` décide lui-même de l'identité, au lieu que le modèle extraie et compare les identifiants : meilleure répartition des responsabilités et protection contre le « feature envy » (p. 181). Ensuite, l'absence de ligne correspondante lève un `Defect`, pas une exception métier. Le modèle remplace son champ unique par une collection et déclenche `fireTableRowsInserted`.

Le livre souligne que l'indexation dans une grille logique est un domaine où le TDD paie particulièrement : « Getting indexing right can be tricky » (p. 182), et les tests clarifient les bornes avant de vérifier l'implémentation.

### 3.5 Ajouter des articles depuis l'interface

Le design se simplifie : un champ de saisie et un bouton dans une barre supérieure, au lieu d'une boîte de dialogue. Le test de bout en bout n'a pas à changer de sens ; c'est `ApplicationRunner` qui change d'implémentation : `startSniper()` démarre l'application, puis `startBiddingFor(itemId)` remplit le champ et clique. Le driver échoue faute de `JTextField` nommé (p. 184).

`makeControls()` construit la barre, et le test échoue alors sur la ligne absente du tableau (p. 185). C'est le « design moment » : le bouton et le champ sont dans `MainWindow`, la connexion et le chat dans `Main` ; il faut un intermédiaire. Les auteurs utilisent des cartes CRC pour visualiser les rôles et concluent que `MainWindow` ne doit pas gérer « connection » ou « chat » : il délègue les actions extérieures à un collaborateur. Naît `UserRequestListener.joinAuction(String itemId)` (p. 185).

### 3.6 Un niveau de test intermédiaire

Impossible d'écrire un simple test unitaire à cause du thread Swing : rien ne garantit que le code a fini de s'exécuter quand les assertions passent. Le livre introduit donc un test d'intégration, au sens « how our code works with a third-party library », avec WindowLicker, et un `ValueMatcherProbe` qui attend une valeur (p. 186). La sonde est réessayée jusqu'à satisfaction ou expiration.

L'implémentation vide fait échouer le test sur « Received nothing » (p. 187). `MainWindow` utilise `Announcer` pour gérer ses listeners et un `ActionListener` qui extrait le texte du champ et l'annonce. Le point de méthode est net : `MainWindow` **traduit** un événement interne à Swing (`ActionListener`) en un événement du domaine (`UserRequestListener`) ; il ne sait pas ce que fera l'implémentation.

L'anecdote « Micro-Hubris » (p. 187) vaut d'être citée : la première version retournait le **nom** du champ (`item-id`) au lieu de son **texte** (`item id`). C'est précisément le bug difficile à démêler dans un test de bout en bout, et la justification du test d'intégration.

### 3.7 Recâbler `Main`, et s'arrêter

`Main` implémente le listener en y inlinant l'ancien `joinAuction()`. Le wrapper `safelyAddItemToModel()` disparaît : le listener est appelé sur le thread Swing. Le livre note que ce n'est « pas évident depuis le code tel qu'il est » et qu'il faudra y revenir (p. 188). Les tests de bout en bout passent, « slightly stunned ».

### 3.8 Observations du chapitre

- **Le payback du remaniement** : convertir le test à plusieurs articles a été facile, l'essentiel du travail consistant à démêler du code existant (p. 189).
- **Un seul lieu de compromis** : toutes les classes ont une responsabilité focalisée, sauf `Main`, où sont empilés les compromis.
- **Honnêteté sur les tests** : l'effort d'écrire assez de tests a forcé à considérer des cas limites qui auraient été laissés de côté.
- **TDD confidentiel** : le livre avoue omettre des tentatives. Le signal qui les a remis sur la voie : quand les tests devenaient difficiles à écrire, « the setup and our assertions kept drifting apart » (p. 189). C'est un critère de conception très concret : **un test dont la mise en place et l'assertion divergent signale une responsabilité mal placée**.
- **« Ship It? »** : non. « We don't believe that "working" is the same thing as "finished" » (p. 189). Le code de `Main` n'est pas testable autrement que de bout en bout, et ne donne aucun retour unitaire sur sa qualité interne.

---

## 4. Chapitre 17 — Démêler `Main` (p. 191-203)

### 4.1 Le rôle de `Main`

Le livre propose une image : pour tout programme non trivial, la classe de haut niveau est un « matchmaker » qui trouve les composants et les présente les uns aux autres, puis s'efface (p. 191). `Main` fait cela, mais implémente aussi des composants : trop de responsabilités. L'indice donné est simple et transférable : **regarder les imports**. `Main` importe trois paquets étrangers (`java.awt.event`, `javax.swing`, `org.jivesoftware.smack`) plus le paquet applicatif, et il existe une boucle de paquets entre le niveau supérieur et l'UI. Java la tolère ; ce n'est pas une raison pour s'en réjouir.

### 4.2 Extraire le chat

`joinAuction()` entremêle deux niveaux de domaine : l'enchère et la messagerie. L'objet qui verrouille le code sur Smack est le `Chat`, référencé trois fois (pour éviter le garbage collection, pour construire `XMPPAuction`, pour attacher le listener). Impossible de le déplacer tant que `XMPPAuction`, `Chat` et `AuctionSniper` forment une boucle de dépendances.

La solution est un `Announcer<AuctionEventListener>` : le traducteur annonce des événements à un annonceur, et le Sniper est ajouté comme listener après coup. Cela donne au Sniper le rôle de **notification** au sens des stéréotypes d'objets (p. 52), et non de dépendance construite. Le livre reconnaît que le code paraît d'abord pire, puis invite à « squinter » : les trois dernières lignes se lisent en termes d'enchères et de snipers (p. 193).

Ensuite, tout le chat — création, format d'identifiant, annonceur — est poussé dans `XMPPAuction`, qui prend la connexion et l'identifiant d'article. L'interface `Auction` gagne la gestion des listeners. Seul reste le « wart » de `notToBeGCd`.

### 4.3 Tester l'intégration de `XMPPAuction`

Un test d'intégration vérifie que `XMPPAuction` sait créer un chat, s'attacher à un serveur, rejoindre et recevoir la fermeture. Il utilise `FakeAuctionServer` et un `CountDownLatch` pour attendre l'événement, avec un `AuctionEventListener` dont seule `auctionClosed()` a un effet (p. 194). Le test réutilise l'infrastructure de bout en bout existante plutôt que d'en inventer une pour ce seul cas.

`XMPPAuction` et `AuctionMessageTranslator` migrent dans un paquet `auctionsniper.xmpp`, avec leurs tests. Un doute est consigné : le constructeur fait un vrai travail (créer un chat), alors que les auteurs préfèrent des constructeurs qui ne font qu'affecter des champs. Ils se convainquent que c'est du code de « veneer », un pont vers une bibliothèque externe, testable seulement en intégration parce que Smack impose ses propres constructeurs compliqués (p. 195).

### 4.4 Extraire la connexion : `AuctionHouse`

Le type suivant encapsule la connexion et fabrique des `Auction` par article. Le nom est cherché longtemps, dans le langage du domaine : ce sera `AuctionHouse`, avec `Auction auctionFor(String itemId)` (p. 196). `XMPPAuctionHouse.connect(...)` porte la connexion et le format d'identifiant d'enchère ; `Main` n'a plus qu'un import XMPP.

Le test d'intégration est rétrofité pour passer par la fabrique et renommé `XMPPAuctionHouseTest` ; les constantes de message vont dans `XMPPAuction`, celles d'identifiant de connexion dans `XMPPAuctionHouse`. Le livre y voit une confirmation : le champ d'utilisation des constantes se rétrécit (p. 197).

### 4.5 Extraire le modèle de table : `SniperLauncher`, `SniperCollector`, `SniperPortfolio`

L'implémentation anonyme de `UserRequestListener` devient une classe, `SniperLauncher`, pour rendre ses dépendances visibles ; `notToBeGCd` devient local à la classe. Mais l'usage du modèle de table y est maladroit : on lui donne un snapshot initial, on l'attache au Sniper **et** à l'enchère, et le snapshot initial est créé deux fois (ici et dans le constructeur du Sniper). Le launcher est donc réduit à sa fonction : créer un `AuctionSniper`, l'attacher à l'enchère, puis confier l'acceptation du Sniper à un rôle séparé, `SniperCollector`, implémenté par le modèle de table (p. 198).

Le test `addsNewSniperToCollectorAndThenJoinsAuction()` vérifie **l'ordre** : attacher le listener à l'enchère, ajouter le Sniper au collecteur, puis seulement `join()`. Il utilise `States` de jMock pour exprimer que les deux premières actions ont lieu avant la jonction, et un matcher `sniperForItem(itemId)` pour identifier le Sniper (p. 198). C'est un cas où le test porte sur une séquence, pas sur un résultat : le contrat est « ne pas rejoindre avant d'être prêt à recevoir ».

Conséquence : le listener du Sniper passe de dépendance à notification, pour pouvoir être ajouté après construction. `SnipersTableModel` implémente `SniperListener` et `SniperCollector` ; `addSniper()` conserve une référence (le `notToBeGCd` local au modèle), ajoute le snapshot initial et branche un `SwingThreadSniperListener`. Le livre note comme signe favorable que ce DECORATOR Swing se retrouve désormais dans la partie Swing, et non dans le launcher générique.

Reste que le modèle de table cumule deux rôles : tenir le registre des snipers et l'afficher. Un `SniperPortfolio` est extrait pour tenir la liste ; il implémente `SniperCollector` et notifie des `PortfolioListener`. `MainWindow` crée le modèle et l'enregistre comme listener du portefeuille. `Main` se réduit à deux gestes : construire la fenêtre avec le portefeuille, et enregistrer `new SniperLauncher(auctionHouse, portfolio)` comme listener de requêtes utilisateur (p. 200). Le portefeuille tenant les snipers, `notToBeGCd` disparaît.

### 4.6 Observations du chapitre

- **Architecture incrémentale** : la structure obtenue correspond à PORTS AND ADAPTERS. Le cœur (`AuctionSniper`) dépend de code de pontage (`SnipersTableModel`) qui pilote du code technique (`JTable`) ; le domaine ignore l'infrastructure. `Main` est l'exception, le point d'entrée qui lie tout (p. 201).
- **Le design n'a pas été posé d'emblée** : il est arrivé « almost automatically by just following the code and taking care to keep it clean » (p. 201). C'est une affirmation d'expérience, pas une preuve.
- **Three-point contact** : ne bouger qu'un membre à la fois, comme en escalade, pour rester à quelques minutes du code qui marche (p. 202). La métaphore est jolie ; elle ne quantifie rien.
- **Structure dynamique autant que statique** : Steve s'est bloqué en extrayant le portefeuille, en se demandant si `sniperAdded()` était appelé sur le thread Swing, avant de se rappeler que l'événement vient d'un clic de bouton. Leçon : le refactoring est une activité de design, et il faut parfois dessiner un diagramme d'interaction, pas seulement des classes (p. 203).
- **Le compromis sur `notToBeGCd`** : la solution retenue dépend d'un effet de bord (le portefeuille garde la référence). Les auteurs l'assument : « We're relying on a side effect of the application to fix an issue in the XMPP code » (p. 203). L'alternative — faire tenir les `XMPPAuction` par `XMPPAuctionHouse` avec un listener de cycle de vie — est décrite mais non tranchée : « There is no obvious choice here ».

---

## 5. Chapitre 18 — Les détails : le prix plafond (p. 205-213)

### 5.1 Un état « en train de perdre »

L'application n'est pas déployable en l'état : rien ne borne les enchères, ce qui pourrait coûter très cher. Le « stop price » est la limite haute. Son introduction crée un état nouveau : un Sniper peut perdre **avant** la fermeture. On pourrait le marquer LOST immédiatement, mais les utilisateurs veulent connaître le prix final après leur retrait ; l'état LOSING est donc distinct (p. 205). Une fois sorti à son prix plafond, le Sniper ne peut plus gagner : il attend la fermeture en acceptant les prix supérieurs des autres.

Le diagramme d'états de la figure 9.3 est amendé (figure 18.1), et le livre insiste : les diagrammes de transition se transposent directement en tests, ce qui permet de montrer que toutes les possibilités sont couvertes (p. 212).

### 5.2 Le test de bout en bout

`sniperLosesAnAuctionWhenThePriceIsTooHigh()` fixe un plafond à 1100 : prix 1000 + 98, enchère à 1098 ; puis un prix 1197 + 10 d'un tiers, le Sniper doit afficher « Losing » avec un dernier prix de 1197 et une dernière enchère de 1098 ; puis 1207 + 10, toujours « Losing » ; à la fermeture, « Lost » avec 1207 et 1098 (p. 206). Le test vérifie donc **deux choses distinctes** : cesser d'enchérir, et continuer à suivre le prix sans changer de dernière enchère.

Deux méthodes sont ajoutées à l'outillage. `startBiddingWithStopPrice()` remplit un second champ et clique ; les tests existants sans plafond utilisent `Integer.MAX_VALUE` comme « pas de plafond » (p. 207). `hasShownSniperIsLosing()` réutilise la vérification de ligne avec le nouvel état.

L'échec est d'abord l'absence du champ : « contained 0 JTextField (with name "stop price") » (p. 207). Une fois le champ ajouté (un `JFormattedTextField` contraint aux entiers, plus des labels), l'échec devient métier : le diagnostic pointe une cellule de la ligne attendue en état Losing (`component 1 text was "1197"`) — le Sniper a continué d'enchérir au lieu de se retirer (p. 208). **Le test de bout en bout distingue successivement un défaut d'interface et un défaut de politique**, ce qui est exactement la progression en tranches revendiquée.

### 5.3 Faire circuler le plafond : introduire `Item`

L'option évidente est d'ajouter un argument `stopPrice` à `joinAuction()` et à toute la chaîne. Les auteurs prennent une autre voie, pour faire un point de conception : l'interface construit une **description de la politique** de l'utilisateur — « bid on this item » devenu « bid up to this amount on this item » (p. 208). Cette structure mérite un type.

`Item` est introduit comme VALUE TYPE à champs publics immuables (`identifier`, `stopPrice`), avec `equals`, `hashCode`, `toString`. C'est un exemple de « budding off » (p. 59) : un type provisoire qui nomme un concept et offre un point d'accroche aux fonctionnalités suivantes (p. 209). `UserRequestListener.joinAuction(Item)` remplace la signature à `String`.

Le test d'intégration de `MainWindow` est adapté, et le livre signale un changement de langage révélateur : la variable `buttonProbe` devient `itemProbe`, parce qu'elle ne décrit plus la structure de l'interface mais une collaboration entre `MainWindow` et ses voisins (p. 209). `MainWindow` extrait `itemId()` et `stopPrice()` du formulaire et annonce un `Item`.

`Item` traverse ensuite `SniperLauncher`, `AuctionHouse` et `AuctionSniper` ; les erreurs de compilation guident la propagation. Le livre note le bénéfice : le code indique désormais où se prennent les décisions d'enchère, sans suivre une chaîne d'appels pour savoir quelles chaînes sont pertinentes (p. 210).

### 5.4 Retenir le Sniper

Les tests unitaires couvrent les transitions de la figure 18.1 :

- ne pas enchérir et passer LOSING si le prix suivant dépasse le plafond ;
- idem si le **premier** prix dépasse le plafond ;
- LOST à la fermeture si l'on est LOSING ;
- rester LOSING une fois le plafond atteint ;
- ne pas enchérir et passer LOSING si le prix après une victoire dépasse le plafond.

Le premier test montre la mécanique d'assertion : `allowingSniperBidding()` met le Sniper dans l'état « bidding » (infrastructure), puis l'expectation porte sur le snapshot LOSING. Le livre insiste sur cette distinction entre mise en place et assertion : « the only way for the tests to remain meaningful » (p. 210).

L'implémentation ajoute une condition : `item.allowsBid(bid)` où `bid = prix + incrément`, sinon `snapshot.losing(prix)`. `losing()` conserve `lastBid`, ce qui explique que la dernière enchère reste 1098 alors que le prix monte à 1207. `allowsBid()` est `bid <= stopPrice` (p. 211).

### 5.5 Observations du chapitre

- **Interface incrémentale** : la réponse à « aurait-on dû prévoir ? » est « it depends, but you have more flexibility than you might think » (p. 212). Pour une application simple, une conception d'interface plus poussée au départ serait raisonnable ; l'exemple veut surtout montrer qu'on peut répondre au changement si tests et code restent souples.
- **Les autres techniques de modélisation restent utiles** : TDD ne remplace pas les diagrammes d'états ; il s'appuie dessus. Le diagramme sert de support de couverture, pas de fin en soi (p. 212).
- **Les types du domaine valent mieux que les chaînes** : citation de Perlis — « The string is a stark data structure and everywhere it is passed there is much duplication of process » (p. 213). Les auteurs regrettent de ne pas avoir créé `Item` plus tôt, probablement à l'extraction de `UserRequestListener`. Ils auraient alors indexé la table sur un `Item`, et non sur un identifiant, ce qui aurait ouvert la possibilité de plusieurs politiques pour un même article (p. 213).

---

## 6. Chapitre 19 — Gérer l'échec (p. 215-226)

### 6.1 Une politique explicite

Le produit suppose que le service d'enchères peut échouer ou envoyer des messages malformés. La politique est énoncée avant tout code : un message incompréhensible marque **cette** enchère comme Failed, ignore les mises à jour ultérieures, et n'est jamais récupéré. Le service étant un agrégateur, l'échec d'une enchère ne compromet pas les autres (p. 215). En pratique : remettre prix et enchère à zéro, afficher « Failed », et consigner l'événement.

La note de bas de page est honnête : un site qui garble régulièrement ses messages ne survivrait pas, et aucun enchérisseur sérieux n'accepterait de laisser son enchère en suspens ; « perhaps you can let us get away with this one » (p. 215, n. 1). C'est un choix de simplification assumé.

### 6.2 Le test, et l'art de prouver qu'il ne se passe rien

Le test `sniperReportsInvalidAuctionMessageAndStopsRespondingToEvents()` engage deux enchères, fait enchérir sur la première, envoie un message invalide, vérifie l'affichage Failed, puis renvoie un prix valide sur la première et vérifie que rien ne change. Pour que la dernière vérification ne passe pas sur un état périmé, un helper `waitForAnotherAuctionEvent()` provoque un événement **sur la seconde enchère** et attend qu'il se propage (p. 216).

C'est le point de méthode le plus subtil du chapitre : **tester une absence exige un point de synchronisation**. Sans l'événement témoin, l'assertion finale pourrait réussir parce que le système n'a pas encore traité le prix, et non parce qu'il l'a ignoré. Le livre renvoie au chapitre 27 pour l'asynchronie.

### 6.3 Détecter

Le test échoue d'abord sur une ligne à 500 au lieu de 0, et l'erreur révèle qu'il y a deux lignes (la seconde pour l'autre enchère) : « in row 0: component 1 text was "500" / in row 1: component 0 text was "item-65432" » (p. 217). Le diagnostic localise à la fois le symptôme (prix non remis à zéro) et le contexte (table multi-lignes).

La détection appartient au traducteur. Smack **avale** les exceptions levées par les `MessageHandler` : il faut donc que le handler attrape tout. Un test avec un message « a bad message » provoque une `ArrayIndexOutOfBoundsException` ; la correction extrait le corps de `processMessage()` dans `translate()` et l'entoure d'un `try/catch (Exception)`. Le livre justifie la grossièreté du catch : « we either parse the message or we don't » (p. 218).

Un second mode d'échec est traité : un message bien formé mais incomplet. `get(name)` lève une `MissingValueException` quand un champ manque ; des tests couvrent l'absence de type d'événement ou de prix. Une nouvelle méthode `auctionFailed()` est ajoutée à `AuctionEventListener`, ce qui casse la compilation du Sniper et impose une implémentation vide provisoire.

### 6.4 Afficher

`AuctionSniper.auctionFailed()` fait passer le snapshot à `failed()`, qui remet prix et enchère à zéro et met l'état FAILED. Les tests unitaires vérifient la transition depuis chaque état (au moins « bidding »), avec deux helpers : `ignoringAuction()` pour laisser passer les appels sans les assertér, et `expectSniperToFailWhenItIs(état)` pour décrire le résultat attendu, y compris l'état antérieur (p. 218). L'affichage fonctionne, mais le test de bout en bout échoue encore : le Sniper continue de recevoir les événements.

### 6.5 Déconnecter

La coupure consiste à retirer le traducteur de l'ensemble des `MessageListener` du chat. L'opération est sûre pendant le traitement d'un message, car `Chat` stocke ses listeners dans une collection « copy on write » (p. 219).

Une option est écartée : le faire dans `processMessage()`, qui reçoit le chat en argument. Deux doutes la disqualifient. Cela obligerait à mocker une classe concrète (`Chat`), donc à définir une relation avec une implémentation plutôt qu'avec un rôle. Et cela donnerait au traducteur une seconde responsabilité : décider quoi faire en cas d'échec.

L'option retenue ajoute un listener de déconnexion à côté du traducteur, via l'infrastructure d'annonce existante : `chatDisconnectorFor(translator)` retourne un `AuctionEventListener` dont seule `auctionFailed()` fait quelque chose (retirer le listener), les autres méthodes étant vides. Le livre concède que c'est plus compliqué et plus long que l'alternative, mais met en avant la responsabilité unique : le comportement du système vient de l'assemblage d'objets simples. Il cite Gertrude Stein — « There is no there there » (p. 220) — pour décrire la sensation que le comportement est toujours ailleurs, et assume l'inconfort.

### 6.6 Enregistrer

Le test de bout en bout comportait un `reportsInvalidMessage()` laissé en attente. Le compléter suppose de lire un fichier de log. `AuctionLogDriver` lit le fichier avec Commons IO et vérifie qu'il contient le message ; `clearLog()` supprime le fichier et **réinitialise le `LogManager`**, ce que le livre qualifie de triche, puisqu'on n'est pas censé partager l'espace d'adressage avec l'application (p. 221). Le test ne prouve qu'une chose : les pièces s'emboîtent et quelque chose atteint le log. Les auteurs l'annoncent : un test plus précis du contenu viendra.

Côté production, un rôle est inventé : `XMPPFailureReporter.cannotTranslateMessage(auctionId, failedMessage, exception)`. Le traducteur le reçoit par constructeur et l'appelle **avant** de notifier les listeners (p. 222). Le principe de responsabilité unique interdit au traducteur de décider comment rapporter.

`LoggingXMPPFailureReporter` formate le message et appelle `Logger.severe()`. Son test mocke la classe `Logger` via `ClassImposteriser`, avec un `@AfterClass` qui réinitialise le logging (p. 223). Le livre justifie longuement cette entorse à sa propre règle : ce qui est testé est le rendu des valeurs et le niveau de sévérité ; la classe est un shim mince au-dessus du logging ; l'API Java est stable ; introduire une indirection supplémentaire serait du zèle. Il précise les limites : jamais pour une classe interne (on écrirait une interface), et si le reporter grossissait, un formateur séparé serait extrait (p. 224).

Enfin, `XMPPAuctionHouse` construit le reporter, un `FileHandler` et un `SimpleFormatter`, et le passe à chaque `XMPPAuction`, donc à chaque traducteur. Le nom du fichier de log y migre depuis le driver de test, et une `XMPPAuctionException` regroupe les échecs du paquet. Le test de bout en bout passe entièrement (p. 225).

### 6.7 Observations du chapitre

- **« Inverse Salami »** : ajouter la fonctionnalité en tranches minces mais cohérentes — tests, code juste suffisant, restructuration, livraison — et laisser le compilateur guider la propagation dans un langage statique (p. 225-226).
- **Petites méthodes pour exprimer l'intention** : `translatorFor()` évite de répéter un nom de classe, `chatDisconnectorFor()` nomme un comportement qui serait autrement un bloc anonyme opaque. L'objectif est de rendre chaque niveau lisible jusqu'à ce qu'il faille bien écrire une construction Java (p. 226).
- **Le logging est aussi une fonctionnalité** : le définir dans les termes de ceux qui le consomment, pas dans ceux de l'implémentation courante. Le livre considère le logging ad hoc comme un mélange de niveaux et une dispersion de l'infrastructure (p. 226).

---

## 7. La trame commune : ce que chaque test force à décider

Les six chapitres répètent la même boucle, avec des objets différents. Le tableau suivant la résume ; il est une reconstruction du lecteur, pas un tableau du livre.

| Test rouge | Ce qu'il révèle | Décision de découpe |
|---|---|---|
| label « Winning » attendu | le Sniper ne distingue pas l'origine du prix | VALUE TYPE `PriceSource`, décision dans le traducteur |
| « Won » attendu, « Lost » obtenu | le Sniper n'a pas de mémoire | état interne, testé par notifications (`States`) |
| tableau absent | l'interface ne peut plus tenir dans un label | `SnipersTableModel` + VALUE TYPE d'état |
| colonnes fausses | l'état ne circule pas jusqu'au modèle | snapshot unique, listener unique |
| deux lignes attendues, une seule | le modèle est mono-ligne | collection, identité par `isForSameItemAs` |
| champ de saisie absent | l'ajout d'article est hors de l'UI | `UserRequestListener`, test d'intégration Swing |
| perte non affichée | aucune politique de plafond | `Item`, état LOSING, `allowsBid` |
| prix non remis à zéro | l'échec n'est pas un état du domaine | FAILED, `auctionFailed()` |
| événements encore reçus | l'échec n'a pas de conséquence technique | déconnexion par listener dédié |
| fichier de log absent | l'échec n'est pas exploitable | rôle `XMPPFailureReporter` |

Trois régularités méritent d'être nommées, car elles constituent l'enseignement central de cette partie.

**1. Le test choisit le niveau de la découpe.** Un test de bout en bout qui échoue tard ne dit pas où couper ; il dit qu'une couture manque. Les tests unitaires, eux, fixent le contrat d'un objet et rendent visible la responsabilité. Entre les deux, le test d'intégration (`MainWindowTest`, `XMPPAuctionTest`, `SniperLauncherTest`) couvre les zones où un test unitaire serait faux à cause du threading ou d'une bibliothèque. Le livre ne hiérarchise pas ces niveaux en pyramide ; il les emploie selon ce qu'ils peuvent prouver.

**2. La difficulté d'écrire le test est un signal de conception.** Le cas le plus explicite est l'aveu du chapitre 16 : quand « setup and assertions kept drifting apart », c'est que le comportement était attribué au mauvais objet (p. 189). De même, l'impossibilité de tester `MainWindow` sans attendre le thread Swing a produit un test d'intégration, puis un rôle (`UserRequestListener`) qui a rendu la collaboration testable.

**3. Un nom juste est une décision de conception.** `SniperState` → `SniperSnapshot` + `SniperState`, `buttonProbe` → `itemProbe`, `SniperStateDisplayer` → `SwingThreadSniperListener`, et l'implémentation anonyme de `UserRequestListener` → `SniperLauncher`, puis `SniperCollector` et `SniperPortfolio`. Chaque renommage accompagne une séparation de responsabilités ; le livre refuse de traiter le renommage comme un aveu d'échec (p. 172).

---

## Ce que le livre affirme sans le prouver

Cette section ne conteste pas la démarche ; elle distingue ce qui est **argumenté par l'exemple** de ce qui est **affirmé par autorité d'expérience**.

1. **Le coût du remaniement incrémental.** « In "elapsed time," this refactoring didn't take much longer than the time you spent reading it » (p. 202). Aucune mesure, aucune comparaison avec une conception initiale plus complète, aucun relevé du nombre d'aller-retours. L'affirmation est plausible et cohérente avec l'exemple, mais elle n'est pas étayée.

2. **L'absence d'alternative sérieuse.** Le livre se prémunit lui-même : « Examples in books […] tend to read as if there was an inevitability about the solution » (p. 173), et il cite une variante non retenue (un `AuctionSniper` qui ignorerait s'il a gagné). Les encadrés « 20/20 Hindsight » (p. 160) et « TDD Confidential » (p. 189) montrent que la chronologie publiée est reconstruite et amputée des impasses. La structure finale n'est donc pas démontrée nécessaire ; elle est démontrée **atteignable** par ces pas.

3. **Le catch de toutes les exceptions.** Le livre pose une distinction nette entre échec d'environnement et erreur de programmation, et dispose d'un `Defect` pour la seconde (p. 165). Puis il attrape `Exception` dans le traducteur au motif que « we either parse the message or we don't » (p. 218). Or une `NullPointerException` due à un bug interne serait alors convertie en « enchère Failed » et l'enchère silencieusement abandonnée, sans test qui distingue les deux cas. La politique est cohérente avec l'objectif de robustesse, mais elle contredit la convention posée trois chapitres plus tôt ; le livre ne discute pas ce conflit.

4. **La solidité du mapping par `ordinal()`.** `STATUS_TEXT` est un tableau indexé par l'ordinal de `SniperState` (p. 166). Réordonner l'énumération, ou insérer une valeur au milieu, décale silencieusement tous les libellés. Le test `setsUpColumnHeadings` vérifie la correspondance colonne → nom, pas état → texte. Le livre présente l'énumération comme un progrès sur les entiers, mais l'indexation par ordinal réintroduit la fragilité qu'il voulait éviter ; ce point n'est pas relevé.

5. **L'identité d'un article.** `isForSameItemAs()` compare des identifiants (p. 181), alors que le chapitre 18 regrette de ne pas indexer la table sur un `Item` et évoque « trying multiple policies in a single auction » (p. 213). Autrement dit, l'identité retenue est provisoire, et deux enchères sur le même article ne sont pas distinguables dans la table. Le livre le suggère sans le traiter.

6. **La correction de `notToBeGCd`.** Elle repose sur le fait que le portefeuille garde les snipers ; le livre reconnaît que si ce n'est plus le cas, « we will get transient failures that are hard to track down » (p. 203). C'est une correction par effet de bord, assumée, et l'alternative (cycle de vie dans la couche XMPP) est laissée ouverte sans critère de choix.

7. **La preuve apportée par le log.** Le test de bout en bout vérifie qu'une entrée contient le message (p. 221). Il ne prouve ni le format complet, ni la sévérité, ni la rotation, ni la durabilité. Le test unitaire du reporter mocke `Logger`, donc il vérifie l'appel, pas l'écriture. Le livre l'admet ; il reste que la chaîne « exigence de journalisation → preuve » n'est pas bouclée.

8. **La règle « ne mocker que ce qu'on possède » a des exceptions déclarées, mais pas de critère.** Le livre la viole deux fois : pour `TableModelListener` (p. 157), au motif que le design de Swing s'y prête, puis pour `Logger` (p. 223-224), au motif que c'est un shim mince et stable. Chaque justification est locale et convaincante ; aucune ne dit quand l'exception cesse d'être acceptable. Un lecteur ne peut pas en déduire une règle, seulement constater deux jugements.

9. **Le thread Swing.** Le livre supprime `safelyAddItemToModel()` en s'appuyant sur le fait que `UserRequestListener` est appelé sur le thread Swing, tout en écrivant que ce n'est « pas évident depuis le code » (p. 188). Le blocage de Steve au chapitre 17 montre que ce raisonnement est fragile. Aucun test ne vérifie l'invariant de thread ; il est maintenu par convention et par relecture.

10. **Le plafond et la granularité de l'incrément.** `allowsBid(bid)` refuse toute proposition supérieure au plafond, où `bid = prix + incrément` (p. 211). Le livre ne discute pas le cas où une enchère légale **inférieure** au plafond existerait alors que `prix + incrément` le dépasse. Ce n'est peut-être pas un défaut (l'incrément est peut-être un minimum imposé), mais ce n'est pas analysé.

11. **« Working » n'est pas « finished ».** L'affirmation (p. 189) est un jugement professionnel, pas une règle opérationnelle : aucun seuil n'est donné pour décider quand la dette de `Main` doit être payée, sinon « soon », sans autre critère.

12. **La portée des métaphores.** « Keyhole surgery », « three-point contact », « inverse salami » sont des images utiles ; elles ne disent rien de falsifiable sur le risque d'un remaniement donné.

---

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

### Ce qui est raisonnablement concluable

Un agent qui lit ces chapitres peut en tirer des **règles de travail conditionnelles**, chacune appuyée par un épisode précis :

- **Descendre du test de bout en bout vers le point de décision.** Le test de haut niveau décrit le comportement attendu et sert de boussole ; le test unitaire est écrit là où se prend la décision (translator, Sniper, modèle de table). L'ordre « accepter → localiser → unité → remonter » est suivi de façon répétée, du chapitre 14 au chapitre 19.
- **Utiliser des implémentations vides pour garder la compilation.** `sniperWinning()`, `auctionFailed()`, `addUserRequestListener()`, `addSniper()` : l'étape vide est un échafaudage temporaire, pas une fin.
- **Traiter l'ennui et la répétition comme des signaux.** La duplication de deux mécanismes de transmission (méthode + objet) a été détectée parce que les cas restants étaient fastidieux à écrire ; c'est un critère accessible sans intuition rare.
- **Séparer mise en place et assertion.** Les `allowing` de jMock, les matchers dédiés, les helpers nommés : le test doit dire ce qu'il prouve, et seulement cela.
- **Tester l'état par les notifications.** On peut vérifier un comportement dépendant de l'état sans exposer l'implémentation ; le livre en donne la recette (`States`) et en revendique la robustesse au changement.
- **Créer un niveau de test intermédiaire quand le test unitaire est impossible ou trompeur.** Threading Swing, bibliothèques concrètes, fichiers : le test d'intégration est justifié par ce qu'il **peut** observer, pas par une préférence.
- **Rendre les échecs visibles et testables.** Un test qui échoue avec `got: null` est un coût récurrent ; `hasProperty("body", …)` est une amélioration de l'outillage, pas un détail cosmétique.
- **Prouver une absence avec un point de synchronisation.** `waitForAnotherAuctionEvent()` est la réponse concrète au problème « comment savoir que rien ne s'est passé ».
- **Donner un rôle aux préoccupations transverses.** journalisation (`XMPPFailureReporter`), thread (`SwingThreadSniperListener`), connexion (`AuctionHouse`) : chaque préoccupation technique est isolée derrière un type nommé.
- **Reconnaître une architecture émergente sans la décréter.** Le résultat est décrit comme PORTS AND ADAPTERS, mais il est atteint par extractions successives, pas posé a priori.
- **Accepter de renommer.** Les renommages sont corrélés à des découvertes de responsabilité ; les figer trop tôt coûte plus cher que les faire.

Un agent peut également conclure, plus prudemment, que **la qualité d'un test se juge à sa capacité à localiser un défaut et à rester vrai après un remaniement** : les messages d'échec cités (paramètre 2, composant 1, ligne 0) sont traités comme des artefacts de première classe.

### Ce qui n'est pas concluable

- **Que cette conception soit la bonne, ou la seule.** Le livre lui-même la présente comme une solution parmi d'autres (p. 173) et signale des variantes non explorées. Un agent ne peut pas en déduire qu'il faut reproduire `SniperPortfolio`, `SniperCollector` et `SniperLauncher` dans un autre contexte.
- **Que le processus soit économique en général.** Aucune mesure de temps, de défauts, de coût de maintenance. L'exemple est petit, mono-équipe, et l'ordre publié est reconstruit.
- **Que les tests montrés suffisent.** Plusieurs cas sont laissés de côté : les transitions bidding ↔ winning et retour (p. 148), les détails de rendu comme les bordures et l'alignement (p. 171), un test plus précis du contenu du log (p. 221). Aucune couverture n'est quantifiée.
- **Que la politique d'échec soit acceptable en production.** Le livre l'écrit lui-même : pas de reprise, pas de nouvelle tentative, pas de notification à l'utilisateur au-delà d'une ligne. La note de bas de page en doute.
- **Que `catch (Exception)` soit une bonne pratique.** C'est une décision locale liée à Smack qui avale les exceptions ; elle n'est pas transposable sans vérifier le comportement de la bibliothèque hôte.
- **Que le code final soit lisible dans ce digest.** Les listings ne sont pas reproduits ; des éléments comme l'interface `Auction` complète, l'API exacte de WindowLicker ou la structure finale de `Main` ne sont connus que par fragments. Toute reconstruction détaillée serait une invention.
- **Que l'ordre des chapitres soit l'ordre réel du travail.** « We don't write up everything that went into the development » (p. 189) ; les impasses et les essais intermédiaires sont omis.
- **Qu'un agent puisse décider seul du niveau de test pertinent.** Le livre donne des exemples de choix, pas un arbre de décision. La règle implicite — « le test le moins coûteux qui prouve le comportement » — n'est jamais formulée ni testée.
- **Que le threading soit maîtrisé.** L'invariant « listener appelé sur le thread Swing » n'est ni testé ni matérialisé par un type ; il est maintenu par convention, et le livre montre lui-même qu'un des auteurs s'y est trompé.
