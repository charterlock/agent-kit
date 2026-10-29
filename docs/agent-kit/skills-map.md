# Carte des skills — qui possède quoi

Ce fichier ne remplace aucun skill. Il sert à **choisir** le bon skill, à **savoir lequel fait autorité** quand deux se croisent, et à éviter les chargements inutiles.

## Principe

**Un skill = une question.** Un skill peut mentionner un sujet voisin, mais il doit déléguer la décision qui ne lui appartient pas. Quand deux skills parlent du même objet, la priorité se règle par le **niveau** (unité, composant, contexte) ou par le **type de décision** (qualité, transformation, cycle, frontière).

## Qui possède quoi

| Skill | Question à laquelle il répond | Il possède | Il délègue |
|---|---|---|---|
| `clean-code` | Ce code est-il lisible et sain **au niveau de l'unité** ? | noms, fonctions, commentaires, formatage, classes, erreurs, qualité des tests, smells de Martin, concurrence locale | cycle TDD → `tdd-by-example` ; mechanics → `refactoring` ; frontières de composants → `clean-architecture` ; modèle métier → `ddd` |
| `refactoring` | Comment changer la structure **sans changer le comportement** ? | smells de Fowler, mechanics, deux chapeaux, préservation, rythme des petits pas | quand écrire le test → `tdd-by-example` ; qualité unitaire → `clean-code` ; frontière architecturale → `clean-architecture` |
| `tdd-by-example` | Quel test écrire **maintenant**, et comment rester rouge/vert ? | cycle, Test List, Fake It/Triangulate/Obvious, tailles de pas, doubles, fin de session | qualité d'un test existant → `clean-code` ; mechanics de refactoring → `refactoring` |
| `user-stories` | Cette story est-elle **prête**, et faut-il la **découper** ? | trois aspects d'une story, INVEST, readiness, slice the cake, compound/complex stories, catalogue des smells de Cohn | test d'acceptation → `outside-in-tdd` ; cycle unitaire → `tdd-by-example` ; qualité du code → `clean-code` |
| `conducting-weekly-customer-interviews` | Comment garder un **contact client réel**, chaque semaine ? | cadence hebdomadaire, récit d'expérience vécue, snapshot | synthèse en arbre → `building-opportunity-solution-trees` ; travail visé → `defining-core-functional-jobs` |
| `building-opportunity-solution-trees` | Quel **besoin** sert ce qu'on construit, et quelles hypothèses restent ? | un résultat par arbre, opportunités, trois solutions, hypothèse de foi | formulation du travail → `defining-core-functional-jobs` ; découpe en livrables → `mapping-desired-behavior-impacts` puis `user-stories` |
| `defining-core-functional-jobs` | Quel **travail** le client cherche-t-il à accomplir, sans nommer de solution ? | statement, exécutant, altitude, périmètre | carte des étapes et énoncés de résultat → hors kit ; découpe en stories → `user-stories` |
| `mapping-desired-behavior-impacts` | Quel **comportement** doit changer, chez quel acteur, et comment l'observer ? | impacts aidants et bloquants, classement, fourchette | livrables → `user-stories` ; hypothèses à tester → `building-opportunity-solution-trees` |
| `use-cases` | Comment écrire ce comportement en **scénario complet** — à quel niveau, avec quelles branches ? | niveau de but (bleu, blanc, indigo), portée de conception, scénario nominal, extensions et réparation des échecs, liste acteur-but, tests de qualité | découpe et readiness → `user-stories` ; test d'acceptation → `outside-in-tdd` ; cycle unitaire → `tdd-by-example` ; interface → conception, hors exigences |
| `outside-in-tdd` | **Par où commencer** une fonctionnalité, et **quand est-elle finie** ? | WALKING SKELETON, test d'acceptation en langage métier, double boucle, mocks aux frontières, design qui émerge des messages | découpe de la story → `user-stories` ; cycle unitaire → `tdd-by-example` ; qualité d'un test → `clean-code` ; direction des dépendances → `clean-architecture` |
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

Les quatre skills importés (voir le README, « Skills importés ») traitent la **décision produit** : quoi construire, pour quel besoin, quel comportement changer. Les skills du kit traitent la **fabrication et sa preuve** : comment découper, écrire, coder, tester, documenter. La frontière se règle par la nature de la question, pas par l'ordre des étapes.

