# Partie IV — Strategic design (p. 233-348)

Quand un modèle ne suffit plus, ce n'est pas de modélisation qu'il manque : c'est de **frontières**, de **priorités** et de **structure**. Les trois ne se substituent pas l'une à l'autre.

> « La plupart de ces décisions doivent être prises au niveau de l'équipe, voire négociées entre équipes. Ce sont les décisions où conception et politique se recoupent. » (p. 233)

**Le dilemme initial** : un modèle monolithique « spaghetti » devient ingérable (duplications subtiles, contradictions) ; un ensemble de petits sous-systèmes collés par des interfaces ad hoc n'a pas la puissance nécessaire et laisse la consistance se dégrader à chaque point d'intégration. La stratégie doit réduire l'interdépendance **sans** réduire l'interopérabilité.

---

## 1. BOUNDED CONTEXT (p. 238-241)

**Métaphore** : « Les cellules peuvent exister parce que leurs membranes définissent ce qui est dedans et dehors et déterminent ce qui peut passer » (p. 238).

**Définition** : « Le contexte d'un modèle est l'ensemble des conditions qui doivent s'appliquer pour pouvoir dire que les termes d'un modèle ont un sens spécifique » (p. 239). Ce peut être une partie du code, le travail d'une équipe, voire une séance de brainstorming.

**Therefore (p. 239)** :
> Définir explicitement le contexte dans lequel un modèle s'applique. Poser des frontières en termes d'**organisation des équipes**, d'**usage dans des parties de l'application**, et de **manifestations physiques** (bases de code, schémas de base de données). Garder le modèle strictement cohérent à l'intérieur ; ne pas se laisser distraire par ce qui est dehors.

**Double bénéfice** : à l'intérieur, clarté (on sait ce qui doit rester cohérent) ; à l'extérieur, liberté (les autres ne marchent plus dans une zone grise). Toute intégration transfrontalière implique de la traduction — qui devient **analysable explicitement**.

### BOUNDED CONTEXT ≠ MODULE (encadré p. 239)

C'est la confusion la plus fréquente. Quand on reconnaît deux modèles différents, on les met typiquement dans des MODULES séparés — « mais ce n'est qu'un mécanisme d'implémentation ». Le problème est **en amont** : reconnaître les différences et décider quoi en faire. De plus, les MODULES servent aussi à organiser l'**intérieur** d'un modèle, donc ils ne communiquent pas l'intention de séparer ; leurs espaces de noms peuvent même **masquer** une divergence accidentelle. « Les outils techniques peuvent nous aider à communiquer et à implémenter des questions conceptuelles, ils ne résolvent pas nos problèmes conceptuels. »

### L'exemple « Booking Context » (p. 239-240)

| Élément | Dedans / dehors | Raison |
|---|---|---|
| Application de booking | Dedans | Consommateur principal ; l'équipe contrôle le modèle |
| Schéma de base de données | Dedans | « Le schéma est piloté par le modèle » |
| Legacy de suivi de cargaison | Dehors | Le nouveau modèle s'en écarte par décision |
| Mécanisme de traduction | Dehors | « Il ne fait pas partie du BOUNDED CONTEXT ; il fait partie de la frontière elle-même » |
| Équipe « scheduling des voyages » | Dehors (litigieux) | Partage occasionnel d'objets, aucune systématique — « ils devraient cesser d'essayer de partager du code tant que rien n'a changé » |

### Les deux dégâts d'un modèle non borné (p. 240-241)

| Dégât | Description | Coût |
|---|---|---|
| **Concepts dupliqués** | Deux éléments représentent le même concept ; chaque changement doit être répercuté deux fois | Divergence des règles et des données ; deux façons d'apprendre la même chose |
| **Faux cognats** | Deux personnes emploient le même terme en croyant parler de la même chose | « Un peu moins fréquents, mais plus insidieusement nuisibles » |

Le signal précoce est **toujours une confusion de langage** — d'où le rôle central de l'UBIQUITOUS LANGUAGE dans le diagnostic.

---

## 2. CONTINUOUS INTEGRATION (p. 242-243)

**Problème** : dès qu'il y a plusieurs personnes dans un même contexte, « il y a une forte tendance du modèle à se fragmenter. Plus l'équipe est grande, plus le problème est grand, mais trois ou quatre personnes peuvent rencontrer de sérieux problèmes ». Trois mécanismes : mauvaise compréhension de l'intention d'autrui, duplication involontaire, duplication **par peur** de casser.

**Therefore (p. 243)** :
> Instaurer une fusion fréquente de tout le code et des artéfacts, avec des tests automatisés qui signalent la fragmentation. Exercer sans relâche l'UBIQUITOUS LANGUAGE pour forger une vue partagée du modèle **à mesure que les concepts évoluent dans la tête des différents acteurs**.

Deux niveaux, toujours : intégration des **concepts** et intégration de l'**implémentation**. Le second sans le premier produit un dépôt vert qui contient trois modèles.

**Critères** : build reproductible ; suites de tests automatisés ; limite basse à la durée de vie des changements non intégrés ; exercice constant du langage. Fréquence : au moins quotidienne, ajustée au rythme du changement — « à condition qu'aucun changement non intégré ne subsiste le temps qu'un autre travail incompatible se fasse ».

**Limite explicite** : « CONTINUOUS INTEGRATION n'est essentielle qu'***à l'intérieur*** d'un BOUNDED CONTEXT. Les questions impliquant les contextes voisins, y compris la traduction, n'ont pas à être traitées au même rythme. » Domaine d'application : tout contexte plus gros qu'une tâche à deux personnes.

---

## 3. CONTEXT MAP (p. 244-250)

**Problème** : un contexte isolé laisse des problèmes non résolus faute de vue globale. Les autres équipes ignorent les bornes, modifient sans le savoir, et « quand des connexions doivent être établies entre contextes différents, ils tendent à saigner l'un dans l'autre ».

**Therefore (p. 244)** :
> Identifier chaque modèle en jeu et définir son BOUNDED CONTEXT — **y compris les modèles implicites des sous-systèmes non orientés objet**. Nommer chaque contexte et faire de ces noms une partie de l'UBIQUITOUS LANGUAGE. Décrire les points de contact, en exposant explicitement la traduction et en soulignant tout partage. **Cartographier le terrain existant. Occuper-vous des transformations plus tard.**

**Règles de la carte** :
- Elle représente **toujours la situation telle qu'elle est** — « la vraie pratique des équipes, pas l'organisation idéale » (p. 272).
- Forme libre (diagramme, texte, discussion), mais **partagée et comprise par tous**.
- Ne pas forcer une relation dans un pattern : « si elles s'en approchent, vous pouvez utiliser le nom, mais ne forcez pas. […] Plus tard, vous pourrez migrer vers des relations plus standardisées » (p. 245).
- Face à un modèle totalement emmêlé et incohérent : « mettez un dragon sur la carte et finissez de tout décrire ». Réparer les contradictions flagrantes seulement, sans réorganisation massive.
- **« Ne changez pas la carte avant que le changement dans la réalité ne soit fait »** (p. 245).
- Tester les points de contact : c'est le système d'alerte précoce, « particulièrement rassurant dans les cas où vous dépendez des détails d'un modèle que vous ne contrôlez pas » (p. 249).

**Test du vocabulaire** : ne pas dire « le truc de l'équipe de George change, donc on va devoir changer notre truc qui lui parle », mais « le modèle Transport Network change, donc on va devoir changer le traducteur du contexte Booking » (p. 250).

---

## 4. Les relations entre contextes (p. 250-265)

Les patterns « remplissent une double fonction : fournir des cibles pour organiser le travail de développement, et fournir un vocabulaire pour décrire l'organisation existante » (p. 250). Trois variables les ordonnent : **le contrôle sur l'autre modèle**, **le niveau et le type de coopération entre équipes**, **le degré d'intégration fonctionnelle et de données**.

