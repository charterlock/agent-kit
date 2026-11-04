# Introduction to Software Testing — carte de lecture

Référence de travail pour les agents qui **mesurent la sensibilité des tests** : mutant, kill fort/faible, mutant équivalent, score de mutation, opérateurs par langage.

**Source** : Paul Ammann & Jeff Offutt, *Introduction to Software Testing*, 2ᵉ édition, Cambridge University Press, 2016 (ISBN 978-1-107-17201-2). PDF de **473 pages**, EPUB converti par calibre, **sans folio imprimé** : toutes les références (`p. 318`) renvoient à la **page du PDF**, pas à celle de l'édition reliée (~345 pages).

**Tranche** : chapitres **2** (le modèle faute/défaillance et RIPR), **5** (critères de couverture et subsumption) et **9** (test syntaxique et mutation). Le reste du livre — partitions d'entrée (ch. 6), graphes (ch. 7), logique (ch. 8), gestion du processus (ch. 10-14) — n'est pas digéré ici ; les chapitres exclus sont nommés plus bas.

## Carte des fichiers

| Fichier | Contenu | Pages du PDF |
|---|---|---|
| `01-ripr-model.md` | Faute/défaillance, testing vs debugging, le modèle RIPR | 49-50 |
| `02-coverage-criteria.md` | Test requirement, critère de couverture, subsumption, infaisabilité | 107-118 |
| `03-mutation-testing.md` | Mutant, kill fort/faible, mutant équivalent, processus, opérateurs, mutation sélective | 318-339 |
| `04-mutation-applications.md` | Subsumption, mutation d'intégration/OO, mutation de spécification, mutation de grammaires d'entrée | 340-373 |

## Ce que le livre donne

- Le **modèle RIPR** (Reachability, Infection, Propagation, Revealability) : les quatre conditions pour qu'une faute devienne une défaillance observée. C'est le socle qui distingue « exécuter le code » de « détecter un défaut ».
- Une définition **formelle** de ce qu'est un critère de couverture et de la subsumption — le vocabulaire qui permet de comparer les critères.
- Le traitement le plus complet du kit sur la **mutation** : opérateurs par langage, kill fort/faible, mutant équivalent, score de mutation, mutation sélective, et la démonstration que la mutation subsume d'autres critères.

## Ce que le livre ne donne pas

- **Aucun outillage concret.** Les outils cités (Mothra, muJava, Jester, SMV) sont des exemples historiques ou pédagogiques ; le livre ne donne ni configuration, ni seuil opérationnel, ni temps d'exécution. Un agent qui veut lancer une mutation doit nommer l'outil de son langage (PIT, Stryker, mutmut, cargo-mutants…).
- **Aucun seuil de score.** La mutation 1.00 est déclarée « usually impractical » (p. 334), mais aucun seuil acceptable n'est donné : c'est une décision d'équipe.
- **La couverture n'est pas la sensibilité.** Le livre formalise cette distinction (RIPR, ch. 2) sans en tirer de règle de seuil pour les autres critères.
- **Pas de règle « quand lancer la mutation ».** Le livre dit que c'est un critère « high-end », coûteux (p. 325), et un « gold standard » de comparaison ; il ne prescrit pas de cadence.
- **Les opérateurs datent.** Les listes (Fortran 77 via Mothra, Java via muJava) illustrent le principe de conception d'opérateurs, elles ne se copient pas telles quelles sur un langage récent.

## Chapitres exclus de la tranche

| Chapitre | Pourquoi exclu |
|---|---|
| 1 | Contexte historique (Mars lander, etc.) ; les définitions utiles sont reprises au ch. 2. |
| 3 | Test automation (JUnit) : hors du périmètre mutation. |
| 4 | TDD/CI : déjà couvert par `tdd-by-example` et `outside-in-tdd`. |
| 6 | Input space partitioning : critère d'entrée, pas de mutation. |
| 7 | Graph coverage : déjà en partie couvert par la subsumption (ch. 9). |
| 8 | Logic coverage : idem. |
| 10-14 | Gestion du processus, plans de test, oracles : hors périmètre mutation. |
