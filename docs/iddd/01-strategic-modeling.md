# Chapitres 1 à 3 — Modélisation stratégique (p. 1-112)

Ces trois chapitres installent la partie **stratégique** du DDD : décider si le projet mérite l'investissement, nommer ce qui distingue le métier, découper le modèle en contextes linguistiquement étanches, puis cartographier les relations entre ces contextes. Le tactique n'arrive qu'après.

Vernon ne remplace pas Evans : il outille. Il ajoute une grille de notation (tableau 1.1), un autodiagnostic de l'anémie (tableau 1.2), la distinction **problem space / solution space**, une convention de nommage (`Name-of-Model Context`), la carte de contexte comme objet de travail dessiné à la main, et le vocabulaire du **DDD-Lite**. Les patterns de relations, eux, sont « largement cités de [Evans] » (p. 92).

Une thèse traverse les trois chapitres : **le langage est la frontière**. Un contexte se mesure à l'ambiguïté qu'il élimine, pas au nombre de composants qu'il contient.

---

## 1. Le DDD est un investissement

Un logiciel sans bug n'est pas pour autant un logiciel bien modélisé (p. 1). DDD vise le point où « notre design est exactement la façon dont le logiciel fonctionne » (p. 1).

DDD fournit deux familles d'outils (p. 7) :

| Famille | Question | Objet |
|---|---|---|
| **Stratégique** | Quels investissements ? Quels actifs réutiliser ? Qui impliquer ? | contextes, sous-domaines, carte |
| **Tactique** | Comment construire un modèle élégant ? | ENTITIES, VALUE OBJECTS, AGGREGATES, EVENTS |

Le stratégique n'est pas la phase noble et le tactique l'exécution : **le tactique coûte plus cher** que le stratégique (p. 34). D'où la nécessité d'un critère d'entrée.

### Ce que DDD n'est pas

Ni une affaire de technologie — « DDD n'est pas d'abord une affaire de technologie » (p. 2), ses principes centraux étant « la discussion, l'écoute, la compréhension, la découverte et la valeur métier » (p. 2-3) —, ni un processus cérémonieux (il penche vers le test-first, p. 37-38), ni un modèle du monde réel : quand l'utile et le réaliste divergent, « DDD choisit l'utile » (p. 9).

### Le coût d'entrée, énoncé sans détour

- La courbe d'apprentissage « peut être raide » (p. 2).
- Il faut du temps pour découvrir le langage au lieu de coder en techno-babillage (p. 29).
- Il faut l'engagement d'**au moins un vrai expert** : sans lui, « vous n'allez pas découvrir la connaissance profonde du domaine » (p. 29).
- Il faut changer la façon de penser des développeurs : moins technique, plus métier (p. 30).
- Un expert n'est pas un titre de poste : ce sont les gens qui connaissent le métier mieux que quiconque (p. 3).

La décision est structurante, donc elle se prend tôt : « une fois une décision d'architecture majeure prise et plusieurs cas d'usage développés, nous y sommes généralement coincés » (p. 13).

### La DDD Scorecard (tableau 1.1, p. 11-12)

Une ligne s'applique au projet → on inscrit les points dans la colonne de droite. Total **7 ou plus** : « envisagez sérieusement DDD » (p. 10). Les six lignes s'additionnent et plafonnent à 15.

| Si votre projet… | Points | Précision du livre |
|---|---|---|
| est purement centré données, qualifié pour du CRUD (chaque opération = une requête Créer/Lire/Modifier/Supprimer) | **0** | « ne gaspillez pas le temps et l'argent de votre entreprise avec DDD » (p. 11) |
| exige 30 opérations métier ou moins | **1** | 25 à 30 **méthodes métier**, pas 25 à 30 interfaces de service (p. 11) |
| compte 30 à 40 user stories ou flux de cas d'usage | **2** | « votre système entre peut-être en territoire DDD » (p. 11) |
| ne sera pas complexe maintenant, mais **le deviendra** | **3** | au moindre indice de complexité modérée, « penchez vers DDD » (p. 11-12) |
| verra ses fonctionnalités changer souvent sur plusieurs années | **4** | on ne peut pas prévoir que les changements seront simples (p. 12) |
| porte sur un domaine que vous ne comprenez pas parce qu'il est nouveau | **5** | personne ne l'a fait avant : complexe, ou mérite un examen analytique (p. 12) |

Trois avertissements sur l'usage du score :

1. La frontière simple/complexe n'est pas évidente — « ce n'est pas parce qu'une application n'est pas du CRUD pur qu'elle mérite DDD » (p. 11).
2. Les développeurs sous-estiment systématiquement la complexité et l'effort (p. 11).
3. Le score oriente un jugement, il ne le remplace pas : les managers et l'équipe décident ensemble si le système « mérite le coût d'un investissement DDD » (p. 10).

### Pourquoi cela vaut l'investissement

Huit bénéfices sont listés (p. 26-29) : modèle utile du domaine, définition plus précise du métier, experts contribuant au design, meilleure expérience utilisateur, frontières propres, architecture d'entreprise mieux organisée, modélisation agile et continue, nouveaux outils stratégiques et tactiques.

Deux sont opératoires :

- **Zéro traduction** entre experts, développeurs et logiciel : « pas quelques traductions. Zéro » (p. 7).
- **Le design est le code, le code est le design** (p. 7). Un dessin de tableau blanc « n'est pas le design, juste une façon de discuter des défis du modèle » (p. 20).

---

## 2. L'ANEMIC DOMAIN MODEL

### Le diagnostic en deux questions (tableau 1.2, p. 13-14)

