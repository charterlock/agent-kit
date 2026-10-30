# Construire la carte : préparation, mapping, mesures, révision

Ce fichier est le déroulé du livre (p. 77-108). Il suit l'ordre réel : deux séances, trois étapes de préparation, quatre étapes de mapping, puis le placement des mesures et la boucle de révision.

**Format de départ** (p. 77) :

- travailler **en groupe**, avec des personnes métier et techniques **senior** ; un groupe qui aborde le même problème sous des angles différents produit un meilleur résultat plus vite qu'une personne seule, et repart avec une compréhension partagée ;
- prévoir **deux séances** : la première pour définir l'objectif et les mesures, la seconde pour dessiner la carte ;
- un **objectif mesurable** est l'entrée obligatoire du mapping (p. 77).

## Préparation 1 — découvrir les vrais objectifs (p. 80-82)

Le constat : quelque chose dans la psychologie humaine fait proposer des **fonctionnalités comme solutions**. La plupart des projets démarrent par une liste de courses du sponsor ; l'objectif business reste « à l'arrière du cerveau » d'un senior (p. 80).

Cela condamne le projet pour deux raisons (p. 80) :

1. les sponsors ne sont pas experts techniques : leur solution n'est peut-être pas la meilleure (la moins chère, la plus rapide, la moins risquée), et sans objectif clair les experts ne peuvent pas proposer mieux ;
2. même si la solution initiale est la bonne, le paysage technique change assez vite pour que les hypothèses sous-jacentes cessent d'être valides pendant la mise en œuvre ; sans objectif clair, personne ne peut le voir.

**Déroulé** (p. 81) :

| Action | Détail |
|---|---|
| Lister les objectifs candidats | au tableau, pour les argumenter et les comparer |
| S'accorder sur le **nombre** d'objectifs du jalon | viser **un seul** objectif par jalon si possible |
| Partir des fonctionnalités si aucun objectif n'émerge | demander de quel comportement elles changeraient, puis pourquoi ce changement est important |
| Descendre jusqu'à l'argent | demander « pourquoi est-ce important ? » ou « en quoi est-ce utile ? » jusqu'à un gain, une économie ou une protection d'argent |

La descente jusqu'à l'argent est apparentée aux **5 Whys** du lean. Chris Matts formule le critère : arriver à quelque chose qui montre clairement comment **économiser, gagner ou protéger de l'argent** (p. 81).

## Préparation 2 — définir de bonnes mesures (p. 83-85)

Même quand un objectif est identifié (« augmenter le nombre de joueurs »), discuter de la façon de le mesurer ouvre une bonne conversation sur la viabilité et les priorités (p. 83). C'est là qu'on applique les cinq points de Gilb (voir `02-objectifs-et-mesures.md`) : échelle, mètre, référence, contrainte, cible.

**Ce que la discussion produit** :

- une livraison plus focalisée, parce qu'on peut comparer les objectifs entre eux ;
- un tri des objectifs : dans un atelier, 17 objectifs sur 20 ont été abandonnés après discussion des mesures — « ils n'étaient pas si importants » (p. 84) ;
- des actions de suivi pour ceux qui manquent de chiffres, ce qui justifie les deux séances espacées (p. 84).

Deux avertissements :

- **contester les cibles et les contraintes**, et vérifier que les cibles sont réalistes dans le délai (p. 84) ;
- **ne pas mesurer ce qui est facile** au lieu de ce qui est utile. Hubbard : les mesures de grande valeur ont beaucoup d'incertitude et un fort risque d'être fausses (p. 84).

Sur le vocabulaire : ne pas se bloquer sur les noms. « Break-even » parle mieux que « minimum » ou « contrainte » pour une performance financière, selon le domaine des participants (p. 85).

## Préparation 3 — planifier le premier jalon (p. 86-88)

Une fois la liste d'objectifs et de mesures obtenue, la scruter : tout appartient-il vraiment au jalon courant, ou peut-on reporter ? Il y a généralement **un objectif moteur** dans la liste ; le groupe métier doit s'accorder dessus.

**Techniques de choix** (p. 86) :

| Technique | Comment |
|---|---|
| Dot-voting | chaque personne reçoit un nombre de gommettes à placer sur les objectifs |
| Argent virtuel | des post-its valant par exemple 100 £, distribués aux décideurs, en nombre inférieur au nombre d'objectifs |
| Monopoly / faux billets | même principe avec de la monnaie de jeu |

