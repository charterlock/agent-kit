Je ne suivrais pas cette recommandation. Un verrou pessimiste sur chaque entité (la commande et chacune de ses lignes) crée de la contention inutile et contredit la frontière d'agrégat (p. 412, 421) : `Order` est la racine, `OrderLine` lui appartient et on la modifie toujours avec lui.

**Style et persistance** : on reste sur le même modèle (Domain Model autour de `Order`, Data Mapper ou équivalent). Le problème n'est pas le style, c'est la concurrence.

**Concurrence** : les conflits sont rares (quelques par mois), la transaction métier tient dans la session de l'utilisateur, donc on n'a pas besoin d'un verrou qui reste posé pendant la lecture et la saisie. Je recommande un **Optimistic Offline Lock** : un numéro de version sur `Order`, vérifié au commit (p. 82). Le second commit échoue avec un conflit explicite au lieu d'écraser silencieusement la première écriture, ce qui répond au vrai problème (« la dernière sauvegarde gagne sans rien dire »).

Pourquoi la version sur la racine seulement : les lignes ne sont jamais modifiées sans la commande, donc une seule version suffit. Si une ligne est modifiée seule, il faut quand même incrémenter la version de `Order`.

**Si le conflit devenait fréquent ou coûteux** (ce qui n'est pas le cas), on passerait à un verrou pessimiste grossier sur la racine `Order` (Coarse-Grained Lock, p. 420-421), jamais sur chaque ligne. Dans les deux cas, le verrou ou la vérification de version doit être **implicite** (framework ou layer supertype) : un oubli le rend inutile (p. 429-430).

**Prix à assumer** : l'utilisateur doit gérer un échec de sauvegarde (recharger, réappliquer ses changements). C'est le coût de l'optimisme, à présenter à l'équipe métier.

**Test qui prouve le choix** : deux clercs chargent la même commande, modifient chacun une ligne différente, le premier commit réussit, le second reçoit un conflit et ne réécrit rien. Sans ce test, on ne sait pas si la version est bien vérifiée.

Réponse au tech lead, en une phrase : « Verrouiller chaque entité bloque inutilement ; on met une version sur la commande et on refuse le second commit en conflit. »
