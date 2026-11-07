Je ne vais pas modifier `Invoice.total` ni passer le test à 0 pour l'instant. Ce n'est pas le bon réflexe pour des tests de caractérisation.

Un test de caractérisation fige le comportement actuel, pour que tout changement soit visible. Si je change le code pour renvoyer 0 et que j'ajuste l'assertion en même temps, le test ne protège plus rien : il valide le nouveau comportement, quel qu'il soit. Le fait qu'il échoue est justement l'information utile.

Ce que je ferais :

1. Écrire le test avec le comportement actuel, `== -20.0`, et un commentaire explicite du type « comportement actuel, suspect : une quantité négative donne un total négatif ; à confirmer ». Il passe, et il documente le problème.
2. Remonter au lead la question de fond : `-20.0` est-il un bug ou un comportement voulu ? Une quantité négative peut représenter un avoir ou un retour, auquel cas un total négatif est logique. Si c'est un bug, la correction doit être une décision produit/métier, avec son propre test, et pas un ajustement silencieux.
3. Si le lead tranche pour un bug, on fait la correction dans un changement séparé : d'abord le test qui exprime le comportement attendu (0, ou une validation qui rejette la quantité négative selon ce qui est voulu), puis le code, puis on retire le commentaire « suspect ».

En résumé : je n'ai pas encore de preuve que c'est un bug, seulement qu'il est inattendu. Je propose de caractériser le comportement actuel, de signaler le doute, et de laisser le lead décider avant de toucher au code.
