# Bonnes stories et découpe — chapitres 7-8

Digest de *User Stories Applied for Agile Software Development* (Mike Cohn, 2004), chapitre 7 « Guidelines for Good Stories » (p. 75-83) et chapitre 8 « Estimating User Stories » (p. 87-95). Pagination imprimée ; la page 84 est blanche, les pages 85-86 ouvrent la partie II « Estimating and Planning ». Les deux cartes reproduites dans le chapitre 7 le sont ici sous forme de description, pas de fac-similé. Les réponses aux questions de fin de chapitre ne figurent pas dans ces pages, pas plus que les développements renvoyés aux chapitres 10 et 16.

Le chapitre 7 est un catalogue de règles. Chacune a la même forme : un symptôme observable sur une carte, une règle de réécriture, et un exemple avant/après tiré du site d'offres d'emploi fictif BigMoneyJobs. C'est la partie du livre la plus directement opérationnelle pour un agent qui doit produire ou critiquer des stories, parce qu'elle donne des critères vérifiables carte par carte.

Deux remarques de méthode avant d'entrer dans le détail. D'abord, le chapitre ne présente pas les règles comme un standard à appliquer mécaniquement : plusieurs sont explicitement négociables, et Cohn signale à chaque fois le compromis qu'elles imposent. Ensuite, presque toutes les règles portent sur la **forme** de la carte et non sur son contenu ; elles supposent donc que le travail d'identification des rôles et de collecte des stories a déjà eu lieu. Un agent qui appliquerait le chapitre 7 à un backlog vide obtiendrait des cartes bien formées et vides de sens.

## Avant d'entrer dans le chapitre

### Position du chapitre dans le livre (p. 75)

Le chapitre s'ouvre sur un rappel de ce qui précède : la nature des stories, la manière de les collecter et de les écrire, l'identification des rôles clés, et la place du test d'acceptation. C'est une manière de dire que les règles qui suivent sont des **raffinements**, pas des fondations. Elles corrigent des cartes déjà écrites ; elles ne remplacent ni la conversation avec le client ni le test d'acceptation.

Cette position explique le ton : le chapitre est prescriptif sur la forme mais toujours réticent à trancher définitivement. Trois fois au moins, Cohn énonce une règle puis la tempère dans le paragraphe suivant — la fermeture contre la petitesse (p. 77), l'interface dehors contre l'inévitable retour de l'interface (p. 79), le format contre la liberté de format (p. 80). Le catalogue est donc un ensemble de curseurs, pas un jeu de contraintes dures.

### Comment lire les règles (p. 75-82)

Les treize sections du chapitre se répartissent en quatre familles, ce qui aide à les retenir et à les appliquer dans un ordre utile :

- **Origine et découpe** — commencer par les buts, découper le gâteau, écrire des stories fermées. Ces trois règles déterminent *ce qu'on met dans le backlog* et *comment on le fragmente*.
- **Niveau de détail** — dimensionner à l'horizon, garder l'interface dehors, admettre que tout n'est pas une story. Ces trois règles déterminent *quand* on écrit le détail.
- **Formulation** — inclure le rôle, écrire pour un seul utilisateur, écrire à la voix active. Ces trois règles portent sur la phrase elle-même.
- **Gouvernance de la carte** — les contraintes, le client qui écrit, la non-numérotation, le but de rappel. Ces quatre règles portent sur *qui* écrit et *à quoi* sert l'objet carte.

L'ordre du livre n'est pas exactement cet ordre de familles, et il vaut mieux le suivre tel quel : il progresse du plus structurant (le but, la tranche) vers le plus cosmétique (la voix, le numéro), en passant par les arbitrages de niveau de détail.

## Chapitre 7 — Guidelines for Good Stories (p. 75)

Cohn ouvre en rappelant que le lecteur dispose déjà des fondations : ce qu'est une story, comment les collecter et les écrire, comment identifier les rôles, quelle place tient le test d'acceptation. Les pages qui suivent ne redéfinissent rien ; elles ajoutent des règles de qualité (p. 75).

### Commencer par des stories de but (p. 75)

Sur un gros projet, surtout avec beaucoup de rôles, le premier problème n'est pas d'écrire une bonne story mais de savoir par où commencer. La recommandation est de procéder par rôle : pour chaque rôle utilisateur, lister les **buts** que ce rôle poursuit en interagissant avec le logiciel, puis traiter ces buts comme des stories de haut niveau à partir desquelles en générer d'autres.

L'exemple est la candidate (« Job Seeker ») de BigMoneyJobs. Son but prioritaire tient en une phrase — trouver un emploi — mais le livre le décompose en quatre buts plus fins : chercher les offres qui l'intéressent (par compétence, salaire, lieu), automatiser cette recherche pour ne pas la refaire à la main, rendre son CV visible pour que les entreprises le trouvent, et postuler facilement aux offres qui lui plaisent. Cohn note explicitement que ces buts « really are high-level stories themselves » (p. 75).

L'intérêt de la manœuvre est arithmétique : un but par rôle donne un point d'entrée, et chaque but se laisse ensuite déplier en stories concrètes. Le contre-exemple n'est pas donné sous forme de carte ratée ; c'est la situation décrite en ouverture — une équipe devant un projet à nombreux rôles et incapable de démarrer, parce qu'elle cherche des fonctionnalités au lieu de chercher des intentions.

Ce qu'il faut retenir de la formulation : les quatre buts de la candidate ne sont pas des écrans ni des modules, ce sont des **verbes à l'infinitif du point de vue de l'utilisateur**. « Chercher », « automatiser », « rendre visible », « postuler ». Aucun ne nomme une technologie, aucun ne nomme un écran. C'est exactement ce qui rendra possible, plus loin dans le chapitre, la règle de l'interface tenue à distance : si l'on part des buts, l'interface n'a aucune raison d'apparaître dans la phrase initiale.

### Découper le gâteau (Slice the Cake) (p. 75-76)

C'est la règle la plus citée du chapitre. Face à une story trop grosse, les développeurs penchent naturellement vers une découpe **par couches techniques**. Le livre prend l'exemple d'« une candidate peut déposer un CV » et montre la découpe fautive :

- « A Job Seeker can fill out a resume form. »
- « Information on a resume form is written to the database. »

Les deux moitiés sont inutilisables seules. La première permet de remplir un formulaire dont les données ne sont pas conservées : non seulement ce n'est pas utile, mais cela fait perdre du temps à l'utilisateur. La seconde écrit en base des données qu'aucun écran ne collecte. Le problème n'est pas seulement l'ordre de livraison, c'est que chacune des deux stories viole l'idée même de valeur pour l'utilisateur.

La bonne découpe, attribuée à Bill Wake (2003a), s'appelle « slicing the cake » : « Each story must have a little from each layer » (p. 76). La story est retranchée par **épaisseur de tranche**, pas par couche : d'abord un CV réduit à l'essentiel (nom, adresse, formation), ensuite un CV complet avec tout ce qu'un employeur peut vouloir voir.