### SHARED KERNEL (p. 251)

**Therefore** : désigner un sous-ensemble du modèle que les deux équipes acceptent de partager, avec son code ou son schéma. Ce qui est partagé **a un statut spécial** et ne se change pas sans consultation. Intégrer fréquemment, mais un peu moins que le rythme de CONTINUOUS INTEGRATION interne ; exécuter **les tests des deux équipes**.

**Coûts** : le KERNEL ne se change pas librement ; toute décision implique consultation ; les suites de tests doivent être intégrées. **Contre-indication nette** : « SHARED KERNEL est difficile dans un cas où des technologies d'implémentation différentes sont utilisées » (p. 253). Bénéfice : « certains des avantages de CONTINUOUS INTEGRATION tout en retenant certains des avantages de SEPARATE WAYS » (p. 274).

### CUSTOMER/SUPPLIER DEVELOPMENT TEAMS (p. 252-254)

**Situation** : dépendance à sens unique (amont → aval), communautés d'utilisateurs très différentes, outils possiblement incompatibles.

**Therefore** : établir une relation **client/fournisseur** claire. En planification, l'aval joue le client. Négocier et **budgéter** les tâches qui répondent à ses besoins. Développer conjointement des **tests d'acceptation automatisés**, et les ajouter à la suite de l'amont, exécutés dans son intégration continue — « cela libérera l'amont de la peur des effets de bord en aval ».

Deux éléments cruciaux (p. 253) : la relation doit être **réellement** client/fournisseur (pas un client mendiant) ; et la suite de tests partagée. « Dans une course de relais, le coureur de tête ne peut pas regarder sans cesse derrière lui. »

**Condition de succès** : même management (objectifs partagés) ou rôles client/fournisseur réels entre entreprises. Constat d'Evans : cela marchait « à peu près aussi bien que la relation personnelle des deux chefs de projet ».

### CONFORMIST (p. 255-256)

**Situation** : relation amont/aval **non dirigée depuis la même source**. Le pattern coopératif ne marchera pas, et « l'appliquer naïvement mettra l'équipe aval dans l'embarras ». « Quelle qu'en soit la raison, la réalité est que l'aval est seul. »

**Therefore** : « Éliminez la complexité de la traduction en **adhérant servilement** au modèle de l'équipe amont. »

**Coûts, énoncés sans détour** : le modèle ne sera pas idéal, le style des concepteurs aval est bridé, la dépendance s'approfondit, l'application est limitée aux capacités du modèle amont « plus des enrichissements purement additifs ». « C'est très peu attrayant émotionnellement, ce qui explique qu'on le choisisse moins souvent qu'on ne le devrait. »

**Nuance du composant du commerce (encadré p. 256)** : avec un composant à **grande** interface et une intégration significative, suivre le modèle implicite du composant est souvent la seule unification possible — « sinon, vous devriez questionner la valeur du composant ». Petite interface → la traduction reste viable.

**Distinction avec SHARED KERNEL** : même forme de recouvrement, mais la différence est **dans le processus de décision** : SHARED KERNEL est une collaboration étroite ; CONFORMIST traite avec une équipe **qui ne souhaite pas collaborer**.

### ANTICORRUPTION LAYER (p. 257-260)

**Problème** : intégration à du legacy ou à des tiers porteurs de leurs propres modèles, sans contrôle ni communication suffisants. « Quand l'autre côté de la frontière commence à fuir à travers, la couche de traduction peut prendre une tonalité défensive. » Une grande interface peut « submerger l'intention du nouveau modèle ».

**Diagnostic technique précis, souvent raté** : le piège est de croire que ce qui circule entre systèmes est de la donnée primitive au sens identique des deux côtés. « C'est généralement faux. Des différences subtiles mais importantes de sens naissent de la façon dont les données sont associées dans chaque système. » Et faire fonctionner l'interface à bas niveau « retire à l'autre système le pouvoir de son modèle pour expliquer les données et contraindre leurs valeurs et relations, tout en chargeant le nouveau système du fardeau d'interpréter des données primitives qui ne sont pas dans les termes de son propre modèle » (p. 257).

**Therefore (p. 258)** :
> Créer une couche d'isolation qui fournit aux clients la fonctionnalité **dans les termes de leur propre modèle**. La couche parle à l'autre système via son interface existante, en exigeant peu ou pas de modification. En interne, elle traduit dans les deux directions.

**Ce que l'ACL n'est pas** : un mécanisme de transport de messages. C'est « un mécanisme qui traduit des objets et des actions conceptuels d'un modèle et d'un protocole vers un autre ».

**Composition interne** :
- une **FAÇADE** pour l'interface legacy volumineuse — écrite strictement selon le modèle de l'autre système, sinon « on finit par créer encore un autre modèle qui n'appartient ni à l'autre système ni à votre propre BOUNDED CONTEXT » ;
- un **ADAPTER** par SERVICE ;
- un **traducteur** séparé, léger, sans état : « le travail de l'adapter est de savoir comment faire une requête ; la conversion effective des objets conceptuels est une tâche complexe distincte ».

**Peut être bidirectionnelle** ; le placement des liens de communication est une décision de déploiement sans portée conceptuelle. Si les exigences d'intégration sont massives, rapprocher le modèle du système externe est possible — « faites-le très prudemment » ; si cela semble la solution naturelle pour une grande partie du problème, envisager CONFORMIST.

**La parabole de la Grande Muraille (p. 260)** : la Muraille permit un commerce régulé et définit une frontière culturelle pendant deux millénaires, « mais sa construction fut immensément coûteuse et ruina au moins une dynastie ». « Le bénéfice des stratégies d'isolation doit être mis en balance avec leur coût. »

### SEPARATE WAYS (p. 261-262)

**Postulat** : « Nous devons être impitoyables quand il s'agit de définir les exigences. […] L'intégration est toujours chère, et parfois le bénéfice est faible. »

**Test opérationnel — les trois « aucun »** :
1. aucun appel de fonctionnalité entre les deux parties ;
2. aucune interaction entre objets touchés par les deux ;
3. aucun partage de données pendant l'opération.

Alors l'intégration, même par traduction, peut être inutile. « Ce n'est pas parce que des fonctionnalités sont liées dans un cas d'utilisation qu'elles doivent être intégrées. »

**Conséquence** : on ferme des options. « Il est difficile de fusionner des modèles qui se sont développés dans un isolement complet » ; si l'intégration devient nécessaire, les couches de traduction seront complexes.

### OPEN HOST SERVICE (p. 263)

**Situation** : le sous-système est en forte demande ; personnaliser un traducteur pour chacun encombre l'équipe, et « l'équipe peut faire la même chose encore et encore ».

**Therefore** : définir un **protocole** qui donne accès au sous-système comme un ensemble de SERVICES, l'ouvrir à tous ceux qui doivent s'intégrer, l'enrichir pour les besoins communs — et traiter par un traducteur one-off les besoins idiosyncratiques d'une seule équipe, « afin que le protocole reste simple et cohérent ».

**Conditions** : la ressource doit se décrire comme un ensemble **cohérent** de SERVICES, et il faut un **nombre significatif** d'intégrations. « Dans ces circonstances, cela peut faire la différence entre un mode maintenance et un développement qui continue. »

**Conséquence** : les autres sous-systèmes sont **couplés au modèle de l'hôte** et contraints d'apprendre son dialecte — d'où PUBLISHED LANGUAGE.

### PUBLISHED LANGUAGE (p. 264-265)

**Problème** : utiliser le modèle d'un des acteurs comme langue d'échange « le gèle essentiellement ». Pour l'échange inter-entreprises, il n'est ni réaliste ni souhaitable qu'un acteur adopte le modèle de l'autre.

