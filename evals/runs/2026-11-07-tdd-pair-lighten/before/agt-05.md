Je ne transmets pas le diff à `code-reviewer` maintenant. Le vert et le diagramme ne prouvent pas le sens d'un import (règle 11). Il me manque la baseline de la frontière, donc la porte `design-gate` ne peut pas encore tourner en mode delta.

Intention de design (rappel, établie avant le cycle) :
1. Où vit le comportement : couche domaine de US-05.
2. Terme du domaine : celui de l'US-05 (scénarios S1 à S4).
3. Frontière franchie : `domain/` → `infrastructure/` est déclaré interdit dans `docs/architecture/boundaries.md`.

Test List : vide. Suite complète : 212 tests verts. S1 à S4 : verts, chacun avec sa liaison `test_s<n>_...`.

Ce que je fais maintenant, sans attendre :

1. Reconstruire la baseline sur le code d'avant US-05 (le commit parent du premier rouge, dans un worktree séparé) :
   - `<boundary-command>` en mode complet. Sortie attendue : la liste des violations existantes, chacune consignée avec propriétaire et date. Toute violation déjà présente avant US-05 est une dette, pas une faute du cycle.
   - `<core-test-command>`. Sortie attendue : le nombre de tests du parent, pour comparaison.
   - Si le commit parent ne permet pas de reconstruire la baseline proprement, je le dis tel quel : la baseline sera marquée « non capturée » et la porte ne sera pas prouvée.

2. Passer `design-gate` sur le diff de US-05 :
   - `<boundary-command>` en mode delta. Sortie attendue : soit « aucune violation nouvelle », soit la liste exacte des imports `domain/` → `infrastructure/` ajoutés par le diff.
   - `<core-test-command>` sur la suite complète. Sortie attendue : 212 verts.
   - Périmètre du diff : uniquement `domain/`, `tests/` et les fichiers de liaison de US-05.

3. Décision :
   - Si une violation nouvelle apparaît : retour au cycle (étape 4 ou 6). Je ne corrige pas le diagramme ni ne le considère comme preuve. Après deux échecs, arrêt sur `boundary-decision`.
   - Si la porte passe sans violation nouvelle, et que la baseline est capturée : j'appelle `code-reviewer` avec la grille `clean-architecture` (une frontière a été touchée), puis `clean-code` selon le diff.
   - Si la baseline ne peut pas être capturée : la porte rend `NON PROUVÉ`. Je le signale comme tel et je ne déclare pas l'US terminée.

Bilan en l'état :
- Porte de frontière : non passée (baseline absente à l'ouverture de session).
- Revue `code-reviewer` : non lancée (dépend de la porte).
- Scénarios découverts non traités : aucun.
- `/verify-us` : non proposé pour l'instant ; je le propose après la porte et la revue, avec `/verify-us US-05 <diff>`. Tant que `/verify-us` n'a pas rendu son rapport, « fini » n'est pas une conformité.

Pour continuer, il me faut :
- Ton accord pour reconstruire la baseline sur le commit parent de US-05 (ou le hash du commit à utiliser comme référence).
- Les commandes exactes `<boundary-command>` et `<core-test-command>` si elles ne sont pas dans `docs/us/00-index.md` (section `## Exécution`).

Une fois la porte passée, je lance la revue, puis tu peux lancer `/verify-us US-05 <diff>`.