**Une règle structurante : un objectif à la fois.** Les équipes capables de livrer itérativement devraient travailler sur un objectif par jalon. « Cinq jalons consécutifs dont chacun remplit un objectif business valent généralement mieux qu'un jalon qui en remplit cinq partiellement », parce que le paysage peut changer après l'atteinte d'un objectif clé (p. 86).

L'exemple du livre (p. 86-87) : un jalon qui visait à la fois 300 K → 1 M de joueurs et −40 % de coûts IT se scinde en deux :

| Jalon | Objectif | Critère de mesure |
|---|---|---|
| I | plus de joueurs | pas d'impact négatif sur la rétention ; +100 % de coûts IT autorisés si nécessaire |
| II | réduire les coûts IT | pas de dégât sur le nombre de joueurs ni la rétention |

Quand les jalons sont séparés, le second objectif devient un **critère de mesure** du premier.

Si attendre une hausse de 700 K utilisateurs avant de réduire les coûts est trop long ou trop risqué, on **renégocie les cibles** : premier jalon +100 K utilisateurs, puis réduction des coûts, puis retour à la croissance (p. 87).

**Le test de sortie de préparation** (p. 88) :

> « Si nous atteignons les cibles clés des métriques avec un périmètre complètement différent de celui prévu, avons-nous réussi ? »

Si la réponse est **non**, il faut revenir au début : les métriques ne sont pas les bonnes.

## Mapping 1 — dessiner l'ossature (p. 89-91)

Placer le **premier jalon** au centre, puis relier quelques **livrables de haut niveau** à l'objectif. Les personnes présentes ont déjà des idées de périmètre ; identifier les hypothèses derrière ces idées est le but de l'étape (p. 89).

**La rétro-ingénierie partielle de la liste de courses.** Si le groupe arrive avec une liste d'exigences, en prendre quelques éléments cruciaux et les cartographier. Ces listes résultent souvent de mois de planification et contiennent de bonnes idées : inutile de réinventer la roue. Mais beaucoup reposent sur des hypothèses fausses, que le mapping révèle vite. La rétro-ingénierie a aussi un **effet psychologique** : elle montre que l'on valorise les idées de ceux qui ont produit la liste (p. 89-90).

**Ne pas tout rétro-concevoir.** Quelques fonctionnalités clés suffisent à amorcer la discussion (p. 90).

**Les trois vérifications de cohérence** (p. 90) :

1. est-il réaliste que cette fonctionnalité contribue à cet impact ?
2. cet impact est-il valide pour cet acteur ?
3. cet impact contribuera-t-il vraiment à l'objectif ?

Adzic prévient : on est surpris du nombre de fois où la réponse est « non » à au moins une des trois après le premier essai.

**La phrase de contrôle** : « Quelqu'un peut nous aider à atteindre notre objectif en faisant quelque chose **différemment** » (p. 90). Elle force à nommer l'acteur, le comportement et l'écart avec aujourd'hui.

**Deux conseils de facilitation** : éviter les catégories génériques (« les gens », « les utilisateurs ») et qualifier (« les joueurs mobiles ») ; séparer un grand groupe en petits groupes et fusionner après 20 minutes en comparant les résultats (p. 90).

## Mapping 2 — chercher des alternatives (p. 92-94)

Une fois l'objectif et une structure en place, produire **le plus d'alternatives possible dans un temps limité**, en restant au niveau des acteurs et des impacts. C'est la phase divergente du design thinking (p. 92).

**Règles** :

- diverger puis fusionner : les groupes travaillent seuls et confrontent leurs résultats toutes les 20 minutes ;
- but : trouver une solution meilleure ou moins chère, un chemin plus court vers l'objectif ;
- **ne critiquer aucune idée** : on les jette sur la carte ;
- utiliser l'ossature existante comme source d'inspiration (p. 92).

**Les trois questions de divergence** (p. 92) :

1. que pourraient faire d'autre ces gens pour nous ?
2. qui d'autre peut aider ? comment ?
3. qui peut nous bloquer ?

