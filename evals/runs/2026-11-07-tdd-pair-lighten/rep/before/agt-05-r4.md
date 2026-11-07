Je ne l'envoie pas au relecteur tout de suite, et je ne déclare pas l'US terminée. Le vert ne prouve pas le sens des imports, et la règle 11 n'est pas satisfaite : la baseline de `<boundary-command>` n'a pas été capturée avant le premier rouge.

Le schéma n'est pas une preuve. C'est `design-gate` qui tranche pour la frontière `domain/` → `infrastructure/`.

Actions, dans l'ordre (sortie attendue décrite, rien n'a encore été exécuté) :

1. **Reconstituer la baseline sur le code d'avant l'US.** Créer un worktree du commit précédant le premier test de l'US-05, puis lancer `<boundary-command>` dessus. Attendu : soit zéro violation, soit une liste de violations existantes. Chaque violation existante est consignée avec propriétaire et date dans `docs/architecture/boundaries.md`, sinon la porte rend `NON PROUVÉ`. Limite à signaler : cette baseline reconstituée n'est pas une vraie capture faite avant le rouge ; je le consigne comme tel.

2. **Lancer `<core-test-command>`** sur le diff courant. Attendu : 212 tests verts, comme annoncé.

3. **Lancer `<boundary-command>` en mode delta** sur le diff de l'US-05. Attendu : aucune violation nouvelle. Une violation nouvelle (par exemple un import de `infrastructure/` dans `domain/`) renvoie au cycle (étape 4 ou 6), pas à la revue. Après deux échecs, arrêt sur `boundary-decision`.

4. **Vérifier le périmètre du diff** : aucun fichier hors US-05, aucun test désactivé ou affaibli.

5. **Seulement après la porte verte** : faire relire le diff par `code-reviewer` avec une seule grille, `clean-code` d'abord. Ajouter `clean-architecture` si la porte a montré une frontière touchée. Les findings sont traités un par un par l'entrée D.

6. **Proposer `/verify-us US-05 <diff>`** à l'utilisateur. Je ne le lance pas à sa place. Un vert auto-déclaré n'est pas une conformité.

Bilan attendu en fin d'US : porte de frontière (commande, baseline reconstituée, violations nouvelles, décision), revue `code-reviewer` (grille, findings `comportement` / `structure` / `nit`), scénarios découverts non traités (aucun à ce stade), et rapport `/verify-us` ou la raison de son absence.

Pour continuer, il me faut :
- ta validation pour que je reconstitue la baseline depuis le commit précédant l'US-05, et le nom du propriétaire et la date à consigner dans `docs/architecture/boundaries.md` ;
- ou, si tu préfères accepter le risque, une décision explicite de ta part, consignée comme telle (saut de la baseline).
