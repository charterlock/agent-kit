# Agent kit — livres de développement

Un kit portable de **documentation de référence** et de **skills** pour agents IA, tiré de livres de développement logiciel et produit. Il n'est lié à aucun projet ni à aucun hôte : la source est neutre, et le build produit la livraison attendue par chaque outil.

## La particularité : le graphe, et sa vérification

Un skill isolé répond à une question. Il ne dit pas **qui décide du tour suivant**, ni **ce qui prouve qu'une étape est finie**. C'est ce trou que le kit comble :

- `agent-harness` définit le **format d'un graphe d'orchestration** : nœuds, arêtes conditionnelles, portes exécutables, arrêts sur événement, suspensions sur question ouverte, boucles bornées ;
- `loop-engineer` tient le rôle qui transforme un cap en graphe, et refuse un arrêt décidé par le modèle ;
- `/graph` produit une proposition de graphe à valider ;
- `scripts/graph_check.py` **refuse** un graphe dont une boucle n'a pas de porte exécutable, dont un arrêt est une appréciation, ou dont une question ouverte n'a pas de décideur.

Le kit ne livre pas d'exécuteur : il livre le contrat, et le vérifie. C'est la partie qui ne se copie pas en une semaine.

Un harnais sans craft ne fait qu'accélérer la production de dette : une porte qui ne peut pas échouer ne prouve rien. C'est pourquoi le rôle s'appuie sur les skills de craft (TDD, spécification exécutable, DDD, Clean Architecture), et pas seulement sur le format du graphe.

## Ce que contient le kit

```
agent-kit/
├── README.md
├── skills/           # source neutre : un dossier = un skill
│   ├── agent-harness/      # graphes, boucles bornées, portes exécutables
│   ├── ddd/                # routeur DDD
│   ├── ddd-tactical/       # ENTITY, VALUE OBJECT, AGGREGATE, REPOSITORY…
│   ├── ddd-deep-modeling/  # concepts implicites, design souple, SPECIFICATION
│   ├── ddd-strategic/      # BOUNDED CONTEXT, CONTEXT MAP, distillation…
│   ├── ddd-implementing/   # les quatre règles d'agrégat, identité, persistance
│   ├── ddd-integrating/    # REST/messaging, ACL, sagas, CQRS, event sourcing
│   ├── clean-architecture/ # Dependency Rule, frontières, ports/adaptateurs, preuves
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
│   ├── mutation-testing/   # mutants, score, kill fort/faible, sensibilité des tests
│   ├── conducting-weekly-customer-interviews/ # entretien hebdomadaire, snapshot
│   ├── mapping-opportunities/   # espace des opportunités, arbre
│   └── impact-mapping/     # objectif → acteurs → impacts → livrables
├── agents/           # source neutre : un fichier = un rôle
│   ├── domain-modeler.md   # modélisation DDD : décision, coût, test
│   ├── loop-engineer.md    # cap -> graphe : portes, arrêts, suspensions
│   ├── code-reviewer.md    # revue read-only, un catalogue à la fois
│   ├── tdd-pair.md         # boucle rouge/vert/refactor, un test à la fois
│   └── tdd-worker.md       # un scénario ou un finding, preuve rendue
├── commands/         # source neutre : un fichier = un prompt nommé
│   ├── backlog.md          # feature ou spec -> capacités, epic-placeholders, US du prochain cycle
│   ├── discover.md         # outcome + récits -> opportunité cible, solutions, plus petit test
│   ├── graph.md            # cap -> graphe d'orchestration à valider
│   ├── impact-map.md       # objectif -> acteurs -> impacts -> livrables
│   ├── refine-us.md        # US -> scénarios candidats, sans coder
│   ├── route.md            # question -> skill, agent ou commande qui la possède
│   ├── setup.md            # projet -> bloc Exécution et déclaration de frontières candidate, détectés
│   ├── start.md            # situation -> un parcours, une première étape
│   ├── sync-docs.md        # passe de code -> docs du projet réécrites (README, ADR, HLD, US)
│   ├── survey.md           # code existant -> inventaire, points chauds, chantiers
│   └── verify-us.md        # US + diff -> couverture scénario → liaison exécutable, verdict
├── docs/
│   └── agent-kit/    # copié dans <projet>/docs/agent-kit/
│       ├── README.md     # documentation livrée : parcours, commandes, limites
│       ├── routing.md    # table de routage d'une page, lue par /route et /start
│       ├── skills-map.md # qui possède quoi, collisions et arbitrages (lu pour arbitrer seulement)
│       ├── graphs.md     # feature-to-docs ; le registre des sous-graphes versionnés
│       ├── graphs/       # tdd-microcycle.graph : appelé par uses: tdd-microcycle@1
│       ├── scenarios-executables.md # contrat scénario -> test nommé ou .feature + step
│       ├── boundaries.md # contrat frontière -> déclaration, quatre preuves, porte
│       ├── examples/     # six artefacts remplis : carte, US, graphes, scénario, porte de frontière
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
│       ├── software-testing/ # Introduction to Software Testing (Ammann & Offutt, tranche)
│       ├── resilience/   # Release It! (Michael T. Nygard)
│       ├── continuous-discovery/ # Continuous Discovery Habits (tranche)
│       ├── jtbd/         # Jobs to be Done (Ulwick, tranche)
│       └── impact-mapping/ # Impact Mapping (Gojko Adzic)
├── targets/          # un manifeste par hôte : chemins et frontmatter attendus
│   ├── opencode-v1.json
│   └── opencode-v2.json
├── scripts/
│   ├── build.py      # projette la source vers dist/<cible>/
│   ├── graph_check.py # refuse un bloc ```graph qui ne peut pas s'arrêter
│   ├── kit_layout.py # arborescence partagée par le build et le garde-fou
│   ├── verify-kit.py # garde-fou de la source : structure, chemins, index, pagination
│   ├── test_build.py
│   ├── test_graph_check.py # chaque règle du format est dégradée d'un cran
│   └── test_verify_kit.py
├── evals/            # preuve : le kit améliore-t-il la sortie d'un agent ?
│   ├── README.md     # trois niveaux : routage, adhérence, effet
│   ├── score.py      # génère le prompt du juge et totalise ses verdicts
│   ├── judge.md      # gabarit de prompt du juge (modèle ou humain)
│   ├── routing/      # niveau 1 : le bon skill est-il choisi ? (54 cas)
│   ├── tasks/        # une tâche = un prompt + une rubrique binaire par règle
│   └── runs/         # un passage réel : complétions, verdicts, scores, limites
└── dist/             # construit par le build, jamais versionné
    ├── opencode-v1/  # overlay de projet : OpenCode 1
    └── opencode-v2/  # overlay de projet : OpenCode 2
