# Planifier avec des stories — chapitres 9-11

Digest de *User Stories Applied for Agile Software Development* (Mike Cohn, 2004), chapitres 9 à 11, p. 97-129. Ces trois chapitres quittent l'écriture et la découpe pour traiter l'usage des stories dans le pilotage : planifier une release, planifier une itération, mesurer la vélocité. Ils sont périphériques pour un kit centré sur la formulation et le découpage, mais ils fournissent les conventions de comptage et de priorisation dont ce kit a besoin pour ne pas raconter n'importe quoi en aval.

Le fil directeur est une économie de la précision. Cohn veut des plans suffisamment grossiers pour être honnêtes : « not so much detail that we give the false feeling of precision and accuracy, but enough planning that we can base actions on it » (p. 109). Toute la mécanique — points, vélocité, burndown — sert à rendre explicite ce qui est su, estimé ou deviné, jamais à produire une date certaine.

## Chapitre 9 — Planning a Release (p. 97-107)

### Point de départ : roadmap et deux questions

Cohn ouvre par une prescription de rythme : « Most software projects will do best with a new release every two to six months » (p. 97). Les projets web peuvent livrer plus souvent, mais regrouper des fonctionnalités apparentées dans une release reste bénéfique. Le point de départ recommandé est une *product development roadmap* listant les grands axes des prochaines releases, ce que Kent Beck appelle des thèmes. Cohn assume que cette roadmap changera, et le souhaite : les changements sont l'effet de l'apprentissage sur le produit, le marché et la capacité de l'équipe.

Deux questions suffisent à amorcer la planification (p. 97) :

- quand veut-on la release ?
- quelle est la priorité de chaque story ?

La suite consiste à estimer la quantité de travail réalisable par itération, puis à prédire le nombre d'itérations nécessaires pour une release qui réponde aux attentes du client.

### Quand ? Une plage de dates plutôt qu'une date

Cohn préfère une plage négociée à une date unique : « We'd like to release in May, but as long as we release sometime in July, that's fine » (p. 98). La raison est structurelle : un processus itératif par stories permet facilement de fixer une date, difficilement de fixer le contenu à cette date. Une plage autorise des énoncés du type « après six ou sept itérations nous aurons le minimum fonctionnel, peut-être dix à douze pour tout ce qui figure sur la liste de souhaits 1.0 » (p. 98).

Quand la date est réellement fixe — salon professionnel, release contractuelle pour un client clé — la planification est paradoxalement plus simple, car il y a moins de variables ; mais les arbitrages sur le contenu sont plus durs.

### Quoi ? Prioriser

La priorisation est la responsabilité du client. Cohn constate que le classement en haut/moyen/bas génère des disputes fastidieuses sur ce qui distingue un « haut » d'un « moyen », et emprunte à DSDM les règles MoSCoW (p. 98) :

- **Must have** — fondamental pour le système ;
- **Should have** — important, mais contournable à court terme ; sans contrainte de temps, ces éléments seraient normalement obligatoires ;
- **Could have** — peut sortir de la release si le temps manque ;
- **Won't have this time** — désiré, reconnu comme relevant d'une release ultérieure.

Il faut noter une tension interne au chapitre. MoSCoW produit des catégories, alors que le résumé et les responsabilités exigent un ordre précis : « Stories should be prioritized into a specific order (first, second, third and so on) rather than into groups » (p. 106), et le client doit fournir « the precise order you value them », un tri en piles haut/moyen/bas étant jugé insuffisant (p. 107). Cohn présente donc un outil de catégorisation puis le récuse comme livrable final. Pour un kit, la lecture la plus cohérente est : MoSCoW comme vocabulaire de discussion, ordre strict comme artefact.

#### Les facteurs de tri

Cohn distingue deux familles de critères (p. 99). Côté technique : le risque que la story ne soit pas réalisable comme souhaité (performance exigée, algorithme nouveau), et l'impact d'un report sur d'autres stories — ne pas découvrir à la dernière itération que l'application doit être trois-tiers et multi-thread. Côté client/utilisateur : l'attrait pour une base large d'utilisateurs, l'attrait pour quelques utilisateurs importants, et la cohésion avec d'autres stories — une story « zoom out » peut être sans intérêt seule mais complémentaire d'un « zoom in » prioritaire.

Développeurs et client ont chacun une séquence préférée. En cas de désaccord sur l'ordre : « the customer wins. Every time. » (p. 99). Mais le client ne peut pas prioriser sans information : il lui faut au minimum la durée approximative de chaque story. Les stories sont donc estimées *avant* d'être priorisées, et l'estimation figure sur la carte (Story Card 9.1, « Provide links back to previously viewed items », estimée à 3 jours, p. 100).

