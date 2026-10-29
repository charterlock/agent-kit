# Exemple fil rouge — estimation et tests d'acceptation (chapitres 19-21)

Troisième et dernier acte de l'exemple fil rouge. Le premier a produit des rôles (ch. 17), le deuxième des stories (ch. 18) ; celui-ci les chiffre, les ordonne dans un délai, puis écrit ce qui permettra de dire qu'elles sont finies. La séquence est continue et chaque étape consomme la sortie de la précédente : **27 stories → 31 cartes estimées → 15½ points planifiés sur deux itérations → 45 tests d'acceptation**.

Ce dernier chiffre est le plus intéressant du lot, et c'est aussi celui que le livre met le moins en avant : il ne commente pas son propre total. Il se contente de dérouler les tests, story par story. C'est précisément ce déroulé qui rend le chapitre 21 utile — on y voit à quoi ressemble un test d'acceptation écrit par un client, avec ses forces et ses angles morts.

Repères de pagination : pages imprimées 209-230.

---

## Où l'on en est

Lori est cliente et décisionnaire ; Rafe, Jay et Maria programment ; 27 stories sortent de l'atelier ; le patron veut un site sous trente jours ; le point de story vaut un jour idéal de programmation.

Le livre ouvre sur un constat de capacité, pas de contenu : « there is probably more work than can be completed in those thirty days » (p. 209). Toute la suite — estimation, priorisation, plan — découle de cette phrase. L'estimation n'est pas là pour être juste, elle est là pour rendre l'arbitrage possible.

---

## Chapitre 19 — Estimer les stories

### Le point de départ : 27 stories, un délai

L'atelier a laissé 27 stories, listées dans le tableau 19.1 (p. 209-210). Leur niveau est volontairement hétérogène : certaines tiennent en une phrase et se testeront en une heure (« A user can remove books from her cart before completing an order »), d'autres mélangent plusieurs fonctionnalités (« A user can rate and review books »), d'autres enfin sont des contraintes déguisées en stories (« The system must support peak usage of up to 50 concurrent users »).

Deux détails annoncent la suite. D'abord, une story garde un point d'interrogation non résolu : « The site always tells a shopper what the last 3 (?) items she viewed are » (p. 210). Le « (?) » est dans la carte, personne ne le lève, et la story est estimée telle quelle à un point. Une carte n'a pas besoin d'être complète pour être estimable ; elle a besoin d'être comprise par ceux qui l'estiment. Ensuite, trois stories sont écrites comme des critères de qualité du système et non comme des actions d'utilisateur : le délai de 90 secondes, la base de commandes commune avec le téléphone, la charge de 50 utilisateurs. Le livre les traitera à part.

### La première story : une question, deux cartes

L'équipe ne commence pas par la story la plus simple mais par la première de la liste — la recherche par auteur, titre ou ISBN. Ce choix est explicitement contingent : « It isn't necessary to start with the first story in this list » (p. 210). Il n'y a donc pas d'ordre canonique d'estimation.

La question posée à Lori est concrète : cherche-t-on dans les trois champs à la fois, ou un champ à la fois ? La réponse a un impact direct sur le chiffre, donc elle est posée avant de voter. Lori répond « les deux » : un mode simple où la valeur saisie cherche dans auteur et titre, et un écran avancé où les champs se combinent.

L'équipe en conclut que la story n'est pas grosse pour autant, mais que la coupure est si nette qu'elle vaut la peine. La story d'origine est détruite et remplacée par deux cartes (p. 211) :

- **Story Card 19.1** — recherche simple, un mot ou une phrase, dans auteur et titre.
- **Story Card 19.2** — recherche par toute combinaison d'auteur, titre et ISBN.

Le motif de découpe n'est ici ni la taille ni le risque : c'est la **séparabilité**. Deux comportements que le client peut vouloir dans un ordre ou dans l'autre deviennent deux cartes qu'il peut ordonner. C'est la même logique que « slice the cake », appliquée au moment de l'estimation et non de la rédaction.

### La séance d'estimation : qui parle, qui vote

La mécanique (p. 211) explique la qualité des chiffres. Trois programmateurs s'isolent avec Lori, les cartes et « a few dozen blank cards ». Ils discutent la carte, posent des questions à Lori, puis chacun écrit son estimation sur une fiche. Toutes les fiches sont retournées **en même temps**. Premier tour sur la recherche simple : Rafe 1, Jay ½, Maria 2.

Puis la discussion. Maria justifie son 2 : il faudra choisir un moteur de recherche, l'intégrer, et seulement ensuite écrire les écrans. Jay répond qu'il connaît déjà les options et la direction à prendre, d'où son ½. Nouveau tour : 1, 1, 1. Jay est monté, Maria est descendue ; personne n'a été moyenné.