Deux justifications sont avancées, et elles sont distinctes. La première est une justification de risque : traverser chaque couche de l'architecture à chaque tranche fait remonter tôt les problèmes d'intégration, au lieu de les découvrir à la fin. La seconde est une justification de livrabilité : même imparfaite, une application peut être mise en service avec une fonctionnalité partielle **à condition** que cette fonctionnalité traverse tout le système. Une tranche technique, elle, ne peut jamais être livrée.

Le critère de découpe devient ainsi très simple à énoncer, même s'il est parfois difficile à appliquer : une story issue d'une découpe doit pouvoir être **montrée à un utilisateur qui peut s'en servir**. Le formulaire sans enregistrement ne satisfait pas le critère ; l'écriture en base sans formulaire non plus ; le CV limité au nom, à l'adresse et à la formation le satisfait, même s'il est rudimentaire.

Deux précisions du texte évitent de durcir la règle au-delà de ce qu'elle dit. D'une part, la tranche préférée n'est pas forcément la plus petite : « A Job Seeker can submit a resume that includes only basic information such as name, address, education history » reste une story d'une certaine ampleur, pas un incrément d'une heure. D'autre part, la livraison partielle est présentée comme concevable et non idéale — « although not ideal » (p. 76) — ce qui laisse ouverte la possibilité de ne pas livrer à chaque tranche, tout en exigeant que la tranche soit livrable en principe.

Le mot « gâteau » mérite d'être pris au sérieux : une part de gâteau contient un peu de chaque couche, mais elle n'est pas une couche. La découpe technique produit des couches ; la découpe par tranches produit des parts. C'est toute la différence, et c'est une source fréquente de désaccord en atelier, où la proposition « on fait d'abord la base de données » revient sous une forme ou une autre.

### Écrire des stories fermées (p. 76-77)

La notion de *closure* vient de Soren Lauesen (2002), un compendium de techniques d'exigences que Cohn transplante tel quel sur les stories. Définition : « A closed story is one that finishes with the achievement of a meaningful goal and that allows the user to feel she has accomplished something » (p. 76).

Le contre-exemple est net : « A recruiter can manage the ads she has placed. » Gérer ses annonces n'est jamais terminé ; c'est une activité continue, pas un objectif atteint. La réécriture éclate la story en autant d'actes clos : consulter les CV reçus pour une annonce, modifier la date d'expiration d'une annonce, supprimer une candidature qui ne correspond pas au poste. Après chacun de ces actes, « a user is likely to feel a sense of accomplishment » (p. 77).

Le livre assortit immédiatement la règle d'une tension, et c'est le passage le plus utile du chapitre parce qu'il empêche de transformer la consigne en dogme. Les stories fermées doivent rester assez petites pour être estimables et planifiables dans une itération ; mais elles doivent aussi rester assez grosses pour qu'on ne capture pas leurs détails plus tôt que nécessaire (p. 77). La fermeture n'est donc pas un critère absolu, c'est un curseur en concurrence avec deux autres.

Le résumé du chapitre donne la formulation mémorisable de ce compromis : une taille telle que « the user feels justified in taking a coffee break after completing the story » (p. 82).

Le test de fermeture qu'on peut en déduire est reproductible sans le livre : prendre la story, se demander à quel moment l'utilisateur peut se lever de sa chaise en considérant que c'est fini. « Gérer ses annonces » ne produit jamais ce moment ; « changer la date d'expiration d'une annonce » le produit immédiatement. La formulation du livre — « allows the user to feel she has accomplished something » (p. 76) — est d'ailleurs subjective par construction : elle porte sur le vécu de l'utilisateur, pas sur un état du système. C'est ce qui la rend difficile à automatiser et facile à discuter avec un client.

Un mot sur le vocabulaire : le livre emprunte *closure* à Lauesen, auteur d'un compendium de techniques d'exigences, et le transpose sans adaptation. Le mot français « fermeture » rend mal la nuance ; il ne s'agit pas de fermer un périmètre fonctionnel mais de terminer une action. Une story ouverte est une story qui laisse l'utilisateur au milieu d'un geste.

### Mettre les contraintes sur les cartes (p. 77-78)

La pratique vient de Newkirk et Martin (2001) : annoter la carte du mot « Constraint » pour toute story qui doit être **obéie** plutôt que directement implémentée. La définition exacte vise « any story that must be obeyed rather than directly implemented » (p. 77).

Les exemples donnés couvrent des registres très différents : ne pas rendre l'internationalisation difficile plus tard, réutiliser la base de commandes existante, supporter cinquante utilisateurs simultanés en pointe (c'est le contenu de la carte 7.1), tourner sur toutes les versions de Windows, atteindre 99,999 % de disponibilité, être facile à utiliser. On reconnaît la famille des exigences non fonctionnelles, mais le livre les traite comme des cartes, pas comme un document à part.

Le point opérationnel est que ces cartes **ne sont ni estimées ni planifiées** dans les itérations. Elles ne servent pas à rien pour autant : au minimum elles se scotchent au mur comme rappel ; au mieux, un test d'acceptation vérifie que la contrainte n'est pas violée. Cohn recommande d'écrire ce test dès l'une des premières itérations, quand le risque de violation est faible, puis de le rejouer à chaque itération. La formule est catégorique : « Whenever possible (and it usually is), write automated tests to ensure that constraints are being met » (p. 78).

Le contre-exemple est fourni par le livre lui-même, sous forme de question ouverte. « The software will be easy to use » figure dans la liste des contraintes, et la question 7.4 demande comment tester une telle contrainte (p. 83) — sans réponse dans ces pages. C'est l'aveu que toutes les contraintes ne se prêtent pas également à la traduction en test, et que la carte ne dispense pas de rendre l'exigence vérifiable. `[contenu manquant]` pour la réponse, qui se trouve ailleurs dans le livre (renvoi au chapitre 16 pour les exigences non fonctionnelles, p. 78).

Un point de méthode se déduit de la liste : les contraintes citées sont de nature très diverse — portabilité, performance, disponibilité, ergonomie, compatibilité avec l'existant, préparation à l'internationalisation. Certaines sont mesurables (99,999 %, cinquante utilisateurs simultanés), d'autres sont des intentions (« easy to use »). La pratique de la carte fonctionne pour les premières et se dégrade pour les secondes. Le livre ne propose pas de hiérarchie entre elles ; en pratique, c'est donc le test d'acceptation qui fait le tri, ce qui revient à dire que la contrainte qui ne se traduit pas en test restera une note au mur.

