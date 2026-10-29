# Rôles utilisateurs et collecte — chapitres 3-4

Ces deux chapitres traitent de ce qui précède la rédaction d'une story : **de qui parle-t-on** (ch. 3) et **comment les trouve-t-on** (ch. 4). Cohn y défend deux thèses simples. Premièrement, écrire toutes les stories du point de vue d'« un utilisateur » est une simplification qui fait perdre des stories. Deuxièmement, les exigences ne sont pas « quelque part » en attente d'être ramassées : elles se pêchent, et la qualité de la pêche dépend de la technique et de la compétence de celui qui pêche.

Le chapitre 3 est méthodique et outillé : quatre étapes, deux techniques optionnelles, un cas particulier. Le chapitre 4 est plus argumentatif : il commence par corriger le vocabulaire, puis passe en revue quatre techniques avec, pour chacune, ce qu'elle rate.

## Chapitre 3 — Modéliser les rôles, pas les personnes

### Le point de départ : la fiction de l'utilisateur unique

Cohn ouvre sur un projet fictif, **BigMoneyJobs**, site d'offres et de recherche d'emploi. La démonstration est concrète : qui est « l'utilisateur » ?

- **Ashish**, comptable en poste, jette un œil une fois par mois « just to keep his options open » (p. 32) ;
- **Laura**, jeune diplômée, cherche son premier emploi ;
- **Allan**, serveur, veut être notifié de toute offre à Maui pour aller faire du windsurf ;
- **Scott**, qui n'aime pas son travail mais a décidé qu'il était temps de changer ;
- **Kindra**, licenciée depuis six mois, prête à prendre n'importe quoi dans le nord-est ;
- côté employeurs : **Mario** (RH, publie les offres), **Delaney** (RH, lit les CV), **Savannah** (chasseuse indépendante, cherche à la fois des offres et des candidats).

La conséquence est posée sans détour : « Clearly we cannot write stories from a single perspective and have those stories reflect the experiences, backgrounds and goals of each of these users » (p. 32). Ashish consulte une fois par mois ; Kindra y passe des heures chaque jour ; Mario et Delaney, dans une grande entreprise, peuvent y rester quatre heures par jour.

Noter que l'argument n'est pas seulement démographique. Les fréquences, les objectifs et les seuils d'effort diffèrent, et ce sont précisément ces différences qui produisent des stories (le filtre de notification d'Allan, par exemple, n'existe que si on a pensé à lui).

### La définition opérationnelle

> « A user role is a collection of defining attributes that characterize a population of users and their intended interactions with the system. » (p. 32)

Trois choses à retenir de cette définition :

1. un rôle est un **agrégat** — on ne modélise pas des individus, on regroupe des populations ;
2. il est défini par des **attributs**, pas par un nom ;
3. il inclut les **interactions envisagées** avec le système, pas seulement le profil sociologique.

Le tableau 3.1 du livre (p. 32) donne une liste possible :

| Rôle | Qui |
|---|---|
| Job Seeker | Scott |
| First Timer | Laura |
| Layoff Victim | Kindra |
| Geographic Searcher | Allan |
| Monitor | Ashish |
| Job Poster | Mario, Savannah |
| Resume Reader | Delaney, Savannah |

Cohn précise immédiatement que c'est **une** liste parmi d'autres : on aurait pu retenir Part-Timer, Full-Timer, Contractor. Et que les rôles se recouvrent : les cinq rôles de chercheurs d'emploi utilisent tous la recherche, à des fréquences et selon des modalités différentes ; Job Poster et Resume Reader poursuivent le même but, trouver de bons candidats.

### Les quatre étapes

Cohn énumère (p. 33) puis détaille :

1. brainstormer un ensemble initial de rôles ;
2. organiser cet ensemble ;
3. consolider les rôles ;
4. raffiner les rôles.

#### 1. Brainstorming initial

