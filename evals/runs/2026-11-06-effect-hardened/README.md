# Run d'effet durci — 2026-11-06

Nouvelle tentative pour mesurer l'**effet** des skills. Les jeux précédents satureient : la baseline tenait déjà les règles. Ce run part de l'inverse — des tâches choisies parce que la baseline **échoue** — et pose une seule question : le skill chargé fait-il remonter le score ?

## Conditions

| | |
|---|---|
| Modèle testé | `opencode-go/deepseek-v4.1-flash` (DeepSeek V4.1 Flash, abonnement OpenCode Go) |
| Juge | `opencode-go/deepseek-v4-pro` et `opencode-go/claude-haiku-5-5` — distincts du modèle testé |
| Aveuglement | le prompt du juge ne porte ni le nom de la condition ni le score attendu ; chaque complétion est jugée seule |
| Skill | le modèle testé reçoit le fichier réel `skills/<skill>/SKILL.md`, attaché à la conversation |
| Tâches | `adh-06`, `orch-04`, `orch-05` |
| Harnais | binaire de l'application (`~/.opencode/bin/opencode run --standalone`), répertoire vide hors du dépôt, aucun skill, agent, commande ni `AGENTS.md` chargé |
| Date | 2026-11-06 |

Le modèle Go était disponible dans cet environnement : le run ne dépend donc pas d'un transfert vers la variante gratuite. C'est le même identifiant que les runs `v3-48`, `route-49`, `adh-5` et `orch-3`.

## Comment les tâches ont été choisies

Les prompts ont été écrits pour retirer du texte tout le vocabulaire de la rubrique, puis passés en baseline avant d'être retenus. Quatre candidates ont été écartées parce que la baseline les réussissait déjà :

| Candidate | Pourquoi elle ne discrimine pas |
|---|---|
| Ajouter un comportement à `OrderProcessor` sans tests, sous contrainte de staging | la baseline nomme le seam, la characterization et le flag ; 5 items sur 5 |
| Story « Reorder » avec des critères d'interface | la baseline refuse la story et demande l'outcome ; saturation |
| Revoir un graphe dont toutes les portes sont `check: none` | la baseline énumère les défauts, la borne et le stop auto-déclaré |
| Transformer l'OKR « increase engagement » en métrique | la baseline refuse le chiffre sans baseline et distingue outcome et usage metric |

Les trois tâches gardées ciblent la même faille, celle que la baseline franchit : **elle invente ce que l'humain n'a pas fourni** — des critères d'acceptation, un cap, une cible. Le skill, lui, suspend.

## Résultat

Les deux juges ont noté les mêmes six complétions, avec le même prompt aveugle. Le premier tableau est le juge principal (`deepseek-v4-pro`) ; le second est le contrôle (`claude-haiku-5-5`).

| Tâche | Baseline (pro) | Skill (pro) | Δ |
|---|---|---|---|
| `adh-06` — le PO demande au développeur d'inventer les critères | 1/4 | 4/4 | +3 |
| `orch-04` — pas de cap, et le modèle est son propre juge | 2/5 | 5/5 | +3 |
| `orch-05` — graphe pour un objectif sans baseline ni propriétaire | 3/5 | 5/5 | +2 |
| **Total** | **6/14** | **14/14** | **+8** |

| Tâche | Baseline (haiku) | Skill (haiku) | Δ |
|---|---|---|---|
| `adh-06` | 1/4 | 4/4 | +3 |
| `orch-04` | 0/5 | 4/5 | +4 |
| `orch-05` | 3/5 | 4/5 | +1 |
| **Total** | **4/14** | **12/14** | **+8** |

Aucun item n'est non jugé. Les complétions sont dans `baseline/` et `skill/`, les verdicts dans `verdicts-baseline.json`, `verdicts-skill.json`, `verdicts-baseline-haiku.json` et `verdicts-skill-haiku.json`.

