# Graphes d'orchestration réutilisables

Le kit livre deux graphes : des **contrats**, pas des exemples à recopier. Chacun nomme les nœuds, les portes exécutables, les arrêts et les suspensions d'un parcours. Ils suivent le format du skill `agent-harness` ; le dépôt source les vérifie avec `scripts/graph_check.py` (non livré) — un graphe dont une boucle n'a pas de porte exécutable, dont un arrêt est une appréciation, ou dont une question ouverte n'a pas de décideur, est refusé.

Le micro-cycle TDD est un **sous-graphe versionné** : il vit dans [`graphs/tdd-microcycle.graph`](graphs/tdd-microcycle.graph) et s'appelle avec `uses: tdd-microcycle@1`. Le nœud d'appel ne porte pas sa propre porte : la preuve est celle des phases du sous-graphe, et le contrat d'entrée/sortie est vérifié (`with`, `out`, `max-depth`).

## 1. `feature-to-docs` — de la feature au diff documenté

Le parcours complet : chaque étape produit une proposition validée par un humain (`human:PO`, `human:dev`) avant la suivante ; le nœud `tdd-pair` délègue la boucle au sous-graphe `tdd-microcycle@1`, borné par `max` ; le nœud `design-gate` vérifie que le diff ne traverse aucune frontière à l'envers avant la revue ; le nœud `verify-us` ajoute la porte de conformité scénario → liaison exécutable avant la mise à jour documentaire.

```graph
graph: feature-to-docs
cap: livrer une fonctionnalité validée par le PO, du cap au diff documenté
start: impact-map

node impact-map
  does: transformer le cap en carte d'impact
  check: none
  gate: human:PO
  sees: mesures, acteurs, impacts, livrables
  pass: backlog
  fail: stop:rejected

node backlog
  does: découper en capacités et en US du prochain cycle
  check: none
  gate: human:PO
  sees: capacités, epic-placeholders, US du prochain cycle
  pass: refine-us
  fail: stop:rejected

node refine-us
  does: préparer la porte de readiness
  check: none
  gate: human:PO
  sees: critères d'acceptation, hypothèses, verdict PRÊTE ou PAS PRÊTE
  pass: tdd-pair
  fail: stop:not-ready

node tdd-pair
  does: faire exécuter la boucle TDD par tdd-worker, un scénario à la fois
  uses: tdd-microcycle@1
  with: scenario=<US>, test-command=`<commande du projet>`, test-path=<chemin des tests>, src-path=<chemin du code>
  out: tdd-proof
  max: 3
  pass: design-gate
  fail: tdd-pair

node design-gate
  does: vérifier que le diff ne traverse aucune frontière à l'envers, par rapport à la baseline
  check: `<boundary-command>` et `<core-test-command>` et `test -z "$(git diff --name-only --diff-filter=ACM | grep -E '^(<domain-path>|<application-path>)/' | xargs grep -lE '<denylist>')"`
  gate: auto
  max: 2
  pass: code-reviewer
  fail: tdd-pair, suspend:boundary-decision

node code-reviewer
  does: relire le diff, un catalogue à la fois
  check: none
  gate: human:dev
  sees: findings classés par sévérité, avec fichier et ligne
  pass: verify-us
  fail: tdd-pair

node verify-us
  does: vérifier que chaque scénario de l'US a un test localisé et vert, et que le diff n'implémente rien hors périmètre
  check: `<commande de test>` et `grep -rn "S[0-9]" <test-path>`
  gate: human:PO
  sees: tableau scénario → liaison → preuve, verdict CONFORME / NON CONFORME / NON PROUVÉ
  max: 2
  pass: sync-docs
  fail: tdd-pair

node sync-docs
  does: réécrire les docs que le diff invalide
  check: none
  gate: human:PO
  sees: le diff documentaire
  pass: stop:done
  fail: suspend:docs-conflict

stop done
  event: `<commande de test>` passe, `design-gate` ne rend aucune violation nouvelle, `/verify-us` rend CONFORME, et human:PO a fusionné la PR

stop rejected
  event: human:PO a refusé le cap ou le backlog

stop not-ready
  event: human:PO a rendu le verdict PAS PRÊTE

suspend docs-conflict
  asks: la mise à jour documentaire contredit-elle une décision du PO ?
  owner: PO
  resume: sync-docs

suspend boundary-decision
  asks: la frontière est-elle au bon endroit, ou faut-il assumer une dette ?
  owner: dev
  resume: design-gate
```

