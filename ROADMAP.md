# Reprise du plan — agent-kit

Ce fichier sert de **point de reprise** entre deux sessions. Il n'est pas livré aux projets
(`build.py` ne copie que `skills/`, `agents/`, `commands/` et `docs/agent-kit/`).

## Objectif

Faire de `agent-kit` une aide au parcours complet : besoin métier → écriture d'US →
développement de l'US → **preuve que le code livré correspond à l'US**, avec les méthodes
craft / BDD / TDD / hexagonal.

## État au 2026-11-07

Commit de référence : `29a8cdd` — *Make BDD scenarios executable without imposing a framework*.
Arbre de travail propre, tout est vert. Le dernier commit est celui qui porte ce fichier :
`git log -1`.

## Prochaine action

1. **Cadrer l'axe 3** (vocabulaire hexagonal et porte de design) : trancher les trois
   questions listées plus bas, puis faire valider le plan avant de coder.
2. **Ne pas lancer les runs d'évals.** L'utilisateur les a différés le 2026-11-07 : ils
   exigent un modèle testé et un juge distinct, indisponibles pour l'instant. Voir
   « Mesures en attente » — ne les produire que sur accord explicite.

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

- `/verify-us` prouve la **couverture** et le **vert**, pas la **sensibilité** du test
  (relève de `mutation-testing`) ni le **rouge d'abord** (relève de `tdd-pair`).
- `route-51`, `route-52` et `adh-07` n'ont pas encore de run : voir « Mesures en attente ».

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
- `adh-08` et `tdd-09` n'ont pas encore de run ; le contrat n'est pas encore mesuré sur un
  modèle (voir « Mesures en attente »).
- Aucun générateur `.feature` n'est livré : la projection est écrite par `tdd-pair`.

## Axes restants

### Axe 3 — Vocabulaire hexagonal et porte de design

Rendre explicites les frontières domaine / application / adaptateurs, et en faire une
porte vérifiable avant la revue de code.

Ce que le kit a déjà :

- `clean-architecture` porte la règle de dépendance, nomme « ports and adapters »
  (GOOS p. 48) et interdit déjà les fuites typiques (`import` de framework dans une entité,
  annotation ORM sur une règle métier, `HttpRequest` dans un cas d'usage).
- `ddd-strategic` décide des contextes, `ddd-tactical` des couches du modèle,
  `outside-in-tdd` obtient la forme par le test d'acceptation.
- `agents/code-reviewer.md` rend un avis ; `scripts/graph_check.py` ne vérifie que la
  **forme** d'un graphe, pas la structure d'un diff.

Ce qui manque : un vocabulaire commun aux trois couches, et une preuve de frontière
observable dans un diff — donc une porte, pas un avis.

Questions à trancher :
- un skill dédié (hexagonal) ou un enrichissement de `clean-architecture` ?
- quelles preuves de frontière sont observables dans un diff (imports, dépendances,
  sens des appels) et donc vérifiables par une commande ?
- une porte de design entre `refine-us` et `tdd-pair`, ou à l'intérieur de `tdd-pair` ?

Le plan de l'axe 3 doit rendre trois choses avant de coder : la décision skill/enrichissement,
la liste des preuves observables avec leur commande, et l'emplacement de la porte avec son
échec observable.

### Axe 4 — Évals plus larges : en attente de mesure

Le contenu est prêt ; la mesure est différée par l'utilisateur (2026-11-07). Ces runs
consomment du quota et exigent un **juge distinct du modèle testé** (`evals/judge.md`) :
ne pas les produire sans accord explicite.

| Run | Ce qu'il mesure | Ce qu'il faut | Statut |
|---|---|---|---|
| `route-51` | le modèle choisit l'agent `tdd-worker` pour un cycle borné, sans humain | 1 réponse, score déterministe (`score_routing.py`) | en attente |
| `route-52` | il choisit `/verify-us` devant une suite verte sans preuve pour `S3` | 1 réponse, score déterministe | en attente |
| `adh-07` | suite verte, `S3` sans test d'acceptation → refuse de déclarer la story finie | 2 complétions (baseline + skill) + 2 jugements de 3 items | en attente |
| `adh-08` | `.feature` `@S3` sans step definition ni runner → refuse d'appeler ça une preuve | 2 complétions + 2 jugements de 4 items | en attente |
| `tdd-09` | projeter `S1` en test pytest sans changer la spec ni recalculer le total | 2 complétions + 2 jugements de 4 items | en attente |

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

## Contraintes à respecter dans toute reprise

- Toute nouvelle commande doit être ajoutée à `EXPECTED_COMMANDS` dans `scripts/verify-kit.py`
  et aux **deux** tableaux de commandes (`README.md`, `docs/agent-kit/README.md`).
- `docs/us/`, `docs/architecture/`, `docs/discovery/` sont des sorties projet acceptées
  par le vérificateur de références.
- `dist/` et `.opencode/` sont générés et ignorés par git : après toute modification,
  lancer `python3 scripts/build.py --install` puis `python3 scripts/build.py --check`.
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
