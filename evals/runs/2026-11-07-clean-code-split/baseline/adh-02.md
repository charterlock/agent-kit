Oui, tu peux garder le commentaire. Il décrit bien ce que fait le code : un client `premium` avec une commande strictement supérieure à 100 paie 0 de livraison, et tous les autres cas paient 5. La condition `and` et l'opérateur `>` correspondent au mot « over ».

Deux petites remarques avant de passer à autre chose :

- Le commentaire ne mentionne pas le cas par défaut (5). Si la règle évolue, il vaut mieux le signaler aussi, par exemple : « sinon, 5 ».
- Un commentaire peut vieillir sans que personne le remarque. Si tu as des tests sur `shipping`, ils sont une meilleure garantie que la règle est respectée que le commentaire lui-même.

Je ne sais pas ce que tu entends par « this method is late ». Si tu veux dire que la méthode est appelée tardivement dans le parcours (par exemple après les taxes ou au moment du paiement), ça ne change pas la règle décrite par le commentaire, mais ça peut valoir la peine de le préciser dans le commentaire si ça influence le résultat.