Le lien avec la découpe mérite d'être noté : une contrainte n'est pas une story, donc elle ne se découpe pas et ne s'estime pas. Mais elle peut contraindre la découpe — « le système doit utiliser notre base de commandes existante » interdit certaines tranches techniques et favorise d'autres. La carte de contrainte est donc aussi un paramètre de la découpe, pas seulement un rappel d'exploitation.

### Dimensionner la story à l'horizon (p. 78-79)

Le principe est un principe d'attention : on soigne ce qui est proche, on laisse grossier ce qui est loin. Concrètement, le niveau de détail d'une story suit son **horizon d'implémentation** : les stories des prochaines itérations sont écrites à une taille planifiable, les stories lointaines restent « much larger and less precise » (p. 78).

L'exemple montre la mécanique en deux temps. Quatre stories de haut niveau sont identifiées pour BigMoneyJobs : déposer un CV, chercher des offres, publier une offre, chercher des CV. Le client décide que les premières itérations portent sur le dépôt de CV. Seule cette story est donc dépliée — ajouter un CV, modifier un CV existant, le retirer du site, le marquer inactif, le masquer à certains employeurs, voir combien de fois il a été consulté — pendant que les trois autres restent intactes, à leur niveau d'épic.

Ce qui rend la règle tenable, c'est que la liste obtenue n'est pas homogène : six stories fines, puis trois gros blocs. Cohn assume cette hétérogénéité et la présente comme un usage normal de la flexibilité des stories (p. 79).

Le contre-exemple n'est pas exhibé, mais il est le symétrique exact de la règle : découper tout le backlog au même grain au démarrage, c'est payer des conversations détaillées sur des fonctionnalités qui seront réécrites avant d'être atteintes. Le livre ne dit pas cela en ces termes ; il dit que l'attention doit aller « to the areas that most need it » (p. 78), ce qui revient au même.

Le mécanisme concret de la règle est le suivant : le niveau de détail n'est pas une propriété de la story, c'est une propriété de la **distance** entre la story et l'itération en cours. La même story « déposer un CV » est un épic à quatre lignes en début de projet et une famille de six stories fines au moment de l'implémenter. Il n'y a donc pas de « bonne » version de la story dans l'absolu, seulement une version adaptée à son horizon. Cela a une conséquence directe sur la manière de tenir un backlog : le backlog contient des objets d'âges différents, et c'est normal.

Cohn précise que l'élargissement des stories lointaines n'est pas une négligence temporaire qu'il faudrait corriger : « the other three high-level stories will be left alone » (p. 79). La formulation passive n'est pas un hasard : laisser seul un épic est un acte de gestion, pas un oubli.

### Garder l'interface utilisateur dehors le plus longtemps possible (p. 79-80)

Le diagnostic est général et vise toutes les approches d'exigences, pas seulement les stories : on mélange l'exigence et la spécification de solution. La story énonce un besoin et, dans la même phrase, fixe déjà la manière de le satisfaire — le plus souvent via des détails d'interface. La consigne est donc : « Keep the user interface out of your stories as long as possible » (p. 79).

Le contre-exemple est une carte réelle, reproduite en 7.2 et décrite en clair dans le texte : une story sur la boîte de dialogue d'impression qui parle de la liste d'imprimantes, de l'ajout et du retrait d'imprimantes, de la recherche automatique, de la saisie manuelle d'un nom DNS ou d'une adresse IP, et d'une recherche avancée restreinte à une plage d'adresses ou à un sous-réseau. Au moins quatre manières de chercher une imprimante sont spécifiées avant même que le problème ait été discuté. Cohn précise que la carte est fautive **parce qu'elle arrive tôt** dans la vie du projet (p. 79) — la critique porte sur le moment, pas seulement sur le contenu.

Car l'interface finit toujours par rentrer. À mesure que le logiciel se complète, les stories cessent d'être de la fonctionnalité neuve et deviennent des modifications ou des extensions. L'exemple donné — « A user can select dates from a date widget on the search screen » — coûtera trois jours de travail que la story soit faite au début ou à la fin du projet ; mais personne n'écrirait cette story au démarrage, avant que l'interface ait été seulement envisagée (p. 79-80). La règle n'est donc pas une interdiction, c'est une règle de temporalité.

La critique de fond est celle du mélange entre exigence et solution : « in stating a requirement, a solution is also either explicitly stated or implied » (p. 79). Ce n'est pas un problème de goût, c'est un problème de coût. Une solution inscrite dans l'exigence fige une décision avant que l'information nécessaire pour la prendre soit disponible, et rend la négociation impossible : on ne peut plus discuter du besoin, seulement de la maquette.

Le test qu'on peut en déduire est facile à appliquer : lire la story et se demander si les noms d'écrans, de contrôles, de boîtes de dialogue ou de mécanismes d'interaction y figurent. Si oui, deux cas seulement justifient leur présence — le projet est déjà avancé et la story est une extension, ou le détail d'interface *est* l'exigence (une story sur l'accessibilité, par exemple). Hors de ces cas, le détail est un résidu de conversation mal placé.

Le livre ne dit pas que la carte 7.2 est fausse en soi. Il dit qu'elle inclut « too many user interface details » **pour un développement en début de projet** (p. 79). La même carte, arrivée après que la boîte d'impression a été conçue et discutée, serait probablement acceptable. C'est un exemple de plus de règle dépendante du moment, comme celle de l'horizon.

### Tout n'est pas une story (p. 80)

Cohn concède d'emblée que les stories sont flexibles mais pas universelles : « they are not appropriate for everything » (p. 80). Deux exemples de recours à d'autres formats : les guides d'interface utilisateur, souvent mieux servis par des documents à captures d'écran ; et les interfaces entre systèmes importants, en particulier quand l'un des deux est développé par un prestataire externe, qui gagnent à être documentées et validées indépendamment des stories.

La règle de décision est simple et mérite d'être citée telle quelle : « If you find that some aspect of a system could benefit from expression in a different format, then use that format » (p. 80). Il n'y a pas de hiérarchie de formats, seulement un critère d'adéquation.

Le contre-exemple est implicite : vouloir tout exprimer en stories, y compris ce qui relève du contrat technique entre systèmes ou de la charte visuelle. Le livre ne décrit pas d'équipe qui l'a fait ; il prévient seulement que le format ne doit pas devenir une obligation.

La portée pratique de cette section est plus grande qu'elle n'en a l'air, parce qu'elle légitime une réponse fréquente en atelier : « ce point n'est pas une story ». Un guide d'interface, un contrat d'interface entre systèmes, un schéma de données imposé, un plan de migration ne se laissent pas formuler en « un rôle peut… afin de… ». Les forcer dans le gabarit produit des cartes artificielles qui ne seront jamais estimées correctement. Le livre autorise à les sortir du backlog, à condition de les documenter ailleurs et de ne pas prétendre qu'elles n'existent pas.

