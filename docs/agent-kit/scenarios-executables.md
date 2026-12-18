# Scénarios exécutables — le contrat du kit

Un scénario n'est pas exécutable parce qu'il est écrit en Given-When-Then (en Gherkin : `Étant donné / Quand / Alors`).
Il l'est quand un **runner** le lance et rend une sortie verte. Le kit ne livre aucun
runner et n'impose aucun framework : il définit la **liaison** entre la US et le test, et
`/verify-us` vérifie que cette liaison existe et qu'elle est verte.

## 1. Deux artefacts, une seule spécification

| Artefact | Propriétaire | Rôle | Emplacement |
|---|---|---|---|
| US `docs/us/NN-<slug>.md` | PO | spécification canonique : `S1…Sn`, hypothèses, hors-périmètre, readiness | `docs/us/` |
| Liaison exécutable | dev | test d'acceptation, ou `.feature` + step definitions | dossier de tests du projet |

**La US est la seule spécification.** Le test ne reformule pas le scénario : il porte son
identifiant et ses valeurs concrètes. Si le comportement change, la US change d'abord ; le
test suit. C'est la règle d'Adzic — automatiser sans changer la spécification, pour ne pas
créer une seconde version de la vérité (p. 21, 136-160).

Le `.feature`, quand il existe, est une **projection** de la US, pas une seconde spec. Un
scénario ajouté, renommé ou renuméroté dans le `.feature` sans passer par la US est une
dérive, et `/verify-us` la signale.

## 2. Deux liaisons, un seul contrat

### L1 — test nommé (défaut)

Le test d'acceptation porte `S<n>` dans son nom. Il vit dans le dossier de tests du
projet, dans le langage et le framework que le projet utilise déjà.

```python
# tests/acceptance/test_export_factures.py
def test_s1_export_nominal_1248_factures():
    fichier = exporter(mars_2026)
    assert len(fichier.lignes) == 1248
    assert fichier.total == "2 341 780,00 € HT"
```

La preuve est la **sortie verte du runner**, pas la présence du fichier. Si le runner sait
filtrer par nom (`-k S1`, `-t "S1"`, `--grep S1`), `/verify-us` relance le filtre et note
la sortie.

### L2 — Gherkin (option)

Le projet a déjà un runner BDD. Le `.feature` porte `@S<n>` et une step definition lie le
scénario au code.

```gherkin
# tests/features/export_factures.feature
@S1
Fonctionnalité: Export des factures d'un mois
  Scénario: Export nominal
    Étant donné 1 248 factures émises en mars 2026 pour 2 341 780,00 € HT
    Quand j'exporte mars 2026 en CSV
    Alors le fichier contient 1 248 lignes et le total affiché vaut 2 341 780,00 € HT
```

```python
# tests/steps/export_steps.py
@when("j'exporte {mois} en CSV")
def export_mois(context, mois):
    context.fichier = exporter(mois)
```

Le `.feature` vit dans le dossier de tests, **jamais dans `docs/us/`**. `@S<n>` est la clé
de liaison ; la step definition est le code exécutable. La preuve est la sortie verte du
runner de features (`behave`, `cucumber`, `pytest-bdd`, `SpecFlow`…), filtrée par tag
(`--tags @S1`).

**Un `.feature` sans step definition ni runner n'est pas un test.** C'est un artefact de
spécification. `/verify-us` le classe `spec seule` et rend `NON PROUVÉ`.

## 3. Déclarer la convention du projet

Le bloc `## Exécution` de `docs/us/00-index.md` dit à `/verify-us` où chercher. Il est
écrit par le dev ; le PO n'a pas à choisir un framework.

| Champ | Valeur | Exemple |
|---|---|---|
| Commande de test | la commande qui exécute la suite | `pytest -q` |
| Dossier des tests | où vivent les tests d'acceptation | `tests/` |
| Liaison par défaut | `test-nommé` ou `gherkin` | `test-nommé` |
| Dossier des features | seulement si Gherkin | `tests/features/` |
| Runner des features | seulement si Gherkin | `behave` |
| Filtre par scénario | le gabarit du filtre, si le runner en a un | `-k S{n}` |

`/verify-us` lit ce bloc. S'il est absent, il détecte la commande et le dossier de tests,
puis demande ce qu'il ne peut pas déduire. Il ne devine jamais un framework.

## 4. Ce que `/verify-us` fait d'un scénario

1. Lire la US et le bloc `## Exécution`.
2. Pour chaque `S<n>`, chercher dans cet ordre :
   - un **test nommé** qui porte `S<n>` dans le dossier de tests ;
   - sinon, un **`.feature`** `@S<n>` **et** la step definition qui le lie ;
   - un `S<n>` trouvé seulement dans `docs/` ou dans un `.feature` non lié ne compte pas.
