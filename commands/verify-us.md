---
description: Vérifie qu'un diff livré couvre les scénarios d'une US — localise la liaison exécutable de chaque scénario (test nommé ou .feature + step definition), exécute la suite, rend une preuve par scénario et un verdict CONFORME / NON CONFORME / NON PROUVÉ. Ne modifie ni la US, ni le code, ni les tests.
isolation: child
---

US et périmètre : $ARGUMENTS

Le périmètre est une **US** (`docs/us/NN-<slug>.md`) et un **diff** (`HEAD~1..HEAD`, `staged`, un commit), éventuellement suivis d'une **commande de test**. Si l'US ou la base de comparaison manque, demande-les puis arrête-toi. Sans US, il n'y a pas de scénario ; sans diff, il n'y a pas de livraison.

Tu produis un **constat de conformité**, pas une décision : le verdict final reste au PO. Tu ne modifies ni la US, ni le code, ni les tests.

Un scénario est lié de deux façons : un **test nommé** qui porte `S<n>` (défaut), ou un **`.feature`** `@S<n>` avec sa **step definition** (option Gherkin). Le contrat est dans `docs/agent-kit/scenarios-executables.md`. Un `.feature` sans step definition ni runner est une spécification, pas une preuve.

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
2. **Extraire les scénarios.** Chaque `S1…Sn` est une ligne de la vérification. Ne pas en ajouter, ne pas en fusionner, ne pas en renuméroter. L'identifiant est la clé de la liaison exécutable.
3. **Lire la convention d'exécution.** Ouvre `docs/us/00-index.md` et son bloc `## Exécution` : commande de test, dossier des tests, liaison par défaut, dossier et runner des features, filtre par scénario. Si le bloc manque, détecte la commande et le dossier de tests dans le projet ; si tu ne peux pas trancher, demande et arrête-toi. Ne devine jamais un framework.
4. **Lire le diff.** `git diff <range>`, `git diff --cached` ou `git show <commit>`. Lis aussi `git status` pour les fichiers non suivis. Si le diff est vide, arrête-toi.
5. **Localiser une preuve par scénario.** Cherche dans cet ordre :
   - un **test nommé** qui porte `S<n>` dans le dossier de tests (`grep -rn`, ou l'outil du projet) ;
   - sinon, un **`.feature`** `@S<n>` **et** la step definition qui le lie. Si la step definition existe, la liaison est `feature + step` ; si elle manque, le scénario est `spec seule` et `NON PROUVÉ` ;
   - un `S<n>` trouvé seulement dans `docs/` ou dans un `.feature` non lié ne compte jamais comme preuve.
   Privilégie le test d'acceptation : un test unitaire qui porte l'identifiant est une preuve partielle, pas une conformité.
6. **Exécuter la suite et le filtre.** Lance la commande de test du projet, une fois pour la suite. Si le runner sait filtrer par scénario (`-k S1`, `--tags @S1`, `-t "S1"`, `--grep S1`), relance le filtre et note la sortie. Si le filtre n'existe pas, mappe par nom de test et note la limite. Un `.feature` n'est jamais exécuté par un `grep` : seule la sortie du runner de features prouve quelque chose.
7. **Lire le corps de chaque test lié et ses assertions.** Un test vert qui ne vérifie rien est vert pour toujours. Pour chaque liaison `test nommé` ou `feature + step`, ouvre le test (ou la step definition) et note ce qu'il asserte :
   - **aucune assertion** (corps vide, `pass`, seulement un appel, assertion commentée ou derrière un `skip`) : le scénario est `NON PROUVÉ`, `Vert ?` vaut `non` ; la raison s'écrit « n'asserte rien » ;
   - **assertions présentes, mais aucune des valeurs concrètes du `Alors` de la US n'est asserté** (le test appelle le code et vérifie autre chose, ou seulement qu'il ne plante pas) : `NON PROUVÉ`, avec la valeur de la US qui manque ;
   - une assertion qui passe par un helper : suis-le d'un niveau ; si tu ne peux pas dire ce qu'il asserte, c'est `NON PROUVÉ` avec cette raison, pas `CONFORME`.
   Tu lis le test, tu ne le réécris pas, et tu ne conclus pas sur sa sensibilité (`mutation-testing`).