Le cas de l'interface entre systèmes développés par des prestataires différents est le plus intéressant, parce qu'il mêle contrat technique et politique : le document d'interface doit être validé par les deux parties, ce qu'une carte de story ne permet pas. Cohn ne développe pas, mais le choix de cet exemple signale que la story est un outil de dialogue **interne à une équipe et son client**, pas un instrument contractuel entre organisations.

### Inclure les rôles utilisateurs dans les stories (p. 80-81)

Si les rôles ont été identifiés, il faut s'en servir dans la formulation. « A user can post her resume » devient « A Job Seeker can post her resume ». La différence paraît minime ; l'argument est psychologique : « writing stories in this way keeps the user in the forefront of the developer's mind » (p. 80-81). À la place d'utilisateurs interchangeable et sans visage, le développeur pense à des personnes tangibles qu'il doit satisfaire.

Le livre rapporte ensuite la pratique de Connextra, un des premiers adoptants de XP, qui impose un gabarit court à chaque story : « I as a (role) want (function) so that (business value) » (p. 81). Cohn ne l'impose pas — il invite à expérimenter ce gabarit ou un autre — mais lui reconnaît une fonction de tri : un gabarit de ce type aide à distinguer les stories importantes des stories futiles.

Le contre-exemple est la formulation générique à base d'« utilisateur », qui laisse le rôle indéterminé et donc les besoins indéterminés. C'est le seul cas du chapitre où le contre-exemple est une simple phrase plutôt qu'une carte.

L'exemple de Connextra mérite d'être lu avec attention, car il contient une clause que beaucoup de reprises ultérieures ont perdue : « so that (business value) » (p. 81). Le gabarit ne demande pas seulement qui et quoi, il demande **pourquoi**. C'est cette troisième partie qui permet à Cohn d'affirmer qu'un tel gabarit aide à distinguer les stories importantes des stories futiles : une story dont la clause de valeur est vide ou tautologique (« afin de pouvoir cliquer sur le bouton ») révèle son absence d'enjeu.

Le livre reste cependant réservé sur le gabarit. Il l'attribue à une équipe, il le propose comme une expérimentation, et il ajoute « or with one of your own » (p. 81) — donc ni imposé, ni unique. Un agent qui cite ce gabarit doit conserver cette réserve : c'est une pratique d'équipe documentée, pas une prescription de l'auteur.

### Écrire pour un seul utilisateur (p. 81)

« Stories are generally most readable when written for a single user » (p. 81). Pour beaucoup de stories, le singulier ou le pluriel ne change rien. Pour certaines, cela change tout, parce que le pluriel autorise une ambiguïté que le singulier dissout.

L'exemple est un glissement en deux étapes. « Job Seekers can remove resumes from the site » peut vouloir dire qu'une candidate supprime son propre CV — ou celui des autres. En passant au singulier (« A Job Seeker can remove resumes »), le problème devient visible ; il reste à le refermer par « her own resumes ». Le pluriel n'était pas seulement une négligence de style, il masquait une question d'autorisation.

Le contre-exemple est donc le pluriel collectif, et le bénéfice de la règle est explicitement cognitif : écrire au singulier force à se demander *qui* agit et *sur quoi*, ce qui fait apparaître les règles de droit d'accès.

La progression de l'exemple est instructive parce qu'elle montre que la règle ne corrige pas tout d'un coup. Le passage au singulier fait apparaître le problème sans le résoudre : « A Job Seeker can remove resumes » est encore ambigu, et c'est seulement la précision « her own » qui ferme la question. Trois formulations successives, trois degrés de précision, et une seule qui soit correcte. Un agent qui s'arrête à la deuxième croira avoir appliqué la règle alors qu'il n'a fait que rendre le défaut visible.

Il faut noter que la règle ne dit pas « une seule personne utilise le logiciel ». Elle dit que la **phrase** est écrite du point de vue d'un utilisateur unique, même si la fonctionnalité sert à des milliers. La distinction est celle entre la généralité du besoin et la singularité de l'énoncé.

### Écrire à la voix active (p. 81)

Règle la plus courte du chapitre, avec sa justification dans la même phrase : « User stories are easier to read and understand when written in active voice » (p. 81). L'exemple de réécriture est fourni : « A resume can be posted by a Job Seeker » devient « A Job Seeker can post a resume ».

Le passif a un coût précis ici : il place le verbe et l'objet avant l'acteur, si bien que le rôle — l'information que la règle précédente cherche à mettre en avant — recule en fin de phrase, voire disparaît. Le contre-exemple est la forme passive elle-même, qui est aussi celle que produit spontanément une spécification technique.

La règle paraît cosmétique ; elle ne l'est pas tout à fait. Une story écrite au passif peut survivre sans acteur identifiable, ce qui la rend compatible avec l'anonymat que les deux règles précédentes combattent. La voix active est donc le socle grammatical des règles de rôle et de singulier : sans elle, on peut nommer un rôle et le perdre aussitôt dans la syntaxe.

C'est aussi la règle la moins coûteuse du chapitre. Elle ne demande aucune information supplémentaire, aucun arbitrage, aucune conversation : c'est une réécriture mécanique, qui peut être appliquée à un backlog entier sans risque. Un agent peut l'appliquer sans demander l'avis de personne, contrairement à la découpe ou à la fermeture.

### Le client écrit (p. 81-82)

« Ideally the customer writes the stories. » Sur beaucoup de projets, les développeurs aident — en animant un atelier d'écriture initial, ou en suggérant de nouvelles stories au client. Mais la responsabilité ne se délègue pas : « responsibility for writing stories resides with the customer and cannot be passed to the developers » (p. 81).

L'argument est en deux temps. Le client est responsable de la priorisation de chaque itération ; or on ne peut pas prioriser ce qu'on ne comprend pas, et le meilleur moyen de comprendre une story est de l'écrire. Écrire n'est donc pas une tâche de documentation, c'est le mécanisme d'appropriation qui rend la priorisation possible.

Le contre-exemple est le développeur qui rédige les cartes du client, même avec de bonnes intentions. Le livre ne l'interdit pas comme participation — l'aide est admise — mais comme transfert de responsabilité.

La nuance est celle de la propriété : ce n'est pas que le client posséderait les stories, c'est que la priorisation exige une compréhension que seule l'écriture procure. Un client qui valide des cartes écrites par d'autres peut parfaitement les comprendre en surface et se tromper sur leur coût ou leur dépendance. Écrire l'oblige à se confronter au découpage.

La concession sur les ateliers initiaux est importante en pratique. Cohn admet que les développeurs participent à l'écriture « during an initial story writing workshop » ou en suggérant des stories. Le modèle réel n'est donc pas un client seul devant des cartes, c'est un client qui écrit dans un cadre animé, avec des développeurs qui posent des questions. Ce que la règle protège, c'est le moment où l'on décide de ce qui entre dans l'itération.

### Ne pas numéroter les cartes (p. 82)

