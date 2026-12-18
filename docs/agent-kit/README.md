# Agent kit — de l'idée au premier incrément prouvé

Ce dossier est la documentation **livrée avec le kit**. Il s'installe dans `docs/agent-kit/` de votre projet. Il ne remplace pas le `README.md` de votre projet : à l'installation, le kit n'y touche pas. `/sync-docs` peut le mettre à jour, mais seulement sur un diff qui l'invalide.

Le kit ne décide pas à votre place. Il fournit quatre choses :

- des **skills** : une méthode par question, avec ses règles dures et ses refus ;
- des **agents** : un rôle, un format de réponse et des limites ;
- des **commandes** : des étapes nommées qui produisent des hypothèses à valider ;
- des **digests de livres** : la référence, avec les citations et les pages.

Au total : **32 skills, 5 agents, 11 commandes et 21 digests**.

## Démarrer

1. Ouvrez votre projet dans OpenCode.
2. Si vous ne savez pas par où entrer : `/start <votre situation>` pour choisir un parcours, ou `/route <votre question>` pour aiguiller une question précise.
3. Sinon, choisissez l'un des quatre parcours ci-dessous.
4. Une fois par projet, avant le premier `tdd-pair` : `/setup`. Il détecte la commande de test, le dossier des tests et les couches candidates, et laisse `à fournir` ce qu'il ne trouve pas.

Le dossier `scripts/` du dépôt source n'est **pas** livré : il sert à construire et à vérifier le kit, pas à l'utiliser dans votre projet.

## Quatre parcours

### 1. Une idée, un nouveau produit

`/discover` → validation PO → `/impact-map` si la chaîne objectif → acteurs → impacts → livrables manque → `/backlog` → validation PO → `/refine-us` → validation PO → `tdd-pair` → `design-gate` → `code-reviewer` → `/verify-us` → `/sync-docs`.

### 2. Une feature dans un produit existant

`/refine-us` → validation PO → `tdd-pair` → `design-gate` → `code-reviewer` → `/verify-us` → `/sync-docs`.

### 3. Un code existant à reprendre

`/survey` → `domain-modeler` si une frontière de contexte est en jeu → parcours 2.

### 4. Un bug, une dette ou un ajustement sans décision métier

`tdd-pair` (entrée B : un comportement nommé ; entrée D : des findings) → `design-gate` → `code-reviewer` → `/sync-docs`. Le test rouge est le cas qui reproduit le bug. Il n'y a pas de US, donc pas de `/verify-us` : `tdd-pair` écrit la raison de son absence. Si la correction change une règle, un droit ou un montant, ce n'est plus un bug : parcours 2, et le PO décide.

Chaque étape produit une **proposition** ou un **constat**, pas une décision : la décision reste humaine. Chaque commande se termine par une « Prochaine étape » : la commande ou l'agent à lancer ensuite, et qui valide avant. Une US dont le verdict est `PAS PRÊTE` n'entre pas dans `tdd-pair`. `/verify-us` rend un constat de conformité scénario → liaison exécutable ; le PO décide de fusionner.

Le flux complet — de la feature au diff documenté — est aussi un **graphe livré** : [les graphes réutilisables](graphs.md) décrivent `feature-to-docs`, avec la porte de frontière `design-gate` entre la boucle TDD et la revue, puis la porte `verify-us` entre la revue et la mise à jour documentaire, et le [registre](graphs/README.md) livre `tdd-microcycle@1` comme sous-graphe versionné. Un graphe parent l'appelle avec `uses` ; le nœud d'appel n'a pas de porte propre, et le contrat d'entrée/sortie est vérifié.

## Les commandes

