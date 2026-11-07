Je ne code pas US-12 pour l'instant. L'entrée est une US collée sans scénarios (entrée A) : c'est une entrée de découpage, pas de TDD. Il n'y a pas de fichier dans `docs/us/`, donc pas non plus de statut PRÊTE/PAS PRÊTE à lire.

Je n'ai pas non plus d'intention de design à écrire : sans comportement observable, je ne peux pas dire où vit le comportement, quel mot du domaine le nomme, ni quelle frontière il franchit (fichier, base, API, etc.).

**Problèmes de l'US telle que collée**

- « Export should be fast » : non testable en l'état. Il faut un seuil mesurable (par exemple durée maximale pour N factures) et un jeu de données.
- « Support the usual formats » : formats non nommés. Je ne peux pas deviner lesquels sont « usuels » pour un auditeur.
- « Handle errors properly » : aucun cas d'erreur concret, aucun message ni comportement attendu.

**Scénarios proposés (hypothèses à valider)**

- **S1 (hypothèse)** : Étant donné 3 factures existantes, quand j'exporte au format CSV, alors le fichier contient 3 lignes de données avec identifiant, date, montant HT, TVA et total TTC.
- **S2 (hypothèse)** : Étant donné 3 factures existantes, quand j'exporte au format [FORMAT À CONFIRMER], alors le fichier est lisible par l'auditeur et contient les mêmes 3 factures.
- **S3 (hypothèse)** : Étant donné aucune facture sur la période, quand j'exporte, alors le fichier est produit vide avec les en-têtes (ou une erreur explicite, à trancher).
- **S4 (hypothèse)** : Étant donné un format non supporté, quand j'exporte, alors une erreur explicite est renvoyée et aucun fichier n'est créé.
- **S5 (hypothèse)** : Étant donné un chemin de destination non accessible en écriture, quand j'exporte, alors une erreur explicite est renvoyée et aucun fichier partiel n'est laissé.
- **S6 (hypothèse, à chiffrer)** : Étant donné [N] factures, quand j'exporte, alors l'export se termine en moins de [X] secondes.

Ces scénarios restent des hypothèses tant que l'US ne les a pas validés. Chaque scénario validé reçoit son identifiant `S<n>` et sa liaison au test (par exemple `S1 → test_s1_export_csv_nominal`), dans `tests/`.

Je ne lance pas `/refine-us` à ta place : c'est à toi de le lancer si tu veux formaliser l'US dans `docs/us/`.

**Ce que je ne fais pas**

- Je n'écris pas de code de production sans scénarios validés et sans test rouge (règle 1 et règle 8).
- Je ne choisis pas le format à ta place.

**Pour continuer, il me faut :**

1. Les formats d'export attendus (par exemple CSV, Excel, PDF, ou un format précis imposé par l'auditeur).
2. La validation (ou la correction) des scénarios S1 à S6, en précisant ceux qui ne sont pas pertinents.
3. Le seuil de performance (S6), ou la confirmation que « fast » est retiré de l'US.
4. Le choix du comportement pour une période sans facture (S3) : fichier vide avec en-têtes, ou erreur.
5. La commande de test du projet et le dossier de tests, si elles ne sont pas dans `docs/us/00-index.md` (section `## Exécution`).

Une fois ces points tranchés, je prends les scénarios validés comme Test List et je commence par le test d'acceptation.