La mécanique matérielle compte dans le résultat. Le client (*customer*) et autant de développeurs que possible se réunissent dans une salle avec une grande table ou un mur ; des piles de fiches cartonnées sont au centre. Chacun prend une pile et écrit des **noms de rôles**, puis pose ou épingle la fiche.

Trois règles de conduite :

- quand une fiche est posée, l'auteur **dit le nom du rôle et rien de plus** ;
- pas de tour de table : chacun écrit quand l'idée lui vient ;
- **aucune discussion, aucune évaluation** — c'est un brainstorming.

La session s'arrête quand le progrès stagne. Cohn ajoute : « Rarely does this need to last longer than fifteen minutes » (p. 33). Même si le stockage final est électronique, on commence sur fiches.

Deux encadrés fixent des limites de modélisation :

- **« A User Role Is One User »** (p. 34). Il faut résister à « A company can post a job opening » : une entreprise n'utilise pas le logiciel. Mieux vaut un rôle qui représente un individu.
- **« System Roles »** (p. 35). Rester autant que possible sur des rôles humains. Un rôle non humain occasionnel est toléré s'il aide à penser, mais l'objectif est de réfléchir aux utilisateurs « that we absolutely, positively must satisfy », c'est-à-dire ceux qui peuvent faire ou défaire le succès du projet. Les autres systèmes sont rarement acquéreurs, donc rarement décisifs.

#### 2. Organisation spatiale

On déplace les fiches pour que **leur position exprime la relation** : recouvrement partiel = chevauchement partiel ; recouvrement total = fiches superposées. La figure 3.1 (décrite p. 34, [contenu graphique non inclus dans le texte fourni]) montre College Grad et First Timer fortement superposés, le Monitor à peine chevauchant, et à droite Job Poster / Recruiter / Resume Reader, le Recruiter chevauchant les deux, plus un Administrator interne à BigMoneyJobs.

#### 3. Consolidation

On commence par les chevauchements totaux : les auteurs expliquent ce qu'ils voulaient dire, le groupe décide si les rôles sont équivalents, puis soit on fusionne (en reprenant parfois un des deux noms), soit on déchire une fiche.

Dans l'exemple : College Grad est déchiré au profit de First Timer, car les stories seraient vraisemblablement identiques. En revanche First Timer, Layoff Victim, Geographic Searcher et Job Seeker sont **conservés malgré un fort recouvrement**, parce que chacun représente une constituency importante avec des objectifs subtilement différents. Job Poster et Resume Reader sont fusionnés en Recruiter, puis dédoublés en **Internal Recruiter** et **External Recruiter**, versions spécialisées du rôle générique.

Point souvent oublié : on déchire aussi les rôles **non importants** pour le succès. Le Monitor, qui pourrait ne pas changer d'emploi avant trois ans, est écarté : « BigMoneyJobs can probably do quite well without paying attention to that user role » (p. 36). La modélisation des rôles est un filtre, pas un inventaire.

La figure 3.2 (p. 36) réorganise ensuite les fiches : rôle générique au-dessus, versions spécialisées en dessous — Job Seeker et Recruiter en haut, Internal/External Recruiter en bas.

#### 4. Raffinement par attributs

> « A role attribute is a fact or bit of useful information about the users who fulfill the role. » (p. 36)

Attributs standard proposés (p. 37) :

- fréquence d'utilisation du logiciel ;
- niveau d'expertise dans le domaine ;
- aisance générale avec l'informatique ;
- maîtrise du logiciel en cours de développement ;
- objectif général d'usage (commodité, expérience riche, etc.).

Cohn invite à en ajouter propres au produit : pour BigMoneyJobs, la recherche d'un temps partiel ou d'un temps plein. Les attributs s'écrivent **sur la fiche**, et les fiches finissent affichées dans un espace commun comme rappel. La figure 3.3 (p. 37) donne l'exemple d'Internal Recruiter : peu à l'aise avec l'informatique mais à l'aise avec le Web, usage peu fréquent mais intense, lit les annonces concurrentes pour rédiger les siennes, et surtout : ce qu'elle apprend doit être **facilement retrouvé des mois plus tard**.