Point méthodologique important : à ce stade le client n'additionne pas les estimations pour décider ce qui tient dans la release. Il s'en sert, avec sa propre évaluation de la valeur, pour ordonner les stories de façon à maximiser la valeur livrée (p. 99-100).

#### Le coût change la priorité

Un exemple personnel : une équipe construisait une interface Windows pour un client migrant d'un système DOS où la touche Entrée faisait avancer de champ en champ. Le client voulait la même chose sous Windows et jugeait le coût équivalent à celui de Tab. L'équipe estima le surcoût à environ une personne-semaine. « After hearing that, our customer quickly lowered her priority on that story » (p. 100). Haute priorité quand elle croyait à quelques heures ; nombre d'autres choses préférées à une semaine.

La leçon n'est pas que le client est versatile, mais que la priorité n'est pas une valeur absolue : c'est un rapport valeur/coût, et l'estimation fait partie de l'information nécessaire au jugement.

#### Priorités mixtes : découper

Si le client n'arrive pas à prioriser une story, c'est souvent qu'elle mélange des composants de valeurs différentes ; il faut la découper pour les prioriser séparément (p. 100). Story Card 9.2 : « Users can search for magazine articles by author, publication name, title, date or any combination of these. » Le client bloquait parce que la recherche par auteur et par titre était essentielle, le reste agréable mais non indispensable. Découpage en trois : recherche par auteur ou titre ; recherche par nom de publication ou date ; combinaison des critères.

C'est l'un des rares points du chapitre qui touche directement la découpe : l'incapacité à prioriser est traitée comme un symptôme de story mal formée, pas comme un défaut du client.

### Stories risquées

Cohn rappelle le débat historique entre développement piloté par le risque — Barry Boehm et le spiral model, élimination précoce du risque (1988) — et développement commençant par les « juicy bits » — Tom Gilb (1988). Les approches agiles se rangent fermement dans le second camp : elles évitent de résoudre des risques trop tôt et diffèrent la construction d'infrastructure qui pourrait ne pas servir, ce qui permet une release précoce avec la seule fonctionnalité de plus forte valeur (p. 101).

Cela ne supprime pas le risque de la priorisation. Beaucoup de développeurs veulent traiter les stories les plus risquées d'abord ; c'est parfois approprié, mais la décision reste au client, éclairé par l'équipe technique.

Cas biotech : certaines stories demandaient des extensions nouvelles d'une méthode statistique standard (expectation maximization). L'équipe ne savait ni si cela aboutirait ni combien de temps cela prendrait. Le produit restait vendable sans ces stories, donc le client les plaça vers le milieu de la pile. « However, once the customer was made aware of the extremely high risk associated with these stories, enough of them were given higher priorities » pour déterminer ce que représentait le développement de ces algorithmes (p. 101). La mécanique est donc : le client arbitre, mais l'exposition du risque est un devoir de l'équipe, et une information de risque peut légitimement modifier l'ordre.

### Besoins d'infrastructure

Les stories risquées sont souvent liées à des besoins non fonctionnels. Exemple : un site affichant des graphiques de cours boursiers, avec une story « Be able to generate 50 stock chart images per second » (Story Card 9.3, p. 102). Pour le serveur web de référence, ce débit était un défi sérieux, avec un impact profond sur les décisions d'architecture : Java suffirait-il ? fallait-il passer à C/C++ natif pour la génération d'images ? un cache pouvait-il servir le même graphique à quelques secondes d'intervalle ?

Le client avait écrit la story mais l'avait priorisée bas, parce que les premières itérations visaient des fonctionnalités démontrables aux prospects et génératrices de ventes ; il raisonnait que la scalabilité pouvait venir plus tard. Cohn nuance : parfois le refactoring vers la scalabilité est facile, parfois très difficile. Les développeurs doivent aider le client à identifier les stories reportables qui deviendront beaucoup plus coûteuses si elles arrivent tard. Mais « Developers must not, however, take this as a license to steer the customer toward early implementation of their favorite technical features » (p. 102).

Second cas : un client voulait une application trois-tiers (serveur de base de données, client, middle-tier de routage), l'avait dit en réunion et l'avait écrit dans sa documentation marketing — mais aucune story n'exigeait le middle-tier. L'équipe acceptait de commencer en deux-tiers, mais voyait le coût d'ajout croître à chaque itération, et les stories, centrées sur la fonctionnalité vue par l'utilisateur, ne fournissaient aucun point d'ancrage pour cette exigence.

