Non, je ne garderais pas le commentaire tel quel. Il est clair, mais il compense une fonction dont le nom ne dit rien de la règle : c'est le code qu'il faut changer, pas le commentaire qu'il faut garder.

Le symptôme : dans `shipping(order)`, la condition de livraison gratuite est mêlée au calcul du montant, et seul le commentaire dit ce qu'elle signifie. Un lecteur doit relire la condition pour savoir ce que fait la fonction.

La règle : un commentaire qui explique un bloc se remplace par une fonction ou une variable nommée (clean-code, règle 2 ; arbre de décision : « commentaire qui explique un bloc »).

Le changement minimal : extraire la condition dans une fonction nommée par son intention, et supprimer le commentaire.

```python
def qualifies_for_free_shipping(order):
    return order.customer.tier == 'premium' and order.total > 100

def shipping(order):
    if qualifies_for_free_shipping(order):
        return 0
    return 5
```

Le comportement ne change pas : même condition, mêmes valeurs de retour. Je n'ai pas lancé de tests (aucune commande exécutée ici) ; si le projet a des tests sur `shipping`, il faut les relancer pour confirmer.

Ce qui n'a pas été touché : les constantes `100` et `5` restent en dur. Les nommer (`FREE_SHIPPING_THRESHOLD`, `STANDARD_SHIPPING`) serait une amélioration légitime, mais elle dépasse le besoin ici. La règle « premium » est une règle métier : si elle grossit, elle relève de `ddd` plutôt que de cette fonction.