Cet exemple est le plus utile du chapitre parce qu'il transforme un attribut en contrainte de conception vérifiable. « Peu fréquent mais intense » et « doit se rappeler dans six mois » ne sont pas des adjectifs, ce sont des exigences sur les stories à écrire.

### Deux techniques complémentaires, explicitement optionnelles

Cohn est net sur le coût : à ce stade l'équipe a passé « an hour — almost certainly no more than that » et a probablement plus réfléchi à ses utilisateurs que « 99% of all software teams » (p. 37). La recommandation par défaut est donc : **arrêtez-vous là**. Les deux techniques suivantes ne valent que si l'on anticipe un bénéfice « direct, tangible » (p. 37).

#### Personas

> « A persona is an imaginary representation of a user role. » (p. 38)

Ce n'est pas juste un prénom ajouté : la description doit être suffisante pour que « everyone on the team feels like they know the persona ». L'exemple de Mario (p. 38) occupe un paragraphe entier : employeur, ancienneté, horaires flexibles, aisance informatique, situation familiale, croissance de l'entreprise et donc recherche permanente d'ingénieurs.

Deux prérequis :

- **une photo**, parce que « nothing speaks as loudly as a picture » (p. 38) ;
- **une recherche marché/démographique suffisante** pour que les personas représentent réellement l'audience cible — mise en garde explicite (p. 38).

On n'écrit pas de persona pour chaque rôle : une ou deux, sur les rôles primaires, ceux dont la satisfaction est vitale.

L'apport est grammatical et perceptif. On passe de « A user can restrict job searches to specific geographic regions » à « A Geographic Searcher can restrict his job searches to a specific geographic region » (p. 38-39). Cohn précise la portée : écrire avec un rôle ne signifie pas que les autres rôles ne peuvent pas faire l'action ; cela signifie qu'il y a un bénéfice à penser à ce rôle pendant la discussion et le codage.

#### Extreme characters

Technique empruntée à Djajadiningrat et al. (2000), sur un exemple de PDA : au lieu de concevoir pour le consultant typique en costume qui roule en BMW, concevoir pour des personnalités exagérées — « a drug dealer, the Pope, and a twenty-year-old woman who is juggling multiple boyfriends » (p. 39).

Le raisonnement : ces cas produisent des stories qu'on aurait manquées (le dealer et la jeune femme veulent plusieurs agendas séparés, au cas où le PDA serait vu ; le Pape veut une police plus grande). Mais Cohn concède aussitôt : « it is hard to know whether those stories will be ones that should be included in the product » (p. 39). Verdict : investissement faible, expérimentation tolérée, bénéfice non démontré — « a few minutes of fun » qui peuvent donner « an insight or two ».

### Et si les utilisateurs sont dans le bâtiment ?

Réponse courte : la modélisation reste utile. Travailler avec de vrais utilisateurs améliore fortement les chances de livrer le logiciel attendu, mais **ne garantit pas** qu'on a les bons utilisateurs ni la bonne combinaison d'utilisateurs (p. 39). D'où la recommandation de faire « some simple role modeling » même avec des utilisateurs internes disponibles (p. 40).

C'est un argument important contre un raccourci fréquent : la proximité physique ne remplace pas l'explicitation des rôles, elle réduit seulement le coût d'accès à l'information.

### Responsabilités assignées

Le livre termine chaque chapitre par une répartition (p. 40-41). Pour les rôles :

- **développeurs** : participer à l'identification des rôles et personas, comprendre comment ils diffèrent, penser pendant le développement à la façon dont chaque rôle préférerait que le logiciel se comporte, et veiller à ce que l'exercice **ne dépasse pas son statut d'outil** ;
- **client** : balayer largement l'espace des utilisateurs possibles, participer, empêcher le logiciel de se concentrer indûment sur un sous-ensemble, garantir que **chaque story est associée à au moins un rôle ou persona**, et tenir la même limite d'outil.

