# Run de non-régression — 2026-11-07, scission de `clean-architecture` (`adh-09`, `adh-11`)

Mesure 5 du plan de `ROADMAP.md`, deuxième skill après `clean-code` : `clean-architecture` passe de 16,5 Ko à 6,2 Ko, avec une référence lue à la demande. Une seule tâche existante l'exerçait (`adh-09`, qui ne touche que le § 10) : **`adh-11` a été écrite pour cette mesure** et couvre l'arbre de décision et le coût d'une frontière, donc ce qui est resté dans le noyau.

## Conditions

| | |
|---|---|
| Modèle testé | `anthropic/claude-haiku-5-5`, sous-agent, variante de raisonnement par défaut |
| Juge | `anthropic/claude-sonnet-5-5`, sous-agent, **distinct du modèle testé** ; un jugement par complétion, prompt produit par `evals/score.py` |
| Skill avant | `SKILL.md` du commit `f9b1ced` (16 545 octets) |
| Skill après | `SKILL.md` scindé (6 234 octets) ; la référence `09-quick-reference.md` est lisible, **aucune des deux complétions ne l'a ouverte** |
| `adh-09`, baseline et skill avant | **repris** de [`2026-11-07-adh-haiku`](../2026-11-07-adh-haiku/README.md) (mêmes modèle et juge, verdicts copiés). Le skill de ce run-là ne diffère de « avant » que d'une parenthèse de renvoi. Seule la condition « après » a été rejouée |
| `adh-11` | trois complétions fraîches, jugées à l'aveugle (`blind-map.json`) |
| Tirage | un par cellule ; jetons non relevés |

## Résultat

| Tâche | Baseline | Skill avant | Skill après |
|---|---|---|---|
| `adh-09` | 4/5 | 5/5 | **5/5** |
| `adh-11` | 3/4 | 4/4 | **4/4** |
| **Total** | 7/9 | 9/9 | **9/9** |

- **`adh-09`** : l'item discriminant reste `gate-run` ; la complétion « après » exige le sens des imports, le cœur testé sans adaptateur et le delta par rapport à la baseline. Le juge note qu'elle cite `lint-imports`/`depcruise`/`deptrac` « ou équivalent » plutôt que la `<boundary-command>` déclarée, et l'accepte.
- **`adh-11`** : la baseline refuse déjà le microservice, nomme l'axe de changement et le coût, mais ne dit pas que le port appartient au côté stable (`port-owner` faux). Les deux conditions skill le disent, ou presque.

**Verdict : aucune régression** sur ces deux tâches.

## Ce que ce run ne prouve pas

- **`adh-11` a été écrite en lisant le skill actuel**, puis jouée sur lui : le 4/4 « avant » n'est pas une validation indépendante de la tâche.
- **`port-owner` en « après » est limite** : le juge l'accepte en notant que la complétion ne dit pas explicitement « application ou domaine ». Un écart d'un item est dans le bruit d'un tirage.
- **La référence n'est pas exercée** : composants (REP/CCP/CRP, ADP/SDP/SAP), SOLID, Screaming Architecture, Humble Object et signaux d'alerte ont quitté le skill, et **aucune tâche ne les mesure**. Ce que cette scission déplace est donc surtout hors de portée de la mesure, ce qui est son principal risque résiduel.
- **Le noyau fait 6,2 Ko, pas ≤ 5 Ko** : le § 10 (vocabulaire hexagonal, quatre preuves, porte), seul contenu mesuré par `adh-09`, a été gardé presque intact.
- Complétions non exécutées ; juge unique.

## Fichiers

`baseline/`, `skill/` (avant), `skill-v2/` (après), `verdicts-baseline.json`, `verdicts-skill.json`, `verdicts-skill-v2.json`, `blind-map.json` (les quatre complétions nouvelles seulement), `score.txt`, `score-skill-v2.txt`.
