# Catalogue des smells de story — chapitres 14-16

Source : Mike Cohn, *User Stories Applied for Agile Software Development* (2004), chapitres 14 « A Catalog of Story Smells » (p. 157-163), 15 « Using Stories with Scrum » (p. 165-176), 16 « Additional Topics » (p. 177-187). Pagination imprimée.

---

## 1. Le parti pris du chapitre 14

Cohn emprunte le vocabulaire du « bad smell » à la culture du refactoring et l'applique non au code mais à **l'usage des stories dans un projet** : « indicators that something is amiss in a project's application of user stories » (p. 157). Chaque entrée du catalogue suit la même forme : un **nom**, un **symptôme** observable, une **discussion** qui explique le mécanisme, un ou plusieurs **remèdes**.

Trois précautions de lecture, tirées du texte lui-même :

1. **Un smell n'est pas une faute.** C'est un indicateur. Le même phénomène peut être sain ou malsain selon sa fréquence et son contexte — Cohn le dit explicitement pour le fractionnement des stories (p. 160-161).
2. **Le symptôme est un proxy, pas la cause.** « Customer has trouble prioritizing » ne dit rien sur la compétence du client : dans deux des trois cas décrits, la cause est dans l'écriture des stories (p. 161-162).
3. **La responsabilité est partagée.** À la fin du chapitre, les listes « Developer Responsibilities » et « Customer Responsibilities » sont symétriques : les deux côtés doivent connaître ces smells « as well as any others you may detect » et travailler à les corriger (p. 163).

Le catalogue compte **neuf entrées**. Les six premières concernent la forme et le dimensionnement des stories ; les trois dernières concernent la relation avec le client.

---

## 2. Les neuf smells

### 2.1 Stories Are Too Small — stories trop petites (p. 157)

**Symptôme.** « A frequent need to revise estimates. » Il faut régulièrement réestimer.

**Mécanisme.** Une petite story a une estimation instable parce que son coût dépend de **l'ordre d'implémentation**. Cohn donne deux stories :

- *Search results may be saved to an XML file.*
- *Search results may be saved to an HTML file.*

Le travail se recouvre largement : « Time spent on one of the stories will reduce the time spent on the other » (p. 157). Estimer chacune séparément revient à estimer deux fois le même socle commun.

**Remède.** Combiner les stories pour la planification. « When the story is slotted into an iteration the story can be split; but, until it is necessary, the stories should remain combined » (p. 157). Autrement dit : différer le fractionnement jusqu'au moment où il produit une information utile, pas avant.

**Lecture d'agent.** Le smell ne se détecte pas sur la taille de la story mais sur le **comportement du backlog** : des estimations qui bougent sans que le périmètre change. C'est un signal d'instabilité, pas de granularité.

---

### 2.2 Interdependent Stories — stories interdépendantes (p. 157-158)

**Symptôme.** « Difficulty planning iterations because of dependencies between stories. »

**Mécanisme.** Cohn décrit une chaîne : une story ne peut entrer dans l'itération que si une deuxième y entre aussi, laquelle exige une troisième, etc. Le planificateur perd la main sur la composition de l'itération ; ce ne sont plus les priorités qui décident, mais la fermeture transitive des dépendances.

**Cause.** Deux origines possibles, et le remède dépend de laquelle on observe : les stories sont **trop petites**, ou elles ont été **mal découpées**.

**Remède.**

- Si les stories sont trop petites : les combiner en une seule (p. 158).
- Si elles semblent par ailleurs correctement dimensionnées : examiner **comment** elles ont été séparées. Le chapitre 7 recommandait de découper en « full slice of cake », en incluant de la fonctionnalité de **toutes les couches** de l'application (p. 158).

Le remède au smell 2 renvoie donc au smell 1 : les deux partagent la même racine — un découpage fait sur les couches techniques plutôt que sur la valeur.

---

### 2.3 Goldplating — dorure (p. 158-159)

**Symptôme.** « Developers are adding features that were not planned for the iteration, or are interpreting stories liberally and going beyond what is necessary » (p. 158).

**Mécanisme.** Cohn identifie trois motivations, toutes humaines et aucune malveillante :

1. **Le plaisir d'impressionner.** Certains développeurs aiment « wowing » the customer ; or l'implication quotidienne du client rend la surprise difficile (p. 158).
2. **La pression de produire.** Dans les itérations courtes, il faut toujours livrer quelque chose ; le goldplating offre « a brief chance to escape this pressure » — après tout, si la fonctionnalité n'est pas finie à temps, personne ne saura qu'elle avait été commencée (p. 158).
3. **La signature personnelle.** Ajouter quelques fonctionnalités fétiches est une façon de marquer le projet (p. 158).

**Exemple.** Un écran surchargé devait être réécrit en boîte de dialogue à onglets. Le développeur livra la transformation, puis ajouta au code bas niveau la possibilité d'**arracher un onglet** et de le déplacer sur l'écran. « This was not something the customer asked for » (p. 158).

**Remèdes.** Trois mécanismes de visibilité, aucun de contrôle direct :

- **Réunions quotidiennes brèves** où chacun dit sur quoi il travaille : « the team will self-policing against gold-plating » (p. 159). Le remède est la lumière, pas la sanction.
- **Revue de fin d'itération** avec démonstration détaillée de toute la fonctionnalité nouvelle. Limite reconnue : « It will be too late to correct it during that iteration » — l'effet est rétroactif, sur les itérations suivantes (p. 159).
- **QA**, s'il existe, surtout s'il a participé aux conversations entre développeur et client (p. 159).

