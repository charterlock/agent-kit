# Catalogue des patterns

Une ligne par pattern. **La colonne « s'abstenir » est la plus importante** : Evans consacre plus de texte aux précautions qu'aux recettes, et la plupart des dégâts du DDD viennent de patterns appliqués hors de leur condition.

Colonnes : **Question** = le symptôme qui doit déclencher la recherche ; **Utiliser** = la condition nécessaire ; **S'abstenir** = le signal d'arrêt.

---

## Partie I — Langage et modèle

| Pattern | Page | Question | Utiliser | S'abstenir |
|---|---|---|---|---|
| **UBIQUITOUS LANGUAGE** | 25 | Deux personnes emploient le même mot pour deux choses, ou deux mots pour la même chose | Le modèle existe et l'équipe est pluridisciplinaire | Jamais. C'est le seul pattern sans condition |
| **MODEL-DRIVEN DESIGN** | 38 | Le modèle vit dans un document, le code vit sa vie | Le domaine a une complexité réelle à maîtriser | Domaine trivial, CRUD, ou équipe sans accès aux experts |
| **HANDS-ON MODELERS** | 47 | Le modélisateur ne code pas, le codeur ne modélise pas | Toujours, dans une équipe qui pratique le DDD | Organisation où le code est sous-traité hors de portée |

---

## Partie II — Building blocks

| Pattern | Page | Question | Utiliser | S'abstenir |
|---|---|---|---|---|
| **LAYERED ARCHITECTURE** | 52 | Le code métier connaît HTTP, le SQL ou le framework | Il y a une logique de domaine à isoler | Application de saisie/affichage à règles rares → SMART UI assumée |
| **SMART UI** *(anti-pattern assumé)* | 57 | — | Projet simple, dominé par la présentation, équipe non formée à l'objet | Dès qu'il y a des règles qui se contredisent : « l'essentiel de ce livre n'est pas applicable » |
| **ENTITY** | 65 | Faut-il suivre cet objet dans le temps, malgré les changements d'attributs ? | L'identité a un sens métier (compte, commande, client) | Quand seuls les attributs comptent, ou quand l'identité est un artefact de la base |
| **VALUE OBJECT** | 70 | Deux instances interchangeables sont-elles équivalentes ? | L'objet décrit une mesure, un montant, une plage, une adresse dans un contexte donné | Quand l'objet a un cycle de vie ou une continuité à préserver |
| **SERVICE** | 75 | L'opération ne va ni à une ENTITY ni à un VALUE OBJECT | Trois critères cumulés : concept du domaine, interface en termes du modèle, sans état | Quand le comportement peut vivre dans un objet ; jamais comme fosse à procédures |
| **MODULES** | 79 | On ne sait plus où chercher, ou les concepts sont éparpillés | La cohésion conceptuelle est identifiable et raconte une histoire | Découpage par couche technique (`controllers`, `helpers`) ou par type de fichier |
| **AGGREGATE** | 89 | Deux modifications concurrentes peuvent casser une règle sans que personne ne le sache | Un invariant réel doit être vrai au commit | Pour « regrouper ce qui va ensemble » sans invariant ; frontière plus large que la contention réelle |
| **FACTORY** | 98 | La création est complexe, conditionnelle, ou cache une hiérarchie | Le client ne doit pas connaître les classes concrètes | Constructeur simple suffit (pas de hiérarchie, tous les attributs disponibles) |
| **REPOSITORY** | 106 | Il faut retrouver un objet sans traverser tout le graphe | Un accès global est réellement nécessaire, sur une **racine** | Par entité, pour les objets internes, ou comme passerelle SQL |

---

## Partie III — Modèle profond et design souple