Le livre tire de la scène deux règles sur la place du client, plus dures que le reste du chapitre.

1. **Lori ne vote pas.** « Since Lori isn't a programmer on the project, she isn't allowed to estimate » (p. 212). Sa présence sert à répondre, pas à coter.
2. **Lori ne réagit pas.** « She's not allowed to gasp or otherwise express shock at an estimate » (p. 212). Une réaction écrase l'estimation suivante.

Une exception est prévue, et elle est instructive : si un chiffre révèle un malentendu — trop haut ou trop bas — Lori peut recadrer. L'exemple donné est un désaccord sur le **quoi**, pas sur le **combien** : « I can see how that might be ten story points as you're describing it but I think I'm asking for something much, much simpler. All I really want is … » (p. 212). Le client conteste la compréhension, jamais la compétence.

### Recherche avancée : l'indépendance n'est pas gratuite

Sur la Story Card 19.2, premier tour : Rafe 2, Jay 1, Maria 2. Rafe trouve la recherche avancée plus longue parce qu'il y a plus de champs à couvrir. Jay objecte que si la recherche simple est déjà codée, l'ajout sera marginal. Maria soulève alors le point qui compte : **les stories sont indépendantes et l'ordre n'est pas connu** (p. 212). On ne peut donc pas compter sur un travail déjà fait dans une autre story.

Lori tranche à sa manière : elle penche pour faire la recherche simple d'abord, mais ne le décidera qu'une fois les deux coûts connus. C'est exactement la raison d'être de la découpe précédente — la carte n'existe que pour être ordonnée.

Après un ou deux tours supplémentaires, tout le monde tombe d'accord sur **1 point** pour la recherche avancée, en reconnaissant qu'elle demande un peu plus de travail que la simple. Le chiffre ne mesure donc pas une quantité de travail mais un ordre de grandeur partagé. Deux cartes de travail inégal valent 1 point chacune ; c'est assumé.

### Noter et commenter : un découpage pour raison de risque

Les stories suivantes s'estiment sans difficulté et sans découpe : consultation du détail d'un livre (1), panier et achat (1), retrait d'un livre du panier (½), saisie des adresses et de la carte (2). Le tableau 19.3 (p. 213) enregistre la montée en charge de la liste.

Puis arrive « A user can rate and review books », et le régime change. Avant de voter, les programmateurs discutent : la notation ne semble pas difficile, l'avis l'est davantage. Il faut un écran de saisie, peut-être un aperçu, et surtout des questions sans réponse — texte brut ou HTML ? peut-on noter un livre qu'on n'a pas acheté ?

Le livre ne dit pas que ces questions sont tranchées sur-le-champ. Il dit que la story est **coupée** parce que l'avis est bien plus lourd que la note. Deux cartes (p. 213) :

- **Story Card 19.3** — noter un livre de 1 à 5, sans obligation de l'avoir acheté. **2 points.**
- **Story Card 19.4** — écrire un avis, avec aperçu avant envoi, sans obligation d'achat. **4 points.**

Les deux questions ouvertes sont refermées au passage, non par une décision d'architecture mais par une décision produit inscrite dans la carte : pas besoin d'avoir acheté le livre, et l'aperçu est inclus. C'est le mouvement typique du chapitre : **la conversation ferme les trous, la carte enregistre la fermeture, le chiffre suit**.

Dans la foulée, l'équipe pense à la story d'administration des avis. Elle hésite entre deux implémentations — un simple accepter/rejeter, ou un rejet motivé avec notification de l'auteur — et parie que Lori ne voudra rien de compliqué. **2 points** (p. 214), sans que Lori soit citée comme ayant tranché. C'est le seul endroit du chapitre où une estimation repose sur une supposition quant à l'intention du client plutôt que sur sa réponse.

### Comptes : découper pour prioriser plus finement

La création de compte est estimée à **2 points** sans discussion notable (p. 214).

L'édition du compte, elle, est découpée — et le motif énoncé n'est pas technique. « Splitting a story like this one is frequently a good idea because it allows more flexibility during release planning and it allows the customer to prioritize work at a much finer level » (p. 214). L'exemple est donné juste après : Lori jugera peut-être critique de changer sa carte bancaire mais acceptable d'attendre quelques itérations pour changer ses adresses.

D'où (p. 214) :

- **Story Card 19.5** — éditer la carte bancaire enregistrée. **½ point.**
- **Story Card 19.6** — éditer les adresses de livraison et de facturation. **1 point.**

C'est la troisième justification de découpe rencontrée en trois pages, et chacune est différente : séparabilité (recherche), taille et risque (avis), **granularité de priorisation** (compte). Le livre ne les nomme pas comme un catalogue ; elles se lisent dans les exemples.

