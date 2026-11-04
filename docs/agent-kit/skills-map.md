# Carte des skills — qui possède quoi

Ce fichier ne remplace aucun skill. Il sert à **choisir** le bon skill, à **savoir lequel fait autorité** quand deux se croisent, et à éviter les chargements inutiles.

## Principe

**Un skill = une question.** Un skill peut mentionner un sujet voisin, mais il doit déléguer la décision qui ne lui appartient pas. Quand deux skills parlent du même objet, la priorité se règle par le **niveau** (unité, composant, contexte) ou par le **type de décision** (qualité, transformation, cycle, frontière).

## Qui possède quoi

| Skill | Question à laquelle il répond | Il possède | Il délègue |
|---|---|---|---|
| `build-trap` | Est-ce qu'on **livre de la valeur**, ou juste des features ? | build trap, output contre outcome, quatre modes d'organisation (sales-led, visionary-led, technology-led, product-led), cadre stratégique à quatre niveaux (vision → intention stratégique → initiative produit → option), product kata | formuler la métrique → `framing-outcomes` ; carte but→acteurs→livrables → `impact-mapping` ; hypothèse et test → `testing-assumptions` ; cycle de construction → `tdd-by-example` |
| `framing-outcomes` | Quel **résultat** poursuivre, et comment le mesurer ? | outcome contre output, business/product/usage, leading contre lagging, négociation avec le leadership, objectif d'apprentissage contre objectif de performance, health metrics | découverte des opportunités → `mapping-opportunities` ; découpe en stories → `user-stories` ; instrumentation → hors kit (ch. 11) |
| `clean-code` | Ce code est-il lisible et sain **au niveau de l'unité** ? | noms, fonctions, commentaires, formatage, classes, erreurs, qualité des tests, smells de Martin, concurrence locale | cycle TDD → `tdd-by-example` ; mechanics → `refactoring` ; frontières de composants → `clean-architecture` ; modèle métier → `ddd` |
| `refactoring` | Comment changer la structure **sans changer le comportement** ? | smells de Fowler, mechanics, deux chapeaux, préservation, rythme des petits pas | quand écrire le test → `tdd-by-example` ; qualité unitaire → `clean-code` ; frontière architecturale → `clean-architecture` |
| `legacy-code` | Comment changer du code **qui n'a pas de tests** ? | Edit and Pray vs Cover and Modify, sensing/separation, seams et enabling points, Sprout/Wrap, Preserve Signatures, characterization tests, effect sketches, pinch points, 24 techniques de cassage de dépendance | transformation sous filet → `refactoring` ; prochain test unitaire → `tdd-by-example` ; entrée en test-first → `outside-in-tdd` |
| `tdd-by-example` | Quel test écrire **maintenant**, et comment rester rouge/vert ? | cycle, Test List, Fake It/Triangulate/Obvious, tailles de pas, doubles, fin de session | qualité d'un test existant → `clean-code` ; mechanics de refactoring → `refactoring` |
| `user-stories` | Cette story est-elle **prête**, et faut-il la **découper** ? | trois aspects d'une story, INVEST, readiness, slice the cake, compound/complex stories, catalogue des smells de Cohn | test d'acceptation → `outside-in-tdd` ; geste de découpe → `story-slicing` ; cycle unitaire → `tdd-by-example` ; qualité du code → `clean-code` |
| `story-slicing` | Ce travail est trop gros : **où et comment le couper** ? | coupe verticale, tranche par outcome, découpe par critère d'acceptation, Good-Better-Best, walking skeleton fonctionnel, découpe juste-à-temps | readiness → `user-stories` ; choix de l'opportunité → `prioritizing-opportunities` ; scénario et branches → `use-cases` ; test d'acceptation → `outside-in-tdd` |
| `testing-assumptions` | Quelle **hypothèse** risque le plus, et quel est le **plus petit test** qui la tranche ? | cinq catégories (désirabilité, viabilité, faisabilité, utilisabilité, éthique), story map du solution, pré-mortem, arbre remonté, carte des hypothèses, seuil en personnes, triangulation | choix de l'opportunité → `prioritizing-opportunities` ; production des solutions → `generating-solutions` ; entretiens → `conducting-weekly-customer-interviews` ; test d'acceptation → `outside-in-tdd` |
| `scrum` | À qui revient cette **décision**, et quel artefact ou événement la rend inspectable ? | trois redevabilités (Developers, Product Owner, Scrum Master), cinq événements et leurs timeboxes, trois artefacts et leurs engagements (Product Goal, Sprint Goal, DoD), immutabilité du cadre | readiness → `user-stories` ; découpe → `story-slicing` ; scénario → `use-cases` ; test d'acceptation → `outside-in-tdd` ; résultat produit → `framing-outcomes` ; architecture → `architecture-practice` |
| `conducting-weekly-customer-interviews` | Comment garder un **contact client réel**, chaque semaine ? | cadence hebdomadaire, récit d'expérience vécue, snapshot | synthèse en arbre → `mapping-opportunities` ; travail visé → `defining-core-functional-jobs` |
| `mapping-opportunities` | Comment **structurer l'espace des opportunités** ? | opportunité en besoin, relations parent/enfant/frère, indépendance des branches, inventaire en trois questions, juste assez de structure, anti-patterns | résultat poursuivi → `framing-outcomes` ; collecte des récits → `conducting-weekly-customer-interviews` ; priorisation → `prioritizing-opportunities` |
| `prioritizing-opportunities` | Quelle **branche** travailler maintenant ? | une cible à la fois, comparaison entre sœurs, descente au nœud feuille, quatre facteurs, refus du scoring, décision réversible et timeboxée | structure de l'arbre → `mapping-opportunities` ; génération de solutions → `generating-solutions` ; tests → hors kit |
| `generating-solutions` | Comment produire **trois candidates** comparables ? | 15 à 20 idées, idéation seule puis partage, filtrage avant vote, vote par points, champions, refus du brainstorming collectif | choix de l'opportunité → `prioritizing-opportunities` ; hypothèses et tests → hors kit (ch. 9-10) |
| `defining-core-functional-jobs` | Quel **travail** le client cherche-t-il à accomplir ? | trois exécutants, job fonctionnel, six types de besoins, format verbe + objet + contexte, refus du job trop étroit ou trop large | job map et outcomes → `mapping-jobs` ; résultat produit → `framing-outcomes` ; découpe en stories → `user-stories` |
| `mapping-jobs` | Comment décomposer ce travail en **outcomes mesurables** ? | job map en huit étapes, vue des besoins, structure direction + métrique + objet + contexte, 50-150 outcomes, actif durable | formulation du job → `defining-core-functional-jobs` ; priorisation par opportunité → hors kit |
| `impact-mapping` | Quel **impact** doit changer, chez quel acteur, par quel livrable ? | objectif de jalon SMART et mesuré, acteurs primaires/secondaires/hors scène, impacts aidants et bloquants, livrables comme options, budget d'apprentissage, critère d'arrêt, erreurs nommées (Jumper, Astronaut…) | choix du résultat → `framing-outcomes` ; test d'hypothèse → `testing-assumptions` ; readiness → `user-stories` ; découpe → `story-slicing` ; scénario → `use-cases` ; redevabilités → `scrum` |
| `use-cases` | Comment écrire ce comportement en **scénario complet** — à quel niveau, avec quelles branches ? | niveau de but (bleu, blanc, indigo), portée de conception, scénario nominal, extensions et réparation des échecs, liste acteur-but, tests de qualité | découpe et readiness → `user-stories` ; test d'acceptation → `outside-in-tdd` ; cycle unitaire → `tdd-by-example` ; interface → conception, hors exigences |
| `outside-in-tdd` | **Par où commencer** une fonctionnalité, et **quand est-elle finie** ? | WALKING SKELETON, test d'acceptation en langage métier, double boucle, mocks aux frontières, design qui émerge des messages | découpe de la story → `user-stories` ; cycle unitaire → `tdd-by-example` ; qualité d'un test → `clean-code` ; direction des dépendances → `clean-architecture` |
| `mutation-testing` | Mes tests **détectent-ils un défaut**, ou seulement exécutent-ils le code ? | mutant, kill fort/faible, mutant équivalent, score de mutation, opérateurs par langage, mutation sélective, subsumption | cycle TDD → `tdd-by-example` ; qualité d'un test → `clean-code` ; test d'acceptation → `outside-in-tdd` ; testabilité → `clean-architecture` |
| `clean-architecture` | Dans quel sens doivent pointer les dépendances, et **où tracer une frontière** ? | Dependency Rule, composants, SOLID au niveau architecture, Humble Object, détails | SRP de classe → `clean-code` ; modèle/contextes → `ddd` ; couches DDD → `ddd-tactical` |
| `architecture-practice` | Comment **concevoir, documenter et évaluer** une architecture (HLD) ? | pilotes architecturaux, scénarios de qualité, structures module/C&C/allocation, vues, rationale, ADD, ATAM, évaluation légère | direction des dépendances → `clean-architecture` ; modèle métier → `ddd` ; mécanismes de résilience → `resilience` ; exigences → `user-stories`/`use-cases` |
| `enterprise-persistence` | Où mettre la logique métier, et comment la persister sans coupler le domaine ? | choix du style (Transaction Script, Domain Model, Table Module, Service Layer), Data Mapper, Unit of Work, Identity Map, Lazy Load, mapping structurel (clés, associations, LOB, héritage), verrous hors ligne | invariants et frontière transactionnelle → `ddd-implementing` ; pattern REPOSITORY → `ddd-tactical` ; Dependency Rule → `clean-architecture` ; qualité du code → `clean-code` |
| `resilience` | Que fait le système **quand une dépendance tombe**, et comment empêcher la panne de se propager ? | points d'intégration, threads bloqués, cascades, timeouts, disjoncteur, compartiments, régime permanent, échec rapide, poignée de main, middleware découplant | direction des dépendances → `clean-architecture` ; sagas et messaging → `ddd-integrating` ; qualité du code → `clean-code` |
| `ddd` | Par où commencer en DDD, et **quel skill DDD charger** ? | filtre, invariants, routage, diagnostic, format de secours | tout le détail → skills `ddd-*` |
| `ddd-tactical` | Qu'est-ce qu'un pattern DDD, et **quels invariants porte-t-il** ? | définitions ENTITY/VALUE OBJECT/SERVICE/MODULE/AGGREGATE/FACTORY/REPOSITORY, règles d'agrégat, SPECIFICATION (renvoi), couches | découpe dans le code réel → `ddd-implementing` ; SPECIFICATION détaillée → `ddd-deep-modeling` ; frontières de contexte → `ddd-strategic` |
| `ddd-implementing` | Comment **tenir ces patterns dans du code réel** ? | quatre règles de Vernon, frontière transactionnelle, identité, persistance des VALUE OBJECTS, repository orienté collection, service applicatif | définitions → `ddd-tactical` ; intégration → `ddd-integrating` ; Dependency Rule → `clean-architecture` |
| `ddd-strategic` | **Combien de modèles**, et quelle relation entre eux ? | BOUNDED CONTEXT, CONTEXT MAP, relations, distillation, LARGE-SCALE STRUCTURE | câblage/transport → `ddd-integrating` ; frontière de composant → `clean-architecture` |
| `ddd-integrating` | Comment **câbler deux contextes** ? | REST/messaging, ACL d'implémentation, Domain Events, sagas, CQRS, event sourcing | choix de la relation → `ddd-strategic` ; règles d'agrégat → `ddd-implementing` |
| `ddd-deep-modeling` | Le modèle **dit-il vraiment quelque chose** ? | knowledge crunching, sources de concepts implicites, percées, contraintes, SPECIFICATION, design souple | définitions de patterns → `ddd-tactical` ; stratégie → `ddd-strategic` ; architecture → `clean-architecture` |

