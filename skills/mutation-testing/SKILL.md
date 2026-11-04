---
name: mutation-testing
description: Mutation testing — mes tests détectent-ils un défaut, ou seulement exécutent-ils le code ? Mutants, kill fort/faible, mutant équivalent, score de mutation, opérateurs par langage, mutation sélective, subsumption. Use when asking whether a test suite is sensitive to faults, when interpreting a coverage number, when a mutant survives, or when choosing a mutation tool. Pour le cycle TDD, tdd-by-example ; pour la qualité d'un test, clean-code ; pour le test d'acceptation, outside-in-tdd.
---

# Mutation testing — Ammann & Offutt

Référence complète : `docs/agent-kit/software-testing/` (`01-ripr-model.md` pour le modèle RIPR, `02-coverage-criteria.md` pour critère et subsumption, `03-mutation-testing.md` pour le cœur, `04-mutation-applications.md` pour intégration/spécification/grammaires). Pages du PDF (édition EPUB convertie, sans folio imprimé).

**Périmètre** : ce skill possède la **sensibilité des tests** — la question « mes tests détecteraient-ils un défaut, ou seulement exécutent-ils le code ? ». Il ne possède ni le cycle TDD (`tdd-by-example`), ni le test d'acceptation (`outside-in-tdd`), ni la lisibilité d'un test (`clean-code`), ni la frontière architecturale (`clean-architecture`).

**Postulat de lecture** : la couverture mesure l'exécution, pas la détection. Le modèle RIPR (reachability, infection, propagation, revealability) est la distinction : une couverture à 100 % peut n'avoir satisfait que la première des quatre conditions (p. 50). La mutation est la seule famille de critères qui exige la propagation jusqu'à la sortie (p. 318).

## 1. Les règles dures

1. **Un mutant n'est tué que si la sortie diffère.** `t` tue `m` si et seulement si la sortie de `t` sur le programme diffère de la sortie sur le mutant (p. 329). Couvrir la ligne ne suffit pas : il faut que l'assertion *voie* la divergence (revealability, p. 50).
2. **Un mutant = une seule application d'un seul opérateur.** Ne pas empiler les changements ; les higher order mutants sont une exception avancée, pas la règle (p. 324).
3. **Écarter les mutants équivalents avant de calculer le score.** Un mutant équivalent est un test requirement infaisable (p. 328, 334). Le détecter est indécidable (p. 332) : on le prouve cas par cas, on ne l'invente pas.
4. **Le score se calcule sur les mutants non équivalents.** `mutation score = mutants morts / (mutants − équivalents)` (p. 334). Inclure les équivalents au dénominateur fausse le score à la baisse.
5. **Un score de 1.00 est « usually impractical »** (p. 334). On vise un seuil décidé par l'équipe, pas la perfection.
6. **Les opérateurs sont par langage.** La liste des 25 opérateurs OO est Java-spécifique (p. 351-359) ; on conçoit ou on prend les opérateurs de l'outil du langage, on ne les transplante pas.
7. **La mutation est un audit, pas un pas de TDD.** C'est un critère « high-end », plus coûteux que les autres (p. 325). On ne la lance pas à chaque rouge/vert ; on la réserve à une revue ou à un module critique.
8. **La mutation ne prouve pas la correction.** Le testing montre la présence de défaillances, pas leur absence (p. 49). Tuer tous les mutants dit que la suite *réagit*, pas que le comportement est le bon.

## 2. Arbre de décision — quoi muter ?

```
On me demande de vérifier la sensibilité des tests. Quoi muter ?
├─ du code (méthode, classe) ................... mutation de programme (ch. 9.2.2)
│   ├─ faut-il exiger la propagation ? ......... kill fort (9.48), sinon kill faible (9.49)
│   └─ le coût est-il bloquant ? ............... mutation sélective (9.50) ou échantillonnage (p. 335)
├─ la connexion entre composants ............... mutation d'intégration (IPVR, IUOI, IPEX, IMCD, IREM — p. 349-351)
├─ une machine à états / spécification ......... mutation de spécification + model checker (p. 359-363)
└─ les entrées (formats, messages, XML) ........ mutation de grammaires → inputs invalides, sécurité (p. 364-373)
```

**Kill fort vs faible** : le faible vérifie l'infection, pas la propagation — moins cher, très proche en pratique (p. 330). Le fort est la définition canonique du score (p. 334). Choisir et le dire ; ne pas mélanger les deux dans un même score.

## 3. Le processus (p. 333-334)