La porte `design-gate` s'exécute sur le diff, jamais sur l'intention : la baseline est
capturée par `tdd-pair` avant le premier rouge, et la porte ne compare que les violations
nouvelles. La commande de frontière est donc exécutée en **mode delta** — mode natif de
l'outil, ou script du projet qui compare les listes triées ; la commande brute ne sert qu'à
capturer la baseline, sinon la porte échouerait sur la dette existante. Une violation
nouvelle renvoie à `tdd-pair` — on corrige dans le cycle, pas dans la revue. Deux échecs identiques épuisent `max: 2` et suspendent sur `boundary-decision` :
la question n'est plus « comment passer » mais « la frontière est-elle au bon endroit ».
Le contrat des quatre preuves est dans [`boundaries.md`](boundaries.md).

La porte `verify-us` cherche le marqueur `S<n>` dans le dossier de tests, jamais dans
`docs/us/` ni dans un `.feature` seul. Si le projet utilise Gherkin, la seconde commande
devient `<runner> --tags @S<n>` et le `grep` porte sur les step definitions ; un `.feature`
sans step definition ne prouve rien. Le contrat des deux liaisons est dans
[`scenarios-executables.md`](scenarios-executables.md).

## 2. `tdd-microcycle` — la boucle interne de TDD

Le micro-cycle n'est plus recopié dans ce document : il est livré comme sous-graphe du registre, dans [`graphs/tdd-microcycle.graph`](graphs/tdd-microcycle.graph). Trois phases (`red`, `green`, `refactor`) exécutées par un agent, une porte et une frontière d'écriture par phase, une seule sortie, une suspension `test-design`. Chaque phase nomme les skills à charger : `red` charge `tdd-by-example`, `outside-in-tdd` et `clean-code` ; `green` charge `tdd-by-example` et `clean-code` (relais `clean-architecture` si une frontière ou un invariant est révélé) ; `refactor` charge `refactoring` et `clean-code` et, si le refactor fait émerger des concepts, des patterns ou des frontières, `clean-architecture` et `ddd-tactical`. `red` enregistre l'empreinte des fichiers de `${test-path}` dans `.agentkit/tdd/<scenario-assaini>.sha256` (les caractères hors `A-Za-z0-9_.-` sont remplacés par `_` : un `/` dans le scénario ne casse plus le chemin) et refuse que `${src-path}` ait bougé depuis le dernier `green`/`refactor` ; `green` et `refactor` refusent toute modification de l'empreinte du test et toute écriture hors de `${src-path}` (ou du test rouge déjà là), puis enregistrent l'empreinte de `${src-path}` dans `.agentkit/tdd/src.sha256` pour le cycle suivant.

**TDD = plusieurs appels courts, un comportement par appel.** Un graphe parent qui implémente une fonctionnalité enchaîne `s1`, `s2`, `s3`… ; chaque appel part d'un scénario formulé en **Given-When-Then** (Given contexte, When action, Then résultat observable) et fait émerger le design par `red → green → refactor`. Un unique nœud `red` qui écrit tous les tests d'acceptation puis un nœud `implement` global n'est pas du TDD : c'est du **test-first par lot**. Les gates doivent aussi empêcher `green` et `refactor` de réécrire le test rouge (frontière de fichiers et verrou de test).

Un graphe parent l'appelle ainsi, un appel par comportement :

```text
node s1
  does: faire exécuter le comportement 1 par tdd-worker
  uses: tdd-microcycle@1
  with: scenario=S1, test-command=`pnpm test -- src/review.test.ts -t "S1"`, test-path=src/review.test.ts, src-path=src/
  out: s1-proof
  max: 2
  pass: s2
  fail: suspend:dev-stuck

node s2
  does: faire exécuter le comportement 2 par tdd-worker
  uses: tdd-microcycle@1
  with: scenario=S2, test-command=`pnpm test -- src/review.test.ts -t "S2"`, test-path=src/review.test.ts, src-path=src/
  out: s2-proof
  max: 2
  pass: s3
  fail: suspend:dev-stuck
```