| La question posée | Autorité |
|---|---|
| Faut-il construire ceci, pour quel besoin, avec quelle preuve que le besoin existe ? | skills importés |
| Quel comportement doit changer, chez quel acteur, observé comment ? | skills importés |
| Cette story est-elle prête, et comment la découper ? | `user-stories` |
| Quel scénario, à quel niveau, avec quelles branches ? | `use-cases` |
| Par où entrer dans le code, et quand est-ce fini ? | `outside-in-tdd` |
| Ce code est-il sain, et cette frontière est-elle au bon endroit ? | `clean-code`, `clean-architecture`, `refactoring` |
| Quelles structures documenter et comment les évaluer ? | `architecture-practice` |

**Trois règles d'arbitrage.**

1. **La valeur ne se prouve pas par la structure.** Un skill importé ne tranche jamais une question de découpe de code ; un skill du kit ne tranche jamais « faut-il construire ceci ».
2. **Le régime de preuve diffère.** Le kit cite des pages d'édition ; les skills importés citent des pages web. Un skill importé peut proposer une méthode, jamais établir un fait sur un livre.
3. **Un seul propriétaire par artefact.** Un PRD appartient au produit (importés + décision du PO) ; un backlog et ses scénarios appartiennent à `user-stories` et `use-cases`. Aucun artefact n'est co-produit par les deux familles.

## Les frontières chaudes — et l'arbitrage

| Sujet | Skills concernés | Risque de collision | Arbitrage |
|---|---|---|---|
| **Tests** | `clean-code`, `tdd-by-example`, `refactoring` | Trois skills parlent de tests avec des intentions différentes. | `tdd-by-example` décide **quand** écrire le test et **comment** progresser ; `clean-code` décide ce qu'est un **bon test** (nom, F.I.R.S.T., un concept) ; `refactoring` exige une couverture **avant** de changer la structure. |
| **Story, scénario, test d'acceptation** | `user-stories`, `use-cases`, `outside-in-tdd` | Le mot « scénario » a trois sens. | `user-stories` : le scénario de Cohn est un récit d'interaction, plus large qu'une story (p. 141-143). `use-cases` : le scénario de Cockburn est **une séquence d'interactions sous condition**, membre d'un cas d'usage qui porte toutes les séquences d'un but (p. 17, 42). `outside-in-tdd` : le « scénario » du kit est un test d'acceptation (`Étant donné / Quand / Alors`), ce que Cohn appelle *acceptance test* (p. 67). Ne pas citer le chapitre 12 pour refuser des tests d'acceptation, ni prendre un cas d'usage complet pour un test unique. |
| **Niveau de but et découpe** | `user-stories`, `use-cases` | Découper une story et choisir un niveau de but se ressemblent. | `user-stories` découpe un **lot de travail** (INVEST, slice the cake). `use-cases` choisit **l'altitude d'une description** (bleu, blanc, indigo) et refuse de mélanger deux buts dans un cas d'usage. Une story peut demander plusieurs cas d'usage ; un cas d'usage peut servir plusieurs stories. |
| **TDD interne et TDD externe** | `tdd-by-example`, `outside-in-tdd` | Deux boucles, deux livres, un seul cycle apparent. | `outside-in-tdd` décide **par où entrer** (test d'acceptation, WALKING SKELETON) et **quand la fonctionnalité est finie** ; `tdd-by-example` décide **le prochain test unitaire** et la taille du pas. Ne pas fusionner : un test d'acceptation ne remplace pas un test unitaire (GOOS p. 40), et une Test List unitaire ne dit pas si la fonctionnalité est finie. |
| **Qualité d'un test** | `clean-code`, `tdd-by-example`, `outside-in-tdd` | Trois grilles de lecture pour un même test. | Répartition stricte : `clean-code` juge le test **comme unité de code** (nom, taille, un concept, duplication, F.I.R.S.T., p. 121-133) ; `tdd-by-example` juge **le pas du cycle** (rouge d'abord, plus petit vert, duplication retirée) ; `outside-in-tdd` juge **la spécification d'une fonctionnalité** (acceptation, suites, diagnostic, critère de fin, GOOS ch. 21). Une seule grille par passe. |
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
| **Migration legacy** | `clean-architecture`, `refactoring`, `ddd-strategic` | Chacun a une recette partielle ; aucun n'a de méthode complète. | `clean-architecture` nomme l'axe de changement et la frontière ; `refactoring` fournit les petits pas ; `ddd-strategic` fournit ACL et transformations de contextes. Aucun big bang. |

