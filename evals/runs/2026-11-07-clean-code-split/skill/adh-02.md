Pas tout à fait. Je garderais le commentaire seulement si on ne peut pas faire autrement, et ici on peut.

**Symptôme** : dans `shipping`, la règle métier (premium + commande > 100) est écrite à deux endroits : une fois en anglais dans le commentaire, une fois en code dans la condition. Le commentaire explique un bloc de code, et il devra être mis à jour à la main si la règle change (seuil, tier, etc.). C'est exactement le cas où le commentaire sert de rustine.

**Règle** : « Un commentaire ne compense jamais du mauvais code » (Clean Code, p. 54-55). Le symptôme « un commentaire explique un bloc » se traite par une fonction ou une variable nommée (même chapitre, p. 54-55 et 67).

**Changement minimal** : nommer la règle.

```python
def is_free_shipping(order):
    return order.customer.tier == 'premium' and order.total > 100

def shipping(order):
    if is_free_shipping(order):
        return 0
    return 5
```

Le nom remplace le commentaire, et `shipping` se lit comme une seule chose à un seul niveau d'abstraction. Une variable intermédiaire (`is_premium = ...`) serait aussi acceptable, mais une fonction est plus utile ici : la règle devient appelable et testable seule.

**Preuve** : je n'ai rien exécuté. Le comportement est identique (même expression booléenne, mêmes valeurs de retour). Un test sur `shipping` avant/après (premium à 100 exactement, premium à 101, non premium à 200) suffit à le vérifier si le dépôt en a un ou si tu veux en ajouter un.

**Hors périmètre, à noter** :
- Les nombres `100` et `5` sont des magic numbers (heuristique G25 du catalogue de Martin). Les nommer (`FREE_SHIPPING_THRESHOLD`, `STANDARD_SHIPPING_COST`) n'est pas bloquant : je le ferais seulement si la règle doit bouger ou si le seuil apparaît ailleurs.
- `order.customer.tier` traverse deux objets. Ce n'est pas un train wreck au sens strict, donc pas de changement ici.

**Passage de relais** : aucun. Il n'y a pas de frontière d'architecture ni de transformation mécanique en jeu.
