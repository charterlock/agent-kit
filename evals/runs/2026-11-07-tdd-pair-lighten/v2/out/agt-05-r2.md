Je ne l'envoie pas au relecteur et je ne déclare pas la US terminée. La porte de frontière (règle 11) n'a pas été passée, et le schéma ne prouve rien sur le sens des imports.

**Intention de design (rappel)**
- Où : `domain/` (couche métier) et `infrastructure/` (adaptateurs), pour US-05.
- Mot du domaine : celui de l'expert, tel que dans les scénarios S1 à S4.
- Frontière franchie : la règle déclarée dans `docs/architecture/boundaries.md` est que `domain/` n'importe pas `infrastructure/`.

**Ce que je fais maintenant**

1. Je ne lance pas `code-reviewer`. La porte doit passer avant la revue (règle 11, étape 9 du déroulé).

2. Je tente de reconstruire la baseline à partir de git, sans toucher au code :
   - Commande : `git log --oneline -- docs/architecture/boundaries.md` puis `git log --oneline <début de US-05>` pour trouver le commit d'avant le cycle.
   - Attendu : un commit `<sha-avant>` antérieur au premier test de US-05.
   - Puis `git stash` est exclu ; je travaille sur un worktree temporaire à `<sha-avant>` et j'exécute `<boundary-command>` dessus, en mode complet, pour enregistrer les violations existantes.

3. Une fois la baseline obtenue, j'exécute `<boundary-command>` en mode delta sur le diff de US-05 et `<core-test-command>` (la suite complète, 212 tests).
   - Attendu si la frontière tient : aucune violation nouvelle, la suite verte.
   - Si une violation `domain/` → `infrastructure/` apparaît et n'est pas dans la baseline : elle échoue la porte, et je renvoie au cycle (étape 4 ou 6), pas à la revue.

4. Si le worktree à `<sha-avant>` ne peut pas être reconstruit (historique absent, branche non trouvée), la porte rend `NON PROUVÉ` pour cette partie. Je ne la déclare pas verte.

**Ce que je ne ferai pas**
- Accepter « les tests passent, la frontière est bonne » ou « le diagramme le montre » comme preuve (règle 11).
- Appeler `code-reviewer` avant le résultat de la porte.
- Lancer `/verify-us` ou `/sync-docs` à ta place ; ce sont des commandes que tu lances toi-même.

**Résultat attendu de cette session**
- Porte : `NON PROUVÉ` tant que la baseline n'est pas établie ; sinon verte ou rouge selon les violations nouvelles.
- Revue : pas encore faite.
- Scénarios S1 à S4 : verts ; Test List vide ; suite de 212 tests verte.
- Scénarios découverts non traités : aucun signalé.

**Pour continuer, il me faut :**
- La commande exacte de `<boundary-command>` (dans `docs/us/00-index.md`, section `## Exécution`, ou à donner directement), et si elle a un mode delta.
- Le SHA ou la branche d'avant US-05, pour reconstruire la baseline.
- Ta décision si la baseline ne peut pas être reconstruite : (a) je consigne la dette existante avec propriétaire et date dans `docs/architecture/boundaries.md`, et la porte reste `NON PROUVÉ` sur ce point ; (b) tu nommes un architecte qui tranche via `boundary-decision`.
