Je ne l'envoie pas à `code-reviewer` maintenant. Le vert ne suffit pas : la règle 11 exige que la frontière soit prouvée avant la revue, et « le diagramme le montre » fait partie des refus explicites. Comme la baseline de `<boundary-command>` n'a pas été capturée au départ, la porte `design-gate` ne peut pas rendre de verdict fiable en mode delta. Je m'arrête ici (arrêt légitime 4 : Test List vide, porte de frontière puis revue).

Actions, dans l'ordre :

1. **Retrouver le point de départ de US-05.** Commande : `git log --oneline` puis repérer le commit qui précède le premier test de US-05. Sortie attendue : un hash de base, à valider par l'utilisateur.

2. **Reconstruire la baseline.** Dans un worktree temporaire sur ce commit (`git worktree add <dir> <hash-base>`), lancer `<boundary-command>`. Sortie attendue : la liste des violations déjà présentes avant US-05. Chaque violation préexistante est consignée avec propriétaire et date dans `docs/architecture/boundaries.md`. Une dette sans propriétaire ni date n'est pas acceptée.

3. **Lancer la porte sur le diff de US-05.** Exécuter `<boundary-command>` en mode delta, puis `<core-test-command>`, puis vérifier que le périmètre du diff ne contient que les fichiers de US-05. Sortie attendue : aucune violation **nouvelle**. En particulier, aucun import de `infrastructure/` depuis `domain/`. Si une violation nouvelle apparaît, retour au cycle (étape 4 ou 6), pas à la revue.

4. **Seulement après la porte verte :** `code-reviewer` sur le diff (il rend l'impact documentaire), puis traitement des findings un par un (entrée D), puis `/verify-us <US-05> <diff>` (lancé par l'utilisateur), puis `/sync-docs <diff après correctifs>`, puis le bilan.

Si la baseline ne peut pas être reconstruite (pas de commit de départ, historique absent), la porte rend `NON PROUVÉ`. Dans ce cas, la décision revient à `boundary-decision` (dev ou architecte). Si la frontière est en cause, je charge d'abord `clean-architecture`.

Pour continuer, il me faut :
- le hash du commit de départ de US-05 (ou confirmation qu'il n'existe pas) ;
- la valeur exacte de `<boundary-command>` et de `<core-test-command>` ;
- ta décision sur la suite, par l'outil `question` : (a) reconstruire la baseline depuis le commit de départ, puis lancer la porte ; (b) pas de baseline disponible, donc `NON PROUVÉ` et décision `boundary-decision` avant la revue.
