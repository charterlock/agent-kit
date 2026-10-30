# Agent kit — livres de développement

Un kit portable de **documentation de référence** et de **skills** pour agents IA, tiré de livres de développement logiciel et produit. Il n'est lié à aucun projet : copier le dossier tel quel dans un dépôt personnel d'agents.

## Ce que contient le kit

```
agent-kit/
├── README.md
├── docs/
│   └── agent-kit/    # copié dans <projet>/docs/agent-kit/
│       ├── skills-map.md # quel skill charger, et qui possède quoi
│       ├── ddd/          # Domain-Driven Design (Eric Evans)
│       ├── iddd/         # Implementing Domain-Driven Design (Vaughn Vernon)
│       ├── clean-architecture/  # Clean Architecture (Robert C. Martin)
│       ├── architecture-practice/ # Software Architecture in Practice (Bass, Clements, Kazman)
│       ├── clean-code/   # Clean Code (Robert C. Martin)
│       ├── poeaa/        # Patterns of Enterprise Application Architecture (tranche)
│       ├── tdd/          # Test-Driven Development (Kent Beck)
│       ├── goos/         # Growing Object-Oriented Software (Freeman & Pryce)
│       ├── user-stories/ # User Stories Applied (Mike Cohn)
│       ├── user-story-mapping/ # User Story Mapping (Patton, tranche)
│       ├── scrum/        # The Scrum Guide (Schwaber & Sutherland)
│       ├── use-cases/    # Writing Effective Use Cases (Alistair Cockburn)
│       ├── refactoring/  # Refactoring (Martin Fowler)
│       ├── legacy-code/  # Working Effectively with Legacy Code (tranche)
│       ├── resilience/   # Release It! (Michael T. Nygard)
│       ├── continuous-discovery/ # Continuous Discovery Habits (tranche)
│       └── jtbd/         # Jobs to be Done (Ulwick, tranche)
├── scripts/
│   ├── verify-kit.py # garde-fou : structure, chemins, index, pagination
│   └── test_verify_kit.py # les tests du garde-fou (fixtures en dossier temporaire)
└── .opencode/
    ├── skill/
    │   ├── ddd/                # routeur DDD
    │   ├── ddd-tactical/       # ENTITY, VALUE OBJECT, AGGREGATE, REPOSITORY…
    │   ├── ddd-deep-modeling/  # concepts implicites, design souple, SPECIFICATION
    │   ├── ddd-strategic/      # BOUNDED CONTEXT, CONTEXT MAP, distillation…
    │   ├── ddd-implementing/   # les quatre règles d'agrégat, identité, persistance
    │   ├── ddd-integrating/    # REST/messaging, ACL, sagas, CQRS, event sourcing
    │   ├── clean-architecture/ # Dependency Rule, frontières, composants, détails
    │   ├── architecture-practice/ # pilotes, vues, HLD, rationale, évaluation
    │   ├── clean-code/         # noms, fonctions, commentaires, classes, tests, smells
    │   ├── tdd-by-example/     # règles TDD, choix du test, stratégies, revue
    │   ├── outside-in-tdd/     # walking skeleton, test d'acceptation, double boucle
    │   ├── user-stories/       # INVEST, readiness, découpe, smells de story
    │   ├── story-slicing/      # découpe produit : tranches, MVP, Good-Better-Best
    │   ├── testing-assumptions/ # hypothèses, carte, pré-mortem, plus petit test
    │   ├── scrum/              # redevabilités, événements, artefacts, Definition of Done
    │   ├── use-cases/          # niveaux de but, scénario nominal, extensions, qualité
    │   ├── enterprise-persistence/ # styles de domaine, UoW, Identity Map, verrous hors ligne
    │   ├── refactoring/        # smells, catalogue, deux chapeaux, revue de diff
    │   ├── legacy-code/        # sans tests : seams, characterization, cassage de dépendance
    │   ├── resilience/         # timeouts, disjoncteur, compartiments, échec rapide
    │   ├── framing-outcomes/   # outcome vs output, leading/lagging, négociation
    │   ├── prioritizing-opportunities/ # une cible, quatre facteurs, porte à double sens
    │   ├── generating-solutions/ # 15-20 idées, seul puis groupe, trois finalistes
    │   ├── defining-core-functional-jobs/ # job statement, trois exécutants, six types
    │   ├── mapping-jobs/       # job map, huit étapes, énoncés d'outcome
    │   ├── conducting-weekly-customer-interviews/ # entretien hebdomadaire, snapshot
    │   ├── mapping-opportunities/   # espace des opportunités, arbre
    │   └── mapping-desired-behavior-impacts/      # comportements observables, classés (importé)
    ├── agent/
    │   ├── domain-modeler.md   # modélisation DDD : décision, coût, test
    │   ├── code-reviewer.md    # revue read-only, un catalogue à la fois
    │   └── tdd-pair.md         # boucle rouge/vert/refactor, un test à la fois
    └── command/
        ├── refine-us.md        # US -> scénarios candidats, sans coder
        └── us-from-spec.md     # spec -> une US candidate par capacité, dans docs/us/
```

