# Writing Effective Use Cases — Alistair Cockburn

**Source** : manuscrit de pré-publication (« weuc-draft1.PDF », 1999), 204 pages, en préparation pour Addison-Wesley (parution 2000). La pagination citée est celle du fichier : « Page N of 204 » figure en pied de chaque page. L'édition reliée diffère.

## Ce que le livre apporte

Une méthode complète pour écrire un cas d'usage lisible : à quel niveau de but se placer, quels acteurs et quels intérêts représenter, comment écrire un scénario nominal, comment lister et rédiger les extensions, et comment juger la qualité d'un cas d'usage.

Le livre est né d'un constat : « the problem is that writing use cases is fundamentally an exercise in writing natural language essays » (p. 115). Il ne donne donc pas une notation, mais des règles d'écriture et des tests de passage.

## Ce que le livre ne donne pas

- **Aucune méthode de découpe de story.** La découpe appartient à Cohn (`user-stories`).
- **Aucune notation graphique utile.** L'auteur défend le texte contre les ellipses : le diagramme UML de cas d'usage n'est « not a notation for capturing use cases » (p. 71).
- **Aucune gestion de projet agile.** Les chapitres sur l'estimation et le suivi (p. 110 et suivantes) sont hors du périmètre opérationnel de ce kit.
- **Aucune règle de test.** Le lien vers les cas de test est traité en quelques pages (p. 103), le sujet appartient à `outside-in-tdd` et `tdd-by-example`.
- **Aucune réponse sur le format de fichier.** Le livre est écrit avant les outils modernes ; les questions d'outil (p. 141) sont datées.

## Carte des fichiers

| Fichier | Pages | Contenu |
|---|---|---|
| `01-what-is-a-use-case.md` | 13-27 | définition, types de cas d'usage, récit d'usage, place dans le fichier d'exigences, précision et tolérance |
| `02-actors-goals-scope.md` | 28-53 | acteurs, parties prenantes, portée de conception, niveaux de but, liste acteur-but |
| `03-scenario-anatomy.md` | 54-71 | précondition, condition de succès, protection en cas d'échec, scénario nominal, style d'écriture, gabarits |
| `04-extensions-and-failures.md` | 72-82 | conditions d'extension, réparation et remontée des échecs, variations technologiques, cas d'usage d'extension |
| `05-use-case-set-and-requirements.md` | 83-99 | l'ensemble des cas d'usage, processus métier, boîte blanche, exigences manquantes, descriptions de données, relations UML |
| `06-writing-reminders-and-quality.md` | 115-142 | recette en douze étapes, tests de qualité, deux sorties, pré/postconditions, valeurs essentielles, planification |
| `07-mistakes-and-samples.md` | 143-184 | quatre erreurs corrigées, échantillons d'écriture, cas d'usage CRUD et framework |
| `08-process-and-standards.md` | 185-196 | travail en binôme, retour d'expérience, cinq standards de projet |

Les pages 100-114 (mapping vers UI, design et tests, CRUD, forces, outils, échelle, estimation, métamodèle), 197-199 (autres voix, discussions) et 200-203 (glossaire, index des questions) ne sont pas digérées ici : elles n'ajoutent pas de règle d'écriture, ou sont datées.

## Comment lire

1. **Avant d'écrire** : `02-actors-goals-scope.md` pour choisir le niveau de but et la portée.
2. **Pendant l'écriture** : `03-scenario-anatomy.md` pour le scénario nominal, `04-extensions-and-failures.md` pour les branches.
3. **Avant de livrer** : `06-writing-reminders-and-quality.md`, section « Tests de passage ».
4. **Pour corriger un cas d'usage illisible** : `07-mistakes-and-samples.md`.

## Vocabulaire conservé en anglais

Les termes du livre sont gardés dans leur forme d'origine, car ils portent la méthode : *use case*, *scenario*, *main success scenario*, *extension*, *actor*, *stakeholder*, *design scope*, *goal level*, *user-goal / blue / sea level*, *strategic / white*, *subfunction / indigo*, *fully dressed*, *casual*.

## Articulation avec le reste du kit

| Question | Skill |
|---|---|
| Découper une story, juger sa readiness | `user-stories` |
| Écrire le cas d'usage et ses scénarios | ce livre |
| Décider ce qui prouve que la fonctionnalité est finie | `outside-in-tdd` |
| Coder le comportement, test par test | `tdd-by-example` |

Cockburn et Cohn ne se contredisent pas : Cohn découpe et priorise, Cockburn outille l'écriture du scénario. Le mot « scénario » garde deux sens dans le kit ; l'arbitrage est dans `docs/agent-kit/skills-map.md`.