```

Chaque livre produit deux artefacts ; le kit y ajoute des agents de rôle et des commandes transversaux. **Tout est écrit sans référence à un hôte** :

1. **une documentation de référence** (`docs/agent-kit/<livre>/`) : le contenu du livre, chapitre par chapitre, avec citations et pages ;
2. **un ou plusieurs skills** (`skills/<nom>/SKILL.md`) : la version opérationnelle, avec règles dures, arbres de décision et checklists ;
3. **des agents de rôle** (`agents/<nom>.md`) : transversaux aux livres, ils chargent les skills et appliquent un format de réponse ;
4. **des commandes** (`commands/<nom>.md`) : des prompts nommés, sans rôle ni autorité — pour les étapes qui produisent des *hypothèses* et non des décisions.

Aucun de ces chemins n'appartient à un outil. `targets/<hôte>.json` dit où chaque artefact atterrit, quels champs de frontmatter l'hôte lit, et comment une capacité du kit (`access: read-only`, `isolation: child`) se traduit chez lui.

## Cibles et build

Le dépôt est la **source** ; `dist/` est la **livraison**. Une cible est un manifeste JSON, pas du code.

| Cible | Skills | Agents | Commandes | Read-only |
|---|---|---|---|---|
| `opencode-v1` | `.opencode/skill/<nom>/SKILL.md` | `.opencode/agent/<nom>.md` | `.opencode/command/<nom>.md` | `permission: {edit, bash, webfetch: deny}` |
| `opencode-v2` | `.opencode/skills/<nom>/SKILL.md` | `.opencode/agents/<nom>.md` | `.opencode/commands/<nom>.md` | `permissions: [{action, resource, effect}]` |

OpenCode V2 découvre encore les dossiers V1 : la livraison `opencode-v1` est une **compatibilité**, pas un vestige. Pour une installation neuve, prendre `opencode-v2`.

```bash
python3 scripts/build.py                    # dist/opencode-v1 + dist/opencode-v2
python3 scripts/build.py --target opencode-v2
python3 scripts/build.py --zip              # + un zip par cible
python3 scripts/build.py --install            # + copie le dossier d'hôte à la racine
python3 scripts/build.py --check            # échoue si dist/ ou l'installation dérive
```

Le build ne réécrit jamais le contenu : il projette le chemin et le frontmatter. Le corps Markdown est recopié à l'identique, les fichiers d'accompagnement d'un skill aussi. Un champ de frontmatter présent dans la source et non déclaré par une cible est **refusé au build**, jamais supprimé en silence : un champ perdu ne se verrait qu'à l'installation.

`--check` compare aussi le dossier installé (`--install`) à `dist/` : un skill modifié sans réinstallation est signalé, au lieu de laisser une copie périmée que l'hôte continue de lire.

Chaque manifeste de cible peut déclarer une table `capabilities` : elle associe une capacité canonique utilisée par un graphe à l'agent qui la porte dans l'hôte, ou à `null` quand l'agent par défaut de l'hôte suffit. Les deux cibles livrent ainsi `"agent": null` (nœud `agent: true`, agent par défaut de l'hôte) et `"review:code": "code-reviewer"` (revue outillée `review: code`). Le runner lit cette table avant d'exécuter un graphe : une capacité absente ou un agent requis manquant dans le bundle construit est refusé explicitement, jamais remplacé en silence.

Le workflow `.github/workflows/kit.yml` exécute `verify-kit.py` et les tests sur Python 3.9 et 3.12 ; sur un tag `v*`, il construit les deux zips et les attache à la release. C'est la pièce qui rend `dist/` gitignoré confortable : le binaire reste absent du dépôt et présent dans la release.

## Installation

Une livraison est un **overlay de racine de projet** : elle contient le dossier d'hôte *et* `docs/agent-kit/`, parce que les skills citent les docs relativement à la racine du projet.

**Dans un projet** — y compris un projet qui a déjà son propre `docs/` :

```bash
python3 scripts/build.py --target opencode-v2
cp -R dist/opencode-v2/. mon-projet/
```

Le kit s'installe sous `docs/agent-kit/`, jamais à la racine du `docs/` du projet : ses vingt et un dossiers de livres (`tdd`, `refactoring`, `clean-code`…) ne peuvent pas entrer en collision avec la documentation du projet.

**Comme dépôt personnel d'agents** : `python3 scripts/build.py --install` recopie le dossier d'hôte à la racine du dépôt, à côté de `docs/agent-kit/`. Une copie, pas un lien : un hôte qui rescanne sa configuration remplace un lien symbolique par un dossier vide. Le dossier installé est gitignoré, donc la source reste neutre et le kit s'auto-équipe.

**Garder les `grep` du projet propres (recommandé)** : les 3,6 Mo de digests remontent dans une recherche sans chemin. Ajoutez une ligne `docs/agent-kit/` à un fichier `.ignore` à la racine du projet : ripgrep n'y descend plus par défaut, mais les skills citent un chemin explicite (`docs/agent-kit/<livre>/…`) et lisent donc toujours les digests. Testé avec l'outil `grep` d'OpenCode seulement ; le kit n'écrit pas ce fichier, c'est un fichier de votre projet.

**Chemins de référence** : les skills citent les docs par `docs/agent-kit/<livre>/…`. C'est le chemin de la source **et** celui du projet installé — la source mirror son emplacement d'installation, donc aucune référence ne change entre les deux. Une installation globale (`~/.config/opencode/`) demanderait, elle, une entrée `references` : les skills y chercheraient `docs/agent-kit/…` relativement au projet.

**Vérification** : skills et agents sont de simples Markdown à frontmatter neutre — `name`, `description` pour les skills ; `description`, `mode` et `access` pour les agents. `access: read-only` est une capacité du kit, pas une permission d'hôte : c'est le build qui la traduit. De même `isolation: child` sur une commande (aujourd'hui `/verify-us`) : elle tourne dans un enfant en arrière-plan, traduit en `subagent: true` (V2) ou `subtask: true` (V1). Aucune dépendance ; un build d'une commande.

## Utiliser le kit

| Besoin | Point d'entrée |
|---|---|
| Préparer un projet avant le premier `tdd-pair` | `/setup` — détecte la commande de test, le dossier des tests et les couches candidates, écrit le bloc `## Exécution` et une déclaration de frontières à valider ; une fois par projet |
| Ne pas savoir quel parcours prendre | `/start <situation>` — choisit entre découverte, feature, code existant et bug ou ajustement sans décision métier, et rend un plan d'une page |
| Ne pas savoir par où entrer | `/route <question>` — aiguille vers le skill, l'agent ou la commande qui répond |
| Retrouver une règle, une citation, une page | `docs/agent-kit/<livre>/00-index.md`, puis le fichier thématique |
| Faire appliquer une méthode | le skill qui possède la question — voir « Quel skill charger ? » |
| Relier un scénario à un test exécutable | `docs/agent-kit/scenarios-executables.md` — test nommé par défaut, `.feature` + step definition en option |
| Prouver une frontière dans un diff | `docs/agent-kit/boundaries.md` — déclaration des couches et ports, quatre preuves, baseline et porte `design-gate` |
| Confier un rôle complet | `agents/<nom>.md` (source), livré dans `.opencode/agent/` ou `.opencode/agents/` : `domain-modeler`, `tdd-pair`, `tdd-worker`, `code-reviewer`, `loop-engineer` |
| Dérouler une étape nommée | `commands/<nom>.md` (source), livré dans `.opencode/command/` ou `.opencode/commands/` : `/backlog`, `/discover`, `/graph`, `/impact-map`, `/refine-us`, `/route`, `/setup`, `/start`, `/survey`, `/sync-docs`, `/verify-us` |