**Règle de conduite.** Si un développeur a une bonne idée, « she should suggest it to the customer for possible inclusion in the next iteration » (p. 158). L'idée n'est pas interdite ; elle change de canal.

---

### 2.4 Too Many Details — trop de détails (p. 159)

**Symptôme.** « Too much time is being spent gathering details well in advance of a story being implemented. Or, more time is spent writing about stories than talking about them » (p. 159).

**Mécanisme.** Le support est ici un instrument de mesure. La notecard impose une limite physique : « It is hard to cram lots of detail onto a small card » (p. 159). Ajouter du détail au-delà de ce que la carte permet est le signe qu'on valorise la documentation au détriment de la conversation.

**Remède.** Cohn cite Tom Poppendieck : « If you run out of room, use a smaller card » (p. 159). L'astuce n'est pas une boutade : elle **force** l'auteur à choisir consciemment ce qu'il garde. Le remède est un changement de support, pas un effort de discipline.

**Lecture d'agent.** Le smell se mesure au **ratio écrit/parlé**, pas au nombre de mots par story. Une story courte mal comprise n'est pas un progrès ; c'est un smell 2 ou 8 qui s'annonce.

---

### 2.5 Including User Interface Detail Too Soon — détail d'interface trop tôt (p. 159-160)

**Symptôme.** Des stories écrites tôt dans le projet — « especially a project to develop a new product » — qui contiennent du détail sur l'interface utilisateur.

**Mécanisme.** Une story qui nomme un écran fige une décision de conception avant que le problème soit compris. L'exemple donné : *A Job Seeker can view information about the hiring company from the Job Description page.* La story suppose l'existence d'une « Job Description page ».

**Remède.** Reformuler sans présupposer l'écran : *When viewing details about a job, a Job Seeker may view information about the hiring company* (p. 160). Cohn précise la nuance : à un moment du projet, l'équipe écrira forcément des stories avec des hypothèses d'interface, « However, for as long as possible you should avoid writing stories with this level of detail » (p. 159). Le smell n'est donc pas la mention de l'interface en soi, mais sa **précocité**.

**Lien avec le chapitre 16.** C'est exactement l'argument développé plus loin sur l'interface : l'itération est acceptable sous l'interface, coûteuse au-dessus (p. 181-182).

---

### 2.6 Thinking Too Far Ahead — penser trop loin (p. 160)

**Symptôme.** Cohn en donne une liste d'indicateurs, ce qui rend ce smell particulièrement opérationnel :

- les stories tiennent difficilement sur des notecards ;
- on veut un logiciel au lieu des cartes, sans que la taille de l'équipe ou la dispersion géographique le justifie ;
- quelqu'un propose un **template de story** censé capturer tous les détails nécessaires ;
- on suggère des estimations plus fines, par exemple en heures plutôt qu'en jours (p. 160).

**Mécanisme.** Ce smell est « particularly common among teams accustomed to large upfront requirements engineering efforts » (p. 160). Le réflexe hérité est de tout spécifier avant de commencer.

**Remède.** Cohn ne propose pas une technique mais une **reprise de fondement** : un « refresher course on the strengths of stories ». Le principe à réintégrer est que « for most problems it is impossible to identify all requirements in advance », et que le bon logiciel émerge « through repeated iterations in which increasing amounts of detail are added » (p. 160). L'équipe doit se rappeler ce qui, dans son processus antérieur, l'avait conduit à adopter les stories.

**Lecture d'agent.** C'est le smell le plus méta du catalogue : il ne porte pas sur une story mais sur la **pente du processus**. Les quatre indicateurs sont des signaux d'outillage et de format, pas de contenu.

---

### 2.7 Splitting Too Many Stories — trop de fractionnements (p. 160-161)

**Symptôme.** « Frequently splitting stories during iteration planning so that the right amount of work fits in the iteration. »

**Distinction essentielle.** Cohn prend soin de blanchir le fractionnement lui-même. Deux raisons légitimes de découper une story en planification :

1. elle est trop grosse pour tenir dans l'itération ;
2. elle contient à la fois des sous-stories de haute et de basse priorité, et le client ne veut que les hautes pour l'itération à venir (p. 160).

« Neither of these cases is representative of a problem » (p. 160). Découper pour respecter la durée du sprint et la vélocité observée est normal.

**Où est le smell.** Dans la **fréquence** : « the situation begins to smell when the team finds itself splitting stories frequently » (p. 161). Le repère est subjectif — « more often than feels reasonable ».

**Remède.** Passer en revue les stories restantes et **repérer à l'avance** celles qui devraient être découpées (p. 161). Le remède déplace le travail du moment de la planification vers l'entretien du backlog.

**Lecture d'agent.** C'est le seul smell du catalogue dont le seuil est explicitement ressenti et non mesuré. Un agent ne peut donc pas l'automatiser ; il peut seulement signaler la répétition.

---

### 2.8 Customer Has Trouble Prioritizing — le client priorise mal (p. 161-162)

**Symptôme.** Choisir et ordonner les stories est souvent difficile ; parfois « so difficult that it can be considered a smell » (p. 161).

**Cause 1 — stories trop grosses.** Exemple extrême, le site BigMoneyJobs réduit à trois stories :