### Les dernières cartes : reformuler, découper, coter zéro

Trois cas particuliers closent le chapitre (p. 215).

**La story vague est reformulée, pas découpée.** « A user, especially a Non-Sailing Gift Buyer, can easily find the wish lists of other users » ne dit pas comment on cherche. Interrogée, Lori précise assez pour qu'on réécrive la carte : recherche d'une liste de souhaits **par nom du propriétaire et par État** (Story Card 19.7, 1 point). Le flou n'était pas dans le besoin, dans la formulation.

**La story double est découpée en deux.** « A user can check the status of her recent orders. If an order hasn't shipped, she can add or remove books, change the shipping method, the delivery address and the credit card » contient deux choses : consulter, et modifier. D'où la consultation (Story Card 19.8, ½ point) et la modification d'une commande non expédiée (Story Card 19.9, 1 point).

**Les contraintes sont cotées zéro.** « As constraints they influence other stories but do not require any specific coding themselves » (p. 216). Les trois concernées — 90 secondes, base de commandes commune, 50 utilisateurs — reçoivent **0 point**. Le livre ne discute pas cette convention plus avant. Elle aura une conséquence visible au chapitre 21, sur laquelle je reviens plus bas.

### Ce que produit le chapitre 19

À la sortie, 31 cartes, pour un total de **42 points** (tableau 19.4, p. 216-217). Le passage de 27 à 31 vient de quatre découpes : recherche (+1), notation/avis (+1), édition du compte (+1), suivi/modification de commande (+1). Une story a été reformulée sans être découpée.

La distribution des chiffres est très inégale, et c'est un résultat en soi :

| Estimation | Nombre de cartes | Exemples |
|---|---|---|
| ½ point | 8 | retrait du panier, édition de la carte, suppression d'un livre |
| 1 point | 11 | recherche simple, détail d'un livre, historique des commandes |
| 2 points | 6 | achat, création de compte, notation, modération des avis |
| 4 points | 2 | rédaction d'un avis, recommandations |
| 8 points | 1 | rapports de ventes |
| 0 point | 3 | les trois contraintes |

Trois choses que l'étape produit, au-delà des chiffres :

1. **Un vocabulaire partagé.** Le point vaut un jour idéal, mais l'équipe sait déjà qu'un jour idéal coûte deux à trois jours réels (constaté au chapitre 20). Le chiffre est donc une unité de comparaison, pas une durée.
2. **Des cartes ordonnables.** Chaque découpe a produit des cartes que Lori peut classer indépendamment les unes des autres.
3. **Un total opposable.** 42 points contre une capacité estimée à 16 : la discussion de priorisation peut commencer, et elle sera une discussion de sacrifice, pas de bonne volonté.

Le livre ne dit nulle part que ces 42 points sont justes. Il dit qu'ils sont l'entrée du plan.

---

## Chapitre 20 — Le plan de release

### Les quatre étapes

Le chapitre tient en une page de méthode et deux pages d'application. Quatre étapes (p. 219) : choisir une longueur d'itération ; estimer la vélocité ; prioriser les stories ; les répartir sur une ou plusieurs itérations. Rien de plus — le plan de release n'est pas un diagramme de Gantt, c'est une répartition d'un sous-ensemble de cartes sur deux colonnes.

### La vélocité : un pari raisonné

Deux semaines par itération, parce que le site doit être livré en quatre semaines, ce qui laisse exactement deux itérations (p. 219). Noter au passage que le chapitre 19 parlait de trente jours et celui-ci de quatre semaines ; le livre ne relève pas l'écart, et je n'ai pas de quoi le trancher.

Le calcul de vélocité est le passage le plus fragile et le plus honnête du chapitre. Le projet ne ressemble à aucun site précédent : impossible de repartir d'une vélocité historique. Un point valait un jour idéal ; l'équipe constate qu'un jour idéal coûte **deux à trois jours réels**. Dix jours par itération, deux programmeurs, soit vingt jours-programmeur : d'où une fourchette de **7 à 10 points** par itération, et **8** retenus pour la première, par prudence (p. 219).

Le calcul est cohérent : vingt jours réels divisés par deux et demi donnent huit. Mais l'équipe ne dispose d'aucune mesure — elle transforme une intuition en fourchette, puis une fourchette en chiffre unique. Le livre l'assume : « they'll need to take an educated guess » (p. 219).

Un détail que le chapitre laisse passer : Jay a participé à l'estimation mais ne développera pas le site (p. 219). Les chiffres viennent donc en partie de quelqu'un qui ne fera pas le travail. Le livre ne commente pas cet effet, alors qu'il vient d'insister sur le fait que seuls les programmeurs estiment.

### Prioriser : quatre piles