Chaque livre produit deux artefacts ; le kit y ajoute des agents de rôle et des commandes transversaux :

1. **une documentation de référence** (`docs/agent-kit/<livre>/`) : le contenu du livre, chapitre par chapitre, avec citations et pages ;
2. **un ou plusieurs skills** (`.opencode/skill/<nom>/SKILL.md`) : la version opérationnelle, avec règles dures, arbres de décision et checklists ;
3. **des agents de rôle** (`.opencode/agent/<nom>.md`) : transversaux aux livres, ils chargent les skills et appliquent un format de réponse ;
4. **des commandes** (`.opencode/command/<nom>.md`) : des prompts nommés, sans rôle ni autorité — pour les étapes qui produisent des *hypothèses* et non des décisions.

Un skill fait exception : il est **importé** d'un corpus externe (voir « Skills importés »), sans digest dans `docs/agent-kit/`. Sa provenance tient dans un `UPSTREAM.md` voisin.

## Installation

Le kit suit la convention d'OpenCode : les skills vivent dans `.opencode/skill/<nom>/SKILL.md`, les agents dans `.opencode/agent/<nom>.md`.

**Dans un projet** — y compris un projet qui a déjà son propre `docs/` :

```bash
cp -R agent-kit/.opencode/* .opencode/
mkdir -p docs && cp -R agent-kit/docs/agent-kit docs/
```

Le kit s'installe sous `docs/agent-kit/`, jamais à la racine du `docs/` du projet : ses dix-sept dossiers de livres (`tdd`, `refactoring`, `clean-code`…) ne peuvent pas entrer en collision avec la documentation du projet.

**Comme dépôt personnel d'agents** : placer `.opencode/` à la racine du dépôt et `docs/agent-kit/` à côté. Les skills se déclenchent par leur `description` ; les agents se sélectionnent par leur nom.

**Chemins de référence** : les skills citent les docs par `docs/agent-kit/<livre>/…`. C'est le chemin du kit **et** celui du projet installé — le kit mirror son emplacement d'installation, donc aucune référence ne change entre les deux. Une installation globale (`~/.config/opencode/`) demanderait, elle, une entrée `references` : les skills y chercheraient `docs/agent-kit/…` relativement au projet.

**Vérification** : skills et agents sont de simples fichiers Markdown avec un frontmatter YAML — `name`, `description` pour les skills ; `description`, `mode` pour les agents. Seul `code-reviewer` porte un bloc `permission`, parce que le read-only est son rôle et non une politique locale. Aucune dépendance, aucun build.

## Vérifier le kit

```bash
python3 scripts/verify-kit.py            # rapport par contrôle
python3 scripts/verify-kit.py --quiet    # n'affiche que les problèmes
python3 -m unittest discover -s scripts -p 'test_*.py'   # teste le garde-fou
```

Le script n'a aucune dépendance et vérifie dix choses :

| Contrôle | Ce qu'il refuse |
|---|---|
| **structure** | un artefact attendu absent (skill, agent, commande, livre, `docs/agent-kit/`, `README.md`) — et l'inverse ; un kit incomplet est refusé sans traceback, une seule fois par racine manquante |
| **frontmatter** | `name` différent du dossier, `mode` invalide, frontmatter absent ou illisible, description absente ou trop courte (moins de 40 caractères) — pour les skills, les agents et les commandes |
| **pagination** | une citation `p. N` au-delà des pages PDF déclarées par le livre dans son `00-index.md` |
| **références** | un chemin `` `docs/…` `` backtické ou un lien Markdown qui ne résout pas |
| **index** | un `00-index.md` qui cite un fichier absent ou oublie un fichier du dossier |
| **délégations** | un skill ou agent cité qui n'existe pas ; un skill sans ligne « Référence complète » (le routeur `ddd` excepté) |
| **agents** | un skill chargé par un agent mais absent de la ligne de cet agent dans le tableau « Les agents » du README — les renvois de la section « Passage de relais » sont exclus |
| **carte** | un skill attendu qui n'a pas sa ligne dans « Qui possède quoi » de `docs/agent-kit/skills-map.md` |
| **provenance** | un README qui déclare moins ou plus de sources que le kit ne compte de livres |