- *A Job Seeker can search for jobs.*
- *A Company can post a job opening.*
- *A Recruiter can search for candidates.*

« Pity the poor customer who has to prioritize only among these stories! » (p. 161). La réaction attendue du client est « But can't I have a little of this and some of that? » — c'est-à-dire une demande de découpage. **Remède.** Remplacer ces stories par des plus petites, pour que le client puisse choisir des **morceaux** de chacune (p. 161).

**Cause 2 — absence de valeur métier.** Deux contre-exemples :

- *A user connects to the database via a connection pool.*
- *A user can view detailed error information in a log file.*

Ces stories sont impriorisables « because the business value of each is not clear » (p. 161). **Remède.** Les réécrire pour rendre la valeur visible :

- *A user can start the application without a noticeable lag while connecting to the database.*
- *Whenever an error occurs, users are given enough information to know how to correct the error* (p. 162).

Cohn ajoute une recommandation plus radicale : la forme de la réécriture dépend des connaissances techniques du client, « which is why the best recommendation is to have the customer write the stories herself » (p. 161).

**Lecture d'agent.** Le smell se diagnostique par la **question du client**, pas par son silence. Un client qui répond « un peu de tout » demande un découpage ; un client qui ne répond rien a un problème de valeur ou de relation (smell 2.9).

---

### 2.9 Customer Won't Write and Prioritize the Stories — le client refuse (p. 162)

**Symptôme.** Le client n'accepte pas la responsabilité d'écrire ou de prioriser les stories.

**Mécanisme.** Cohn l'explique par la culture organisationnelle, non par la personne : « In a blame-filled organization there are always some individuals who have learned that their best decision is to avoid all responsibility » (p. 162). Ne pas être responsable, c'est ne pas être blâmé en cas d'échec, tout en gardant une possibilité de revendiquer le succès. Ces personnes refusent les arbitrages difficiles et se retranchent derrière des phrases du type « It's not my problem that you can't complete everything by the deadline, figure out a way to do it » (p. 162).

**Remède.** Ne pas insister sur la responsabilité, mais **retirer la charge émotionnelle** : « The best solution I've found in these situations is to find a way to let the customer off the hook » (p. 162).

- Trouver une manière **non menaçante** de recueillir son avis ; selon la personne, cela peut exiger une conversation privée.
- Avec plusieurs clients : annoncer qu'on collecte les avis de tous, mais que **soi-même** on assumera la décision finale, « especially if they turn out to be wrong » (p. 162).

**Lecture d'agent.** Cohn ne donne aucune technique pour changer la culture. Le remède est un **contournement local** : préserver l'information sans exiger la signature. C'est aussi le smell le plus difficile à traiter par un agent, puisqu'il dépend d'un rapport de pouvoir.

---

## 3. Tableau de diagnostic

| Smell | Symptôme observable | Remède principal | Page |
|---|---|---|---|
| Stories trop petites | réestimations fréquentes | combiner jusqu'au moment du découpage | 157 |
| Stories interdépendantes | planification d'itération bloquée par des chaînes | combiner, ou redécouper en tranches verticales | 157-158 |
| Goldplating | fonctionnalités non planifiées, stories interprétées largement | visibilité : mêlée quotidienne, revue détaillée, QA | 158-159 |
| Trop de détails | temps passé à documenter en avance ; écrire plutôt que parler | carte plus petite (Poppendieck) | 159 |
| Détail d'interface trop tôt | stories précoces nommant des écrans | reformuler sans présupposer l'écran | 159-160 |
| Penser trop loin | templates, outil non justifié, estimations en heures | rappel des fondements des stories | 160 |
| Trop de fractionnements | découpage fréquent en planification | repérer et découper à l'avance dans le backlog | 160-161 |
| Client priorise mal | arbitrage impossible, « un peu de tout » | stories plus petites et porteuses de valeur | 161-162 |
| Client refuse d'écrire/prioriser | évitement de la responsabilité | retirer la charge, assumer la décision finale | 162 |

---

## 4. Chapitre 15 — les stories dans Scrum

### 4.1 Itératif et incrémental (p. 165-166)

Cohn définit deux mots souvent employés sans définition.

**Itératif** : progresser par raffinements successifs. L'équipe produit une première version incomplète, puis raffine. Exemple : un écran de recherche ne gère d'abord que le cas simple, puis des critères supplémentaires, puis la gestion d'erreur. Analogie du sculpteur : il dégrossit la forme générale, puis ajoute le détail, et « is unlikely to look on any one area as complete until the entire work is complete » (p. 165).

**Incrémental** : construire et livrer par morceaux, chaque morceau étant un sous-ensemble complet de fonctionnalité, entièrement codé et testé, dont on attend qu'il n'ait pas à être revisité (p. 166). Le sculpteur incrémental finit complètement une partie avant de passer à la suivante.

Scrum et XP sont **les deux** : itératifs parce qu'ils prévoient d'améliorer le travail d'une itération dans les suivantes ; incrémentaux parce que du travail terminé est livré tout au long du projet (p. 166).

### 4.2 Les artefacts et les rôles (p. 166-168)