| Pattern / technique | Page | Question | Utiliser | S'abstenir |
|---|---|---|---|---|
| **Knowledge crunching** *(pratique)* | 15 | Le modèle n'a pas été confronté à des scénarios réels | Toujours, avant de figer un modèle | Jamais — mais ne pas confondre avec des réunions sans code |
| **Breakthrough** *(événement)* | 136 | Les exigences inattendues compliquent sans cesse le design | On ne le provoque pas ; on pousse les leviers (langage, concepts explicites, design souple) | Chercher à tout prix une percée : « ce n'est pas une technique, c'est un événement » |
| **Implicit concepts** *(technique)* | 145 | Un mot du métier est absent du code, ou une zone du code est pénible | Il y a un expert accessible et du temps pour plusieurs essais | Quand la gêne vient d'un problème technique, pas du modèle |
| **SPECIFICATION** | 158 | La même règle apparaît en validation, en sélection et en construction | Un critère doit être testé sur un **autre** objet, ou composé | Règle interne à un seul objet (invariant) ; besoin d'un seul opérateur `if` |
| **INTENTION-REVEALING INTERFACES** | 172 | Il faut lire l'implémentation pour utiliser une classe | Toujours, sur les interfaces publiques du domaine | Jamais — c'est un standard, pas une option |
| **SIDE-EFFECT-FREE FUNCTIONS** | 175 | Impossible d'anticiper l'effet d'un appel | Calculs composables, valeur renvoyée | Quand l'opération **est** un changement d'état : alors une commande simple |
| **ASSERTIONS** | 179 | Une commande délègue et personne ne sait ce qu'elle garantit | Il y a des post-conditions utiles à énoncer | Quand l'assertion n'est pas exprimable sans décrire la procédure |
| **CONCEPTUAL CONTOURS** | 183 | Le découpage suit le code existant, pas le domaine | Un refactoring a révélé des axes de changement stables | Chercher une granularité uniforme « par principe » |
| **STANDALONE CLASSES** | 188 | Une classe de calcul traîne dix dépendances | Le calcul délicat peut s'isoler derrière peu de concepts | Si l'isolement « nivelle le modèle vers le bas » en primitives |
| **CLOSURE OF OPERATIONS** | 190 | Le client manipule des itérateurs, des boucles, des accumulateurs | Opération sur un VALUE OBJECT, dont le résultat est du même type | Sur une ENTITY dont le cycle de vie a un sens métier |
| **Declarative design** | 192 | Le code client devrait se lire comme une spécification | Comme **style** visé, à partir d'interfaces révélatrices et de fonctions pures | Framework déclaratif large : « un langage pas assez expressif » + « génération destructrice » |
| **Analysis patterns** | 207 | Un problème de modélisation classique se présente (comptabilité, inventaire) | Comme source d'idées et de vocabulaire, à adapter | Comme solution prête à l'emploi ; comme modèle importé hors contexte |
| **STRATEGY** *(domain pattern)* | 219 | Des `if` sur un critère de choix sont dispersés dans un service | Le choix est une politique métier réelle et explicite | Si c'est une variation purement technique, ou si une seule politique existe |
| **COMPOSITE** *(domain pattern)* | 223 | Il faut agréger récursivement une hiérarchie tout-partie | Vraie hiérarchie tout-partie **et** abstraction commune aux feuilles et conteneurs | Récursion commode sans parenté conceptuelle ; « un design pattern ne devrait être appliqué que lorsqu'il est nécessaire » |
| **FLYWEIGHT** *(hors domaine)* | 229 | Un VALUE OBJECT coûteux est instancié en masse | Option d'implémentation des VALUE OBJECTS uniquement | Jamais comme domain pattern : aucune correspondance conceptuelle |

---

## Partie IV — Design stratégique

### Frontières et intégration

| Pattern | Page | Question | Utiliser | S'abstenir |
|---|---|---|---|---|
| **BOUNDED CONTEXT** | 239 | Deux équipes croient partager un modèle et se contredisent | Dès qu'un modèle a une applicabilité limitée, sur un grand projet | Jamais, en principe — mais ne pas le confondre avec un MODULE ni en faire un découpage technique |
| **CONTINUOUS INTEGRATION** | 243 | Le modèle se fragmente à l'intérieur d'une équipe | Plusieurs personnes dans un même contexte | Entre contextes : la traduction n'a pas à suivre le même rythme |
| **CONTEXT MAP** | 244 | Personne ne sait où s'arrête chaque modèle | Toujours, sur un projet à plusieurs modèles — y compris les modèles implicites | Ne pas l'utiliser pour prescrire l'organisation cible, ni avant que la réalité ait changé |
| **SHARED KERNEL** | 251 | Deux équipes dupliquent et se coordonnent mal | Sous-ensemble commun identifié, technologies compatibles, coordination étroite possible | Technologies hétérogènes ; absence de processus d'intégration ; kernel instable |
| **CUSTOMER/SUPPLIER** | 252 | Dépendance à sens unique, l'aval subit les priorités de l'amont | Même management ou rôles client/fournisseur réels ; budget et tests d'acceptation possibles | Pas de direction commune : la relation sera fictive |
| **CONFORMIST** | 256 | L'amont ne veut pas collaborer, son design est raisonnablement compatible | Interface large, modèle amont acceptable, dépendance indispensable | Design amont franchement mauvais ou paradigme inutilisable → ACL |
| **ANTICORRUPTION LAYER** | 258 | Le modèle legacy « fuit » dans le nouveau | Grand écart conceptuel, intégration indispensable, interface petite ou système mal conçu | Interface propre et stable ; coût disproportionné par rapport au bénéfice (« Grande Muraille ») |
| **SEPARATE WAYS** | 261 | Y a-t-il vraiment besoin d'intégrer ? | Les trois « aucun » : pas d'appel, pas d'interaction d'objets, pas de partage de données | Si l'on pressent un besoin d'intégration futur structurant : la fusion sera très coûteuse |
| **OPEN HOST SERVICE** | 263 | Chaque consommateur demande un traducteur sur mesure | Ressource cohérente en SERVICES + nombre significatif d'intégrations | Un ou deux intégrateurs ; besoins trop idiosyncratiques |
| **PUBLISHED LANGUAGE** | 264 | Le langage d'échange se confond avec le modèle d'un acteur | Échanges multipartites, besoin de stabilité du medium | Si un standard existant convient : l'utiliser plutôt que créer |

