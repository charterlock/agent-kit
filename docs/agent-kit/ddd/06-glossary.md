# Glossaire

Deux sections : d'abord les définitions **du glossaire d'Evans** (p. 353-355), traduites et accompagnées d'une note d'usage ; ensuite les termes de pattern définis dans le corps du livre, avec leur page.

## Définitions de l'auteur (p. 353-355)

**AGGREGATE** — « Un amas d'objets associés traités comme une unité pour les changements de données. Les références externes sont restreintes à un membre de l'AGGREGATE, désigné comme la "racine", et un ensemble de règles de consistance s'applique à l'intérieur de ses frontières. »
*Usage* : la frontière est celle des **invariants et de la contention**, pas de la composition physique.

**analysis pattern** — « Un groupe de concepts qui représentent une construction courante en modélisation métier. Il peut ne concerner qu'un seul domaine ou en traverser plusieurs. »
*Usage* : un kit de fragments de modèle, pas une solution prête à l'emploi (p. 207, 217).

**ASSERTION** — « Un énoncé de ce qu'un élément de design doit faire, indépendamment de la façon dont il le fait. Idéalement, sous une forme implémentable dans le programme. »
*Usage* : post-conditions, pré-conditions, invariants. Ce qui décrit un **état** s'analyse ; ce qui décrit une procédure ne s'analyse pas.

**BOUNDED CONTEXT** — « Applicabilité délimitée d'un modèle particulier, de sorte que les membres de l'équipe aient une compréhension claire et partagée de ce qui doit être cohérent et de la façon dont cela se rapporte aux autres modèles dans d'autres contextes. »
*Usage* : ce n'est **pas** un MODULE (p. 239).

**client** — « Élément de programme qui appelle l'élément en cours de conception, en utilisant ses capacités. »
*Usage* : le « développeur client » est celui dont il faut préserver la charge mentale (p. 171).

**command** (aussi *modifier*) — « Une opération qui affecte un changement dans le système (par exemple en affectant une variable). Une opération qui crée un effet de bord. »
*Usage* : doit rester triviale et ne pas renvoyer de données du domaine (p. 175).

**CONCEPTUAL CONTOUR** — « La portée des classes, opérations et AGGREGATES est dictée par une distinction conceptuelle naturelle, en s'appuyant sur la cohérence sous-jacente du domaine lui-même pour que le design accueille plus naturellement le changement. »
*Usage* : le test est « contour du domaine » vs « expédient du code actuel » (p. 183).

**context** — « Le cadre dans lequel un mot ou un énoncé apparaît, qui détermine son sens. Voir BOUNDED CONTEXT. »

**CONTEXT MAP** — « Une représentation des BOUNDED CONTEXTS impliqués dans un projet et des relations **réelles** entre eux. »
*Usage* : décrit l'existant ; ne prescrit pas l'organisation cible (p. 245).

**cohesion** — « Accord et dépendance logiques ; comme la cohésion des idées. » (Locke, via Merriam-Webster.)

**CORE DOMAIN** — « La partie distinctive du modèle, centrale pour les objectifs de l'utilisateur, qui différencie l'application et la rend précieuse. »
*Usage* : doit être **petit**, visible, et confié aux meilleurs (p. 282).

**declarative design** — « Une forme de programmation dans laquelle une description précise de propriétés contrôle effectivement le logiciel. Une spécification exécutable. »
*Usage* : viser le **style** déclaratif, pas le framework déclaratif (p. 192-193).

**deep model** — « Une expression incisive des préoccupations premières des experts du domaine et de leur connaissance la plus pertinente, qui dépouille les aspects superficiels du domaine et les interprétations naïves. »

**distillation** — « Un processus de séparation des composants d'un mélange pour en extraire l'essence sous une forme qui la rend plus précieuse et plus utile. »

**domain** — « Une sphère de connaissance, d'influence ou d'activité. »

**domain expert** — « Un membre d'un projet logiciel dont le champ est le domaine de l'application, plutôt que le développement logiciel. Pas n'importe quel utilisateur : quelqu'un qui a une connaissance profonde du sujet. »

**domain layer** — « Le design et l'implémentation de la logique métier constituent la couche domaine. Le modèle de domaine est un ensemble de concepts. En model-driven design, les éléments logiciels correspondent directement à ces concepts. »

**design pattern** — « Descriptions d'objets et de classes qui communiquent, personnalisées pour résoudre un problème général de design dans un contexte particulier. » [GHJV 1995, p. 3]

**ENTITY** — « Un objet non fondamentalement défini par ses attributs, mais par un fil de continuité et d'identité. »

**FACTORY** — « Un mécanisme pour encapsuler une logique de création complexe et abstraire le type de l'objet créé du point de vue du client. »

**function** — « Une opération qui calcule et renvoie un résultat sans effet de bord observable. »

**immutable** — « Qui ne change jamais d'état observable après création. »