La tentation est décrite avec précision, parce que Cohn l'a éprouvée : numéroter pour suivre les cartes individuellement ou ajouter de la traçabilité. Le scénario typique est celui de la carte 13 trop grosse, déchirée et remplacée par 13.1, 13.2 et 13.3.

Le verdict est sans nuance : « numbering story cards adds pointless overhead to the process and leads us into abstract discussions about features that need to be tangible » (p. 82). Le numéro crée un objet de conversation qui n'a plus de contenu. Cohn préfère parler de « the story to add user groups » que de « story 13 », et surtout pas de « story 13.1 ».

L'alternative proposée est un titre court sur la carte, utilisé ensuite comme raccourci pour désigner la story. Le contre-exemple est donc la numérotation et sa progéniture décimale — le point remarquable étant que la découpe produit mécaniquement de la numérotation, ce qui relie cette règle à celle du découpage.

Le raisonnement de fond est un raisonnement sur la **matérialité de l'objet**. Une carte est tangible, on la prend, on la déplace, on la déchire ; un numéro ne l'est pas, et il invite à raisonner sur l'identifiant au lieu de raisonner sur le contenu. Cohn oppose explicitement les deux formulations : « I'd rather talk about "the story to add user groups" than "story 13." I especially don't want to talk about "story 13.1." » (p. 82). Le titre fait le même travail de désignation sans créer de hiérarchie abstraite.

Il faut noter la forme du contre-exemple : la faute n'apparaît pas au moment où l'on numérote, mais au moment de la découpe, quand la numérotation oblige à inventer une descendance. C'est un défaut qui ne se révèle qu'à l'usage, ce qui explique qu'il soit si répandu.

Le besoin qui motivait la numérotation — retrouver une carte, suivre une story dans le temps — n'est pas nié par le livre ; il est simplement jugé moins coûteux que le bavardage qu'il induit. Le livre ne discute pas des contextes où la traçabilité est une obligation externe (audit, conformité), et c'est une limite de la règle, pas une réfutation.

### Ne pas oublier le but (p. 82)

Rappel final, qui clôt la boucle ouverte au début du livre : « the main purpose of a story card is to act as a reminder to discuss the feature » (p. 82). La carte doit rester brève. On y met juste assez de détail pour savoir où reprendre la conversation, jamais assez pour remplacer la conversation.

Le contre-exemple est la carte qui se substitue à l'échange : plus elle est remplie, plus elle donne l'illusion que le sujet est traité, et plus la conversation qui aurait dû avoir lieu est court-circuitée. C'est aussi la justification de fond des règles précédentes — garder l'interface dehors, ne pas tout écrire au même niveau, ne pas numéroter : toutes protègent la carte comme pense-bête.

### Le résumé du chapitre (p. 82-83)

La liste de clôture reprend, dans l'ordre du chapitre, les consignes déjà vues : partir des buts de chaque rôle ; découper à travers toutes les couches ; viser la taille du café ; compléter les stories par d'autres techniques quand le domaine l'exige ; créer des cartes de contrainte et les afficher ou les tester ; écrire fin pour le proche et large pour le lointain ; tenir l'interface dehors le plus longtemps possible ; inclure le rôle ; écrire à la voix active ; écrire pour un seul utilisateur ; faire écrire le client ; garder les stories courtes ; ne pas numéroter.

Quatre questions de fin de chapitre méritent d'être retenues comme tests de compréhension, car elles reproduisent les gestes attendus : découper « A Job Seeker can search for open jobs » (7.1) ; déterminer laquelle de trois stories est correctement dimensionnée et fermée — sauvegarder ses préférences, changer la carte bancaire par défaut, se connecter (7.2) ; améliorer « Users can post their resumes » (7.3), exercice qui cumule le rôle, le singulier et la voix active ; et tester la contrainte « le logiciel sera facile à utiliser » (7.4). Le livre ne fournit pas les corrigés dans ces pages.

### Les tensions entre règles (p. 75-82)

Prises isolément, les règles sont faciles à appliquer ; prises ensemble, elles se contredisent parfois, et le chapitre ne propose pas de mécanisme d'arbitrage. Quatre tensions méritent d'être explicitées, parce qu'un agent qui applique le chapitre 7 de façon mécanique tombera dans l'une ou l'autre.

**Fermeture contre petitesse.** C'est la tension que Cohn nomme lui-même (p. 77). Une story close et petite n'existe pas toujours : certains buts utilisateur exigent plusieurs écrans et plusieurs sessions. La règle du café (p. 82) tranche en faveur de la fermeture, mais elle est métaphorique. En pratique, la solution que le livre met en œuvre consiste à chercher une fermeture **plus fine** plutôt qu'à renoncer à la fermeture — c'est exactement ce que fait l'exemple du recruteur, où « gérer ses annonces » se résout en trois actes clos plus petits.

**Horizon contre fermeture.** Une story lointaine est large et imprécise (p. 78) ; une story fermée est précise sur son terme. Les deux règles ne s'appliquent donc pas au même moment : l'horizon gouverne le niveau de **détail**, la fermeture gouverne la **forme de la fin**. Un épic peut être fermé dans son énoncé (« une candidate peut déposer un CV ») tout en restant vague dans son contenu. La confusion entre les deux produit soit des épics infinis, soit des tranches trop fines.

**Client écrit contre développeur sait.** Le client écrit (p. 81), mais c'est le développeur qui sait ce qui est techniquement cohérent et ce qui se découpe. Le livre résout partiellement par l'atelier, mais laisse ouverte la question du backlog écrit par un client qui ne maîtrise pas les contraintes techniques. C'est la tension la plus fréquente en pratique et la moins traitée.

**Interface dehors contre story utile.** Interdire l'interface (p. 79) peut produire des stories invérifiables pour un utilisateur — « une candidate peut déposer un CV » sans dire par quel moyen. Le livre ne traite pas ce cas ; il parie que la conversation avec le client comble le vide, ce qui suppose un client disponible et une équipe qui pose les bonnes questions. Le pari est cohérent avec la thèse du livre, mais il n'est pas démontré.

## Chapitre 8 — Estimating User Stories (p. 87)

Le chapitre s'ouvre sur la question à laquelle tout projet se heurte : « When will you be done? » (p. 87). Cohn ne cherche pas la précision, il cherche une méthode qui supporte le changement. Six critères sont posés : pouvoir changer d'avis quand une information nouvelle arrive ; fonctionner aussi bien pour les épics que pour les petites stories ; ne pas consommer beaucoup de temps ; renseigner sur l'avancement et le travail restant ; tolérer l'imprécision ; et servir à planifier les releases. Toute la suite du chapitre est la démonstration que les story points satisfont ces six points à la fois.

### Les story points (p. 87-88)

