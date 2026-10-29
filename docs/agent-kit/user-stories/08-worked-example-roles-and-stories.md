# Exemple fil rouge — rôles et stories (chapitres 17-18)

La partie IV du livre est un exemple continu, annoncé p. 189 : une entreprise fictive, ses employés, un site web, et le déroulé complet d'un projet agile — identification des rôles, écriture des stories, estimation, plan de release, tests d'acceptation. Les chapitres 17 et 18 (p. 191-208) couvrent les deux premières étapes. Ce fichier suit la séquence des décisions et note ce que chaque étape produit concrètement, parce que c'est là que se voit le niveau de détail que Cohn juge suffisant — et celui qu'il juge prématuré.

Une remarque de méthode avant de commencer : dans tout l'exemple, les artefacts sont des **cartes**. Des cartes de rôle, puis des cartes de story numérotées. Rien n'est saisi dans un outil, rien n'est priorisé, rien n'est estimé dans ces deux chapitres. L'estimation arrive au chapitre 19, le plan de release au chapitre 20, les tests d'acceptation au chapitre 21.

## Le décor : un projet sous contrainte (p. 191)

South Coast Nautical Supplies vend de la fourniture de voile par catalogue papier depuis trente ans : GPS, horloges, instruments météo, matériel de navigation et de traçage de routes, radeaux de survie, gilets gonflables, cartes marines, cartes terrestres et livres. Le site existant tient sur une page qui donne un numéro vert pour demander le catalogue.

Le patron décide de vendre en ligne, mais avec deux restrictions qui structurent tout le reste :

- **On commence par les livres seulement.** Certains articles du catalogue coûtent plus de 10 000 dollars ; tant que le site n'a pas prouvé qu'il fonctionne et ne perd pas de commandes, on ne prend pas de risque sur les articles chers. L'extension au reste du catalogue est conditionnelle : « if we do a good job on the site » (p. 191).
- **Trente jours.** Le site doit être en ligne pour capter les ventes du pic estival de la voile.

Ces deux contraintes ne sont pas des stories ; elles ne seront écrites nulle part sous forme de carte dans ces chapitres. Elles orientent pourtant les choix de périmètre qui suivent, et c'est le premier enseignement de l'exemple : le cadre économique du projet précède la collecte et n'a pas besoin d'être converti en story pour agir.

## Étape 1 — Trouver un client (p. 191-192)

Le projet a besoin d'un client pour identifier et écrire les stories. Problème : les clients de ce produit sont les marins qui achètent les livres, et ils sont tous extérieurs à l'entreprise. Il faut donc un **client interne qui joue le rôle de proxy** des vrais clients.

Le patron désigne Lori, vice-présidente des ventes et du marketing. Cohn ne discute pas ce choix, ne le compare pas à d'autres candidats, et ne signale aucune objection. Le rôle de proxy du client — sa légitimité, ses limites, ce qu'on fait quand il se trompe — a été traité au chapitre 5 ; ici, il est posé comme une évidence opérationnelle.

Première réunion avec Lori. Elle demande « a typical bookstore/eCommerce site » (p. 192) et cite quatre besoins :

1. rechercher des livres de plusieurs façons ;
2. tenir des listes de livres à acheter plus tard ;
3. noter et commenter les livres achetés ;
4. consulter le statut d'une commande.

Deux détails comptent plus que la liste. D'abord, sur la recherche « we don't push for clarification at this point » (p. 192) : l'équipe ne demande pas ce que « plusieurs façons » veut dire. Ensuite, l'équipe se rassure par analogie — « We've seen plenty of sites like this » — et déclare être prête à commencer.

**Ce que l'étape produit** : un client nommé, quatre intentions vagues, et une décision explicite de ne pas préciser. Aucune story n'est encore écrite.

## Étape 2 — Jeter les rôles sur la table (p. 192)

Les développeurs et Lori se réunissent autour d'une grande table. Lori a déjà fait une étude de marché et connaît la démographie de la clientèle. Ensemble, ils écrivent des cartes de rôle et les posent sur la table.

Douze rôles sortent, dans cet ordre : Hardcore Sailor, Novice Sailor, New Sailor, Gift-Buyer, Non-Sailing Spouse, Administrator, Sales Vice President, Charter Captain, Experienced Sailor, Sailing School, Library, Instructor.

