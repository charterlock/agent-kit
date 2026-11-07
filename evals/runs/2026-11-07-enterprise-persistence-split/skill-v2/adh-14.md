Je ne suivrais pas cette proposition. Je garderais un identifiant technique (surrogate key) comme clé primaire, et `customer_number` en attribut unique.

Pourquoi :

- **Une clé primaire doit être non signifiante et immuable.** `C-2041` est une clé métier : elle porte du sens, et elle peut changer. Une fusion de comptes, une réorganisation commerciale ou un changement de format (préfixe, nombre de chiffres) sont des cas réalistes. Si elle change, il faut réécrire la clé et toutes les clés étrangères qui la référencent (commandes, factures, contacts...).
- **Être unique aujourd'hui ne suffit pas.** L'unicité est une contrainte ; l'immuabilité est ce qui rend une clé utilisable comme identité. Le fait que « tout le monde la connaisse » est une raison de l'exposer à l'utilisateur, pas de l'utiliser comme identité.

Concrètement :

- `customer_id` (technique, généré par séquence ou par réservation de blocs) est la clé primaire et la cible de toutes les clés étrangères.
- `customer_number` reste une colonne `UNIQUE NOT NULL`, utilisée pour les recherches et l'affichage.
- Je préfère une séquence ou la réservation par blocs à un auto-incrément : avec l'auto-incrément, on ne peut pas insérer le client et ses objets liés dans la même transaction, puisque l'identifiant n'est connu qu'après l'insertion.

Test qui prouve le choix : changer le `customer_number` d'un client dans une transaction, puis vérifier que les commandes et factures liées se retrouvent toujours via le client, sans aucune autre modification.