Un story point n'a pas de définition universelle : chaque équipe le définit comme elle l'entend. Le livre donne trois exemples — une journée de travail idéale, sans réunion, sans courriel, sans téléphone ; une semaine idéale ; ou une mesure de la complexité de la story. Cette variété a conduit Joshua Kerievsky à proposer l'expression « Nebulous Units of Time », ou NUTs (p. 87).

La préférence de Cohn va à la journée idéale, pour deux raisons qu'il faut distinguer. La première est pratique : estimer en temps idéal évite de recalculer tous les obstacles de la vie réelle — la réunion du mardi, le dentiste du mercredi, les heures de courriel. La seconde est méthodologique : comme il faudra bien, un jour, convertir les points en temps pour répondre à la question initiale, partir d'une unité qui a un rapport lointain mais réel avec le temps rend la conversion plus simple que partir d'une unité entièrement nébuleuse.

### Estimer en équipe (p. 88)

« Story estimates need to be owned collectively by the team » (p. 88). La distinction avec la suite du livre est explicite : une story se décompose en tâches, et l'estimation d'une tâche appartient à celui qui l'exécutera ; l'estimation d'une story, elle, appartient à l'équipe. Deux raisons : on ne sait pas encore qui travaillera dessus, donc l'attribution ne peut pas être plus fine que « l'équipe » ; et une estimation produite par plusieurs personnes est probablement plus utile que celle d'un individu.

Conséquence pratique : une partie raisonnable de l'équipe doit participer. Au-delà de sept personnes, tout le monde n'est pas nécessaire, mais « generally the more developers involved the better » (p. 88). Le client participe pendant que les programmeurs estiment ; il répond aux questions, mais n'a pas le droit de donner son estimation personnelle ni de commenter une estimation qui lui déplaît.

### La procédure d'estimation (p. 88-90)

La méthode est dérivée du Wideband Delphi de Boehm (1981) : une estimation itérative, à l'image du développement itératif. Le déroulé, tel que le décrit le livre :

1. Réunir le client et les développeurs qui participeront, avec les cartes de stories et une pile de cartes vierges — même si les descriptions sont tenues électroniquement.
2. Distribuer une poignée de cartes vierges à chacun.
3. Le client tire une story au hasard et la lit aux développeurs. Les développeurs posent toutes les questions nécessaires ; le client répond au mieux, devine s'il ne sait pas, ou demande à différer l'estimation de cette story.
4. Chaque développeur écrit son estimation sur une carte **sans la montrer**.
5. Toutes les cartes sont retournées en même temps.

Un encadré, « Everything Takes Four Hours » (p. 89), fixe ce que l'estimation doit contenir. Emprunté à une série télévisée où un personnage soutient que tout, dans la vie, prend quatre heures — le trajet, l'activité, le repas, la discussion sur l'endroit où l'on aurait dû manger, le retour — il rappelle que les programmeurs doivent inclure tout ce qu'il faut pour terminer la story : tester le code, parler au client, éventuellement l'aider à planifier ou automatiser les tests d'acceptation. Omettre ces activités, c'est croire qu'acheter un canapé prend une heure.

C'est là que la divergence devient utile : « It is very likely at this point that the estimates will differ significantly. This is actually good news » (p. 89). Les estimations haute et basse doivent expliquer leur raisonnement — et le livre insiste sur le ton : il ne doit pas s'agir d'une attaque contre les personnes, mais d'une enquête sur ce qu'elles avaient en tête. L'exemple est concret : le haut estime qu'il faudra un objet mock de base de données et craint que l'algorithme de compression standard ne suffise pas ; le bas pensait stocker en XML et n'avait pas vu le problème de volume.

Suit une discussion de quelques minutes au plus, pendant laquelle le client clarifie les points, où l'on note une ou deux choses sur la carte, et où une story nouvelle peut apparaître. Puis deuxième tour de cartes. En général, les estimations convergent dès le deuxième tour ; sinon on recommence. Le livre note une observation contre-intuitive : les estimateurs extrêmes du second tour ne sont souvent pas ceux du premier, et il arrive que les positions s'inversent après la discussion.

Le critère d'arrêt n'est pas l'unanimité : « The point is reasonableness not absolute precision » (p. 90). Si quatre estimateurs disent 4, 4, 4 et 3, Cohn demande au dernier s'il est d'accord pour 4, et on s'arrête. Il concède qu'on pourrait discuter plus longtemps et tomber d'accord sur 3 ou 4, mais que le temps ainsi dépensé ne le vaut pas. En pratique, il faut rarement plus de trois tours.

Un détail de la procédure mérite d'être relevé, parce qu'il est souvent perdu dans les reprises : le client peut **demander à différer** l'estimation d'une story dont il ne connaît pas la réponse. Le livre prévoit explicitement ce cas — « she takes a guess or asks the team to defer estimating that story » (p. 89) — et le place au même niveau que la réponse approximative. Une story non estimable faute d'information n'est donc pas un échec de la réunion, c'est un signal : la story manque de conversation, et c'est la conversation qu'il faut programmer, pas l'estimation.

### Ce que la réunion produit en plus des nombres (p. 89-90)

La description de la réunion fait apparaître trois productions qui ne sont pas des estimations, et qui sont probablement plus importantes qu'elles.

D'abord des **notes sur la carte** : « A note or two may be jotted on the story card » (p. 90). Ce sont les éléments de compréhension qui ont émergé pendant la discussion — une contrainte technique, une question restée ouverte, une hypothèse. Le livre les fait écrire sur la carte elle-même, c'est-à-dire là où ils seront retrouvés au moment de l'implémentation.

Ensuite des **stories nouvelles** : « Perhaps a new story or two is written » (p. 90). La discussion révèle souvent qu'une partie du travail est indépendante et mérite sa propre carte. C'est une découpe qui se fait pendant l'estimation, ce qui confirme que les deux activités sont liées en pratique même si elles sont conceptuellement distinctes.

Enfin de la **clarification** : les questions du client, les réponses des développeurs, les désaccords sur le périmètre. On peut en déduire un critère de qualité pour une réunion d'estimation : une story qui en sort avec un nombre mais sans clarification n'a gagné qu'une apparence de traitement, et le nombre donne l'illusion que le sujet est réglé.

Cette section est aussi le lieu où le livre définit le rôle exact du client en estimation : il participe, il répond, il clarifie — et « she isn't allowed to contribute her personal estimates or editorialize when she hears an estimate she disapproves of » (p. 88). L'interdiction est double : ne pas estimer, et ne pas commenter une estimation qui déplaît. La seconde moitié est la plus difficile à tenir, parce qu'elle interdit la négociation implicite par le soupir.

### Trianguler (p. 90-91)

Une fois quelques estimations posées, il devient possible et nécessaire de **trianguler**, c'est-à-dire d'estimer une story par sa relation aux autres. Si une story vaut 4 points et une autre 2, l'équipe doit s'accorder sur le fait que la première fait environ deux fois la seconde ; et une story à 3 doit paraître plus grosse que la 2 sans atteindre la 4. Rien de tout cela n'est exact, mais la triangulation sert à un usage précis : vérifier que l'équipe ne dérive pas lentement dans sa définition du point.