- **Sprints** de trente jours.
- **Product backlog** : « the master list of all functionality desired in the product » (p. 167). Aucun effort exhaustif au démarrage : on note l'évident, ce qui suffit pour un premier sprint ; la liste grandit et change ensuite.
- **Sprint backlog** : le travail que l'équipe s'engage à réaliser dans le sprint.
- **Daily scrum** : réunion brève quotidienne d'inspection et d'adaptation.
- **Équipe** de quatre à sept développeurs, auto-organisée, propriété collective du travail ; les intitulés de rôle (programmeur, architecte, testeur) ne sont généralement pas utilisés (p. 166-167).
- **Product owner** : essentiellement le client d'XP ; responsable de l'ajout et de la priorisation des éléments du backlog (p. 167).
- **ScrumMaster** : proche du chef de projet, mais « much more one of leadership than of managing » ; il **sert** l'équipe — il lève les obstacles et aide à suivre les règles — plutôt qu'il ne la dirige (p. 167).

Cohn note que le backlog réel contient un mélange : des tâches techniques (« Refactor the Login class to throw an exception ») et des éléments orientés utilisateur (« Allow undo on the setup screen ») (p. 168, Table 15.1). C'est précisément ce mélange que l'apport des stories va corriger.

### 4.3 Planification, revue, mêlée (p. 168-172)