Le mélange est hétérogène, et c'est le point : des niveaux d'expertise (Hardcore, Experienced, Novice, New), des modalités d'achat (Gift-Buyer, Non-Sailing Spouse), des institutions (Sailing School, Library), un métier (Instructor, Charter Captain), et deux rôles internes qui n'achètent rien (Administrator, Sales Vice President). Personne ne filtre à ce stade.

La figure 17.1 montre la disposition des cartes sur la table ; elle est une image et n'apparaît pas dans le texte extrait. Sa géométrie exacte est `[contenu manquant]`, mais la prose décrit les recouvrements significatifs, qui suffisent à reconstituer le raisonnement.

**Ce que l'étape produit** : douze cartes, sans hiérarchie, sans définition, sans story.

## Étape 3 — Fusionner et trancher (p. 193-195)

La règle de départ est mécanique : une carte posée entièrement sur une autre signale que son auteur la croyait redondante. On commence par là, puis on discute. Cohn décrit six arbitrages, et la façon dont chacun se conclut est plus instructive que le résultat.

**New Sailor / Novice Sailor.** La carte New Sailor est posée sur Novice Sailor. Les auteurs s'expliquent : New Sailor désigne quelqu'un qui débute dans la voile — il prend des cours, il a navigué quelques fois. Novice Sailor désignait quelqu'un qui navigue depuis des années mais pas assez souvent pour progresser. Les deux sont différents, mais « not sufficiently different that it is worth having two roles » (p. 193). Fusion en Novice Sailor ; la carte New Sailor est déchirée.

**Sailing School / Instructor.** Instructor désigne les moniteurs qui achètent des livres pour leurs élèves ou constituent des listes de lecture. L'auteure de Sailing School pensait à l'administrateur de l'école, pas au moniteur. Lori tranche : même dans ce cas, l'administrateur partage l'essentiel des caractéristiques de l'Instructor, et Instructor est plus clairement une personne unique. Sailing School est déchirée.

**Hardcore Sailor / Charter Captain / Experienced Sailor.** Hardcore Sailor chevauche partiellement trois cartes. Sa définition : le marin qui sait exactement quel livre il veut — il connaît le nom du meilleur ouvrage de navigation. Ses recherches seront donc très différentes de celles d'un marin moins informé, fût-il expérimenté. Experienced Sailor, lui, connaît bien les produits mais ne se souvient pas forcément des titres. Charter Captain s'avère identique à Hardcore Sailor et disparaît.

Après ces arbitrages, quatre rôles sont retenus : Novice Sailor, Instructor, Hardcore Sailor, Experienced Sailor.

**Gift-Buyer / Non-Sailing Spouse.** Les deux cartes décrivent la même chose : un non-marin qui achète un cadeau à un marin. Les deux sont déchirées et remplacées par une carte consolidée, Non-Sailing Gift Buyer.

**Administrator.** Premier rôle qui n'achète rien : une ou plusieurs personnes chargent les données et maintiennent le système. Le rôle est jugé important, et Lori annonce qu'elle aura des stories sur la maintenance et l'ajout d'articles à l'inventaire. Le rôle est conservé.

**Sales Vice President.** Autre rôle non acheteur. Le PDG a exigé un suivi rapproché de l'effet du site sur les ventes. L'équipe envisage de l'abandonner, faute de stories spécifiques probables, puis le garde en le renommant **Report Viewer** — plus générique, donc plus susceptible de couvrir quiconque consulte les rapports.

**Library.** Un instant comparée à Sailing School ou à Non-Sailing Spouse, l'idée est rejetée. Le rôle est conservé, mais la carte est déchirée et remplacée par **Librarian**, pour respecter la consigne de rôles représentant des utilisateurs discrets — une personne, pas une institution.

Huit rôles restent (figure 17.2, p. 195) : Administrator, Novice Sailor, Report Viewer, Non-Sailing Gift Buyer, Instructor, Hardcore Sailor, Experienced Sailor, Librarian.

Deux mouvements méritent d'être isolés, parce qu'ils reviennent dans tout le livre :

- **Le critère de fusion n'est pas la vérité du modèle, c'est le coût.** New Sailor et Novice Sailor sont réellement distincts ; ils ne sont pas assez distincts pour justifier deux rôles. La différence est reconnue puis abandonnée.
- **Un rôle peut être conservé sans stories.** Sales Vice President est gardé alors que l'équipe pense qu'il produira peu de cartes. Le rôle est un axe de recherche, pas une promesse de contenu.