La dernière responsabilité est la plus opérationnelle : elle fait du rôle un champ obligatoire de la story, pas un document annexe.

## Chapitre 4 — Collecter les stories

### Le vocabulaire d'abord : ni élicitation, ni capture

Le titre de section est un jeu de mots : « Elicitation and Capture Should Be Illicit » (p. 43). Cohn vise les manuels qui parlent d'*elicitation* (Kovitz 1999 ; Lauesen 2002 ; Wiegers 1999) et de *capture* (Jacobson, Booch et Rumbaugh 1999).

Le reproche est double :

- ces termes supposent que les exigences **existent déjà** quelque part et qu'il suffirait qu'on nous les explique ;
- ils supposent que les utilisateurs **connaissent déjà** toutes les exigences.

> « Requirements are not out there in the project space waiting to be captured. » (p. 43)

Cohn reprend alors le terme de **trawling** proposé par Robertson et Robertson (1999) — le chalutage. La métaphore travaille sur quatre niveaux (p. 43-44) :

1. **maillage variable** : un premier passage à gros maillage attrape les grosses exigences, puis un filet plus fin pour les moyennes, en laissant les petites pour plus tard. « Size » peut s'entendre en valeur métier, en essentialité, etc. ;
2. **maturation et mort** : une exigence, comme un poisson, grandit puis meurt. Ce qui n'importait pas aujourd'hui peut devenir critique au fil des itérations, et inversement ;
3. **prise accessoire** : on n'attrape jamais tout, et on ramène aussi le « flotsam and jetsam » qui gonfle les exigences ;
4. **compétence** : le chalutier expérimenté sait où chercher ; l'inexpérimenté perd son temps aux mauvais endroits avec de mauvaises techniques.

Le chapitre est donc explicitement un chapitre de **techniques**, pas de garanties.

### « A Little Is Enough, or Is It? »

La section (p. 44) oppose processus prescriptifs et agiles. Les premiers se caractérisent par « their heavy emphasis on getting all the requirements right and written early ». Les seconds reconnaissent qu'aucun filet n'est assez fin pour tout prendre en un passage, et qu'il existe une **dimension temporelle** : la pertinence d'une story dépend du temps écoulé et des stories déjà livrées.

Mais Cohn refuse d'en tirer un abandon de l'effort initial. Il faut écrire ce qu'on peut voir, même à haut niveau, parce que les stories supportent bien les **niveaux de détail variables**. « A user can search for jobs » peut être un simple placeholder.

La règle de portée est précise :

> « look into the future for approximately one release (perhaps three to six months) and then write user stories that decrease in detail as the time horizon increases » (p. 44)

Et l'exemple de retenue qui va avec : si le client dit vouloir « probablement des rapports dans cette release », on écrit « A user can run reports » et **on s'arrête là** — sans décider si les rapports sont configurables, en HTML, ou sauvegardables (p. 45).

Deux justifications à cet effort initial, qui ne sont pas des justifications de qualité mais de **pilotage** :

- donner une idée de la taille de l'application ;
- permettre d'estimer coût et bénéfices avant d'obtenir financement et autorisation de démarrer.

Ce n'est donc pas une recommandation de passer trois mois à écrire des stories, mais de rendre le projet finançable et orientable.

### Quatre techniques, et ce que chacune rate

Cohn pose le critère de sélection : les techniques doivent être utilisables **de façon itérative**, donc légères et peu intrusives, puisqu'elles serviront continuellement (p. 45). Il en liste quatre — entretiens, questionnaires, observation, ateliers d'écriture — et note qu'elles appartiennent à la boîte à outils de l'analyste métier traditionnel, dont un projet devrait profiter s'il en a un.

#### Entretiens utilisateurs

C'est « the default approach many teams take » (p. 45). Deux conditions de réussite :

- **bien choisir les interviewés** : de vrais utilisateurs quand c'est possible (Cohn renvoie au ch. 5 sur les proxies), et des utilisateurs couvrant **des rôles différents** ;
- **ne pas demander « So, what do you need? »**.