3. Exécuter la suite une fois, puis le filtre par scénario si le runner le permet. Noter
   les deux sorties ; un filtre absent n'est pas un échec, c'est une limite.
4. Classer chaque scénario :

| Ce qui est trouvé | Type | Verdict possible |
|---|---|---|
| test nommé + filtre vert | `test nommé` | `CONFORME` |
| `.feature` + step definition + runner vert | `feature + step` | `CONFORME` |
| test unitaire seul | `unitaire (partiel)` | `partiel` |
| `.feature` sans step definition ni runner | `spec seule` | `NON PROUVÉ` |
| `S<n>` seulement dans `docs/` | `spec seule` | `NON PROUVÉ` |
| aucune occurrence | — | `NON PROUVÉ` |

Deux contrôles s'ajoutent à la classification, scénario par scénario :

- **Il asserte.** `/verify-us` lit le corps du test. Un test qui porte `S1` mais n'asserte
  rien, ou n'asserte pas les valeurs du `Alors` de la US, est `NON PROUVÉ` : il est vert
  sans avoir rien vérifié.
- **Il était rouge sur la base.** Quand la base est un commit, `/verify-us` rejoue le test
  seul sur un arbre jetable de la base, avec les seules versions de test du diff. Un échec
  d'assertion est un rouge (`oui`). Un test vert sur la base est `non` : le comportement
  préexistait ou le test est insensible, donc `NON PROUVÉ`. Une erreur d'environnement ou
  une base `staged` donne `non vérifié`, qui ne change pas le verdict mais s'écrit dans les
  limites.

Un `.feature` qui contient `@S1` n'est pas une sortie de runner.

## 5. La dérive entre la US et sa projection

La projection doit conserver l'identifiant et les valeurs concrètes du scénario. Deux cas :

- **valeur ou résultat attendu différent** — le test ne prouve pas le scénario de la US.
  `/verify-us` rend `NON CONFORME` et nomme la divergence.
- **formulation différente, même comportement** — c'est un signal, pas un échec : le test
  reste une projection acceptable, mais la US et le test ont divergé en surface. Le noter
  dans les limites.

Le kit ne compare pas sémantiquement les deux textes. Il contrôle l'identifiant et les
valeurs, pas l'intention.

## 6. Ce que le contrat ne prouve pas

- **L'équivalence sémantique.** Deux phrases différentes peuvent décrire le même
  comportement, et deux phrases identiques peuvent cacher des assertions différentes.
- **La sensibilité fine du test.** Une assertion des bonnes valeurs peut rester trop
  faible (une borne, un cas voisin) ; c'est l'objet de `mutation-testing`.
- **L'ordre de travail.** Le rouge sur la base prouve que le test échoue sans le diff, pas
  que le développeur l'a écrit avant le code ; cette preuve vient de `tdd-pair`.
- **L'exécution réelle.** `/verify-us` lit la sortie du runner ; si le runner n'a pas été
  lancé, le rapport doit le dire et rendre `NON PROUVÉ`.
- **La propriété du scénario.** Le contrat dit qui valide quoi, pas qui a le dernier mot
  sur le produit : la décision reste au PO.

## 7. Exemples de liaison par écosystème

| Écosystème | Test nommé | Gherkin |
|---|---|---|
| Python / pytest | `def test_s1_export_nominal():` | `pytest-bdd`, `behave` |
| JavaScript / Vitest, Jest | `it("S1 — export nominal", …)` | `@cucumber/cucumber` |
| Java / JUnit | `@DisplayName("S1 — export nominal")` ou `void s1_export_nominal()` | Cucumber-JVM |
| C# / xUnit, NUnit | `[Fact] public void S1_ExportNominal()` | SpecFlow, Reqnroll |
| Go / testing | `func TestS1ExportNominal(t *testing.T)` | godog |
| PHP / PHPUnit | `public function testS1ExportNominal()` | Behat |

Le nom exact du test dépend du projet. Ce qui ne dépend pas du projet, c'est que le
scénario garde son identifiant et que la preuve soit une sortie de runner.

---

**Provenance** : la spécification exécutable comme test et living documentation (Adzic,
p. 20-23), le raffinement en exemples concrets (p. 119-135), l'automatisation sans changer
la spécification (p. 136-160), et le test d'acceptation comme définition de « fini » (GOOS
p. 39-41, `outside-in-tdd`). Sont des **conventions du kit**, sans source livresque : les
deux liaisons, le bloc `## Exécution`, la colonne `Type`, l'ordre de résolution de
`/verify-us` et la règle de dérive. Le kit préfère `NON PROUVÉ` à une conformité inventée.