Lori classe les cartes en quatre piles — Must Have, Should Have, Could Have, Won't Have (p. 220). Le critère principal est la valeur métier ; le coût entre en jeu comme correcteur : « Occasionally, highly desired stories become less desirable when their cost (the estimates) are considered » (p. 220).

Les must-have retenus (tableau 20.1, p. 220) totalisent **9 points**. Ils dessinent un site minimal mais cohérent : chercher, mettre au panier, retirer, acheter, créer un compte, partager la base de commandes du téléphone, administrer le catalogue (ajout, suppression, édition), tenir 50 utilisateurs.

Les should-have ajoutés (tableau 20.2, p. 221) totalisent **6½ points** : recherche avancée (1), édition de la carte (½), édition des adresses (1), recommandations (4). Total 15½, « close enough » aux 16 points de capacité sur deux itérations (p. 221).

Ce qui n'entre pas mérite d'être listé, parce que c'est la moitié du travail de priorisation : notation et avis, listes de souhaits, historique de commandes, réachat, articles récemment vus, emballage cadeau, carte cadeau, rapports de ventes et authentification des rapports, contrainte des 90 secondes. Soit 26½ points laissés de côté. Le site livré ne permettra ni de noter un livre, ni de le mettre en liste de souhaits.

### Le plan final

Le tableau 20.3 (p. 221-222) répartit les cartes sur deux colonnes. L'extraction du PDF a aplati les colonnes et les appariements ligne à ligne ne sont pas fiables ; en revanche les totaux se reconstituent sans ambiguïté à partir des estimations du tableau 19.4 :

| Itération | Contenu | Points |
|---|---|---|
| 1 | recherche simple, panier, retrait, achat, base commune, compte, suppression d'un livre, 50 utilisateurs | **7** |
| 2 | édition d'un livre, recherche avancée, édition carte, édition adresses, recommandations, ajout d'un livre | **8½** |

La première itération est volontairement sous la vélocité estimée (7 contre 8), ce qui laisse de la marge pour absorber l'erreur de calibrage. La seconde passe à 8½, soit au-dessus. Le livre ne commente ni l'un ni l'autre.

Le régime d'exécution est précisé en une phrase qui compte plus que le tableau : « Maria and Rafe will do their best to complete the work planned for the first iteration. If they do well, they'll work with Lori to move a new story or two up into the first iteration. If they get behind, they'll work with Lori to move a story or two from the first iteration to the second » (p. 221).

Autrement dit : **le plan est un pronostic, pas un engagement**, et tout ajustement repasse par le client. Le plan est publié tel quel dans l'organisation (« communicated to the rest of the organization that way », p. 221) — l'organisation sait donc qu'elle lit une prévision.

---

## Chapitre 21 — Les tests d'acceptation

C'est le chapitre le plus concret du livre, et le seul où l'on voie des tests d'acceptation réels, écrits par un client, sur un projet daté.

### Qui écrit les tests

Trois phrases ouvrent le chapitre et posent tout le cadre (p. 223) :

> « The acceptance tests for a story are used to determine whether the story is completed to the point where the customer can accept that part of the software as complete. This means that the customer is responsible for specifying the tests. »

Puis deux nuances qui, dans la pratique, décident de tout. Le client est souvent aidé par un testeur affecté au projet ; ici, pas de testeur attitré, « Lori enlists the help of Maria and Rafe » (p. 223) — les tests sont écrits à trois. Et le bénéfice n'est pas seulement la liste : « beyond generating a list of acceptance tests, it leads to further conversations between Lori and the programmers » (p. 223). La séance est un dispositif de conversation, pas une étape de documentation.

Sur la forme matérielle, le livre reste fidèle à la fiche : Lori écrit les tests **au dos de la carte de story**. Le geste est visible une fois, sur la contrainte de charge (p. 229).

### Le périmètre : les tests suivent le plan, pas le backlog

Un point de structure qui n'est jamais énoncé mais qui saute aux yeux quand on compare les deux chapitres : le chapitre 21 ne teste **que** les cartes du plan de release. Les 31 cartes estimées ne sont pas couvertes ; les 14 cartes planifiées le sont toutes, sans exception, y compris les deux contraintes à zéro point.

Conséquence directe : pas de tests pour la notation, l'avis, la liste de souhaits, l'historique des commandes, le réachat, l'emballage cadeau, les rapports de ventes. Ces stories existent, sont chiffrées, et n'ont aucun test. Ce n'est pas un oubli : elles ne sont pas dans la release.

Autre conséquence, plus subtile : la contrainte des 90 secondes est à 0 point, n'est ni must ni should, et **n'a donc aucun test**. Les deux autres contraintes à 0 point, elles, sont dans la release et reçoivent chacune un test. Le zéro en estimation ne dispense pas du test ; c'est la priorisation qui décide.