La raison est une limite de lucidité : « Most users are not very adept at understanding, and especially at expressing, their true needs » (p. 46). L'anecdote qui suit est la phrase la plus citée du chapitre : « You built exactly what I asked for but it's not what I want. » (p. 46)

Le cas du logiciel de sondages téléphoniques (p. 46) va plus loin : les utilisateurs arrivent avec un mini-langage textuel compliqué pour formuler les questions. Un développeur leur montre qu'on peut concevoir les sondages visuellement, par glisser-déposer d'icônes. Ils déchirent leur mini-langage. La leçon : « Just because these users had the problem does not mean they were uniquely qualified to propose its solution. » (p. 46)

C'est une correction importante à une lecture naïve de « impliquer les utilisateurs » : l'utilisateur est la source du problème et du jugement, pas nécessairement de la solution.

##### Questions ouvertes et questions sans contexte

Le cœur technique du chapitre. Cohn raconte un débat browser vs client natif, et le sondage marketing qui demanda : « Would you like our new application in a browser? » (p. 46). Il compare la question à un serveur demandant si vous voulez votre repas gratuit : la réponse est évidente et sans information.

Deux défauts :

- **fermée** — oui/non, sans place pour autre chose ;
- **non contextualisée** — elle suppose connus les compromis (performance, expérience, interactivité).

La version améliorée reste fermée : « Would you like our new application in a browser rather than as a native Windows application even if it means reduced performance, a poorer overall user experience, and less interactivity? » (p. 47). Meilleure, mais toujours binaire.

La bonne forme est ouverte : « What would you be willing to give up in order to have our next generation product run within a browser? » — la direction que prend la réponse, et celle qu'elle ne prend pas, informe davantage.

Sur le contexte, la règle est qu'une question **sans contexte** n'implique ni réponse ni préférence. Les contre-exemples donnés :

- « You wouldn't be willing to trade performance and a rich user experience just for having the software in a browser, would you? » — la réponse est dictée ;
- « How fast do searches need to be? » — présuppose qu'il existe une exigence de performance sur la recherche. Mieux : « What kind of performance is required? » ou « Is performance more important in some parts of the application? » (p. 47).

Cohn assume la séquence : on finit par poser des questions très précises, mais **commencer** par des questions sans contexte ouvre un éventail de réponses plus large et fait apparaître des stories autrement invisibles.

#### Questionnaires

Positionnement net, en deux temps.

Ce pour quoi ils marchent (p. 47) :

- recueillir de l'information **sur des stories existantes** ;
- prioriser, quand la population d'utilisateurs est grande ;
- obtenir des réponses à des questions précises auprès de nombreux utilisateurs.

Ce pour quoi ils ne marchent pas : comme technique principale de chalutage. « Questionnaires are usually inappropriate as a primary technique of trawling for new stories » (p. 47). Deux causes structurelles :

- **pas de relance** : on ne peut pas poser la question suivante ;
- **pas de bifurcation** : impossible de suivre un utilisateur sur une piste intéressante apparue en cours de route.

L'exemple du mauvais questionnaire est instructif : « What new features would you like to see? » (p. 48). Avec une liste fermée, on manque les cinq fonctionnalités critiques auxquelles personne n'a pensé ; en texte libre, on ne sait pas tabuler. Cohn ajoute la contrainte de latence : communication à sens unique et délai inhérent, donc utilisables seulement si l'on peut attendre une ou plusieurs itérations.

#### Observation

C'est la technique que Cohn valorise le plus affectivement : « Every time I have had the chance to observe someone using my software, I have left flush with ideas » (p. 48). Mais il en signale aussitôt la rareté : les occasions sont rares hors développement pour des clients internes, et trop de produits commerciaux partent du principe qu'on peut deviner ce que veulent les utilisateurs. Le lien avec les releases fréquentes est explicite : sortir tôt et souvent, c'est se donner des occasions d'observation.

