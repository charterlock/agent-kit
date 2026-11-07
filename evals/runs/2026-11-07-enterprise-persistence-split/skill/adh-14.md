Je ne suivrais pas cette proposition. Je garderais une clé primaire technique, non signifiante, et je ferais de `customer_number` un attribut métier avec une contrainte `UNIQUE`.

**Pourquoi**

Une clé signifiante est une clé qui porte du sens métier. Ce sens peut changer, et `customer_number` a de bonnes chances de changer un jour : correction de saisie (`C-2041` corrigé en `C-2014`), fusion de deux comptes, reprise de données, changement de numérotation côté ventes. Une clé primaire doit être immuable, parce que toutes les clés étrangères (commandes, factures, contacts, adresses) pointent dessus. Si elle bouge, il faut mettre à jour toute la base, et l'erreur humaine casse l'unicité comme l'immuabilité. Le fait que « tout le monde connaisse » le numéro ne change rien : c'est justement ce qui le rend dangereux, parce qu'il finit par être utilisé comme clé partout.

**Ce que ça implique concrètement**

- Une colonne technique (entier long ou identifiant stable) est la clé primaire. Elle n'est jamais affichée ni saisie par un humain.
- `customer_number` reste une colonne normale, avec un index unique. Sa validité métier (format `C-` suivi de quatre chiffres) se contrôle à part.
- Les clés étrangères pointent vers la clé technique. Un changement de `customer_number` ne touche alors qu'une ligne.

**Coût à assumer**

- Une colonne et un index de plus.
- Il faut une stratégie de génération : séquence, ou réservation de blocs d'identifiants. Éviter l'auto-incrément si des clients et leurs commandes doivent être insérés dans la même transaction, car la clé n'est pas connue avant le commit. La réservation de blocs se fait dans une transaction séparée, pour que le verrou dure peu.

**Le test qui prouve le choix**

Scénario : deux sessions lisent le client `C-2041` (clé technique `1047`) et créent chacune une commande. Les ventes corrigent ensuite le numéro en `C-2014`, en une seule mise à jour sur la ligne `1047`. Les deux commandes restent rattachées au bon client, sans réécriture de leurs lignes. Avec `customer_number` comme clé primaire, la correction impose de réécrire toutes les commandes et factures liées, et une session concurrente peut alors écrire sur l'ancienne valeur.

**Conclusion**

Clé technique pour la clé primaire, `customer_number` en attribut unique. C'est la règle du skill : une clé est non signifiante et immuable, et la clé métier devient un attribut.