### Distillation

| Pattern | Page | Question | Utiliser | S'abstenir |
|---|---|---|---|---|
| **CORE DOMAIN** | 282 | Tout semble également important, et le cœur est confié aux moins expérimentés | Toujours, sur un système qui doit différencier | Confondre cœur et « ce qui est gros » ou « ce qui est technique » |
| **GENERIC SUBDOMAINS** | 285 | Un sous-domaine ajoute de la complexité sans connaissance spécialisée | Concept cohésif, non motivateur, exprimable sans trace du métier | Si le sous-domaine est en réalité un différenciateur déguisé |
| **DOMAIN VISION STATEMENT** | 290 | La valeur du système ne se laisse pas expliquer sans étudier le modèle | Document d'une page, tôt, révisable | Y mettre l'UI, l'infra, les SLA : ce n'est plus une vision du cœur |
| **HIGHLIGHTED CORE** | 293 | Chaque développeur doit filtrer mentalement pour savoir ce qui est central | Document de 3-7 pages + marquage ; gouvernance par la consultation | Multiplier les sources d'information — « cela défait le but même » |
| **COHESIVE MECHANISMS** | 295 | Un mécanisme complexe noie le « quoi » sous le « comment » | Un formalisme reconnu (graphe, prédicats, arithmétique) résout ce que le modèle énonce | Mécanisme « fourre-tout » mêlant logique métier et calcul |
| **SEGREGATED CORE** | 298 | Un grand contexte critique a son cœur noyé dans le support | Décision collective, plusieurs refactorings acceptés | Équipe non coordonnée : « un individu ne peut agir unilatéralement » |
| **ABSTRACT CORE** | 305 | Même le cœur est trop détaillé pour être communiqué | Les interfaces polymorphes correspondent à des concepts fondamentaux | Déplacer mécaniquement les classes les plus référencées : « un désordre dénué de sens » |

### Structure à grande échelle

| Pattern | Page | Question | Utiliser | S'abstenir |
|---|---|---|---|---|
| **LARGE-SCALE STRUCTURE** | 308 | Les modules existent mais personne ne saisit l'ensemble | Système assez gros pour que le design perde sa cohérence | Système simple : « less is more » ; une structure mal ajustée est pire que rien |
| **EVOLVING ORDER** | 310 | L'architecture est un carcan dont les managers croient qu'elle est finie | Toujours, comme discipline de révision | Jamais d'architecture imposée en amont sur le domaine |
| **SYSTEM METAPHOR** | 312 | Une analogie concrète éclaire le système et oriente les décisions | L'analogie capture l'imagination et se révèle juste à l'usage | Analogie séduisante mais non pertinente ; « toutes les métaphores portent des bagages » |
| **RESPONSIBILITY LAYERS** | 315 | Certaines parties changent à des rythmes et pour des causes différentes | Strates naturelles, racontant une histoire du domaine, définies par les préoccupations des utilisateurs | Au-delà de quatre ou cinq couches ; layering déduit des seules dépendances |
| **KNOWLEDGE LEVEL** | 326 | Un méta-niveau rendrait le modèle configurable | Cas rare où la variabilité est réellement de nature méta | « Ce patron doit être utilisé avec parcimonie » — indirection, compétences, migrations |
| **PLUGGABLE COMPONENT FRAMEWORK** | 333 | Plusieurs applications matures du même domaine, besoin de composants interchangeables | ABSTRACT CORE au sein d'un SHARED KERNEL, modèle très mûr | « Ni la première structure du projet, ni la seconde » — le raffinement est gelé |

---

## Les cinq règles d'import, à appliquer avant d'employer un pattern

1. **Le pattern dit-il quelque chose du domaine conceptuel ?** Sinon, c'est de la technique, pas du DDD (p. 229).
2. **Est-ce une vraie parenté conceptuelle ?** Sinon, COMPOSITE, STRATEGY et les autres deviennent des détours (p. 223).
3. **Est-ce nécessaire maintenant ?** « Un design pattern ne devrait être appliqué que lorsqu'il est nécessaire » (p. 228).
4. **Quel est le coût assumé, et est-il écrit ?** Tout pattern échange de la liberté contre de la clarté (p. 260, 322).
5. **Le pattern est-il visible dans le dépôt ?** Une structure que rien ne montre n'est pas opérante (p. 304, 319).