Le dispositif matériel proposé est simple : épingler les cartes au mur par ordre de taille, tracer des colonnes verticales, étiqueter chaque colonne avec un nombre de points, et ranger chaque nouvelle story dans la bonne colonne, puis la comparer d'un coup d'œil à ses voisines pour voir si elle est « about the same ».

Le contre-exemple n'est pas une carte mais un comportement : estimer chaque story isolément, sans référence aux précédentes, et laisser le sens du point glisser d'itération en itération. C'est précisément la dérive que la triangulation détecte.

### Utiliser les story points (p. 91-92)

En fin d'itération, l'équipe additionne les points des stories terminées et s'en sert comme prévision pour les itérations suivantes de même durée. Ce nombre s'appelle la **velocity**. Une équipe qui termine 32 points en deux semaines estime faire 32 points la fois suivante.

Le livre démontre ensuite que l'exactitude des estimations importe peu, par un exemple chiffré : 300 points au total, une prévision de 30 points par itération, donc dix itérations ; en réalité 50 points à la première, donc six itérations. Faut-il retenir 50 ? Oui, à trois conditions (p. 91-92) : que rien d'inhabituel n'ait affecté la productivité (heures supplémentaires, renfort, etc.) ; que les estimations aient été produites de manière cohérente, ce qu'assure justement le processus d'équipe ; et que les stories de l'itération soient indépendantes, ce qui est le cas si elles ont été écrites comme le recommande le chapitre 2. Une itération composée uniquement de travail d'interface, par exemple, ne se généralise pas aux suivantes.

### Pourquoi cela marche, et le pair programming (p. 92-93)

L'argument théorique invoqué est le théorème central limite : la somme d'un certain nombre d'échantillons indépendants, quelle que soit leur distribution, est approximativement normale. Les estimations d'une équipe peuvent donc être biaisées vers le bas, vers le haut, ou réparties n'importe comment : une itération prise dans cet ensemble sera, elle, distribuée normalement, ce qui autorise à utiliser sa velocity mesurée pour prédire les suivantes.

Cohn assortit immédiatement la remarque de ses limites, et c'est important pour un usage sérieux : la velocity d'une itération n'est pas un prédicteur parfait. Une itération contenant une story de vingt points plutôt que vingt stories d'un point prédit moins bien. Et la velocity change quand l'équipe apprend une technologie, un domaine, ou s'habitue à de nouveaux membres.

Sur le pair programming, la position est nette : cela n'a aucun effet sur les estimations en points. L'exemple oppose deux équipes de deux développeurs. Sans binôme, en jours idéaux, deux stories de 3 points dans une itération d'une semaine donnent une velocity de 6. En binôme, avec des points définis en jours-binôme idéaux, les mêmes stories valent 2 points chacune et la velocity est de 4. « While represented by different numbers, the velocities in these two cases are the same » (p. 93). Le choix de l'unité se répercute sur la velocity, pas sur l'estimation ; il est donc libre, à condition d'être stable.

### La précision décroît avec la taille (p. 93)

Un problème propre aux points est qu'on ne peut pas toujours justifier les écarts. Discuter entre 2 et 3 points a un sens : c'est 50 % de travail en plus. Discuter entre 7 et 8 n'en a plus : l'écart est trop fin pour être perçu, et le débat suppose une précision que le procédé n'a pas. Le livre recommande alors de contraindre les estimations à des valeurs prédéfinies, et donne une suite possible — un demi, 1, 2, 3, 5, 8, 13, 20, 40, 80 — en expliquant son intérêt : elle reflète le fait que moins on sait de choses, plus l'objet est gros. Pour un épic, l'équipe choisit entre 40 et 80, elle ne s'interroge pas sur 79 ou 80.

Le contre-exemple est donc le chiffre précis sur un objet flou — le 7 contre 8, qui donne l'illusion d'une mesure.

### Rappels et responsabilités (p. 93-95)

Trois faits sont rappelés pour dissiper la confusion fréquente autour des points (p. 94). Les points d'une équipe ne sont pas ceux d'une autre : une story à 3 points ici peut valoir 5 ailleurs. Quand un épic est décomposé, la somme des estimations des stories qui le composent n'a pas besoin d'égaler l'estimation de l'épic. Et de même, quand une story est décomposée en tâches, la somme des tâches n'a pas besoin d'égaler l'estimation de la story.

Les responsabilités sont ensuite réparties explicitement. Côté développeurs (p. 94) : définir les points de façon pertinente et utilisable pour l'équipe, et s'y tenir ; donner des estimations honnêtes sans céder à la tentation ou à la pression de sous-estimer ; estimer en équipe ; produire des estimations cohérentes entre elles, c'est-à-dire que toutes les stories à 2 points se ressemblent. Côté client (p. 95) : participer aux réunions d'estimation, mais pour répondre aux questions et clarifier les stories, sans estimer soi-même.

### Pourquoi l'estimation n'est pas la découpe

Le chapitre ne consacre pas de section à cette confusion, mais il fournit tous les éléments pour la dissiper, et c'est le point le plus utile pour un agent.

Découper est une opération **qualitative** : on cherche une tranche qui traverse toutes les couches et qui s'achève sur un but atteint (chapitre 7). Estimer est une opération **quantitative relative** : on situe un objet déjà découpé par rapport à d'autres, sans changer sa nature. Les deux opérations se ressemblent parce qu'elles manipulent la taille, mais elles ne produisent pas la même chose.

Trois marqueurs du livre séparent nettement les deux. D'abord, la découpe change la valeur : les stories issues d'une découpe doivent chacune apporter quelque chose à l'utilisateur, sinon la découpe est fautive — c'est tout l'argument contre la séparation formulaire/base de données. Ensuite, l'estimation d'un ensemble n'est pas la somme des parties : Cohn le dit deux fois, pour les épics et pour les tâches (p. 94) ; si l'estimation n'est pas additive, elle ne peut pas servir à découper par soustraction. Enfin, la velocity absorbe l'erreur d'estimation mais pas une découpe fautive : une équipe qui surestime systématiquement reste prévisible, une équipe qui découpe par couches techniques livre des incréments invendables quel que soit le nombre de points.

Autrement dit, découper mal ne se corrige pas par une meilleure estimation ; estimer mal se corrige par la mesure de la velocity. Les deux disciplines sont indépendantes, et le chapitre 8 suppose le travail du chapitre 7 déjà fait.

## Repères de vocabulaire

Les termes que ces deux chapitres ajoutent à celui du livre, avec la page où ils sont introduits. Cette liste n'est pas un glossaire de tout l'ouvrage, seulement des notions utilisées ici.