1. **Générer** les mutants (outil, automatique).
2. **Écarter** les équivalents détectables (heuristique), et signaler les restants comme non prouvés.
3. **Exécuter** : original d'abord, puis mutants ; un mutant mort n'est plus exécuté.
4. **Éliminer** les tests qui ne tuent aucun mutant (« ineffective »).
5. **Calculer** le score sur les non-équivalents.
6. **Sous le seuil** : générer des tests visant les survivants, recommencer.
7. **Examiner** les sorties des tests efficaces et corriger les fautes trouvées.

> In practice, if the software contains a fault, there will usually be a set of mutants that can only be killed by a test case that also detects that fault. (p. 334)

## 4. Signaux d'alerte

| Signal observé | Diagnostic | Action |
|---|---|---|
| Un test couvre une ligne mutée mais ne tue pas le mutant | l'assertion ne lit pas la valeur qui a divergé (revealability) | renforcer l'assertion, pas la couverture |
| Un mutant survit alors que « ça devrait échouer » | mutant équivalent probable | le prouver (algèbre, slicing) ou le marquer non prouvé (p. 332) |
| Le score baisse après ajout d'un test | le dénominateur inclut des équivalents, ou un test est devenu ineffective | recalculer sur les non-équivalents |
| « 100 % de couverture » brandi comme preuve | confond exécution et détection (p. 50, 318) | poser la question du score de mutation |
| Lancer la mutation sur tout le dépôt à chaque commit | critère high-end, coûteux (p. 325) | cibler un module, une classe, une frontière |

## 5. Checklist de revue

- [ ] L'artefact muté est nommé (programme, intégration, spécification, grammaire d'entrée) et le bon chapitre est suivi.
- [ ] Kill fort ou faible est annoncé, et le score n'en mélange pas les définitions.
- [ ] Les mutants équivalents sont écartés, et ceux qui restent sont marqués « non prouvé ».
- [ ] Le score est calculé sur les non-équivalents, avec le seuil décidé.
- [ ] Les tests « ineffective » sont signalés avec ce qu'ils couvrent quand même.
- [ ] Chaque mutant survivant est nommé avec l'assertion qui aurait dû le tuer.
- [ ] L'outil est nommé (PIT, Stryker, mutmut, cargo-mutants…) — jamais « un outil de mutation » sans nom.

## 6. Ce que le skill refuse

| Demande | Réponse |
|---|---|
| « La couverture à 100 % prouve que la suite est bonne » | Refuser : la couverture mesure l'exécution ; elle peut être à 100 % sans détecter un seul défaut (p. 50, 318). |
| « Le score de mutation remplace le test d'acceptation » | Refuser : tuer des mutants ne dit pas si le comportement attendu est le bon ; le test d'acceptation reste la définition de « fini » (`outside-in-tdd`). |
| « Je mute tous les éléments en même temps » | Refuser : un élément à la fois (p. 324) ; sinon on ne sait pas quel changement a survécu. |
| « Le mutant a survécu, je l'ignore et je garde le score » | Refuser : un survivant est une assertion manquante ou un équivalent à prouver (p. 332). |
| « Je lance la mutation dans la boucle rouge/vert » | Refuser : c'est un audit par lot, pas un pas du cycle (`tdd-by-example`). |
| « La mutation garantit que le programme est correct » | Refuser : elle montre la présence de défaillances, pas leur absence (p. 49). |

## 7. Format de réponse

Quand tu appliques ce skill, montre :

1. **L'artefact muté** et le chapitre suivi (programme / intégration / spécification / grammaire).
2. **L'outil** et la force du kill (fort/faible).
3. **Les mutants** : nombre généré, équivalents écartés (et comment), survivants nommés.
4. **Le score** calculé sur les non-équivalents, avec le seuil et l'écart.
5. **Les tests ineffective** et ce qu'ils couvrent malgré tout.
6. **L'action par survivant** : l'assertion à écrire, ou la preuve d'équivalence.
7. **Les limites** : équivalents non prouvés, coût, et ce que le score ne dit pas.

## 8. Limites à énoncer, jamais à masquer

| Limite | Conséquence pratique |
|---|---|
| **Mutants équivalents indécidables** | On ne peut pas tous les détecter automatiquement (p. 332) ; le score porte une part d'incertitude. |
| **Pas de seuil universel** | 1.00 est usually impractical (p. 334) ; le seuil est une décision d'équipe. |
| **Coût** | Plus de mutants que tout autre critère (p. 325) ; à cibler, pas à systématiser. |
| **Opérateurs datés** | Fortran 77 (Mothra) et Java (muJava) illustrent la conception, pas l'outillage actuel (p. 329, 348). |
| **Pas la correction** | Tuer tous les mutants ne prouve pas que le comportement est juste (p. 49). |
| **Subsumption partielle** | La mutation ne subsume ni COC, ni CACC/RACC (p. 342-343) ; elle n'est pas un critère universel. |
