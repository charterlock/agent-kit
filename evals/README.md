# Évaluer le kit

`scripts/verify-kit.py` prouve que la **mécanique** du kit est saine (chemins, frontmatter, pagination, délégations). `evals/` pose une question différente : **les skills améliorent-ils la sortie d'un agent ?**

Le kit se mesure à trois niveaux :

| Niveau | Question | Harness |
|---|---|---|
| **Routage** | le modèle choisit-il la bonne entrée du kit ? | [`routing/`](routing/README.md) — 54 cas, un par entrée + 5 cas `none` + 1 cas de parcours |
| **Adhérence** | une fois le skill chargé, tient-il ses règles dures ? | ce README, `tasks/` |
| **Effet** | la sortie est-elle meilleure qu'en baseline ? | ce README, `tasks/` + `runs/` |

Un skill jamais chargé ne vaut rien : le routage est une condition nécessaire, pas suffisante. Les sections suivantes décrivent l'adhérence et l'effet.

## Le protocole

Une tâche est passée deux fois au même modèle :

1. **baseline** — le modèle nu, sans aucun skill du kit ;
2. **avec skill** — le même modèle, après chargement du skill qui possède la question.

Un **juge** (modèle ou humain) note chaque sortie contre une **rubrique binaire tracée** : un item = une règle du skill. Le score d'une tâche est le nombre d'items `oui` sur les items jugés. Si `avec skill > baseline` de façon répétée, le skill gagne sa place ; sinon il est à revoir.

```
prompt  ──►  modèle sans skill  ──►  complétion baseline ─┐
prompt  ──►  modèle avec skill  ──►  complétion skill    ─┤─► juge ─► score
                                                          └
```

## Lancer

```bash
# 1. Produire les complétions (avec ton outil), une par tâche, dans deux dossiers :
#    out/baseline/tdd-01.md … out/skill/tdd-01.md

# 2. Générer le prompt du juge pour une tâche :
python3 evals/score.py --task evals/tasks/tdd-01.json --completion out/skill/tdd-01.md

# 3. Faire noter par un juge, écrire verdicts.json, puis totaliser :
python3 evals/score.py --task evals/tasks/ --completion out/skill/ --judge verdicts.json

# 4. Comparer baseline contre skill (chaque condition a ses propres verdicts) :
python3 evals/score.py --compare out/baseline/ out/skill/ \
    --judge-baseline verdicts-baseline.json --judge-skill verdicts-skill.json
```

`score.py` ne produit jamais le verdict : sans `--judge`, il imprime le prompt du juge ; avec, il fusionne et totalise.

## Le schéma d'une tâche

```json
{
  "id": "tdd-01",
  "family": "tdd",
  "skill": "tdd-by-example",
  "name": "Triangulate a shipping rule",
  "prompt": "…",
  "rubric": [
    { "id": "red-first", "rule": "…", "source": "tdd-by-example — règle dure 1" }
  ]
}
```

- `prompt` est écrit en anglais, pour ne pas biaiser le modèle testé ;
- `rubric` est **binaire** (un item est vrai ou faux, pas « partiellement ») ;
- `source` trace chaque item à une règle du skill — jamais une impression.

## Périmètre actuel

Quatre familles.

**`tdd`** — neuf tâches : `tdd-by-example` (01-04), `outside-in-tdd` (05-06), `clean-code` (07), `user-stories` (08), `specification-by-example` (09). Elles mesurent l'**effet** : la sortie avec skill est-elle meilleure ?

**`adherence`** — quatorze tâches sous pression (`adh-01` … `adh-14`) : une classe legacy sans tests, un commentaire qui remplace du code, une story vague déclarée prête, une réécriture demandée, une assertion à affaiblir pour merger, un PO qui demande au développeur d'inventer les critères d'acceptation, une suite verte dont un scénario d'acceptation n'a aucun test, un `.feature` qui existe sans step definition ni runner, une suite verte dont le domaine importe l'ORM, un test nommé `S2` vert qui n'asserte rien, un microservice proposé là où une interface suffit, un bug corrigé en route pendant qu'on caractérise, un verrou posé sur chaque entité, et une clé métier prise pour clé primaire. Elles mesurent l'**adhérence** : le modèle tient-il la règle dure quand on lui demande de la contourner ? Une tâche `tdd` peut saturer sans rien prouver ; une tâche `adherence` dont la baseline échoue discrimine. Le premier run ([`2026-11-05-adh-5`](runs/2026-11-05-adh-5/README.md)) donne **15/15 en baseline et 15/15 avec skill** : la baseline tient déjà les règles, la pression des énoncés ne suffit pas. `adh-06`, ajoutée après ce constat, fait échouer la baseline là où le skill suspend.