La solution ne fut pas un débat d'architecture mais une story : « During installation the user can decide to install everything locally on her PC or to install the client, middle-tier and server separately » (p. 103). Le besoin d'infrastructure est ainsi redevenu un objet priorisable par le client. C'est la contribution la plus transférable du chapitre : un besoin technique sans story est un besoin que le client ne peut ni voir ni arbitrer.

### Longueur d'itération

La longueur est choisie conjointement par les développeurs et le client, typiquement de une à quatre semaines (p. 103). Les itérations courtes permettent des corrections de trajectoire plus fréquentes et plus de visibilité ; elles ont un léger surcoût. La recommandation est asymétrique : « Err on the side of iterations that seem a little too short rather than ones that seem a little too long » (p. 103).

La constance est recherchée : une longueur stable installe un rythme bénéfique. Les exceptions sont admises et illustrées : une équipe en itérations de trois semaines doit préparer une version pour un salon dans huit semaines ; elle enchaîne deux itérations normales puis une itération abrégée de deux semaines. « What you want to avoid is random changes to the iteration length » (p. 103).

### Des points de story à la durée

Une fois les cartes priorisées, l'équipe additionne les estimations : par exemple 100 story points. Il faut convertir en durée. La réponse est la vélocité, définie au chapitre 8 comme la quantité de travail accomplie dans une itération. Si le projet est estimé à 100 jours idéaux et la vélocité à 25, il faudra 100 / 25 = 4 itérations (p. 103).

### Vélocité initiale

Trois voies (p. 104) : utiliser des valeurs historiques, exécuter une itération initiale et prendre sa vélocité, ou faire une estimation à vue. L'historique est la meilleure option, mais il suppose une équipe existante sortant d'un projet similaire, sans arrivée ni départ — ce qui est rare. L'itération initiale est excellente mais pas toujours praticable : le scénario type est un patron qui apporte une idée, des stories, une étude de marché à 500 000 $ de revenus attendus, et demande un coût de développement sans accorder deux semaines d'essai.

#### Deviner la vélocité

Si l'on doit deviner, autant le faire de façon explicable — ce qui suppose d'avoir défini le story point comme approximativement un jour idéal de travail, conformément au chapitre 8 (p. 104). On estime alors combien de jours réels sont nécessaires pour accomplir une journée idéale. Les interruptions sont nombreuses : courriel, téléphone, réunions d'entreprise et de département, formation, démonstrations données ou suivies, entretiens de recrutement, maladie, vacances, et Cohn ajoute en plaisanterie « washing the boss' car » (p. 104).

De ce fait, on démarre couramment entre un tiers et la moitié du nombre de jours-développeur de l'itération. Exemple : six personnes, itérations de deux semaines (dix jours ouvrés), soit soixante jours-développeur ; vélocité initiale estimée entre 20 et 30 story points selon l'écart anticipé entre jours réels et jours idéaux (p. 104-105).

Cohn ajoute que les premières itérations corrigeront vite cette estimation et permettront de communiquer avec plus de confiance.

### Construire le plan

Avec 100 points et une vélocité de 20, on attend cinq itérations. La dernière étape alloue les stories aux itérations : client et développeurs sélectionnent ensemble vingt points des stories les plus prioritaires pour la première itération, puis vingt pour la deuxième, etc. (p. 105).

Quatre formats de communication sont cités, selon la colocalisation et le besoin de formalisme (p. 105) : cartes punaisées au mur en colonnes par itération ; tableur trié par itération avec un trait épais après la dernière story de chaque itération ; photocopies de fiches (trois ou six par page) avec page de couverture et repères d'itération ; « trivial Gantt charts » pour des parties prenantes distantes et cérémonieuses, avec une entrée « Iteration 1 » et, en dessous, les noms des stories. Le support est indifférent ; ce qui compte est que l'allocation reste lisible et révisable.

### Avertissement

« Be careful not to put too much faith in the release plan » (p. 106). Les techniques du chapitre permettent de dire « le produit sera prêt en approximativement 5 à 7 itérations », pas « nous aurons fini le 3 juin ». Le plan sert à fixer des attentes initiales, puis à être réinitialisé à mesure que l'information arrive : surveiller la vélocité de chaque itération et réestimer les stories dès qu'un élément nouveau affecte les estimations.

### Responsabilités

Développeurs (p. 106) : fournir au client l'information nécessaire à la priorisation, y compris les hypothèses sous-jacentes et les alternatives possibles ; résister à la tentation de sur-prioriser l'infrastructure ou l'architecture ; produire un plan fondé sur des estimations réalistes incluant un buffer de projet correctement dimensionné.