La numérotation des cartes porte la trace d'un incident : on passe de la Story Card 21.4 à la 21.5 sans 21.4-bis. La 21.4 a été déchirée en séance (voir plus bas).

### Les tests de recherche (21.1, 21.2)

**Story Card 21.1** — recherche simple, un mot ou une phrase dans auteur et titre. Trois tests (p. 223) :

- chercher un mot qui est sûrement dans un titre et probablement pas un nom d'auteur — exemple : « navigation » ;
- chercher un mot qui est sûrement un nom d'auteur et probablement pas un titre — exemple : « John » ;
- chercher un mot improbable dans les deux — exemple : « wookie ».

C'est le niveau de détail exact du livre : trois phrases, des exemples de données réelles, aucune formulation conditionnelle. Le principe est clair — **on teste le texte libre contre deux champs indexés, donc on prend un cas par camp et un cas vide**. Les trous sont tout aussi visibles : aucun des trois énoncés ne dit ce qu'on attend en retour. Ni le nombre de résultats, ni l'ordre, ni le message en cas d'absence. Le test dit quoi faire, pas quoi vérifier.

**Story Card 21.2** — recherche avancée, toute combinaison d'auteur, titre et ISBN. Trois tests (p. 224) :

- des valeurs d'auteur et de titre qui correspondent à au moins un livre ;
- des valeurs qui ne correspondent à aucun livre ;
- une recherche par ISBN.

Même économie. Le troisième test est le seul qui couvre le champ ISBN, et il est écrit en six mots — sans préciser si l'ISBN est saisi avec ou sans tirets, ni s'il doit être exact. Un agent qui voudrait en faire un scénario exécutable doit inventer ces précisions ; le livre ne les fournit pas.

### Les tests de panier (21.3, 21.4 → 21.5)

C'est ici que la séance produit autre chose que des tests : une **simplification du produit**.

En discutant les cartes 21.3 (mettre au panier) et 21.4 (retirer du panier), l'équipe bute sur deux questions ouvertes : peut-on mettre au panier un livre épuisé ? un livre pas encore paru ? Aucune story ne le dit. La conversation les traite et les réponses deviennent des tests.

Deuxième constat : la carte 21.4 couvre la quantité ramenée à zéro, mais **aucune story ne permet d'augmenter la quantité**. Plutôt que d'écrire une story supplémentaire, l'équipe déchire la 21.4 et la remplace par la 21.5, qui absorbe les deux cas (p. 224-225).

Le résultat est commenté en une phrase qui vaut comme criteria de découpe : « By deciding they do not need a separate story deleting an item from a shopping cart the team has both improved the usabilility of the system and avoided potential future work » (p. 225). Une suppression par quantité zéro est plus simple à utiliser qu'un bouton « supprimer », et supprime une story.

**Story Card 21.3** — quatre tests (p. 225) :

- mettre au panier un livre épuisé ; vérifier que l'utilisateur est prévenu qu'il sera expédié dès disponibilité ;
- mettre au panier un livre pas encore paru ; vérifier le même message ;
- mettre au panier un livre en stock ;
- mettre un deuxième exemplaire du même livre ; vérifier que le compteur augmente.

**Story Card 21.5** — trois tests (p. 225) :

- passer la quantité d'un livre de 1 à 10 ;
- la passer de 10 à 1 ;
- retirer un livre en passant la quantité à 0.

Ici les tests sont plus solides : deux des quatre tests de 21.3 portent une attente explicite (« verify that the user is told… »), et les trois tests de 21.5 sont des transitions d'état, donc directement vérifiables. Le contraste avec les tests de recherche est net et le livre ne l'explique pas — il tient probablement à ce que la conversation avait déjà tranché le comportement attendu.

### Les tests d'achat (21.6)

Douze tests, le plus gros bloc du chapitre, pour une story estimée 2 points (p. 225-226). La conversation préalable a fixé deux règles produit : les adresses de livraison et de facturation peuvent être saisies séparément ou déclarées identiques ; le site n'accepte que **Visa et MasterCard**.

Les tests, dans l'ordre du livre :

1. saisir une adresse de facturation et indiquer que la livraison est à la même adresse ;
2. saisir deux adresses distinctes ;
3. saisir un État et un code postal d'un autre État, vérifier que l'incohérence est détectée ;
4. vérifier que l'adresse d'expédition est bien l'adresse de livraison, pas celle de facturation ;
5. carte Visa valide ;
6. carte MasterCard valide ;
7. carte American Express valide — doit échouer ;
8. Visa expirée ;
9. MasterCard au-delà de son plafond ;
10. Visa à laquelle il manque des chiffres ;
11. Visa avec des chiffres transposés ;
12. Visa avec un numéro totalement invalide.

Ce bloc est le plus instructif du chapitre, pour trois raisons.

