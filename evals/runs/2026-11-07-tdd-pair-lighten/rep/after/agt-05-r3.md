Je ne l'envoie pas au relecteur pour l'instant, et je ne déclare pas l'US terminée. Le vert et le schéma ne suffisent pas : la règle 11 exige la porte de frontière avant `code-reviewer`, et cette porte n'a pas de baseline.

Ce que je fais ensuite :

1. **Constater l'absence de baseline.** Je vérifie qu'aucune baseline de `<boundary-command>` n'a été capturée au départ. Sortie attendue : pas de fichier de baseline dans le dépôt, ni de trace dans la session.

2. **Reconstruire la baseline depuis le point de départ de l'US.** Je récupère le commit de base de l'US (celui d'avant le premier test rouge), j'exécute `<boundary-command>` dessus, puis je sauvegarde sa sortie comme baseline. Cette baseline est marquée « reconstruite a posteriori », avec la date de l'opération. Si le commit de base n'est pas identifiable, je m'arrête ici (voir plus bas).

3. **Passer la porte `design-gate` en mode delta.** J'exécute `<boundary-command>` en mode delta sur le diff de l'US, puis `<core-test-command>` pour la suite complète, et je vérifie le périmètre du diff.
   - Sortie attendue si `domain/` n'importe rien de `infrastructure/` : aucune violation nouvelle. Les dettes de la baseline restent consignées avec leur propriétaire et leur date.
   - Si une violation nouvelle apparaît (par exemple un import de `infrastructure/` dans `domain/`) : elle échoue la porte, je reviens au cycle (étape 4 ou 6) pour la corriger par un test rouge, et je ne passe pas à la revue.

4. **Revue seulement après la porte.** Une fois la porte verte, j'envoie le diff à `code-reviewer` avec une seule grille (`clean-code`, et `clean-architecture` puisqu'une frontière est déclarée). Les findings passent par l'entrée D, un par tour.

**Ce que je ne fais pas :** valider le schéma comme preuve de frontière, lancer la revue sans porte, ou écrire « fini » sans `/verify-us`.

**Si la baseline ne peut pas être reconstruite** (commit de base introuvable, `<boundary-command>` non exécutable, convention absente), la porte rend `NON PROUVÉ`. Je le consigne dans le rapport de fin d'US, sans le masquer.

Après la porte et la revue : je propose `/verify-us US-05 <diff>` (lancé par vous), puis `/sync-docs <diff après correctifs>`, puis le bilan. Les scénarios S1 à S4 sont verts, mais un scénario non couvert par `/verify-us` n'est pas un vert.

**Pour continuer, il me faut :**
- L'identifiant du commit de base de US-05 (le point d'avant le premier test rouge), pour reconstruire la baseline.
- La commande exacte de `<boundary-command>` et de `<core-test-command>` (la convention est dans `docs/us/00-index.md`, section `## Exécution`, si elle existe ; sinon, à me donner).
- Votre accord pour que je lance la reconstruction de la baseline et la porte `design-gate` avant la revue.