**implicit concept** — « Un concept nécessaire pour comprendre la signification d'un modèle ou d'un design, mais qui n'est jamais mentionné. »
*Usage* : les quatre sources pour le rendre explicite sont le langage, la gêne, les contradictions, la littérature (p. 145-155).

**INTENTION-REVEALING INTERFACE** — « Un design où les noms de classes, de méthodes et d'autres éléments transmettent le but originel du développeur qui les a créés, et leur valeur pour le développeur client. »

**invariant** — « Une assertion qui doit toujours être vraie, sauf pendant des situations spécifiquement transitoires comme le milieu de l'exécution d'une méthode, ou le milieu d'une transaction de base de données non validée. »
*Usage* : la formulation d'Evans fonde la règle « tout changement interne validé laisse les invariants satisfaits » (p. 91-92).

**iteration** — « Un processus dans lequel un programme est amélioré de façon répétée par petits pas. Un de ces pas. »

**large-scale structure** — « Un ensemble de concepts et/ou de règles de haut niveau qui établissent un motif de design pour un système entier. Un langage qui permet de discuter et de comprendre le système à grands traits. »
*Usage* : optionnelle ; une structure mal ajustée est pire que pas de structure (p. 311).

**LAYERED ARCHITECTURE** — « Un système de séparation des préoccupations d'un système, isolant entre autres une couche domaine. »

**lifecycle** — « Une séquence d'états qu'un objet traverse entre sa création et sa suppression, avec typiquement des contraintes assurant l'intégrité lors du passage d'un état à un autre. »

**model** — « Un système d'abstractions qui décrivent des aspects choisis d'un domaine et peuvent être utilisés pour résoudre des problèmes liés à ce domaine. »

**MODEL-DRIVEN DESIGN** — « Un design dans lequel un sous-ensemble d'éléments logiciels correspond aussi étroitement que possible à des éléments d'un modèle. Un processus de co-développement d'un modèle et d'une implémentation qui restent alignés. »

**modeling paradigm** — « Un style particulier de découpage de concepts dans un domaine, combiné à des outils pour créer des analogues logiciels de ces concepts (par exemple la programmation orientée objet et la programmation logique). »

**REPOSITORY** — « Un objet globalement accessible responsable de la recherche et de la récupération d'un objet précédemment créé et stocké. »
*Note* : le glossaire imprime par erreur, sous ce nom, la définition de *responsibility* ; la définition ci-dessus est la bonne (p. 108).

**responsibility** — Le glossaire donne ici : « un mécanisme pour encapsuler le stockage, la récupération et la recherche, qui émule une collection d'objets » — c'est en fait la définition du REPOSITORY. La notion de responsabilité utilisée dans le livre est celle de **Responsibility-Driven Design** : un objet répond d'un ensemble cohérent d'obligations.

**SERVICE** — « Une opération offerte comme une interface qui se tient seule dans le modèle, sans encapsuler d'état. »

**side effect** — « Tout changement observable d'état résultant d'une opération, même une mise à jour délibérée. »

**SIDE-EFFECT-FREE FUNCTION** — voir **function**.

**STANDALONE CLASS** — « Une classe qui peut être comprise et testée sans référence à aucune autre, excepté les primitives du système et les bibliothèques de base. »

**stateless** — « Tout client peut utiliser n'importe quelle instance d'un élément sans état, sans égard à l'historique individuel de l'instance. Peut utiliser de l'information globalement accessible, et même la modifier (avoir des effets de bord), mais ne détient aucun état privé affectant son comportement. »
*Usage* : condition du SERVICE ; permet aussi de partager les STRATEGIES (p. 222).

**strategic design** — « Décisions de modélisation et de design qui s'appliquent à de grandes parties du système. Le design stratégique aide à gérer de grands systèmes. Ces décisions affectent tout le projet et doivent être prises au niveau de l'équipe. »

**supple design** — « Un design souple met la puissance inhérente à un modèle profond entre les mains du développeur client, pour permettre des expressions naturelles, claires et flexibles qui donnent des résultats attendus de façon robuste. Il s'appuie sur ce même modèle profond pour rendre le design facile à mouler et remouler par l'implémenteur, afin d'accueillir de nouveaux éclairages. »

**UBIQUITOUS LANGUAGE** — « Un langage structuré autour du modèle de domaine, et utilisé par tous les membres de l'équipe pour relier toutes les activités de l'équipe au logiciel. »

**unification** — « Cohérence interne d'un modèle telle que chaque terme soit non ambigu et qu'aucune règle ne contredise une autre. »

**VALUE OBJECT** — « Un objet qui décrit une caractéristique ou un attribut, mais ne porte aucun concept d'identité. »

**WHOLE VALUE** — « Un objet qui modélise un concept unique et complet. »

---

## Termes de pattern définis dans le corps du livre