Code de sortie `1` s'il existe au moins un problème, tous listés : le script peut servir de garde avant commit. Il ne juge pas le contenu — une page citée à l'appui d'une règle fausse passe le contrôle. C'est la partie qui reste humaine.

Le garde-fou est lui-même gardé. Les tests de `scripts/test_verify_kit.py` construisent un kit minimal conforme dans un dossier temporaire ; chaque test qui vise une règle le dégrade d'un seul cran et exige **exactement un** problème avec le code de sortie `1`. Les autres vérifient l'acceptation (fixture conforme, kit réel), la sortie (`--quiet` muet, rapport détaillé) et le **contrat du README** : les tableaux « État des livres » et « Les commandes » doivent déclarer exactement les mêmes noms que les ensembles attendus par le script. La couture est `run(root, quiet)` : les contrôles reçoivent leur racine en paramètre, ce qui rend la vérification testable sans option de test ajoutée à la ligne de commande. Deux tests dépendent de l'état du dépôt — le kit réel et le contrat du README : ils échouent tant qu'une modification n'est pas cohérente, ce qui est leur rôle.

## État des livres

| Livre | Auteur | Docs | Skill | Agent | État |
|---|---|---|---|---|---|
| *Domain-Driven Design* | Eric Evans | `docs/agent-kit/ddd/` (8 fichiers) | `ddd`, `ddd-tactical`, `ddd-deep-modeling`, `ddd-strategic` | `domain-modeler` | **Livré** |
| *Implementing Domain-Driven Design* | Vaughn Vernon | `docs/agent-kit/iddd/` (10 fichiers) | `ddd-implementing`, `ddd-integrating` | `domain-modeler` | **Livré** |
| *Test-Driven Development: By Example* | Kent Beck | `docs/agent-kit/tdd/` (7 fichiers) | `tdd-by-example` | `tdd-pair` | **Livré** |
| *User Stories Applied* | Mike Cohn | `docs/agent-kit/user-stories/` (11 fichiers) | `user-stories` | `tdd-pair` | **Livré** |
| *User Story Mapping* | Jeff Patton | `docs/agent-kit/user-story-mapping/` (5 fichiers) | `story-slicing` | — | **Livré** — tranche : ch. 2-4, 10-12, 16-17 |
| *The Scrum Guide* | Ken Schwaber & Jeff Sutherland | `docs/agent-kit/scrum/` (5 fichiers) | `scrum` | — | **Livré** |
| *Writing Effective Use Cases* | Alistair Cockburn | `docs/agent-kit/use-cases/` (9 fichiers) | `use-cases` | — | **Livré** |
| *Growing Object-Oriented Software, Guided by Tests* | Freeman & Pryce | `docs/agent-kit/goos/` (10 fichiers) | `outside-in-tdd` | `tdd-pair` | **Livré** |
| *Refactoring* | Martin Fowler | `docs/agent-kit/refactoring/` (9 fichiers) | `refactoring` | `tdd-pair`, `code-reviewer` | **Livré** |
| *Working Effectively with Legacy Code* | Michael C. Feathers | `docs/agent-kit/legacy-code/` (7 fichiers) | `legacy-code` | `code-reviewer` | **Livré** — tranche : ch. 1-4, 6, 9-13, 23, 25 |
| *Release It!* | Michael T. Nygard | `docs/agent-kit/resilience/` (4 fichiers) | `resilience` | `code-reviewer` | **Livré** — tranche : ch. 4-5 |
| *Clean Architecture* | Robert C. Martin | `docs/agent-kit/clean-architecture/` (9 fichiers) | `clean-architecture` | `code-reviewer`, `domain-modeler` | **Livré** |
| *Software Architecture in Practice* | Bass, Clements, Kazman | `docs/agent-kit/architecture-practice/` (5 fichiers) | `architecture-practice` | `code-reviewer` | **Livré** — tranche : ch. 1, 3, 19-22 |
| *Clean Code* | Robert C. Martin | `docs/agent-kit/clean-code/` (10 fichiers) | `clean-code` | `code-reviewer`, `tdd-pair` | **Livré** |
| *Patterns of Enterprise Application Architecture* | Martin Fowler et al. | `docs/agent-kit/poeaa/` (9 fichiers) | `enterprise-persistence` | — | **Livré** — tranche : ch. 1-3, 5, 9-12, 16 |
| *Continuous Discovery Habits* | Teresa Torres | `docs/agent-kit/continuous-discovery/` (8 fichiers) | `framing-outcomes`, `conducting-weekly-customer-interviews`, `mapping-opportunities`, `prioritizing-opportunities`, `generating-solutions`, `testing-assumptions` | — | **Livré** — tranche : ch. 3, 5-10 |
| *Jobs to be Done: Theory to Practice* | Tony Ulwick | `docs/agent-kit/jtbd/` (4 fichiers) | `defining-core-functional-jobs`, `mapping-jobs` | — | **Livré** — tranche : ch. 1-2, 4 (I-III), 8 |