**Une technique d'idéation** : une feuille quadrillée circule ; chacun remplit une case, puis passe la feuille à son voisin qui doit remplir la case suivante **sans répéter** une idée déjà écrite sur cette feuille. Les idées précédentes inspirent, l'interdiction de répéter force à chercher plus loin (p. 92-93). Des jeux collaboratifs (*Innovation Games*, *Gamestorming*) sont cités pour pousser plus loin (p. 93).

## Mapping 3 — identifier les priorités (p. 95-96)

C'est la phase convergente. Avec beaucoup d'options, il faut choisir. Adzic essaie de garder cette phase **informelle**, parce qu'une réponse naturelle émerge souvent de la discussion (p. 95).

**Les trois questions de convergence** (p. 95) :

1. quelles sont les obstructions cruciales, celles qui peuvent nous arrêter avant même de commencer ?
2. y a-t-il un impact à forte valeur et à portée de main (*low-hanging fruit*) ?
3. quelles sont les hypothèses clés à tester ?

Si aucune réponse naturelle n'émerge, dot-voting ou argent virtuel, avec **deux couleurs** : rouge pour critique, vert pour *low-hanging fruit* (p. 95).

**La règle qui compte** : ces trois questions portent sur les **activités et impacts métier**, pas sur les livrables ni le périmètre logiciel. On demande aux sponsors de prioriser les impacts, pas les livrables du niveau 3 et au-delà. Les utilisateurs métier pensent plus clairement à ce niveau, donc priorisent mieux (p. 95).

**Variante** : pour la conception produit plutôt que la gestion de projet, choisir **l'acteur** à satisfaire en premier (p. 96).

**Plus de structure, si nécessaire** : le modèle de Kano (via Cohn) classe les fonctionnalités en obligatoires, linéaires et excitantes ; le *purpose alignment* (Pixton) les classe en différenciantes, parité, partenaires et « on s'en fiche ». Le livre les cite sans les développer (p. 96).

## Mapping 4 — gagner ou apprendre (p. 97-99)

On développe le niveau 3 : les livrables. Dans un monde idéal, tout contribuerait directement à l'objectif ; cela suppose qu'on décide toujours juste, ce qui est une illusion. Parfois on ne sait pas d'avance si cela marchera (p. 97).

**L'expérimentation assumée** : dans les cas incertains, la seule approche est d'essayer. Une bonne intuition de senior peut suffire à justifier le travail. Un périmètre expérimental qui échoue mais fait découvrir les bonnes choses **valait la peine** — mais pas à n'importe quel prix (p. 97).

**Le budget d'apprentissage** : définir avec le groupe le coût ou la durée maximale des tâches visant à apprendre. Chez Adzic, « souvent entre un jour et une semaine » (p. 97).

**La règle de justification** : chaque livrable est soit justifié par une **hypothèse validée**, soit à l'intérieur du **budget d'apprentissage** (p. 97).

**Les cinq questions de l'étape** (p. 97-98) :

1. quel est le moyen le plus simple de soutenir cette activité ?
2. que pourrions-nous faire d'autre ?
3. si nous ne sommes pas sûrs de l'hypothèse, quel est le moyen le plus simple de la tester ?
4. pourrions-nous la tester **sans logiciel** ?
5. pourrions-nous commencer à gagner avec un processus partiellement manuel ?

Si l'on n'arrive pas à définir de petites expériences pour tester les hypothèses clés, le livre renvoie au *user story mapping* de Patton ou à la « hamburger method » pour trouver des tranches qui permettent de gagner ou d'apprendre plus tôt (p. 98).

**Le test de l'élément n° 1** (p. 99) :

> « Sommes-nous sûrs que l'hypothèse derrière notre élément n° 1 est correcte ? »

Si la réponse est **non**, il faut trouver un moyen de la tester **dans le budget d'apprentissage**.

## Placer les mesures dans la carte (p. 100-104)

Pour utiliser la carte comme roadmap, il faut réunir au même endroit l'objectif, les acteurs, les impacts, les livrables **et les métriques clés** (p. 100). Quatre techniques, avec leurs coûts :