Le cas des infirmières d'un centre d'appels (p. 48-49) est la meilleure démonstration du chapitre. Les infirmières réclament un grand champ texte pour documenter l'appel à la fin. Le champ est livré. Puis chaque développeur passe une journée en observation, et découvre que le champ sert à saisir des informations que le système pourrait tracer. Le vrai besoin : que le système enregistre les décisions prises au fil de l'appel. Le champ est remplacé par une fonction qui journalise recherches et recommandations sélectionnées.

> « The real need—tracking all instructions given to a caller—had been obscured by the nurses' description of the need and only came out during observation. » (p. 49)

La formulation mérite d'être retenue : ce n'est pas l'utilisateur qui ment, c'est **sa description** qui fait écran. L'observation ne remplace pas la parole, elle la corrige.

#### Ateliers d'écriture de stories

Définition (p. 49) : une réunion qui rassemble développeurs, utilisateurs, le *product customer* et toute autre partie capable de contribuer en écrivant des stories. On en écrit le plus possible, **sans priorités** — le client priorisera plus tard.

Cohn est affirmatif : « a story-writing workshop is the most effective way to quickly trawl for stories » (p. 49). Recommandation minimale : un atelier avant chaque release planifiée ; des ateliers supplémentaires en cours de route sont possibles mais généralement inutiles.

La mécanique est celle d'un **prototype basse fidélité**, sur papier, fiches ou tableau blanc, qui cartographie les interactions de haut niveau. Le prototype se construit itérativement pendant que les participants brainstorment ce qu'un utilisateur voudrait faire aux différents points du parcours.

La distinction avec le prototypage classique est explicite : « The idea is not to identify actual screens and fields, as in traditional prototyping or Joint Application Design (JAD) sessions. Rather, the conceptual workflows are identified. » (p. 49)

Concrètement (p. 49-50) :

- chaque boîte = un composant, titre souligné, courte liste de ce qu'il fait ou contient ;
- les flèches = liens entre composants ;
- pour un site web, un composant est une nouvelle page **ou** une zone de la page courante — la distinction n'a pas à être tranchée maintenant ;
- on part d'une boîte vide annoncée comme écran principal, et on demande ce que le rôle ou la persona peut faire à partir de là ;
- pour chaque action : une flèche, une nouvelle boîte, un titre, et **une story écrite**.

Les stories produites par la figure 4.1 (p. 50) sont données en exemple : poster son CV, publier des offres, consulter les CV reçus, chercher un emploi, voir les résultats correspondants, voir le détail d'une offre. Aucune n'exige de savoir comment les écrans seront dessinés.

Deux conseils de conduite :

- **parcours en profondeur d'abord** : détailler le premier composant, passer à un composant connecté, continuer, plutôt que de décrire toutes les branches du premier nœud. Le parcours en largeur « can be somewhat disorienting » (p. 51) ;
- **jeter le prototype** : encadré « Throw It Away » (p. 51). Le garder quelques jours si l'atelier semble inachevé, puis s'en débarrasser — ce n'est pas un artefact durable, et le conserver crée de la confusion.

Questions à poser en parcourant le prototype (p. 51) :

- que voudra faire l'utilisateur ensuite ?
- quelles erreurs peut-il commettre ici ?
- qu'est-ce qui pourrait le confondre à ce point ?
- de quelle information supplémentaire pourrait-il avoir besoin ?

Et l'instruction de les poser **par rôle ou persona**, parce que les réponses changent selon le rôle considéré.

Trois pratiques d'animation complètent le dispositif :

- **un parking lot** : les questions hors sujet (le système gère-t-il aussi les contractuels ?) sont notées visiblement et reprises plus tard, pas traitées sur place ;
- **quantité avant qualité** : on écrit sur fiches même si le stockage final est électronique ; une mauvaise story peut inspirer une bonne story, et une story redondante se déchire ;
- **surveiller les silencieux** : certains participants n'osent pas parler devant pairs ou supérieurs ; on leur parle à la pause, et le fait que les idées ne soient pas jugées les libère (p. 52).