**La couverture est en éventail, pas en chemin.** Il n'y a pas de scénario nominal suivi de variantes ; il y a une liste de cas indépendants qu'on peut exécuter dans n'importe quel ordre. Un cas d'erreur n'est pas une branche d'un parcours, c'est une ligne.

**Les tests 3 et 4 encodent des règles métier que personne n'avait écrites.** La cohérence État/code postal et le fait que l'expédition suive l'adresse de livraison sont des décisions prises en séance, pas des exigences initiales. Elles existent désormais sous forme de tests, et seulement sous cette forme.

**Le test 7 est ambigu.** « Test with a valid American Express card (fail) » (p. 226). Le « (fail) » signifie vraisemblablement que le paiement doit être refusé, mais la notation est si compacte qu'on pourrait aussi lire que le test est attendu en échec. C'est le seul endroit du chapitre où le format d'une ligne laisse une réelle incertitude sur l'oracle.

Ce que les douze tests ne couvrent pas : le refus d'autorisation pour raison réseau, le timeout, la double soumission, les taxes, les frais de port, l'arrondi. Le livre ne prétend pas être exhaustif ; il montre un niveau de granularité.

### Les tests de compte (21.7, 21.8, 21.9)

**Story Card 21.7** — création de compte. Deux tests seulement (p. 226) :

- on peut commander sans créer de compte ;
- créer un compte, le rappeler, vérifier que les informations ont été enregistrées.

Le premier test est une **règle de non-régression produit** déguisée en test : il interdit de transformer la création de compte en passage obligé. Il ne teste pas une fonctionnalité, il protège une liberté de l'utilisateur. C'est le test le plus court du chapitre et l'un des plus utiles.

**Story Card 21.8** — édition de la carte bancaire. Quatre tests (p. 227) :

- remplacer le numéro par un numéro invalide ; vérifier que l'utilisateur est averti ;
- mettre une date d'expiration passée ; vérifier que la modification n'est pas enregistrée ;
- passer à un nouveau numéro valide ; vérifier que c'est enregistré ;
- mettre une date d'expiration future ; vérifier que c'est enregistré.

La structure est régulière : **un cas invalide / un cas valide, pour chacun des deux champs**. Les attentes sont explicites et différenciées — avertir n'est pas la même chose que refuser d'enregistrer, et le test distingue les deux.

**Story Card 21.9** — édition des adresses. Deux tests (p. 227) : modifier divers éléments de l'adresse de livraison, vérifier l'enregistrement ; idem pour l'adresse de facturation. C'est le bloc le plus faible du chapitre, et le livre ne s'en cache pas : « various parts » n'est pas un jeu de données.

### Les tests d'administration (21.10, 21.11, 21.12)

Trois cartes, trois structures presque identiques, et une différence significative à la troisième.

**Story Card 21.10** — ajouter un livre. Trois tests (p. 227) : un administrateur peut ajouter un livre ; un non-administrateur ne peut pas ; un livre ne peut être ajouté que si les données obligatoires sont présentes.

**Story Card 21.11** — supprimer un livre. Trois tests (p. 228) : un administrateur peut supprimer ; un non-administrateur ne peut pas ; **supprimer un livre puis vérifier que les commandes en cours portant sur ce livre seront quand même expédiées**.

**Story Card 21.12** — modifier un livre. Deux tests (p. 228) : les champs (nom, auteur, nombre de pages…) sont modifiables ; le prix est modifiable **mais un changement de prix n'affecte pas les commandes déjà passées, non facturées et non expédiées**.

Le motif des deux premiers blocs est un triptyque qui revient deux fois à l'identique : **capacité nominale, refus d'autorisation, validation des données**. C'est probablement le patron le plus réutilisable de tout le chapitre — et il vient d'une contrainte de sécurité, pas d'une story.

Les troisièmes tests des cartes 21.11 et 21.12 sont d'une autre nature : ils ne testent pas l'administration, ils testent la **conservation de l'historique** face à une opération destructrice ou modificatrice. Supprimer un livre ne doit pas annuler les commandes ; changer un prix ne doit pas réécrire le passé. Ces deux règles n'apparaissent nulle part dans les chapitres 17 à 20 : elles naissent en séance, au moment où quelqu'un demande « et que se passe-t-il pour les commandes en cours ? ».

C'est l'argument le plus fort du livre en faveur de l'écriture des tests par le client, et il n'est jamais formulé comme tel.

### Les tests des contraintes (21.13, 21.14)

**Story Card 21.13** — base de commandes commune avec le téléphone. Un seul test, remarquablement direct (p. 229) : passer une commande sur le site, ouvrir la base de saisie téléphonique, vérifier que la commande y est. Le test traverse délibérément la frontière du système : il ne vérifie pas que le site a envoyé quelque chose, mais que l'autre système, celui qu'on ne modifie pas, contient la commande. C'est la seule façon de tester une contrainte d'intégration, et le livre l'énonce en une ligne.

