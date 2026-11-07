# Frontières de code — le contrat du kit

Une frontière n'est pas prouvée par un diagramme de couches ni par un nom de dossier. Elle
l'est quand le cœur **compile et teste sans l'infrastructure**, et quand un outil refuse une
dépendance qui va de l'intérieur vers l'extérieur. Le kit ne livre aucun analyseur de
langage : il définit la **déclaration** que le projet écrit, les **preuves** qui comptent, et
la **porte** qui les exécute avant la revue de code.

Ce contrat applique la Dependency Rule de `clean-architecture` au vocabulaire hexagonal. Il
n'ajoute pas une seconde règle : il rend la règle observable dans un diff.

## 1. Trois couches, un vocabulaire

| Terme | Ce qu'il désigne | Où il vit |
|---|---|---|
| **Domaine** (inside) | entités, VALUE OBJECTS, invariants, services de domaine ; possède les ports du domaine | au centre |
| **Application** (inside) | cas d'usage, orchestration, frontière transactionnelle ; possède les ports de sortie (repository, gateway) | au centre |
| **Adaptateur** (outside) | traduction entre le modèle et une technologie : HTTP, CLI, UI, base, messaging, API tierce | en périphérie |
| **Port** | interface **possédée par l'intérieur**, exprimée dans le langage du domaine ou de l'application | dans la couche qui l'utilise |
| **Adaptateur primaire** (*driving*) | appelle l'application : contrôleur HTTP, CLI, test d'acceptation | en périphérie |
| **Adaptateur secondaire** (*driven*) | est appelé par l'application : repository, gateway, publisher | en périphérie |
| **Composition root** | le seul endroit qui connaît les deux côtés et câble les adaptateurs aux ports | `main`, `bootstrap`, `container` |

**La règle, une seule fois** : l'extérieur dépend de l'intérieur, jamais l'inverse. Un
adaptateur importe le port ; le port n'importe jamais l'adaptateur. Le domaine ne connaît ni
le framework, ni l'ORM, ni `HttpRequest`, ni le client du fournisseur.

**Vocabulaire, pas nouveau pattern.** « Hexagonal », « ports and adapters », « inside/outside »
et « clean architecture » nomment la même séparation. Le kit retient les termes de ce
tableau pour que trois personnes parlent de la même chose ; la décision de tracer ou non une
frontière reste celle de `clean-architecture` — nommer l'axe de changement et son coût.

## 2. Ce que le projet déclare

Le projet écrit sa déclaration dans `docs/architecture/boundaries.md` (ou dans l'ADR qui
porte la décision). Sans cette déclaration, la porte ne peut pas s'exécuter : elle rend
`NON PROUVÉ`, jamais `CONFORME`.

```text
## Couches

| Couche | Chemins | Possède | Ne peut pas importer |
|---|---|---|---|
| domaine | src/domain/ | entités, invariants, ports du domaine | src/application/, src/adapters/, framework, ORM |
| application | src/application/ | cas d'usage, ports de sortie | src/adapters/, framework, ORM |
| adaptateurs | src/adapters/ | implémentations des ports | — (l'extérieur peut tout importer de l'intérieur) |

## Ports

| Port | Propriétaire | Adaptateurs | Preuve |
|---|---|---|---|
| InvoiceExporter | domaine | CsvInvoiceExporter | le port est dans src/domain/, l'adaptateur l'importe |
| InvoiceRepository | application | SqlInvoiceRepository | idem |

## Commandes

| Champ | Valeur |
|---|---|
| Commande de frontière | `lint-imports` |
| Commande du cœur | `pytest -q tests/unit` |
| Baseline | 2026-11-07, 0 violation, aucune dette |
```

Les noms de couches sont ceux du projet. Ce qui ne dépend pas du projet, c'est que chaque
couche déclare **ses chemins**, **ce qu'elle possède** et **ce qu'elle ne peut pas importer**.

Si la baseline est rouge, la « commande de frontière » de la porte est un **delta** : mode
natif de l'outil s'il existe, sinon un script du projet qui compare la sortie courante à la
baseline. La commande brute ne sert qu'à capturer la baseline ; l'utiliser comme porte
échouerait sur une dette déjà consignée.