La limite finale est répétée : « This is not the time to design screens or solve problems. » (p. 52)

### Synthèse du chapitre 4

Les points que Cohn retient lui-même (p. 52-53) :

- l'idée d'éliciter et de capturer est fausse, et porte deux erreurs jumelles : les utilisateurs connaîtraient déjà les exigences, et celles-ci pourraient être enfermées dans une cage sans changer ;
- le chalutage est une meilleure métaphore : tailles différentes, évolution dans le temps, compétence requise ;
- il faut regarder jusqu'à la fin de la release visée et écrire ce qu'on voit facilement ;
- quatre techniques, et un **panachage** plutôt qu'une dépendance à une seule ;
- les meilleures réponses viennent de questions ouvertes et sans contexte : « Tell me about how you'd like to search for a job » plutôt que « Will you search for a job by title? ».

### Ce que chaque technique laisse échapper

| Technique | Apporte | Rate |
|---|---|---|
| Entretien | le récit, la relance, les rôles différenciés | ce que l'utilisateur ne sait pas formuler ; ce qu'il n'a jamais pensé à dire ; sa proposition de solution peut être mauvaise |
| Questionnaire | volume, priorisation, questions fermées sur l'existant | la relance, la bifurcation, la découverte ; latence d'une ou plusieurs itérations |
| Observation | le besoin réel derrière la description ; les contournements | rare hors client interne ; ne dit pas ce qui manque au-delà de l'usage observé |
| Atelier | volume rapide, workflow complet, effet de groupe | la profondeur ; la priorisation (volontairement absente) ; les silencieux si l'animation est mauvaise |

Ce tableau n'est pas dans le livre sous cette forme : il agrège les réserves que Cohn exprime section par section.

### Responsabilités du chapitre 4

Pour les développeurs (p. 53) : comprendre et pratiquer **plusieurs** techniques, et savoir poser des questions ouvertes et sans contexte.

Pour le client (p. 53) : les mêmes deux points, plus

- écrire autant de stories que possible, le plus tôt possible ;
- connaître ses options de communication avec les utilisateurs, en tant que représentant principal ;
- organiser un ou plusieurs ateliers s'il veut de l'aide ;
- veiller à ce que **tous les rôles soient représentés** pendant le chalutage.

La boucle avec le chapitre 3 est ici refermée : les rôles identifiés deviennent le critère de complétude de la collecte.

## Ce que le livre affirme sans le prouver

- **« 99% of all software teams »** (p. 37) : chiffre rhétorique, aucune source, aucune mesure. De même « Most teams should, in fact, stop at this point » — un conseil, pas un résultat.
- **La durée du brainstorming** : « Rarely does this need to last longer than fifteen minutes » (p. 33). Cohn parle d'expérience personnelle, sans protocole ni échantillon.
- **L'efficacité supérieure de l'atelier** : « the most effective way to quickly trawl for stories » (p. 49) est une opinion d'auteur (« In my opinion »), pas une comparaison contrôlée avec les entretiens ou l'observation.
- **Le panachage des techniques** : « The best results are achieved by using a combination of methods » (p. 53) est cohérent avec le reste du livre mais n'est étayé par aucune donnée.
- **Les personas** : l'exigence d'une recherche marché suffisante est posée (p. 38), mais aucun critère de suffisance n'est donné, et aucun cas où un persona aurait changé l'issue d'un projet n'est présenté.
- **Les extreme characters** : Cohn reconnaît lui-même l'incertitude — on ne sait pas si les stories produites doivent être retenues (p. 39). La technique est proposée sans validation.
- **L'observation** : l'argument repose sur une conviction personnelle (« Every time… I have left flush with ideas ») et sur une anecdote unique, les infirmières d'un centre d'appels. Aucune mesure du gain.
- **Les questionnaires** : l'affirmation qu'ils sont « usually inappropriate » comme technique principale (p. 47) découle d'un raisonnement sur l'absence de relance, pas d'une expérimentation.
- **« A Little Is Enough »** : la question du titre n'est jamais tranchée par un critère. La réponse pratique — une release, trois à six mois, détail décroissant — est une convention de planification, pas une règle validée.
- **Les utilisateurs sur site** : l'affirmation qu'il n'y a « no guarantee » d'avoir les bons utilisateurs (p. 39) est juste logiquement, mais aucune méthode n'est proposée pour mesurer cette couverture.
- **La responsabilité du client** de garantir qu'« each story can be associated with at least one user role or persona » (p. 41) est posée comme règle ; le livre ne dit pas ce qu'on fait d'une story transverse (administrateur, batch, intégration) qui ne se rattache proprement à aucun rôle.

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