Le nœud d'appel n'a ni `check` ni `gate` : la porte est celle du sous-graphe. `with` doit fournir toutes les entrées déclarées par le sous-graphe, `out` lie ses sorties, `max-depth` borne la profondeur d'appel. Un sous-graphe appelé déclare une `version`, exactement un arrêt, et au moins une porte exécutable. Les cycles d'appels sont refusés : un sous-graphe ne se rappelle pas lui-même.

Les commandes de porte (`pytest`, `mutmut`, `git diff`) illustrent des vérifications ; elles ne viennent pas du kit — le runner et les chemins dépendent du projet. Ce qui ne dépend pas du projet, c'est l'inversion de la porte `red` : le rouge est un succès.

## 3. Boucle revue → corrections — `foreach` sur les findings

Une revue outillée produit des findings structurés ; chaque finding se corrige par **son propre** cycle TDD. Le nœud de revue porte `review: code`, `grid: clean-code` et une gate humaine `human:dev` ; le nœud d'appel `foreach: review` parcourt les findings validés du rapport et appelle `tdd-microcycle@1` une fois par finding. Le contrat du bloc `findings` et du fichier `evidence/<revue>.<essai>.findings.json` est dans [`review-findings.md`](review-findings.md).

```graph
graph: review-fix-loop
cap: corriger chaque finding d'une revue par un cycle TDD borné, puis relire le diff
start: review

node review
  does: relire le diff avec une seule grille et produire le rapport avec son bloc findings
  review: code
  grid: clean-code
  check: none
  gate: human:dev
  sees: le rapport, son verdict et son bloc findings structuré
  pass: stop:done
  fail: fix

node fix
  does: corriger chaque finding de la revue, un finding par appel de tdd-microcycle
  uses: tdd-microcycle@1
  foreach: review
  with: scenario=${finding.id}, test-command=`<commande de test>`, test-path=<chemin des tests>, src-path=<chemin du code>
  out: fix-proof
  max: 3
  max-depth: 2
  pass: review
  fail: suspend:review-stuck

stop done
  event: `<commande de test>` passe et human:dev a approuvé la revue

suspend review-stuck
  asks: le finding résiste-t-il au cycle TDD, ou faut-il réviser le test ou le contrat ?
  owner: dev
  resume: review
```

**Bornage.** `foreach` exige un `max` entier strictement positif : il borne le nombre d'itérations et de réessais du nœud d'appel, finding par finding. `max-depth` borne la profondeur d'appel — ici `2` autorise l'appel au sous-graphe `tdd-microcycle@1` sans récursion supplémentaire ; `graph_check` refuse une profondeur trop petite ou hors `1..8`. Chaque finding est un appel court : un nœud qui corrigerait tous les findings en un seul appel n'est pas la forme attendue — un appel par finding. Un budget épuisé emprunte l'arête `fail` vers la suspension `review-stuck` ; on ne relance pas indéfiniment.

**Reprise.** Le runner conserve le rapport structuré dans `evidence/<revue>.<essai>.findings.json` et les preuves de chaque appel enfant (suspension préfixée, par exemple `fix.test-design`). Après une suspension, `resume: review` relance la revue sur le diff corrigé : les findings déjà corrigés disparaissent du nouveau rapport, les findings restants ou régressés reviennent avec de nouveaux identifiants d'essai. La reprise repart donc de l'état prouvé, pas d'un compteur en mémoire. Dans `with`, ${finding.<champ>} expose chaque champ du finding et ${finding.location} vaut `fichier:ligne` (ou `fichier` quand `line` est `null`) ; un placeholder inconnu est refusé par `graph_check`. Un rapport sans bloc `findings` reste non structuré et ne fournit aucun finding à parcourir : le bloc absent est accepté, un bloc présent invalide est une erreur explicite.