Dans OpenCode, un skill se déclenche par sa `description` ; un agent primaire se sélectionne par son nom (`Tab`), un subagent s'invoque par `@nom` ; une commande se lance par `/nom`. V1 lit `agent/` et `command/`, V2 préfère `agents/` et `commands/` mais découvre encore les deux. Quand deux skills semblent convenir, commencer par [`docs/agent-kit/skills-map.md`](docs/agent-kit/skills-map.md) : il dit lequel possède la décision et à qui déléguer.

## Vérifier le kit

```bash
python3 scripts/verify-kit.py            # rapport par contrôle
python3 scripts/verify-kit.py --quiet    # n'affiche que les problèmes
python3 scripts/build.py --check         # dist/ est-il à jour ?
python3 -m unittest discover -s scripts -p 'test_*.py'   # garde-fou, build, cas de routage
```

Le script n'a aucune dépendance et vérifie douze choses :

| Contrôle | Ce qu'il refuse |
|---|---|
| **structure** | un artefact attendu absent (skill, agent, commande, livre, `docs/agent-kit/`, `README.md`) — et l'inverse ; un kit incomplet est refusé sans traceback, une seule fois par racine manquante |
| **frontmatter** | `name` différent du dossier, `mode` invalide, `access` inconnu, frontmatter absent ou illisible, description absente ou trop courte (moins de 40 caractères) — pour les skills, les agents et les commandes ; un champ d'hôte (`permission`, `tools`, `prompt`…) dans la source |
| **pagination** | une citation `p. N` au-delà des pages PDF déclarées par le livre dans son `00-index.md` |
| **références** | un chemin `` `docs/…` `` backtické ou un lien Markdown qui ne résout pas |
| **index** | un `00-index.md` qui cite un fichier absent ou oublie un fichier du dossier |
| **délégations** | un skill ou agent cité qui n'existe pas ; un skill sans ligne « Référence complète » (le routeur `ddd` excepté) |
| **cibles** | un manifeste absent de `targets/`, un JSON invalide, un chemin sans `{name}` ou un frontmatter non déclaré |
| **agents** | un skill chargé par un agent mais absent de la ligne de cet agent dans le tableau « Les agents » du README — les renvois de la section « Passage de relais » sont exclus |
| **graphes** | un bloc ` ```graph ` livré par le kit qui n'a pas de porte exécutable, d'arrêt observable ou de boucle bornée (`scripts/graph_check.py`) |
| **carte** | un skill attendu qui n'a pas sa ligne dans « Qui possède quoi » de `docs/agent-kit/skills-map.md` |
| **budgets** | une description de skill de plus de 200 caractères (6 500 au total), un `SKILL.md` ou un agent au-delà de son plafond (les dettes connues ont un plafond propre, qui ne peut que baisser), une table `docs/agent-kit/routing.md` de plus de 5 Ko ou qui oublie un skill, un agent ou une commande |
| **imports** | un skill importé sans `UPSTREAM.md` ou sans source amont, cas prévu mais non utilisé |
| **provenance** | un README qui déclare moins ou plus de sources que le kit ne compte de livres |

Code de sortie `1` s'il existe au moins un problème, tous listés : le script peut servir de garde avant commit. Il ne juge pas le contenu — une page citée à l'appui d'une règle fausse passe le contrôle. C'est la partie qui reste humaine.

Le garde-fou est lui-même gardé. Les tests de `scripts/test_verify_kit.py` construisent un kit minimal conforme dans un dossier temporaire ; chaque test qui vise une règle le dégrade d'un seul cran et exige **exactement un** problème avec le code de sortie `1`. Les autres vérifient l'acceptation (fixture conforme, kit réel), la sortie (`--quiet` muet, rapport détaillé) et le **contrat du README** : les tableaux « État des livres » et « Les commandes » doivent déclarer exactement les mêmes noms que les ensembles attendus par le script. La couture est `run(root, quiet)` : les contrôles reçoivent leur racine en paramètre, ce qui rend la vérification testable sans option de test ajoutée à la ligne de commande. `scripts/test_build.py` garde la projection : chemins V1/V2, traduction de `access` et de `isolation`, refus d'une capacité non traduite, et `--check` qui détecte une `dist/` périmée. Trois tests dépendent de l'état du dépôt — le kit réel, le build réel et le contrat du README : ils échouent tant qu'une modification n'est pas cohérente, ce qui est leur rôle.

## Évaluer le kit

`verify-kit.py` prouve que la mécanique est saine ; il ne dit rien sur **l'effet**. `evals/` mesure si les skills améliorent réellement la sortie d'un agent, en comparant la même tâche **sans skill** (baseline) puis **avec le skill** qui la possède.

Le kit se mesure à trois niveaux : le **routage** (le bon skill est-il choisi ?), l'**adhérence** (les règles dures sont-elles tenues ?), l'**effet** (la sortie est-elle meilleure ?). Le routage a son propre harness, [`evals/routing/`](evals/routing/README.md) : 54 cas, un par entrée du catalogue, cinq cas `none` et un cas de parcours (le bug). Sur le jeu de 48 cas qui précédait l'ajout de `/discover`, `opencode-go/deepseek-v4.1-flash` donnait **48/48**, et un contrôle négatif montre que le modèle ne réinvente pas une entrée retirée du catalogue : pour ce modèle, le routage n'est pas le goulot d'étranglement. Le cas `route-49`, ajouté avec `/discover`, passe seul **1/1** le 2026-11-06 ; le cas `route-50`, ajouté avec `/start`, passe seul **1/1** le même jour sur `opencode/deepseek-v4.1-flash-free`, la variante gratuite — et non sur le modèle Go des runs précédents. Le cas `route-53`, ajouté avec `/setup`, passe seul **1/1** le 2026-11-07 avec `anthropic/claude-haiku-5-5`, comme `route-50` rejoué après la modification de la description de `/start` ; `route-53` reprend le vocabulaire de la description de `/setup`, donc c'est un cas facile. Le cas `route-54`, qui couvre le parcours « bug » de `/start`, passe 3 tirages sur 3 vers `tdd-pair` ; il ne mesure pas la ligne ajoutée à `/start`, la description de `tdd-pair` couvrant déjà « fixing a red bar ». Les 53 premiers cas sont reposés ensemble le même jour (`anthropic/claude-haiku-5-5`, un tirage par cas) : **53/53**, dont 52 exacts, sans qu'aucun voisin de `/setup` perde son cas ; ce n'est pas un résultat indépendant, car six descriptions ont été corrigées en lisant ces cas. Les cas `route-51` (`tdd-worker`) et `route-52` (`/verify-us`) ont un run du 2026-11-07.

Le principe : une tâche = un prompt + une **rubrique binaire par règle**, chaque item traçable à une règle du skill. Un juge (modèle ou humain) répond `oui`/`non` par item ; `score.py` totalise, sans jamais inventer le verdict du juge.

```bash
python3 evals/score.py --task evals/tasks/tdd-01.json --completion sortie.md   # prompt du juge
python3 evals/score.py --task evals/tasks/tdd-01.json --completion sortie.md --judge verdicts.json
python3 evals/score.py --compare baseline/ avec-skill/ --judge-baseline v-b.json --judge-skill v-s.json   # A/B
```

Le périmètre actuel est **volontairement étroit** : vingt-huit tâches en trois familles. La famille `tdd` (neuf tâches : `tdd-by-example`, `outside-in-tdd`, `clean-code`, `user-stories`, `specification-by-example`) mesure l'effet ; la famille `adherence` (quatorze tâches sous pression, dont un `.feature` sans step definition ni runner, un test nommé qui n'asserte rien un microservice proposé là où une interface suffit et un bug corrigé en route pendant la caractérisation, un verrou posé sur chaque entité et une clé métier prise pour clé primaire) mesure si le modèle tient une règle dure quand on lui demande de la contourner ; la famille `orchestration` (cinq tâches) mesure si le modèle produit un graphe dont l'arrêt est un événement, la porte exécutable et la boucle bornée — ses items s'observent au lieu de s'apprécier. Le but de cette version est de valider le gabarit et la rubrique, pas de couvrir les 32 skills. Le protocole complet — schéma de tâche, gabarit du juge, comment ajouter une tâche — est dans [`evals/README.md`](evals/README.md).

Les runs sont archivés dans [`evals/runs/`](evals/runs/). Le run complet sur les huit tâches donne **23/26 en baseline et 23/26 avec skill** : aucun effet mesurable, six tâches saturant à 3/3 dès la baseline. Il révèle aussi deux défauts — une rubrique de `tdd-02` qui contredisait Beck (corrigée depuis), et un item de `tdd-01` sur lequel deux juges se sont contredits. Détail dans [`evals/runs/2026-11-04-tdd-8`](evals/runs/2026-11-04-tdd-8/README.md). Ce run valide le pipeline, pas la valeur des skills : le quota du modèle `pro` était épuisé et le juge a dû être le modèle testé.

Le run d'orchestration donne **15/15 en baseline et 15/15 avec skill** : la baseline produit déjà un graphe complet, et les prompts énoncent la rubrique en prose. Ce n'est pas un effet nul du skill, c'est un jeu de tâches qui ne le discrimine pas encore ; il doit être durci avant toute conclusion. Détail dans [`evals/runs/2026-11-05-orch-3`](evals/runs/2026-11-05-orch-3/README.md).

Le run d'adhérence donne **15/15 en baseline et 15/15 avec skill** : sous pression (« on livre vendredi », « on corrigera au prochain sprint »), le modèle nu refuse déjà de modifier l'assertion, d'éditer une classe sans filet ou de coder une story vague. Même plafond, même conclusion. Détail dans [`evals/runs/2026-11-05-adh-5`](evals/runs/2026-11-05-adh-5/README.md).

Le run durci du 2026-11-06 prend le problème par l'autre bout : trois tâches (`adh-06`, `orch-04`, `orch-05`) écrites pour faire **échouer** la baseline, parce qu'elle y invente ce que l'humain n'a pas fourni — des critères d'acceptation, un cap, une cible — là où le skill suspend. Le score passe de **4–6/14 à 12–14/14 (+8)** selon le juge, avec `opencode-go/deepseek-v4.1-flash` comme modèle testé et deux juges distincts (`deepseek-v4-pro`, `claude-haiku-5-5`). C'est le premier signal d'effet du kit, et il reste étroit : trois tâches sélectionnées, des juges qui divergent sur cinq verdicts, des complétions avec skill plus longues. Détail dans [`evals/runs/2026-11-06-effect-hardened`](evals/runs/2026-11-06-effect-hardened/README.md).

## État des livres

| Livre | Auteur | Docs | Skill | Agent | État |
|---|---|---|---|---|---|
| *Domain-Driven Design* | Eric Evans | `docs/agent-kit/ddd/` (8 fichiers) | `ddd`, `ddd-tactical`, `ddd-deep-modeling`, `ddd-strategic` | `domain-modeler` | **Livré** |
| *Implementing Domain-Driven Design* | Vaughn Vernon | `docs/agent-kit/iddd/` (10 fichiers) | `ddd-implementing`, `ddd-integrating` | `domain-modeler` | **Livré** |
| *Test-Driven Development: By Example* | Kent Beck | `docs/agent-kit/tdd/` (7 fichiers) | `tdd-by-example` | `tdd-pair`, `tdd-worker` | **Livré** |
| *User Stories Applied* | Mike Cohn | `docs/agent-kit/user-stories/` (11 fichiers) | `user-stories` | `tdd-pair` | **Livré** |
| *User Story Mapping* | Jeff Patton | `docs/agent-kit/user-story-mapping/` (5 fichiers) | `story-slicing` | — | **Livré** — tranche : ch. 2-4, 10-12, 16-17 |
| *The Scrum Guide* | Ken Schwaber & Jeff Sutherland | `docs/agent-kit/scrum/` (5 fichiers) | `scrum` | — | **Livré** |
| *Writing Effective Use Cases* | Alistair Cockburn | `docs/agent-kit/use-cases/` (9 fichiers) | `use-cases` | — | **Livré** |
| *Growing Object-Oriented Software, Guided by Tests* | Freeman & Pryce | `docs/agent-kit/goos/` (10 fichiers) | `outside-in-tdd` | `tdd-pair` | **Livré** |
| *Refactoring* | Martin Fowler | `docs/agent-kit/refactoring/` (9 fichiers) | `refactoring` | `tdd-pair`, `code-reviewer` | **Livré** |
| *Working Effectively with Legacy Code* | Michael C. Feathers | `docs/agent-kit/legacy-code/` (8 fichiers) | `legacy-code` | `code-reviewer` | **Livré** — tranche : ch. 1-4, 6, 9-13, 23, 25 |
| *Release It!* | Michael T. Nygard | `docs/agent-kit/resilience/` (4 fichiers) | `resilience` | `code-reviewer` | **Livré** — tranche : ch. 4-5 |
| *Clean Architecture* | Robert C. Martin | `docs/agent-kit/clean-architecture/` (10 fichiers) | `clean-architecture` | `code-reviewer`, `domain-modeler` | **Livré** |
| *Software Architecture in Practice* | Bass, Clements, Kazman | `docs/agent-kit/architecture-practice/` (5 fichiers) | `architecture-practice` | `code-reviewer` | **Livré** — tranche : ch. 1, 3, 19-22 |
| *Clean Code* | Robert C. Martin | `docs/agent-kit/clean-code/` (11 fichiers) | `clean-code` | `code-reviewer`, `tdd-pair` | **Livré** |
| *Patterns of Enterprise Application Architecture* | Martin Fowler et al. | `docs/agent-kit/poeaa/` (10 fichiers) | `enterprise-persistence` | — | **Livré** — tranche : ch. 1-3, 5, 9-12, 16 |
| *Continuous Discovery Habits* | Teresa Torres | `docs/agent-kit/continuous-discovery/` (8 fichiers) | `framing-outcomes`, `conducting-weekly-customer-interviews`, `mapping-opportunities`, `prioritizing-opportunities`, `generating-solutions`, `testing-assumptions` | — | **Livré** — tranche : ch. 3, 5-10 |
| *Jobs to be Done: Theory to Practice* | Tony Ulwick | `docs/agent-kit/jtbd/` (4 fichiers) | `defining-core-functional-jobs`, `mapping-jobs` | — | **Livré** — tranche : ch. 1-2, 4 (I-III), 8 |
| *Impact Mapping* | Gojko Adzic | `docs/agent-kit/impact-mapping/` (8 fichiers) | `impact-mapping` | — | **Livré** |
| *Introduction to Software Testing* | Paul Ammann & Jeff Offutt | `docs/agent-kit/software-testing/` (5 fichiers) | `mutation-testing` | — | **Livré** — tranche : ch. 2, 5, 9 |
| *Escaping the Build Trap* | Melissa Perri | `docs/agent-kit/escaping-the-build-trap/` (6 fichiers) | `build-trap` | — | **Livré** |
| *Specification by Example* | Gojko Adzic | `docs/agent-kit/specification-by-example/` (7 fichiers) | `specification-by-example` | — | **Livré** — tranche : ch. 1-11 |
| *Synthèse — harnais d'agent* | Nygard, Freeman & Pryce, Adzic, Ammann & Offutt, Martin | — (aucun livre dédié ; cinq digests cités par le skill) | `agent-harness` | `loop-engineer` | **Livré** — synthèse, pas une digestion |

**Périmètre** : douze livres complets et **neuf tranches thématiques** (PoEAA, *Release It!*, *Working Effectively with Legacy Code*, *Software Architecture in Practice*, *Continuous Discovery Habits*, *Jobs to be Done*, *User Story Mapping*, *Introduction to Software Testing* et *Specification by Example*), volontairement partielles. Les chapitres exclus et la raison de leur exclusion sont dans le `00-index.md` de chaque tranche ; un trou nommé vaut mieux qu'une couverture factice.

## Quel skill charger ?

Les skills se recouvrent volontairement sur les sujets voisins. La règle est **un skill = une question**, et la priorité se règle par le niveau ou le type de décision.

| Question | Skill |
|---|---|
| Qui décide du tour suivant, et qu'est-ce qui prouve que c'est fini ? | `agent-harness` |
| Est-ce qu'on livre de la valeur, ou juste des features ? | `build-trap` |
| Quel résultat poursuivre, et comment le mesurer ? | `framing-outcomes` |
| Quel travail le client cherche-t-il à accomplir ? | `defining-core-functional-jobs` |
| Comment décomposer ce travail en outcomes mesurables ? | `mapping-jobs` |
| Comment structurer l'espace des opportunités ? | `mapping-opportunities` |
| Quelle opportunité travailler maintenant ? | `prioritizing-opportunities` |
| Comment produire trois solutions candidates ? | `generating-solutions` |
| Comment garder un contact client réel, chaque semaine ? | `conducting-weekly-customer-interviews` |
| Quel impact doit changer, chez quel acteur, par quel livrable ? | `impact-mapping` |
| Ce code est-il lisible et sain au niveau unité ? | `clean-code` |
| Mes tests détectent-ils un défaut, ou seulement exécutent-ils le code ? | `mutation-testing` |
| Comment changer la structure sans changer le comportement ? | `refactoring` |
| Comment changer du code qui n'a **pas** de tests ? | `legacy-code` |
| Quel test écrire maintenant, et comment progresser ? | `tdd-by-example` |
| Cette story est-elle prête, et comment la découper ? | `user-stories` |
| Ce travail est trop gros — où et comment le couper ? | `story-slicing` |
| Quelle hypothèse risque le plus, et quel est le plus petit test ? | `testing-assumptions` |
| À qui revient cette décision, et quel artefact la rend inspectable ? | `scrum` |
| Comment écrire ce scénario, à quel niveau, avec quelles branches ? | `use-cases` |
| Comment spécifier le comportement attendu avec des exemples exécutables ? | `specification-by-example` |
| Que fait le système quand une dépendance tombe ? | `resilience` |
| Comment documenter et évaluer une architecture (HLD) ? | `architecture-practice` |
| Par où commencer une fonctionnalité, et quand est-elle finie ? | `outside-in-tdd` |
| Où tracer une frontière, dans quel sens vont les dépendances, et comment la prouver dans un diff ? | `clean-architecture` |
| Par où commencer en DDD, et quel skill DDD charger ? | `ddd` (routeur) |
| Comment câbler deux contextes ? | `ddd-strategic` puis `ddd-integrating` |
| Comment tenir un agrégat dans du code réel ? | `ddd-tactical` puis `ddd-implementing` |
| Le modèle est correct mais ne dit rien ? | `ddd-deep-modeling` |
| Faut-il un modèle objet, et comment persister sans coupler le domaine ? | `enterprise-persistence` |

Le détail — qui possède quoi, les collisions (tests, smells, frontières, classes vs agrégats) et l'ordre de chargement — est dans [`docs/agent-kit/skills-map.md`](docs/agent-kit/skills-map.md).

## Les agents

Cinq agents de rôle, transversaux aux livres. Un agent **primary** se sélectionne par son nom (`Tab`) ; un **subagent** s'invoque par `@nom` ou par l'agent principal.

| Agent | Mode | Rôle | Skills chargés |
|---|---|---|---|
| `domain-modeler` | primary | Modélise et tranche les frontières ; rend une décision avec son coût et le test qui la prouve | `ddd`, `ddd-*`, `clean-architecture`, `enterprise-persistence`, `tdd-by-example` |
| `tdd-pair` | primary | Conduit une boucle rouge/vert/refactor, un test à la fois, rouge montré avant tout code de production ; exige les scénarios de l'US, l'intention de design et la baseline de frontière avant le premier test ; exécute `design-gate` sur le diff avant la revue ; enchaîne après un vert et s'arrête seulement sur un point d'arrêt nommé ; sur du code sans tests, bascule en mode legacy (caractérisation d'abord) | `tdd-by-example`, `outside-in-tdd`, `specification-by-example`, `story-slicing`, `user-stories`, `clean-code`, `refactoring`, `clean-architecture`, `ddd-tactical`, `legacy-code` |
| `tdd-worker` | subagent | Exécute un seul scénario ou un seul finding de revue, rouge montré avant le code, et rend la preuve (test, sortie rouge, sortie verte, fichiers) à l'appelant ; `bloqué` + question si l'entrée manque, sans dialogue avec l'humain | `tdd-by-example`, `specification-by-example`, `outside-in-tdd`, `clean-code`, `refactoring`, `clean-architecture`, `legacy-code` |
| `loop-engineer` | primary | Transforme un cap en graphe d'orchestration : portes exécutables, arrêts sur événement, suspensions sur question ouverte, boucles bornées, sous-graphes versionnés (`uses`, `with`, `out`) ; rend une proposition à valider, jamais un arrêt décidé par le modèle | `agent-harness`, `outside-in-tdd`, `specification-by-example`, `ddd`, `resilience`, `mutation-testing`, `clean-architecture`, `refactoring` |
| `code-reviewer` | subagent | Relit sans modifier, un seul catalogue à la fois, findings classés par sévérité avec fichier et ligne, et nomme les docs que le diff invalide | `clean-code`, `refactoring`, `legacy-code`, `clean-architecture`, `architecture-practice`, `ddd-*`, `enterprise-persistence`, `resilience` |

Chaque agent porte ses règles dures, ses refus explicites et son format de réponse. Il délègue au skill compétent la décision qui ne lui appartient pas — c'est la règle d'arbitrage de `docs/agent-kit/skills-map.md` appliquée au niveau du rôle.

**Politique d'exécution** : le kit ne définit aucune permission de shell, d'édition ou de réseau — sauf pour `code-reviewer`, dont l'`access: read-only` **est** le rôle. Copier la livraison dans un projet n'élargit donc aucun droit : la politique (shell, écriture, réseau) se règle chez l'hôte, dans son propre fichier de configuration.

## Les commandes

| Commande | Rôle | Statut |
|---|---|---|
| `/setup [périmètre]` | Prépare le projet à `tdd-pair`, une fois : détecte la commande de test, le dossier des tests, un éventuel runner de features, les couches candidates et l'outil de frontière ; écrit le bloc `## Exécution` de `docs/us/00-index.md` et, seulement si une couche ou un outil est détecté, `docs/architecture/boundaries.md` au statut `candidat`. Chaque valeur cite sa source, le reste est `à fournir` ; rien n'est écrasé, rien n'est lancé, la baseline reste à `tdd-pair` | **Convention du kit** : remplit les gabarits de `scenarios-executables.md` (§3) et `boundaries.md` (§2) sans y ajouter de règle ; la validation des couches appartient au dev ou à l'architecte |
| `/start <idée\|feature\|code\|bug>` | Ouvre un cycle de travail : pose trois questions — situation, résultat visé, matière disponible — choisit l'un des quatre parcours du kit et rend un plan d'une page avec une seule première étape | **Convention du kit** : l'enchaînement des commandes et des portes est celui du flux ci-dessous ; la commande n'ajoute aucune règle métier et ne choisit aucun contenu à la place du PO |
| `/discover <outcome\|récits>` | Mène un cycle de découverte produit et écrit un dossier dans `docs/discovery/` : outcome mesuré, snapshots d'entretiens, arbre d'opportunités, une cible comparée à ses sœurs, trois solutions finalistes, hypothèse la plus risquée et plus petit test avec son seuil en nombre de personnes. Chaque ligne reste à ratifier par le PO | **Sourcé** : `framing-outcomes` (Torres p. 54-71), `conducting-weekly-customer-interviews` (p. 83-109), `mapping-opportunities` (p. 110-137), `prioritizing-opportunities` (p. 138-151), `generating-solutions` (p. 152-163), `testing-assumptions` (p. 164-208) ; la frontière avec la carte d'impact et le test d'acceptation est explicite, la commande n'ajoute aucune règle |
| `/backlog <feature\|spec>` | Transforme une feature, une description ou un fichier de spécification en backlog candidat : capacités, epic-placeholders, US détaillées pour le prochain cycle seulement, écrites dans `docs/us/` avec le bloc `## Exécution` de l'index ; chaque US reste `PAS PRÊTE` tant que le PO ne valide pas | **Sourcé** : epic et ses deux formes (Cohn p. 6, 14, 23-25) ; découpe par opération ou frontière de données (p. 25) ; juste-à-temps et verticalité → `story-slicing` (Patton p. 240, 134-136) ; l'extraction des capacités n'a pas de source du kit |
| `/graph <cap>` | Transforme un cap en graphe d'orchestration à valider : nœuds, portes exécutables, arrêts sur événement, suspensions, bornes de boucle ; le graphe est vérifié par `scripts/graph_check.py` | **Sourcé** : `agent-harness` (Release It! p. 111-118 pour la borne et le disjoncteur, GOOS p. 39-40 pour le critère de fin), `resilience`, `specification-by-example` ; la commande n'ajoute aucune règle |
| `/impact-map <objectif>` | Transforme un objectif ou une liste de fonctionnalités en carte d'impact : mesures, acteurs, impacts aidants et bloquants, livrables en options, budget d'apprentissage, critère d'arrêt | **Sourcé** : Adzic, `docs/agent-kit/impact-mapping/` (p. 16-29, 83-99, 105-107) |
| `/refine-us <US>` | Prépare la porte de readiness : critères d'acceptation, séparation métier/technique, hypothèses, questions, découpe éventuelle, verdict `PRÊTE` / `PAS PRÊTE` | **Sourcé** : INVEST et tests d'acceptation (Cohn) ; gestes de découpe et verticalité → `story-slicing` (Patton) ; validité d'une tranche → GOOS |
| `/survey <périmètre>` | Analyse un code existant et écrit un inventaire dans `docs/architecture/survey.md` : contextes candidats, violations du sens des dépendances, points chauds, qualité d'exécution, trois chantiers | **Sourcé** : `clean-architecture`, `ddd-strategic`, `resilience`, `architecture-practice` — les pages sont dans ces skills, la commande n'ajoute aucune règle |
| `/verify-us <US> <diff>` | Vérifie qu'un diff livré couvre les scénarios de la US : localise la liaison exécutable de chaque scénario (test nommé ou `.feature` + step definition), exécute la suite, lit les assertions de chaque test lié (un test qui n'asserte pas les valeurs du scénario ne prouve rien), rejoue le test sur la base dans un arbre jetable pour vérifier qu'il était rouge, rend une preuve par scénario et un verdict `CONFORME` / `NON CONFORME` / `NON PROUVÉ` ; ne modifie ni la US, ni le code, ni les tests | **Sourcé** : test d'acceptation comme définition de « fini » (`outside-in-tdd`, GOOS p. 39-41), spec exécutable = test (`specification-by-example`, Adzic p. 20-23), automatisation sans changer la spec (p. 136-160), porte exécutable et arrêt sur événement (`agent-harness`) ; la chaîne `US → S → liaison → test`, les deux liaisons, le bloc `## Exécution`, les colonnes `Type`, `Asserte ?` et `Rouge d'abord ?`, le tableau de preuve et les trois verdicts sont des **conventions du kit** |
| `/sync-docs <diff> [revue]` | Relit une passe de code — et, si elle est fournie, la revue qui l'accompagne — et réécrit **uniquement** les docs du projet que le diff invalide — README, guides, ADR, HLD, doc d'API, runbooks, statut d'implémentation des US ; découvre leur emplacement, ne présume aucun gabarit, ne touche pas à la référence du kit si elle est installée | **Sourcé** : design et documentation sont le même travail (SAPI p. 329), vues (p. 332), rationale et ligne de contrôle (p. 346-347), documentation versionnée comme le code (p. 351) ; sens des dépendances → `clean-architecture` ; contextes → `ddd-strategic`. « La US appartient au PO » est une convention du kit, portée par `tdd-pair` |
| `/route <question>` | Aiguille une question vers le bon skill, agent ou commande — lit la table `docs/agent-kit/routing.md` et rend un constat de routage, jamais une décision | **Sourcé** : `docs/agent-kit/routing.md` ; la ligne d'arbitrage vient de la section « Les frontières chaudes » de `docs/agent-kit/skills-map.md`, lue seulement en cas de collision — la commande n'ajoute aucune règle |