**Sprint planning** (jusqu'à une journée). Première moitié : le product owner décrit les fonctionnalités restantes de plus haute priorité ; l'équipe pose assez de questions pour décider, en seconde moitié, ce qu'elle déplace du backlog produit vers le backlog de sprint. Le product owner n'a pas à décrire tout le backlog : les éléments bas peuvent attendre la planification suivante. Ensemble, équipe et product owner définissent un **sprint goal**, description courte de ce que le sprint doit accomplir (p. 168).

Point important pour la revue : « the team will assess their success against the sprint goal, rather than against each specific item » (p. 169). L'objectif prime sur la liste.

**Règles principales** (p. 169-170), parmi lesquelles :

- chaque sprint doit livrer du code fonctionnel et entièrement testé qui démontre quelque chose de valeur ;
- le product owner priorise le backlog produit ;
- l'équipe choisit collectivement la quantité de travail tirée dans le sprint ;
- une fois le sprint commencé, **seule l'équipe** peut ajouter au backlog de sprint — ni le CEO, ni un commercial, ni le product owner ;
- le backlog produit, lui, peut être complété ou repriorisé à tout moment ;
- la mêlée quotidienne tient en trois questions : hier, aujourd'hui, obstacles ;
- seuls les participants actifs au sprint y prennent la parole ;
- la revue démontre du logiciel, sans slideshow, avec au plus deux heures de préparation.

La contrepartie est explicite : en échange de l'engagement de l'équipe, l'organisation s'engage à ne pas changer le contenu du sprint. Si un événement majeur l'exige, « the current sprint is aborted and a new sprint is started » (p. 170).

**Sprint review.** Chaque sprint produit un **potentially shippable product increment** : codé, testé, utilisable, que l'organisation pourrait décider de livrer si la fonctionnalité nouvelle justifie le déploiement (p. 170). La revue est volontairement informelle : pas de PowerPoint, deux heures de préparation maximum, pour qu'elle reste « a natural result of the sprint » et non une diversion (p. 170).

**Daily scrum.** Debout si nécessaire, quinze minutes, trente au maximum, à 9h ou 9h30. Les trois questions. Deux interdits de fond :

- ce n'est pas un interrogatoire du ScrumMaster : les engagements sont pris « to each other », pas envers le manager ou l'entreprise (p. 171) ;
- on n'y résout pas les problèmes et on n'y conçoit pas le système : on les note, on les traite après (p. 171).

Cohn ajoute une question à ne jamais poser : « How much time do you have left on the 'Order a book' story? » (p. 172). L'information est importante, mais la demander en mêlée transformerait celle-ci en séance de chiffres ; les estimations se mettent à jour ailleurs, tableau blanc ou outil.

### 4.4 Ce que les stories apportent à Scrum (p. 173-174)

Cohn rapporte avoir eu « great success » en exprimant les éléments du backlog sous forme de stories (p. 173). Le geste est une **contrainte** : le backlog produit ne contient **que** des stories, chacune devant décrire un élément de valeur pour un utilisateur ou pour le product owner.

Quatre bénéfices, un par cérémonie :

1. **Backlog produit.** Tous les éléments étant dans un langage que le product owner comprend, il lui devient facile d'arbitrer une fonctionnalité contre une autre (p. 173). Cohn recommande, pour amorcer le backlog, d'identifier d'abord les **rôles utilisateurs** puis de traiter les stories rôle par rôle — ce qui combine Scrum avec une technique d'identification des exigences (p. 173).
2. **Sprint planning.** Les stories forcent chaque élément à livrer une valeur que le client peut évaluer ; les réunions sont « easier to conduct and go faster » que lorsqu'il faut expliquer le bénéfice d'éléments techniques comme le refactoring de la classe Login (p. 173). Elles se décomposent en outre facilement en tâches (p. 174).
3. **Sprint review.** Il est plus simple de démontrer ce qui a été fait quand le backlog est fait de valeur client que lorsqu'il mélange tâches techniques, exigences, incidents et corrections (p. 174).
4. **Daily scrum.** La story rappelle **l'intention** derrière le développement. Le sprint démarre avec une compréhension partielle : on sait qu'on ajoute un écran de recherche, pas quels champs seront cherchables ni comment les critères se combinent. La story, plus les conversations en cours avec le product owner, aide l'équipe à savoir si elle est allée assez loin — « or perhaps too far » (p. 174).

### 4.5 L'étude de cas Cosmodemonic Biotech (p. 174-175)

Une société de logiciels pour les sciences de la vie venait de livrer, après neuf mois de waterfall, un produit destiné aux généticiens. Peu après le déploiement chez le premier site bêta, elle fut rachetée. L'acquéreur voulait la clientèle mais jugeait le logiciel à réécrire : technologie cliente (HTML) incompatible avec sa vision, marché cible passant des grands laboratoires pharmaceutiques aux laboratoires académiques et petites biotechs, et « a relatively poor implementation throughout much of the original code » (p. 175).

La réécriture devait livrer essentiellement la même fonctionnalité avec une équipe d'au plus sept personnes, en Scrum augmenté de stories.

| | Waterfall | Scrum + stories |
|---|---|---|
| Pages de cas d'utilisation | 3 000 | 0 |
| Stories | 0 | 1 400 |
| Mois calendaires | 9 | 12 |
| Mois-personne | 540 | 54 |
| Lignes de Java | 58 000 | 51 000 |
| Lignes Java / mois-personne | 120 | 840 |

(p. 175, Table 15.2)

Cohn conclut : « By all measures the project was a success » (p. 175). Le projet a pris douze mois au lieu de neuf, mais avec 54 mois-personne au lieu de 540, pour un volume de code comparable. Il en tire un argument de productivité, pas de vitesse calendaire.

**Lecture critique.** Le tableau compare deux projets, pas deux méthodes : produit réécrit, équipe différente, périmètre technologique différent, code d'origine jugé médiocre, marché cible changé. Cohn le présente honnêtement comme une étude de cas, mais la colonne « lignes de code par mois-personne » invite une lecture causale que le dispositif ne permet pas.

---

## 5. Chapitre 16 — sujets additionnels

### 5.1 Exigences non fonctionnelles (p. 177-179)

Un blocage fréquent des équipes débutantes : croire que **tout** doit passer par une story. Or « most projects will encounter at least a few requirements that cannot be adequately reflected as stories » (p. 177), le plus souvent des exigences non fonctionnelles. Cohn liste : performance, exactitude, portabilité, réutilisabilité, maintenabilité, interopérabilité, disponibilité, utilisabilité, sécurité, capacité (p. 177-178).

Beaucoup se traitent comme des **contraintes**. Le remède est celui du chapitre 7 : écrire la contrainte sur une carte et l'annoter « Constraint » (p. 178). La plupart du temps, un test automatisé — exécuté au moins quotidiennement — vérifie le respect de la contrainte. Quelques-unes ne sont ni testables ni dignes de l'être : « The system shall be written in Java » est l'exemple donné, puisqu'il existe des moyens simples de vérifier la chose (p. 178).

Au-delà, Cohn ne prescrit pas : si le système a des exigences plus complexes, il faut compléter l'approche stories par « whatever additional format or technique best expresses those requirements » (p. 186). Exemple : un dictionnaire de données donnant taille et type de chaque variable, si le projet en tire bénéfice (p. 178).

Exemples de contraintes du tableau 16.1 :

| Domaine | Contrainte |
|---|---|
| Performance | 80 % des recherches en base renvoient leurs résultats à l'écran en moins de deux secondes |
| Exactitude | Le logiciel prédit correctement le vainqueur d'un match de football dans au moins 55 % des cas |
| Portabilité | Le système n'utilisera aucune technologie rendant difficile un portage vers Linux |
| Réutilisabilité | La base et le code d'accès à la base seront réutilisables dans de futures applications |
| Maintenabilité | Des tests unitaires automatisés doivent exister pour tous les composants et être exécutés en totalité au moins toutes les 24 heures |
| Interopérabilité | Le système sera écrit en Java ; les données de configuration en XML ; les données stockées dans MySQL |
| Capacité | La base pourra stocker 20 millions de membres sur le matériel spécifié en respectant les objectifs de performance |

(p. 178-179)

**Lecture d'agent.** La contrainte est un **canal séparé**, pas une story déguisée. Elle a un propriétaire (l'équipe), une forme (carte annotée) et souvent une vérification automatique. Une story qui contient « et le système doit répondre en moins de deux secondes » mélange deux natures d'exigence.

### 5.2 Papier ou logiciel ? (p. 179-181)

La question est posée comme un faux dilemme. Cohn expose les deux camps puis refuse de trancher de façon absolue.

**Pour les cartes.** Simplicité — valeur première d'XP ; elles encouragent l'interaction et la discussion ; on peut les disposer, les empiler, les trier, les emporter en réunion (p. 179). Leur avantage décisif : « their low-tech nature is a constant reminder that stories are imprecise » (p. 179). Affichées dans un logiciel, les stories « may take on the appearance of IEEE 830-style requirements », ce qui pousse à ajouter du détail inutile (p. 179). Leur limite physique est aussi une protection.

**Contre les cartes.** Elles se perdent — « found weeks later in a pile under a desk » (p. 180). Écrire des tests d'acceptation au verso peut se heurter à la place disponible (p. 179-180).

**Pour le logiciel.** Outils dédiés (VersionOne, XPlanner, Select Scope Manager) ou généralistes (tableurs, bug trackers, wikis) ; traçabilité exigée par une certification ISO ; équipe non colocalisée (p. 179-180).