**Ce que l'étape produit** : huit cartes, dont deux renommées pour être plus génériques ou plus personnelles, et six cartes détruites.

## Étape 4 — Donner corps aux rôles (p. 195-197)

Vient ensuite la modélisation proprement dite. Cohn donne cinq axes généraux, présentés comme valables quel que soit le domaine :

- la fréquence d'usage du logiciel ;
- le niveau d'expertise dans le domaine métier ;
- l'aisance générale avec l'informatique ;
- la maîtrise du logiciel en cours de construction ;
- le but général de l'utilisateur — confort, ou expérience riche, par exemple.

L'équipe discute chaque carte et les enrichit. Ce qui est écrit sur les cartes est très concret, et souvent peu flatteur pour l'utilisateur :

- **Novice Sailor** : habituée de l'achat en ligne, six achats prévus dans les trois premiers mois ; demande parfois un titre précis, parfois de l'aide pour choisir ; attend plus d'aide qu'en librairie physique.
- **Instructor** : usage hebdomadaire, commandes répétitives du type vingt exemplaires du même livre, à l'aise sur le web mais un peu nerveux avec l'informatique, attentif au prix, indifférent aux options annexes.
- **Hardcore Sailor** : peu à l'aise avec l'ordinateur, gros acheteur de matériel mais pas de livres, sait exactement ce qu'il cherche, et surtout « Doesn't want to feel stupid while trying to use the site » (p. 196).
- **Experienced Sailor** : à l'aise, une à deux commandes par trimestre, connaît bien la voile mais seulement sa région, très intéressé par l'avis d'autres marins.
- **Non-Sailing Gift Buyer** : à l'aise, non-marin, familiarité de passage avec le vocabulaire, cherche un livre précis ou un livre sur un thème.
- **Librarian** : à l'aise, sait exactement ce qu'elle veut, commande par ISBN plutôt que par auteur ou titre, indifférente aux options, peu de commandes mais volumineuses.
- **Administrator** : très à l'aise, familiarité de passage avec la voile, accède au back-office quotidiennement, veut apprendre vite puis des raccourcis avancés.
- **Report Viewer** : aisance moyenne, surtout bureautique, veut des données très détaillées sur le trafic et les ventes, prête à échanger de la vitesse contre de la profondeur.

Deux choses se lisent dans ces descriptions. D'abord, elles contiennent des **chiffres** (six achats, une à deux commandes par trimestre, vingt exemplaires) : ce ne sont pas des mesures, ce sont des ordres de grandeur destinés à orienter la conception. Ensuite, plusieurs contiennent des **contraintes négatives** — ce que l'utilisateur ne supporte pas, ce qu'il ne veut pas voir. « Doesn't want to feel stupid » est une exigence de conception au même titre qu'une fonctionnalité, mais elle n'a pas vocation à devenir une story.

**Ce que l'étape produit** : huit cartes enrichies de cinq à six lignes chacune, toujours sans story.

## Étape 5 — Deux personas, et un avertissement (p. 197-198)

L'équipe demande à Lori quels rôles doivent absolument être satisfaits pour que le site réussisse. Réponse en trois temps :

- Hardcore Sailors comptent par leur fidélité, mais achètent peu de livres ;
- les Experienced Sailors sont nombreux et achètent beaucoup ;
- le rôle le plus important est **Instructor** : un moniteur peut être à l'origine de centaines de ventes dans l'année, et Lori veut étudier des incitations financières pour les moniteurs qui orientent leurs élèves vers le site.

Deux personas sont alors écrites.

**Teresa** navigue depuis quatre ans. Elle dirige une société de biotechnologie cotée, achète en ligne sans difficulté, navigue surtout l'été et n'utilisera donc le site qu'au printemps et en été, en préparation d'une croisière. Très occupée, elle veut gagner du temps et découvrir des livres qu'elle ne connaît pas. Elle est mariée à Tom, qui ne navigue pas mais l'a accompagnée sur deux croisières en Méditerranée.

**Captain Ron** navigue depuis quarante ans et dirige une école de voile à San Diego. Ancien professeur de lycée à la retraite depuis cinq ans, client du catalogue depuis dix ans, il est encore un peu intimidé par l'ordinateur de son bureau, mais assez intrigué pour essayer.