| Commande | Ce qu'elle produit |
|---|---|
| `/setup [périmètre]` | Le bloc `## Exécution` de `docs/us/00-index.md` et, si une couche ou un outil de frontière est détecté, une déclaration `docs/architecture/boundaries.md` candidate, chaque valeur avec sa source |
| `/start <idée\|feature\|code\|bug>` | Un point d'entrée : la situation, le parcours recommandé, une seule première étape et ce qui manque |
| `/discover <outcome\|récits>` | Un dossier de découverte : outcome mesuré, récits, arbre d'opportunités, cible, solutions candidates, hypothèse la plus risquée et plus petit test |
| `/impact-map <objectif>` | Une carte objectif → acteurs → impacts → livrables, avec les hypothèses et le budget d'apprentissage |
| `/backlog <feature\|spec>` | Des capacités, des epic-placeholders, les US du prochain cycle et le bloc d'exécution de l'index |
| `/refine-us <US>` | Des scénarios candidats, les hypothèses, les questions et un verdict `PRÊTE` ou `PAS PRÊTE` |
| `/graph <cap>` | Un graphe d'orchestration à valider : nœuds, portes exécutables, arrêts observables, suspensions, boucles bornées |
| `/survey <périmètre>` | Un inventaire d'un code existant : contextes candidats, dépendances, points chauds, chantiers |
| `/verify-us <US> <diff>` | La couverture scénario → liaison exécutable (test nommé ou `.feature` + step definition), ce que le test asserte, son rouge sur la base, la preuve par scénario et un verdict `CONFORME` / `NON CONFORME` / `NON PROUVÉ` |
| `/sync-docs <diff> [revue]` | La réécriture des seules docs du projet que le diff invalide |
| `/route <question>` | Le skill, l'agent ou la commande qui possède la question |

## Les agents

| Agent | Mode | Rôle |
|---|---|---|
| `domain-modeler` | primary | Modélise le domaine et tranche les frontières : agrégat, contexte, coût du choix, test qui le prouve |
| `tdd-pair` | primary | Conduit la boucle rouge/vert/refactor du graphe `tdd-microcycle` (une porte par phase), un test à la fois, montre le rouge avant tout code de production, puis exécute `design-gate` sur le diff avant la revue |
| `tdd-worker` | subagent | Exécute un seul scénario ou un seul finding, et rend la preuve (test, rouge, vert, fichiers) à l'agent appelant |
| `loop-engineer` | primary | Transforme un cap en graphe d'orchestration vérifiable, compose des sous-graphes versionnés (`uses`) ; rend une proposition, jamais un arrêt décidé par le modèle |
| `code-reviewer` | subagent | Relit sans modifier, un seul catalogue à la fois, et classe les findings par sévérité avec fichier et ligne |

Un agent **primary** se sélectionne par son nom ; un **subagent** s'invoque par `@nom`. Un agent qui répond hors de son rôle doit le dire et passer la main.

## Choisir un skill

La règle est **un skill = une question**. Ne chargez pas tous les skills : deux ou trois suffisent — un pour la décision principale, un pour la méthode, un pour la revue.

La table de routage tient en une page : [routing.md](routing.md). Pour arbitrer une collision — qui possède quoi, les frontières chaudes, l'ordre de chargement — ouvrez [la carte des skills](skills-map.md), section « Les frontières chaudes » ; elle est longue, ne la chargez pas en entier sans raison.

Quelques entrées fréquentes :

| Question | Skill |
|---|---|
| Par où commencer une fonctionnalité, et quand est-elle finie ? | `outside-in-tdd` |
| Quel test écrire maintenant ? | `tdd-by-example` |
| Cette story est-elle prête ? | `user-stories` |
| Comment découper ce travail trop gros ? | `story-slicing` |
| Quel résultat produit poursuivre, et comment le mesurer ? | `framing-outcomes` |
| Quelle opportunité travailler maintenant ? | `prioritizing-opportunities` |
| Où tracer une frontière, dans quel sens vont les dépendances, et comment la prouver dans un diff ? | `clean-architecture` |
| Comment changer du code qui n'a pas de tests ? | `legacy-code` |
| Que fait le système quand une dépendance tombe ? | `resilience` |

## Voir un artefact rempli

Six exemples suivent le même fil produit — la clôture mensuelle d'un cabinet comptable :