**Ce qu'il peut faire, adossé au texte :**

1. **Détecter le biais de l'utilisateur unique** dans un backlog : si toutes les stories commencent par « l'utilisateur peut… », signaler la simplification et proposer une séance de rôles (p. 31-32).
2. **Conduire les quatre étapes** : brainstorming sur fiches, organisation spatiale par recouvrement, consolidation avec suppression des rôles non décisifs, raffinement par attributs (p. 33-37). Les attributs standard sont utilisables comme grille.
3. **Appliquer la règle « un rôle = une personne »** et refuser les rôles « entreprise » ou « service » (p. 34).
4. **Formuler des questions ouvertes et sans contexte** : c'est la partie la plus directement opérationnelle, avec des critères vérifiables — pas de oui/non, pas de présupposé, place pour l'implicite (p. 46-47).
5. **Choisir une technique selon ce qu'elle rate** : questionnaire pour prioriser l'existant, entretien pour découvrir, observation pour corriger une description, atelier pour produire en volume (p. 45-52).
6. **Animer un atelier** avec prototype basse fidélité, parcours en profondeur, parking lot, quantité avant qualité, et prototype jeté (p. 49-52).
7. **Distinguer le problème de sa solution proposée** : une demande d'utilisateur n'est pas un design, et le rôle de l'équipe est de remonter au besoin (p. 46, 48-49).

**Ce qu'il ne peut pas faire, et doit dire :**

1. **Décider du bon nombre de rôles.** Le livre donne des critères de consolidation (recouvrement, importance pour le succès) mais aucun seuil. Un agent peut proposer une liste et expliciter ses fusions, pas affirmer qu'elle est complète.
2. **Garantir l'exhaustivité.** C'est la thèse même du chapitre 4 : on ne capture pas tout. Toute affirmation « backlog complet » contredit la source.
3. **Savoir si un persona est justifié.** Le critère est « un ou deux rôles primaires » et un bénéfice tangible attendu (p. 37-38) ; l'agent ne peut pas évaluer ce bénéfice à la place de l'équipe.
4. **Remplacer l'accès aux vrais utilisateurs.** Entretiens, observation et ateliers supposent des participants réels. Un agent peut préparer les questions, structurer la séance, exploiter des comptes rendus — pas simuler la source. Inventer un verbatim d'utilisateur serait exactement la faute que le livre décrit.
5. **Trancher « a little is enough ».** La profondeur « une release, trois à six mois » est une convention de planification ; l'agent peut l'appliquer comme valeur par défaut, pas la présenter comme un résultat.
6. **Valider les extreme characters.** Technique explicitement incertaine (p. 39) : utilisable comme générateur d'hypothèses à faire trancher, jamais comme source de stories retenues.
7. **Attribuer au livre une théorie des rôles UML ou des acteurs.** Le chapitre traite de rôles au sens de Constantine et Lockwood (p. 31, note 1) : agrégats d'attributs et d'interactions visées. Confondre ce « user role » avec un acteur UML ou avec un persona est une erreur de lecture — les trois notions ne sont pas équivalentes ici.
8. **Se prévaloir d'une preuve empirique.** Aucune des affirmations méthodologiques du chapitre n'est étayée par une mesure. Un agent peut les présenter comme des pratiques recommandées par un auteur de 2004, pas comme des faits établis.