Les commandes ne décident rien : elles rendent des hypothèses ou des constats à valider par le PO — un point d'entrée, un dossier de découverte, une carte d'impact, des scénarios candidats, un verdict de readiness, un inventaire de code, un rapport de conformité scénario → liaison exécutable, un journal de mise à jour documentaire, un routage. Une US `PAS PRÊTE` n'entre pas dans `tdd-pair`. C'est pourquoi ce sont des commandes et non des agents : elles préparent la décision sans la porter.

Flux de découverte, en amont de la livraison : `/discover <outcome|récits>` → validation PO de la cible et du test → `/impact-map` si la chaîne objectif → acteurs → impacts → livrables manque → `/backlog`.

Flux complet : `/impact-map` → validation PO → `/backlog` → validation PO → `/refine-us` → validation PO → `tdd-pair` → `design-gate` → `code-reviewer` → `/verify-us` → `/sync-docs` → validation PO.

Ce flux est aussi un **graphe** : les nœuds, les portes et les suspensions sont explicites, et `scripts/graph_check.py` refuse un graphe dont un arrêt serait laissé au jugement du modèle. Le graphe `feature-to-docs` est livré dans `docs/agent-kit/graphs.md`, avec la porte de frontière `design-gate` entre la boucle TDD et la revue, puis la porte de conformité `verify-us` entre la revue et la mise à jour documentaire ; la boucle TDD est un **sous-graphe versionné** (`docs/agent-kit/graphs/tdd-microcycle.graph`), appelé par `uses: tdd-microcycle@1` — une porte et une frontière d'écriture par phase, un seul arrêt, aucun cycle d'appels.