## Frontière produit / fabrication

La décision produit est **sourcée par quatre livres** (`docs/agent-kit/escaping-the-build-trap/`, `docs/agent-kit/continuous-discovery/`, `docs/agent-kit/jtbd/`, `docs/agent-kit/impact-mapping/`). La frontière sépare **décider quoi construire** de **construire et le prouver**.

| La question posée | Autorité |
|---|---|
| Est-ce qu'on livre de la valeur, ou juste des features ? | `build-trap` |
| Quel travail le client cherche-t-il à accomplir ? | `defining-core-functional-jobs` puis `mapping-jobs` |
| Quel résultat poursuivre, et comment le mesurer ? | `framing-outcomes` |
| Comment structurer l'espace des opportunités ? | `mapping-opportunities` |
| Quelle opportunité travailler maintenant, et avec quelles solutions ? | `prioritizing-opportunities` puis `generating-solutions` |
| Quelle hypothèse risque le plus, et quel est le plus petit test ? | `testing-assumptions` |
| Quel impact doit changer, chez quel acteur, par quel livrable ? | `impact-mapping` |
| Cette story est-elle prête, et comment la découper ? | `user-stories` puis `story-slicing` |
| Ce travail est trop gros — où et comment le couper ? | `story-slicing` |
| À qui revient cette décision, et quel artefact la rend inspectable ? | `scrum` |
| Quel scénario, à quel niveau, avec quelles branches ? | `use-cases` |
| Par où entrer dans le code, et quand est-ce fini ? | `outside-in-tdd` |
| Ce code est-il sain, et cette frontière est-elle au bon endroit ? | `clean-code`, `clean-architecture`, `refactoring` |
| Mes tests détecteraient-ils un défaut, ou seulement exécutent-ils le code ? | `mutation-testing` |
| Quelles structures documenter et comment les évaluer ? | `architecture-practice` |