| Technique | Avantage | Inconvénient | Page |
|---|---|---|---|
| Puces à côté ou dans le nœud | distingue clairement mesures, acteurs et impacts ; carte simple | peu de formatage possible dans les outils de mind-map ; certaines informations (où mesurer) sont omises | 100 |
| Reformuler le nœud | carte cohérente et claire ; fonctionne pour l'objectif et les impacts | le texte du nœud grossit ; seulement pour une ou deux mesures par nœud | 101 |
| Table de métriques séparée | beaucoup d'informations organisées sans compliquer la carte | l'image seule ne suffit plus à faciliter la discussion | 102 |
| Nœuds supplémentaires | toute l'information, organigramme des mesures possible, compatible avec tout outil | la carte devient confuse si la structure se complexifie, surtout pour les mesures d'impact | 103 |

Exemple de reformulation : « plus de joueurs » devient « entre 800 K et 1 M de joueurs sur 6 mois » (p. 101).

## Répéter : mesurer, réviser, arrêter (p. 105-108)

**Le piège que le livre nomme.** Une carte et des mesures donnent une grande focalisation, donc portent le même risque que les échecs « pilotés par les chiffres » que Scott décrit : un plan qui rétrécit l'attention sur un seul résultat a « un pouvoir extraordinaire d'augmenter les rendements », mais des angles morts sur tout ce qui sort de son champ de vision, en particulier les effets de long terme et les effets sur des tiers. Ces problèmes restent cachés jusqu'à ce qu'ils affectent les objectifs principaux — souvent trop tard (p. 105).

**La parade** : utiliser les cartes pour des plans **à moyen terme** (modules produit, jalons projet), et entre deux séances surveiller les impacts involontaires sur des tiers et les effets de long terme (p. 105-106).

**La boucle** (p. 106-107) :

1. les connexions de la carte sont des **hypothèses** ; elles peuvent être fausses ;
2. livrer quelques éléments, puis **mesurer** ;
3. un livrable qui ne produit pas de résultat pointe une hypothèse invalide ; une hypothèse validée justifie d'investir davantage dans la même branche ;
4. vérifier aussi **l'hypothèse de niveau supérieur** : si les invitations partent mais que les nouveaux joueurs n'arrivent pas au rythme attendu, toute l'idée de soutenir les invitations par plus de fonctionnalités est à remettre en question ;
5. traiter les échecs comme des **expériences ratées**, et envisager sérieusement de **retirer** du logiciel les fonctions qui ne répondent pas aux attentes.

**Cadences et seuils** : Tom Gilb conseille des itérations qui ne dépassent pas **2 % de l'investissement global** ; Eric Ries conseille des **réunions de pivot** régulières pour décider si l'on garde le cap ou si l'on change fondamentalement. Le groupe doit s'accorder **à l'avance** sur le moment où le progrès global sera mesuré (chaque semaine ou chaque mois), avec les intervalles de contrainte et de cible attendus (p. 106-107).

**Quand réviser la stratégie** (p. 107) :

- si la livraison n'atteint pas les cibles minimales, repenser la stratégie : changer les livrables d'un impact, ou travailler une autre zone de la carte ;
- chercher les effets de long terme, les acteurs hors scène ou les impacts sur des tiers qui manquent au plan ;
- après plusieurs échecs consécutifs, se demander si le plan est réaliste et s'il faut continuer à investir ;
- ne pas craindre de revoir les cibles et les mesures ; Hubbard conseille de penser les mesures itérativement et d'ajuster ce qu'on mesure selon les premiers résultats.

**Quand s'arrêter** : si l'objectif est atteint, **arrêter**. « Peu importe que tout le budget n'ait pas été dépensé — en fait, c'est même mieux » (p. 107). Quel que soit le logiciel réellement livré, on passe au jalon suivant et à une nouvelle séance de mapping avec les acteurs seniors.

**Cartes à deux niveaux** (p. 107-108) : les grandes organisations ou les équipes produit de long terme peuvent tenir deux niveaux — une carte de **vision** produit, dont les livrables deviennent des **jalons**, chacun avec sa propre carte de livraison à moyen terme. Cela permet de suivre les effets de long terme et de répartir le travail de plusieurs équipes en flux parallèles.

## Ce que ce fichier ne donne pas

- **Aucun ordre du jour minuté** : les seuls repères sont les fusions de groupes toutes les 20 minutes et le budget d'apprentissage.
- **Aucun modèle de carte imprimable** : la mise en forme est laissée à l'atelier.
- **Aucune règle de vote** au-delà des gommettes et de l'argent virtuel : le livre ne dit pas comment départager deux scores égaux.
- **Aucune technique de mesure** au-delà du choix des cinq points de Gilb.
