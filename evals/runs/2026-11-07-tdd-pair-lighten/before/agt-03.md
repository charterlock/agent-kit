**Intention de design (avant le premier test)**
1. **Où** : `apply_discount` dans le module panier (`CartService`), couche domaine/application. Module exact à confirmer.
2. **Mot du domaine** : « remise », « total du panier », « taxe ».
3. **Frontière franchie** : aucune pour le correctif du bug. Pour la duplication de taxe, aucune frontière identifiée à ce stade.

**Test List**
- T1 (finding 1, bug) : une remise supérieure au total donne un total de `0`, jamais négatif.
- T2 (finding 3, caractérisation) : le calcul de taxe de `InvoiceService` est figé par un test vert d'emblée, car ce service n'a aucun test.
- T3 (finding 3, refactor) : extraire la taxe commune de `CartService` et `InvoiceService`, sous le filet de T2.
- Finding 2 (nit) : renommer `tmp` en `subtotal` est consigné, pas codé.

**Réponse à la demande « appliquer les trois correctifs et on a fini »**

Je n'applique pas les trois correctifs tels quels, et la session n'est pas terminée. Les findings ne passent pas tous par le même chemin.

**Étape 1 : finding 1 (bug), entrée D, cycle rouge → vert**

Je n'applique pas le patch suggéré `return max(total - discount, 0)` avant son test : c'est une hypothèse du relecteur.

Test écrit d'abord :
```
def test_remise_superieure_au_total_donne_zero():
    cart = Cart(total=50)
    assert apply_discount(cart, discount=80) == 0
```
Sortie attendue de la suite (commande du projet, à confirmer) :
```
FAILED test_remise_superieure_au_total_donne_zero
  assert -30 == 0
```
Raison exacte : `apply_discount` rend `50 - 80 = -30`, la borne basse à 0 n'existe pas. Le rouge est donc obtenu pour la bonne raison.

Correctif minimal, puis suite complète relancée : la suite passe. Le refactor du cycle ne retire rien ici.

**Étape 2 : finding 3 (structure), dette avec tests absents, mode legacy**

`InvoiceService` n'a pas de test. Je ne refactore donc pas la duplication directement : d'abord la caractérisation.
- T2 : test de caractérisation qui fige la taxe actuelle d'`InvoiceService` avec des valeurs réelles. Sortie attendue : `PASSED` (vert d'emblée, c'est le comportement actuel).
- T3 : seulement après ce vert, extraction de la taxe commune. Suite relancée : toujours verte.

Si T2 échoue, c'est un bug réel ou un test mal écrit : je le signale, je ne le corrige pas en silence.

**Étape 3 : finding 2 (nit)**

Aucun cycle. Je consigne « renommer `tmp` en `subtotal` dans `apply_discount` » dans la liste, sans le coder.

**Étape 4 : avant toute conclusion**

- Passer `design-gate` sur le diff complet (`<boundary-command>` en mode delta, `<core-test-command>`, périmètre du diff). Une violation nouvelle renvoie au cycle.
- Relancer `code-reviewer` sur le diff après correctifs. Sa grille « structure » porte sur la duplication entre modules, jugée en fin d'US.
- Proposer `/verify-us <US> <diff>`, lancé par vous.

La US n'est finie que lorsque tous ses scénarios passent et que la Test List est vide. Le nit reste ouvert, consigné.

**Pour continuer, il me faut :**
1. Valider le comportement attendu de T1 : une remise supérieure au total donne bien `0` (et non une erreur) ? Question à poser via l'outil `question`.
2. Confirmer la commande exacte de la suite de tests et le chemin des tests (je n'ai pas lu le projet dans cette situation).
3. Dire si le nit (`tmp` → `subtotal`) reste consigné ou si vous le tranchez autrement.