**Trois règles d'arbitrage.**

1. **La valeur ne se prouve pas par la structure.** Un skill de découverte ne tranche jamais une question de découpe de code ; un skill de fabrication ne tranche jamais « faut-il construire ceci ».
2. **Tous les skills citent des pages d'un fichier source paginé.** Une règle sans source livresque n'a pas sa place dans un skill : elle serait invérifiable, donc indiscutable.
3. **Un seul propriétaire par artefact.** Un PRD appartient à la découverte et à la décision du PO ; un backlog et ses scénarios appartiennent à `user-stories` et `use-cases`. Aucun artefact n'est co-produit par les deux familles.

## Les frontières chaudes — et l'arbitrage

| Sujet | Skills concernés | Risque de collision | Arbitrage |
|---|---|---|---|
| **Tests** | `clean-code`, `tdd-by-example`, `refactoring`, `legacy-code` | Quatre skills parlent de tests avec des intentions différentes. | `tdd-by-example` décide **quand** écrire le test et **comment** progresser ; `clean-code` décide ce qu'est un **bon test** (nom, F.I.R.S.T., un concept) ; `refactoring` exige une couverture **avant** de changer la structure ; `legacy-code` décide **comment obtenir** cette couverture quand elle n'existe pas (caractérisation, cassage de dépendance). |
| **Story, scénario, test d'acceptation** | `user-stories`, `use-cases`, `outside-in-tdd` | Le mot « scénario » a trois sens. | `user-stories` : le scénario de Cohn est un récit d'interaction, plus large qu'une story (p. 141-143). `use-cases` : le scénario de Cockburn est **une séquence d'interactions sous condition**, membre d'un cas d'usage qui porte toutes les séquences d'un but (p. 17, 42). `outside-in-tdd` : le « scénario » du kit est un test d'acceptation (`Étant donné / Quand / Alors`), ce que Cohn appelle *acceptance test* (p. 67). Ne pas citer le chapitre 12 pour refuser des tests d'acceptation, ni prendre un cas d'usage complet pour un test unique. |
| **Découpe et readiness** | `user-stories`, `story-slicing` | « découper une story » et « rendre une story prête » se ressemblent ; Cohn et Patton donnent des gestes différents. | `user-stories` juge la **readiness** (INVEST, smells de Cohn) ; `story-slicing` produit la **tranche** (verticale, évaluable, juste-à-temps). Une story peut être prête et mal découpée ; une tranche peut être bien découpée et pas prête. |
| **Opportunité** | `mapping-opportunities`, `prioritizing-opportunities`, `story-slicing` | Patton emploie « opportunity » pour un lot de travail candidat ; Torres pour un besoin non résolu. | `mapping-opportunities` possède la structure de l'espace des besoins ; `prioritizing-opportunities` choisit la branche ; `story-slicing` reçoit une opportunité **déjà choisie** et la découpe. |
| **Walking skeleton** | `story-slicing`, `outside-in-tdd` | Le même mot désigne deux preuves différentes. | `story-slicing` possède la tranche **planifiée** qui expose un risque technique (Patton p. 55) ; `outside-in-tdd` possède le squelette **testé** qui prouve que la fonctionnalité est branchée (GOOS). Un squelette fonctionnel n'est pas un test d'acceptation. |
| **Test d'hypothèse et test d'acceptation** | `testing-assumptions`, `outside-in-tdd` | Deux « tests » qui ne prouvent pas la même chose. | `testing-assumptions` mesure un **comportement humain ou un fait de marché avant de construire**, avec un seuil en personnes ; `outside-in-tdd` prouve qu'un **code construit** fait ce qui a été promis, en rouge puis vert. Un test d'acceptation vert ne valide aucune hypothèse produit ; un test d'hypothèse ne remplace aucun test logiciel. |
| **Carte d'impact et carte d'hypothèses** | `impact-mapping`, `testing-assumptions` | Les deux parlent d'hypothèses et de mesures. | `impact-mapping` possède la **chaîne causale** objectif → acteurs → impacts → livrables : chaque trait est une hypothèse, et le budget d'apprentissage borne l'expérimentation (p. 40, 97). `testing-assumptions` possède la **priorisation du risque** et la conception du plus petit test avec son seuil. Une carte d'impact n'est pas un plan de test ; un test n'est pas une justification de livrable. |
| **Goal, outcome, impact** | `framing-outcomes`, `impact-mapping` | Trois mots qui se traduisent mal l'un par l'autre. | `framing-outcomes` choisit le résultat business ou produit à poursuivre et négocie sa mesure ; `impact-mapping` possède le **goal de jalon** (résultat business, p. 18-20) et l'**impact** (changement de comportement d'un acteur, p. 24-26). Le *product outcome* de Torres ressemble à un impact d'Adzic ; le goal d'Adzic est un résultat business, pas un outcome. |
| **Output et outcome** | `build-trap`, `framing-outcomes` | Le même mot « outcome » à deux échelles : le diagnostic d'organisation et la formulation d'une métrique. | `build-trap` possède le **diagnostic organisationnel** (output contre outcome, le cadre stratégique vision → intention → initiative → option qui relie une feature à un outcome business, Perri p. 1, 12, 75) ; `framing-outcomes` possède la **formulation de la métrique** une fois l'outcome choisi (business/product/usage, leading/lagging, négociation). Le build trap se **diagnostique** ; l'outcome se **mesure**. |
| **Livrable, story, tranche** | `impact-mapping`, `user-stories`, `story-slicing` | Le niveau 3 ressemble à un backlog. | `impact-mapping` possède le **livrable optionnel** de haut niveau et son test d'appartenance (p. 28, 66) ; `user-stories` possède le format et la readiness d'une story ; `story-slicing` possède le geste de découpe. Un livrable cartographié n'est ni une story prête ni une tranche livrable. |
| **Acteur et exécutant du job** | `impact-mapping`, `defining-core-functional-jobs` | Adzic cite Ulwick au niveau « How? ». | `defining-core-functional-jobs` possède le **travail** que le client cherche à accomplir, indépendant d'un acteur ; `impact-mapping` possède le **changement de comportement d'un acteur nommé** vers un objectif de jalon (p. 21-25). Un job n'est pas un acteur, et un outcome de job n'est pas un impact de carte. |
| **Niveau de but et découpe** | `user-stories`, `use-cases` | Découper une story et choisir un niveau de but se ressemblent. | `user-stories` découpe un **lot de travail** (INVEST, slice the cake). `use-cases` choisit **l'altitude d'une description** (bleu, blanc, indigo) et refuse de mélanger deux buts dans un cas d'usage. Une story peut demander plusieurs cas d'usage ; un cas d'usage peut servir plusieurs stories. |
| **TDD interne et TDD externe** | `tdd-by-example`, `outside-in-tdd` | Deux boucles, deux livres, un seul cycle apparent. | `outside-in-tdd` décide **par où entrer** (test d'acceptation, WALKING SKELETON) et **quand la fonctionnalité est finie** ; `tdd-by-example` décide **le prochain test unitaire** et la taille du pas. Ne pas fusionner : un test d'acceptation ne remplace pas un test unitaire (GOOS p. 40), et une Test List unitaire ne dit pas si la fonctionnalité est finie. |
| **Qualité d'un test** | `clean-code`, `tdd-by-example`, `outside-in-tdd` | Trois grilles de lecture pour un même test. | Répartition stricte : `clean-code` juge le test **comme unité de code** (nom, taille, un concept, duplication, F.I.R.S.T., p. 121-133) ; `tdd-by-example` juge **le pas du cycle** (rouge d'abord, plus petit vert, duplication retirée) ; `outside-in-tdd` juge **la spécification d'une fonctionnalité** (acceptation, suites, diagnostic, critère de fin, GOOS ch. 21). Une seule grille par passe. |
| **Couverture et sensibilité** | `clean-code`, `mutation-testing` | « Couvert » et « détecté » sont confondus. | `clean-code` (T2) dit **quel code a été exécuté** (couverture, sans seuil, p. 313-314) ; `mutation-testing` dit **si un défaut serait détecté** (mutants, score, p. 325). Une couverture à 100 % ne prouve pas la sensibilité ; un score de mutation ne mesure pas l'exécution. |
| **VALUE OBJECT et VALUE TYPE** | `ddd-tactical`, `outside-in-tdd` | Deux noms pour un même concept, deux livres. | Le concept est le même : objet sans identité, comparé par sa valeur. `ddd-tactical` possède le pattern et ses contraintes (p. 71-72) ; `outside-in-tdd` possède son usage dans le design piloté par les tests (GOOS p. 59-60). Ne pas présenter l'un comme une variante de l'autre. |
| **Smells** | `clean-code`, `refactoring` | Deux catalogues différents, souvent confondus. | `refactoring` = 22 smells de Fowler + mechanics nommées. `clean-code` = 66 heuristiques de Martin (ch. 17). Fowler sert à **choisir une transformation** ; Martin sert à **nommer un symptôme de revue**. Ne pas mélanger les numérotations. |
| **Frontières** | `clean-code`, `clean-architecture`, `ddd-strategic` | Trois échelles de « frontière ». | `clean-code` : frontière avec une API tierce (adapter, learning test). `clean-architecture` : frontière entre composants et sens des dépendances. `ddd-strategic` : frontière entre modèles (BOUNDED CONTEXT). Traiter d'abord l'échelle demandée. |
| **Architecture de code et architecture de système** | `clean-architecture`, `architecture-practice` | Les deux parlent d'« architecture » sans décrire le même objet. | `clean-architecture` décide **où va la dépendance dans le code** (Dependency Rule, frontières de composants). `architecture-practice` décide **quelles structures documenter et comment les évaluer** (vues, pilotes, rationale). Un HLD n'est pas un diagramme de dépendances ; un diagramme de dépendances n'est pas un HLD. |
| **Classes vs agrégats** | `clean-code`, `ddd-tactical`, `ddd-implementing` | Un AGGREGATE peut ressembler à une « grosse classe » ; le SRP semble dire de la découper. | Le SRP s'applique aux **classes** ; l'AGGREGATE est une **frontière de consistance transactionnelle**. On ne découpe pas un agrégat pour satisfaire « classe petite » ; on ne justifie pas une god class par « c'est un agrégat ». |
| **Modèle et architecture** | `ddd-*`, `clean-architecture` | Le domaine doit-il connaître le framework ? Les couches DDD suffisent-elles ? | `ddd` possède le modèle et les invariants ; `clean-architecture` possède la direction des dépendances. Les deux doivent converger : un modèle DDD qui importe l'infrastructure viole la Dependency Rule. |
| **Persistance** | `ddd-implementing`, `enterprise-persistence`, `clean-architecture` | Trois skills parlent de la base avec des intentions différentes : frontière d'agrégat, mécanismes, direction des dépendances. | `ddd-implementing` possède la frontière transactionnelle et le REPOSITORY orienté agrégat ; `enterprise-persistence` possède le **style de domaine** et les mécanismes (Data Mapper, Unit of Work, Identity Map, Lazy Load, verrous hors ligne) ; `clean-architecture` possède le sens des dépendances. Un gateway n'est pas un Repository ; un Data Mapper n'est pas un Repository. |
| **Défaillance d'un appel** | `resilience`, `ddd-integrating`, `clean-architecture` | Trois skills parlent d'appels entre systèmes : contrat, transport, comportement sous panne. | `ddd-integrating` décide **comment** deux contextes se parlent (REST, messaging, sagas) ; `resilience` décide **ce qui se passe quand l'appel ne répond pas** (timeout, disjoncteur, compartiment) ; `clean-architecture` décide **dans quel sens** va la dépendance. Un message découplé n'est pas un timeout ; une ACL n'est pas un disjoncteur. |
| **Refactoring et Boy Scout Rule** | `clean-code`, `refactoring` | « Laisser le code plus propre » semble autoriser un nettoyage sans test. | Le Boy Scout Rule donne une **direction**, pas une exemption. Toute transformation qui préserve le comportement suit `refactoring` : test d'abord, petits pas, diff relu. |
| **TDD et brouillon** | `clean-code`, `tdd-by-example` | Clean Code dit d'écrire d'abord un brouillon, puis de le nettoyer ; TDD dit test d'abord. | Le brouillon de Clean Code porte sur la **forme de la fonction**, pas sur l'absence de test. Le test est écrit d'abord (TDD) ; la fonction peut être laide, puis raffinée. |
| **Migration legacy** | `legacy-code`, `clean-architecture`, `refactoring`, `ddd-strategic` | Chacun a une recette partielle ; aucun n'a de méthode complète. | `legacy-code` possède le **changement local sans tests** (poser un filet, casser une dépendance) ; `clean-architecture` nomme l'axe de changement et la frontière ; `refactoring` fournit les petits pas **une fois le filet en place** ; `ddd-strategic` fournit ACL et transformations de contextes. Aucun big bang. |

