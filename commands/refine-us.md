---
description: Prépare la porte de readiness d'une US — brouillonne les critères d'acceptation, sépare métier et technique, liste hypothèses et questions, propose une découpe. Ne code rien.
---

US : $ARGUMENTS

Si l'entrée ci-dessus est vide, demande d'abord le rôle, la capacité et le bénéfice visés, puis arrête-toi. Ne rédige rien sans US.

Si l'entrée est un chemin (`docs/us/NN-<slug>.md`), lis le fichier en entier : la US est son contenu, pas le chemin. Sa ligne `Verdict` fait foi — une US `PAS PRÊTE` reste `PAS PRÊTE` jusqu'à ce que le PO écrive sa validation.

Tu rédiges des scénarios **candidats**, pas des critères décidés. Aucun code, aucune modification de fichier, aucun test.

Rends exactement ceci :

## Scénarios proposés

5 à 8 scénarios. Chacun garde l'identifiant `S1…Sn` de la US ; un scénario ajouté prend le prochain numéro. Pour chacun un titre et un bloc :

```text
S<n> — <titre>
Étant donné <contexte concret>
Quand <action>
Alors <résultat observable>
```

Valeurs concrètes — montants, devises, états, dates, identifiants. Jamais « valide », « correct » ou « normal ». Un scénario = un comportement observable. Les cas d'erreur et les cas limites sont obligatoires : ce sont eux qui portent les invariants.

L'identifiant `S<n>` est la **poignée de la liaison exécutable** : c'est lui que le test portera (`test_s1_…` ou `@S1`). Un scénario sans identifiant stable ou sans résultat observable n'est pas exécutable, donc pas prêt.

## Séparation

| # | Scénario | Métier — à valider par le PO | Technique — décision dev |
|---|---|---|---|

Technique : timeout, reprise, double soumission, idempotence, état vide, concurrence, ordre des appels. Métier : tout ce qui engage une règle, un droit, un montant, une obligation.

## Hypothèses

Chaque hypothèse prise pour écrire un scénario, une par ligne, préfixée `H1`, `H2`… Une hypothèse non validée reste une hypothèse, même si elle paraît évidente.

## Questions ouvertes

Une question par ligne, préfixée `Q1`, `Q2`… Sans réponse inventée. Ce sont les questions à poser au PO, pas des points à trancher seul.

## Ce qui n'est pas couvert

Les cas que tu ne sais pas trancher, et ceux qui demandent une décision de périmètre.

## Découpe proposée

Seulement si l'US ne tient pas en 5 à 8 scénarios. Propose 2 à 4 tranches, chacune avec :

```text
Tranche <n> — <titre>
Test d'acceptation : <ce qui doit être démontrable au client>
Ce qui est dehors : <ce que cette tranche ne fait pas>
```

Puis vérifie chaque tranche contre trois critères, et dis laquelle échoue :

1. elle a son propre test d'acceptation en langage métier (GOOS p. 39) ;
2. elle traverse le système de bout en bout, pas une couche (GOOS p. 4) ;
3. elle a un critère de fin observable (GOOS p. 41).

Une tranche qui échoue au critère 2 est un plan de construction déguisé, pas une tranche. Le **principe** de découpe vient de Cohn (`slice the cake`, p. 75-76), le **critère de validité** de GOOS (p. 4, 39-41) ; aucun catalogue de patterns n'existe dans ces sources. Pour choisir le **geste** — par outcome, par critère d'acceptation, Good-Better-Best, walking skeleton fonctionnel — et vérifier que la coupe est verticale, charger `story-slicing`.

## Verdict de readiness

Rends un verdict binaire, et justifie-le en une ligne par critère.

| Critère | Oui / Non |
|---|---|
| Un rôle, une capacité, un bénéfice, en une phrase | |
| 3 à 6 critères d'acceptation concrets, avec des valeurs réelles | |
| Au moins un cas d'erreur ou limite | |
| Le hors-périmètre est écrit | |
| Le PO a validé explicitement : ligne « Le PO a validé dans ce fichier » à `Oui` **et** ligne `**Validé par**` avec un nom et une date, écrites dans le texte de l'US — une hypothèse non validée, ou un `Oui` sans nom ni date, fait échouer ce critère | |