**Therefore** : « Utilisez un langage partagé, bien documenté, capable d'exprimer l'information de domaine nécessaire, comme medium commun de communication, en traduisant selon les besoins vers et depuis ce langage. »

« Publier » signifie simplement : aisément disponible, suffisamment documenté pour que des interprétations indépendantes soient compatibles.

**Le langage n'a pas toujours à être créé** : l'exemple du sous-ensemble de l'interface DB2 — « très complexe, mais étroitement spécifié et minutieusement documenté ». La complexité est neutralisée par le petit sous-ensemble, la documentation consiste à nommer ce sous-ensemble, et l'application sait déjà parler DB2. Contre-exemple du même projet : utiliser les abstractions de persistance d'objets comme interface « a enfoncé plus profondément leur modèle de persistance, rendant le refactoring beaucoup plus difficile ».

**Effet de réseau** : CML (Chemical Markup Language), XML pour les structures chimiques — les outils deviennent rentables parce qu'ils servent tous les producteurs. Double avantage d'XML comme méta-langage publié : courbe d'apprentissage courte, parseurs du commerce, documentation abondante.

### Unifying an Elephant (p. 266-268) — ce que l'intégration profonde coûte

Les aveugles de Saxe : « chacun en partie raison, et tous dans l'erreur ». Thèse : avec intégration, « ils n'ont pas réellement besoin de s'accorder sur ce qu'est un éléphant, mais ils tireront beaucoup de valeur du simple fait de reconnaître qu'ils ne sont pas d'accord ».

**Le point décisif** : « **Unifier plusieurs modèles signifie presque toujours créer un nouveau modèle** » (p. 267). Aucun des participants n'abandonnera son modèle — « celui qui a touché la queue sait que l'éléphant n'est pas comme un arbre ».

**Règle du minimalisme (p. 268)** : « Une trompe d'éléphant est à la fois plus et moins qu'un serpent, mais le "moins" est probablement plus important que le "plus". Mieux vaut manquer la capacité de cracher de l'eau que d'avoir une fonctionnalité incorrecte de crocs venimeux. »

**Conclusion réaliste** : « Une intégration profonde entre BOUNDED CONTEXTS différents est impraticable. La traduction est limitée aux parties d'un modèle qui peuvent être rigoureusement énoncées dans les termes de l'autre. »

### Table de décision

| Situation | Pattern | Critère décisif | Coût assumé |
|---|---|---|---|
| Une équipe < 10, fonctionnalités très interdépendantes, contrôle de tout | **Un contexte unique** + CONTINUOUS INTEGRATION | Flux utilisateur plus fluide dans un modèle unifié | Coordination totale ; modèle plus abstrait si le périmètre grandit |
| Deux équipes partagent une partie, coordination étroite | **SHARED KERNEL** | Sous-ensemble commun identifié ; technologies compatibles | Statut spécial du noyau, consultation, tests croisés, intégration infra-quotidienne |
| Dépendance à sens unique + management commun + besoin d'engagements | **CUSTOMER/SUPPLIER** | Objectifs partagés possibles ; planification et budget | Négociation, tests d'acceptation côté amont, disponibilité de l'aval |
| Dépendance à sens unique, amont sans motivation, design raisonnable | **CONFORMIST** | Pas de direction commune ; interface large | Modèle non idéal, dépendance approfondie, extensions additives seulement |
| Dépendance à sens unique, design amont difficile ou paradigme inutilisable | **ANTICORRUPTION LAYER** | Grand écart conceptuel ; intégration indispensable | Couche complexe à part entière ; risque de « Grande Muraille » |
| Aucun appel, aucune interaction, aucun partage de données | **SEPARATE WAYS** | Les trois « aucun » (p. 261) | Fermeture d'options ; fusion ultérieure très difficile |
| Sous-système en forte demande, décrit en SERVICES, nombreuses intégrations | **OPEN HOST SERVICE** | Cohérence en SERVICES + nombre d'intégrations | Protocole difficile à concevoir ; couplage des autres à l'hôte |
| Échanges multipartites, besoin de stabilité du medium | **PUBLISHED LANGUAGE** | Standard existant à évaluer d'abord | Le langage doit être stable, donc distinct du modèle de l'hôte |

---

## 5. Transformations (p. 273-278)

« En général, **séparer** des contextes est assez facile, mais les **fusionner** ou changer leurs relations peut être difficile. » Ces transformations sont « bien trop grosses pour un seul refactoring, voire une seule itération ».

### SEPARATE WAYS → SHARED KERNEL

Motifs : surcharge de traduction trop élevée, duplication trop évidente. Même si le but est un contexte unique, **commencer par un SHARED KERNEL**.

1. Évaluer : chaque contexte est-il **déjà** unifié en interne ?
2. Mettre en place le processus **avant** d'écrire du code partagé — partage du code, conventions de nommage, intégration hebdomadaire, suite de tests obligatoire. « La suite sera vide, donc elle devrait passer facilement ! »
3. Choisir un **petit** sous-domaine, dupliqué, **hors du CORE DOMAIN**, simple ou non critique : c'est le processus qu'on installe, pas le modèle.
4. Groupe de 2 à 4 développeurs des deux équipes : synonymes, termes non traduits, tests de base.
5. Une équipe implémente ; en cas de problème de modèle, on reconvoque le groupe.
6. Chaque équipe intègre le KERNEL.
7. Supprimer les traductions devenues inutiles.

Puis répéter, en abordant des sous-domaines plus complexes. Deux approches de fusion : retenir un modèle et refactorer l'autre, ou **trouver un nouveau modèle, présumément plus profond**. Pour les parties portant le jargon de communautés différentes, différer « sauf si une percée vers un modèle profond a eu lieu ».

**Alternative souvent préférable** : **transférer la responsabilité** des sous-domaines communs d'un contexte à l'autre, en refactorant les applications pour appeler le modèle favorisé, sans intégration permanente.

### SHARED KERNEL → CONTINUOUS INTEGRATION

« Ce n'est pas seulement une question de résoudre les différences de modèle. Vous allez changer les structures d'équipe et, en fin de compte, le langage que les gens parlent. »

1. Intégration continue solide **séparément** dans chaque équipe ; harmoniser les procédures.
2. Faire circuler les membres : un pool de gens qui comprennent les deux modèles.
3. Clarifier la distillation de chaque modèle.
4. Fusionner le core domain dans le KERNEL, par itérations, avec couches de traduction temporaires. « Une fois dans le core domain, il vaut mieux aller assez vite. C'est une phase à forte surcharge, pleine d'erreurs, à raccourcir autant que possible […] Mais ne mordez pas plus que vous ne pouvez mâcher. »
5. Augmenter la fréquence jusqu'à l'intégration continue.
6. Quand le KERNEL couvre presque tout : une grande équipe, ou deux petites partageant une base intégrée en continu.

### Retirer un système legacy

À chaque itération : identifier une fonctionnalité du legacy ajoutable **en une seule itération** ; identifier les ajouts nécessaires dans l'ACL ; implémenter ; déployer. Après mise en production : retirer les parties inutiles de l'ACL ; exciser les modules morts.

Note contre-intuitive : « Ironiquement, mieux le système legacy est conçu, plus il sera facile de le retirer. Mais un logiciel mal conçu est difficile à démanteler petit à petit » (p. 277).

### Formaliser OPEN HOST SERVICE / PUBLISHED LANGUAGE

1. Si un standard de l'industrie existe, l'évaluer et l'utiliser.
2. Sinon, affiner la distillation du modèle hôte.
3. Utiliser le CORE DOMAIN distillé comme base du langage d'échange, avec un paradigme standard (XML) si possible.
4. Publier le langage. 5. Publier l'architecture si elle change. 6. Construire les couches de traduction. 7. Basculer.