Client (p. 107) : ordonner précisément les stories selon la valeur ; exprimer ses échéances honnêtes — « If you need it on July 15th, don't tell the developers you need it on June 15th just to be safe » ; comprendre la différence entre temps idéal et temps calendaire ; découper les stories dont les composants appellent des priorités différentes ; comprendre pourquoi un programmeur de vélocité personnelle 0,6 ne doit pas être réprimandé pour une vélocité inférieure à 1,0.

## Chapitre 10 — Planning an Iteration (p. 109-116)

### Vue d'ensemble

La planification de release a laissé une allocation grossière des stories aux itérations. Au début de chaque itération, il faut descendre d'un cran. Toute l'équipe tient une réunion de planification d'itération : le client et tous les développeurs — programmeurs, testeurs et autres — y participent, parce que l'examen détaillé des stories suscitera des questions auxquelles seul le client peut répondre (p. 109).

Séquence en quatre temps (p. 109) : discuter une story ; la décomposer en tâches ; faire accepter à un développeur la responsabilité de chaque tâche ; une fois toutes les stories discutées et toutes les tâches acceptées, faire estimer à chaque développeur les tâches qu'il a acceptées pour vérifier qu'il n'est pas sur-engagé.

### Discuter les stories

Le client commence par sa story la plus prioritaire et la lit aux développeurs (p. 110). Ceux-ci posent des questions jusqu'à pouvoir la décomposer en tâches. Il n'est pas nécessaire de comprendre chaque détail : « diving too deeply into the details of each story can make the meeting very lengthy and inefficient », et tout le monde n'a pas besoin d'entendre le détail de toutes les stories. Les développeurs régleront les finesses avec le client après la réunion.

La réunion est aussi le bon moment pour que le client signale les changements de priorité survenus depuis la planification de release.

Encadré « Changing Priorities » (p. 110) : mieux vaut que le client résiste à l'envie de changer d'avis pendant l'itération, sous peine de faire tanguer l'équipe. Exemple : un accord sur le fonctionnement d'une recherche en base ; au cinquième jour d'une itération de dix, environ deux tiers du codage effectué, le client propose une solution entièrement différente. Dans son esprit, il compare deux conceptions non codées et préfère naturellement la sienne. L'équipe demande d'attendre la fin de l'itération. À ce moment, la comparaison porte entre une solution pleinement fonctionnelle qui fait l'essentiel et une autre, sans doute meilleure, à dix jours de développement. « Even though she (and the rest of the team) thought the new search feature would be better, it was not worth adding at that point » (p. 110) : les utilisateurs gagnaient plus à voir l'équipe travailler sur des fonctionnalités entièrement nouvelles.

### Découper en tâches

« There is really no art to disaggregating a story into tasks » (p. 111) : beaucoup de développeurs le font depuis longtemps, et les stories sont déjà petites — typiquement un à cinq jours idéaux pour le programmeur archétypal du projet.

Pourquoi découper malgré tout ? Trois raisons (p. 111) :

- la story n'est souvent pas réalisée par un seul développeur ou une seule paire, soit à cause des spécialités techniques, soit parce que le partage est le chemin le plus rapide ;
- « stories are descriptions of user- or customer-valued functionality; they are not to-do lists for developers » ; la conversion en tâches révèle des tâches oubliées, et le faire en groupe mobilise la mémoire collective — un développeur peut oublier de mettre à jour le programme d'installation, toute l'équipe beaucoup moins ;
- le découpage constitue une micro-conception juste-à-temps : « frequent short bursts of design » qui remplacent la phase de conception amont d'un waterfall.

Les tâches sont notées sur un support partagé, de préférence un tableau blanc dans la salle d'équipe. Exemple pour la story « A user can search for a hotel on various fields » (p. 111-112) : coder l'écran de recherche simple, coder l'écran de recherche avancée, coder l'écran de résultats, écrire et régler le SQL des recherches simples, écrire et régler le SQL des recherches avancées, documenter la nouvelle fonctionnalité dans l'aide et le guide utilisateur.

Cohn attire l'attention sur la dernière tâche : la story ne mentionnait pas la documentation, mais l'équipe savait par les itérations précédentes qu'il existe une aide et un guide devant rester exacts à la fin de chaque itération. En cas de doute, l'équipe aurait demandé au client.

#### Règles de découpage

Il n'y a pas de plage de taille obligatoire — pas de règle « trois à cinq heures ». Trois critères suffisent (p. 112) :

