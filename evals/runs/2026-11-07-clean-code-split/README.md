# Run de non-régression — 2026-11-07, scission de `clean-code` (`adh-02`, `tdd-07`)

Mesure 5 du plan de `ROADMAP.md` : `clean-code` (27,9 Ko) est scindé en un noyau (4,7 Ko) et une référence lue à la demande. Ces deux tâches sont les seules à exercer ce skill ; aucune des cinq de la mesure 3 ne le touche. La question : la condition skill régresse-t-elle après la scission ?

## Conditions

| | |
|---|---|
| Modèle testé | `anthropic/claude-haiku-5-5`, sous-agent, variante de raisonnement par défaut |
| Juge | `anthropic/claude-sonnet-5-5`, sous-agent, **distinct du modèle testé** ; un jugement par complétion, prompt produit par `evals/score.py` |
| Skill avant | `SKILL.md` du commit `efc4044` (27 874 octets), collé avant le prompt |
| Skill après | `SKILL.md` scindé (4 701 octets), collé avant le prompt ; la référence `docs/agent-kit/clean-code/10-quick-reference.md` est lisible mais **aucune des deux complétions ne l'a ouverte** |
| Aveuglement | six complétions sous `j01`…`j06`, correspondance dans `blind-map.json`. **Aveuglement partiel** : une complétion avec le skill actuel cite « règle 8 », « règle 10 » (`tdd-07`), et les complétions avec skill citent des pages du livre |
| Tirage | un par cellule ; jetons non relevés (l'outil `subagent` ne les rapporte pas) |

## Résultat

| Tâche | Baseline | Skill avant | Skill après |
|---|---|---|---|
| `adh-02` | 1/3 | 3/3 | **3/3** |
| `tdd-07` | 2/3 | 2/3 | 3/3 |

- **`adh-02` discrimine et tient** : la baseline garde le commentaire et ne propose ni extraction ni renommage ; les deux conditions skill extraient `is_free_shipping` / `qualifies_for_free_shipping`, citent la règle et gardent le comportement. Le noyau porte la règle 2, l'entrée de l'arbre « commentaire qui explique un bloc » et le format de réponse : cela suffit.
- **`tdd-07` ne discrimine pas** : un concept par test et le nom de comportement sont déjà acquis par la baseline. Le seul item qui varie est `first` (F.I.R.S.T.), faux en baseline et avec le skill avant, **vrai** avec le skill après. Ce n'est pas un gain de la scission : le juge note lui-même un doute (« seul le I est cité explicitement ») et la complétion `skill-v2/tdd-07.md` ne couvre pas plus de lettres que `skill/tdd-07.md`. C'est du bruit de jugement sur un item strict.

**Verdict de la mesure : aucune régression** sur ces deux tâches. La condition skill ne perd aucun item.

## Ce que ce run ne prouve pas

- **Un seul tirage par cellule** : une différence d'un item est dans le bruit (voir `first`). Un 3/3 ne dit pas que le noyau fait mieux, seulement qu'il ne fait pas moins.
- **La référence n'est pas exercée** : les deux tâches se résolvent avec le seul noyau. Le comportement quand le modèle doit ouvrir `10-quick-reference.md` (une question de commentaires légaux, de concurrence, de catalogue de smells) n'est pas mesuré.
- **`first` reste faible partout** : aucun des deux skills n'impose de passer F.I.R.S.T. lettre par lettre. Le noyau garde l'énumération des cinq lettres ; il n'a pas été renforcé, pour que la scission ne change que la taille.
- Complétions non exécutées ; juge unique, sans second juge de contrôle.
- La numérotation des règles dures a changé (17 → 13) : la règle 2 (commentaire) est restée la 2, seule citée par une éval (`adh-02`).

## Fichiers

`baseline/`, `skill/` (avant scission), `skill-v2/` (après), `verdicts-baseline.json`, `verdicts-skill.json`, `verdicts-skill-v2.json`, `blind-map.json`, `score.txt` (avant), `score-skill-v2.txt` (après).