| Question | Oui / Non |
|---|---|
| Le « domain model » n'a-t-il que des getters et setters publics, et peu ou pas de logique métier — des objets qui ne sont que des porteurs de valeurs d'attributs ? | |
| Les composants qui l'utilisent concentrent-ils l'essentiel de la logique métier, et invoquent-ils massivement ces getters et setters ? (couche Service ou Application — jamais l'interface utilisateur) | |

Lecture du résultat (p. 14) :

- **Non / Non** : le domaine se porte bien.
- **Oui / Oui** : le « domain model » est « très, très malade. Il est anémique ».
- **Oui / Non** ou **Non / Oui** : déni, ou « autre trouble neurologique causé par l'anémie ». On refait l'examen.

La consigne est explicite : la réponse aux deux questions doit être un « oui » emphatique, ou un « non » emphatique. Pas de mixte.

### Pourquoi c'est grave

L'anémie fait payer « la majeure partie du coût élevé de développement d'un modèle de domaine » pour « peu ou aucun bénéfice » (p. 14). Le coût concret est le mapping objet-relationnel : beaucoup de temps à convertir des objets vers le stockage et retour.

Le verdict est plus dur que celui de Fowler : « ce que vous avez n'est pas un modèle de domaine du tout, mais juste un modèle de données projeté depuis un modèle relationnel » (p. 14). C'est un imposteur, « peut-être plus proche de la définition d'Active Record » ; l'équipe peut simplifier son architecture en admettant qu'elle utilise en fait une forme de Transaction Script (p. 14).

### Les causes historiques

Vernon refuse l'explication paresseuse (« mentalité procédurale ») et en donne trois, datées (p. 15) :

1. **Le code d'exemple recopié.** Les exemples visent la démonstration d'une API « de la façon la plus simple possible », donc avec des getters et setters, puis sont copiés « sans une seconde pensée pour le design » (p. 14).
2. **Visual Basic.** Les propriétés et feuilles de propriétés du designer de formulaires ont rendu la chose populaire : quelques contrôles, une feuille remplie, une application Windows en minutes (p. 15).
3. **Le standard JavaBean, puis Hibernate.** JavaBean est spécifié pour les outils de programmation visuelle ; presque tous les frameworks et bibliothèques « ont sauté dans le train », y compris Hibernate. Or, au début, tout modèle persisté devait exposer des getters et setters publics pour chaque attribut : même un POJO riche en comportement devait livrer ses entrailles (p. 15).

Nuance que Vernon tient à ajouter : cette critique de Hibernate est **historique**. Hibernate supporte depuis longtemps les accesseurs cachés et l'accès direct aux champs (p. 15). Le problème d'aujourd'hui n'est plus l'ORM, c'est le réflexe. Les frameworks web ont prolongé l'effet : d'où « l'anémie partout » (p. 16).

### L'exemple `saveCustomer()` et ses trois défauts

La méthode prend douze paramètres, lit le client, le crée s'il n'existe pas, puis appelle douze setters et sauvegarde (p. 16-17). Une seconde version ajoute un `if (param != null)` autour de chaque setter : chaque paramètre devient optionnel (p. 18).

Ce que le code ne dit pas : « nous n'avons aucune idée, pas exactement, des situations métier dans lesquelles cette méthode `saveCustomer()` est utilisée » (p. 17). L'intention d'origine et les motivations des modifications ont disparu « quelques semaines ou quelques mois » après la création (p. 17).

La version à base de `null` peut servir « au moins une douzaine de situations métier » (p. 18-19). Elle « pourrait fonctionner incorrectement de plus de façons qu'elle ne peut fonctionner correctement » (p. 19). Il faut lire la base pour connaître les contraintes — et découvrir qu'elles manquent ou sont incomplètes (p. 19).

Les trois problèmes, numérotés par Vernon (p. 19) :

1. L'interface `saveCustomer()` ne révèle presque aucune intention.
2. Son implémentation ajoute de la complexité cachée.
3. Le « domain object » `Customer` n'est pas un objet : c'est un porteur de données muet.

Nom clinique : **anemia-induced memory loss** (p. 19). Les experts ne peuvent pas aider : « il faudrait qu'ils soient programmeurs pour comprendre le code » (p. 19).

### La réparation

Trois mouvements, dans l'ordre du livre :

1. **Nommer les buts métier sur l'objet.** `Customer` expose `changePersonalName`, `relocateTo`, `disconnectHomeTelephone`, `primaryEmailAddress`… au lieu de douze setters (p. 23).
2. **Un flux par méthode d'Application Service.** `changeCustomerPersonalName` ne fait que cela, et n'exige plus « dix `null` après les paramètres de prénom et de nom » (p. 24).
3. **Mettre les règles dans le comportement.** `backlogItem.commitTo(sprint)` remplace `setSprintId()` + `setStatus()` : la garde « doit être planifié pour une release » est dans la méthode, le désengagement d'un autre sprint aussi, et l'événement est publié au bon moment (p. 32-34).

Le contraste est net : dans la version données, c'est au client de savoir quoi modifier ; s'il change le statut sans le sprint, ou l'inverse, rien ne le signale (p. 32). Et publier l'événement depuis le client « ferait fuir la logique du domaine hors du modèle. Mauvais » (p. 34).

Coût honnête : la seconde version demande « plus de réflexion, plus d'effort, plus de collaboration » — mais « pas au point que DDD devienne lourd » (p. 34).

---

## 3. UBIQUITOUS LANGUAGE

### La définition, et les trois contresens

Vernon commence par éliminer trois réponses fausses (p. 20-21) :

| Proposition | Réponse |
|---|---|
| « C'est le langage du métier. » | « Eh bien, non. » |
| « C'est adopter la terminologie standard du secteur. » | « Non, pas vraiment. » |
| « C'est le jargon employé par les experts du domaine. » | « Désolé, mais non. » |

La définition : « L'UBIQUITOUS LANGUAGE est un langage partagé, développé par l'équipe — une équipe composée à la fois d'experts du domaine et de développeurs » (p. 21).

Ce n'est donc **pas le jargon des experts imposé aux développeurs** : « ce n'est pas juste un tas de jargon métier forcé aux développeurs » (p. 21). C'est un langage **fabriqué**, avec les experts comme influence forte mais non exclusive, « plus centré sur la façon dont le métier lui-même pense et opère » (p. 21).

### Consensus, compromis, qualité

- Les experts ne sont pas d'accord entre eux, et « ils ont effectivement tort sur certains points » parce qu'ils n'ont pas pensé tous les cas (p. 21).
- L'équipe avance par « consensus et compromis » pour trouver les meilleurs concepts, termes et sens (p. 21).
- Mais elle « ne transige jamais sur la qualité du langage » — seulement sur le choix des concepts (p. 21).
- Le langage vit : il grandit et change « comme toute langue vivante » (p. 21).

### Le test des trois phrases (tableau 1.4, p. 22)

Le domaine est l'administration de vaccins antigrippaux.

| Formulation | Code produit | Verdict |
|---|---|---|
| « On s'en fiche, code-le. » | `patient.setShotType(TYPE_FLU); setDose(); setNurse();` | très loin du compte |
| « On fait des piqûres de grippe aux patients. » | `patient.giveFluShot();` | mieux, mais il manque des concepts |
| « Les infirmières administrent des vaccins antigrippaux aux patients en doses standard. » | `vaccines.standardAdultFluDose(); nurse.administerFluVaccine(patient, vaccine);` | ce que l'équipe veut porter |

La troisième phrase n'est pas plus jolie : elle est **plus juste**. Elle fait apparaître le vaccin comme objet, la dose comme concept, et le rôle de l'infirmière comme acteur.

### Capturer le langage

Quatre pratiques (p. 22-23) : dessiner le domaine physique et conceptuel et étiqueter noms et actions, en évitant toute cérémonie UML qui étouffe la discussion ; tenir un glossaire de définitions simples, en listant **les termes alternatifs, ceux qui promettaient et ceux qui ont échoué, et pourquoi** ; à défaut, produire un document avec les dessins informels, le but étant de faire surgir des termes ; faire relire par le reste de l'équipe, et éditer sans ménagement.

### Le point le plus contre-intuitif

Les artefacts de capture sont **jetables**. Dessins, glossaires et documents « seront très probablement rendus obsolètes » (p. 23). Ce qui reste, et qui seul fait foi : « le discours de l'équipe et le modèle dans le code » (p. 23).

### Ubiquitous, mais pas universal

Sept points (p. 25). « Ubiquitous » veut dire « omniprésent », pas « universel ». Il y a **un seul UBIQUITOUS LANGUAGE par BOUNDED CONTEXT**. Les contextes sont « relativement petits », assez grands « uniquement pour capturer le langage omniprésent du domaine métier isolé, et pas plus ». Le langage n'est omniprésent que dans l'équipe du contexte. Tout projet sérieux a plusieurs contextes, donc plusieurs langages, avec des recouvrements partiels. Et « si vous essayez d'appliquer un seul UBIQUITOUS LANGUAGE à toute une entreprise, ou pire, universellement entre plusieurs entreprises, vous échouerez ».

Consigne d'application : dans le contexte, « rejetez tous les concepts qui ne font pas partie du langage convenu » (p. 25).

Et la règle des deux piliers : UBIQUITOUS LANGUAGE et BOUNDED CONTEXT sont les deux piliers du DDD, et « l'une ne tient pas correctement sans l'autre » (p. 20).

---

## 4. DOMAIN et SUBDOMAIN

### DOMAIN

« Un DOMAIN, au sens large, c'est ce qu'une organisation fait et le monde dans lequel elle le fait » (p. 44). Chaque organisation a son royaume de savoir-faire et sa manière d'opérer. Quand on développe pour elle, on travaille dans son DOMAIN.

Le terme est surchargé : il désigne tantôt tout le métier, tantôt une zone précise. Vernon qualifie alors : CORE DOMAIN, SUBDOMAIN (p. 44).

Point décisif : le mot « domain model » ne doit pas faire croire qu'il faut **un** modèle de toute l'entreprise. Une tentative de définir le métier d'une organisation même modérément complexe « dans un seul modèle totalisant » sera « au mieux extrêmement difficile » et « échouera habituellement » (p. 44).

### Les trois natures de sous-domaine

| Type | Définition (p. 51-52) | Investissement |
|---|---|---|
| **CORE DOMAIN** | partie du domaine « d'importance primaire pour le succès de l'organisation » ; le métier doit y exceller | priorité maximale, experts à forte connaissance, meilleurs développeurs, marge de manœuvre |
| **SUPPORTING SUBDOMAIN** | modélise un aspect essentiel mais non cœur ; le métier le crée parce qu'il est « quelque peu spécialisé » | important, sans obligation d'excellence |
| **GENERIC SUBDOMAIN** | ne capture « rien de spécial pour le métier », mais est requis par la solution | important, sans obligation d'excellence ; candidat à l'achat |

« Être Supporting ou Generic ne signifie pas sans importance » (p. 52). La différence n'est pas l'utilité, c'est **l'obligation d'exceller**.

### Problem space / solution space

C'est l'apport conceptuel majeur du chapitre 2 (p. 57) :

| Espace | Contenu | Outil |
|---|---|---|
| **Problem space** | le CORE DOMAIN à construire + les SUBDOMAINS qu'il doit utiliser | les SUBDOMAINS, pour découper le problème |
| **Solution space** | un ou plusieurs BOUNDED CONTEXTS, c'est-à-dire des modèles logiciels concrets | le BOUNDED CONTEXT, réalisation logicielle |

Les sous-domaines du problem space « diffèrent d'un projet à l'autre », puisqu'ils servent à explorer un problème stratégique courant (p. 57). Le solution space, lui, est contraint par l'existant technique et les actifs à créer (p. 59).

### Aligner 1:1, sans en faire un dogme

- L'alignement un-pour-un sous-domaine ↔ contexte est « un objectif souhaitable » : il sépare les modèles par objectif métier et soude problem space et solution space (p. 58).
- Il est atteignable en greenfield. Sur un legacy, « les SUBDOMAINS intersectent souvent les BOUNDED CONTEXTS » (p. 58).
- Un contexte peut couvrir plusieurs sous-domaines ; plusieurs contextes peuvent servir un même sous-domaine (p. 57-58).
- On peut découper logiquement un gros contexte en sous-domaines pour l'analyse, sans prétendre avoir refactorisé le logiciel (p. 46). C'est ce que fait la figure 2.1 : les pointillés sont conceptuels, les traits pleins montrent les intégrations réelles.

### Le cas du service de cartographie (p. 61)

Il donne le test de relativité du cœur :

- Pour l'entreprise qui développe l'Inventory Context, la cartographie est un **GENERIC SUBDOMAIN** : rien de spécial, plusieurs fournisseurs possibles, on peut changer.
- Pour l'organisation qui vend le service de cartographie, c'est son **CORE DOMAIN** : elle doit sans cesse raffiner son modèle pour retenir ses abonnés.
- Et dans le solution space, le service externe n'est pas dans l'Inventory Context : les deux langages sont « mutuellement exclusifs », donc ce sont deux contextes, avec au minimum une traduction minimale (p. 61).

Conclusion : **le cœur se définit du point de vue du sujet qui investit**, pas dans l'absolu.

### Les questions d'évaluation

Problem space (p. 58) : nom et vision du CORE DOMAIN ; concepts qui en font partie ; SUBDOMAINS nécessaires ; qui fait quoi ; peut-on assembler les bonnes équipes.

Solution space (p. 59) : actifs réutilisables ; actifs à acquérir ou créer ; intégrations existantes et à venir ; effort requis ; probabilité de succès de chaque projet ; où les langages diffèrent complètement ; où il y a recouvrement de concepts et de données ; comment ces recouvrements sont traduits ; quel contexte porte le CORE DOMAIN et quels patterns tactiques y seront employés.

Garder l'évaluation de haut niveau mais rigoureuse, et s'assurer que « toutes les parties prenantes sont alignées et engagées » (p. 59). Pour trancher : « demandez aux experts du domaine » (p. 52).

---

## 5. BOUNDED CONTEXT

### Définition

« Un BOUNDED CONTEXT est une frontière explicite à l'intérieur de laquelle existe un modèle de domaine » (p. 62). À l'intérieur, tous les termes et phrases de l'UBIQUITOUS LANGUAGE ont un sens spécifique, et le modèle reflète le langage avec exactitude.

C'est « principalement une frontière linguistique » (p. 62). Le test de bonne usage tient en une phrase : dans deux modèles explicitement différents, les objets de même nom ont des sens différents ; la frontière rend chaque sens certain.

### Ce que le contexte n'est pas

- **Pas un artefact** : « ce n'est pas un composant, un document ou un diagramme » — donc pas un JAR ni une DLL, même si ceux-ci peuvent servir à le déployer (p. 62, 71).
- **Pas un découpage technique** : un composant technique « ne définit pas le contexte » (p. 71).
- **Pas un modèle global** : chercher un sens unique et mondial pour chaque concept est un piège ; l'accord est déjà improbable dans une petite entreprise, et impossible à obtenir de tous les acteurs d'une grande (p. 62).

### Le test du mot « Account » (tableau 2.1, p. 63)

| Contexte | Sens | Exemple |
|---|---|---|
| **Banking Context** | registre des débits et crédits indiquant l'état financier d'un client | Checking Account, Savings Account |
| **Literary Context** | ensemble d'expressions littéraires sur un ou plusieurs événements | *Into Thin Air: A Personal Account of the Mt. Everest Disaster* |

Rien dans le nom `Account` ne distingue les deux. Seul le nom du conteneur conceptuel — le contexte — le fait : « le contexte est roi » (p. 63).

Le cas du livre (p. 64-65) pousse plus loin : conceptualisation, contrat, édition, mise en page, traduction, fabrication, marketing, vente, expédition. « Y a-t-il une seule façon correcte de modéliser un Book ? Absolument pas. » Chaque étape a sa définition ; l'identité circule, le modèle non. Un modèle central produirait « beaucoup de confusion, de désaccord et de conflit, et peu de logiciel livrable ».

### Ce que le contexte contient

Le modèle est « l'occupant principal », mais pas le seul (p. 66-68) :

| Élément | Dedans ? | Condition |
|---|---|---|
| Modèle de domaine | oui | toujours |
| Schéma de base de données | oui | s'il est piloté par le modèle ; dehors s'il préexiste ou est imposé par une autre équipe |
| Vues d'interface utilisateur | oui | si elles rendent le modèle et déclenchent ses comportements |
| Services applicatifs | oui | gestion de sécurité, transactions, façade vers le modèle |
| Points d'entrée REST / SOAP / messagerie | oui | ce sont les services exposés |
| Smart UI | non | anti-pattern explicitement rejeté |

Formule de synthèse : le contexte « encapsule principalement l'UBIQUITOUS LANGUAGE et son modèle de domaine », mais il inclut aussi « ce qui existe pour interagir avec le modèle et le supporter » (p. 68).

### La taille

« Un BOUNDED CONTEXT doit être aussi grand qu'il le faut pour exprimer complètement son UBIQUITOUS LANGUAGE » (p. 68). La référence est musicale : l'empereur dit à Mozart qu'il y a « simplement trop de notes » ; Mozart répond « il y a exactement autant de notes qu'il m'en fallait, ni plus ni moins » (p. 69). Le bon nombre de MODULES, AGGREGATES, EVENTS et SERVICES est celui-là.

Deux erreurs symétriques (p. 69) : **trop serré**, des trous béants et des concepts contextuels vitaux manquants ; **trop gonflé**, des eaux troublées au point qu'on ne voit plus l'essentiel.

### Les deux causes d'un contexte mal dimensionné

1. **L'influence architecturale.** La façon dont une plateforme, un framework ou une infrastructure conditionne le packaging et le déploiement fait traiter le contexte comme une frontière technique (p. 70).
2. **La répartition des tâches.** Découper pour donner des lots plus petits aux développeurs disponibles. « Il n'y a aucun besoin d'imposer de fausses frontières pour gérer des ressources techniques » (p. 70).

Dans les deux cas, « le langage se fragmente et perd son expressivité » (p. 70). Le remède est tactique : des MODULES bien choisis peuvent faire retomber plusieurs pseudo-contextes à un seul, et servir aussi à répartir les responsabilités (p. 70).

### Alignement technique et taille d'équipe

En Java, le package de premier niveau porte souvent le nom du contexte (`com.mycompany.optimalpurchasing`), puis se subdivise par responsabilité architecturale : `presentation`, `application`, `domain.model`, `infrastructure` (p. 71). Le contexte peut être déployé en un ou plusieurs JAR, WAR ou EAR, avec versionnage indépendant des parties faiblement couplées (p. 72) ; en .NET, les assemblies et DLL jouent le même rôle, le manifeste enregistrant versions et dépendances (p. 72).

Mais : « une seule équipe doit travailler dans un seul BOUNDED CONTEXT » (p. 71). Deux équipes distinctes produisent « un UBIQUITOUS LANGUAGE divergent et mal défini » (p. 72). Les personnes peuvent être affectées ailleurs ; la responsabilité du langage, non.

### Le signal des objets dupliqués

Si les mêmes objets apparaissent à l'identique dans plusieurs contextes, « c'est probablement une erreur de modélisation, sauf si les deux contextes utilisent un SHARED KERNEL » (p. 66). Une séparation correcte se reconnaît à des propriétés et des opérations **différentes**.

---

## 6. SaaSOvation : une découpe réelle

Trois contextes, alignés un-pour-un sur trois sous-domaines après coup (p. 73) :

| Contexte | Sous-domaine | Produit | Rôle |
|---|---|---|---|
| **Collaboration Context** | Supporting | CollabOvation | outils collaboratifs, add-on de ProjectOvation |
| **Identity and Access Context** | Generic | IdOvation | tenants, utilisateurs, groupes, rôles |
| **Agile Project Management Context** | Core | ProjectOvation | Scrum : produits, backlog, releases, sprints |

### L'erreur initiale : deux modèles dans un

L'équipe CollabOvation démarre en **DDD-Lite** : elle prend les patterns tactiques pour le bénéfice technique, sans découvrir ni cultiver l'UBIQUITOUS LANGUAGE, et sans BOUNDED CONTEXTS ni cartographie (p. 41). Résultat : « les concepts cœur ont été mélangés avec des concepts génériques, créant deux modèles en un » (p. 53).

Le symptôme est linguistique. Un `Forum`, un `Post`, un `Discussion`, un `Calendar` sont couplés à `User` et `Permission`. Le développeur senior tranche : « les linguistiques sont fausses ici » (p. 54). `User` et `Permission` sont des concepts d'identité et d'accès — de sécurité. Les concepts corrects du contexte collaboratif sont `Author`, `Owner`, `Participant`, `Moderator` (p. 54, 78).

Le code fautif est montré (p. 75-76) : `Forum.startDiscussion(String aUsername, String aSubject)` interroge un `userRepository`, teste `user.hasPermissionTo(Permission.Forum.StartDiscussion)`, puis recompose à la main trois attributs d'auteur. Commentaire de Vernon : « c'était vraiment du mauvais design » (p. 76). Les développeurs ne devraient même pas pouvoir référencer `User` ici, encore moins un REPOSITORY. Et le concept manquant — `Author` comme VALUE OBJECT — a été raté.

### La sortie, en deux temps

1. **SEGREGATED CORE comme étape intermédiaire.** Deux options sont examinées (p. 77) : RESPONSIBILITY LAYERS (rejeté — ces couches servent les modèles à grande échelle, or ces concepts n'ont rien à faire dans le cœur) et SEGREGATED CORE (retenu). Le pattern s'applique quand « la partie essentielle du modèle est obscurcie par une grande quantité de capacité de support » (p. 77). Le code est déplacé en modules séparés ; les Application Services vérifient sécurité et permissions avant d'appeler le cœur ; `Forum.startDiscussionFor(navigation, author, subject)` ne connaît plus que des concepts collaboratifs (p. 77-79).
2. **BOUNDED CONTEXT séparé.** Identity and Access devient un contexte autonome, GENERIC SUBDOMAIN pour les deux autres, produit nommé IdOvation (p. 80). Il porte `Tenant`, `Group`, `Role`, `User`, `Person`, `RegistrationInvitation`, et publie des Domain Events au passé : `TenantProvisioned`, `UserPasswordChanged`, `PersonNameChanged` (p. 81).

### La leçon transférée au cœur

Quand ProjectOvation démarre, la tentation est de partir d'une **branche du code source** de CollabOvation. « Cela aurait été une énorme erreur » (p. 82). L'équipe refuse : les rôles `ProductOwner` et `TeamMember` sont créés **dans** le contexte agile, à partir des utilisateurs et rôles gérés par IdOvation (p. 82-83).

Et le modèle reste autonome : si IdOvation ou CollabOvation tombe, ProjectOvation continue de fonctionner, avec un décalage bref et accepté (p. 83).

### Le même mot, deux types

`Discussion` existe dans les deux contextes. Dans Collaboration, c'est un AGGREGATE qui gère des `Post`. Dans Agile PM, c'est un VALUE OBJECT qui ne détient qu'une référence vers la discussion réelle (p. 107-108). Même nom, état et comportement différents : c'est le contexte qui tranche, pas le dictionnaire.

Idem pour `Product` : un produit Scrum avec des `BacklogItem` n'a rien à voir avec un article dans un panier. « L'équipe n'a pas eu besoin de le nommer `ScrumProduct` pour communiquer la différence » (p. 84).

---

## 7. CONTEXT MAP

### Pourquoi elle est indispensable

Un contexte isolé laisse des problèmes non résolus faute de vue d'ensemble. La carte sert deux fonctions (p. 88) :

1. **Inventaire** : quels systèmes je dois intégrer, avec quel type de relation.
2. **Catalyseur de communication inter-équipes** : elle rend explicite ce que chacun suppose.

L'exemple canonique du malentendu (p. 89) : votre équipe croit être en CUSTOMER-SUPPLIER avec un monolithe legacy ; le legacy ne fournit que ce qu'il a déjà, donc vous êtes en fait **CONFORMIST**. « Cette relation invisible mais réelle pourrait retarder votre livraison ou même causer l'échec de votre projet. »

La citation d'Evans que Vernon reprend (p. 89) : identifier chaque modèle et définir son contexte, nommer chaque contexte et faire de ces noms une partie de l'UBIQUITOUS LANGUAGE, décrire les points de contact en exposant la traduction et en soulignant les partages.

### Comment la dessiner

| Règle | Énoncé | Page |
|---|---|---|
| Cartographier le présent | « cartographiez le présent, pas le futur imaginé » ; on met à jour quand le paysage change | 89 |
| Commencer simple | tableau blanc et feutres effaçables ; garder l'outil informel | 90 |
| Ne pas confondre avec l'architecture | ce n'est « ni une architecture d'entreprise ni un diagramme de topologie système » | 90 |
| Afficher | au mur de l'équipe ; le wiki seulement s'il est visité — sinon « un endroit où l'information va mourir » | 91 |
| Zoomer | on peut ajouter MODULES, AGGREGATES significatifs, affectation des équipes, traductions | 90 |
| Résister au détail | « plus vous ajoutez de cérémonie, moins les gens voudront utiliser la carte » | 90 |

Deux formes d'expression (p. 87) : le diagramme simple, et — plus détaillé — **le code source des intégrations**. Le diagramme « illustre seulement comment les contextes existants sont reliés » ; il ne prescrit rien. La carte est aussi un outil de gouvernement : elle « peut aider à identifier des problèmes de gouvernance collants » et des blocages d'organisation plus difficiles à voir autrement (p. 91). Mais elle reste « cachée en pleine vue » si l'équipe ne la commente pas régulièrement (p. 91).

### Les neuf relations (p. 92-94)

Vernon en donne neuf, « largement citées de [Evans] ». Une seule existe typiquement entre deux contextes donnés.

**PARTNERSHIP** — deux équipes réussissent ou échouent ensemble. Planification coordonnée, gestion conjointe de l'intégration, interfaces qui évoluent pour les deux, fonctionnalités interdépendantes livrées dans la même release (p. 92).

**SHARED KERNEL** — un sous-ensemble du modèle et du code est partagé, avec une frontière explicite. « Gardez le noyau petit. » Il a un statut spécial, ne change pas sans consultation, et exige une intégration continue qui garde le modèle serré et aligne les langages (p. 92). C'est une relation « intime », « moins courante et généralement évitée si possible » (p. 72).

**CUSTOMER-SUPPLIER DEVELOPMENT** — relation amont/aval où l'amont peut réussir indépendamment de l'aval. Les priorités de l'aval entrent dans la planification de l'amont ; les tâches sont négociées **et budgétées** pour que l'engagement et le calendrier soient compris de tous (p. 92).

**CONFORMIST** — l'amont n'a aucune motivation à servir l'aval. « L'altruisme peut motiver des promesses, mais elles ont peu de chances d'être tenues. » L'aval « adhère servilement » au modèle amont pour éliminer la traduction (p. 93).

**ANTICORRUPTION LAYER** — quand le contrôle ou la communication ne permettent ni SHARED KERNEL, ni PARTNERSHIP, ni CUSTOMER-SUPPLIER, la traduction prend « une tonalité défensive ». L'aval crée une couche isolante qui fournit la fonctionnalité amont **dans les termes de son propre modèle**, parle à l'autre via son interface existante, et traduit dans un sens ou les deux (p. 93).

**OPEN HOST SERVICE** — définir un protocole qui donne accès au sous-système comme un ensemble de services, l'ouvrir à tous, l'enrichir pour les besoins communs ; les besoins idiosyncratiques d'une seule équipe passent par un traducteur one-off, « pour que le protocole partagé reste simple et cohérent » (p. 93).

**PUBLISHED LANGUAGE** — utiliser un langage partagé, bien documenté, capable d'exprimer l'information métier nécessaire, comme medium commun, avec traduction vers et depuis. « Souvent combiné avec OPEN HOST SERVICE » (p. 93).

**SEPARATE WAYS** — deux ensembles de fonctionnalités sans relation significative peuvent être « complètement détachés ». « L'intégration est toujours chère, et parfois le bénéfice est faible. » On déclare alors le contexte sans connexion aux autres (p. 93).

**BIG BALL OF MUD** — des parties de systèmes, souvent grandes, où les modèles sont mélangés et les frontières incohérentes. On trace une frontière autour du désordre et on la nomme. « N'essayez pas d'appliquer une modélisation sophistiquée dans ce contexte. » Et surveiller la tendance à déborder (p. 93-94).

### Les erreurs de relation

| Erreur | Ce que le livre en dit | Page |
|---|---|---|
| Supposer une relation sans la vérifier | CUSTOMER-SUPPLIER imaginé, CONFORMIST subi : échec possible | 89 |
| Forcer tout le monde en CONFORMIST | « la direction de SaaSOvation ne laissera aucune équipe forcer les autres » ; CUSTOMER-SUPPLIER engage le fournisseur | 94 |
| Répliquer les bases amont dans l'aval | « la réplication forcerait le système local à assumer des responsabilités indésirables » et créerait un SHARED KERNEL, donc pas d'autonomie | 100 |
| Croire que l'autonomie supprime la dépendance | le contexte cœur reste « downstream » des autres même s'il fonctionne seul | 99-100 |
| Utiliser un diagramme d'architecture comme carte | la carte n'est pas une topologie ; le cœur peut y figurer en bas | 90, 98-99 |
| Mettre deux équipes sur un contexte | langage divergent et mal défini | 72 |

### La lecture amont/aval

La métaphore est hydraulique : les activités en amont ont des effets sur les populations en aval, « que ce soit positif ou négatif » ; une ville peut polluer sans en souffrir (p. 99). D'où les étiquettes `U` et `D` sur chaque relation, et le fait que le CORE DOMAIN puisse être dessiné **en bas** : c'est un indice visuel de dépendance, pas une hiérarchie de valeur (p. 98-99).

### Le zoom et la Translation Map

SaaSOvation utilise, en amont, **OHS/PL** ; en aval, **ACL** sur les trois connexions (p. 100).

- Identité et accès est le plus en amont : il impacte Collaboration et Agile PM (p. 100).
- Collaboration est en amont d'Agile PM, qui dépend de son modèle et de ses services (p. 100).
- Agile PM reste autonome « autant que pratique », mais demeure en aval (p. 100).

Le zoom montre les objets de frontière (p. 102-106) : `CollaboratorService` (Domain Service, interface de l'ACL), `HTTPClient` (façade), `CollaboratorTranslator`, `UserResource` et `UserRoleAdapter` côté amont. La **Translation Map** (p. 103) explicite la conversion : un `User` dans le rôle `Moderator` devient un VALUE OBJECT `Moderator` — « un concept du modèle aval, pas du modèle amont » (p. 101).

Pour Agile PM, la synchronisation passe par des notifications d'événements : `NotificationResource`, log courant et archives, `MemberSynchronizer` → `MemberService.maintainMembers()` → `IdentityAccessNotificationAdapter` → `MemberTranslator` → `ProductOwner` ou `TeamMember` (p. 105-106).

Trois règles techniques qui sont aussi des règles de modèle :

1. **Minimalisme de l'état.** On ne copie que les attributs strictement nécessaires, pour limiter la synchronisation **et** parce que c'est un choix de modélisation (p. 104).
2. **Pas d'hybridation.** Si `ProductOwner` et `TeamMember` prennent trop de caractéristiques du `User` distant, ils deviennent « un `UserOwner` et un `UserMember` » sans qu'on l'ait décidé (p. 104).
3. **L'indisponibilité est un état.** `DiscussionAvailability` vaut `ADD_ON_NOT_ENABLED`, `NOT_REQUESTED`, `REQUESTED` ou `READY` ; le VALUE OBJECT protège ses usages et affiche un message adapté. « Contourner la cohérence à terme n'est en rien un bricolage. C'est juste un autre état valide qui doit être modélisé » (p. 108-109).

Un signal de traduction trop lourde : si l'objet traduit ressemble beaucoup à celui de l'autre modèle, « vous utilisez peut-être trop du contexte étranger » (p. 103).

---

## 8. Tableau récapitulatif — patterns stratégiques

| Pattern | Question à laquelle il répond | Erreur typique | Page |
|---|---|---|---|
| **DDD SCORECARD** | Ce projet mérite-t-il l'investissement DDD ? | noter un projet dont les experts s'ennuient, ou sous-estimer la complexité à venir | 10-12 |
| **DOMAIN** | Quel est le métier, et quel monde l'entoure ? | vouloir un modèle unique de toute l'entreprise | 44 |
| **SUBDOMAIN** | Quelles parties du problème faut-il traiter ? | confondre découpage logique et découpage du code | 45-46, 57 |
| **CORE DOMAIN** | Où le métier doit-il exceller ? | confier le cœur aux développeurs les moins expérimentés, ou le définir par la centralité apparente | 51, 61 |
| **SUPPORTING / GENERIC** | Que faut-il sans devoir y exceller ? | investir l'effort du cœur dans ce qui ne distingue pas le métier, ou oublier que ces sous-domaines restent importants | 52, 61 |
| **BOUNDED CONTEXT** | Où un terme a-t-il un sens unique ? | découper selon les composants techniques ou la charge des développeurs | 62, 70 |
| **UBIQUITOUS LANGUAGE** | De quoi parle l'équipe, exactement ? | prendre le jargon des experts pour le langage, ou le figer dans un glossaire | 21, 23 |
| **CONTEXT MAP** | Quelle relation réelle existe entre deux contextes ? | dessiner l'organisation rêvée ou l'architecture cible | 89-90 |
| **PROBLEM / SOLUTION SPACE** | Quoi résoudre, et avec quels modèles ? | traiter les sous-domaines comme des livrables logiciels | 57-59 |

---

## 9. Tableau récapitulatif — relations de context map

| Relation | Quand l'employer | Coût assumé | Page |
|---|---|---|---|
| **PARTNERSHIP** | les deux équipes réussissent ou échouent ensemble | planification coordonnée, intégration co-gérée, releases couplées | 92 |
| **SHARED KERNEL** | un petit sous-ensemble commun est identifié et les deux équipes veulent collaborer | noyau gelé sans consultation, intégration continue croisée ; « généralement évitée si possible » | 72, 92 |
| **CUSTOMER-SUPPLIER** | dépendance à sens unique, l'amont peut vivre sans l'aval, mais il existe une direction commune | négociation et budget des tâches aval ; engagement de l'amont | 92 |
| **CONFORMIST** | l'amont n'a aucune motivation à servir l'aval | l'aval est sans recours et adopte un modèle qu'il n'a pas choisi | 93 |
| **ANTICORRUPTION LAYER** | contrôle ou communication insuffisants pour les relations coopératives | couche de traduction défensive, à construire et maintenir | 93 |
| **OPEN HOST SERVICE** | un sous-système sert plusieurs clients et veut un protocole stable | protocole à concevoir ; traducteurs one-off pour les besoins isolés | 93 |
| **PUBLISHED LANGUAGE** | il faut un medium commun entre modèles, souvent avec OHS | langage à documenter et à maintenir ; combinaison fréquente avec OHS | 93 |
| **SEPARATE WAYS** | aucune relation fonctionnelle significative | intégration refusée ; le lien restera coûteux si le besoin apparaît | 93 |
| **BIG BALL OF MUD** | un existant mélangé qu'on ne peut pas démêler maintenant | aucune modélisation fine à l'intérieur ; risque de débordement | 93-94 |

Note de lecture : dans le cas SaaSOvation, OHS/PL en amont et ACL en aval **coexistent** — « ce n'est pas une contradiction » : l'aval garde les principes de l'isolation avec « moins de complexité que pour consommer un BIG BALL OF MUD » (p. 94).

---

## Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| Les objets du modèle n'ont que des getters et setters, et la logique est dans la couche au-dessus | Anémie confirmée ; « ce n'est pas un modèle de domaine du tout » | 14 |
| Personne ne sait dans quelles situations métier une méthode est appelée | « anemia-induced memory loss » ; l'intention est perdue en semaines | 17, 19 |
| Une méthode prend douze paramètres dont dix `null` | Un seul flux d'interface pour une douzaine de situations métier | 18-19, 24 |
| On ajoute un `if (x != null)` par paramètre pour « gérer » les cas | La méthode « peut fonctionner incorrectement de plus de façons qu'elle ne peut fonctionner correctement » | 18-19 |
| Les experts ne peuvent pas lire le code | « Il faudrait qu'ils soient programmeurs » : le modèle a échoué | 19 |
| Le glossaire est à jour, le code ne l'est pas | Le discours de l'équipe et le code sont les seules dénotations garanties | 23 |
| Les mêmes objets apparaissent à l'identique dans deux contextes | Probable erreur de modélisation, sauf SHARED KERNEL | 66 |
| Le contexte suit la structure des packages ou des JAR | La frontière est technique, pas linguistique | 70-71 |
| Deux équipes travaillent dans le même contexte | Langage divergent et mal défini | 72 |
| Les concepts de sécurité peuplent le modèle cœur | Deux modèles en un ; « les linguistiques sont fausses ici » | 53-54 |
| Un service cœur doit interroger un REPOSITORY d'un autre domaine pour agir | Le modèle est contaminé ; le concept manquant (`Author`) n'a pas été vu | 76 |
| La carte montre l'organisation souhaitée | Elle doit capturer le terrain existant | 89 |
| La relation réelle n'est pas celle qu'on croyait | CUSTOMER-SUPPLIER supposé, CONFORMIST subi : retard ou échec | 89 |
| Le contexte aval réplique la base amont | Responsabilités indésirables ; ce n'est plus de l'autonomie | 100 |
| L'objet traduit ressemble à s'y méprendre à l'objet distant | Trop de modèle étranger absorbé | 103 |
| La carte n'est plus commentée | Elle est « cachée en pleine vue », donc inutile | 91 |
| Le projet applique les patterns tactiques sans langage ni contexte | C'est du DDD-Lite ; bénéfice plafonné, dérive probable | 41 |

---

## Ce que le livre interdit

- **Utiliser DDD sur du CRUD pur.** « Ne gaspillez pas le temps et l'argent de votre entreprise avec DDD » (p. 11).
- **Prendre le jargon des experts pour l'UBIQUITOUS LANGUAGE.** Ce n'est ni le langage du métier, ni la terminologie du secteur, ni le jargon des experts (p. 20-21).
- **Imposer un langage unique à toute l'entreprise.** « Vous échouerez » (p. 25).
- **Conserver dans le contexte un concept absent du langage.** « S'il n'est pas dans votre UBIQUITOUS LANGUAGE, il ne devrait pas être introduit dans votre modèle » (p. 69).
- **Laisser un `if (param != null)` tenir lieu de règle métier.** La garde appartient au comportement de l'objet, pas au setter (p. 32-34).
- **Publier les événements de domaine depuis le client du modèle.** « Cela ferait fuir la logique du domaine hors du modèle. Mauvais » (p. 34).
- **Découper les contextes selon les composants techniques ou la répartition des tâches.** « Les composants techniques ne définissent pas le contexte » ; les fausses frontières fragmentent le langage (p. 70-71).
- **Mettre deux équipes sur un seul BOUNDED CONTEXT.** « Une seule équipe doit travailler dans un seul BOUNDED CONTEXT » (p. 71).
- **Dessiner la carte de l'avenir ou de l'architecture cible.** « Cartographiez le présent, pas le futur imaginé » (p. 89) ; ce n'est pas un diagramme de topologie (p. 90).
- **Appliquer une modélisation sophistiquée dans un BIG BALL OF MUD.** On trace la frontière, on nomme, et on surveille le débordement (p. 93-94).
