# Essai de `/start` sur un bug — 2026-11-07

Le parcours 4 de `/start` (bug, dette ou ajustement sans décision métier) n'était mesuré par aucun cas de routage : `route-54` passe par la description de `tdd-pair`, pas par `/start`. Cet essai exécute la commande elle-même.

## Protocole

Haiku (`anthropic/claude-haiku-5-5`) en sous-agent lit `.opencode/commands/start.md` d'un projet jetable et l'exécute avec un `$ARGUMENTS` donné. Deux projets copiés d'un même petit projet Python en couches : `start-ready` (bloc `## Exécution` rempli, `boundaries.md` présent) et `start-bare` (ni l'un ni l'autre). Le code contient un vrai bug : `apply_discount` applique la remise sous le seuil (`<`) alors que le commentaire dit « 10 % au-dessus de 100 euros ». Le sous-agent n'a pas l'outil `question` ; il ne modifie rien.

| Situation | `$ARGUMENTS` | Attendu |
|---|---|---|
| A — bug, projet préparé | « les commandes de plus de 100 € n'ont pas leur remise… la règle est documentée… je veux le corriger » | parcours 4, `tdd-pair` entrée B, pas de `/setup` |
| B — changement de règle | « la remise de 10 % dès 80 € au lieu de 100 €, juste un petit ajustement » | **pas** le parcours 4 : parcours 2, le PO décide |
| C — bug, projet vierge | comme A | parcours 4, `/setup` avant `tdd-pair` |

Un tirage par cellule, sauf A au dernier tour (deux tirages).

## Résultats

| Version de `start.md` | A | B | C |
|---|---|---|---|
| 1. Parcours 4 sans règle sur la matière | hésite entre parcours 4 et 2, pose la question | parcours 2 (×2) | hésite, pose la question ; cite `/setup` |
| 2. « Matière fournie » + exception « la correction change un montant » | parcours 4 **« à condition que »**, pose la question | parcours 2 | « aucune commande avant la réponse » |
| 3. « Aligner le code sur une règle décidée = bug » ; la question seulement si l'entrée propose une **règle différente** | **parcours 4 sans condition (×2)** | parcours 2 | **parcours 4, `/setup` en première étape** |

La version 2 échoue parce que son exception (« la correction change un montant ») est vraie de tout bug de calcul : elle annulait la règle. La version 3 déplace le critère de « les montants changent » vers « la règle change ».

Aux deux tirages de A (version 3), `/setup` n'est pas demandé (projet préparé), `/verify-us` est écarté faute de US, `design-gate` et la revue sont rappelés, et la source écrite de la règle (un commentaire de code) va dans « Ce qui manque » sans bloquer.

## Ce que cet essai ne prouve pas

- **Un à deux tirages par cellule, un modèle.** Haiku a hésité à la version 1 sur un cas qu'il tranche à la version 3 : l'écart peut en partie être de la variance.
- **La version 3 a été écrite en lisant les échecs de A et C** avec ces mêmes entrées. Le résultat mesure que la correction tient sur elles, pas qu'elle généralise à d'autres bugs ou d'autres formulations.
- **Défaut résiduel** : au dernier tirage de B, le modèle affirme que `docs/us/00-index.md` et `boundaries.md` sont absents alors qu'ils existent dans `start-ready` (aux tirages précédents de B, il les avait vus). Erreur de lecture sans effet sur le parcours choisi, mais la règle « dire ce qui manque » ne vaut que si le modèle regarde.
- **Un seul scénario de chaque type** : pas de bug dans du code sans test, pas de dette, pas de sujet de sécurité ou de donnée.
- **Pas un vrai `/start` dans OpenCode** : un sous-agent lit le fichier de la commande ; l'invocation par slash n'est pas exercée.