- [une carte d'impact](examples/01-impact-map.md), produite par `/impact-map` ;
- [une US prête](examples/02-user-story.md), produite par `/backlog` puis `/refine-us` ;
- [un graphe d'orchestration](examples/03-graph.md), produit par `/graph` ;
- [un sous-graphe](examples/04-subgraph.md), appelé par un graphe parent ;
- [un scénario exécutable](examples/05-executable-scenario.md), lié à un test nommé puis projeté en Gherkin ;
- [une porte de frontière](examples/06-boundary-gate.md), qui refuse un domaine qui importe l'ORM et renvoie au cycle.

Ce sont des **instances, pas des gabarits** : le gabarit vit dans la commande qui produit l'artefact. Les noms, montants et validations sont fictifs, et aucun exemple n'ajoute une règle. Si un exemple contredit un skill, c'est le skill qui fait foi.

Le contrat qui relie un scénario à son test est dans [Scénarios exécutables](scenarios-executables.md) : test nommé par défaut, `.feature` + step definition en option. Un `.feature` seul n'est pas une preuve. Le contrat qui relie une frontière à sa preuve est dans [Frontières de code](boundaries.md) : quatre preuves, une baseline, une porte `design-gate`. Le contrat du bloc `findings` JSON v1 en fin de rapport du `code-reviewer` est dans [Findings de revue](review-findings.md) : le runner range un bloc valide dans `evidence/<revue>.<essai>.findings.json`, et `foreach` itère sur ces findings avec `${finding.<champ>}` et `${finding.location}` ; la boucle revue → corrections bornée par `max` et `max-depth` est décrite dans [les graphes réutilisables](graphs.md), section 3.

## Les livres

Le kit contient **21 digests**, dont **9 tranches assumées** : les chapitres exclus et leur raison sont écrits dans l'index de chaque livre. Un digest sert à retrouver une règle, un pattern ou une citation ; il ne remplace pas la lecture du livre.

| Famille | Livres |
|---|---|
| Produit et découverte | [Escaping the Build Trap](escaping-the-build-trap/00-index.md), [Continuous Discovery Habits](continuous-discovery/00-index.md), [Jobs to be Done](jtbd/00-index.md), [Impact Mapping](impact-mapping/00-index.md), [User Stories Applied](user-stories/00-index.md), [User Story Mapping](user-story-mapping/00-index.md), [Writing Effective Use Cases](use-cases/00-index.md), [The Scrum Guide](scrum/00-index.md) |
| Craft et architecture | [TDD by Example](tdd/00-index.md), [Growing Object-Oriented Software](goos/00-index.md), [Refactoring](refactoring/00-index.md), [Working Effectively with Legacy Code](legacy-code/00-index.md), [Clean Code](clean-code/00-index.md), [Clean Architecture](clean-architecture/00-index.md), [Software Architecture in Practice](architecture-practice/00-index.md), [Domain-Driven Design](ddd/00-index.md), [Implementing Domain-Driven Design](iddd/00-index.md), [Patterns of Enterprise Application Architecture](poeaa/00-index.md) |
| Tests et spécification | [Introduction to Software Testing](software-testing/00-index.md), [Specification by Example](specification-by-example/00-index.md) |
| Résilience | [Release It!](resilience/00-index.md) |

## Ce que le kit ne fait pas

- **Ce n'est pas un runtime.** Il fournit un format de graphe ; le vérificateur de forme vit dans le dépôt source, pas dans l'overlay. Aucun nœud n'est exécuté, aucun modèle n'est appelé, aucun état n'est stocké.
- **Ce n'est pas une garantie de qualité.** Un skill appliqué sans jugement produit du code conforme au texte et mauvais pour le problème.
- **Ce n'est pas un substitut aux livres.** Les digests sont des aides à la décision et à la revue.
- **Ce n'est pas un framework d'équipe.** Scrum, la découpe et la découverte sont traités comme des décisions, pas comme des rituels à installer.
- **Ce n'est pas un gestionnaire de permissions.** Sauf `code-reviewer`, qui est en lecture seule par rôle, la politique de shell, d'écriture et de réseau se règle chez l'hôte.
- **Ce n'est pas le README de votre projet.** Le kit s'installe sous `docs/agent-kit/` et dans le dossier d'hôte ; il ne modifie pas la documentation propre à votre projet, sauf si `/sync-docs` est explicitement lancé sur un diff qui l'invalide.

## Installer et retirer le kit

Une livraison est un **overlay de racine de projet** : copiez son contenu à la racine de votre projet. Elle contient le dossier d'hôte (`.opencode/`) et `docs/agent-kit/`.

Pour retirer le kit, supprimez les fichiers qu'il a ajoutés sous `docs/agent-kit/` et, dans le dossier d'hôte, ceux qui viennent du kit. Ne supprimez pas un dossier `.opencode/` que vous partagez avec d'autres réglages ou d'autres skills.

La documentation de maintenance du kit — build, provenance des textes, état des livres, évals — reste dans le dépôt source et n'est pas livrée avec l'overlay.

## Licence

Les textes livrés ici — skills, agents, commandes, cette documentation et les exemples — sont sous [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr) : tu peux les citer, les adapter et les repartager, à condition de nommer la source et de conserver la même licence.

Les digests sont **exclus** de cette licence : ils résument et citent des livres protégés, dont les droits restent à leurs auteurs et éditeurs. Ne rediffuse pas un digest entier sans vérifier les droits auprès de l'éditeur.

Les scripts du dépôt source sont sous MIT, mais ils ne sont pas livrés avec l'overlay.