**ClickTactics** (Mark Mosholder). Passage des cartes à V1:XP de VersionOne parce que la force de vente et la direction sont réparties sur plusieurs sites : impossible de dire « go look at the board ». La visibilité limitée donnée à certains clients devient un argument commercial — « We can get you new functionality in three weeks » — et Mosholder ne voit aucun inconvénient à la décision (p. 180).

**Diaspar Software Services** (J. B. Rainsberger). Consultant, souvent loin du client : un wiki FitNesse, une page par story, les questions notées sur la page avec le mot « todo ». Le client cherche « todo » plusieurs fois par semaine et répond ; l'urgent passe par téléphone, et il y en a étonnamment peu. Il note cependant : « having everyone in the room makes it unnecessary to put stories on a wiki » (p. 181).

**Recommandation.** « Both approaches can be appropriate » (p. 180). Commencer avec des cartes, observer ce qui se passe dans son environnement, et basculer seulement s'il existe une raison impérieuse (p. 181). Le critère n'est ni la mode ni la pureté : c'est la dispersion de l'équipe, l'exigence de traçabilité et le besoin de visibilité externe.

### 5.3 Stories et interface utilisateur (p. 181-183)

Cohn commence par concéder le reproche : les méthodes agiles « largely ignore issues of designing the user interface » (p. 181). Il explique pourquoi : l'agilité est hautement itérative, la conception d'interface traditionnelle est « big-bang » avec forte dépendance à la conception initiale.

Le raisonnement habituel est que différer les conversations jusqu'au moment où le développeur est prêt coûte un peu de reprise, mais rapporte plus en évitant de discuter de fonctionnalités abandonnées et en permettant au client de corriger la trajectoire par petites touches (p. 181-182).

**Objection.** Ce raisonnement vaut pour ce qui se passe **sous** l'interface. Au-dessus, la reprise a un coût spécifique : elle s'applique à des utilisateurs qui ont déjà appris l'interface. Cohn cite Larry Constantine (2002) :

> For user interfaces, the architecture—the overall organization, the navigation, and the look-and-feel—must be designed to fit the full panoply of tasks to be covered. [...] Even small adjustments in the placement or form of features can be problematic for users. (p. 182)

Conséquence : si l'interface est importante pour le succès du produit, il faut y penser dès le départ. Changer l'interface devient alors une contrainte implicite du projet — « Change the user interface as little as possible once it's started » (p. 182).

**Remède proposé.** Une variante, à base de stories, de l'*agile usage-centered design* de Constantine et Lockwood :

1. modéliser les rôles utilisateurs ;
2. récolter les stories de haut niveau ;
3. les prioriser ;
4. raffiner les stories de priorité haute et moyenne ;
5. les organiser en groupes ;
6. créer un prototype papier ;
7. raffiner le prototype ;
8. commencer à programmer (p. 182).

Le détail : prioriser en trois groupes (haute : doit être dans la prochaine version ; moyenne : souhaitée ; basse : reportable), écarter le bas pendant le raffinement, regrouper les stories « that have a high likelihood of being performed together », dessiner un prototype papier par groupe, le montrer à des utilisateurs ou à leurs représentants, l'améliorer (p. 183).

**Garde-fou.** Rester léger : certaines stories prototypées seront abandonnées avant d'être développées. « Avoid spending any more time than necessary » — quelques jours à quelques semaines au maximum, le haut de la fourchette concernant le logiciel commercial à utilisateurs distants (p. 183).

**Encadré « Write Two ».** Ward Cunningham, consulté sur un projet en débat sur l'interface (navigateur ou application native), trancha : « Write two user interfaces. » Logique : aucune des deux n'est difficile à écrire, et le couple garde la couche métier honnête — aucune fonctionnalité ne migrerait indûment côté client, puisque cela obligerait à l'écrire deux fois (p. 183). L'équipe jugea cela trop coûteux et ignora le conseil ; les clients lui dirent ensuite qu'elle avait choisi la mauvaise technologie, et un projet fut lancé pour ajouter une seconde interface (p. 183).

### 5.4 Conserver les stories ? (p. 184-185)

Le débat oppose le plaisir de déchirer une carte terminée à la prudence de qui préfère ne pas jeter.

Cohn ne tranche pas par principe mais par **coût** : avec un logiciel, il n'y a guère de raison de supprimer une story terminée ; avec des cartes, le plaisir existe réellement, et il l'a pratiqué pour écrire ce livre. Sur un projet logiciel, il préfère néanmoins archiver les cartes, « on a shelf with a rubber band » (p. 184).

Trois situations où il s'est félicité d'avoir conservé les exigences :

1. **Rachat d'entreprise.** L'acquéreur avait un processus waterfall avec de nombreux jalons. Montrer le processus réel, des stories au code et aux tests, a permis de ne pas adopter le standard maison — puis d'en diffuser des éléments dans d'autres divisions (p. 184).
2. **Réécritures de produits.** Un produit commercial échoué pour de mauvais choix technologiques, réécrit avec un succès modéré ; un produit client-serveur à succès, réécrit cinq ans plus tard pour le web. « Whenever there were even outdated stories or requirements, they were useful to have around » (p. 184).
3. **Due diligence.** Une startup devait fournir « a copy of the requirements » pour conclure un contrat décisif. Les stories étaient stockées électroniquement : extraites, collées dans un document Word, avec page de couverture et page de signature, « and everyone was happy » (p. 185).