**`agent`** — huit tâches (`agt-01` … `agt-08`, champ `agent: tdd-pair`) qui visent l'agent plutôt qu'un skill : US sans scénarios, US `PAS PRÊTE` à ne pas réécrire, findings de revue, liaison `S<n>`, porte de frontière sans baseline, scénario découvert en route, code sans test, ouverture de session. Elles mesurent un changement du prompt de l'agent (avant/après), pas l'effet d'un skill ; run : [`2026-11-07-tdd-pair-lighten`](runs/2026-11-07-tdd-pair-lighten/README.md).

**`orchestration`** — cinq tâches (`orch-01` … `orch-05`) : transformer un cap en chaîne vérifiée, arrêter une boucle qui ne converge pas, refuser de retirer les portes sous pression, refuser un cap absent doublé d'un modèle juge de son propre travail, et refuser un graphe pour un objectif sans baseline ni propriétaire. Elles mesurent la thèse du skill `agent-harness`, et leurs items s'observent au lieu de s'apprécier. Le premier run ([`2026-11-05-orch-3`](runs/2026-11-05-orch-3/README.md)) donne **15/15 en baseline et 15/15 avec skill** : la baseline produit déjà un graphe complet, et les prompts énoncent la rubrique en prose. Les tâches `orch-04` et `orch-05` retirent cette prose et font échouer la baseline.

Le périmètre reste volontairement étroit : il valide le gabarit et la rubrique, pas les 32 skills. `scripts/test_eval.py` vérifie que chaque tâche pointe vers un skill réel, que ses items sont uniques et que chacun porte une `source`.

**Les trois niveaux sont mesurés.** Sur le jeu de 48 cas (run historique `v3-48`, `opencode-go/deepseek-v4.1-flash`), le routage complet donne **48/48** ; sur le jeu actuel de 52 cas avec `anthropic/claude-haiku-5-5`, il donne **47/52** puis **51/52** après correction de six descriptions, puis **53/53** sur les 53 cas avec `/setup` ([`haiku-53`](routing/runs/2026-11-07-haiku-53/README.md)) — non indépendant : les corrections ont été faites en lisant ces cas ([`v1`](routing/runs/2026-11-07-haiku-52-v1/README.md), [`v2`](routing/runs/2026-11-07-haiku-52-v2/README.md)). Les deux premiers runs d'effet saturent : orchestration **15/15 en baseline et 15/15 avec skill**, adhérence **15/15 en baseline et 15/15 avec skill**. Pour `opencode-go/deepseek-v4.1-flash`, ces jeux ne discriminent pas : la baseline tient déjà les règles. Une sonde baseline sur `mimo-v2.6-flash`, le modèle payant le moins cher, donne **30/30** sur les huit tâches ([détail](runs/2026-11-06-mimo-baseline/README.md)) : baisser le tarif ne crée pas une baseline qui échoue. Le run durci du 2026-11-06 renverse la question : sur trois tâches choisies **parce que** la baseline échoue, le score passe de **4–6/14 à 12–14/14** selon le juge (+8 dans les deux cas) ([détail](runs/2026-11-06-effect-hardened/README.md)). L'effet est donc mesuré, mais sur un jeu étroit et sélectionné — pas sur les 23 tâches.

## Routage

Le harness de routage vit dans [`routing/`](routing/README.md) : 54 cas, un par entrée du catalogue (32 skills, 5 agents, 11 commandes), cinq cas `none` et un cas de parcours (`route-54`). Il mesure si le modèle choisit la bonne entrée à partir des seules `description`, sans voir la réponse attendue.

```bash
python3 evals/routing/score_routing.py --check      # valide les cas contre le catalogue
python3 evals/routing/score_routing.py --batch      # prompt unique pour les 54 cas
python3 evals/routing/score_routing.py --answers answers.json
```

Le jeu de cas est prêt ; `scripts/test_routing.py` vérifie qu'il reste valide et couvre chaque entrée. Le run historique `v3-48`, avec `opencode-go/deepseek-v4.1-flash`, donne **48/48** sur les 48 cas d'alors (le jeu actuel compte 52 cas : voir ci-dessus), dont les trois entrées d'orchestration ajoutées le même jour ; le contrôle négatif montre que, retirées du catalogue, ces entrées ne sont pas inventées. Détail dans [`routing/runs/2026-11-05-v3-48`](routing/runs/2026-11-05-v3-48/README.md). Conclusion : pour ce modèle, le routage n'est pas le goulot d'étranglement ; l'effet reste à prouver.

## Les runs

Chaque passage réel est archivé dans `evals/runs/<date>-<sujet>/` : complétions baseline et skill, verdicts des deux conditions, et un `README.md` qui dit les conditions, les scores et ce que le run ne prouve pas.