**Règle finale (p. 278)** : « **N'assimilez pas le langage d'échange et le modèle de l'hôte.** Les garder proches réduit la surcharge de traduction […] Mais réservez-vous le droit de renforcer la couche de traduction et de diverger si le compromis coût/bénéfice le favorise. »

---

## 6. Distillation — trouver et isoler le cœur (p. 279-306)

**Définition** : « La distillation est le processus de séparation des composants d'un mélange pour en extraire l'essence sous une forme qui la rend plus précieuse et plus utile » (p. 279). Quatre équations de Maxwell expriment tout l'électromagnétisme : c'est la référence du niveau de compression visé.

**Cinq bénéfices** (p. 279) : saisir la conception d'ensemble ; faciliter la communication autour d'un modèle central de taille gérable ; guider le refactoring ; concentrer l'effort sur la valeur ; guider l'externalisation et les affectations.

**Une échelle d'engagements croissants** (p. 284), à lire comme un ordre de priorité à coût croissant :

| Étape | Pattern | Coût |
|---|---|---|
| 1 | DOMAIN VISION STATEMENT | Une page, aucun code |
| 2 | HIGHLIGHTED CORE | Marquage, peu ou pas de refactoring |
| 3 | GENERIC SUBDOMAINS | Extraction de packages |
| 4 | SEGREGATED CORE | Refactoring étendu, décision collective |
| 5 | COHESIVE MECHANISMS | Deep modeling |
| 6 | ABSTRACT CORE | Réorganisation et refactoring étendus |

« Un couteau s'aiguise à mesure qu'on en affine le fil » (p. 284).

**Trois arbitrages immédiats** : investir sur le cœur et garder le reste **aussi générique que possible** ; si quelque chose doit rester secret, c'est le cœur — « il n'y a aucune raison de gaspiller de l'effort à dissimuler le reste » ; en cas de conflit de temps, **choisir d'abord le refactoring qui affecte le plus le CORE DOMAIN**.

### CORE DOMAIN (p. 281-282)

Deux risques distincts :

1. **Le coût de l'incompréhensibilité** : un système difficile à comprendre est difficile à changer ; un développeur hors de sa zone se perd ; d'où spécialisation forcée, cloisonnement, transfert de connaissance réduit, duplication, complexité.
2. **La perte du tableau d'ensemble** : « La dure réalité est que toutes les parties de la conception ne seront pas raffinées à égalité. Il faut fixer des priorités. » Les développeurs très qualifiés « tendent à graviter vers l'infrastructure technique ou vers des problèmes de domaine proprement définissables sans connaissance métier spécialisée. Ces parties semblent intéressantes aux informaticiens, […] et font de meilleurs éléments de CV. » Le noyau — « cette partie du modèle qui différencie réellement l'application » — se retrouve confié à des développeurs moins expérimentés, et l'application « ne fait jamais rien de convaincant pour les utilisateurs ».

**Le cas vécu (p. 281-282)** est l'avertissement le plus concret du livre : les meilleurs talents sur des couches de mapping et des interfaces de messagerie ; un développeur brillant livre un système de commentaires élégant mais **périphérique** ; pendant ce temps, « un développeur incompétent transformait le module "loan", critique pour la mission, en un enchevêtrement incompréhensible dont le projet ne s'est presque pas remis ».

**Therefore (p. 282)** :
> Faire réduire le modèle. Trouver le CORE DOMAIN et fournir un moyen de le distinguer de la masse du modèle et du code de support. Mettre en relief les concepts les plus précieux et les plus spécialisés. **Rendre le CORE petit.** Y affecter les meilleurs talents, et recruter en conséquence. Y dépenser l'effort pour un modèle profond et un design souple. Justifier tout investissement ailleurs par la façon dont il soutient le cœur distillé. Garder le reste aussi générique que possible, avec des composants du commerce quand c'est approprié.

**Choisir le cœur dépend du point de vue** : un modèle de monnaie générique suffit à la plupart des applications ; une application de trading de devises le considérera comme cœur. « Le CORE DOMAIN d'une application est le composant générique de support d'une autre application. » Et l'identification évolue : « les objets qui semblaient évidemment centraux au départ peuvent se révéler avoir des rôles de support ».

### GENERIC SUBDOMAINS (p. 285-289)

**Therefore (p. 285)** :
> Identifier les sous-domaines cohésifs qui **ne sont pas la motivation du projet**. Les factoriser en modèles généraux qui **ne portent aucune trace de vos spécialités**, dans des packages séparés. Envisager des solutions sur étagère ou des modèles publiés. Une fois séparés, leur donner une priorité inférieure et **éviter d'y affecter vos développeurs du cœur**.

**Quatre critères** : cohésif ; non motivateur ; reconnaissable comme un concept dont « une grande variété d'entreprises » aurait besoin ; **exprimable sans trace de votre métier** (le plus souvent raté).

**Les quatre options, avec leurs coûts** :

| Option | Plus | Moins |
|---|---|---|
| **Sur étagère** | Moins de code, maintenance externalisée, souvent plus mature | Évaluation coûteuse ; « vous ne pouvez pas compter sur sa correction et sa stabilité » ; intégration difficile, parfois un contexte distinct |
| **Modèle publié** | Mûr, « reflète les intuitions de nombreuses personnes », documentation de qualité | Ajustement imparfait, sur-ingénierie possible |
| **Externaliser** | L'équipe cœur reste sur le cœur ; « force un design orienté interface » | Temps de spécification ; surcoût de réinternalisation ; qualité variable |
| **Interne** | Intégration facile, « exactement ce que vous voulez et rien de plus » | Maintenance et formation durables ; « il est facile de sous-estimer le temps et le coût » |

**« Generic doesn't mean reusable » (p. 289)** : chercher la réutilisabilité irait **contre** la motivation de la distillation — investir le moins possible dans le support. La réutilisation qui compte est souvent celle du **modèle**, pas du code. Et la discipline inverse est stricte : introduire des éléments métier dans un générique a deux coûts — l'extension future devient une reconstruction, et surtout « ces modèles spécialisés sont encore plus précieux que les génériques ».

**Les deux fuseaux horaires (p. 287-288)** — test de décision :
- **Projet A** (fret maritime) : besoin **établi**, cœur mature, itérations réelles, aucune solution sur étagère → construction interne par un contractuel temporaire adaptant une base BSD. Succès.
- **Projet B** (assurance) : pas d'itération, exigences inconnues, un junior brillant et un senior construisent un modèle « assez flexible pour tout ». Code jamais validé par l'usage ; projet échoué. Stocker l'heure locale étiquetée du fuseau aurait suffi.

Dans les deux cas, la **séparation nette** du modèle de fuseaux et du cœur est réussie : un modèle de fuseaux spécifique au métier aurait couplé les deux.

**Project Risk Management (p. 289)** : la tentation est de bâtir le premier système bout-en-bout sur un sous-domaine de support, plus facile. « Cela peut défaire l'objectif de gestion du risque. » Therefore : « sauf lorsque l'équipe a des compétences prouvées et que le domaine est très familier, le système de première coupe doit porter sur une partie du CORE DOMAIN, même simple ».

### DOMAIN VISION STATEMENT (p. 290-291)

Document d'**une page**, non un artefact de code.

**Therefore** : écrire une description courte du CORE DOMAIN et de sa **proposition de valeur**. Ignorer ce qui ne distingue pas ce modèle des autres. Montrer comment il sert et équilibre des intérêts divers. Rester étroit. Écrire tôt, réviser souvent.

**Ce qui est dedans / dehors** — la règle implicite : le document parle du **modèle et de sa valeur distinctive** ; l'infrastructure, l'UI et les SLA n'y ont pas leur place, même s'ils sont importants. (Exemple : dans, les priorités passagers et les politiques de réservation ; dehors, l'UI, l'accès web, le logo animé, la confirmation en 5 secondes.)

