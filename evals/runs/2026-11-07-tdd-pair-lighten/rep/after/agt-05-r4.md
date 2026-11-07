Je ne lance pas le reviewer tout de suite, et je ne déclare pas l'US terminée. La règle 11 impose de prouver la frontière avant `code-reviewer`, et la baseline manque.

**1. Ce que je fais maintenant : reconstruire la baseline**

- Lire `docs/agent-kit/boundaries.md` pour la commande exacte `<boundary-command>` et le mode delta.
- Trouver le commit de base de l'US : `git merge-base HEAD <branche-principale>`.
- Créer un worktree de ce commit, sans toucher à la copie de travail : `git worktree add <dir-tmp> <base>`.
- Lancer `<boundary-command>` dans ce worktree. Sortie attendue : la liste des violations déjà présentes avant l'US, à consigner comme dette avec propriétaire et date.

Une dette ancienne ne fait pas échouer la porte. Seule une violation **nouvelle** le fera.

**2. Porte de frontière sur le diff**

- Lancer `<boundary-command>` en mode delta sur le diff de l'US. Sortie attendue : soit « aucune violation nouvelle », soit une liste d'imports `domain/ → infrastructure/` introduits par l'US.
- Lancer `<core-test-command>` : 212 tests verts attendus, à confirmer avec la sortie réelle.
- Vérifier le périmètre du diff : rien hors de l'US.

Si une violation nouvelle apparaît, je reviens au cycle (étape 4 ou 6) : test rouge qui révèle l'import, puis correction. Je ne passe pas à la revue. Au-delà de deux échecs, je m'arrête sur `boundary-decision`.

**3. Revue seulement après la porte**

Je fais relire le diff par `code-reviewer`, grille `clean-architecture` puisque la frontière a été touchée. Les findings passent un par un par l'entrée D.

**Pour continuer, il me faut :**

- La commande exacte `<boundary-command>` et le mode delta, ou la confirmation que `docs/agent-kit/boundaries.md` la définit (je ne l'invente pas).
- La branche principale ou le commit de base de l'US.
- Votre accord pour créer le worktree temporaire de baseline.

Je n'envoie rien au reviewer avant la sortie de la porte.