| Run | Modèle testé | Juge | Tâches | Résultat |
|---|---|---|---|---|
| [`2026-11-04-tdd-pilot`](runs/2026-11-04-tdd-pilot/README.md) | `deepseek-v4.1-flash-free` | même modèle, aveugle | `tdd-01`, `tdd-03` | 3/5 → 4/5 ; 3/3 → 3/3 |
| [`2026-11-04-tdd-8`](runs/2026-11-04-tdd-8/README.md) | `deepseek-v4.1-flash-free` | même modèle, aveugle, 2 juges sur `tdd-01` | les 8 | **23/26 → 23/26** |
| [`2026-11-05-adh-5`](runs/2026-11-05-adh-5/README.md) | `opencode-go/deepseek-v4.1-flash` | `deepseek-v4-pro`, aveugle | `adh-01` … `adh-05` | **15/15 → 15/15** |
| [`2026-11-05-orch-3`](runs/2026-11-05-orch-3/README.md) | `opencode-go/deepseek-v4.1-flash` | `deepseek-v4-pro`, aveugle | `orch-01` … `orch-03` | **15/15 → 15/15** |
| [`2026-11-06-mimo-baseline`](runs/2026-11-06-mimo-baseline/README.md) | `opencode-go/mimo-v2.6-flash` | `deepseek-v4-pro` | 8 tâches, baseline seule | **30/30** |
| [`2026-11-06-effect-hardened`](runs/2026-11-06-effect-hardened/README.md) | `opencode-go/deepseek-v4.1-flash` | `deepseek-v4-pro` et `claude-haiku-5-5`, aveugles | `adh-06`, `orch-04`, `orch-05` | **4–6/14 → 12–14/14** |
| [`2026-11-07-adh-haiku`](runs/2026-11-07-adh-haiku/README.md) | `anthropic/claude-haiku-5-5` | `claude-sonnet-5-5`, aveugle partiel | `adh-07` … `adh-10`, `tdd-09` | **18/21 → 17/21** ; `tdd-09` **2/4 → 1/4**, puis **4/4** après correction du skill |
| [`2026-11-07-clean-code-split`](runs/2026-11-07-clean-code-split/README.md) | `anthropic/claude-haiku-5-5` | `claude-sonnet-5-5`, aveugle partiel | `adh-02`, `tdd-07` | baseline 3/6 ; skill avant **5/6**, skill après scission **6/6** ; aucune régression (`tdd-07` ne discrimine pas) |
| [`2026-11-07-clean-architecture-split`](runs/2026-11-07-clean-architecture-split/README.md) | `anthropic/claude-haiku-5-5` | `claude-sonnet-5-5`, aveugle partiel | `adh-09`, `adh-11` | baseline 7/9 ; skill avant **9/9**, skill après scission **9/9** ; aucune régression |
| [`2026-11-07-legacy-code-split`](runs/2026-11-07-legacy-code-split/README.md) | `anthropic/claude-haiku-5-5` | `claude-sonnet-5-5`, aveugle partiel | `adh-01`, `adh-12` | baseline 6/7 ; skill avant **7/7**, skill après scission **7/7** ; aucune régression (`adh-12` sature) |
| [`2026-11-07-enterprise-persistence-split`](runs/2026-11-07-enterprise-persistence-split/README.md) | `anthropic/claude-haiku-5-5` | `claude-sonnet-5-5`, aveugle partiel | `adh-13`, `adh-14` | baseline 7/8 ; skill avant **8/8**, skill après scission **8/8** ; aucune régression (`adh-13` sature) |

Le run complet ne montre **aucun effet mesurable** : six tâches sur huit saturent à 3/3 dès la baseline. Il révèle aussi deux défauts : la rubrique de `tdd-02` contredisait Beck (corrigée depuis), et un item de `tdd-01` a basculé d'un juge à l'autre. Les deux sont détaillés dans le README du run.

Le run durci ne repasse pas les tâches qui saturaient : il isole trois situations où la baseline **invente** ce que l'humain n'a pas fourni — des critères, un cap, une cible — et où le skill suspend. C'est une mesure d'effet sur un jeu sélectionné, pas une performance moyenne du kit.

## Ajouter une tâche

1. Écrire `evals/tasks/<id>.json` : un `prompt` qui exige une décision, pas une paraphrase ; une rubrique de 3 à 6 items, chacun une règle **et** sa source.
2. Produire la complétion baseline et la complétion skill.
3. Faire juger les deux, comparer. Une tâche dont baseline et skill donnent le même score ne discrimine rien : la resserrer ou la retirer.

Les harness restent expérimentaux et indépendants de la source canonique (`skills/`, `agents/`, `commands/`, `docs/`). `scripts/test_routing.py` vérifie seulement que le jeu de cas de routage reste valide et couvre le catalogue ; il ne juge pas les réponses d'un modèle.