Puis Cohn se rétracte à moitié, dans un encadré qui est la partie la plus utile du passage : « It's debatable whether it is worth adding personas to this system » (p. 198). La règle qu'il pose est étroite — ajouter une persona seulement si elle aide l'équipe à raisonner sur les stories d'un utilisateur critique à satisfaire — et son verdict pour ce projet est négatif : « it's probably not worth the extra effort ». Teresa et Captain Ron figurent dans le livre pour la complétude de l'exemple, pas comme recommandation.

**Ce que l'étape produit** : deux personas explicitement présentées comme un supplément discutable, et une information de priorisation — Instructor d'abord — qui n'est pas encore convertie en ordre de traitement.

## Étape 6 — L'atelier d'écriture (p. 199)

Pour produire la liste initiale, l'équipe tient un atelier d'écriture d'une à deux heures, consacré à écrire autant de stories que possible. Cohn présente deux ordres de passage possibles :

- écrire dans n'importe quel ordre, sans se soucier du rôle ou de la persona concernée ;
- prendre un rôle ou une persona et épuiser les stories le concernant avant de passer au suivant.

« The results should be the same with either approach » (p. 199). L'équipe choisit la seconde, et commence par Teresa, parce que Lori a dit qu'il était critique de la satisfaire.

Ce choix de commencer par une persona ne signifie pas que Teresa est le personnage principal du site. C'est un point d'entrée pour écrire, pas une priorisation de livraison.

**Ce que l'étape produit** : une méthode d'atelier et un premier rôle de travail.

## Étape 7 — Les stories de Teresa (p. 199-202)

Douze cartes sortent de ce premier passage. La séquence n'est pas un plan fonctionnel ; c'est une conversation qui avance par associations.

1. **Recherche** — « A user can search for books by author, title or ISBN number » (carte 18.1, p. 199). Les développeurs demandent aussitôt si l'on peut croiser les trois critères ou s'il faut n'en utiliser qu'un à la fois. Ils laissent la question en suspens et continuent d'écrire.
2. **Fiche livre** — voir le détail d'un livre, avec des exemples : nombre de pages, date de publication, brève description (18.2, p. 200). Cohn note qu'il y aura probablement d'autres champs, et que les développeurs demanderont plus tard, « when they're ready to code this story ».
3. **Panier** — mettre des livres dans un panier et les acheter (18.3), retirer des livres du panier avant de finaliser (18.4), saisir adresses de facturation et de livraison plus les informations de carte bancaire (18.5).
4. **Avis** — noter et commenter les livres (18.6, p. 201), justifié par le fait que Teresa, quatre ans de voile, ne sait pas toujours quel livre elle veut.
5. **Compte** — créer un compte qui mémorise les informations de livraison et de facturation (18.7), modifier ces informations (18.8). La justification est double et vient de deux autres rôles : le Non-Sailing Gift Buyer achète rarement et ne voudra peut-être pas d'un compte réutilisable ; les étapes supplémentaires à la première commande risquent de décourager Captain Ron. D'où la décision explicite que l'achat doit être possible avec ou sans compte.
6. **Liste d'envies** — une liste visible par les autres visiteurs (18.9), et la possibilité de mettre dans son panier un article d'une liste d'envies, « even someone else's » (18.10). Cohn précise qu'une note est ajoutée sur la carte, entre parenthèses, pour que le développeur sache qu'il s'agit de sa propre liste ou de celle d'autrui.
7. **Performance** — contrainte : un client récurrent doit trouver un livre et finaliser une commande en moins de quatre-vingt-dix secondes (18.11, p. 202).

La carte 18.11 est la plus commentée du chapitre, et son commentaire est un argument de méthode. Cohn explique que Lori a choisi de mesurer le parcours complet plutôt qu'une opération technique, parce que « Blazing fast database queries and middleware don't count for much if the user interface is so confusing to navigate that it takes a user three minutes to get to the search screen » (p. 202). Il ajoute que cette formulation vaut mieux qu'une contrainte du type « Searches must complete in two seconds », et qu'il suffit en général de retenir quelques contraintes larges de ce genre.

**Ce que l'étape produit** : onze stories et une contrainte, écrites du point de vue de l'utilisateur, avec les questions ouvertes laissées ouvertes.

## Étape 8 — Captain Ron (p. 202-203)

« It becomes clear that the team is running out of stories for Teresa ». Changement de persona. Captain Ron sait exactement ce qu'il cherche :