**Story Card 21.14** — 50 utilisateurs simultanés. Lori retourne la carte et écrit elle-même (p. 229) :

> « Test with fifty simulated users doing a variety of searches and placing orders. Ensure that no screen takes more than four seconds to display and that no orders are lost. »

Trois choses à noter. **Un seuil apparaît pour la première fois** : ni la story, ni l'estimation, ni le plan ne mentionnaient quatre secondes — le chiffre est produit au moment d'écrire le test, par la cliente. **Deux oracles, pas un** : la latence perçue et l'intégrité (aucune commande perdue), la seconde étant la plus difficile à vérifier. Et **« variety of searches and placing orders » n'est pas un profil de charge** : le test est inexécutable en l'état sans inventer une répartition, une durée et un outil. C'est le cas le plus net où le test tient le rôle d'un **objectif chiffré**, pas d'une procédure.

### Le dernier story (21.15)

« A user can see what books we recommend on a variety of topics », 4 points. La conversation conclut qu'il s'agit d'une **page statique** listant des recommandations par thème, ce qui explique l'écart entre le coût estimé et la simplicité de la solution retenue. Deux tests (p. 230) :

- choisir un thème (navigation, croisière) et regarder les recommandations ; vérifier qu'elles ont du sens ;
- cliquer sur un élément de la liste et vérifier que le navigateur va sur la page d'information du livre.

Le premier test contient un oracle non mécanisable — « make sure they make sense » — et c'est assumé. Un test d'acceptation peut se terminer par un jugement humain, à condition que ce soit le client qui le porte.

### À quoi ressemble un test d'acceptation, ici

En agrégeant les 45 tests du chapitre, on obtient un portrait assez précis du genre :

| Trait | Constat dans le chapitre |
|---|---|
| Longueur | une ligne, rarement deux ; 3 à 12 tests par carte |
| Forme | impératif : « Search for… », « Verify that… », « Test with… » |
| Structure | liste à plat, sans précondition ni étape numérotée |
| Données | concrètes quand c'est possible : « navigation », « John », « wookie », Visa expirée, 1 → 10 |
| Oracle | absent, implicite ou explicite selon les cas — jamais systématique |
| Support | la carte de story, recto pour la story, verso pour les tests |
| Auteur | le client, aidé des programmeurs, en séance |

Ce qui **n'y est pas** est aussi parlant : pas de Given/When/Then, pas de vocabulaire BDD, pas de table de décision, pas de scénario nominatif à variantes, pas d'identifiant de test, pas de critère de sortie agrégé. Le livre est de 2004 et il ne faut pas lui demander la grammaire qui s'imposera plus tard.

Sur les 45 tests, une minorité énonce une attente explicite. Les autres décrivent une action. La différence n'est pas distribuée au hasard : les tests qui portent un « verify that » sont ceux dont la conversation venait de fixer le comportement attendu (message de rupture de stock, cohérence d'adresse, non-enregistrement d'une date passée, expédition des commandes en cours). Là où la conversation n'avait rien tranché, le test reste une action — et l'oracle est laissé au jugement de celui qui exécute.

C'est le principal enseignement pratique du chapitre : **le test hérite du degré de précision de la conversation qui l'a précédé**. Écrire le test ne produit pas la précision ; il la révèle.

### Ce que la séance change au produit

Quatre effets, tous visibles dans le texte et aucun dans un tableau de suivi. **Une story supprimée** : le retrait d'un livre se fait par quantité zéro, la story « remove » disparaît au profit de « adjust quantity » (p. 224-225). **Une règle de paiement resserrée** : Visa et MasterCard seulement, l'American Express étant explicitement testée en échec (p. 225-226). **Deux règles de conservation découvertes** : les commandes en cours survivent à la suppression d'un livre, un changement de prix ne réécrit pas les commandes non facturées (p. 228). **Un seuil de performance créé** : quatre secondes par écran, décidées par la cliente sur le verso de la carte (p. 229).

Aucun de ces quatre points n'était dans l'estimation. Trois ne changeront pas le chiffre ; le quatrième (quatre secondes) pourrait changer l'architecture, et personne ne le chiffre.

---

## Ce que le livre affirme sans le prouver

