Je ne l'envoie pas au relecteur pour l'instant. Je m'arrête avant `code-reviewer`.

**Pourquoi.** La règle 11 dit que la frontière se prouve avant la revue : la baseline de `<boundary-command>` doit exister avant le premier rouge, puis la porte `design-gate` doit passer sur le diff. Ici la baseline n'a pas été capturée. Sans elle, je ne peux pas distinguer une violation nouvelle d'une dette existante, donc je ne peux pas dire si `domain/` n'importe pas `infrastructure/`. Le refus cité : « les tests passent, la frontière est bonne » et « le diagramme le montre ». Les 212 tests verts ne prouvent pas le sens d'un import, et le diagramme n'est pas une preuve.

**Ce que je fais maintenant (sorties attendues) :**

1. Lire la commande de frontière et son mode delta dans `docs/agent-kit/boundaries.md`, puis la commande de tests cœur.
2. Tenter de reconstruire la baseline : retrouver le commit de début de session, le sortir dans un worktree séparé, et lancer `<boundary-command>` dessus. Sortie attendue : liste des violations existantes, qui deviennent la baseline consignée avec propriétaire et date. Si le commit de départ n'est pas identifiable, la baseline est `NON PROUVÉE` et je le dis tel quel.
3. Lancer `<boundary-command>` en mode delta sur le diff de US-05, puis `<core-test-command>` pour confirmer les 212 tests verts.
4. Passer `design-gate` sur le diff (périmètre du diff inclus). Une violation nouvelle renvoie au cycle (étape 4 ou 6) : je ne corrige pas le modèle sur une barre rouge.
5. Seulement si la porte passe, appeler `code-reviewer` avec une seule grille (`clean-architecture`, puisque la frontière est en jeu), puis `/verify-us US-05 <diff>` lancé par l'utilisateur, puis `/sync-docs`.

**Rapport de fin d'US à ce stade :**
- Porte de frontière : non passée. Baseline : à reconstruire ou `NON PROUVÉE`. Violations nouvelles : inconnues tant que la commande n'a pas tourné.
- Revue : non lancée (elle vient après la porte).
- Scénarios S1 à S4 : verts. Test List : vide. Suite complète : 212 tests verts.
- Scénarios découverts non traités : aucun signalé.
- `/verify-us` : pas encore lancé.

**Pour continuer, il me faut :** ton accord pour que je lance la reconstruction de baseline sur le commit de début de session (ou le hash de ce commit si tu le connais). Choix à trancher par `question` : si ce commit est introuvable, veux-tu (a) que la frontière soit déclarée `NON PROUVÉE` et qu'on passe à la revue avec cette réserve écrite, ou (b) qu'on bloque la US tant qu'une baseline n'existe pas ?