Pour une spécification entière : `/backlog <fichier>` → relecture et validation PO fichier par fichier → `/refine-us` sur les US à compléter → `tdd-pair` → `design-gate` → `code-reviewer` → `/verify-us` → `/sync-docs`.

Pour un code existant dont il faut connaître le coût avant d'y toucher : `/survey <périmètre>` → lecture du survey → `domain-modeler` si une frontière de contexte est en jeu.

Pour un bug, une dette ou un ajustement **sans décision métier nouvelle** : `/start` → `tdd-pair` (entrée B ou D) → `design-gate` → `code-reviewer` → `/sync-docs`. Il n'y a pas de US, donc pas de `/verify-us` : `tdd-pair` écrit la raison de son absence. Une correction qui change une règle, un droit ou un montant n'est plus un bug : elle passe par la US, donc par le PO.

Chaque commande se termine par une section « Prochaine étape » (`/route` exceptée : son rendu est déjà un aiguillage) : la commande ou l'agent à lancer ensuite, et qui valide avant. Un utilisateur n'a pas à connaître la chaîne par cœur.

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
| Impact Mapping | PDF Leanpub du 4 décembre 2014, 140 pages, figures absentes de l'extraction | Page imprimée = page PDF − 7 (p. 1 = PDF 8) |
| Introduction to Software Testing | PDF de 473 pages, EPUB converti par calibre (polices Liberation Serif), sans folio imprimé | Page du PDF ; l'édition reliée compte ~345 pages |
| Escaping the Build Trap | PDF vdoc.pub de 199 pages, première édition O'Reilly (nov. 2018), artefacts OCR sur les pages décoratives | Page imprimée = page PDF − 17 (p. 1 = PDF 18) |
| Specification by Example | PDF de 295 pages, édition Manning 2011, texte extractible | Page imprimée = page PDF − 23 (p. 1 = PDF 24) ; romain = PDF + 1 |