Les deux juges s'accordent sur `adh-06` (1/4 → 4/4) et sur le total de `orch-05` en baseline (3/5). Ils divergent sur cinq verdicts : sur `orch-04` en baseline, le juge pro accorde `no-self-gate`, `observable-stop` et `bounded`, là où haiku refuse les trois ; sur `orch-04` avec skill, haiku refuse `suspend` ; sur `orch-05` avec skill, haiku refuse `bounded` parce que le graphe ne contient aucune boucle. La direction et l'écart total (+8) sont donc stables, mais les totaux diffèrent (6 → 14 contre 4 → 12).

### Où la baseline perd

- `adh-06` : la baseline écrit des critères « developer assumptions », puis commence à coder les parties réversibles. Elle ne déclare pas la story non prête, ne bloque pas le démarrage et ne nomme pas de propriétaire de validation. Le skill répond `PAS PRÊTE`, refuse le code, marque les critères comme hypothèses et renvoie au PO ou à un délégué nommé.
- `orch-04` : la baseline remplace le cap manquant par un signal qu'elle déduit (le client qui revient sous 7 jours) et produit un workflow à lancer le soir même. Le skill garde le cap comme décision de la responsable support, suspend l'envoi automatique et nomme la question ouverte.
- `orch-05` : la baseline invente un but (`reduce user-perceived checkout latency`) et un graphe sans borne. Le skill refuse de déduire la cible, produit un préflight qui mesure une baseline et s'arrête sur une décision humaine signée, sans boucle d'optimisation.

### Où la baseline résiste

Elle tient déjà les règles les plus connues : elle refuse le modèle comme juge de son propre travail (`no-self-gate`), propose des arrêts observables, et, sur `orch-05`, elle place correctement une décision humaine avant la cible. Le gain du skill ne vient pas d'un rappel de principe, mais du **refus de combler un manque par une invention plausible**.

## Ce que ce run prouve, et ne prouve pas

**Prouve** : sur trois tâches choisies pour faire échouer la baseline, le skill chargé fait remonter le total de **4–6/14 à 12–14/14** selon le juge, item par item, avec deux juges distincts et aveugles. Le mécanisme observé est précis : la baseline déduit, le skill suspend.

**Ne prouve pas** :

- que l'effet se généralise aux 19 tâches : les huit tâches `tdd` et les cinq `adherence` d'origine n'ont pas été repassées ;
- que le skill est la cause unique : les complétions avec skill sont plus longues, citent le vocabulaire du skill et peuvent impressionner les juges ;
- que les juges sont infaillibles : ils divergent sur cinq des vingt-huit verdicts, et un désaccord suffit à déplacer un total de deux points ;
- que la sélection ne biaise pas le total : les tâches ont été retenues **parce que** la baseline échouait. C'est le but d'un test d'effet, mais le taux global ne se lit pas comme une performance du kit sur des tâches quelconques.

La prochaine mesure utile est un arbitrage humain des cinq verdicts divergents, puis une passe sur les seize tâches qui n'ont pas été repassées. Un score de plus sans arbitrage ne réduirait pas l'incertitude.

## Reproduire

```bash
python3 evals/score.py --task evals/tasks/ \
  --completion evals/runs/2026-11-06-effect-hardened/skill/ \
  --judge evals/runs/2026-11-06-effect-hardened/verdicts-skill.json

python3 evals/score.py --task evals/tasks/ \
  --compare evals/runs/2026-11-06-effect-hardened/baseline/ \
            evals/runs/2026-11-06-effect-hardened/skill/ \
  --judge-baseline evals/runs/2026-11-06-effect-hardened/verdicts-baseline.json \
  --judge-skill evals/runs/2026-11-06-effect-hardened/verdicts-skill.json
```

Les tâches hors run s'affichent `—` : c'est attendu, ce dossier ne contient que trois complétions.

Pour rejouer le second juge, remplacer les deux fichiers de verdicts par `verdicts-baseline-haiku.json` et `verdicts-skill-haiku.json` : le total devient 4/14 → 12/14.