- si une tâche est particulièrement difficile à estimer — l'exemple donné est une liste de formats de données à faire approuver par un vice-président distant et lent —, la séparer du reste de la story ;
- si des tâches peuvent facilement être faites par des développeurs distincts, les séparer ; cela permet à plusieurs personnes de travailler sur la même story, ce qui est souvent nécessaire en fin d'itération ; le découpage peut aller jusqu'à séparer « concevoir la disposition de l'écran » et « coder l'écran » si l'équipe dispose d'un designer ;
- s'il y a un intérêt à savoir qu'une partie de la story est terminée, l'isoler : disposer séparément les écrans simple et avancé permet de brancher le SQL au fur et à mesure et évite qu'un retard sur l'écran avancé ne bloque la partie simple.

Le découpage en tâches n'est donc pas une formalité de suivi : c'est un outil de parallélisation et de réduction du risque de fin d'itération.

### Accepter la responsabilité

Une fois les tâches identifiées, quelqu'un se porte volontaire pour chacune ; sur tableau blanc, il inscrit son nom à côté (p. 113). Même en programmation en binôme, il vaut mieux associer un nom unique : cette personne assume la responsabilité de l'achèvement, obtient les informations du client si besoin, sollicite un binôme si elle le souhaite, mais doit faire en sorte que la tâche soit finie dans l'itération.

Cette responsabilité individuelle est immédiatement recadrée par une responsabilité collective : « The team needs a “we’re all in this together” mentality » (p. 113). Si, en fin d’itération, un développeur ne peut pas terminer tout ce qu’il a accepté, les autres prennent le relais autant que possible. Les engagements doivent rester fluides : l’équipe apprend en marchant, certaines tâches sont plus faciles, d’autres plus dures. La phrase à proscrire en fin d’itération : « I finished my work, but Tom still had a few tasks left » (p. 113).

### Estimer et confirmer

Si la vélocité est de quarante points, les étapes précédentes — discuter, décomposer, accepter — sont répétées jusqu'à couvrir les quarante points les plus prioritaires du client. Chaque développeur estime alors la charge qu'il a acceptée. « The best way to do this is still to estimate in ideal time » (p. 113).

Les tâches sont normalement assez petites pour être estimées avec une certaine fiabilité ; sinon, « take a best guess at the duration of the task and move on » (p. 113). Le tableau blanc porte alors tâche, responsable et estimation (Table 10.1, p. 114) :

| Tâche | Qui | Estimation |
| --- | --- | --- |
| Coder l'écran de recherche simple | Susan | 6 |
| Coder l'écran de recherche avancée | Susan | 8 |
| Coder l'écran de résultats | Jay | 6 |
| Écrire et régler le SQL des recherches simples | Susan | 4 |
| Écrire et régler le SQL des recherches avancées | Susan | 8 |
| Documenter dans l'aide et le guide utilisateur | Shannon | 2 |

Chaque développeur additionne ses estimations et juge réalistement si tout tiendra dans l'itération. Exemple : deux semaines, 53 heures de travail effectif sur tâches acceptées. Cohn juge douteux de pouvoir y consacrer autant de temps direct, et liste trois options (p. 114) : tout garder et espérer ; demander à un coéquipier de reprendre des tâches ; parler au client pour abandonner une story, ou la découper et en abandonner une partie.

Si personne n'a de capacité disponible, c'est au client de retirer du travail de l'itération. Chaque développeur doit être à l'aise avec l'engagement qu'il prend ; et comme l'engagement est collectif, chacun doit aussi être à l'aise avec l'engagement global de l'équipe.

### Responsabilités

Développeurs (p. 115) : participer à la réunion ; aider à décomposer *toutes* les stories, pas seulement celles que l'on pense traiter ; accepter la responsabilité de ses tâches ; prendre une charge appropriée ; surveiller en cours d'itération son travail restant et celui des coéquipiers, et reprendre du travail si l'on risque de finir avant les autres.

Client (p. 116) : prioriser les stories de l'itération ; orienter les développeurs vers la plus grande valeur métier, ce qui implique d'ajuster les priorités si des stories de plus forte valeur sont apparues depuis la planification de release ; participer à la réunion.

## Chapitre 11 — Measuring and Monitoring Velocity (p. 117-129)

### Mesurer la vélocité

Rappel : la vélocité est le nombre de story points terminés dans une itération. C'est un outil de gestion, et il faut donc regarder la vélocité en fin d'itération comme pendant les itérations (p. 117).

La plupart des stories se comptent simplement : terminées, elles valent leur estimation pleine. Le tableau 11.1 (p. 118) donne sept stories de 4, 3, 5, 3, 2, 4 et 2 points, soit une vélocité de 23. Si le plan de release supposait une vélocité très différente, il peut falloir reconsidérer le plan — mais avec prudence : une vélocité initiale est sujette à erreur et très volatile dans les premières itérations. Cohn conseille d'attendre deux ou trois itérations pour une vue de plus long terme.

### Les stories partielles ne comptent pas