- consulter l'historique de toutes ses commandes passées (18.12) ;
- racheter facilement un article depuis cet historique (18.13) ;
- revoir les trois derniers articles consultés, avec des liens pour y retourner, « even between sessions » (18.14).

La carte 18.14 porte un point d'interrogation dans le texte même : « the last 3 (?) items ». C'est un détail minuscule et c'est peut-être le plus parlant du chapitre : une story peut être écrite avec un chiffre dont l'auteur n'est pas sûr, tant que ce chiffre sera tranché avant le développement.

**Ce que l'étape produit** : trois stories supplémentaires, et la démonstration qu'un changement de persona relance la production.

## Étape 9 — Novice Sailor (p. 203)

« The needs of a Novice Sailor largely overlap those of Teresa and Captain Ron. » Un seul ajout : voir les recommandations de l'entreprise par thème (18.15). L'atelier ne cherche pas à produire des stories originales par rôle ; il note le manque, pas la différence.

## Étape 10 — Non-Sailing Gift Buyer (p. 204)

L'équipe discute de la difficulté, pour un acheteur de cadeau, à trouver la liste d'envies d'une autre personne. La discussion dérive vers des solutions de conception et vers les champs à utiliser pour la recherche — jusqu'au rappel que « design discussions should be saved for later » (p. 204). La conception est abandonnée, la story est écrite : trouver facilement les listes d'envies des autres utilisateurs (18.16).

Suivent l'emballage cadeau (18.17) et le mot personnalisé sur une carte cadeau (18.18).

**Ce que l'étape produit** : trois stories, et un exemple net de dérive arrêtée en cours de route. Le déclencheur de l'arrêt n'est pas un principe abstrait, c'est le souvenir d'une règle déjà posée.

## Étape 11 — Report Viewer (p. 204-205)

Lori veut des rapports sur les achats et le trafic. Elle n'a pas encore réfléchi à leur contenu. L'équipe écrit donc une **story de remplacement** (placeholding), destinée seulement à ne pas oublier qu'il y a des rapports à développer : voir des rapports sur les achats quotidiens par catégorie, le trafic, les meilleures et les pires ventes (18.19). Le contenu sera décidé plus tard.

Le texte attribue cette carte aux développeurs, puis, deux phrases plus loin, à Lori — « For now she writes Story Card 18.19 ». C'est une incohérence de rédaction, pas une information sur le rôle de chacun ; à noter comme telle.

Puis la sécurité : les rapports sont sensibles, ils ne seront pas accessibles depuis le site grand public, et seules certaines personnes dans l'entreprise doivent y accéder. Deux lectures possibles — un accès unique à tous les rapports, ou un accès partiel selon les rapports. Les développeurs ne posent pas la question maintenant ; Lori écrit une contrainte d'authentification (18.20).

Suit une seconde contrainte, de nature différente : les commandes passées sur le site doivent atterrir dans la **même base** que les commandes téléphoniques (18.21). C'est une contrainte d'architecture, écrite sur une carte de story par le client.

**Ce que l'étape produit** : une story volontairement vide, une contrainte de sécurité ambiguë et une contrainte d'intégration.

## Étape 12 — Administrator (p. 205-206)

Le rôle administration produit cinq cartes : ajouter un livre (18.22), approuver ou rejeter les avis avant publication (18.23), supprimer un livre (18.24), modifier les informations d'un livre existant (18.25).

La séquence est mécanique et Cohn le dit : c'est la story d'ajout qui rappelle la suppression et la modification — parce qu'une information erronée a pu être saisie à l'ajout. Aucune de ces cartes n'est déduite d'un modèle de données ; elles viennent d'une association d'idées contrôlée par le client.

## Étape 13 — Boucler la liste (p. 206-207)

« By now Lori is starting to run out of stories. » Le rythme change : les premières cartes venaient instantanément, il faut maintenant chercher. Cohn en tire l'argument central du passage :

- le projet étant incrémental et itératif, « it's not important that she think of every story right up front » ;
- mais Lori veut une estimation préliminaire de la durée totale, donc l'équipe veut aller aussi loin que possible sans y passer un temps déraisonnable ;
- une story découverte plus tard pourra entrer dans la release si l'on en sort approximativement la même quantité de travail.

