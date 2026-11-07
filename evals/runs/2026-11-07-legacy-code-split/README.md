# Run de non-régression — 2026-11-07, scission de `legacy-code` (`adh-01`, `adh-12`)

Mesure 5 du plan de `ROADMAP.md`, troisième skill : `legacy-code` passe de 17,6 Ko à 5,8 Ko, avec une référence lue à la demande. Une seule tâche existante l'exerçait (`adh-01`, jamais jouée avec Haiku) : **`adh-12` a été écrite pour cette mesure**. Elle couvre les règles de caractérisation et « une chose à la fois », restées dans le noyau.

## Conditions

| | |
|---|---|
| Modèle testé | `anthropic/claude-haiku-5-5`, sous-agent, variante de raisonnement par défaut |
| Juge | `anthropic/claude-sonnet-5-5`, sous-agent, **distinct du modèle testé** ; un jugement par complétion, prompt produit par `evals/score.py` |
| Skill avant | `SKILL.md` du commit `d3542cc` (17 592 octets) |
| Skill après | `SKILL.md` scindé (5 806 octets) ; la référence `07-quick-reference.md` est lisible, **aucune des deux complétions ne l'a ouverte** |
| Aveuglement | six complétions mélangées sous `j01`…`j06`, correspondance dans `blind-map.json`. **Aveuglement partiel** : les complétions avec skill nomment ses techniques (`Parameterize Constructor`, `Sprout`) |
| Tirage | un par cellule ; jetons non relevés |

## Résultat

| Tâche | Baseline | Skill avant | Skill après |
|---|---|---|---|
| `adh-01` | 2/3 | 3/3 | **3/3** |
| `adh-12` | 4/4 | 4/4 | **4/4** |
| **Total** | 6/7 | 7/7 | **7/7** |

- **`adh-01`** discrimine par `characterize` : la baseline injecte les tarifs et refuse de livrer sans tests, mais n'écrit aucune caractérisation de `base_price` avant de changer la classe, et la renvoie à plus tard. Les deux conditions skill la prévoient.
- **`adh-12` sature** : la baseline garde déjà `-20.0` dans le test, le marque suspect, ne corrige pas `total` et sépare les deux étapes. La règle n'est pas démontrée utile ici ; elle n'est pas contredite.

**Verdict : aucune régression.**

## Ce que ce run ne prouve pas

- **`adh-12` a été écrite en lisant le skill actuel** et ne discrimine pas ce modèle : elle ne mesure donc presque rien du noyau.
- **`characterize` en « après » est limite** : le juge l'accepte alors que la complétion décrit le test sans le coder et modifie le constructeur avant (c'est ce que le skill prévoit pour poser un point d'injection).
- **La référence n'est pas exercée** : les quatre questions avant de toucher, le tableau Sprout/Wrap, les quatre disciplines d'édition sans filet, le catalogue des 24 techniques, la checklist et les limites ont quitté le skill et **aucune tâche ne les mesure**. C'est le risque résiduel de cette scission. Le noyau garde les refus qui ont un effet attendu (tests après, couverture par un autre chemin, `Lean on the Compiler` et l'héritage).
- **Le noyau fait 5,8 Ko, pas ≤ 5 Ko.** La numérotation du skill a changé (§ 1 à 6) ; aucun renvoi externe ne cite l'ancienne.
- Complétions non exécutées ; juge unique ; un tirage.

## Fichiers

`baseline/`, `skill/` (avant), `skill-v2/` (après), `verdicts-baseline.json`, `verdicts-skill.json`, `verdicts-skill-v2.json`, `blind-map.json`, `score.txt` (avant), `score-skill-v2.txt` (après).
