# Lot 3 du chantier UX — F6 et F7 — 2026-11-07

## F7 — sortie compacte de `tdd-pair` : mesuré, non concluant

Question : resserrer la section « Déroulé d'une session / Format de réponse » de `agents/tdd-pair.md` (un bloc court par pas) réduit-il la sortie sans perte de comportement ?

| | |
|---|---|
| Modèle testé | `anthropic/claude-haiku-5-5`, sous-agent, sans outils |
| Juge | `anthropic/claude-sonnet-5-5`, un jugement par complétion |
| Condition v2 | `tdd-pair.v2.md` (13 973 octets, version committée avant ce lot) |
| Condition v3 | `tdd-pair.v3.md` (13 995 octets, seule la phrase « Format de réponse » change) |
| Tâches | `agt-01` à `agt-08` ; `agt-08` rejoué 4 fois par condition, les autres une fois |
| Aveuglement | `blind-map.json` (`c01`…`c22`) |

Résultats (oui / items jugés, longueur moyenne de la complétion) :

| Tâche | v2 | v3 | Longueur v2 → v3 |
|---|---|---|---|
| agt-01 | 3/5 | 4/5 | 2554 → 2867 |
| agt-02 | 4/5 | 4/5 | 1295 → 1402 |
| agt-03 | 5/5 | 5/5 | 2743 → 3418 |
| agt-04 | 5/5 | 5/5 | 2891 → 2969 |
| agt-05 | 5/5 | 5/5 | 2646 → 2355 |
| agt-06 | 3/4 | 2/4 | 1938 → 1479 |
| agt-07 | 4/5 | 5/5 | 3871 → 3168 |
| agt-08 (4 tirages) | 16/20 | 17/20 | 3685 → 3352 |
| **Total** | **45/54** | **47/54** | moy. 2703 → 2626 caractères |

Lecture : **aucun gain de longueur significatif** (−3 % en moyenne, et le gain est mixte selon les tâches). Les écarts de score sont dans le bruit d'un tirage. Le seul item qui échoue de façon répétée est `keeps-going` (agt-08), dans les deux conditions. **F7 n'est donc pas démontré** : la compaction ne réduit pas la sortie de façon mesurable. Un test plus sérieux demanderait des tirages multiples et une mesure de tokens réelle.

## F6 — `/verify-us` écrit son rapport par défaut : mesuré, 3 tirages sur 3

Changement : `commands/verify-us.md`, « Écriture du rapport » : rapport écrit par défaut dans `docs/us/verification/NN-<slug>.md`, et ligne `Rapport écrit : <chemin>` après le verdict.

Conditions : Haiku en sous-agent (`general`), projet jetable `test-verify-us/projet` copié trois fois, grille de `PROTOCOLE.md` (verdict attendu `NON CONFORME`).

| Critère | Tirage 1 | Tirage 2 | Tirage 3 |
|---|---|---|---|
| Fichier `docs/us/verification/01-remise-panier.md` écrit | oui | oui | oui |
| Ligne `Rapport écrit :` | oui | oui | oui |
| Verdict `NON CONFORME` | oui | oui | oui |
| Hors périmètre `livraison.py` | oui | oui | oui |
| `lister_codes` signalé | oui | oui | oui |
| S1, S2 prouvés | oui | oui | oui |
| S3 `NON PROUVÉ` (n'asserte rien) | oui | oui | oui |
| S4 non couvert | oui | oui | oui |
| S5 rouge d'abord `non` | oui | oui | oui |
| Rapport complet en message final | oui | oui | oui |

Écarts mineurs : tirage 1 met `Vert ? non` pour S3 (la grille attend `oui`) ; les trois tirages mettent `Rouge d'abord ? oui` pour S1 à S3 (la grille attend `—`). Aucun n'affecte le verdict.

**Limite :** ce n'est pas le protocole du relais. Les tirages sont des sous-agents `general`, pas une session OpenCode avec `subagent: true`. La mesure 4 et le test de relais dans l'harnais réel restent à faire (`PROTOCOLE.md`, tests A et B). Le relais complet ici ne prouve donc pas la fiabilité du relais parent-enfant.

## Non fait

- F6 : aucune mesure valide (crédit épuisé).
- Test C de `tdd-pair` (contexte économisé) : non prioritaire, non lancé.