| Terme | Définition opérationnelle | Page |
|---|---|---|
| **ABSTRACT CORE** | Factoriser les concepts les plus fondamentaux en interfaces, et les placer dans un package de cœur que les packages spécialisés référencent | 305 |
| **ANTICORRUPTION LAYER** | Couche d'isolation qui offre la fonctionnalité dans les termes de **notre** modèle, et traduit en interne | 258 |
| **ASSERTIONS** | Énoncer post-conditions et invariants ; les tester si le langage ne les code pas | 179 |
| **CLOSURE OF OPERATIONS** | Opération dont le type de retour est celui des arguments (ou de l'implémenteur) | 190 |
| **COHESIVE MECHANISMS** | Isoler un mécanisme de calcul conceptuellement cohésif dans un framework léger, derrière une interface révélant l'intention | 295 |
| **COMPOSITE** (domain pattern) | Hiérarchie tout-partie où feuilles et conteneurs répondent aux mêmes questions, avec symétrie rigoureuse | 223 |
| **CONFORMIST** | Adhérer servilement au modèle amont pour supprimer la traduction | 256 |
| **CONTINUOUS INTEGRATION** | Fusion fréquente du code **et** des concepts, avec tests automatisés, à l'intérieur d'un contexte | 243 |
| **CUSTOMER/SUPPLIER** | Relation client/fournisseur explicite, avec budget et tests d'acceptation co-développés | 252 |
| **DOMAIN VISION STATEMENT** | Une page sur le cœur et sa proposition de valeur, sans infrastructure ni UI | 290 |
| **EVOLVING ORDER** | Laisser la structure à grande échelle évoluer avec l'application ; ne pas sur-contraindre le détail | 310 |
| **GENERIC SUBDOMAINS** | Factoriser les sous-domaines cohésifs non motivateurs, sans trace du métier | 285 |
| **HIGHLIGHTED CORE** | Rendre le cœur visible dans le dépôt (document de distillation, marquage, gouvernance) | 293 |
| **KNOWLEDGE LEVEL** | Méta-niveau décrivant et contraignant le modèle de base ; à utiliser avec parcimonie | 326 |
| **LARGE-SCALE STRUCTURE** | Motif de règles couvrant le système, permettant de situer une partie sans en connaître le détail | 308 |
| **OPEN HOST SERVICE** | Protocole de SERVICES ouverts à tous les intégrateurs, complété par des traducteurs one-off | 263 |
| **PLUGGABLE COMPONENT FRAMEWORK** | ABSTRACT CORE au sein d'un SHARED KERNEL, avec hub ; ni première ni seconde structure | 333 |
| **PUBLISHED LANGUAGE** | Langage d'échange documenté et stable, distinct du modèle de l'hôte | 264 |
| **RESPONSIBILITY LAYERS** | Strates naturelles du domaine érigées en responsabilités larges ; au plus quatre ou cinq | 315 |
| **SEGREGATED CORE** | Refactoriser pour séparer le cœur du support, en renforçant la cohésion du cœur | 298 |
| **SEPARATE WAYS** | Déclarer deux contextes sans connexion | 261 |
| **SHARED KERNEL** | Sous-ensemble de modèle partagé, à statut spécial, avec tests croisés | 251 |
| **SPECIFICATION** | VALUE OBJECT de type prédicat, qui énonce une contrainte sur l'état d'un **autre** objet | 158 |
| **STRATEGY** (domain pattern) | Factoriser la partie variable d'un processus dans un objet séparé, pour exprimer une politique | 219 |
| **SYSTEM METAPHOR** | Analogie concrète adoptée comme structure à grande échelle, révisable et abandonnable | 312 |

## Faux amis et confusions à signaler en revue

| Confusion | Correction | Page |
|---|---|---|
| BOUNDED CONTEXT = MODULE | Le MODULE est un mécanisme d'implémentation ; le contexte est une décision conceptuelle et organisationnelle | 239 |
| ENTITY = objet avec un `id` | L'identité est une **signification** qu'on superpose parce qu'elle est utile au modèle | 67 |
| VALUE OBJECT = objet simple | Il peut être complexe, référencer des ENTITIES, et porter beaucoup de logique | 71 |
| AGGREGATE = transaction | L'agrégat borne les invariants ; il ne définit pas la transaction technique | 91 |
| REPOSITORY = DAO | Un repository n'expose ni SQL ni requêtes arbitraires ; il donne l'illusion d'une collection | 108 |
| SERVICE = `-Manager` | Un service est une opération sans état, nommée dans le langage du domaine | 75 |
| SPECIFICATION = règle de validation | Elle sert aussi à la **sélection** et à la **construction à la demande** | 159 |
| Invariant = ASSERTION | L'invariant porte sur **son propre** état et est garanti ; la spécification **constate** un état étranger | 156, 158 |
| CONTEXT MAP = diagramme de déploiement | Elle décrit les modèles et leurs relations réelles, pas l'infrastructure | 244 |
| SHARED KERNEL = bibliothèque commune | Statut spécial, consultation obligatoire, tests des deux équipes | 251 |
| CONFORMIST = faiblesse | C'est un choix économique explicite, souvent le bon, rarement choisi | 256 |
