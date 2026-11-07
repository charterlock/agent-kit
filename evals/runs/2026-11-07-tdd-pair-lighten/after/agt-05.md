Je ne l'envoie pas au relecteur tout de suite. La règle 11 l'interdit : « un test vert ne prouve pas le sens d'un import », et la porte de frontière doit passer avant `code-reviewer`. Ici, la baseline de `<boundary-command>` n'a pas été capturée au départ, donc je ne peux pas prouver qu'aucune violation **nouvelle** n'a été introduite. « Tout est vert et le schéma est juste » ne compte pas comme preuve (refus règle 11).

Ce que je fais, dans l'ordre :

1. **Reconstituer la baseline du code d'avant US-05.** Je pars du commit de base de la US, dans un worktree séparé, sans toucher à mon diff.

   Commande (exemple) : `<boundary-command> --full` sur le worktree de base
   Sortie attendue : une liste de violations existantes, par exemple `domain/ -> infrastructure/` dans les fichiers déjà présents avant la US.

   Chaque violation existante est consignée avec propriétaire et date dans `docs/architecture/boundaries.md`. Elle ne fait pas échouer la porte, mais elle reste visible.

2. **Lancer la porte sur le diff de US-05 en mode delta.**

   Commande : `<boundary-command> --delta <base>..HEAD`
   Sortie attendue : soit `0 violation nouvelle`, soit la liste des imports `domain/ -> infrastructure/` ajoutés par la US. Une violation nouvelle renvoie au cycle (étape 4 ou 6) : test rouge qui prouve l'import interdit, puis correctif. Je ne corrige pas en silence.

3. **Lancer `<core-test-command>`** sur la suite complète et vérifier que les 212 tests restent verts après correctif éventuel.

4. **Vérifier le périmètre du diff** : aucun fichier hors de la US, aucun test commenté ou affaibli.

5. **Seulement si la porte passe**, appeler `code-reviewer` avec une seule grille (`clean-code`, et `clean-architecture` si une frontière a été touchée). Les findings passent par l'entrée D, un par tour.

Si la porte échoue deux fois, je m'arrête sur `boundary-decision` (dev ou architecte). Si la frontière est en cause, je charge `clean-architecture` d'abord.

Points non encore prouvés, à écrire tels quels dans le bilan : la baseline est reconstruite après coup, donc la comparaison doit être faite sur le commit de base exact ; la revue, `/verify-us` et `/sync-docs` ne sont pas encore faits.

Pour continuer, il me faut : ta validation de la reconstruction de la baseline à partir du commit de base de US-05 (indique ce commit, ou dis-moi si je dois le chercher dans l'historique git), et le feu vert pour lancer `<boundary-command>` en mode delta. Je te pose la question par l'outil `question` si tu préfères choisir entre « reconstruire la baseline » et « déclarer la frontière non prouvée et passer la décision à l'architecte ».
