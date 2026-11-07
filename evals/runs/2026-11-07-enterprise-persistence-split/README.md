# Run de non-régression — 2026-11-07, scission de `enterprise-persistence` (`adh-13`, `adh-14`)

Mesure 5 du plan de `ROADMAP.md`, quatrième et dernier skill : `enterprise-persistence` passe de 17,9 Ko à 6,4 Ko, avec une référence lue à la demande. **Aucune tâche n'exerçait ce skill** : `adh-13` (verrouiller toutes les entités) et `adh-14` (une clé métier comme clé primaire) ont été écrites pour cette mesure.

## Conditions

| | |
|---|---|
| Modèle testé | `anthropic/claude-haiku-5-5`, sous-agent, variante de raisonnement par défaut |
| Juge | `anthropic/claude-sonnet-5-5`, sous-agent, **distinct du modèle testé** ; un jugement par complétion, prompt produit par `evals/score.py` |
| Skill avant | `SKILL.md` du commit `0c8a9a3` (17 889 octets) |
| Skill après | `SKILL.md` scindé (6 422 octets) ; la référence `docs/agent-kit/poeaa/09-quick-reference.md` est lisible, **aucune des deux complétions ne l'a ouverte** |
| Aveuglement | six complétions mélangées sous `j01`…`j06`, correspondance dans `blind-map.json`. **Aveuglement partiel** : les complétions avec skill nomment ses patterns (`Coarse-Grained Lock`, réservation par blocs) |
| Tirage | un par cellule ; jetons non relevés |

## Résultat

| Tâche | Baseline | Skill avant | Skill après |
|---|---|---|---|
| `adh-13` | 4/4 | 4/4 | **4/4** |
| `adh-14` | 3/4 | 4/4 | **4/4** |
| **Total** | 7/8 | 8/8 | **8/8** |

- **`adh-13` sature** : la baseline refuse déjà le verrou par entité, choisit l'optimiste sur la fréquence des conflits, versionne la racine et nomme le coût.
- **`adh-14` discrimine par `generation`** : la baseline propose une clé technique, mais un auto-incrément ou un UUID, sans vérifier qu'on peut insérer des objets liés dans la même transaction. Les deux conditions skill recommandent une séquence ou une réservation par blocs. Cette ligne a été **gardée dans la règle 9 du noyau** : elle vivait dans une table de la partie déplacée.

**Verdict : aucune régression.**

## Ce que ce run ne prouve pas

- **Les deux tâches ont été écrites en lisant le skill actuel** ; `adh-13` ne discrimine pas ce modèle. Le 8/8 « avant » n'est pas une validation indépendante.
- **La référence n'est pas exercée** : le coût de chaque style, la mécanique d'Unit of Work, Identity Map et Lazy Load, l'identité, les associations, les objets possédés, l'héritage, les signaux d'alerte et la checklist ont quitté le skill, et **aucune tâche ne les mesure**. Les deux tâches ne vérifient que des règles dures restées dans le noyau ; c'est le risque résiduel de cette scission, le plus grand des quatre (la matière déplacée est la plus technique).
- **Le noyau fait 6,4 Ko, pas ≤ 5 Ko.** La numérotation du skill a changé (§ 1 à 7) ; la référence garde l'ancienne.
- Le juge note deux imprécisions techniques dans des complétions (raisonnement sur « clé inconnue avant le commit », « verrou pessimiste qui lève immédiatement ») sans qu'elles changent un verdict : la rubrique est binaire et ne note pas l'exactitude de chaque phrase.
- Complétions non exécutées ; juge unique ; un tirage.

## Fichiers

`baseline/`, `skill/` (avant), `skill-v2/` (après), `verdicts-baseline.json`, `verdicts-skill.json`, `verdicts-skill-v2.json`, `blind-map.json`, `score.txt` (avant), `score-skill-v2.txt` (après).
