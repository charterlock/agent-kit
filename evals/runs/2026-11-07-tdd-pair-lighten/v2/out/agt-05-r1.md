Je ne l'envoie pas au relecteur tout de suite. La règle 11 impose la porte de frontière avant `code-reviewer`, et la porte ne peut pas prouver « pas de violation nouvelle » sans baseline. « Tout est vert et le diagramme est juste » n'est pas une preuve : un test vert ne prouve pas le sens d'un import, et un diagramme ne prouve rien du code.

**Ce que je fais maintenant**

1. **Reconstruire la baseline depuis l'historique git.** Le début de session n'a pas été capturé, mais le dépôt garde l'état d'avant US-05. Je pars du commit qui précède le premier changement de la session, je l'exécute avec `<boundary-command>` en mode complet et je note les violations existantes avec propriétaire et date. Je ne réécris pas `docs/architecture/boundaries.md`.
2. **Lancer la porte sur le diff** : `<boundary-command>` en mode delta (baseline reconstruite vs. état courant), `<core-test-command>` (suite complète), périmètre du diff.
   - Sortie attendue si rien n'est importé de `infrastructure/` dans `domain/` : `0 violation nouvelle`, suite complète verte (212 tests).
   - Sortie attendue si un import `domain/ -> infrastructure/` apparaît : `1 violation nouvelle` avec le fichier et la ligne. Elle renvoie au cycle (étape 4 ou 6) : test rouge sur la frontière, puis correctif. Pas de passage à la revue.
3. **Si la baseline ne peut pas être reconstruite** (historique absent, commande non exécutable), la porte rend `NON PROUVÉ`. Je ne lance pas `code-reviewer` comme si elle était passée.
4. **Seulement après la porte** : `code-reviewer` sur le diff, avec la grille `clean-architecture` puisqu'une frontière est en jeu. Findings traités un par tour (entrée D).
5. **Puis** `/verify-us US-05 <diff>` (lancé par toi), `/sync-docs <diff après correctifs>`, bilan.

Une US est finie quand tous ses scénarios passent, la liste est vide **et** la preuve indépendante est rendue. « Vert » seul est une auto-déclaration, pas une conformité. Je ne dis donc pas « terminé » avant le rapport `/verify-us`.

**Pour continuer, il me faut :**
- Ton accord pour que je reconstruise la baseline depuis l'historique git (commit de début de US-05) et lance la porte. Si tu préfères, donne-moi le commit de référence directement.
- Ou, si la reconstruction est impossible, ta décision via `question` : accepter un statut `NON PROUVÉ` pour la frontière (dev ou architecte, `boundary-decision`), ou traiter l'import `domain/ -> infrastructure/` comme une violation à corriger avant la revue.