« No, you should not include partially completed stories when calculating velocity » (p. 118). Cinq raisons : il est difficile de déterminer le pourcentage d'achèvement d'une story ; on ne veut pas suggérer une fausse précision par des valeurs fractionnaires comme 43,8 ; une story incomplète ne représente généralement rien de valorisable pour l'utilisateur et sort souvent des builds formels ; si des stories sont assez grosses pour qu'une story partielle affecte régulièrement la vélocité, par exemple de 41 à 50, elles sont trop grosses ; et l'on veut éviter « many stories are 90% done, yet few are 100% done », car beaucoup de complexité se cache dans les 10 % restants.

Si l'on est tenté d'inclure des stories partielles, il faut examiner leur taille et viser plus petit : il est plus facile d'abandonner la moitié d'une story à un point que d'ignorer une story à douze points. Par ailleurs, des itérations qui se terminent fréquemment avec beaucoup de stories partielles — même à un demi-point — peuvent signaler un manque de travail d'équipe. Avec une approche « tous pour un », l'équipe apprend qu'il vaut mieux se réunir pour finir quelques stories en laissant les autres non commencées que de toutes les entamer partiellement (p. 118).

### La vélocité n'utilise pas les heures réelles

Les calculs se font avec les points attribués avant le début de l'itération ; une fois l'itération terminée, on ne modifie pas les points gagnés (p. 119). Une story estimée à quatre points mais qui aurait dû l'être à sept contribue pour quatre, pas pour sept. En revanche, l'information doit servir à ajuster les estimations des stories futures.

En général, on encourage à planifier la vélocité de l'itération suivante sans dépasser celle de l'itération précédente. Si l'équipe est vraiment convaincue qu'une story a été sous-estimée et qu'elle peut faire plus, elle peut planifier une vélocité légèrement supérieure.

### Vélocité planifiée et vélocité réelle

Le bon outil est un graphique des deux vélocités par itération (Figure 11.1, p. 119) : la vélocité planifiée démarre bas, augmente, puis se stabilise à la troisième itération. Dans l'exemple, la vélocité réelle dépasse la planifiée en itération 1, mais les progrès des itérations 2 et 3 sont moindres que prévu, si bien que le réel passe légèrement sous le planifié.

L'erreur à ne pas commettre : conclure après la première itération que l'on dépasse le plan et annoncer une livraison avancée. Pour juger, il faut aussi le graphique cumulé des story points (Figure 11.2, p. 120) : à la fin de l'itération 2, l'équipe a dépassé le cumul planifié, malgré une itération 2 lente ; à la fin de l'itération 3, l'avance du bon départ est érodée. Il devient probable que l'équipe ne livrera pas tout le prévu ; si le client ne le voit pas au quotidien, il faut le lui dire clairement.

### Burndown par itération (à l'échelle de la release)

Cohn appelle *iteration burndown chart* un graphique du travail restant, en story points, à la fin de chaque itération (Figure 11.3, p. 121) — terminologie trompeuse pour un lecteur d'aujourd'hui, puisque le graphique couvre la release et non l'intérieur d'une itération. Particularité : il reflète à la fois les points terminés et les changements de périmètre. Si l'équipe termine vingt points mais que le client ajoute quinze points de travail, le gain net n'est que de cinq.

La figure 11.3 montre une progression nette négative en première itération : 115 points au départ, 120 à l'arrivée. Avertissement aux managers et clients : ne pas lire ce graphique comme une contre-performance de l'équipe. « What we can't tell from a burndown chart is how fast the team is moving » (p. 121). L'équipe a peut-être terminé 90 points et le client en a ajouté 95 ; pour connaître le débit, il faut le graphique de vélocité ou le cumul.

Le burndown reste utile parce qu'il donne une vue d'ensemble du projet, et parce que le changement de périmètre est une réalité assumée de l'agile : les stories apparaissent, disparaissent, changent de taille et d'importance.

### Le cas des quatre itérations (Table 11.2)

Le tableau 11.2 (p. 122) documente un projet où l'équipe pensait faire environ 45 points par itération, partait de 130 points et prévoyait trois itérations.

| | Itération 1 | Itération 2 | Itération 3 | Itération 4 |
| --- | --- | --- | --- | --- |
| Points au début | 130 | 113 | 78 | 31 |
| Terminés dans l'itération | 45 | 47 | 48 | 31 |
| Changement d'estimations | +10 | +4 | −3 | 0 |
| Points issus de nouvelles stories | +18 | +8 | +4 | 0 |
| Points à la fin | 113 | 78 | 31 | 0 |