## 3. Quatre preuves, quatre échecs observables

| Preuve | Ce qu'elle observe dans le diff | Commande | Échec observable | Ce qu'elle ne prouve pas |
|---|---|---|---|---|
| **P1 — sens des imports** | une arête intérieur → extérieur ajoutée ou modifiée | `<boundary-command>` du projet : `lint-imports`, `depcruise --validate`, ArchUnit, `deptrac analyse`, `go-arch-lint`, `NetArchTest`… | sortie non-zéro, arête nommée `fichier:ligne` | le sens des appels à l'exécution (réflexion, conteneur d'injection, import dynamique) |
| **P2 — provenance du port** | le port est déclaré dans la couche interne, l'adaptateur l'importe | chemin du port + `grep -rn "import .*<port>" <adapter-path>` (l'adaptateur importe le port) | interface dans l'adaptateur, ou adaptateur importé par le domaine | que le port soit le bon port, ni qu'il soit au bon niveau |
| **P3 — cœur sans infrastructure** | le cœur compile et teste sans les adaptateurs | `<core-test-command>` avec adaptateurs absents ou non démarrés | import error, ou test rouge sur un domaine qui atteint l'infra | que tous les appels soient purs : un test peut ne pas passer par le chemin fautif |
| **P4 — périmètre du diff** | quels fichiers internes le diff touche, et ce qu'ils importent | `git diff --name-only --diff-filter=ACM` + denylist déclarée par le projet | un fichier interne modifié contient un symbole d'infra | l'exhaustivité : une denylist est un smoke test, pas une analyse |

**P1 est la preuve qui fait autorité.** P2 vérifie la propriété de l'interface, P3 la
testabilité du cœur, P4 attrape vite ce qu'un outil mal configuré laisserait passer. Aucune
des quatre ne remplace la décision de frontière : elles prouvent qu'une frontière **existante**
n'est pas traversée à l'envers, pas qu'elle est bien placée.

### Exemples de commande par écosystème

| Écosystème | Commande de frontière | Commande du cœur |
|---|---|---|
| Python | `lint-imports` (import-linter) | `pytest -q tests/unit` |
| JavaScript / TypeScript | `depcruise --validate .dependency-cruiser.js src` | `vitest run tests/unit` |
| Java / Kotlin | `./gradlew test` avec une règle ArchUnit | `./gradlew test --tests '*UnitTest'` |
| C# | `dotnet test` avec NetArchTest | `dotnet test --filter Category=Unit` |
| PHP | `deptrac analyse` | `phpunit --testsuite unit` |
| Go | `go-arch-lint check` | `go test ./internal/...` |

Ces commandes illustrent ; elles ne viennent pas du kit. Le projet déclare les siennes, et
la porte exécute exactement celles de la déclaration.

## 4. Baseline et delta — la dette existante ne bloque pas le premier pas

La porte compare le diff à une **baseline** capturée avant le premier rouge, jamais à un
idéal. Un projet legacy a le droit d'avoir une frontière déjà traversée ; il n'a pas le droit
d'en ajouter une traversée de plus sans le dire.

1. **Capturer** : lancer `<boundary-command>` et `<core-test-command>` sur le code d'avant,
   noter le code de sortie et la liste des violations (`fichier:ligne`, triée).
2. **Consigner** : si la baseline est rouge, écrire la dette dans la déclaration — fichier,
   ligne, propriétaire, date, raison. Une dette sans propriétaire n'est pas une dette, c'est
   un oubli.
3. **Comparer** : la porte échoue sur une violation **absente de la baseline**. Si l'outil a
   un mode delta, l'utiliser ; sinon comparer les listes triées avant/après.
4. **Ne jamais blanchir** : une baseline rouge ne devient pas verte parce que la porte passe.
   Le verdict est « aucune nouvelle traversée », pas « frontière propre ».

Un projet neuf n'a pas de dette : sa baseline doit être verte. Un projet legacy qui veut
assainir la frontière le fait par un chantier nommé, pas en élargissant la baseline au fil
des diffs.

## 5. La porte

La porte est le nœud `design-gate` du graphe `feature-to-docs`, entre `tdd-pair` et
`code-reviewer`. Elle a deux moments, un seul contrat :

| Moment | Qui | Ce qui est écrit | Ce qui est exécuté |
|---|---|---|---|
| **Entrée** | `tdd-pair`, étape 0 | les trois lignes d'intention de design, les couches et ports touchés, la déclaration | la baseline : `<boundary-command>` et `<core-test-command>` sur le code d'avant |
| **Sortie** | `design-gate` | la liste des violations nouvelles, ou « aucune » | `<boundary-command>` et `<core-test-command>` sur le diff ; P4 sur les fichiers internes modifiés |

**Échec observable** : une commande rend un code non-zéro, ou une violation nouvelle
apparaît. Une commande absente, un chemin faux ou un outil mal configuré est un échec —
`NON PROUVÉ` —, jamais un vert par absence de sortie. La porte renvoie alors à `tdd-pair` —
on corrige dans le cycle, pas dans la revue.
Après deux échecs, elle suspend sur `boundary-decision` : la question n'est plus « comment
faire passer la porte » mais « la frontière est-elle au bon endroit, ou faut-il assumer une
dette ». Le propriétaire est le dev ou l'architecte, pas le modèle.

**Pourquoi après le cycle et pas avant.** Avant le premier test, il n'y a pas de diff : on
peut déclarer une intention, pas prouver une frontière. Le design émerge du test
(`outside-in-tdd`) ; la porte vérifie ce que le test et le code ont réellement fait. La
placer entre `refine-us` et `tdd-pair` en ferait une opinion, et mêlerait la readiness du PO
à une décision technique.

**Pourquoi un nœud de graphe et pas seulement une étape d'agent.** Une étape d'agent n'est
pas inspectable : rien ne prouve qu'elle a été exécutée. Le nœud porte une commande
backtickée, une borne `max` et une arête d'échec ; `graph_check.py` refuse une boucle sans
porte exécutable.

## 6. Ce que le contrat ne prouve pas

- **Que la frontière soit bien choisie.** C'est la décision de `clean-architecture` :
  nommer l'axe de changement, sa probabilité, son coût. Une porte verte sur une frontière
  inutile reste une frontière inutile.
- **Que la denylist soit exhaustive.** P4 est un smoke test ; il attrape les fuites nommées,
  pas les fuites inventées.
- **Le sens des appels à l'exécution.** Réflexion, conteneur d'injection, import dynamique,
  callback : l'analyse statique peut ne pas les voir. Un test d'intégration du cœur peut
  aider, il ne prouve pas l'absence de couplage.
- **Les fuites par les données.** Un DTO qui transporte un type du framework, une entité
  sérialisée avec une annotation ORM : si l'outil ne voit pas le type, la porte ne le voit
  pas non plus.
- **L'honnêteté de la baseline.** Une dette consignée comme « acceptée » peut cacher une
  traversée réelle. La porte dit ce qu'on a déclaré, pas ce qu'on a vraiment accepté.
- **La qualité de la revue.** La porte évite de relire une frontière déjà franchie ; elle ne
  remplace ni `code-reviewer`, ni `clean-architecture`.

## 7. Exemple

[L'exemple de porte](examples/06-boundary-gate.md) montre un domaine qui importe l'ORM, la
déclaration, la sortie de la porte et le retour au cycle.

---

**Provenance** : le vocabulaire ports and adapters, la propriété des interfaces et les
adaptateurs mockables viennent de GOOS (p. 47-50) ; la Dependency Rule, l'inside/outside, la
propriété de l'interface par le côté stable (DIP) et les adaptateurs d'interface viennent de
*Clean Architecture* (p. 99-104, 195, 279-280) ; la séparation entre modèle, services
applicatifs et adaptateurs de sortie vient d'IDDD (p. 131). Sont des **conventions du kit**, sans source livresque : la déclaration en quatre
tableaux, les quatre preuves, la règle baseline/delta, l'emplacement de `design-gate` et son
échec observable. Le kit préfère `NON PROUVÉ` à une frontière déclarée propre.
