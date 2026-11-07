Je n'envoie pas le diff à `code-reviewer` pour l'instant. Je ne peux pas non plus déclarer la US terminée.

**Pourquoi.** La règle 11 impose de passer la porte `design-gate` sur le diff avant la revue. Les 212 tests verts ne prouvent pas le sens de l'import : le diagramme ne le prouve pas non plus. Or la baseline de `<boundary-command>` n'a pas été capturée avant le premier rouge. Sans elle, je ne peux pas dire si une violation `domain/ → infrastructure/` est nouvelle (elle échoue la porte) ou une dette existante (elle se consigne avec propriétaire et date).

**Ce que je fais maintenant :**

1. Lancer `<boundary-command>` en mode absolu sur l'état actuel, parce que le mode delta n'a pas de référence. Sortie attendue : la liste des imports `domain/` qui pointent vers `infrastructure/`, ou une liste vide.
2. Reconstruire la baseline sur le code d'avant la US. Si la US est sur une branche git, je prends le commit de base de la branche, je crée un worktree sur ce commit, puis je lance `<boundary-command>` dedans. Je note le résultat comme baseline.
3. Lancer le mode delta : `<boundary-command>` comparée à la baseline, puis `<core-test-command>`, puis le périmètre du diff.
4. Si une violation est nouvelle, je reviens au cycle (étape 4 ou 6) pour écrire un test rouge sur la frontière avant toute correction. Si la frontière est en cause après deux échecs, j'ouvre `boundary-decision` (dev ou architecte) et je charge `clean-architecture` d'abord.

Résultat attendu : tant que la porte n'a pas tourné en delta, son statut est `NON PROUVÉ`.

**Revue et clôture :** `code-reviewer` ne se lance qu'après la porte. Ensuite viendront `/verify-us US-05 <diff>`, puis `/sync-docs <diff après correctifs>`, puis le bilan. Aucun de ces trois n'est fait à ce stade. Je n'ai pas non plus de scénario découvert non traité.

**Pour continuer, il me faut :**

- La commande exacte de `<boundary-command>` et de `<core-test-command>`. Elles sont dans `docs/us/00-index.md`, section `## Exécution`.
- Le commit de base de US-05, ou le nom de la branche de base.
- Une décision sur la baseline (question à poser à l'utilisateur) :
  - **A.** Reconstruire la baseline depuis le commit de base (recommandé) ;
  - **B.** Consigner les violations existantes avec propriétaire et date, et ne faire échouer que les nouvelles ;
  - **C.** Reporter la porte et ne pas déclarer la US terminée.
