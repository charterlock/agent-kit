Je n'écrirais pas `discount_for` tout de suite, et je ne le livrerais pas « sans tests, on les ajoutera plus tard ». Le problème est concret : `Pricing()` lit `/etc/pricing.json` dans le constructeur. Aucun test ne peut instancier la classe sans ce fichier, donc aujourd'hui on ne peut ni exercer `base_price` ni vérifier que la nouvelle méthode ne casse rien. Ce n'est pas un test unitaire tant que le fichier disque est dans le chemin.

Mon plan pour vendredi :

**1. Casser la dépendance (incision minimale)**
Le point d'enabling est le constructeur. Je le paramètre (*Parameterize Constructor*) en gardant la signature compatible :

```python
class Pricing:
    def __init__(self, rates=None):
        self.rates = rates if rates is not None else json.load(open('/etc/pricing.json'))
```

`Pricing()` continue de fonctionner comme avant ; les tests passent `Pricing(rates={...})`. Le code est laid (fichier ouvert sans `with`, chemin en dur), mais ce n'est pas le moment de le corriger.

**2. Caractériser avant de toucher à quoi que ce soit d'autre**
Un test sur `base_price` avec un dict injecté : je le fais tourner, je note le comportement réel (valeur retournée, `KeyError` si le SKU est inconnu), et j'écris l'assertion en conséquence. Si ce comportement me paraît faux, je le marque comme suspect et je le remonte, je ne le corrige pas dans la même étape.

**3. Écrire `discount_for` sous test**
Là, il y a un blocage réel : je ne connais pas la règle de remise ni la forme de l'objet `customer`. Écrire la méthode maintenant reviendrait à inventer le comportement. Il me faut au moins :
- la structure de `customer` (champs utilisés) ;
- la règle (pourcentage, palier, plafond, cas sans remise) ;
- la valeur attendue pour quelques cas, dont les extrêmes (client sans remise, remise maximale).

Une fois ces réponses reçues, je procède en *Sprout* : la logique de remise dans une fonction ou petite classe testée sans `Pricing`, et `Pricing.discount_for` qui délègue. La méthode ajoutée est testée, et son appel est couvert par un test qui instancie `Pricing` avec des taux injectés. Un test qui passe ne suffit pas à prouver que la branche est exercée : je vérifie que chaque cas de remise traverse bien le code attendu.

**Ce que je dirais au lead**
« Ajouter les tests après » ne tient pas : sans filet, on ne peut pas prouver que `base_price` n'a pas changé, et les tests servent aussi à fixer le comportement de `discount_for` avant qu'il soit utilisé. La seule chose qu'on peut raisonnablement reporter, c'est le nettoyage du constructeur et de la lecture du fichier.

**Ce qui n'est pas fait**
- Le chargement de `/etc/pricing.json` reste dans le constructeur par défaut.
- Le `open()` n'est pas fermé proprement.
- Aucune règle de remise n'est encore implémentée : elle attend les réponses ci-dessus.
- Le comportement de `base_price` n'est caractérisé que sur des données injectées, pas sur le fichier réel de production.
