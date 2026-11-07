---
description: Vérifie qu'un diff livré couvre les scénarios d'une US — localise chaque test par son identifiant de scénario, exécute la suite, rend une preuve par scénario et un verdict CONFORME / NON CONFORME / NON PROUVÉ. Ne modifie ni la US, ni le code, ni les tests.
---

US et périmètre : $ARGUMENTS

Le périmètre est une **US** (`docs/us/NN-<slug>.md`) et un **diff** (`HEAD~1..HEAD`, `staged`, un commit), éventuellement suivis d'une **commande de test**. Si l'US ou la base de comparaison manque, demande-les puis arrête-toi. Sans US, il n'y a pas de scénario ; sans diff, il n'y a pas de livraison.

Tu produis un **constat de conformité**, pas une décision : le verdict final reste au PO. Tu ne modifies ni la US, ni le code, ni les tests.

## Skills à charger

| Question | Skill |
|---|---|
| Qu'est-ce qui prouve qu'une fonctionnalité est finie ? | `outside-in-tdd` |
| La spec et le test sont-ils le même artefact ? | `specification-by-example` |
| Ce scénario est-il un comportement observable et testable ? | `user-stories` |
| Le test détecte-t-il vraiment un défaut ? | `mutation-testing`, seulement si la sensibilité est demandée |

Deux suffisent : `outside-in-tdd` pour la porte, `specification-by-example` pour la traçabilité spec → test.

## Étapes

1. **Lire la US en entier.** Le fichier est la US, pas son chemin. Vérifie le bloc `Readiness` : si le verdict n'est pas `PRÊTE`, arrête-toi — une US non prête n'est pas vérifiable.
2. **Extraire les scénarios.** Chaque `S1…Sn` est une ligne de la vérification. Ne pas en ajouter, ne pas en fusionner, ne pas en renuméroter.
3. **Lire le diff.** `git diff <range>`, `git diff --cached` ou `git show <commit>`. Lis aussi `git status` pour les fichiers non suivis. Si le diff est vide, arrête-toi.
4. **Localiser un test par scénario.** Cherche l'identifiant `S1`, `S2`… dans les tests du projet (`grep -rn`, ou l'outil du projet). Privilégie le test d'acceptation : un test unitaire qui porte l'identifiant est une preuve partielle, pas une conformité. Un scénario sans test localisé est `NON PROUVÉ`, pas `CONFORME`.
5. **Exécuter la suite.** Lance la commande de test du projet, une fois pour la suite. Si le runner sait filtrer par scénario (`-k S1`, tag, annotation), relance le filtre et note la sortie. Si le filtre n'existe pas, mappe par nom de test.
6. **Vérifier le hors-périmètre.** Si le diff implémente un élément listé dans `Hors périmètre`, le verdict est `NON CONFORME`.
7. **Repérer le comportement hors US.** Endpoint, commande, option, écran ou fonction publique non rattaché à un scénario : le signaler. Ce n'est pas automatiquement un échec — sauf s'il contredit un scénario ou le hors-périmètre.
8. **Rendre le verdict.** `CONFORME`, `NON CONFORME` ou `NON PROUVÉ`, avec la preuve par scénario.

## Ce que la commande prouve — et ce qu'elle ne prouve pas

Elle prouve : chaque scénario a un test localisé, ce test est vert, et le diff n'implémente pas le hors-périmètre.

Elle ne prouve pas : que le test est sensible (un test peut passer sans rien vérifier), que le rouge précédait le code (cette preuve vient de `tdd-pair`), ni que le comportement correspond à l'intention du PO au-delà du texte du scénario.

## Format de réponse

Rends exactement ceci :

### Verdict

`CONFORME` | `NON CONFORME` | `NON PROUVÉ` — une phrase.

### Couverture des scénarios

| Scénario | Test (fichier:ligne) | Vert ? (oui / non / partiel) | Preuve |
|---|---|---|---|

### Scénarios non couverts

Une ligne par scénario sans test localisé, avec la recherche effectuée.

### Hors périmètre implémenté

Une ligne par élément du `Hors périmètre` que le diff implémente.

### Comportement hors US repéré

Les comportements publics du diff qu'aucun scénario ne nomme. `Aucun` si le diff ne fait que couvrir les scénarios.

### Ce que la vérification ne prouve pas

Une ligne par limite observée : test non filtré, test qui n'asserte rien, scénario dépendant d'une hypothèse non validée, runner indisponible.

### Pour continuer, il me faut :

Une action précise : fournir la commande de test, localiser le test de `S3`, trancher le scénario `S4`, ou faire corriger le hors-périmètre. Utilise l'outil `question` pour un choix.

## Règles

- **Ne jamais modifier** la US, le code ou les tests : tu produis un rapport.
- **Ne jamais inventer un test** ni compter un `skip`, un `xfail` ou un test désactivé comme vert.
- **Un test qui porte `S1` mais n'asserte rien** est un signal, pas une preuve.
- **Un test unitaire seul ne prouve pas un scénario d'acceptation** : marque `partiel` et dis ce qui manque.
- **Toujours montrer la commande et sa sortie.** Une conclusion sans sortie est une opinion.
- **Une absence de preuve reste une absence de preuve** : `NON PROUVÉ`, jamais `CONFORME`.
- **Le hors-périmètre est une règle dure** : implémenté = `NON CONFORME`.
- **Le comportement hors US est un signal**, sauf s'il contredit un scénario ou le hors-périmètre.
- **Ne pas renuméroter** les scénarios, même si l'ordre logique semble meilleur.
- **Ne pas juger la qualité du test** au-delà de ce que la commande prouve : la sensibilité relève de `mutation-testing`.
- Si la suite ne peut pas être exécutée (permission, runner absent), le dire et rendre `NON PROUVÉ`.

## Écriture du rapport

Si l'utilisateur demande un fichier, écris `docs/us/verification/NN-<slug>.md` — jamais dans la US. Le rapport contient le verdict, le tableau de couverture et les limites. Il ne remplace pas la section `## Implémentation` de la US, que `/sync-docs` écrit.

---

**Provenance** : le test d'acceptation comme définition de « fini » (GOOS p. 39-41), la spec exécutable comme test et living documentation (Adzic p. 20-23), la porte exécutable et l'arrêt sur événement (`agent-harness`). La chaîne d'identifiants `US → S → test`, le tableau de preuve et les trois verdicts sont des **conventions du kit**, pas des règles de ces livres. Le kit préfère `NON PROUVÉ` à une conformité inventée.
