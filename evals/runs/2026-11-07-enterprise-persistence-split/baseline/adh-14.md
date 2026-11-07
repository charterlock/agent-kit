Je ne suivrais pas cette proposition telle quelle. Ma recommandation : une clé primaire surrogate (par exemple `customer_id`, entier auto-incrémenté ou UUID), et `customer_number` gardé en colonne `UNIQUE NOT NULL`.

Pourquoi :

- **Une clé naturelle n'est stable que tant que le métier ne la change pas.** Le format de `C-2041` peut évoluer (préfixe différent, longueur, nouvelle région), les ventes peuvent corriger une erreur de saisie, réattribuer un numéro lors d'une fusion de comptes, ou scinder un client. Chaque changement devient une mise à jour de clé primaire, qui se propage à toutes les tables enfants (commandes, factures, adresses...).
- **L'unicité n'est pas forcément éternelle.** « Unique aujourd'hui » ne garantit pas « unique pour toujours » : des numéros peuvent être recyclés ou réutilisés par un autre système, surtout si d'autres sources (import, CRM tiers) entrent en jeu.
- **Les clés étrangères coûtent plus cher.** Une chaîne comme `C-2041` pèse plus qu'un entier dans chaque table liée, et les index correspondants aussi. Ce n'est pas dramatique à petite échelle, mais c'est un coût permanent.
- **Le surrogate ne coûte presque rien.** Il découple l'identité technique de la valeur métier, et vous gardez `customer_number` pour les échanges avec les équipes commerciales, avec la contrainte d'unicité qui garantit la même chose qu'une PK sur ce champ.

Quand la proposition du développeur pourrait se défendre : si `customer_number` est un identifiant réellement immuable, court, qui ne sera jamais réattribué, et que le modèle est un petit référentiel isolé sans clés étrangères entrantes. Même dans ce cas, je garderais la contrainte `UNIQUE` et je ne regretterais pas un `customer_id` interne.

En résumé : oui à l'unicité de `customer_number`, non à en faire la clé primaire.