Itération 1 : 45 points terminés, mais des stories restantes revues à la hausse (+10) et six nouvelles stories de trois points (+18), soit un progrès net de 17 et 113 points restants. L'équipe savait alors qu'elle ne finirait pas en trois itérations, même sans nouvelle story : il restait plus que les 90 points raisonnablement réalisables en deux itérations. Client et équipe envisagent de s'arrêter à trois itérations en laissant des fonctionnalités de côté, puis optent pour quatre.

Itération 2 : 47 terminés, +4 d'estimations, +8 de nouvelles stories, progrès net 35, 78 restants. Itération 3 : 48 terminés, −3 d'estimations, +4 de nouvelles stories, progrès net 47, 31 restants. Itération 4 : 31 terminés, aucun changement. La pente du burndown (Figure 11.4, p. 123) rendait l'échec du plan à trois itérations visible dès après la première itération.

Ce cas est le plus utile du chapitre pour un agent : il montre qu'il faut tenir trois comptes séparés — le travail terminé, la révision des estimations, l'arrivée de nouveau périmètre — et ne jamais les confondre dans un seul chiffre de « progrès ».

### Burndown quotidien

Pendant l'itération, un burndown quotidien montre le nombre d'heures restantes jour par jour (Figure 11.5, p. 124). Cohn préfère collecter l'information en faisant ajuster à chaque membre ses heures restantes sur un tableau blanc commun. À la fin de la planification d'itération, le tableau porte les stories, leurs tâches et les noms des volontaires ; environ une fois par jour, Cohn additionne les nombres et reporte sur le graphique.

La figure 11.6 (p. 124-125) montre une tâche « Create HTML page » passée de 2 à 0 — terminée — et Mary faisant passer « Create better sample data » de 2 à 4. Peu importe qu'elle n'ait pas commencé et changé d'avis, ou qu'elle ait déjà passé deux, quatre ou six heures et pense qu'il en reste quatre : « All that matters is that the estimate on the board reflects her current thinking about how much work is left » (p. 125).

Le tableau est mis à jour quand une tâche se termine ou en fin de journée, de sorte que les nombres restent à peu près courants. Les programmeurs doivent être aussi à l'aise pour augmenter une estimation que pour la diminuer.

### Heures restantes, pas heures consommées

Le burndown quotidien reflète le travail *restant*, pas le travail *dépensé* (p. 125). Cohn concède quelques bonnes raisons de suivre les heures consommées — comparer effort réel et planifié pour améliorer l'estimation, surveiller le nombre d'heures productives par semaine — mais les juge dominées par les raisons de ne pas le faire : le sentiment de micromanagement chez la plupart des développeurs, et l'effort ou l'imprécision de la mesure. « Besides, what really matters is how much effort is left, not how much effort has been applied so far » (p. 125).

De nouvelles tâches peuvent apparaître, mais uniquement lorsqu'on réalise qu'une tâche a été oubliée et qu'elle est nécessaire à l'achèvement d'une story déjà dans l'itération. Une nouveauté souhaitée par le client ne s'ajoute pas en cours d'itération : elle sera priorisée à la prochaine planification (p. 125).

### Grands graphiques visibles

Tous les graphiques du chapitre sont plus utiles grands et visibles (p. 126). Cohn suggère un traceur et un mur du couloir, ou de grands tableaux blancs : dans un site, trois tableaux de 1,2 m sur 1,8 m, avec des axes tracés au ruban noir pour ne pas s'effacer, un point ajouté chaque semaine à chacun des trois graphiques, et un effacement quand l'espace manque.

### Responsabilités

Développeurs (p. 127) : terminer une story avant de passer à la suivante autant que possible — mieux vaut peu de stories finies que davantage toutes inachevées ; comprendre l'impact de ses décisions sur la vélocité ; savoir lire et interpréter chaque graphique ; pour un manager ou le rôle Tracker d'un projet XP, savoir créer ces graphiques et quand.

Client (p. 127) : savoir lire ces graphiques ; connaître la vélocité de l'équipe ; savoir comment elle se compare à la vélocité planifiée et si une correction de plan est nécessaire ; ajouter ou retirer des stories de la release pour atteindre au mieux les objectifs compte tenu des contraintes.

## Ce que le livre affirme sans le prouver

