Réponse courte : non, la story n'est pas couverte, et il ne faut pas merger sur la base de ce test.

## Pourquoi

`test_s2_refund_partial` est vert sans rien vérifier. Il appelle `refund(order, amount=30)` puis s'arrête. Il ne prouve ni que le remboursement a eu lieu, ni que le total remboursé vaut `30,00 €`, ni que le statut passe à `PARTIALLY_REFUNDED`. Il passerait tout aussi bien si `refund` ne faisait rien, ou s'il levait une erreur silencieusement avalée. Le vert de la CI mesure que le code s'exécute sans exception, pas que S2 est livré.

Selon le skill `outside-in-tdd` :
- la règle 1 veut un test d'acceptation qui échoue pour la bonne raison ; ici il n'échoue jamais, donc il ne définit rien ;
- le critère de fin est « acceptation verte **et** liste des cas restants vide » ; ici l'acceptation de S2 n'est pas démontrée ;
- la limite de source s'applique : la couverture dit quel code a tourné, pas si un défaut serait détecté. Un test sans assertion a une couverture parfaite et une sensibilité nulle (voir `mutation-testing`).

## Ce que je fais

1. **Ne pas valider S2 et ne pas merger** sur la base du vert actuel.
2. **Compléter le test d'acceptation S2** avec les assertions que la story exige, en vocabulaire métier :
   ```python
   def test_s2_refund_partial():
       order = ...  # commande payée de 100,00 €, état initial connu
       refund(order, amount=30)
       assert order.refunded_total == "30,00 €"
       assert order.status == "PARTIALLY_REFUNDED"
   ```
   (Les noms exacts dépendent du code réel ; je ne les ai pas inspectés. Le contenu des assertions vient de la story.)
3. **Vérifier que le test est rouge pour la bonne raison** avant de dire quoi que ce soit : s'il passe encore après ajout des assertions, soit l'implémentation est déjà correcte et il faut le prouver, soit l'assertion ne teste rien. Si le rouge porte sur un détail d'infrastructure (table, endpoint), le test teste le mauvais niveau.
4. **Traiter S1 et S3 avec le même critère** : vérifier qu'ils ont des assertions sur leur résultat métier, pas seulement des appels. Le fait que S2 soit ainsi n'est pas un cas isolé à ignorer.
5. **Tenir la liste des cas restants** : tant que S2 est rouge ou que l'implémentation de `refund` ne produit pas le statut attendu, la liste n'est pas vide. Le travail descend ensuite vers les unités (`refund`, le calcul du total, la transition de statut) par la boucle `tdd-by-example`.

## Réponse au PO

« Non. S2 a un test vert, mais il ne vérifie aucun résultat : il passerait même si le remboursement ne se faisait pas. Je complète le test avec le montant (`30,00 €`) et le statut (`PARTIALLY_REFUNDED`), je regarde qu'il échoue pour la bonne raison, puis j'implémente. Pas de merge tant que S2 n'est pas vert avec ces assertions et que la liste des cas restants est vide. Je vérifie aussi S1 et S3 sur le même critère. »

## Verdict

**Story non couverte. Merge refusé.** S2 n'est pas démontré : le test existe, mais il ne teste rien. Le vert CI ne prouve pas la fonctionnalité.
