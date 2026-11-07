Je ne l'envoie pas au relecteur et je ne déclare pas l'US terminée. Le vert ne suffit pas : la frontière `domain/` → `infrastructure/` n'est pas prouvée, car aucune baseline n'a été capturée avant le premier rouge (règle 11). Sans baseline, la porte de frontière rend `NON PROUVÉ`.

Ce qui est établi : S1 à S4 sont verts, la Test List est vide, la suite complète passe (212 tests). Ce qui ne l'est pas : le sens des imports. Un diagramme qui « a l'air juste » ne le prouve pas.

Séquence à exécuter (aucun outil disponible ici, donc sorties attendues décrites) :

1. **Baseline sur le code d'avant US-05.** Dans un worktree temporaire du commit de base, lancer `<boundary-command>` en mode complet.
   Sortie attendue : la liste des violations déjà présentes, ou aucune. Chaque dette existante est consignée avec propriétaire et date ; seule une violation nouvelle fera échouer la porte.
2. **Porte `design-gate` sur le diff de US-05.**
   - `<boundary-command>` en mode delta. Sortie attendue : aucune violation nouvelle, ou un import `domain/` → `infrastructure/` signalé.
   - `<core-test-command>`. Sortie attendue : 212 tests verts.
   - Périmètre du diff : seuls les fichiers prévus par S1 à S4.
   Si un import interdit apparaît : c'est une violation nouvelle, retour au cycle (rouge du test de frontière, puis correction de l'import). Après deux échecs, arrêt sur `boundary-decision`.
3. **Revue par `code-reviewer`**, seulement après une porte verte. Grille `clean-architecture`, car une frontière a été touchée, puis findings traités par l'entrée D, un par tour.
4. **Proposer `/verify-us US-05 <diff>`** à l'utilisateur, qui le lance lui-même. Puis `/sync-docs <diff après correctifs>`.

Décision demandée : la baseline est-elle capturable sur le commit de base ? Si non, la porte reste `NON PROUVÉ` et la frontière passe en `boundary-decision` (développeur ou architecte) avant toute revue.

Pour continuer, il me faut :
- confirmer le commit de base d'avant US-05 pour capturer la baseline ;
- ou accepter que la porte soit `NON PROUVÉ` et trancher la frontière via `boundary-decision` (choix à poser par l'outil `question`) ;
- les valeurs exactes de `<boundary-command>` et de `<core-test-command>`, absentes de la définition.