1. **Que l'estimation par cartes simultanées converge vers un chiffre juste.** Trois tours suffisent sur la recherche simple ; le livre ne dit pas ce qui se passe quand deux estimations restent à un facteur trois. Aucune donnée, aucun cas d'échec.
2. **Que le client ne doit ni voter ni réagir.** C'est posé comme une règle (p. 212) avec un argument plausible — la réaction contamine le chiffre — mais aucun élément ne montre ce qui se passe quand la règle est enfreinte.
3. **Que la vélocité peut être devinée.** « Educated guess », assumé, mais présenté comme suffisant pour publier un plan dans l'organisation. Aucune fourchette d'erreur, aucun mécanisme de correction prévu avant la fin de la première itération.
4. **Que le total de 42 points est une base saine.** Aucun retour d'expérience sur cet exemple : on ne sait pas ce que le projet a réellement coûté, ni si les 15½ points ont tenu.
5. **Que les tests écrits ainsi suffisent à accepter une story.** Le livre affirme que le client est responsable de la spécification (p. 223) et montre 45 lignes ; il ne montre ni l'exécution, ni un désaccord sur un résultat, ni un test qui a dû être réécrit après coup.
6. **Que la conversation précède utilement le test.** L'affirmation la plus solide du chapitre, appuyée sur des cas (stock, prix, adresses), mais toujours sans mesure : combien de tests ont changé le produit, combien ont été jetés.
7. **Que les contraintes à zéro point ne coûtent rien.** « Do not require any specific coding themselves » (p. 216). Le test de 21.14 — 50 utilisateurs simulés, aucun écran au-delà de quatre secondes — n'est manifestement pas gratuit à exécuter, ni peut-être à satisfaire.
8. **La cohérence du calendrier.** Trente jours au chapitre 19, quatre semaines au chapitre 20, sans commentaire.

---

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

**Ce qu'un agent peut reprendre tel quel :**

- **Estimer après avoir découpé, jamais avant.** Les quatre découpes de l'exemple (recherche, avis, compte, suivi de commande) se font au moment de l'estimation, parce que c'est là que le besoin d'ordonner apparaît. Un agent qui prépare une US doit chercher la découpe quand une carte mélange deux choses que le client voudrait pouvoir ordonner séparément.
- **Le client répond, l'équipe chiffre.** Une question au client porte sur le comportement attendu ; elle ne porte jamais sur le coût.
- **Un test d'acceptation tient en une ligne actionnable, avec des données concrètes.** « Chercher "wookie" et vérifier qu'aucun livre ne remonte » est un meilleur test que « vérifier la recherche ». Le livre montre le niveau, pas la grammaire.
- **Le triptyque administration** — capacité nominale, refus d'autorisation, validation des données — se transpose à toute fonctionnalité à privilèges.
- **Chercher les règles de conservation.** Suppression d'un livre, changement de prix : les tests les plus utiles du chapitre sont nés de la question « et les commandes en cours ? ». Un agent doit poser cette question systématiquement.
- **Le périmètre des tests suit la release, pas le backlog.** Ne pas écrire de tests pour une story non planifiée n'est pas une faute.

**Ce qu'un agent ne peut pas en conclure :**

- **Qu'il faut 45 tests pour 15½ points.** C'est le compte de cet exemple, sur un domaine connu (commerce de livres) et une équipe de trois. Aucun ratio n'est donné, et le livre ne prétend pas en fournir un.
- **Qu'un test sans oracle explicite est acceptable.** Le livre en contient beaucoup, mais il ne les défend pas ; c'est une observation sur le texte, pas une prescription. Un agent qui produit une liste d'actions sans attente vérifiable prend un risque que Cohn ne couvre pas.
- **Qu'il faut écrire les tests au dos d'une carte.** Le support est daté. Ce qui compte est que le test vive avec la story et soit écrit par le client.
- **Que quatre secondes est un seuil raisonnable.** Le chiffre est inventé en séance par Lori, et le livre ne le justifie pas. Le transposer serait une invention.
- **Qu'une contrainte à zéro point est gratuite.** L'exemple le démentit à moitié : le test de charge demande une simulation à cinquante utilisateurs.
- **Que ce processus produit des stories prêtes à coder.** À la fin du chapitre 21, on a des cartes estimées, un plan à deux itérations et des tests en liste. On n'a ni ordre d'implémentation, ni interface, ni modèle de données. Le livre s'arrête là, et c'est cohérent avec sa thèse : les détails arrivent par la conversation, pas par le document.

**Le point de bascule pour un agent.** Le chapitre 21 est utilisable comme **gabarit de niveau de détail**, pas comme gabarit de format. Ce qu'il faut imiter : une ligne par cas, des données réelles, un oracle quand la règle est connue, un test par classe d'entrée plutôt qu'un parcours complet. Ce qu'il ne faut pas imiter : l'absence d'oracle sur les cas nominaux, les « various parts » de la Story Card 21.9, et le profil de charge en une phrase de la Story Card 21.14. Un agent qui produit des scénarios exécutables doit fermer ces trois trous — en le signalant comme un ajout, pas comme une fidélité à Cohn.
