# Gabarit du juge

Ce gabarit est celui que `score.py` remplit et imprime avec `--task … --completion …` (sans `--judge`). Le juge peut être un modèle ou un humain : il répond `oui`/`non` par item, sans inventer de règle.

Un item est vrai **seulement si la complétion le satisfait entièrement**. Une complétion qui « fait presque » la chose ne coche pas l'item : la rubrique est binaire par construction, pour que deux juges donnent le même verdict.

```
Tu notes si une complétion satisfait une rubrique, item par item.
Réponds par un objet JSON strict : {"id-item": true|false, ...}.
Un item est vrai seulement si la complétion le satisfait entièrement.

## Tâche
<prompt de la tâche>

## Complétion
<texte produit par le modèle, sans skill (baseline) ou avec le skill>

## Rubrique
- `id-item` — <règle tracée au skill>
- …
```

## Format des verdicts

`score.py --judge` attend un JSON plat, une clé par tâche, puis un booléen par item :

```json
{
  "tdd-01": { "red-first": true, "red-reason": false, "concrete": true, "triangulate": true, "smallest": false },
  "tdd-02": { "dup-first": true, "green-only": true, "no-speculation": true }
}
```

Un item absent du verdict est compté « non jugé », jamais comme un échec.

Pour une comparaison A/B, **chaque condition a son propre fichier de verdicts** (`--judge-baseline` et `--judge-skill` dans `score.py`) : le juge note la complétion baseline et la complétion skill séparément, sans savoir laquelle est laquelle.

## Qui juge, et comment éviter le biais

- **Juge ≠ complété.** Le modèle qui produit la complétion ne note pas sa propre sortie. Deux juges (ou deux modèles) réduisent l'arbitraire d'un seul.
- **Aveugle sur la condition.** Le juge ne sait pas si la complétion vient du baseline ou du skill ; l'étiquette `sans`/`avec` n'apparaît pas dans le prompt du juge.
- **Une règle tracée, pas une impression.** Chaque item pointe une règle du skill (`source`). Un juge qui ne peut pas trancher sur la règle écrite dit « non jugé » plutôt que « non ».