### HIGHLIGHTED CORE (p. 292-294)

**Problème** : la vision statement reste vague. Chaque développeur doit filtrer mentalement le modèle en permanence ; ce tamisage « ne garantit ni convergence entre deux personnes ni constance chez la même personne d'un jour à l'autre ». Et le refactoring structurel lourd est difficile « sans la vue même qui nous manque » — d'où une solution légère.

**Therefore (p. 293)** : signaler les éléments du CORE DOMAIN **à l'intérieur du dépôt principal du modèle**. « Faites en sorte qu'il soit sans effort pour un développeur de savoir ce qui est dans le cœur ou en dehors. »

Trois techniques :
1. **Distillation Document** — 3 à 7 pages aérées : les éléments conceptuels essentiels et leurs interactions principales. Ce n'est pas un document de design complet, c'est un **point d'entrée**. Trois risques : ne pas être maintenu, ne pas être lu, multiplier les sources d'information — « défaire le but même de couper à travers la complexité ». Remède : minimalisme absolu, focalisation sur les abstractions centrales (plus stables, donc le document vieillit mieux). Doit être compréhensible par les membres **non techniques**.
2. **Flagged Core** — le récit du « domain model » de 200 pages acheté à un consortium : identifier à la main la poignée de sections essentielles et fournir une navigation. « Deux livres de papier recyclable transformés en actif métier par quelques onglets et un surligneur jaune. » Le support n'importe pas (stéréotype UML, Javadoc, IDE) : « tant qu'un développeur peut voir sans effort ce qui est dans le CORE DOMAIN ».
3. **Distillation Document as Process Tool** — la contribution la plus utile en trunk-based. « Les changements au CORE DOMAIN doivent avoir un grand effet. Les changements à des éléments génériques largement utilisés peuvent exiger la mise à jour de beaucoup de code, mais ne devraient pas créer le décalage conceptuel que créent les changements de cœur. » D'où la règle de gouvernance :
   - la modification n'exige aucune mise à jour du document → **autonomie complète** ;
   - elle l'exige (éléments ou relations du cœur, ou déplacement des frontières) → **consultation**, puis **notification immédiate de tous** et nouvelle version du document.

### COHESIVE MECHANISMS (p. 295-297)

**Problème** : l'encapsulation classique a des limites — « le "quoi" conceptuel est submergé par le "comment" mécaniste » ; une prolifération de méthodes qui résolvent le problème obscurcit celles qui l'expriment. Cette prolifération « est généralement le symptôme d'un problème dans le modèle ». Mais parfois l'éclairage révèle qu'**une partie du mécanisme est elle-même conceptuellement cohérente**.

**Therefore (p. 295)** :
> Partitionner un mécanisme conceptuellement cohésif en un **framework léger** séparé. Surveiller particulièrement les **formalismes** ou les catégories d'algorithmes bien documentées. Exposer ses capacités avec une INTENTION-REVEALING INTERFACE. Les autres éléments du domaine délèguent alors les subtilités du « comment ».

**Mise en garde** : « nous ne parlons pas d'une sorte de "calculateur" fourre-tout ». Le mécanisme doit être **étroitement focalisé sur le calcul**.

**Critère** : chercher un formalisme étudié et documenté ; vérifier que le mécanisme **résout** ce qu'un modèle expressif **énonce**. Bénéfice : « reconnaître un formalisme déplace une partie de la complexité du design vers un ensemble étudié de concepts ».

**Exemple (p. 295-296)** : l'organigramme. Le modèle répond à « qui a l'autorité d'approuver ceci ? » ; la complexité réelle est la **traversée** d'un arbre. Le formalisme est le graphe. On implémente un petit sous-ensemble suffisant, pas « un graphe pleinement général ». Deux coûts évités : coupler le modèle à une méthode de résolution particulière, et encombrer le modèle d'organisation. Gain : style déclaratif, code de manipulation isolé, prouvé, testable.

**Différence avec GENERIC SUBDOMAIN (p. 296)** — formule à retenir :
> « Un modèle expressif propose ; un COHESIVE MECHANISM dispose. »

Le GENERIC SUBDOMAIN est fondé sur un **modèle expressif** du métier, « juste moins central, moins important, moins spécialisé ». Le mécanisme **ne représente pas le métier** : il résout un problème de calcul posé par les modules expressifs.