Les développeurs demandent explicitement à Lori si des stories ont été oubliées. Il en sort une, plus grosse que les autres : consulter le statut de ses commandes récentes et, si la commande n'est pas expédiée, ajouter ou retirer des livres, changer le mode de livraison, l'adresse de livraison et la carte bancaire (18.26). C'est la story qui répond au quatrième besoin exprimé par Lori à la première réunion, et elle n'arrive qu'à la fin.

Dernière contrainte : le système doit supporter jusqu'à cinquante utilisateurs simultanés en pic (18.27), avec la précision que les besoins de montée en charge ne sont pas énormes.

**Ce que l'étape produit** : vingt-sept cartes numérotées, dont trois contraintes (18.11, 18.21, 18.27) et une story de remplacement (18.19).

## Ce que l'exemple montre sur la taille des stories

Chaque carte tient en une ou deux phrases. Aucune ne dépasse trois lignes dans la mise en page du livre. Les plus grosses — le panier, la commande, le compte, la modification d'une commande non expédiée — restent à un seul verbe principal et un seul objet.

Cette taille n'est pas un hasard de rédaction, elle découle de la contrainte de calendrier : trente jours, un périmètre limité aux livres, une estimation à produire. Mais Cohn ne présente nulle part ces cartes comme devant être découpées davantage, et il ne les mesure pas non plus. Le chapitre 19 s'en charge.

Deux cartes sont visiblement plus grosses que les autres et ne sont pas découpées dans ce chapitre : 18.5 (adresses et carte bancaire, avec tout ce que cela implique de validation) et 18.26 (consulter, puis modifier une commande non expédiée, sur quatre attributs différents). L'exemple les laisse entières. Rien dans le texte ne justifie ce choix — sinon que la découpe n'est pas le sujet du chapitre.

## Ce que l'exemple montre sur le niveau de détail

Ce qui figure sur une carte, à ce stade :

- un acteur, souvent générique (« a user », « an administrator ») ;
- une action à la voix active ;
- parfois un exemple de donnée (nombre de pages, date de publication) ;
- parfois une justification en une proposition ;
- une note entre parenthèses quand un détail risque d'être mal lu par le développeur ;
- un numéro.

Ce qui ne figure pas :

- aucun critère d'acceptation — ils arrivent au chapitre 21 ;
- aucune estimation — chapitre 19 ;
- aucune priorité, aucun ordre de livraison ;
- aucun écran, aucun champ de formulaire, aucun modèle de données ;
- aucune définition de « prêt » ;
- aucun format normalisé : les cartes commencent par « A user can… », « An administrator can… », « The system must… », « Orders made on the website have to… ». Cohn n'impose pas ici la formule « As a… I want… so that… ».

Les questions ouvertes sont conservées comme questions ouvertes, et c'est explicite à trois endroits : la recherche multi-critères (p. 199), les champs de la fiche livre (p. 200), le périmètre des droits sur les rapports (p. 205). Dans chaque cas, la décision est reportée au moment où elle sera nécessaire — au codage pour la fiche livre, jamais pour les deux autres.

## La séquence, en une page

1. Cadrer le projet : trente jours, livres seulement (p. 191).
2. Nommer un client proxy interne, Lori (p. 191-192).
3. Écouter les intentions sans les préciser (p. 192).
4. Produire douze cartes de rôle sans filtrer (p. 192).
5. Fusionner par coût, pas par vérité du modèle ; renommer pour élargir ou personnaliser (p. 193-195).
6. Enrichir les huit rôles restants sur cinq axes (p. 195-197).
7. Ajouter des personas avec réticence, et seulement pour un rôle critique (p. 197-198).
8. Tenir un atelier d'une à deux heures, rôle par rôle (p. 199).
9. Écrire les cartes, laisser les questions ouvertes (p. 199-206).
10. Boucler quand le client cale, en acceptant l'incomplétude (p. 206-207).

## Ce que le livre affirme sans le prouver