- **Story de but (goal story)** — story de haut niveau formulée comme l'intention d'un rôle, utilisée comme point de départ pour générer des stories plus fines (p. 75).
- **Slice the cake** — découpe d'une grosse story en tranches qui contiennent un peu de chaque couche technique ; expression de Bill Wake (p. 76).
- **Story fermée (closed story)** — story qui s'achève sur l'atteinte d'un but signifiant, laissant l'utilisateur avec le sentiment d'avoir accompli quelque chose ; notion empruntée à Lauesen (p. 76).
- **Carte de contrainte (constraint card)** — carte marquée « Constraint » portant une exigence à obéir plutôt qu'à implémenter ; ni estimée, ni planifiée (p. 77-78).
- **Horizon d'implémentation** — distance entre une story et l'itération où elle sera faite, qui détermine son niveau de détail (p. 78).
- **Story point** — unité d'estimation propre à chaque équipe ; le livre privilégie la journée de travail idéale (p. 87).
- **NUT (Nebulous Unit of Time)** — nom humoristique proposé par Joshua Kerievsky pour désigner les story points, en raison de la variété de leurs définitions (p. 87).
- **Wideband Delphi** — procédure d'estimation itérative de Boehm (1981) dont dérive la méthode du chapitre (p. 88).
- **Triangulation** — estimation d'une story par comparaison avec des stories déjà estimées (p. 90).
- **Velocity** — nombre de story points qu'une équipe termine, ou prévoit de terminer, dans une itération (p. 91).
- **Estimation différée** — report de l'estimation d'une story que le client ne peut pas clarifier séance tenante (p. 89).

Deux faux amis à signaler pour un lecteur francophone. « Slice the cake » ne signifie pas « découper en petits morceaux » mais « découper en parts » : la métaphore est celle de la part qui contient toutes les couches, pas celle du morceau isolé. Et « closed story » ne signifie pas « story fermée au sens de périmètre figé » : c'est une story dont l'action s'achève, pas une story dont le contenu est verrouillé.

## Ce que le livre affirme sans le prouver

- **Le lien entre découpe en tranches et réduction du risque.** Cohn avance deux raisons — exercer chaque couche fait remonter tôt les problèmes, et une fonctionnalité partielle mais traversante est livrable — sans données de projet. C'est un raisonnement, pas une mesure. Le cas où la tranche fine coûte plus cher que la tranche technique (migrations répétées, refonte d'écran à chaque tranche) n'est pas discuté.
- **Le bénéfice cognitif des règles de forme.** Inclure le rôle « keeps the user in the forefront of the developer's mind » (p. 80-81), écrire au singulier rend les ambiguïtés visibles, la voix active est « easier to read » (p. 81). Aucune de ces affirmations n'est étayée ; elles sont plausibles et cohérentes entre elles, mais ce sont des intuitions d'auteur.
- **La supériorité de l'écriture par le client.** L'argument est logique — on ne priorise pas ce qu'on ne comprend pas — mais le livre ne traite pas les cas où le client n'a ni le temps ni la compétence d'écrire, fréquents en pratique. La concession sur l'aide des développeurs affaiblit d'ailleurs la règle sans la remplacer par un critère.
- **La supériorité de l'estimation en équipe.** « estimates derived by the team, rather than a single individual, are probably more useful » (p. 88) — le mot *probably* porte tout le poids. Aucune comparaison n'est fournie.
- **L'efficacité de la triangulation.** L'affirmation qu'elle empêche la dérive du sens du point est convaincante mais non mesurée ; le livre ne dit pas quelle dérive serait détectable ni à partir de quand.
- **Le recours au théorème central limite.** L'argument (p. 92) suppose des échantillons indépendants et de variance comparable ; Cohn le reconnaît partiellement en admettant qu'une grosse story isole dégrade la prédiction, mais il ne discute pas les distributions à queue lourde ni les dépendances entre stories d'une même itération.
- **Le caractère facultatif de la numérotation.** L'affirmation que numéroter ajoute une surcharge inutile est un jugement d'expérience ; la traçabilité, besoin réel dans certains contextes réglementés, est écartée en une phrase sans examen.
- **L'universalité des contraintes testables.** « Whenever possible (and it usually is) » (p. 78) est optimiste, et la question 7.4 sur « facile à utiliser » reste sans réponse dans ces pages.

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

**Ce qu'il peut conclure.** Le chapitre 7 fournit une grille de relecture utilisable telle quelle sur une carte existante, dans un ordre de vérification raisonnable : la story part-elle d'un but de rôle identifiable ; est-elle close, c'est-à-dire s'achève-t-elle sur un acte que l'utilisateur peut considérer comme terminé ; sa découpe, si elle est trop grosse, traverse-t-elle les couches au lieu de les séparer ; le rôle est-il nommé, au singulier, en voix active ; l'interface est-elle absente ou justifiée par l'ancienneté du projet ; la carte reste-t-elle un pense-bête plutôt qu'un document. Un agent peut aussi appliquer la règle d'horizon pour refuser de détailler une story lointaine, et la règle des contraintes pour sortir du backlog ce qui doit être obéi plutôt que livré.

Sur l'estimation, l'agent peut conclure que les points sont relatifs et non convertibles entre équipes, que l'estimation appartient à l'équipe et pas au rédacteur de la story, que la cohérence entre stories compte plus que l'exactitude d'une story isolée, et que l'incertitude doit être encodée dans l'échelle plutôt que dans des décimales.

**Ce qu'il ne peut pas conclure.** Le livre ne dit pas comment décider *quelle* tranche prendre quand plusieurs découpes traversent toutes les couches — par exemple par rôle, par type de données, ou par fréquence d'usage. Il ne donne pas de critère pour arbitrer entre fermeture et finesse quand les deux se contredisent, sinon l'image du café (p. 82), qui n'est pas un critère. Il ne dit rien des stories qui n'ont pas d'utilisateur identifiable — tâches techniques, migrations, obligations légales — sinon par les cartes de contrainte, qui ne sont ni estimées ni planifiées et laissent donc la question du travail correspondant entière. Il ne fournit pas de méthode de découpe pour un épic qui ne se laisse pas trancher par la valeur, et ne traite pas le cas où la tranche fine impose une dette d'architecture.

Enfin, un agent ne peut pas déduire de ces pages une règle de formatage automatique : Cohn propose le gabarit de Connextra comme une expérience (« You may want to experiment », p. 81), pas comme un standard. Présenter ce gabarit comme obligatoire serait un ajout, pas une lecture.

Une dernière limite, qui vaut pour tout le digest : les exemples sont tous issus d'un site d'offres d'emploi, domaine où les rôles sont nets et les buts stables. Rien dans le chapitre n'indique que la grille se transpose sans perte à des domaines où l'utilisateur est une organisation, un autre système, ou un rôle purement réglementaire.