**Périmètre** : dix livres complets et sept **tranches thématiques** (PoEAA, *Release It!*, *Working Effectively with Legacy Code*, *Software Architecture in Practice*, *Continuous Discovery Habits*, *Jobs to be Done* et *User Story Mapping*), volontairement partielles. Les chapitres exclus et la raison de leur exclusion sont dans le `00-index.md` de chaque tranche ; un trou nommé vaut mieux qu'une couverture factice.

## Quel skill charger ?

Les skills se recouvrent volontairement sur les sujets voisins. La règle est **un skill = une question**, et la priorité se règle par le niveau ou le type de décision.

| Question | Skill |
|---|---|
| Quel résultat poursuivre, et comment le mesurer ? | `framing-outcomes` |
| Quel travail le client cherche-t-il à accomplir ? | `defining-core-functional-jobs` |
| Comment décomposer ce travail en outcomes mesurables ? | `mapping-jobs` |
| Comment structurer l'espace des opportunités ? | `mapping-opportunities` |
| Quelle opportunité travailler maintenant ? | `prioritizing-opportunities` |
| Comment produire trois solutions candidates ? | `generating-solutions` |
| Comment garder un contact client réel, chaque semaine ? | `conducting-weekly-customer-interviews` |
| Quel comportement doit changer, chez quel acteur ? | `mapping-desired-behavior-impacts` |
| Ce code est-il lisible et sain au niveau unité ? | `clean-code` |
| Comment changer la structure sans changer le comportement ? | `refactoring` |
| Comment changer du code qui n'a **pas** de tests ? | `legacy-code` |
| Quel test écrire maintenant, et comment progresser ? | `tdd-by-example` |
| Cette story est-elle prête, et comment la découper ? | `user-stories` |
| Ce travail est trop gros — où et comment le couper ? | `story-slicing` |
| Quelle hypothèse risque le plus, et quel est le plus petit test ? | `testing-assumptions` |
| À qui revient cette décision, et quel artefact la rend inspectable ? | `scrum` |
| Comment écrire ce scénario, à quel niveau, avec quelles branches ? | `use-cases` |
| Que fait le système quand une dépendance tombe ? | `resilience` |
| Comment documenter et évaluer une architecture (HLD) ? | `architecture-practice` |
| Par où commencer une fonctionnalité, et quand est-elle finie ? | `outside-in-tdd` |
| Où tracer une frontière, et dans quel sens vont les dépendances ? | `clean-architecture` |
| Par où commencer en DDD, et quel skill DDD charger ? | `ddd` (routeur) |
| Comment câbler deux contextes ? | `ddd-strategic` puis `ddd-integrating` |
| Comment tenir un agrégat dans du code réel ? | `ddd-tactical` puis `ddd-implementing` |
| Le modèle est correct mais ne dit rien ? | `ddd-deep-modeling` |
| Faut-il un modèle objet, et comment persister sans coupler le domaine ? | `enterprise-persistence` |

Le détail — qui possède quoi, les collisions (tests, smells, frontières, classes vs agrégats) et l'ordre de chargement — est dans [`docs/agent-kit/skills-map.md`](docs/agent-kit/skills-map.md).

## Skills importés