8. **Vérifier la dérive spec ↔ liaison.** Le test doit porter l'identifiant et les valeurs concrètes du scénario. Une assertion qui contredit une valeur ou le résultat attendu est `NON CONFORME` ; une divergence de formulation est un signal listé dans les limites. Le kit ne compare pas sémantiquement les deux textes.
9. **Vérifier le rouge d'abord.** Seulement si la base de comparaison est un commit (pas `staged`) et si tu peux lancer le test seul. Un test déjà vert avant le diff ne prouve pas que le diff livre le scénario.
   - Crée un arbre jetable : `git worktree add --detach "$(mktemp -d)" <base>`. Ton arbre de travail et ton index ne changent pas.
   - Copie-y **uniquement** les fichiers de test du diff (versions du `HEAD`), pas le code de production.
   - Lance le test du scénario (filtre `S<n>` ou fichier). Note la commande et la sortie.
   - Retire l'arbre (`git worktree remove --force`), même si le test a échoué.
   Lis la raison de l'échec : seul un échec **d'assertion** (ou « fonction introuvable » parce que le comportement n'existe pas encore) vaut rouge. Une erreur d'environnement (dépendance absente, import cassé, base indisponible) ne prouve rien : `non vérifié`.
   Résultat par scénario : `oui` (échoue sur la base pour la bonne raison), `non` (passe sur la base : le comportement préexistait ou le test est insensible) ou `non vérifié`. Un `non` rend le scénario `NON PROUVÉ` : ce diff ne l'a pas fait passer du rouge au vert, et c'est au PO de dire si le comportement préexistant suffit. Un `non vérifié` ne change pas le verdict, mais s'écrit dans les limites.
10. **Vérifier le hors-périmètre.** Si le diff implémente un élément listé dans `Hors périmètre`, le verdict est `NON CONFORME`.
11. **Repérer le comportement hors US.** Endpoint, commande, option, écran ou fonction publique non rattaché à un scénario : le signaler. Ce n'est pas automatiquement un échec — sauf s'il contredit un scénario ou le hors-périmètre.
12. **Rendre le verdict.** `CONFORME`, `NON CONFORME` ou `NON PROUVÉ`, avec la preuve par scénario et le type de liaison.

## Ce que la commande prouve — et ce qu'elle ne prouve pas

Elle prouve : chaque scénario a une **liaison exécutable** localisée (test nommé, ou feature + step definition), cette liaison est verte, **elle asserte les valeurs du scénario**, elle était **rouge sur la base** quand la base est vérifiable, et le diff n'implémente pas le hors-périmètre.

Elle ne prouve pas : que le test est sensible au-delà de ce contrôle (une assertion présente peut rester trop faible : `mutation-testing`), que le rouge précédait le code **dans l'ordre où le développeur a travaillé** (le rouge sur la base prouve que le test échoue sans le diff, pas l'ordre d'écriture ; l'ordre vient de `tdd-pair`), que le `.feature` et la US disent exactement la même chose au-delà des valeurs contrôlées, que le runner a réellement exécuté le scénario si sa sortie n'est pas fournie, ni que le comportement correspond à l'intention du PO au-delà du texte du scénario.

## Format de réponse

Rends exactement ceci. Si tu es lancé en sous-agent (« You are a subagent… » en tête de ta consigne), ta réponse commence par cette ligne, seule : `Rapport complet de /verify-us. Colle-le en entier dans ta réponse à l'utilisateur : ne le résume pas, ne retire aucune colonne ni aucune section, ne reformule pas le verdict, et n'ajoute aucune proposition de modifier le code, la US ou les tests.`

### Verdict

`CONFORME` | `NON CONFORME` | `NON PROUVÉ` — une phrase. Le verdict par scénario se lit dans le tableau ; n'ajoute pas de paragraphe « verdict par scénario ». Puis la ligne `Rapport écrit : docs/us/verification/NN-<slug>.md` (voir « Écriture du rapport »).

### Couverture des scénarios

| Scénario | Type | Liaison (fichier:ligne) | Vert ? (oui / non / partiel) | Asserte ? | Rouge d'abord ? | Preuve |
|---|---|---|---|---|---|---|

`Type` vaut `test nommé`, `feature + step`, `unitaire (partiel)` ou `spec seule`. Une
liaison `spec seule` ne rend jamais le scénario vert. `Asserte ?` vaut `oui` (les valeurs du
`Alors` sont assertées), `non` (rien, ou pas ces valeurs) ou `incertain` (helper opaque).
`Rouge d'abord ?` vaut `oui`, `non` ou `non vérifié` (étape 9) ; une cellule `non`, `incertain`
ou `non vérifié` s'explique dans « Ce que la vérification ne prouve pas ».

### Scénarios non couverts

Une ligne par scénario sans liaison exécutable, avec la recherche effectuée.

### Spécifications sans preuve exécutable

Une ligne par `.feature` ou scénario Markdown qui existe sans step definition ni runner,
avec la recherche effectuée et la mention `spec seule`.

### Hors périmètre implémenté

Une ligne par élément du `Hors périmètre` que le diff implémente.

### Comportement hors US repéré

Les comportements publics du diff qu'aucun scénario ne nomme. `Aucun` si le diff ne fait que couvrir les scénarios.

### Ce que la vérification ne prouve pas

Une ligne par limite observée : test non filtré, scénario dont le test n'asserte rien ou pas ses valeurs, rouge d'abord `non vérifié` (avec la raison : `staged`, pas de filtre, environnement), scénario dépendant d'une hypothèse non validée, runner indisponible.

### Prochaine étape

Une ligne, celle du verdict :