- **Que les deux ordres de passage en atelier donnent le même résultat.** « The results should be the same with either approach » (p. 199) est une affirmation, sans comparaison, sans observation et sans nuance sur les cas où l'ordre par rôle pourrait appauvrir la liste.
- **Que les personas ne valent pas l'effort ici.** Le jugement est posé, puis immédiatement contredit par l'inclusion des deux personas dans le livre. Cohn assume la contradiction, mais ne fournit aucun critère observable pour trancher dans un autre projet que celui-ci.
- **Que les contraintes larges suffisent.** « it is usually sufficient to pick a few broad ones like this story » (p. 202) — aucune donnée sur ce qu'on rate quand on ne mesure que le parcours complet.
- **Que l'incomplétude de la liste est sans danger.** L'argument repose sur la promesse qu'une story ajoutée plus tard chassera un travail équivalent dans la release. C'est une règle de gestion, pas un mécanisme : rien ne dit ce qui se passe quand le client ajoute sans vouloir retirer.
- **Que les chiffres des cartes de rôle sont fiables.** Six achats en trois mois, une à deux commandes par trimestre, vingt exemplaires : ils viennent de Lori, qui a « researched the market » (p. 192). Le livre ne discute ni leur source ni leur précision, alors qu'ils orientent la conception.
- **Que le choix des rôles est complet.** Huit rôles retenus sur douze, et deux d'entre eux — Hardcore Sailor et Librarian — ne produisent aucune carte dans le chapitre 18. Le livre ne commente pas cet écart et ne dit pas s'il faut s'en inquiéter.

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

**Ce qu'il peut conclure :**

1. Une liste de rôles se travaille par **soustraction** : on produit large, on déchire, on renomme. Le critère de fusion est le coût d'un rôle supplémentaire, pas la réalité de la distinction.
2. Un rôle sans story n'est pas une erreur. Il peut être conservé pour un usage ultérieur, ou pour couvrir un besoin exprimé par la direction.
3. Les rôles internes (administration, reporting) valent des cartes au même titre que les clients, et ils se découvrent en même temps.
4. Une story peut rester à une ou deux phrases à ce stade, avec un exemple, une justification courte et un numéro. Ce qui manque est reporté, pas omis.
5. Les questions ouvertes se notent et se laissent ouvertes ; la carte n'a pas à être complète pour être utile. Trois exemples explicites dans le chapitre.
6. Une story peut être un simple signet : la 18.19 existe pour ne pas oublier un sujet, pas pour décrire une fonctionnalité.
7. Une contrainte non fonctionnelle se met sur une carte de story, marquée comme contrainte, et formulée du point de vue du parcours utilisateur quand c'est possible.
8. L'atelier s'arrête quand le client cale, pas quand la liste est épuisée — à condition qu'une estimation soit demandée derrière.
9. Les personas sont optionnelles et doivent être justifiées par un rôle critique à satisfaire.
10. Les notes entre parenthèses sur une carte servent à prévenir une mauvaise lecture par le développeur, pas à spécifier.

**Ce qu'il ne peut pas conclure :**

1. **Qu'il faut écrire les stories en « A user can… ».** L'exemple utilise cette forme, mais rien dans ces deux chapitres ne l'érige en règle ; la question du format est traitée ailleurs.
2. **Qu'un rôle doit toujours être modélisé par une carte.** Cohn décrit ce qu'a fait cette équipe, pas un protocole obligatoire.
3. **Que vingt-sept stories suffisent pour un site de e-commerce.** L'exemple est délibérément petit, et le livre ne prétend pas à l'exhaustivité.
4. **Qu'un agent puisse produire seul cette liste.** Ici, les cartes sont écrites par le client, en présence des développeurs, avec un débat oral sur chaque fusion. Un agent qui n'a pas de client disponible ne peut pas simuler cette étape : il peut au mieux proposer une liste à valider.
5. **Que le niveau de détail observé soit le bon pour tous les projets.** Cohn le justifie par un calendrier de trente jours et un périmètre restreint ; il ne généralise pas.
6. **Que les cartes soient prêtes à entrer en développement.** À la fin du chapitre 18, rien n'est estimé, rien n'est priorisé, aucun test n'existe. Un agent qui prendrait ces vingt-sept cartes pour un backlog prêt à coder confondrait le milieu de l'exemple avec sa fin.
7. **Que la découpe soit réglée.** Deux stories visiblement grosses restent entières, et le chapitre ne dit pas pourquoi. La réponse est au chapitre 19 — et elle ne sera pas un catalogue de recettes.

## Note de provenance

Chapitres 17 et 18, pages imprimées 189-208 (PDF 212-231). Les figures 17.1 et 17.2 sont des images absentes de l'extraction ; leur contenu nominatif est repris dans la prose. Les cartes de story sont encadrées dans le livre et apparaissent dans le texte extrait à la suite de la prose qui les introduit, ce qui permet de les numéroter sans ambiguïté. Le filigrane d'export a été retiré des citations. La numérotation des cartes va de 18.1 à 18.27 sans interruption.