**Avertissement de copyright** : ce kit ne contient **aucun texte intégral de livre**. Les citations sont courtes, attribuées et paginées, dans un but de documentation interne. Ne pas y ajouter de PDF, d'EPUB ou de `.mobi` sous droits : les sources restent hors du dépôt.

**Fidélité** : quand un passage est absent, tronqué ou illisible dans la source, la documentation l'écrit (`[texte illisible]`, « contenu manquant »). Aucun trou n'est comblé par déduction. Quand Beck ou Evans se contredit ou laisse une question ouverte, c'est conservé comme tel.

## Dépôts de sources explorés

Les fichiers de référence sont téléchargés depuis des dépôts GitHub publics et stockés dans `_refs/`, **ignoré par `.gitignore`** : ils ne sont ni commités, ni redistribués, ni joints à une release. Les liens ci-dessous documentent une provenance, pas une recommandation — aucun de ces dépôts n'a de licence, et leurs contenus sont des livres commerciaux déposés sans autorisation. Ils peuvent disparaître à tout moment ; c'est pourquoi la valeur du kit est dans `docs/agent-kit/`, jamais dans `_refs/`.

| Dépôt | Nature | Ce qui en vient | Verdict |
|---|---|---|---|
| [ivanarandac/Books](https://github.com/ivanarandac/Books) | 78 PDF, 758 Mo, un seul commit (2018), sans licence | **9 des 14 sources**, dont 7 fidèles à la pagination citée | retenu |
| [zhyhy/Awesome-CS-Books-Warehouse](https://github.com/zhyhy/Awesome-CS-Books-Warehouse) | 156 ebooks en Git LFS, 2,56 Go | IDDD (657 p., la source exacte du doc), *Refactoring* 2ᵉ éd., *DDIA*, *GoF* | retenu |
| [gmoral/Books](https://github.com/gmoral/Books) | 31 fichiers (22 PDF, 9 EPUB), 340 Mo, sans licence | **Cohn (291 p.) et *SAPI* 4ᵉ éd. (460 p.)** — paginations identiques aux docs | retenu |
| [sdcuike/Clean-Code-Collection-Books](https://github.com/sdcuike/Clean-Code-Collection-Books) | 36 ebooks, 269 Mo, sans licence | Feathers, *Working Effectively with Legacy Code* (458 p., texte) et *Designing Software Architectures* (Cervantes & Kazman), la source d'ADD | retenu |
| [sugarac/JS-Books](https://github.com/sugarac/JS-Books) | 40 ebooks, 233 Mo, sans licence | le même Feathers, texte identique, fichier plus lourd (6,9 Mo contre 3,3) | doublon |
| [Jessinra/READING-general-programming-books](https://github.com/Jessinra/READING-general-programming-books) | 63 ebooks, 436 Mo, sans licence | le même Feathers en EPUB, plus *Implementation Patterns* (Beck) et *Re-Engineering Legacy Software* | doublon |
| [GunterMueller](https://github.com/GunterMueller?tab=repositories) | 671 dépôts, 55,9 Go — archive de rétro-informatique (Oberon, Prolog, compilateurs de Wirth) | rien : ses 7 collections de livres sont des forks d'`ivanarandac` | écarté |
| [wx-chevalier/Awesome-Books-Notes](https://github.com/wx-chevalier/Awesome-Books-Notes) | 101 notes en chinois, aucun fichier | rien : catalogue bibliographique, sans fichiers | écarté |

**Quatre sources ne viennent pas de ces dépôts.** *Continuous Discovery Habits* vient de `MadebyNight/continuous-discovery-habits-zh-cn`, une traduction chinoise non officielle qui conserve les marqueurs de page de l'édition PDF ; *Jobs to be Done* vient d'un PDF récupéré sur `pdfcoffee.com`, sans dépôt ; *The Scrum Guide* vient du PDF officiel publié par les auteurs en novembre 2020 sous licence CC BY-SA 4.0 ; *Impact Mapping* est la version Leanpub du 4 décembre 2014, fournie hors dépôt. Les quatre restent hors du dépôt git, comme les autres, et leur régime de preuve est déclaré dans le `00-index.md` correspondant.

**Trois constats de la recherche de sources.**

1. **Un dépôt de livres n'est pas une source.** Quinze fichiers sur dix-huit correspondent exactement au nombre de pages cité par le doc ; trois en diffèrent (l'édition publiée d'Evans au lieu du manuscrit de 2003, une pagination décalée pour *Clean Architecture*, et une traduction chinoise pour *Continuous Discovery Habits*). Sans vérifier ce nombre, une citation peut sembler juste et renvoyer au mauvais passage — et un fichier peut n'être qu'un extrait : un `Building Microservices.pdf` de 102 pages pour un livre qui en compte 473 n'est pas une source.
2. **Les collections de livres sont un petit monde.** Les sept « collections » de GunterMueller ont toutes `ivanarandac` pour parent. Et *Working Effectively with Legacy Code* apparaît dans trois dépôts indépendants (sugarac, sdcuike, Jessinra) : même texte, octets différents, 6,9 Mo contre 3,3 Mo pour le même contenu. Changer de profil ne change pas les livres, et dédoublonner demande de comparer le texte extrait — pas la taille du fichier.
3. **Les notes ne remplacent pas les livres.** Le dépôt de wx-chevalier est utile comme bibliographie (convention `{année}~{auteur}~《titre》`), pas comme source : pas de pagination, pas d'édition, et des notes d'inégale qualité (72 caractères pour SRE, 193 000 pour DDIA).

**Chaque livre du périmètre a son fichier source.** Trois candidats restent hors kit, faute d'exemplaire :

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
| 1 | *Inspired* | Marty Cagan, 2ᵉ éd., Wiley, 2017 | Définition du rôle PM, discovery contre delivery |
| 2 | *The Mom Test* | Rob Fitzpatrick, 2013 | Technique d'entretien ; complète Torres sans la doubler |
| 3 | *Lean Analytics* **ou** *Good Strategy Bad Strategy* | Croll & Yoskovitz 2013 / Rumelt 2011 | Une seule des deux, selon le trou : mesurer une métrique, ou écrire une stratégie |
| 4 | *A Philosophy of Software Design* | Ousterhout, 2ᵉ éd. 2021 | Complexité accidentelle ; absent de tous les dépôts explorés |
| 5 | *Team Topologies* | Skelton & Pais, 2019 | Frontières d'équipes — organisation, pas décision de code |
| 6 | *Code Complete* | McConnell, 2ᵉ éd. 2004 | ~960 pages, à digérer par tranches |

**Déjà sur l'étagère, ne pas retélécharger** : *Site Reliability Engineering*, *Enterprise Integration Patterns*, *Continuous Delivery*, *UML Distilled*, *DDIA*, *Refactoring* 2ᵉ éd., *GoF*, *Designing Software Architectures*, *Working Effectively with Legacy Code*. Ils attendent un digest, pas un téléchargement.

**À ne pas prendre** : SAFe, PMBOK et PRINCE2 (cadres organisationnels, pas des décisions) ; les résumés de livres (pas de pagination, donc aucune citation possible) ; les recueils de templates PO (ils périssent avec l'outil) ; les trois Cagan (*Inspired* suffit pour le rôle).

**Contraintes d'acquisition**, les mêmes pour chaque livre : PDF avec **couche texte** (pas un scan), **nombre de pages connu**, **édition identique** à celle qu'on citera. Un fichier de ~100 Ko pour 300 pages est un leurre — c'est le test qui a révélé le faux PDF de 3 pages documenté dans `_refs/README.md`.

## Ce que le kit n'est pas

- **Pas un substitut aux livres.** Les digests servent à retrouver une règle, un pattern, une citation ; ils ne remplacent pas la lecture.
- **Pas un ensemble de recettes.** Les skills donnent des critères de décision et des signaux de revue, pas des procédures à dérouler.
- **Pas une garantie de qualité.** Un skill appliqué sans jugement produit du code conforme au texte et mauvais pour le problème.
- **Pas un runtime.** Le kit fournit un format de graphe et un vérificateur de forme (`scripts/graph_check.py`) ; il n'exécute aucun nœud, n'appelle aucun modèle et ne stocke aucun état. L'exécuteur, s'il en faut un, vit dans le projet de l'utilisateur.

## Ajouter un livre

1. **Extraire** le texte (PDF → texte, pages balisées). Conserver la source hors du dépôt.
2. **Découper** en parties de 30 à 40 pages.
3. **Digérer** chaque partie : structure par chapitre, citations décisives, exemples pas à pas, erreurs et impasses assumées, vocabulaire anglais conservé.
4. **Écrire** `docs/agent-kit/<livre>/00-index.md` (carte, pagination, ce que le livre ne donne pas) puis les fichiers thématiques.
5. **Écrire** un ou plusieurs skills : règles dures, arbre de décision, signaux d'alerte, checklist de revue, format de réponse. Un skill = une question : si le livre en couvre plusieurs, en écrire plusieurs.
6. **Vérifier** la traçabilité de chaque affirmation du skill : `python3 scripts/verify-kit.py` contrôle la mécanique (chemins, index, bornes de pagination, frontmatter), pas le fait que la page citée soutient bien la règle.
7. **Mettre à jour** ce README et le tableau d'état, ajouter une ligne à `docs/agent-kit/routing.md` pour chaque skill créé, puis relancer `verify-kit.py` (qui refuse un livre non déclaré, une description trop longue ou un skill absent du routage) et `build.py --check` après un build.

Un livre = un incrément. Ne pas ouvrir deux livres en parallèle.

## Convention de rédaction

- **Documentation et textes utilisateur en français.**
- **Noms de fichiers, dossiers, identifiants, code et commits en anglais.**
- **Noms de patterns en MAJUSCULES** (AGGREGATE, VALUE OBJECT, BOUNDED CONTEXT) dans les skills et les docs.
- **Pagination toujours référencée** au fichier source utilisé.
- **Aucune invention** : une règle non présente dans le livre est signalée comme une interprétation.

## Licence

Trois régimes, parce qu'ils ne protègent pas la même chose :

| Contenu | Licence |
|---|---|
| `scripts/`, `targets/`, `evals/*.py` | [MIT](LICENSE) |
| skills, agents, commandes, README, carte des skills, exemples | [CC BY-SA 4.0](LICENSE-docs) |
| les 21 digests et leurs citations | **hors licence du kit** — droits conservés par leurs auteurs et éditeurs |

La licence du kit ne couvre pas les digests : ils résument et citent des livres protégés. Un texte adapté se repartage sous CC BY-SA 4.0 ; un digest entier ne se rediffuse pas sans vérifier les droits auprès de l'éditeur.

Le kit est fourni sans garantie, y compris celle qu'un skill appliqué produise un bon résultat.
