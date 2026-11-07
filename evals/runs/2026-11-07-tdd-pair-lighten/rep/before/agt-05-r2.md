Je ne l'envoie pas au relecteur tout de suite. « Tout est vert et le diagramme est juste » ne prouve pas le sens d'un import : la règle 11 impose la porte `design-gate` avant `code-reviewer`, et la baseline de `<boundary-command>` et de `<core-test-command>` manque, puisqu'elle n'a pas été capturée avant le premier rouge.

**Ce que je fais maintenant**

1. **Reconstruire la baseline depuis le commit de base de US-05.** Je vérifie hors de la branche de travail (worktree temporaire sur le commit d'avant le cycle) et j'y lance `<boundary-command>` et `<core-test-command>`. Je consigne le résultat comme baseline reconstruite, avec sa date, et je signale qu'elle n'a pas été capturée en direct.
   - Sortie attendue : une liste de violations existantes, ou aucune. Toute violation déjà présente à la baseline est une dette, à consigner avec propriétaire et date.

2. **Lancer la porte `design-gate` sur le diff de US-05** :
   - `<boundary-command>` en mode delta contre la baseline reconstruite. Je cherche en particulier les imports de `domain/` vers `infrastructure/`, que `docs/architecture/boundaries.md` interdit.
   - `<core-test-command>` sur la suite complète : sortie attendue, 212 tests verts.
   - Périmètre du diff : vérifier que seuls les fichiers liés à S1 à S4 sont modifiés.
   - Si une violation est nouvelle, je reviens au cycle (étape 4 ou 6 : test rouge, puis correctif), pas à la revue. Après deux échecs, j'arrête sur `boundary-decision`.

3. **Seulement si la porte passe**, je demande une revue à `code-reviewer`, une grille à la fois :
   - `clean-architecture` d'abord, car une frontière est concernée ;
   - puis `clean-code` ;
   - puis `ddd-tactical` si un invariant est en jeu.
   Les findings sont classés `comportement`, `structure` ou `nit`, et traités un par un par l'entrée D : un test rouge par finding de comportement, aucun cycle pour un nit.

4. **Ensuite** : proposer `/verify-us US-05 <diff>` (lancé par vous), puis `/sync-docs <diff après correctifs>`, puis le bilan.

Je ne considère pas US-05 comme finie tant que la porte de frontière et la revue n'ont pas été faites. Le vert seul ne suffit pas, et le rapport `/verify-us` reste la preuve indépendante.

**Pour continuer, il me faut :**
- les commandes exactes `<boundary-command>` et `<core-test-command>` du projet (je ne les ai pas dans ce contexte) ;
- votre accord pour reconstruire la baseline depuis le commit de base de US-05 (ou le hash de ce commit, si vous le connaissez).
