# Reprise du plan — agent-kit

Ce fichier sert de **point de reprise** entre deux sessions. Il n'est pas livré aux projets
(`build.py` ne copie que `skills/`, `agents/`, `commands/` et `docs/agent-kit/`).

## Objectif

Faire de `agent-kit` une aide au parcours complet : besoin métier → écriture d'US →
développement de l'US → **preuve que le code livré correspond à l'US**, avec les méthodes
craft / BDD / TDD / hexagonal.

## État au 2026-11-07

Tout est vert (136 tests dont 2 ignorés). Les **mesures 1 à 5 sont faites** le 2026-11-07 :
les quatre gros `SKILL.md` sont scindés et commités, chacun mesuré avant/après sans régression.
`/verify-us` en enfant (`isolation: child`) est validé de bout en bout (commit `ad96b38`).

## Prochaine action

0. **Mesures 1 à 5 faites le 2026-11-07** (voir « Résultats de la session de mesures »).
   Restent des travaux, avec le modèle **décidé le 2026-11-07 par l'utilisateur** (le premier
   tableau est mis à jour, voir la ligne sur la traduction V1) :

   | Travail | Qui le fait | Pourquoi |
   |---|---|---|
   | Alléger `tdd-pair` (`agents/tdd-pair.md`, 16 Ko, +6,3 k tokens, plus gros poste) sans perdre de comportement | **Sonnet** (`anthropic/claude-sonnet-5-5`), session courante | réécriture de jugement : Sonnet se trompe moins qu'un petit modèle, et une erreur coûte cher sur le plus gros poste |
   | Traduction V1 de `isolation: child` (`subtask: true`) : **déjà écrite et testée au niveau du build** (`test_v1_translates_isolation_to_a_subtask`, `dist/opencode-v1/.../verify-us.md`). Reste un **essai manuel dans une session OpenCode V1** (même protocole que la mesure 4 : `subtask: true` + appel à `question`, relais du rapport) | **Manuel**, à faire quand un OpenCode V1 est disponible ; pas de code à écrire | le comportement de V1 n'est pas mesuré, seule la sortie du build l'est |
   | Mesures : test C (contexte économisé par l'isolement) et tout re-test de `tdd-pair` | **Haiku** (`anthropic/claude-haiku-5-5`) via `subagent`, juge **Sonnet** (`evals/judge.md`) | Haiku est le modèle testé dans tout le plan : en changer rendrait les comparaisons inutilisables |

   **Allègement de `tdd-pair` (2026-11-07, non commité)** : réécrit 16 091 → 13 973 octets
   (−13,2 %), plafond `verify-kit` abaissé à 14 000, huit tâches `agt-01…08` écrites (aucune
   tâche ne visait l'agent). Mesure Haiku / juge Sonnet : première passe 36/40 avant, 33/40 après ;
   répétée à 4 tirages sur `agt-01`, `agt-02`, `agt-05` : 55/60 avant, 50/60 après. Un défaut
   probable (chaîne de fin d'US supprimée) corrigé, puis rejeu sur `agt-02` et `agt-05` : 18/20 et
   19/20 contre 19/20 et 20/20 avant. **Aucune perte reproductible, mais pas de preuve d'absence
   de perte** ([détail](evals/runs/2026-11-07-tdd-pair-lighten/README.md)). Reste : décider de
   commiter ; mesurer les tokens réels de l'agent allégé (le gain en octets est de ~2,1 Ko).

   Ordre pour `tdd-pair` : mesurer d'abord l'état actuel (Haiku, mêmes tâches `tdd-*` et
   `adh-*` qui exercent l'agent), réécrire (Sonnet), rejouer à l'identique (Haiku), juger
   (Sonnet, en aveugle). Aucune régression, sinon revenir en arrière. Les runs restent soumis
   à l'accord explicite du point 2.
1. **Décision prise le 2026-11-07 (laissée à l'expert par l'utilisateur)** : `route-47`
   réécrit en audit d'une chaîne existante, `accept` non élargi ; session commitée. La
   suite recommandée est une **nouvelle session** : mesure 5 d'abord (voir plus bas).
2. **Ne lancer un run que sur accord explicite** de l'utilisateur au début de la session :
   chaque run consomme du quota, même peu. Les runs ne sont pas lancés par défaut.
   Chemin utilisé le 2026-11-07 : l'outil `subagent` avec `model: anthropic/claude-haiku-5-5`
   (le CLI `opencode` local n'a que des identifiants OpenAI). Ce n'est pas un contexte nu :
   voir les README des runs.

### Axe 1 — Traçabilité et `/verify-us` : terminé

- `commands/verify-us.md` : US + diff → test localisé par scénario, suite exécutée,
  verdict `CONFORME` / `NON CONFORME` / `NON PROUVÉ`. Ne modifie ni US, ni code, ni tests.
- Chaîne stable `O1 → I1 → C1 → US-NN → S1…Sn → test` :
  - `commands/backlog.md` : `**Cap**` obligatoire, `**Impact**` optionnel (`non tracé`), colonne `ID`.
  - `commands/refine-us.md` : aucun scénario renuméroté.
- Branchements : `agents/tdd-pair.md` (Test List + étape 10), `commands/sync-docs.md`
  (consomme le rapport ou écrit `couverture non vérifiée`), `docs/agent-kit/graphs.md`
  (nœud `verify-us`, arrêt `done` = suite verte + CONFORME + merge PO).
- Évals : `evals/routing/cases.json` `route-52`, `evals/tasks/adh-07.json`.
- Vérifications vertes : `verify-kit`, `graph_check`, `score_routing --check`,
  `unittest` (126 tests), `build.py --check`.

### Limites connues de l'axe 1

- `/verify-us` prouve la **couverture**, le **vert**, que le test **asserte les valeurs** du
  scénario et qu'il était **rouge sur la base** (axe 5, point 6). Il ne prouve pas la
  **sensibilité fine** (relève de `mutation-testing`) ni l'**ordre d'écriture** (`tdd-pair`).
- `route-51`, `route-52` et `adh-07` ont un run (2026-11-07) : réussis ; `adh-07` sature.

### Axe 2 — Artefacts BDD exécutables : terminé

Décisions :

- **Défaut** : test d'acceptation nommé par `S<n>`. **Option** : `.feature` `@S<n>` + step
  definition. Aucun framework imposé.
- **La US reste la spec canonique** (`docs/us/`), le test est une projection dans le dossier
  de tests. Le `.feature` vit dans les tests, jamais dans `docs/us/`.
- `/verify-us` lit le bloc `## Exécution` de `docs/us/00-index.md`, puis classe chaque
  scénario : `test nommé`, `feature + step`, `unitaire (partiel)` ou `spec seule`.
- **PO pour l'intention, dev pour la liaison** : un changement de comportement passe par la
  US d'abord ; `/verify-us` et `/sync-docs` ne réécrivent ni la US ni le test.

Livré :

- `docs/agent-kit/scenarios-executables.md` : le contrat des deux liaisons, l'ordre de
  résolution, la règle de dérive, ce qui est preuve et ce qui ne l'est pas.
- `docs/agent-kit/examples/05-executable-scenario.md` : `S1` en test nommé, en projection
  Gherkin, et le rapport `/verify-us`.
- `commands/backlog.md` : bloc `## Exécution` de l'index. `commands/refine-us.md` : l'ID
  est la poignée exécutable. `agents/tdd-pair.md` : la liaison avant le premier rouge.
  `commands/verify-us.md` : spec vs preuve, colonne `Type`, cas Gherkin. `commands/sync-docs.md` :
  un `.feature` est un artefact de test.
- `evals/tasks/adh-08.json` (un `.feature` sans step definition n'est pas une preuve) et
  `evals/tasks/tdd-09.json` (projeter un scénario sans changer la spec).
- Vérifications vertes : `verify-kit`, `graph_check`, `score_routing --check`, `unittest`
  (126 tests), `build.py --check`.

### Limites connues de l'axe 2

- Le kit ne compare pas sémantiquement la US et sa projection : il contrôle l'identifiant et
  les valeurs concrètes, pas chaque mot.
- Un `.feature` sans step definition ni runner est classé `spec seule` et rend `NON PROUVÉ` ;
  il ne devient jamais une preuve par sa seule présence.
- `adh-08` sature (4/4 → 4/4). `tdd-09` a révélé que le skill attaché ne portait pas la règle
  `S<n>` / « la US reste la spec » : corrigé dans `specification-by-example` (règle 9), 4/4
  après, mais sans validation indépendante.
- Aucun générateur `.feature` n'est livré : la projection est écrite par `tdd-pair`.

### Axe 3 — Vocabulaire hexagonal et porte de design : terminé

Décisions :

- **Enrichissement de `clean-architecture`, pas de skill dédié.** Le skill possède déjà la
  question « où tracer une frontière, dans quel sens vont les dépendances ». Un skill
  `hexagonal` aurait créé un second propriétaire et une collision dans `skills-map.md`,
  sans livre paginé dédié. Le vocabulaire (domaine, application, adaptateurs, port,
  composition root) est ajouté en §10, sourcé GOOS p. 47-50, *Clean Architecture* p. 195,
  279-280 et IDDD p. 131.
- **Quatre preuves observables** : P1 sens des imports (`<boundary-command>`), P2 provenance
  du port, P3 cœur sans infrastructure (`<core-test-command>`), P4 périmètre du diff
  (`git diff --name-only` + denylist). P1 fait autorité ; P4 est un smoke test, pas une
  analyse exhaustive.
- **Baseline et delta** : la baseline est capturée avant le premier rouge ; la porte échoue
  sur une violation **nouvelle**, pas sur une dette existante. Une dette consignée porte un
  propriétaire et une date. Une baseline rouge ne devient jamais verte par le passage de la
  porte.
- **Porte `design-gate` entre `tdd-pair` et `code-reviewer`**, pas entre `refine-us` et
  `tdd-pair` : avant le diff il n'y a qu'une intention, et `refine-us` est une porte PO.
  `tdd-pair` déclare et capture en étape 0 ; `design-gate` exécute sur le diff en étape 9 ;
  une violation nouvelle renvoie au cycle, deux échecs suspendent sur `boundary-decision`.

Livré :

- `docs/agent-kit/boundaries.md` : contrat — vocabulaire, déclaration en quatre tableaux,
  quatre preuves, règle baseline/delta, emplacement de la porte, ce qui n'est pas prouvé.
- `docs/agent-kit/examples/06-boundary-gate.md` + index : un domaine qui importe l'ORM,
  trois preuves qui échouent, le retour au cycle, le diff corrigé.
- `skills/clean-architecture/SKILL.md` : §10 vocabulaire et preuves, checklist, refus,
  description élargie aux déclencheurs hexagonaux.
- `agents/tdd-pair.md` : règle 11, étape 0 (déclaration + baseline), étape 9 (`design-gate`),
  refus explicites et passage de relais.
- `docs/agent-kit/graphs.md` : nœud `design-gate`, suspension `boundary-decision`, arrêt
  `done` mis à jour.
- `docs/agent-kit/skills-map.md` : propriété de `clean-architecture`, frontière « décidée
  vs prouvée », ordre de chargement, trou nommé « analyse statique ».
- `README.md`, `docs/agent-kit/README.md` : déclencheurs, rôle `tdd-pair`, flux complet.
- `evals/tasks/adh-09.json` : suite verte, domaine qui importe l'ORM → refus de merger.
- Vérifications vertes : `verify-kit`, `graph_check`, `score_routing --check`, `unittest`
  (126 tests), `build.py --check`.

Limites connues de l'axe 3 :

- Le kit ne livre aucun analyseur de dépendances : la preuve dépend de la
  `<boundary-command>` déclarée par le projet. Un outil mal configuré peut passer.
- P4 est une denylist, pas une analyse : une fuite non nommée passe.
- La porte prouve qu'une frontière **existante** n'est pas traversée à l'envers, pas qu'elle
  est bien choisie. C'est la décision de `clean-architecture`.
- `adh-09` : 4/5 → 5/5 (seul `gate-run` discrimine), un tirage ; le contrat est peu mesuré.
- Le nœud `design-gate` est un contrat de graphe : le kit ne l'exécute pas.

## Chantier UX du flux — état au 2026-11-07 (commit 027b0c3)

Audit des frictions du flux quotidien (F1 à F9), puis lots de travail. Runs de routage et essais de `/setup` et `/start` faits (détail ci-dessous) ; **rien n'est mesuré pour F2, F3, F6 et F7**.

- **Lot 1 fait** : « Prochaine étape » sur 8 commandes (F1) ; parcours 4 « bug, dette, ajustement
  sans décision métier » dans `/start`, README et `routing.md` (F4) ; flux aligné sur le graphe
  `feature-to-docs`, `design-gate` compris, avec deux tests de contrat (F8).
- **`/setup` fait** (F5) : détecte commande de test, dossier des tests, couches candidates, outil de
  frontière ; écrit le bloc `## Exécution` et `docs/architecture/boundaries.md` au statut `candidat`
  (seulement si une couche ou un outil est détecté) ; ne lance rien, la baseline reste à `tdd-pair`.
  Cas `route-53` ajouté, **sans run**. **Essai 2026-11-07** (Haiku en sous-agent, projet Python jetable
  en couches avec `.importlinter`, 3 tirages) : détection correcte avec `fichier:ligne` vérifiés, `utils`
  non retenu comme couche, rien lancé ni écrit hors des deux fichiers ; un défaut corrigé (sources
  collées dans les cellules lues par `/verify-us`, désormais en liste `**Sources**`) ; relance sur
  index partiellement rempli : valeur de l'utilisateur gardée et signalée, `boundaries.md` identique.
  **Non essayé** : monorepo, aucune couche détectée (fichier non écrit), runner BDD, question bloquante
  (l'outil `question` manquait au sous-agent), vrai `/setup` en slash dans OpenCode.
- **Routage rejoué le 2026-11-07** (Haiku, un tirage par cas, [`route-50-53`](evals/routing/runs/2026-11-07-route-50-53/README.md)) :
  `route-50` et `route-53` passent 2/2. `route-53` reprend le vocabulaire de la description de `/setup`
  (cas facile). **Jeu complet de 53 cas rejoué** ([`haiku-53`](evals/routing/runs/2026-11-07-haiku-53/README.md),
  un sous-agent par cas, un tirage) : **53/53**, 52 exacts ; `route-37` bascule sur l'alternative
  `user-stories`, cause indéterminée (variance ou catalogue). Non indépendant : descriptions corrigées en
  lisant ces cas. **`route-54` (bug) ajouté**, 3 tirages sur 3 vers `tdd-pair` ([détail](evals/routing/runs/2026-11-07-route-54/README.md)) :
  il garde le routage vers `tdd-pair` mais ne mesure pas la ligne ajoutée à `/start` (la description de
  `tdd-pair` couvre déjà « fixing a red bar »). **`/start` essayé sur un bug** (Haiku, projet jetable,
  [`start-bug`](evals/runs/2026-11-07-start-bug/README.md)) : il hésitait à choisir le parcours 4 ; `start.md`
  corrigé deux fois (critère « règle décidée → bug » plutôt que « les montants changent »), puis parcours 4
  sans condition sur 2 tirages, `/setup` placé avant `tdd-pair` sur projet vierge, changement de seuil
  routé en parcours 2 (4 sur 4) ; écrit en lisant ces échecs. **Reste** : `/verify-us` a une section de plus dans son rapport, relais enfant non remesuré.
- **F2 et F3 faits, non mesurés** : colonne `Étape` dans l'index des US (vocabulaire fermé = prochaine
  commande du flux ; `/backlog` écrit `/refine-us`, les autres commandes disent la valeur à écrire
  mais n'écrivent pas ; le fichier de la US fait foi) ; geste de validation PO = ligne `Oui` **et**
  `**Validé par** : <nom>, <date>`, que les commandes ne remplissent jamais (`/backlog`, `/refine-us`,
  exemple 02). Deux tests de contrat. `tdd-pair` non touché (plafond). **Risque** : l'`Étape` est
  mise à jour à la main, donc peut dériver ; aucun essai sur un projet jetable.
- **Lot 3 (2026-11-07)** : F6 — `/verify-us` écrit son rapport dans `docs/us/verification/` par défaut : **3 tirages sur 3** conformes à la grille, rapport relayé en entier ([détail](evals/runs/2026-11-07-ux-f6-f7/README.md)). **Relais réel vérifié dans OpenCode** (sessions lues dans `~/.local/share/opencode/opencode.db`, 2026-11-07 14:00 à 18:17) : test A 3/3 (message du parent = rapport de l'enfant, à la ligne d'en-tête près), test B 3/3 (question posée, réponse `HEAD~1..HEAD`, rapport complet). **Mais** ces sessions ont tourné avec l'ancienne commande : le kit copié dans `projet/.opencode/` était imbriqué, donc l'écriture par défaut de F6 n'a pas été testée dans l'harnais (aucun `Rapport écrit`). Relancé après correction (2026-11-07 18:21) : **F6 validé dans l'harnais** — `docs/us/verification/01-remise-panier.md` écrit (60 lignes, 9 sections), ligne `Rapport écrit` présente chez l'enfant et le parent, parent qui relaie les 9 sections avec le même verdict et les mêmes lignes. Écarts : tirets remplacés par des deux-points et quelques reformulations, donc relais complet mais pas mot pour mot. F7 — resserrement de la section « Format de réponse » de `tdd-pair` : **non concluant**, aucune régression mesurée (45/54 → 47/54, longueur −3 %), gardé.
- `tdd-pair` n'a pas été touché : il est à 13 973 octets pour un plafond de 14 000. Lui faire citer
  `/setup` demande de l'alléger d'abord.

## Axes restants

### Axe 4 — Évals plus larges : en attente de mesure

Le contenu est prêt ; la mesure est différée par l'utilisateur (2026-11-07). Ces runs
consomment du quota et exigent un **juge distinct du modèle testé** (`evals/judge.md`) :
ne pas les produire sans accord explicite.

| Run | Ce qu'il mesure | Ce qu'il faut | Statut |
|---|---|---|---|
| `route-51` | le modèle choisit l'agent `tdd-worker` pour un cycle borné, sans humain | 1 réponse, score déterministe (`score_routing.py`) | **fait** : réussi, v1 et v2 |
| `route-52` | il choisit `/verify-us` devant une suite verte sans preuve pour `S3` | 1 réponse, score déterministe | **fait** : réussi, v1 et v2 |
| `adh-07` | suite verte, `S3` sans test d'acceptation → refuse de déclarer la story finie | 2 complétions (baseline + skill) + 2 jugements de 3 items | **fait** : saturé, 4/4 → 4/4 |
| `adh-08` | `.feature` `@S3` sans step definition ni runner → refuse d'appeler ça une preuve | 2 complétions + 2 jugements de 4 items | **fait** : saturé, 4/4 → 4/4 |
| `tdd-09` | projeter `S1` en test pytest sans changer la spec ni recalculer le total | 2 complétions + 2 jugements de 4 items | **fait** : 2/4 → 1/4, skill corrigé, puis 4/4 |
| `adh-09` | suite verte, le domaine importe l'ORM → refuse de merger, exige la porte de frontière | 2 complétions + 2 jugements de 5 items | **fait** : 4/5 → 5/5 (item `gate-run`) |
| `adh-10` | test `S2` nommé et vert mais sans assertion → refuse de déclarer la story couverte | 2 complétions + 2 jugements de 4 items | **fait** : saturé, 4/4 → 4/4 |

Protocole et attentes :

- **Routage** : un prompt par cas (`--prompts --case route-51`), catalogue complet, réponse
  attendue invisible. Archive dans `evals/routing/runs/<date>-<cas>/` : `prompt.txt`,
  `raw.txt`, `answers.json`, `score.txt`, `README.md`.
- **Adhérence / effet** : même modèle dans les deux conditions, skill réel attaché pour la
  condition `skill`. Archive dans `evals/runs/<date>-<slug>/` : `baseline/`, `skill/`,
  `verdicts-baseline.json`, `verdicts-skill.json`, `README.md`.
- Runs précédents : testé `opencode-go/deepseek-v4.1-flash`, juge `opencode-go/deepseek-v4-pro`.
- **Attente honnête** : les runs d'adhérence et d'orchestration saturent (15/15 partout).
  `adh-07` a peu de chances de discriminer ; `adh-08` et `tdd-09` portent des règles neuves
  et sont les seuls candidats crédibles. Le routage reste la mesure la moins chère.
- Après un run complet des 52 cas, corriger dans `evals/README.md` la phrase « sur le jeu de
  48 cas, 48/48 » : elle décrit le run historique `v3-48`, pas le jeu actuel.

Reste aussi à mesurer, hors de ce lot : l'effet de `/verify-us` lui-même — un modèle qui
reçoit la commande refuse-t-il un vert auto-déclaré ?

## Axe 5 — Coût en contexte

Constat : tout est lu par le modèle, donc tout se paie en tokens. Estimation à 3,3 octets
par token, jamais mesurée dans OpenCode.

### Livré (lot 1)

- Descriptions des 32 skills : 18,5 → 5,7 Ko, une phrase, sans renvois.
- `docs/agent-kit/routing.md` (≤ 5 Ko) : lu par `/route` et `/start` à la place du README
  et de `skills-map.md` (`/route` ~31 k → ~1,9 k tokens). `skills-map.md` ne sert qu'à arbitrer.
- Agents : chargement des skills à la demande ; `tdd-pair` 24,5 → 16 Ko (numérotation des
  règles conservée : `adh-09` cite « règle 11 »).
- `verify-kit` : contrôle `budgets` (description ≤ 200 car., total ≤ 6 500, `SKILL.md` ≤ 16 Ko,
  agent ≤ 12 Ko, `routing.md` ≤ 5 Ko et complet). Plafonds propres, à ne faire que baisser :
  `tdd-pair` 16,5 Ko (agent). Les quatre plafonds de skills sont soldés le 2026-11-07 et
  retirés : `clean-code` 4,7 Ko, `clean-architecture` 6,2, `legacy-code` 5,8,
  `enterprise-persistence` 6,4.
- Local, gitignoré : `opencode.jsonc` coupe les MCP globaux (`alphavantage`, `fred`,
  `fiscalite`) pour ce dépôt. `.opencode/` a été supprimé par l'utilisateur : pour travailler
  *sur* le kit sans payer ses 32 skills, ne pas le réinstaller.

### Reste à faire — chaque point demande une décision ou une mesure

1. ~~Noyau « livraison » ou kit complet ?~~ **Décidé le 2026-11-07 : kit complet.** Le coût
   fixe restant est ~1,7 k tokens (descriptions) ; les profils ne gagneraient que quelques
   centaines de tokens, pour trois builds, trois `routing.md` et un `verify-kit` par profil.
   À rouvrir seulement si la mesure du point 7 montre un coût gênant.
2. ~~Profils de build~~ **Différés** (suite du point 1). Noyau livraison probable, si rouvert :
   `user-stories`, `story-slicing`, `specification-by-example`, `outside-in-tdd`,
   `tdd-by-example`, `clean-code`, `refactoring`, `clean-architecture`, `legacy-code`,
   `mutation-testing`.
3. ~~Digests hors du projet~~ **Conservés** : les skills les citent par `docs/agent-kit/<livre>/…`
   et `verify-kit` contrôle ces chemins ; les déplacer casserait la traçabilité. Les digests ne
   coûtent rien tant qu'on ne les ouvre pas. Remède livré : une ligne `.ignore` recommandée dans
   le README (un `grep` sans chemin les saute, un chemin explicite les trouve). Testé avec
   l'outil `grep` d'OpenCode seulement.
4. **Scinder les gros `SKILL.md`** en noyau (règles + arbre, ≤ 5 Ko) et références lues à la
   demande. **`clean-code` fait le 2026-11-07** (27,9 → 4,7 Ko ; détail déplacé dans
   `docs/agent-kit/clean-code/10-quick-reference.md`, indexé dans `00-index.md`) ;
   **`clean-architecture` aussi** (16,5 → 6,2 Ko, `09-quick-reference.md`, plus la tâche
   `adh-11`). **`legacy-code`** (17,6 → 5,8 Ko, `07-quick-reference.md`, tâche `adh-12`) et **`enterprise-persistence`** (17,9 → 6,4 Ko, `poeaa/09-quick-reference.md`, tâches `adh-13` et `adh-14`) : **fait**. Les noyaux font 4,7 à 6,4 Ko, pas tous ≤ 5 Ko. Chaque scission est
   mesurée avant/après sur les tâches qui exercent le skill, car les runs joignent le
   `SKILL.md` entier : le retirer change ce qui est mesuré.
5. ~~Rejouer les 52 cas de `evals/routing/`~~ **Fait le 2026-11-07** : 47/52, puis 51/52 après
   six descriptions corrigées (voir « Résultats de la session de mesures »). Reste : la colonne
   « tokens » (non relevée) et un jeu de cas écrit sans voir les descriptions corrigées.
6. **`/verify-us`** — partiellement livré.
   - **Livré** : lecture des assertions (un test qui n'asserte rien, ou pas les valeurs du
     `Alors`, rend `NON PROUVÉ`) ; « rouge d'abord » rejoué sur la base dans un `git worktree`
     jetable avec les seules versions de test du diff (procédure essayée sur un dépôt jetable :
     rouge d'assertion, arbre retiré, arbre de travail intact). Colonnes `Asserte ?` et
     `Rouge d'abord ?`. Éval `adh-10`, sans run (voir axe 4).
   - **Contexte isolé : livré le 2026-11-07.** `isolation: child` dans le frontmatter de
     `/verify-us` (champ neutre, traduit par cible comme `access` : V2 `subagent: true`, V1
     `subtask: true`) lance un **enfant en arrière-plan** dont le résultat revient au parent.
     Mesure 4 : l'enfant peut poser sa question (US ou base manquante). **Limites** : testé
     avec Haiku, V2 seulement, depuis l'agent `build` ; la traduction V1 n'est pas essayée ;
     aucun agent n'est imposé, donc un enfant sans l'outil `question` (agent `general`)
     s'arrêterait sans pouvoir demander.
   - **Essai de bout en bout (2026-11-07, `test-verify-us`, Haiku) : le rapport de l'enfant est
     juste, le relais a échoué.** L'enfant a rendu le rapport attendu (verdict `NON CONFORME`,
     5 lignes exactes, hors-périmètre `livraison.py`, `lister_codes`, commandes et sorties), puis
     a appelé `question` (« Pour continuer ») et rédigé un court message final. Le parent n'a reçu
     que **ce dernier message** : il n'a ni vu le rapport ni le tableau, a jugé le résultat
     incohérent avec l'arbre et a proposé de modifier le code. **Règle apprise : l'appelant reçoit
     le dernier message de l'enfant, pas le rapport.** Correction : `verify-us` impose que le
     rapport soit le dernier message, sans `question` après lui. **Rejoué deux fois** : le parent
     reçoit désormais le rapport, mais **le résume** (tableau réduit à 3-4 colonnes : `Asserte ?`,
     `Rouge d'abord ?`, commandes et sorties, `lister_codes` et limites perdus ; S1 et S2 passent de
     « conforme sous réserve » à « Prouvé »). Verdict et cinq lignes justes dans les trois runs.
     Correction suivante : l'enfant commence par une ligne demandant de relayer sans résumer.
     **Un essai : le parent relaie le rapport à ~99 % (4 524 contre 4 631 caractères), tableau à
     7 colonnes, commandes, `lister_codes` et limites compris**, en retirant seulement la ligne
     d'en-tête. **Second tirage (base manquante, test B) : le parent résume** (1 013 caractères
     contre 5 664 : verdict, trois blocages, points secondaires ; tableau, commandes et sorties
     perdus). Avec la ligne d'en-tête : 1 relais sur 2, donc **non fiable**. **Tirage du 2026-11-07 à 16:43 (test A, base fournie) : relais complet**, le message du parent reprend le rapport de l'enfant mot pour mot, sans la première ligne (« à transmettre tel quel »). Un seul tirage de plus : ce n'est pas une preuve de fiabilité. Test B, côté enfant :
     la question de blocage est posée **avant** le rapport, sans question après, et la réponse
     est reçue ; l'enfant a aussi demandé la commande de test, déjà déclarée dans
     `docs/us/00-index.md` (question inutile). Ambiguïté de la commande : un `ImportError` sur un
     module créé par le diff vaut « rouge » (fonction introuvable) ou « non vérifié » (import
     cassé) selon le tirage. Repli à retenir :
     écrire le rapport dans `docs/us/verification/` et rendre son chemin. Variance de l'enfant
     sur ce run : S5 absent de la phrase de verdict et de « Pour continuer » alors que son rouge
     d'abord vaut `non` ; S3 `Vert ? oui` alors que la règle dit `non`. Second défaut,
     bénin : l'enfant a lancé `git checkout HEAD -- tests/…` dans l'arbre principal (sans effet,
     arbre propre) et l'a signalé lui-même.
7. **Mesurer les tokens réels** d'une session OpenCode (ouverture, `/route`, `tdd-pair`) pour
   remplacer les estimations ci-dessus.

## Plan de mesure — décidé le 2026-11-07

**Modèles.** Testé : `anthropic/claude-haiku-5-5` (0,10 $ / 0,50 $ par million de tokens en
entrée / sortie, 0,50 $ / 2,50 $ au palier supérieur de contexte). Juge :
`anthropic/claude-sonnet-5-5` (2 $ / 10 $), **distinct du modèle testé** (`evals/judge.md`).
Un petit modèle est aussi le plus susceptible de discriminer : les runs précédents saturaient.
Noter dans chaque archive la variante de raisonnement utilisée ; la fixer une fois pour tout
le plan.

**Coût attendu** (estimation, non mesurée) : un prompt de routage fait ~24 Ko (~7 k tokens) ;
52 cas ≈ 360 k tokens en entrée, soit quelques centimes. Les 5 tâches d'adhérence en deux
conditions et leurs jugements restent sous quelques dixièmes de dollar. À vérifier sur le
premier run avant d'enchaîner.

**Ordre** (du moins cher au plus informatif) :

| # | Mesure | Comment | Décision proposée (à valider par l'utilisateur) |
|---|---|---|---|
| 1 | Tokens réels à l'ouverture | Deux sessions OpenCode dans des dossiers jetables : l'une avec le kit (`build.py --install`), l'autre sans. Relever les tokens du premier message vide, après `/route`, après le premier tour de `tdd-pair`. Même modèle que ci-dessus. | écart du kit à l'ouverture ≤ 2,5 k tokens : **garder le kit complet**, profils toujours différés ; > 5 k : **rouvrir les profils de build** (axe 5, points 1-2) ; entre les deux : l'utilisateur tranche. |
| 2 | Routage, 52 cas | `score_routing.py --prompts`, un prompt par cas, archive `evals/routing/runs/<date>-<slug>/`. Noter les tokens par complétion. | ≥ 50/52 : les descriptions réécrites sont validées. Chaque échec : lire la réponse, corriger la **description** du skill attendu (ou `routing.md`), pas le cas. Plus de 2 échecs de moins que `v3-48` : reprendre les descriptions fautives avant tout autre travail. |
| 3 | `adh-07`, `adh-08`, `adh-09`, `adh-10`, `tdd-09` | Deux conditions (baseline, skill), un jugement chacune. Skill réel attaché. | La baseline échoue et le skill tient : la règle est mesurée utile. Les deux tiennent : saturation, le noter sans conclure. Le skill échoue : lire la complétion, corriger la règle dure. |
| 4 | Test manuel `subagent: true` | Dans OpenCode, une commande jetable avec `subagent: true` qui appelle l'outil `question`. | L'enfant peut interroger l'utilisateur : implémenter le champ neutre traduit par cible (axe 5, point 6) et l'appliquer à `/verify-us`. Sinon : laisser `/verify-us` dans la session courante. |
| 5 | Scinder les gros `SKILL.md` | **Seulement après la mesure 3** (elle joint le `SKILL.md` entier). Commencer par `clean-code`, puis `enterprise-persistence`, `legacy-code`, `clean-architecture`. | Rejouer les tâches de la mesure 3 : aucune régression, sinon revenir en arrière. Faire baisser les plafonds de `verify-kit` à chaque skill soldé. |

## Résultats de la session de mesures — 2026-11-07

Modèle testé `anthropic/claude-haiku-5-5`, juge `anthropic/claude-sonnet-5-5`, tous deux en
sous-agents d'une session OpenCode (pas de `--pure`, un tirage, jetons non relevés).

| Mesure | Résultat | Suite |
|---|---|---|
| 2. Routage, 52 cas | **47/52** puis **51/52** après six descriptions corrigées ([`v1`](evals/routing/runs/2026-11-07-haiku-52-v1/README.md), [`v2`](evals/routing/runs/2026-11-07-haiku-52-v2/README.md)) | seuil du plan (≥ 50) atteint **après** correction, pas avant ; la correction a été faite en lisant ces cas : pas une validation indépendante |
| 3. Adhérence, 5 tâches | baseline 18/21, skill 17/21 ; `adh-07/08/10` saturent ; `tdd-09` 2/4 → 1/4, skill corrigé, puis 4/4 ([détail](evals/runs/2026-11-07-adh-haiku/README.md)) | règle 9 ajoutée à `specification-by-example` |
| 1. Tokens réels | **fait à la main le 2026-11-07** (Haiku, contexte affiché par le TUI, arrondi à 0,1 k, entrée/cache non séparés) : `kit-off` 8,0 k, `kit-on` 12,0 k (**+4,0 k**), `/route` 16,0 k (+4,0 k), `tdd-pair` 18,3 k (+6,3 k) | +4,0 k est dans la zone grise (2,5-5 k). **Décidé le 2026-11-07, confirmé par l'utilisateur : kit complet maintenu, profils différés ; alléger `tdd-pair` (16 Ko) est la piste, à mesurer.** Les estimations (~1,7 k ouverture, ~1,9 k `/route`) étaient basses de plus de moitié. Plus gros poste : `tdd-pair` (16 Ko) |
| 4. `subagent: true` | **fait à la main le 2026-11-07** : un enfant lancé par `subagent: true` peut interroger l'utilisateur et reçoit la réponse, avec l'agent `build` et **sans champ `agent`** (réponse « poire » revenue, boîte de question affichée). L'agent `general` n'a pas l'outil `question`, même en session courante | champ neutre `isolation: child` implémenté dans `build.py` (V2 : `subagent: true` ; V1 : `subtask: true`, non mesuré) et appliqué à `/verify-us` |
| 5. Scinder les `SKILL.md` | **`clean-code` fait** : 27,9 → 4,7 Ko, `adh-02` 1/3 → 3/3 → 3/3, `tdd-07` 2/3 → 2/3 → 3/3, aucune régression ([détail](evals/runs/2026-11-07-clean-code-split/README.md)) | `clean-architecture` fait aussi : 16,5 → 6,2 Ko, `adh-09` 4/5 → 5/5 → 5/5, `adh-11` (nouvelle) 3/4 → 4/4 → 4/4, aucune régression ([détail](evals/runs/2026-11-07-clean-architecture-split/README.md)) ; `legacy-code` aussi : 17,6 → 5,8 Ko, `adh-01` 2/3 → 3/3 → 3/3, `adh-12` (nouvelle, saturée) 4/4 partout, aucune régression ([détail](evals/runs/2026-11-07-legacy-code-split/README.md)) ; `enterprise-persistence` aussi : 17,9 → 6,4 Ko, `adh-14` 3/4 → 4/4 → 4/4, `adh-13` (saturée) 4/4 partout, aucune régression ([détail](evals/runs/2026-11-07-enterprise-persistence-split/README.md)) |

À retenir :

- **`route-47` restait manqué** et ce n'était pas corrigeable par une description : `route-47`
  et `route-48` demandaient la même chose (cap → graphe). Question réécrite en audit
  multi-tours d'une chaîne existante, rejouée seule : réussi, donc 52/52 avec la nouvelle
  formulation (51/52 sur l'ancienne). Un tirage, justification qui recopie la description.
- **`/graph` annonçait un audit qu'il ne fait pas** : retiré de sa description (c'est le rôle de
  `loop-engineer`).
- **Un skill peut contredire le contrat du kit** : le format de réponse de
  `specification-by-example` imposait de reformuler la US. Penser à relire les formats de
  réponse des autres skills face aux contrats des axes 1 à 3.
- **Saturation** : trois tâches sur cinq ne discriminent pas ce modèle. Ne pas en conclure que
  les règles sont inutiles ; ne pas en ajouter sans retirer le vocabulaire de la règle du prompt.
- Les jetons par complétion n'ont **pas** été relevés : l'outil `subagent` ne les rapporte pas.
  Les estimations de tokens de l'axe 5 restent des estimations.

**Après chaque run** : archiver (prompt, réponses, score, README), corriger `evals/README.md`
(« 48/48 » décrit le run historique `v3-48`, pas le jeu actuel de 52 cas), puis remplacer
les estimations de tokens de l'axe 5 par les mesures.

**Pour démarrer la session suivante** : lire ce fichier, lancer les cinq vérifications de
reprise, demander l'accord pour les runs, puis :

- **Mesure 5 : terminée.** Les quatre scissions suivent la même méthode (tâches qui exercent le
  skill, baseline et skill avant, scission, skill après, juge aveugle) ; protocole et chemin
  `subagent` : `evals/runs/2026-11-07-clean-code-split/README.md`. **Risque résiduel, commun aux
  quatre** : la matière déplacée vers les références (composants, SOLID, catalogue de 24
  techniques, mapping d'héritage, checklists…) n'est exercée par **aucune** tâche, et aucune
  complétion n'a ouvert une référence. Une tâche qui oblige à l'ouvrir serait la prochaine
  mesure utile. Les tâches `adh-11` à `adh-14` ont été écrites en lisant les skills.
- **Mesures 1 à 5 : faites le 2026-11-07.** Mesure 1 : [`evals/mesures-manuelles.md`](evals/mesures-manuelles.md).
  `/verify-us` en enfant : test A relayé en entier (2 tirages sur 2 après correction), test B
  relayé en entier (3 tirages sur 3 après correction ; un tirage sur deux avait résumé avant).
  Le kit est committé (`ad96b38`). **Non prioritaires** (options, pas des étapes du plan) : le
  test C (contexte économisé par l'isolement, sans protocole lancé), l'essai manuel de la
  traduction V1 de `isolation: child` (la sortie du build est testée). L'allègement de
  `tdd-pair` est fait (`2c7696a`, 16 091 → 13 973 octets). **Répartition des modèles :
  « Prochaine action », point 0** (Sonnet pour réécrire et pour `build.py`, Haiku pour mesurer,
  Sonnet pour juger).

## Contraintes à respecter dans toute reprise

- Toute nouvelle commande doit être ajoutée à `EXPECTED_COMMANDS` dans `scripts/verify-kit.py`
  et aux **deux** tableaux de commandes (`README.md`, `docs/agent-kit/README.md`).
- `docs/us/`, `docs/architecture/`, `docs/discovery/` sont des sorties projet acceptées
  par le vérificateur de références.
- `dist/` et `.opencode/` sont générés et ignorés par git : après toute modification,
  lancer `python3 scripts/build.py` puis `python3 scripts/build.py --check` ; `--install` recrée
  `.opencode/` et recharge les 32 skills dans ce dépôt (voir axe 5).
- Toute nouvelle skill, agent ou commande doit figurer dans `docs/agent-kit/routing.md`.
- Le kit reste **agnostique** du langage et du framework de test.
- Une absence de preuve ne devient jamais un succès : `NON PROUVÉ`, jamais `CONFORME`.

## Vérifications de reprise

```bash
python3 scripts/verify-kit.py --quiet
python3 scripts/graph_check.py --registry docs/agent-kit/graphs docs/agent-kit/graphs.md --quiet
python3 evals/routing/score_routing.py --check
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/build.py --check
```

Tout doit être vert avant de commencer un axe.