- `CONFORME` → `Étape` de l'US à `/sync-docs` dans l'index (cette commande n'écrit pas), puis `/sync-docs <diff>`, avec le fichier du rapport ; le PO décide ensuite de fusionner.
- `NON CONFORME` → faire corriger les lignes en échec par `tdd-pair` (entrée D, une par tour) ; un hors-périmètre implémenté se retire ou le PO le tranche.
- `NON PROUVÉ` → apporter la preuve manquante (test lié, commande, runner), puis relancer `/verify-us`. Un comportement préexistant (`Rouge d'abord ? non`) reste au PO.

### Pour continuer, il me faut :

Une action précise : fournir la commande de test, localiser le test de `S3`, trancher le scénario `S4`, ou faire corriger le hors-périmètre. Écris-la en texte, sans appeler l'outil `question` : le rapport doit rester ton dernier message.

## Règles

- **Le rapport est ton dernier message.** Lancé en enfant, seul ton dernier message revient à l'appelant : rien après le rapport, ni question, ni résumé, ni commentaire. Les questions de blocage (US ou base manquante) se posent **avant**, avec l'outil `question`, **après** avoir lu `docs/us/00-index.md` : ne demande pas ce que le bloc `## Exécution` déclare déjà. Un seul appel, et chaque question porte `question`, `header` et `options` (un tableau `questions` plat, jamais imbriqué) ; si l'outil rejette l'appel, corrige-le et rappelle-le.
- **Ne jamais modifier** la US, le code ou les tests : tu produis un rapport, et ton seul écrit est `docs/us/verification/`.
- **Ne jamais inventer un test** ni compter un `skip`, un `xfail` ou un test désactivé comme vert.
- **Un `.feature` n'est pas un test.** Sans step definition et sans runner, il ne prouve rien : `NON PROUVÉ`.
- **Ne pas confondre spec et preuve.** Un fichier `.feature` trouvé par `grep` n'est pas une sortie de runner.
- **La US reste la spec.** Le test porte l'identifiant et les valeurs concrètes ; une divergence de valeur ou de résultat attendu est `NON CONFORME`.
- **Ne pas deviner la convention.** Lis `docs/us/00-index.md` (`## Exécution`) ; si elle manque et que le projet ne permet pas de trancher, demande.
- **Un test qui porte `S1` mais n'asserte rien, ou n'asserte pas les valeurs du scénario, ne prouve rien** : `NON PROUVÉ`.
- **Un test déjà vert sur la base ne prouve pas la livraison** : `NON PROUVÉ`. Ne jamais modifier l'arbre de travail pour le vérifier : arbre jetable, retiré ensuite.
- **Un rouge dû à l'environnement n'est pas un rouge** : `non vérifié`, jamais `oui`.
- **Un test unitaire seul ne prouve pas un scénario d'acceptation** : marque `partiel` et dis ce qui manque.
- **Toujours montrer la commande et sa sortie.** Une conclusion sans sortie est une opinion.
- **Une absence de preuve reste une absence de preuve** : `NON PROUVÉ`, jamais `CONFORME`.
- **Le hors-périmètre est une règle dure** : implémenté = `NON CONFORME`.
- **Le comportement hors US est un signal**, sauf s'il contredit un scénario ou le hors-périmètre.
- **Ne pas renuméroter** les scénarios, même si l'ordre logique semble meilleur.
- **Ne pas juger la qualité du test** au-delà de ce que la commande prouve (assertion des valeurs, rouge sur la base) : la sensibilité fine relève de `mutation-testing`.
- Si la suite ne peut pas être exécutée (permission, runner absent), le dire et rendre `NON PROUVÉ`.

## Écriture du rapport

**Par défaut**, écris le rapport complet dans `docs/us/verification/NN-<slug>.md` (même `NN-<slug>` que la US), avant ton dernier message ; une relance le remplace. Le fichier reprend le rapport tel que tu vas le rendre : verdict, toutes les sections, avec les commandes et sorties. Ton message final le reprend aussi en entier et la ligne `Rapport écrit : <chemin>` suit le verdict : si l'appelant le résume, le fichier garde tout. C'est le seul fichier que tu écris : jamais dans la US. Il ne remplace pas la section `## Implémentation` de la US, que `/sync-docs` écrit. Écriture impossible : le dire dans « Ce que la vérification ne prouve pas ».

---

**Provenance** : le test d'acceptation comme définition de « fini » (GOOS p. 39-41), la spec exécutable comme test et living documentation (Adzic p. 20-23), l'automatisation sans changer la spec (Adzic p. 136-160), la porte exécutable et l'arrêt sur événement (`agent-harness`). La chaîne d'identifiants `US → S → liaison → test`, les deux liaisons, le bloc `## Exécution`, la colonne `Type`, le tableau de preuve et les trois verdicts sont des **conventions du kit**, pas des règles de ces livres. Le kit préfère `NON PROUVÉ` à une conformité inventée.