## Ordre de chargement

| Situation | Ordre recommandé |
|---|---|
| Cadrer un résultat produit avant de découvrir | `framing-outcomes` → `conducting-weekly-customer-interviews` → `mapping-opportunities` → `prioritizing-opportunities` → `generating-solutions` |
| Mettre une solution à l'épreuve avant de la construire | `testing-assumptions` (hypothèses, carte, plus petit test) → `story-slicing` une fois le risque réduit |
| Une feature arrive sans outcome | `build-trap` (problème, but, niveau de stratégie) → `framing-outcomes` pour formuler la métrique une fois l'outcome nommé → `testing-assumptions` si l'hypothèse reste à trancher |
| Une roadmap est une liste de fonctionnalités | `build-trap` (diagnostic build trap, Living Roadmap, stades) → `framing-outcomes` si l'objectif manque → `impact-mapping` (acteurs, impacts, options) → `story-slicing` pour les tranches |
| Cadrer un objectif business jusqu'aux livrables | `framing-outcomes` (résultat) → `impact-mapping` (chaîne objectif → impacts → livrables) → `testing-assumptions` (hypothèses) → `user-stories` puis `story-slicing` |
| Partir du travail du client plutôt que d'une fonctionnalité | `defining-core-functional-jobs` → `mapping-jobs` → `framing-outcomes` |
| Préparer une US avant le dev | `user-stories` (readiness) → `story-slicing` si elle est trop grosse → `outside-in-tdd` (test d'acceptation) → `tdd-by-example` |
| Cadrer un mandat Scrum (qui décide quoi) | `scrum` (redevabilités, artefacts) → `user-stories` (entrée du travail) → `story-slicing` (découpe) → `outside-in-tdd` (preuve) |
| Écrire un scénario complet avec ses branches | `use-cases` (niveau, scénario nominal, extensions) → `outside-in-tdd` (test d'acceptation) |
| Une spec écrite par couches, à transformer en comportements | `/backlog` (capacités, epic-placeholders, US du prochain cycle) → `use-cases` (scénario et branches) → `outside-in-tdd` |
| Nouvelle fonctionnalité dans un domaine existant | `ddd` (si le modèle est en jeu) → `outside-in-tdd` (test d'acceptation) → `tdd-by-example` (boucle unitaire) → `clean-code` → `refactoring` (pour nettoyer) |
| Premier incrément d'un système, ou système jamais testé de bout en bout | `outside-in-tdd` (WALKING SKELETON) → `clean-architecture` si la forme du squelette engage une frontière |
| Nouvelle fonctionnalité qui franchit une frontière (BDD, API tierce, UI) | `clean-architecture` (choisir la couture **avant** le test) → `tdd-by-example` → `code-reviewer` en fin d'US |
| Relecture d'un dépôt inconnu | `/survey` (inventaire écrit : dépendances, contextes candidats, points chauds) → `clean-architecture` (dépendances) → `ddd-strategic` (contextes) → `ddd-tactical`/`ddd-implementing` (domaine) → `clean-code` (unité) |
| Après une passe de code, remettre les docs du projet à niveau | `/sync-docs` (diff → docs invalidées) → `architecture-practice` (vues, rationale, historique) → `clean-architecture` si une frontière a bougé |
| « Ce code est illisible » | `clean-code` → `refactoring` si une transformation est nécessaire |
| « Ce code n'a aucun test, et je dois le changer » | `legacy-code` (poser le filet, casser la dépendance) → `refactoring` une fois couvert |
| « Ce test est mauvais / cette suite est lente » | `tdd-by-example` pour le cycle et les stratégies → `clean-code` pour la qualité du test |
| « Mes tests détectent-ils les défauts ? » | `mutation-testing` (mutants, score, opérateurs) → `clean-code` pour l'assertion manquante quand un mutant survit |
| « Faut-il découper ce service ? » | `clean-architecture` (coût de la frontière) → `ddd-strategic` (contextes) → `ddd-integrating` (câblage) |
| « Où couper cet agrégat ? » | `ddd-tactical` (invariants) → `ddd-implementing` (code, transaction, identité) |
| « Comment brancher ces deux contextes ? » | `ddd-strategic` (relation) → `ddd-integrating` (transport, ACL, événements) |
| « Le modèle est techniquement correct mais vide » | `ddd-deep-modeling` → `ddd-tactical` si un pattern précis manque |
| « Faut-il un modèle objet, ou un simple script ? » | `enterprise-persistence` (style, coût) → `ddd-tactical`/`ddd-implementing` si le domaine est riche → `clean-architecture` si la base doit rester un détail |
| « Deux lectures rendent deux objets / qui commit ? » | `enterprise-persistence` (identité, unité de travail) → `ddd-implementing` pour la frontière d'agrégat |
| « Un appel distant bloque, ou fait tomber le service » | `resilience` (mode de défaillance, pattern) → `ddd-integrating` si le contrat entre contextes est en cause |
| « Produis un HLD, ou évalue cette architecture » | `architecture-practice` (pilotes, vues, rationale, évaluation) → `clean-architecture` pour les frontières de code → `resilience` pour les qualités d'exécution |

## Règles d'arbitrage

1. **Le niveau le plus bas ne décide pas du niveau le plus haut.** Un détail de nommage (`clean-code`) ne tranche pas une frontière (`clean-architecture`) ; une frontière ne justifie pas un mauvais nom.
2. **Le cycle TDD appartient à `tdd-by-example`.** `clean-code` peut juger un test, pas décider du prochain rouge.
3. **La transformation appartient à `refactoring`.** `clean-code` peut nommer un smell, pas conduire le diff.
4. **La frontière appartient à `clean-architecture` ou à `ddd-strategic` selon l'échelle.** Composant technique → `clean-architecture` ; modèle métier → `ddd-strategic`.
5. **Le modèle appartient à `ddd`.** Mais un modèle qui viole la Dependency Rule est un modèle mal implémenté : les deux skills doivent être convoqués.
6. **Pas de test, pas de refactoring — c'est `legacy-code` qui décide comment en obtenir un.** Le Boy Scout Rule ne crée pas d'exception.
7. **Un seul catalogue à la fois.** Citer `G30` (Martin) et `Long Method` (Fowler) dans la même revue est possible, mais il faut dire lequel sert de grille.

## Ce que le kit ne couvre pas

Les questions restantes sont nommées pour ne pas être comblées par invention.

| Question | État | Ce qu'on peut faire | Ce qu'il faudrait |
|---|---|---|---|
| **Comment découper une US trop grosse** | **Sourcé, sans catalogue.** `story-slicing` (Patton, ch. 2-4, 10-12, 16-17) donne quatre gestes — par outcome, par critère d'acceptation, Good-Better-Best, walking skeleton fonctionnel — et un moment : l'atelier avec les builders. Cohn fournit le principe (`slice the cake`, p. 75-76) et quatre gestes différents (p. 24-27, 76). **Aucun des deux livres ne fournit de taxonomie numérotée** | Choisir un geste, vérifier que la tranche est verticale et évaluable seule (Patton p. 134-136, 151), puis la passer à `user-stories` pour la readiness | Rien à acheter : le trou restant est l'absence de catalogue, et un catalogue inventé serait pire qu'un trou nommé |
| **BDD moderne** (three amigos, Given/When/Then standardisé) | Absent : Cohn date de 2004 et s'appuie sur FIT. Les tests d'acceptation existent, le rituel de collaboration non | Utiliser les tests d'acceptation de Cohn (p. 67-74) et de GOOS (p. 39) | Adzic, *Specification by Example* |
| **Tests d'hypothèses** | **Sourcé pour la méthode.** `testing-assumptions` (Torres ch. 9-10) couvre les cinq catégories, la carte des hypothèses, le pré-mortem, la simulation et les seuils en personnes. **Reste absent** : le catalogue exhaustif des types d'expériences — Torres renvoie à Klein et Bland — et tout seuil statistique, qu'elle laisse à la négociation (p. 197) | Générer les hypothèses, cartographier, tester petit, trianguler | Lire Klein, *UX for Lean Startups*, ou Bland, *Testing Business Ideas*, pour l'encyclopédie des expériences |
| **Segmentation et quantification JTBD** | **Absent.** Ulwick conditionne la découverte à une recherche quantitative (p. 52-53) et fournit un algorithme d'opportunité (p. 191) | Ne pas prétendre que les outcomes suffisent à segmenter un marché | Digérer le chapitre 4 (sections IV et VIII) et le chapitre 6 |
| **Mise à l'échelle Scrum** (SAFe, LeSS, Nexus) | **Absent, et volontairement.** Le Guide ne dit que répartir une équipe trop grande en équipes cohésives partageant le même Product Goal, backlog et PO (p. 5) | Ne pas appeler « Scrum » un framework commercial ; le guide ne le décrit pas | Un livre dédié, non retenu |
| **Impact mapping hors jalon** | **Hors périmètre du livre.** Adzic exclut explicitement les projets en maintenance (p. 38) et ne propose que deux niveaux de cartes pour les grandes organisations : une carte de vision et une carte par jalon (p. 107-108) | Utiliser la carte pour un module produit ou un jalon, jamais pour du run | Un livre de gestion de portefeuille ou de delivery continue |

Le kit préfère un trou nommé à une règle inventée : c'est la même règle qui a fait refuser à `tdd-pair` de coder une US sans scénarios.

## Ce qu'il ne faut pas faire

- Charger tous les skills à la fois. Deux ou trois suffisent : un pour la décision principale, un pour la méthode, un pour la revue.
- Charger `ddd` pour un CRUD sans règles métier : le routeur lui-même le refuse.
- Charger `clean-architecture` pour renommer une variable : c'est `clean-code`.
- Charger `refactoring` pour ajouter un comportement : c'est un changement de fonctionnalité, pas un refactoring.
- Charger `legacy-code` pour un refactoring alors que les tests existent déjà : c'est `refactoring`.
- Charger `tdd-by-example` pour décider si un test existant est lisible : c'est `clean-code`.
- Charger `use-cases` pour découper un backlog : c'est `user-stories`. Charger `use-cases` pour choisir la forme d'un test : c'est `outside-in-tdd`.
- Charger `story-slicing` pour juger la readiness d'une story : c'est `user-stories`. Le charger pour choisir quelle opportunité travailler : c'est `prioritizing-opportunities`.
- Charger `testing-assumptions` pour produire les solutions candidates : c'est `generating-solutions`. Le charger pour écrire le test d'acceptation d'un code construit : c'est `outside-in-tdd`.
- Charger `scrum` pour découper une story : c'est `user-stories` ou `story-slicing`. Le charger pour écrire un critère d'acceptation : c'est `outside-in-tdd`.
- Charger `scrum` pour un plan de release, une vélocité ou des story points : le Guide ne les définit pas (p. 8, 10-11).
- Découper une story par couche technique (écran / logique / base) en appelant cela des tranches : une tranche n'est pas évaluable, ce n'est pas une tranche (Patton p. 134-136).
- Charger `framing-outcomes` pour découper une story : c'est `user-stories`. Charger `framing-outcomes` pour choisir une opportunité : c'est `prioritizing-opportunities`.
- Charger `prioritizing-opportunities` pour structurer l'espace des opportunités : c'est `mapping-opportunities`. Charger `generating-solutions` pour choisir la branche : c'est `prioritizing-opportunities`.
- Charger `defining-core-functional-jobs` pour écrire des outcomes : c'est `mapping-jobs`. Charger `mapping-jobs` pour formuler le job : c'est `defining-core-functional-jobs`.
- Charger `impact-mapping` pour choisir un résultat ou une stratégie : c'est `framing-outcomes`. Le charger pour tester une hypothèse : c'est `testing-assumptions`. Le charger pour écrire une story : c'est `user-stories`.
- Charger `impact-mapping` sur un projet en maintenance : le livre l'exclut explicitement (p. 38).
- Charger `architecture-practice` pour décider du sens d'une dépendance : c'est `clean-architecture`.
- Appliquer les 66 heuristiques de `clean-code` comme une checklist de build : ce sont des signaux, pas des règles.
- Fusionner les catalogues de smells de Fowler et de Martin : ils ne numérotent pas les mêmes choses.

## Agents fournis

Les agents ne remplacent pas les skills : ils fixent un **rôle**, un **format de réponse** et des **refus**. L'agent charge le skill compétent pour chaque décision.

| Agent | Mode | Il possède | Il délègue |
|---|---|---|---|
| `domain-modeler` | primary | la décision de modèle : nature d'un objet, frontière d'agrégat, contexte, coût, test qui prouve | frontière technique → `clean-architecture` ; câblage → `ddd-integrating` ; cycle test-first → `tdd-pair` |
| `tdd-pair` | primary | le rythme rouge/vert/refactor, le choix du prochain test, la taille des pas, l'entrée par une US (scénarios concrets), le test d'acceptation et l'intention de design avant le premier test | qualité d'un test existant → `clean-code` ; mechanics → `refactoring` ; frontière → `clean-architecture` ; revue du diff → `code-reviewer` |
| `code-reviewer` | subagent | la lecture critique : un catalogue à la fois, sévérité, fichier et ligne | l'application du correctif → l'agent appelant ; la transformation → `refactoring` ; le modèle → `domain-modeler` |

Règle de sélection : si la demande porte sur **quoi décider**, prendre `domain-modeler` ; sur **comment progresser**, `tdd-pair` ; sur **ce qui ne va pas**, `code-reviewer`. Un agent qui répond hors de son rôle doit le dire et passer la main.