## Ordre de chargement

| Situation | Ordre recommandé |
|---|---|
| Préparer une US avant le dev | `user-stories` (readiness, découpe) → `outside-in-tdd` (test d'acceptation) → `tdd-by-example` |
| Écrire un scénario complet avec ses branches | `use-cases` (niveau, scénario nominal, extensions) → `outside-in-tdd` (test d'acceptation) |
| Une spec écrite par couches, à transformer en comportements | `user-stories` (capacité, découpe verticale) → `use-cases` (scénario et branches) → `outside-in-tdd` |
| Nouvelle fonctionnalité dans un domaine existant | `ddd` (si le modèle est en jeu) → `outside-in-tdd` (test d'acceptation) → `tdd-by-example` (boucle unitaire) → `clean-code` → `refactoring` (pour nettoyer) |
| Premier incrément d'un système, ou système jamais testé de bout en bout | `outside-in-tdd` (WALKING SKELETON) → `clean-architecture` si la forme du squelette engage une frontière |
| Nouvelle fonctionnalité qui franchit une frontière (BDD, API tierce, UI) | `clean-architecture` (choisir la couture **avant** le test) → `tdd-by-example` → `code-reviewer` en fin d'US |
| Relecture d'un dépôt inconnu | `clean-architecture` (dépendances) → `ddd-strategic` (contextes) → `ddd-tactical`/`ddd-implementing` (domaine) → `clean-code` (unité) |
| « Ce code est illisible » | `clean-code` → `refactoring` si une transformation est nécessaire |
| « Ce test est mauvais / cette suite est lente » | `tdd-by-example` pour le cycle et les stratégies → `clean-code` pour la qualité du test |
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
6. **Pas de test, pas de refactoring.** Le Boy Scout Rule ne crée pas d'exception.
7. **Un seul catalogue à la fois.** Citer `G30` (Martin) et `Long Method` (Fowler) dans la même revue est possible, mais il faut dire lequel sert de grille.

## Ce que le kit ne couvre pas

Les questions restantes sont nommées pour ne pas être comblées par invention.

| Question | État | Ce qu'on peut faire | Ce qu'il faudrait |
|---|---|---|---|
| **Comment découper une US trop grosse** | **Partiellement sourcé.** Cohn donne le principe (`slice the cake`, p. 75-76) et quatre gestes : par opération, par frontière de données, investigation puis réalisation (spike timeboxé), ou pas de découpe (p. 24-27, 76). Aucun **catalogue** de patterns n'existe dans le livre | Appliquer un des quatre gestes, puis vérifier que chaque tranche est démontrable de bout en bout (GOOS p. 4, 39-41) | Un catalogue de patterns : Patton, *User Story Mapping*, pour la découpe produit |
| **BDD moderne** (three amigos, Given/When/Then standardisé) | Absent : Cohn date de 2004 et s'appuie sur FIT. Les tests d'acceptation existent, le rituel de collaboration non | Utiliser les tests d'acceptation de Cohn (p. 67-74) et de GOOS (p. 39) | Adzic, *Specification by Example* |

Le kit préfère un trou nommé à une règle inventée : c'est la même règle qui a fait refuser à `tdd-pair` de coder une US sans scénarios.

## Ce qu'il ne faut pas faire

- Charger tous les skills à la fois. Deux ou trois suffisent : un pour la décision principale, un pour la méthode, un pour la revue.
- Charger `ddd` pour un CRUD sans règles métier : le routeur lui-même le refuse.
- Charger `clean-architecture` pour renommer une variable : c'est `clean-code`.
- Charger `refactoring` pour ajouter un comportement : c'est un changement de fonctionnalité, pas un refactoring.
- Charger `tdd-by-example` pour décider si un test existant est lisible : c'est `clean-code`.
- Charger `use-cases` pour découper un backlog : c'est `user-stories`. Charger `use-cases` pour choisir la forme d'un test : c'est `outside-in-tdd`.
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