Un skill vient de [Hamster Skills](https://github.com/gethamster/skills) (licence MIT), pas d'un livre du kit. Il couvre une décision **produit** — traduire un objectif en comportements observables — qu'aucun livre du kit ne traite encore. Il porte un `UPSTREAM.md` qui nomme sa source et sa date de récupération ; le `SKILL.md` français en est une adaptation opérationnelle, pas une traduction littérale.

**Remplacement presque terminé.** `continuous-discovery/` (ch. 3, 5-10) et `jtbd/` (ch. 1-2, 4, 8) couvrent désormais tout le périmètre produit sauf un skill. `conducting-weekly-customer-interviews`, `mapping-opportunities` et `defining-core-functional-jobs` sont passés au régime page-cité et leurs `UPSTREAM.md` ont été supprimés. Reste importé : `mapping-desired-behavior-impacts`, dont le livre d'Adzic n'est pas disponible.

| Skill | Question | Méthode amont | Source |
|---|---|---|---|
| `mapping-desired-behavior-impacts` | Quel comportement doit changer, chez quel acteur, et comment l'observer ? | Impact Mapping (Adzic) | [Hamster](https://github.com/gethamster/skills) |

**Il n'est pas au même régime de preuve que le reste du kit.** Les skills du kit citent des pages d'édition (`p. 76`), contrôlées par `verify-kit.py`. Celui-ci cite des pages web : on peut vérifier qu'une page affirme quelque chose, pas qu'un livre le dit à une page donnée. Ne pas le citer comme une source livresque.

## Les agents

Trois agents de rôle, transversaux aux livres. Un agent **primary** se sélectionne par son nom (`Tab`) ; un **subagent** s'invoque par `@nom` ou par l'agent principal.

| Agent | Mode | Rôle | Skills chargés |
|---|---|---|---|
| `domain-modeler` | primary | Modélise et tranche les frontières ; rend une décision avec son coût et le test qui la prouve | `ddd`, `ddd-*`, `clean-architecture`, `enterprise-persistence`, `tdd-by-example` |
| `tdd-pair` | primary | Conduit une boucle rouge/vert/refactor, un test à la fois, rouge montré avant tout code de production ; exige les scénarios de l'US et l'intention de design avant le premier test ; enchaîne après un vert et s'arrête seulement sur un point d'arrêt nommé | `tdd-by-example`, `outside-in-tdd`, `story-slicing`, `user-stories`, `clean-code`, `refactoring`, `clean-architecture`, `ddd-tactical` |
| `code-reviewer` | subagent | Relit sans modifier, un seul catalogue à la fois, findings classés par sévérité avec fichier et ligne | `clean-code`, `refactoring`, `legacy-code`, `clean-architecture`, `architecture-practice`, `ddd-*`, `enterprise-persistence`, `resilience` |

Chaque agent porte ses règles dures, ses refus explicites et son format de réponse. Il délègue au skill compétent la décision qui ne lui appartient pas — c'est la règle d'arbitrage de `docs/agent-kit/skills-map.md` appliquée au niveau du rôle.

**Politique d'exécution** : le kit ne définit aucune permission de shell, d'édition ou de réseau — sauf pour `code-reviewer`, dont le `edit: deny` **est** le rôle. Copier le kit dans un projet n'élargit donc aucun droit : la politique (shell, écriture, réseau) se règle chez l'hôte, dans `opencode.json`.

## Les commandes

| Commande | Rôle | Statut |
|---|---|---|
| `/refine-us <US>` | Prépare la porte de readiness : critères d'acceptation, séparation métier/technique, hypothèses, questions, découpe éventuelle, verdict `PRÊTE` / `PAS PRÊTE` | **Sourcé** : INVEST et tests d'acceptation (Cohn) ; gestes de découpe et verticalité → `story-slicing` (Patton) ; validité d'une tranche → GOOS |
| `/us-from-spec <fichier>` | Lit une spécification, extrait les capacités utilisateur, écrit une US candidate par capacité dans `docs/us/` avec son index ; chaque US reste `PAS PRÊTE` tant que le PO ne valide pas | **Sourcé** : capacité = but d'un rôle, découpe verticale (Cohn § 5-7) ; l'extraction elle-même n'a pas de source du kit |

`/refine-us` ne décide rien : elle rend des hypothèses à valider par le PO et un verdict de readiness. Une US `PAS PRÊTE` n'entre pas dans `tdd-pair` — c'est la même règle dure, vue depuis l'entrée. C'est la seule étape du flux sans autorité propre — d'où une commande et non un agent.

Flux complet : `/refine-us` → validation PO → `tdd-pair` → `code-reviewer`.

Pour une spécification entière : `/us-from-spec <fichier>` → relecture et validation PO fichier par fichier → `/refine-us` sur les US à compléter → `tdd-pair`.

## Provenance des textes

Les documentations sont des **digests de lecture**, pas des reproductions. Elles citent les formulations décisives et renvoient aux pages du fichier source utilisé, à chaque fois signalé.

**Dépôt de sources** : les fichiers utilisés proviennent de dépôts GitHub publics, détaillés dans « Dépôts de sources explorés ». Ils sont téléchargés hors du dépôt, jamais commités (voir l'avertissement de copyright ci-dessous).

| Livre | Source utilisée | Pagination |
|---|---|---|
| DDD | Manuscrit final du 15 avril 2003, 359 pages | Celle du PDF ; l'édition reliée diffère |
| IDDD | PDF de 657 pages, conversion Word (texte extractible) | Page imprimée = page PDF − 43 |
| Clean Architecture | PDF de 429 pages (EPUB converti), sans folio imprimé | Page du PDF |
| Software Architecture in Practice | PDF de 460 pages, texte extractible | Page imprimée = page PDF − 19 |
| Clean Code | PDF de 462 pages, texte extractible | Page imprimée = page PDF − 31 (p. 1 = PDF 32) |
| TDD | Manuscrit de révision du 8 mars 2002, 137 pages | Celle du fichier ; en-têtes internes incohérents |
| User Stories Applied | PDF de 291 pages, texte extractible | Page imprimée = page PDF − 23 (p. 1 = PDF 24) |
| User Story Mapping | PDF de 324 pages, édition O'Reilly anglaise, texte extractible | Page imprimée = page PDF − 46 (p. 1 = PDF 47) ; romain = PDF − 2 |
| Use Cases (Writing Effective Use Cases) | Manuscrit de pré-publication du 16 septembre 1999, 204 pages | Celle du fichier (« Page N of 204 ») ; l'édition reliée diffère |
| GOOS | PDF de 385 pages, texte extractible | Page imprimée = page PDF − 25 (p. 1 = PDF 26) |
| Refactoring | PDF numérisé de 337 pages (« Another stupid release 2002J »), listings Java dégradés par l'OCR | Celle du PDF ; les renvois internes du livre sont décalés |
| Working Effectively with Legacy Code | PDF de 458 pages, texte extractible | Page imprimée = page PDF − 23 (p. 3 = PDF 26) |
| PoEAA | PDF de 487 pages, édition électronique sans folio imprimé | Page du PDF ; l'édition imprimée en compte 560 |
| Release It! | PDF de 350 pages, 1<sup>re</sup> édition (2007) | Celle du fichier ; le corps est paginé comme le PDF |
| Continuous Discovery Habits | Traduction zh-CN non officielle, marqueurs de page de l'édition PDF de 271 pages | Page du PDF d'origine ; **non revérifiée** contre l'édition anglaise |
| Jobs to be Done | PDF de 202 pages, texte extractible | Page imprimée = page PDF |
| The Scrum Guide | PDF de 14 pages (couverture + 13 pages imprimées), texte extractible | Page imprimée = page PDF − 1 (p. 1 = PDF 2) |

**Avertissement de copyright** : ce kit ne contient **aucun texte intégral de livre**. Les citations sont courtes, attribuées et paginées, dans un but de documentation interne. Ne pas y ajouter de PDF, d'EPUB ou de `.mobi` sous droits : les sources restent hors du dépôt.

**Fidélité** : quand un passage est absent, tronqué ou illisible dans la source, la documentation l'écrit (`[texte illisible]`, « contenu manquant »). Aucun trou n'est comblé par déduction. Quand Beck ou Evans se contredit ou laisse une question ouverte, c'est conservé comme tel.

## Dépôts de sources explorés

Les fichiers de référence sont téléchargés depuis des dépôts GitHub publics et stockés dans `_refs/`, **ignoré par `.gitignore`** : ils ne sont ni commités, ni redistribués, ni joints à une release. Les liens ci-dessous documentent une provenance, pas une recommandation — aucun de ces dépôts n'a de licence, et leurs contenus sont des livres commerciaux déposés sans autorisation. Ils peuvent disparaître à tout moment ; c'est pourquoi la valeur du kit est dans `docs/agent-kit/`, jamais dans `_refs/`.

| Dépôt | Nature | Ce qui en vient | Verdict |
|---|---|---|---|
| [ivanarandac/Books](https://github.com/ivanarandac/Books) | 78 PDF, 758 Mo, un seul commit (2018), sans licence | **9 des 15 sources**, dont 7 fidèles à la pagination citée | retenu |
| [zhyhy/Awesome-CS-Books-Warehouse](https://github.com/zhyhy/Awesome-CS-Books-Warehouse) | 156 ebooks en Git LFS, 2,56 Go | IDDD (657 p., la source exacte du doc), *Refactoring* 2ᵉ éd., *DDIA*, *GoF* | retenu |
| [gmoral/Books](https://github.com/gmoral/Books) | 31 fichiers (22 PDF, 9 EPUB), 340 Mo, sans licence | **les deux sources qui manquaient** : Cohn (291 p.) et *SAPI* 4ᵉ éd. (460 p.) — paginations identiques aux docs | retenu |
| [sdcuike/Clean-Code-Collection-Books](https://github.com/sdcuike/Clean-Code-Collection-Books) | 36 ebooks, 269 Mo, sans licence | Feathers, *Working Effectively with Legacy Code* (458 p., texte) et *Designing Software Architectures* (Cervantes & Kazman), la source d'ADD | retenu |
| [sugarac/JS-Books](https://github.com/sugarac/JS-Books) | 40 ebooks, 233 Mo, sans licence | le même Feathers, texte identique, fichier plus lourd (6,9 Mo contre 3,3) | doublon |
| [Jessinra/READING-general-programming-books](https://github.com/Jessinra/READING-general-programming-books) | 63 ebooks, 436 Mo, sans licence | le même Feathers en EPUB, plus *Implementation Patterns* (Beck) et *Re-Engineering Legacy Software* | doublon |
| [GunterMueller](https://github.com/GunterMueller?tab=repositories) | 671 dépôts, 55,9 Go — archive de rétro-informatique (Oberon, Prolog, compilateurs de Wirth) | rien : ses 7 collections de livres sont des forks d'`ivanarandac` | écarté |
| [wx-chevalier/Awesome-Books-Notes](https://github.com/wx-chevalier/Awesome-Books-Notes) | 101 notes en chinois, aucun fichier | rien : catalogue bibliographique ; a seulement révélé Ousterhout et Patton | écarté |

**Trois sources ne viennent pas de ces dépôts.** *Continuous Discovery Habits* vient de `MadebyNight/continuous-discovery-habits-zh-cn`, une traduction chinoise non officielle qui conserve les marqueurs de page de l'édition PDF ; *Jobs to be Done* vient d'un PDF récupéré sur `pdfcoffee.com`, sans dépôt ; *The Scrum Guide* vient du PDF officiel publié par les auteurs en novembre 2020 sous licence CC BY-SA 4.0. Les trois restent hors du dépôt git, comme les autres, et leur régime de preuve est déclaré dans le `00-index.md` correspondant.

**Trois constats qui ont servi au kit.**

1. **Un dépôt de livres n'est pas une source.** Quatorze fichiers sur dix-sept correspondent exactement au nombre de pages cité par le doc ; trois en diffèrent (l'édition publiée d'Evans au lieu du manuscrit de 2003, une pagination décalée pour *Clean Architecture*, et une traduction chinoise pour *Continuous Discovery Habits*). Sans vérifier ce nombre, une citation peut sembler juste et renvoyer au mauvais passage — et un fichier peut n'être qu'un extrait : le premier `Building Microservices.pdf` récupéré faisait 102 pages pour un livre qui en compte 473.
2. **Les collections de livres sont un petit monde.** Les sept « collections » de GunterMueller ont toutes `ivanarandac` pour parent. Et *Working Effectively with Legacy Code* apparaît dans trois dépôts indépendants (sugarac, sdcuike, Jessinra) : même texte, octets différents, 6,9 Mo contre 3,3 Mo pour le même contenu. Changer de profil ne change pas les livres, et dédoublonner demande de comparer le texte extrait — pas la taille du fichier.
3. **Les notes ne remplacent pas les livres.** Le dépôt de wx-chevalier est utile comme bibliographie (convention `{année}~{auteur}~《titre》`), pas comme source : pas de pagination, pas d'édition, et des notes d'inégale qualité (72 caractères pour SRE, 193 000 pour DDIA).

**Aucun doc du kit n'est plus sans source** : les dix-sept livres du périmètre ont leur fichier. Trois candidats restent hors kit, faute d'exemplaire :

| Livre | Doc concerné | Statut |
|---|---|---|
| John Ousterhout, *A Philosophy of Software Design* | `clean-code` / `clean-architecture` | absent de tous les dépôts explorés |
| Skelton & Pais, *Team Topologies* | `architecture-practice` (organisation) | absent |
| McConnell, *Code Complete* 2nd ed. | aucun | référencé dans le dépôt LFS zhyhy, **objet purgé** |

En revanche *Site Reliability Engineering* (550 p.), *Enterprise Integration Patterns* (574 p.), *Continuous Delivery* (497 p.), *UML Distilled*, *DDIA*, *Refactoring* 2ᵉ éd., *GoF* et *Designing Software Architectures* sont **sur l'étagère sans dossier de distillation** : ce sont des candidats, pas des manques d'approvisionnement.

**Trois écarts assumés**, qui ne bloquent rien mais interdisent de vérifier une citation au pied de la lettre : *DDD* (l'édition publiée de 446 pages, quand le doc cite le manuscrit de 2003 en 359 pages), *Clean Architecture* (444 pages contre 429 citées) et *Continuous Discovery Habits* (traduction chinoise non officielle, pages non revérifiées contre l'anglais). Dans les trois cas, lire le fichier est légitime ; contrôler une page ne l'est pas.

## Livres à acquérir

Le kit ne comble pas un trou en inventant. Ces livres manquent encore, par ordre d'utilité. Chacun indique ce qu'il débloque, pas seulement son sujet.

| Priorité | Livre | Édition | Ce qu'il débloque |
|---|---|---|---|
| 1 | *Impact Mapping* | Gojko Adzic, Provoking Thoughts, 2012 | Supprime le dernier skill importé (`mapping-desired-behavior-impacts`) ; ~90 pages |
| 2 | *Escaping the Build Trap* | Melissa Perri, O'Reilly, 2018 | Pourquoi la demande est fausse : ce qu'aucun livre du kit ne dit. Ouvre le kit PM |
| 3 | *Inspired* | Marty Cagan, 2ᵉ éd., Wiley, 2017 | Définition du rôle PM, discovery contre delivery |
| 4 | *The Mom Test* | Rob Fitzpatrick, 2013 | Technique d'entretien ; complète Torres sans la doubler |
| 5 | *Lean Analytics* **ou** *Good Strategy Bad Strategy* | Croll & Yoskovitz 2013 / Rumelt 2011 | Une seule des deux, selon le trou : mesurer une métrique, ou écrire une stratégie |
| 6 | *A Philosophy of Software Design* | Ousterhout, 2ᵉ éd. 2021 | Complexité accidentelle ; absent de tous les dépôts explorés |
| 7 | *Team Topologies* | Skelton & Pais, 2019 | Frontières d'équipes — organisation, pas décision de code |
| 8 | *Code Complete* | McConnell, 2ᵉ éd. 2004 | ~960 pages, à digérer par tranches |

**Déjà sur l'étagère, ne pas retélécharger** : *Site Reliability Engineering*, *Enterprise Integration Patterns*, *Continuous Delivery*, *UML Distilled*, *DDIA*, *Refactoring* 2ᵉ éd., *GoF*, *Designing Software Architectures*, *Working Effectively with Legacy Code*. Ils attendent un digest, pas un téléchargement.

**À ne pas prendre** : SAFe, PMBOK et PRINCE2 (cadres organisationnels, pas des décisions) ; les résumés de livres (pas de pagination, donc aucune citation possible) ; les recueils de templates PO (ils périssent avec l'outil) ; les trois Cagan (*Inspired* suffit pour le rôle).

**Contraintes d'acquisition**, les mêmes pour chaque livre : PDF avec **couche texte** (pas un scan), **nombre de pages connu**, **édition identique** à celle qu'on citera. Un fichier de ~100 Ko pour 300 pages est un leurre — c'est le test qui a révélé le faux PDF de 3 pages documenté dans `_refs/README.md`.

## Ce que le kit n'est pas

- **Pas un substitut aux livres.** Les digests servent à retrouver une règle, un pattern, une citation ; ils ne remplacent pas la lecture.
- **Pas un ensemble de recettes.** Les skills donnent des critères de décision et des signaux de revue, pas des procédures à dérouler.
- **Pas une garantie de qualité.** Un skill appliqué sans jugement produit du code conforme au texte et mauvais pour le problème.

## Ajouter un livre

1. **Extraire** le texte (PDF → texte, pages balisées). Conserver la source hors du dépôt.
2. **Découper** en parties de 30 à 40 pages.
3. **Digérer** chaque partie : structure par chapitre, citations décisives, exemples pas à pas, erreurs et impasses assumées, vocabulaire anglais conservé.
4. **Écrire** `docs/agent-kit/<livre>/00-index.md` (carte, pagination, ce que le livre ne donne pas) puis les fichiers thématiques.
5. **Écrire** un ou plusieurs skills : règles dures, arbre de décision, signaux d'alerte, checklist de revue, format de réponse. Un skill = une question : si le livre en couvre plusieurs, en écrire plusieurs.
6. **Vérifier** la traçabilité de chaque affirmation du skill : `python3 scripts/verify-kit.py` contrôle la mécanique (chemins, index, bornes de pagination, frontmatter), pas le fait que la page citée soutient bien la règle.
7. **Mettre à jour** ce README et le tableau d'état — puis relancer `verify-kit.py`, qui refuse un livre non déclaré.

Un livre = un incrément. Ne pas ouvrir deux livres en parallèle.

## Convention de rédaction

- **Documentation et textes utilisateur en français.**
- **Noms de fichiers, dossiers, identifiants, code et commits en anglais.**
- **Noms de patterns en MAJUSCULES** (AGGREGATE, VALUE OBJECT, BOUNDED CONTEXT) dans les skills et les docs.
- **Pagination toujours référencée** au fichier source utilisé.
- **Aucune invention** : une règle non présente dans le livre est signalée comme une interprétation.