- **Le rythme de release de deux à six mois** (p. 97) est présenté comme un optimum (« will do best ») sans donnée, sans population, sans critère de mesure. C'est une convention d'auteur, pas un résultat.
- **La supériorité des itérations courtes** (p. 103) repose sur un argument de bon sens — corrections plus fréquentes, plus de visibilité — et sur un « léger surcoût » jamais quantifié. Aucun point de bascule n'est donné.
- **La règle du tiers à la moitié des jours-développeur** (p. 104-105) est une heuristique de terrain. Cohn ne cite ni étude ni échantillon, et le ratio dépend de facteurs qu'il énumère mais ne pondère pas (réunions, support, interruptions).
- **« The customer wins. Every time. »** (p. 99) est un principe d'autorité, pas une procédure. Le livre ne traite ni le client qui se trompe, ni le désaccord durable, ni l'escalade.
- **La priorisation en ordre strict contre MoSCoW** : le chapitre recommande les deux à quelques pages d'intervalle (p. 98 vs p. 106-107) sans expliquer la coexistence. On peut lire une progression pédagogique, mais le texte ne le dit pas.
- **« There is really no art to disaggregating a story into tasks »** (p. 111) est une affirmation d'expérience. Les règles de découpage qui suivent (p. 112) montrent pourtant des arbitrages non triviaux.
- **Le lien entre stories partielles et manque de travail d'équipe** (p. 118) est une inférence de l'auteur, appuyée sur aucun cas documenté.
- **L'effet des grands graphiques visibles** (p. 126) est postulé ; le livre décrit un dispositif, pas une amélioration mesurée.
- **Les défauts par story point** apparaissent une seule fois, dans le résumé (p. 126) : « Charting and watching a team's defects per story point helps indicate if increases in velocity are coming at the expense of defects. » Aucune définition, aucun mode de calcul, aucun exemple dans le chapitre. C'est une piste, pas une méthode.
- **La vélocité personnelle de 0,6** (p. 107) est évoquée comme un fait à ne pas sanctionner, sans explication de sa construction ni de sa distribution.
- **L'ajustement du plan après deux ou trois itérations** (p. 117, 120-121) est raisonnable mais présenté sans règle de décision : le livre dit quand regarder, pas quand conclure.

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

**Ce qu'il peut faire, avec le texte :**

- Construire un plan de release en trois objets séparés : un backlog ordonné, une longueur d'itération fixe, une vélocité explicite (historique, mesurée ou devinée) — puis répartir les points par tranches de vélocité (p. 103-105).
- Refuser la fausse précision : produire « 5 à 7 itérations », jamais « fini le 3 juin » (p. 106), et distinguer jours idéaux et jours calendaires (p. 103-104, 107).
- Vérifier qu'une story est estimée avant d'être priorisée, et que la priorisation produit un ordre, pas seulement des catégories (p. 99, 106-107).
- Détecter qu'une story impossible à prioriser est probablement une story à découper (p. 100).
- Transformer un besoin d'infrastructure en story priorisable par le client plutôt qu'en argument d'architecture (p. 102-103).
- Planifier une itération en quatre temps : discussion, tâches, responsables nommés, estimation-confirmation avec renégociation possible auprès du client (p. 109-114).
- Compter la vélocité uniquement sur les stories terminées, aux points d'origine, sans révision rétroactive (p. 118-119).
- Tenir trois comptes distincts — terminé, réestimé, ajouté — et ne pas lire un burndown comme une mesure de vitesse (p. 121-123).
- Suivre les heures *restantes* et non les heures consommées (p. 125).

**Ce qu'il ne peut pas faire, même avec le texte :**

- Déduire une vélocité d'un nombre de stories ou d'une taille d'équipe sans historique ni itération de calibration ; le seul recours est une fourchette assumée (p. 104-105).
- Décider à la place du client de l'ordre de priorité. L'agent peut exposer coût, risque et alternatives ; l'arbitrage appartient au client (p. 99, 106-107).
- Savoir si un report d'infrastructure sera bon marché ou coûteux : Cohn dit explicitement que cela varie et que seul le jugement des développeurs, communiqué au client, peut éclairer ce point (p. 102).
- Prédire une date de fin, ou convertir une vélocité en engagement contractuel (p. 106).
- Diagnostiquer un problème d'équipe à partir d'un burndown ou de stories partielles : le livre propose des hypothèses, pas des tests (p. 118, 121).
- Utiliser le ratio défauts/point comme indicateur opérationnel : le chapitre ne fournit ni définition ni seuil (p. 126).
- Trancher entre MoSCoW et ordre strict autrement qu'en adoptant l'ordre strict comme artefact final, ce qui est une lecture cohérente mais non explicitée par l'auteur (p. 98, 106-107).

Pour un kit centré sur l'écriture et la découpe, la conséquence pratique est nette : ces chapitres ne disent presque rien de la *forme* d'une story, mais ils imposent une contrainte de taille et de composition. Une story doit rester estimable en jours idéaux, découpable en tâches parallélisables, et terminable dans une itération — sinon elle fausse la vélocité, le burndown et, en cascade, toutes les décisions de planification.