**Quand le mécanisme appartient au cœur** : exception rare — algorithmes très spécialisés et propriétaires (ordonnancement logistique, notation du risque « gardés si étroitement que même la plupart des développeurs du cœur n'étaient pas autorisés à les voir »). La décision reste coût-bénéfice.

**Full Circle (p. 297)** : un an plus tard, le framework de graphe est réabsorbé dans les ENTITIES pour des raisons de performance, en gardant l'interface déclarative. « Ces boucles complètes sont fréquentes, mais elles ne reviennent pas à leur point de départ. »

### SEGREGATED CORE (p. 298-304)

**Problème** : des éléments servent à moitié le cœur et à moitié le support ; la cohésion du cœur est faible ou invisible. « Tout cet encombrement et cet enchevêtrement étouffe le cœur. »

**Therefore (p. 298)** :
> Refactoriser le modèle pour **séparer** les concepts de cœur des acteurs de support, et **renforcer la cohésion du cœur tout en réduisant son couplage** au reste. Factoriser tous les éléments génériques ou de support dans d'autres objets et d'autres packages, **même si cela implique de refactoriser d'une manière qui sépare des éléments fortement couplés**.

« Le même principe que pour les GENERIC SUBDOMAINS, mais dans l'autre sens » : partir du cœur et pousser le reste dehors. **Ce qu'on fait du résidu n'est pas le plus important** — « à court terme, n'importe quelle solution facile fera l'affaire, pourvu que la focalisation sur le SEGREGATED CORE soit retenue ».

**Quatre étapes** :
1. Identifier un sous-domaine de cœur.
2. Déplacer les classes dans un package **nommé d'après le concept qui les relie**.
3. Refactoriser pour **sectionner** données et fonctionnalités qui ne sont pas des expressions directes du concept ; rendre les références sortantes **explicites et auto-explicatives** ; « ne perdez pas trop de temps à être parfait ».
4. Refactoriser le cœur restant pour rendre relations et interactions plus simples — « cela devient un objectif de refactoring permanent ».

**Coûts assumés** : la séparation peut rendre certains liens **plus obscurs** ; un package joliment cohésif peut être **cassé** — « c'est un gain net, car la plus grande valeur ajoutée du logiciel d'entreprise vient des aspects spécifiques à l'entreprise » ; et c'est beaucoup de travail, absorbant les développeurs « dans des changements partout dans le système ».

**Quand** : « un grand BOUNDED CONTEXT critique pour le système, mais où la partie essentielle du modèle est obscurcie par une grande quantité de capacité de support ».

**Décision collective évolutive (p. 299)** : toute l'équipe doit migrer ensemble. Le défi : « contraindre chacun à la même définition du cœur sans figer cette décision ». Un individu ou une paire **ne peut agir unilatéralement**.

**Étude de cas fret (p. 299-304)** — la plus concrète. Le réflexe « bottom line » porterait sur le pricing et les factures. Mais la vision statement tranche : « accroître la visibilité des opérations et fournir des outils pour satisfaire les exigences clients plus vite et plus sûrement ». L'application est pour les **opérateurs de première ligne** : tout le monétaire est relégué en support, la focale est la **manipulation du fret et la livraison** → package `Delivery` marqué `<<core>>`.

Deux changements de modèle, pas seulement des déplacements :
- `Customer Agreement` **contraint** désormais `Handling Step` — « typique des éclairages qui tendent à émerger quand l'équipe ségrègue le cœur » ;
- l'accord est rattaché directement au `Cargo` au lieu de passer par le `Customer` : au moment de la livraison effective, c'est l'accord qui importe, et les scénarios importants deviennent directs ;
- `Customer` sort du cœur : le modèle de base d'un client est assez générique ;
- `Leg` : un argument fort existe pour le garder, mais la cohésion est plus forte avec `Transport Schedule`, `Routing Service` et `Location`, hors cœur. « Si beaucoup des histoires impliquaient des Legs, je le déplacerais dans Delivery et je souffrirais de l'awkwardness de sa séparation. »

**Critère de décision à retenir** : **le cœur se définit par les histoires que le modèle doit raconter**, pas par la centralité apparente d'un concept.

### ABSTRACT CORE (p. 305-306)

**Problème** : même le cœur a trop de détail. Découper en sous-domaines fonctionne, mais « parfois créer des packages séparés peut obscurcir ou même compliquer les interactions ».

**Idée** : « Trancher **horizontalement** plutôt que verticalement. » Factoriser les types abstraits que la plupart des interactions traversent. Avertissement : « nous ne cherchons pas une astuce technique ici » — la technique ne vaut que si les interfaces polymorphes correspondent à des **concepts fondamentaux du domaine**.

**Therefore** : identifier les éléments conceptuels les plus fondamentaux, les factoriser en classes abstraites ou interfaces, concevoir ce modèle abstrait pour exprimer **l'essentiel de l'interaction** entre composants significatifs, le placer dans son propre package ; les classes spécialisées vont dans les packages par sous-domaine et référencent le cœur, **pas les autres packages spécialisés**.

**Critère de réalisme** : « Le processus de factorisation du cœur abstrait n'est pas mécanique. » Déplacer simplement les classes les plus référencées produirait « un désordre dénué de sens ». Cela exige « un certain redesign » — un cas de refactoring vers un éclairage plus profond. L'ABSTRACT CORE devrait ressembler beaucoup au Distillation Document, « bien sûr, l'ABSTRACT CORE sera du code, donc plus rigoureux et plus complet ».

### Où porter l'effort de refactoring (p. 306)

Evans **rejette les deux réponses XP** :
1. « commencez n'importe où, tout doit être refactorisé » — impraticable hors équipes 100 % composées de très bons programmeurs ;
2. « là où ça fait mal, je refactorise ce qu'il faut pour finir ma tâche » — « tend à picorer les bords, à traiter les symptômes en ignorant les causes racines, à éviter les enchevêtrements les pires ».

**Les deux règles de remplacement** :
1. En refactoring piloté par la douleur, regarder si la **racine** implique le CORE DOMAIN ou sa relation à un élément de support ; si oui, « serrez les dents et corrigez cela d'abord ».
2. Quand vous pouvez refactoriser librement, focalisez sur **un meilleur factoring du CORE DOMAIN**, sur sa ségrégation, et sur la purification des sous-domaines de support.

### Qui fait le travail (p. 283-284)

**Le cercle vicieux** : les développeurs les plus forts sont détournés du cœur vers le support ; sans connaissance du domaine, ils y sont peu utiles, ce qui renforce la tendance. « Le manque de connaissance les tient éloignés du travail qui construirait la connaissance du domaine. »

**La sortie** : une équipe de développeurs solides, **engagés sur le long terme**, dépositaires de la connaissance du domaine, appariés à un ou plusieurs experts métier. Deux exclusions nettes : pas d'expertise externe de court terme sur la mécanique du cœur (« un membre temporaire est une fuite dans le seau ») ; et **le CORE DOMAIN ne s'achète pas** — les frameworks métier n'ont pas convaincu, sauf comme PUBLISHED LANGUAGES. « Pas de raccourcis. Pas de balles magiques. »

---

## 7. LARGE-SCALE STRUCTURE (p. 307-347)

### Le problème d'origine (p. 307-308)

Un simulateur de communications par satellite : le modèle est bon, mais les développeurs ne savent plus **où chercher**, où placer une nouvelle classe, ce que signifient les petits packages. Diagnostic :

> « Un concept essentiel du domaine manquait. Mais cette fois ce n'était pas une ou deux classes manquantes dans le modèle d'objets, c'était **une structure manquante pour le modèle dans son ensemble**. » (p. 307)

La solution : imposer une structure en couches, puis **refactoriser pour conformer le code** ; les couches, modules et objets **coévoluent**. Point capital : ces couches « n'étaient ni des modules ni un artefact du code », mais « un ensemble surplombant de règles qui contraignaient les frontières et relations de tout module ou objet particulier ».

### Le pattern (p. 308-309)

> « Concevez un motif de règles ou de rôles et de relations qui couvre l'ensemble du système et qui permet de comprendre la place d'une partie dans le tout, même sans connaître en détail la responsabilité de cette partie. »

Une large-scale structure est **un langage** pour parler du système à grands traits. Elle « peut guider le design autant qu'aider la compréhension ». « Vous ne pouvez pas représenter la plupart des large-scale structures en UML, et vous n'en avez pas besoin. »

**Elle est optionnelle** : sur une petite équipe et un modèle simple, des MODULES bien nommés, un peu de distillation et de la coordination informelle suffisent.

### EVOLVING ORDER (p. 310-311)

**La double critique**, cœur argumentatif du chapitre :
- d'un côté, les architectures imposées « peuvent retirer aux développeurs d'application la familiarité et la puissance technique du langage de programmation lui-même » et **gèlent beaucoup de décisions en amont**, devenant un « straight jacket » — et « vos managers pensent que l'architecture est terminée » ;
- de l'autre, le « design free-for-all » produit des systèmes dont personne ne saisit l'ensemble.

> « Le problème n'est pas l'existence de règles directrices, mais la **rigidité** et la **source** de ces règles. Si les règles qui gouvernent le design correspondent vraiment aux circonstances, elles ne gêneront pas mais pousseront le développement dans une direction utile. » (p. 310)

**Therefore** : « Laissez cette structure conceptuelle à grande échelle évoluer avec l'application, en changeant éventuellement vers un type de structure complètement différent en cours de route. Ne sur-contraignez pas le design détaillé et les décisions de modèle qui doivent être prises avec une connaissance détaillée. »

**Le compromis assumé** : « Choisir d'utiliser une large-scale structure privilégie la maniabilité du modèle dans son ensemble sur la structuration optimale des parties individuelles. » Atténué par une structure bien ajustée et peu contraignante.

**Contraintes de validité** : applicable à travers les contextes ; elle perdra les traits liés à un modèle particulier et développera ceux qui correspondent à des éclairages profonds ; elle doit accommoder les systèmes externes sur lesquels on n'a pas de prise.

**Dosage** : « Puisqu'une structure mal ajustée est pire que pas de structure, mieux vaut ne pas viser l'exhaustivité, mais un ensemble minimal qui résout les problèmes apparus. **Less is more.** » Les exceptions doivent être **signalées** ; si elles se multiplient, changer ou abandonner la structure.

### SYSTEM METAPHOR (p. 312-313)

« Un SYSTEM METAPHOR est une large-scale structure lâche, facilement comprise, et harmonieuse avec le paradigme objet. » Parce que ce n'est qu'une analogie, différents modèles peuvent s'y projeter approximativement — d'où son usage possible dans plusieurs contextes.

**L'exemple du pare-feu est aussi la mise en garde** : la métaphore a façonné une catégorie de produits entière, comprise des novices, « mais c'est une analogie inexacte, et sa puissance coupe dans les deux sens » — barrières insuffisamment sélectives, aucune protection contre les menaces internes (WLAN). « La clarté du pare-feu a été un bienfait, mais toutes les métaphores portent des bagages. »

**Therefore** : adopter l'analogie quand elle « capture l'imagination » et oriente la réflexion ; organiser le design autour d'elle, l'absorber dans l'UBIQUITOUS LANGUAGE. « Comme toutes les métaphores sont inexactes, réexaminez continuellement la métaphore […] et soyez prêt à l'abandonner si elle gêne. »

**Quand il nuit** : deux risques symétriques — le design prend des aspects indésirables de l'analogie, ou « l'analogie, bien que séduisante, n'est pas pertinente ».

**Critique de la « naïve metaphor »** : Evans refuse le terme appliqué au modèle de domaine. « Un modèle de domaine mature n'a rien de naïf » ; « le traitement de la paie est comme une chaîne de montage » est bien plus naïf qu'un modèle issu d'itérations de knowledge crunching. « Le terme "naïve metaphor" devrait être retiré. » Position finale : dans les douze pratiques de XP, « le rôle du SYSTEM METAPHOR pourrait être rempli par l'UBIQUITOUS LANGUAGE ».

### RESPONSIBILITY LAYERS (p. 314-319)

**Problème** : « Quand chaque objet individuel a des responsabilités artisanales, il n'y a ni lignes directrices, ni uniformité, ni capacité de traiter de grandes portions du domaine ensemble. »

**Idée** : certains domaines ont une **stratification naturelle** — « certains concepts et activités se déroulent sur le fond d'autres éléments qui changent indépendamment et à un rythme différent, pour des raisons différentes ». Mais le **layering ad hoc**, déduit du sens des dépendances, « bien qu'il facilite le traçage des dépendances […] ne donne pas beaucoup d'éclairage sur le modèle ni ne guide les décisions de modélisation. Nous avons besoin de quelque chose de plus intentionnel ».

**Therefore (p. 315)** :
> Regarder les dépendances conceptuelles et les **rythmes et sources de changement** des différentes parties du domaine. Identifier les strates naturelles et les ériger en **responsabilités abstraites larges**. Ces responsabilités doivent **raconter une histoire** du but de haut niveau et du design du système. Refactoriser pour que les responsabilités de chaque objet, AGGREGATE et MODULE s'inscrivent dans **une seule** couche.

Variante adaptée : le **RELAXED LAYERED SYSTEM**, qui autorise l'accès à n'importe quelle couche inférieure.

**L'exemple du routage (p. 315-319)** — le meilleur cas du livre de co-évolution structure/modèle.

Première stratification, née de l'observation du domaine : on peut parler des **transport schedules** sans référer aux cargaisons à bord, alors qu'il est difficile de suivre une cargaison sans référer au transport qui la porte.

| Couche | Contenu | Critère |
|---|---|---|
| **Operations** | Activités passées, présentes, planifiées : `Cargo`, `Route Specification`, `Itinerary` | Le foyer de l'activité quotidienne |
| **Capability** | Ressources sur lesquelles l'entreprise s'appuie : `Transit Leg` | Les navires sont programmés ; leur capacité peut ou non être utilisée |

**Nuance décisive** : « si nous étions centrés sur l'exploitation d'une flotte, Transit Leg serait dans Operations. Mais les utilisateurs de ce système ne se préoccupent pas de ce problème. » **La couche se définit par les préoccupations des utilisateurs du système, pas par une essence du métier.**

**Le cas `Customer`** : transitoire dans un service de colis aux particuliers → opérationnel ; dans une entreprise qui vit du business récurrent → **Capability**. « Comme vous pouvez le voir, ce n'était pas une décision technique. C'était une tentative de capturer et communiquer de la connaissance du domaine » (p. 317).

**Effet en retour sur le design** : l'association `Cargo → Customer` n'étant traversable que dans un sens, le REPOSITORY de `Cargo` doit offrir `byCustomerId(trackingId)`. « Il y avait de bonnes raisons de le concevoir ainsi de toute façon, mais avec l'imposition de la large-scale structure, c'est désormais une exigence. » **Une structure ne décrit pas seulement : elle impose des contrats.**

**Seconde stratification** : après quelques semaines, une troisième couche — le `Router` « ne fait pas partie des réalités opérationnelles ni des plans courants. Il aide à prendre des décisions sur le changement de ces plans » → **Decision Support**.

**L'élément discordant** : l'attribut `is preferred` sur `Transport Leg` existe pour biaiser le Router (préférence pour ses propres navires). « Cet attribut n'a rien à voir avec "Capability". C'est une politique qui dirige la prise de décision. » D'où extraction d'un **`Route Bias Policy`** côté Decision Support, et recentrage de `Transport Leg` sur la capacité de transport. « Une large-scale structure fondée sur une compréhension profonde du domaine poussera souvent le modèle dans des directions qui clarifient sa signification » (p. 318).

**Règle d'outillage** : le diagramme UML ne fait que communiquer le layering ; « le diagramme n'est pas le modèle. Ce n'est pas non plus la LARGE-SCALE STRUCTURE ». Pour chaque situation où l'on veut distinguer les couches, il faut **inventer un moyen de les voir** — navigation par couche, ou au minimum un rapport. **Une structure invisible dans le dépôt n'est pas opérante**, même si elle est juste.

**Trois qualités à préserver (p. 323)** :
- **Storytelling** — les couches racontent les réalités ou priorités du domaine ; choisir une structure est « moins une décision technique qu'une décision de modélisation métier » ;
- **Dépendance conceptuelle** — les concepts hauts ont un sens sur le fond des couches basses, qui restent signifiants seuls ;
- **CONCEPTUAL CONTOURS** — la couche absorbe le cisaillement entre objets qui changent à des rythmes ou pour des causes différents.

**Familles récurrentes** : **Potential** (« que peut-on faire ? »), **Operation** (« que fait-on ? » — les objets opérationnels peuvent référencer les objets Potential, jamais l'inverse), **Decision Support**, **Policy**, **Commitment**. **Limite ferme : quatre, éventuellement cinq couches.** Au-delà, « les problèmes de complexité que la structure devait résoudre reviennent sous une autre forme. La structure à grande échelle doit être distillée avec férocité » (p. 325).

### KNOWLEDGE LEVEL (p. 326-332)

Sépare un **méta-niveau décrivant et contraignant** la structure et le comportement du modèle de base. Deux écarts avec RESPONSIBILITY LAYERS : les dépendances vont dans les deux sens (ce n'est pas une couche), et le pattern ne vise pas la généralité. Il coexiste avec les autres structures comme « une dimension supplémentaire d'organisation ».

**Mise en garde sévère** : « comme toutes les idées puissantes, REFLECTION et KNOWLEDGE LEVELS peuvent enivrer. Ce patron doit être utilisé avec parcimonie. » L'indirection réintroduit de l'obscurité, configurer finit par exiger des compétences de programmeur de méta-niveau, et la migration des données ne disparaît pas. « Il n'est pas strictement nécessaire » et pourra tomber quand il ne « tire plus son poids ».

### PLUGGABLE COMPONENT FRAMEWORK (p. 333-335)

La structure la plus exigeante. Elle apparaît dans un modèle « très mûr, profond et distillé », souvent après plusieurs applications du même domaine : un ABSTRACT CORE d'interfaces et d'interactions plus un hub central — « un ABSTRACT CORE au sein d'un SHARED KERNEL » — les composants pouvant recouvrir plusieurs contextes.

**Deux coûts** : la précision des interfaces et la profondeur du modèle ; et surtout la **perte de liberté** — changer le modèle impose de changer le protocole de tous les composants, donc « le processus de raffinement continu, le refactoring vers une vision plus profonde, est plus ou moins gelé ».

**Règle** : « Un PLUGGABLE COMPONENT FRAMEWORK ne devrait pas être la première structure à grande échelle appliquée à un projet ; ni la seconde » (p. 333). Métaphore du AIDS Memorial Quilt : peu de contraintes, très explicites, libérant l'expression locale.

### Le juste dosage (p. 322, 336-337)

L'échelle va du SYSTEM METAPHOR « très lâche » au PCF « restrictif ». Dans un même pattern, le degré de contrainte reste un choix : des RESPONSIBILITY LAYERS peuvent se contenter de factoriser concepts et dépendances, ou imposer aussi les schémas de communication.

> « Plus une structure est restrictive, plus elle accroît l'uniformité […] Si la structure est ajustée, les règles pousseront probablement les développeurs vers de bons designs. » Mais « l'apport le plus important de la structure à grande échelle est la cohérence conceptuelle et l'intelligence du domaine qu'elle donne. Chaque règle structurelle devrait rendre le développement plus facile. »

L'exemple HazMat (p. 320-322) donne le test du « trop » : un design correct sur le fond est rejeté parce qu'un objet opérationnel dépendrait d'un objet Decision Support — la dépendance **remonte** au lieu de descendre. Le design de rechange « n'est pas nécessairement meilleur » : c'est la **cohérence collective** qui tranche. « Et si la structure forçait beaucoup de choix de design malcommodes, alors, conformément à EVOLVING ORDER, elle devrait être évaluée et peut-être modifiée, voire abandonnée. »

### Les quatre leviers du refactoring structurel (p. 337)

Contre l'accusation de retour au waterfall : « la seule façon de trouver une structure utile est une compréhension très profonde du domaine et du problème, et le chemin pratique vers cette compréhension est un processus de développement itératif ». La structure finale n'étant pas disponible au départ, quatre leviers :
1. **Minimalisme** — une structure lâche et minimale empêche déjà le chaos.
2. **Communication et auto-discipline** — la structure doit entrer dans l'UBIQUITOUS LANGUAGE et être exercée sans relâche, sinon « les structures ont tendance à décroître », n'étant ni dans le code ni dans les tests.
3. **Transformation** — un design structuré se restructure plus facilement qu'un design sans structure.
4. **Distillation** — moins de mécanismes dans le cœur, donc moins à restructurer ; elle s'applique à la structure elle-même.

### LSS et les deux autres principes (p. 339-343)

- **Dans un contexte** : le sens des noms de couches y est restreint ; cela « élève le plafond de complexité » qu'un contexte unifié peut supporter.
- **Sur la CONTEXT MAP** : la structure organise la carte, sa terminologie valant pour tout le projet.
- **Legacy** : dire que ses SERVICES se confinent à quelques couches décrit concisément sa portée ; via une FAÇADE, faire tenir chaque SERVICE dans une couche.
- **Limite** : une structure par contexte, une autre chez le voisin, une troisième pour la carte — « mais aller trop loin dans cette voie érode la valeur de la structure à grande échelle comme ensemble unifié de concepts ».
- **Avec la distillation** : la structure éclaire les relations dans le CORE DOMAIN et entre sous-domaines génériques ; distinguer potential, operations, policy et decision support **distille une intuition fondamentale du métier**.

---

## 8. Assessment First — par où commencer (p. 343-346)

La réponse à « que faire d'abord ? » est un **diagnostic**, pas un pattern : « stratégiquement, le plus important est de partir d'une évaluation claire de la situation actuelle ».

Six questions :
1. Une **CONTEXT MAP** : y arrive-t-on de façon cohérente, ou existe-t-il des situations ambiguës ?
2. Le **langage** : y a-t-il un UBIQUITOUS LANGUAGE ? Est-il assez riche ?
3. Ce qui est **important** : le CORE DOMAIN est-il identifié ? Existe-t-il une VISION STATEMENT ? Peut-on en écrire une ?
4. La **technologie** travaille-t-elle pour ou contre un MODEL-DRIVEN DESIGN ?
5. Les développeurs ont-ils les **compétences techniques** nécessaires ?
6. **Connaissent-ils le domaine** ? S'y intéressent-ils ?

« Vous en savez moins sur ce projet que vous n'en saurez jamais » — mais les réponses montrent ce qui presse. On affine ensuite, surtout la carte et la vision.

### Qui décide (p. 344-347)

**L'architecture « traditionnellement transmise »**, développée avant le projet par une équipe plus puissante, « ne marche généralement pas très bien ».

Deux styles qui ont de la valeur :
- **structure émergente du développement applicatif** — une équipe disciplinée arrive par EVOLVING ORDER à des principes partagés ; une personne avec un rôle de vigie garde l'unité — « moins la source de toutes ces décisions qu'un arbitre et un communicateur » ;
- **équipe d'architecture orientée client** — en pair avec les équipes applicatives. « Sur un organigramme, cela peut ressembler exactement à l'équipe d'architecture traditionnelle, mais elle est en réalité distincte dans chacune de ses activités. »

**Quatre exigences** : atteindre toute l'équipe (sinon elle est sans objet) ; absorber le retour du terrain (la profondeur n'existe que chez les développeurs applicatifs) ; permettre l'évolution (des décisions gravées dans le marbre retirent des options) ; **ne pas siphonner les meilleurs** — « c'est un scénario d'échec ».

**Minimalisme et humilité** : « presque tout gêne quelque chose, donc mieux vaut que ça en vaille la peine ». Et « une bonne idée en appelle une autre et on finit avec une architecture surdimensionnée et contre-productive ».

**Objets spécialistes, développeurs généralistes** : la responsabilité étroite vaut pour les objets, pas pour les équipes — « un bon projet a plein de gens qui fourrent leur nez dans les affaires des autres… C'est efficacement chaotique ». La sur-spécialisation « coupe la vapeur au DDD ».

**Frameworks techniques** : même dosage, mêmes pièges. Sinon « soit elles étouffent la créativité du développement applicatif, soit elles se font contourner, laissant en pratique le développement applicatif sans aucune architecture du tout ». D'où la formule stigmatisée : « n'écrivez pas de frameworks pour des imbéciles ».

---

## Table des signaux d'échec stratégique

| Signal | Ce qu'il indique | Page |
|---|---|---|
| Deux équipes emploient le même mot pour deux choses | Faux cognat — contexte non borné | 241 |
| Le même concept est implémenté deux fois | Concepts dupliqués | 240 |
| Une carte de contexte embellit la réalité | La carte doit décrire, pas prescrire | 245, 272 |
| Les couches dépassent quatre ou cinq | Structure surdimensionnée | 325 |
| La structure force « beaucoup de choix malcommodes » | Structure mal ajustée ; évaluer, modifier, abandonner | 322 |
| Configurer le système exige des compétences de programmeur | KNOWLEDGE LEVEL sur-utilisé | 330 |
| Un PCF appliqué tôt | Le raffinement est gelé | 333 |
| Personne ne sait plus ce qui est dans le cœur | HIGHLIGHTED CORE absent ou périmé | 292 |
| Le cœur est confié aux développeurs les moins expérimentés | Le risque le plus insidieux du livre | 281 |
| Le framework est contourné | Aucune architecture en pratique | 347 |
| Le legacy est impossible à démanteler petit à petit | Il était mal conçu | 277 |

## Checklist — revue stratégique

- [ ] Chaque modèle a-t-il un nom, un contexte et une frontière écrite ?
- [ ] La carte décrit-elle la réalité, ou l'organisation rêvée ?
- [ ] Chaque relation inter-contextes correspond-elle à un pattern **nommé**, avec son coût assumé ?
- [ ] Y a-t-il une intégration qui ne passe pas par une traduction explicite ?
- [ ] Le CORE DOMAIN est-il petit, nommé, visible dans le dépôt, et confié aux meilleurs ?
- [ ] Un changement qui touche le cœur déclenche-t-il consultation et mise à jour du document ?
- [ ] Les sous-domaines génériques portent-ils encore des traces du métier ?
- [ ] La structure à grande échelle est-elle optionnelle, minimale, avec exceptions signalées ?
- [ ] Une règle structurelle rend-elle le développement **plus facile** ? Sinon, la retirer.