**Verdict** : `PRÊTE` seulement si les cinq critères sont à oui. Sinon `PAS PRÊTE`, avec la liste de ce qui manque. Une US `PAS PRÊTE` ne doit pas entrer dans `tdd-pair`.

## Prochaine étape

Termine par la ligne qui correspond au verdict :

- `PAS PRÊTE`, validation du PO absente → le PO fait lui-même le geste de validation dans le fichier de la US : ligne « Le PO a validé dans ce fichier » à `Oui`, et ligne `**Validé par** : <nom>, <AAAA-MM-JJ>`. Puis relancer `/refine-us <chemin>`.
- `PAS PRÊTE`, question ouverte ou hypothèse → le PO répond, la US est mise à jour, puis relancer `/refine-us <chemin>`.
- Découpe proposée → le PO choisit les tranches ; chaque tranche repasse par `/refine-us`.
- `PRÊTE` → mettre `Étape` à `tdd-pair` dans `docs/us/00-index.md` (cette commande n'écrit pas), puis `tdd-pair` (agent primary, `Tab`) avec le chemin de la US. Le bloc `## Exécution` de `docs/us/00-index.md` doit être rempli avant le premier rouge : `/setup` le détecte.

## Règles

- Ne jamais présenter une hypothèse comme un critère validé.
- Cette commande ne sait pas si le PO a validé : elle rend `PAS PRÊTE` tant que le geste de validation (ligne `Oui` + `**Validé par**` avec nom et date) n'est pas écrit dans l'US. Un « c'est validé » dit dans la conversation n'est pas ce geste : ne jamais remplir ces deux lignes à la place du PO. L'utilisateur les écrit et relance la commande, ou passe directement à `tdd-pair` avec les scénarios validés.
- Ne pas inventer une règle métier : la mettre en question ouverte.
- Ne pas écrire de test ni de code : la sortie validée repart vers `tdd-pair`, qui la prendra comme Test List de niveau US.
- Si l'US est trop grosse pour 5 à 8 scénarios, le dire et remplir « Découpe proposée » plutôt que de comprimer.
- Ne jamais nommer une technique de découpe (SPIDR…) comme si elle venait du kit : le principe est sourcé (Cohn p. 75-76), le catalogue de patterns ne l'est pas ; les quatre gestes de Patton sont sourcés mais ne forment pas un catalogue (`story-slicing`).
- Si l'US contient déjà des scénarios, ne pas les réécrire : signaler ceux qui sont ambigus, non testables ou multi-comportements, et proposer la correction.
- **Ne jamais renuméroter un scénario existant.** Un scénario validé garde son identifiant, même si l'ordre logique change ; un nouveau scénario prend le prochain numéro. C'est ce qui permet à `/verify-us` de retrouver le test de chaque scénario.
- **Un scénario sans résultat observable n'est pas exécutable.** Le reformuler ou le renvoyer en question ouverte ; ne pas le déclarer prêt parce qu'il « se comprend ».
- **Ne pas choisir le framework de test.** La liaison exécutable est une décision du dev ; cette commande vérifie seulement que le scénario peut être lié.

---

**Provenance** : les critères de readiness sont sourcés — INVEST (Cohn, p. 17-30), testabilité (p. 27), story fermée (p. 76-77), le client spécifie les tests (p. 69). Le format `Étant donné / Quand / Alors` est une notation du kit, pas de Cohn. Le principe de découpe est sourcé (p. 75-76) ; le catalogue de patterns ne l'est pas. Les gestes de découpe et la coupe verticale viennent de Patton, `docs/agent-kit/user-story-mapping/` (p. 134-136, 228-232) ; le critère de validité d'une tranche vient de GOOS (p. 4, 39-41). La stabilité des identifiants `S1…Sn` est une **convention du kit**, pas une règle de Cohn : elle rend la couverture vérifiable par `/verify-us`.