**Recommandation.** Conserver. Avec un logiciel : le laisser installé ou imprimer un rapport et le classer. Avec des cartes : les garder ou les photocopier trois par trois sur une feuille (p. 185). La formule du résumé est claire : « Err on the safe side » (p. 186).

**Lecture d'agent.** Ce n'est pas un argument de documentation exhaustive. Les stories conservées servent de **mémoire de décision** et de preuve de processus, pas de spécification de référence. Leur valeur est biographique, pas normative.

### 5.5 Stories et bugs (p. 185)

Règle simple : traiter chaque rapport de bug comme une story.

- Si la correction prend à peu près le temps d'une story ordinaire, le bug se traite comme n'importe quelle story.
- Si l'équipe compte corriger vite, regrouper les bugs en une ou plusieurs stories. Avec des cartes : les agrafer ensemble derrière une carte de couverture, et traiter la liasse comme une seule story pour la planification (p. 185).

**Encadré « What About Colors? ».** Les cartes de couleur par type (blanc pour les stories, rouge pour les bugs, bleu pour les tâches d'ingénierie) séduisent « in theory » mais ne valent pas la contrainte : il faut porter plusieurs paquets, et une story écrite sur une carte de la mauvaise couleur doit être recopiée. « I'll stick to what's simple—a huge pile of white cards » (p. 185).

**Lecture d'agent.** Le bug n'est pas une catégorie d'exigence : c'est un **lot de travail** qu'on agrège ou non selon son coût. La question n'est pas « est-ce un bug ? » mais « est-ce que cela mérite une ligne de backlog ? ».

### 5.6 Synthèse du chapitre 16 (p. 186)

Cohn termine par cinq points, qui recoupent exactement les sections ci-dessus : contraintes pour les exigences non fonctionnelles et format complémentaire si nécessaire ; ni cartes ni logiciel ne sont universellement meilleurs ; l'itération sur l'interface heurte les utilisateurs déjà formés, d'où l'apport éventuel de l'agile usage-centered design ; conserver les stories ; agrafer les petits bugs derrière une carte de couverture.

---

## 6. Ce que le livre affirme sans le prouver

Cette section ne conteste pas la valeur pratique du catalogue. Elle distingue ce qui est **argumenté** de ce qui est **asserté**.

- **Statut empirique des smells.** Le catalogue est bâti sur l'expérience de consultant de Cohn. Aucune mesure, aucune étude, aucun seuil : les déclencheurs sont « frequently », « too much », « more often than feels reasonable » (p. 160-161). Un smell est un jugement d'expert, pas un test.
- **Absence de hiérarchie.** Les neuf smells sont présentés à plat. Le livre ne dit ni lequel traiter en premier, ni lesquels coexistent souvent, ni ce qu'il advient quand les remèdes se contredisent — par exemple combiner des stories (smell 1) tout en les voulant petites et porteuses de valeur (smell 8).
- **Efficacité des remèdes.** La visibilité quotidienne contre le goldplating est une hypothèse raisonnable, pas un résultat. Cohn reconnaît lui-même que la revue de fin d'itération arrive trop tard pour l'itération en cours (p. 159).
- **Contrainte du backlog aux stories.** L'affirmation selon laquelle cela rend la priorisation « much easier » repose sur un témoignage personnel — « I have had great success » (p. 173) — sans comparaison avec un backlog mixte.
- **Étude de cas Cosmodemonic.** Les chiffres sont frappants (54 vs 540 mois-personne) mais le dispositif compare deux projets historiques, non deux méthodes : code réécrit, équipe, époque, technologie et marché différents. Le ratio « lignes de code par mois-personne » est un indicateur dérivé, sensible au périmètre et à la qualité du code produit. Cohn ne prétend pas à une expérimentation contrôlée ; le lecteur ne doit pas la reconstituer à sa place.
- **Détails de Scrum.** Sprints de trente jours, équipes de quatre à sept, quinze minutes de mêlée, deux heures de préparation de revue : ce sont des **conventions de 2004**, pas des optimums démontrés.
- **« Potentially shippable ».** La notion est définie (p. 170), pas mesurée. Rien ne dit comment vérifier qu'un incrément l'est réellement, ni ce qu'il advient des équipes qui ne l'atteignent jamais.
- **Interface.** L'argument s'appuie sur Constantine, ce qui est solide, mais la séquence en huit étapes n'est évaluée nulle part. L'anecdote « Write Two » est une leçon a posteriori, pas une preuve que la double interface est économique.
- **Conservation des stories.** Recommandation fondée sur « a handful of situations » (p. 184) où elle a servi. Le coût de conservation n'est pas chiffré ; le coût de non-conservation est illustré par des cas favorables.
- **Bugs.** La règle d'agrégation n'est accompagnée d'aucune donnée sur ce qui se perd en visibilité quand on agrafe dix bugs derrière une carte.
- **Angles morts.** Le livre ne traite pas : la taille du backlog à l'échelle, la dette de stories, la mesure de l'effet d'un remède, les équipes distribuées au-delà du choix d'outil, la sécurité et la performance comme disciplines d'ingénierie (seulement comme contraintes à vérifier), ni le cas où le client refuse pour des raisons structurelles et non culturelles.

---

## 7. Ce qu'un agent peut conclure, et ce qu'il ne peut pas

### Ce qu'un agent peut faire

1. **Utiliser le catalogue comme grille de diagnostic.** Neuf entrées, chacune avec un symptôme observable et un remède. C'est directement opérationnel : on observe un symptôme, on nomme le smell, on propose le remède.
2. **Chercher la cause avant d'accuser la personne.** Le smell 8 se résout souvent par un découpage ou une reformulation, pas par une explication au client. Le smell 9, lui, relève du rapport de pouvoir et non de la compétence.
3. **Distinguer le fractionnement sain du fractionnement pathologique.** Découper parce qu'une story est trop grosse ou mélange priorités est normal ; découper **systématiquement** en planification signale un backlog mal entretenu (p. 160-161).
4. **Traiter la stabilité des estimations comme un signal.** Des réestimations fréquentes sans changement de périmètre pointent vers des stories trop petites ou couplées, pas vers une équipe imprécise.
5. **Vérifier la valeur avant la priorité.** Une story impriorisable est souvent une story technique déguisée : « A user connects to the database via a connection pool » ne dit pas sa valeur (p. 161).
6. **Séparer les canaux d'exigence.** Stories pour la valeur ; cartes de contrainte pour les exigences non fonctionnelles ; format traditionnel si nécessaire (p. 177-178, 186).
7. **Signaler tôt les stories couplées à l'interface.** Une story qui nomme un écran avant que le problème soit compris est un smell 5, et le chapitre 16 en explique le coût réel pour les utilisateurs déjà formés (p. 159-160, 182).
8. **Recommander la conservation** comme assurance à faible coût, avec une finalité précise : mémoire de décision et preuve de processus (p. 184-185).
9. **Agréger les petits bugs** derrière une carte de couverture pour la planification, sans en faire une catégorie d'exigence (p. 185).
10. **Choisir l'outil selon trois critères** : dispersion de l'équipe, exigence de traçabilité, besoin de visibilité externe. Pas selon la doctrine (p. 179-181).

### Ce qu'un agent ne peut pas faire

1. **Décider qu'un projet est malade sur un seul smell.** Le livre lui-même qualifie ces indicateurs et non des fautes (p. 157). Un symptôme isolé peut être un épiphénomène.
2. **Fixer un seuil.** Aucun nombre de stories par itération, aucun ratio écrit/parlé, aucune fréquence de fractionnement n'est donné. « More often than feels reasonable » (p. 161) n'est pas automatisable.
3. **Conclure du smell 9 sur la personne.** Le refus du client est expliqué par la culture de l'organisation (p. 162). Sans contexte, un agent ne peut pas distinguer un client défaillant d'un client pris dans un piège de blâme.
4. **Trancher papier contre logiciel dans l'absolu.** Cohn refuse explicitement de le faire (p. 180-181). La réponse dépend de l'environnement, pas d'un principe.
5. **Revendiquer un gain de productivité au nom du livre.** L'étude de cas est une comparaison de projets, pas un essai contrôlé. Citer « 840 vs 120 lignes par mois-personne » comme preuve serait un contresens.
6. **Déduire l'architecture d'interface d'une story.** Le chapitre 16 recommande une activité de prototypage distincte, pas une story qui prescrit un écran (p. 182-183).
7. **Remplacer l'ingénierie de performance ou de sécurité.** Une contrainte sur une carte n'est pas un plan de test de charge ni une revue de menace ; Cohn renvoie à des formats complémentaires (p. 178, 186).
8. **Mesurer l'effet d'un remède.** Le livre ne fournit aucun instrument d'évaluation. Un agent peut proposer un remède et observer, pas conclure à son efficacité.
9. **Appliquer le cadre hors de son contexte sans le dire.** Sprints de trente jours, équipes colocalisées de quatre à sept, product owner unique : ce sont les hypothèses de 2004. Les transposer à une organisation distribuée ou à un domaine régulé demande une adaptation explicite, non une citation.
10. **Combler les angles morts.** Ni la dette de stories, ni le backlog à l'échelle, ni la mesure des smells ne figurent dans ces chapitres. Un agent qui en parle doit le signaler comme une extrapolation, pas comme une lecture de Cohn.

---

## 8. Récapitulatif en une page

- **Neuf smells, une même logique** : un symptôme observable, un mécanisme explicable, un remède qui agit sur le backlog ou sur la visibilité — jamais sur la personne.
- **Le dimensionnement domine.** Quatre smells sur neuf (trop petites, interdépendantes, priorisation difficile, fractionnements excessifs) renvoient à la taille et à la découpe des stories.
- **Le remède est souvent un changement de support.** Carte plus petite, story reformulée sans écran, backlog entretenu à l'avance : on ne demande pas plus de discipline, on change l'outil.
- **Scrum n'exige pas les stories, mais les stories l'améliorent** — backlog, planification, revue, mêlée : à chaque cérémonie, la story apporte une unité de valeur que la tâche technique ne fournit pas (p. 173-174).
- **Tout n'est pas story.** Les exigences non fonctionnelles passent par des cartes de contrainte ou un format complémentaire (p. 177-178, 186).
- **L'interface est la limite de l'itération.** Sous l'interface, raffiner coûte peu ; au-dessus, cela coûte aux utilisateurs formés (p. 181-182).
- **Conserver les stories** est une assurance bon marché, tournée vers la mémoire et la preuve, pas vers la spécification (p. 184-186).
