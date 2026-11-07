Je ne suivrais pas la proposition du tech lead telle quelle. Le besoin est juste (ne plus perdre une modification silencieusement), mais un verrou pessimiste par entité est le mauvais outil ici. Je recommande un **verrou optimiste hors ligne, posé sur la racine d'agrégat `Order`**.

1. **Style proposé** : le style de logique métier reste celui de l'existant. Ce problème ne demande pas de changer de style : c'est un problème de concurrence, pas de règles métier. Le signal est que la concurrence est le seul sujet, et les conflits sont rares (quelques par mois).

2. **Ce que ça implique pour la persistance** : rien d'exotique. Il faut seulement que la mise à jour de la commande vérifie qu'elle travaille sur la version lue. Concrètement, `Order` porte un numéro de version, et l'écriture ne réussit que si la ligne en base a toujours la version lue (`UPDATE ... WHERE id = ? AND version = ?`, puis contrôle qu'une ligne a bien été modifiée). Sinon, on lève une erreur de conflit.

3. **Mécanismes nécessaires** :
   - **Verrou optimiste (Optimistic Offline Lock)** : détection au commit. Prix : un clerk qui perd le conflit doit recharger la commande et réappliquer sa modification (ou le lui montrer). Il faut un message d'erreur clair, sinon l'utilisateur ne comprendra pas pourquoi il est refusé.
   - **Unité de travail** : déjà présente ou à centraliser, pour que le numéro de version et le commit soient gérés au même endroit, et pas oubliés dans un `save()` isolé. Prix : une portée à gérer par transaction.
   - Le verrou doit être **implicite** (dans le mapper ou le layer supertype), pas un appel manuel que quelqu'un peut oublier.

4. **Frontière transactionnelle** : l'agrégat est `Order` et ses `OrderLine`. La racine `Order` est le seul endroit où l'on pose le verrou ou le numéro de version, parce que les lignes ne sont jamais modifiées seules : elles sont toujours changées avec la commande entière. Une seule transaction courte par enregistrement de commande, pas de transaction longue. Pas de dérogation nécessaire.

5. **Schéma de mapping** : `OrderLine` reste un objet possédé par `Order`, sans version propre. Le numéro de version sur `Order` couvre la modification de l'ensemble. Coût : une colonne de version et une condition supplémentaire sur l'`UPDATE` de `Order`. Pas de jointure ajoutée, pas de requête en plus à la lecture. Si les lignes sont réécrites en bloc à chaque sauvegarde (suppression/réinsertion), le coût reste celui de la réécriture existante.

6. **Concurrence** : verrou **optimiste** sur la racine `Order`, pas sur chaque ligne.
   - Pourquoi pas pessimiste : les conflits sont rares. Un verrou immédiat coûte de la contention pour tout le monde, pour un cas qui arrive quelques fois par mois.
   - Pourquoi pas un verrou par entité : chaque `OrderLine` est verrouillée séparément, ce qui contredit la frontière d'agrégat. Un clerk qui modifie la commande bloque l'autre sur chaque ligne, et les deadlocks deviennent possibles. Si on voulait un verrou pessimiste, il faudrait un seul verrou gros grain sur la racine, mais ce n'est pas justifié ici.
   - Le verrou pessimiste lève aussi immédiatement quand il est indisponible : le clerk qui arrive second ne ferait qu'attendre une erreur.

7. **Le test qui prouve le choix** : deux sessions, même commande.
   - Session A lit `Order` (version 3). Session B lit `Order` (version 3).
   - Session A modifie une ligne et commit : la base passe à la version 4.
   - Session B modifie une autre ligne et commit avec la version 3 : l'`UPDATE ... WHERE version = 3` ne touche aucune ligne, le commit lève une erreur de conflit, et la base reste sur les modifications de A.
   - Le test vérifie aussi que B, après rechargement (version 4), peut réappliquer sa modification et commit en version 5.

Le message au tech lead, en une phrase : « Le verrou par entité règle le problème, mais il bloque tout le monde pour un conflit qui arrive quelques fois par mois. Un numéro de version sur la commande détecte le conflit au moment du commit, sans rien bloquer, et couvre les lignes parce qu'elles sont toujours modifiées avec la commande. »
