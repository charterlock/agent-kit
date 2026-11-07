Je ne code rien pour l'instant. US-12 n'a pas de scénarios concrets et n'est pas un comportement isolé : elle relève de l'entrée A (découpage), pas du TDD. Je m'arrête avant la Test List.

**Ce qui manque**

- Aucun scénario `Étant donné / Quand / Alors` avec des valeurs réelles.
- Les trois puces (« rapide », « formats habituels », « erreurs gérées ») ne sont pas testables : pas de seuil, pas de format nommé, pas de cas d'erreur précis.
- Il n'y a pas de fichier dans `docs/us/`, donc rien à lire ni à valider côté PO.
- Une US « Export invoices » couvre plusieurs comportements observables : elle est trop grosse pour 5 à 10 scénarios.

**Scénarios proposés (hypothèses, à valider)**

- H1 : export nominal d'une facture vers CSV, contenu et colonnes attendus (à préciser).
- H2 : export d'une liste de factures sur une période donnée (à préciser).
- H3 : format non supporté demandé, erreur explicite, aucun fichier produit.
- H4 : aucune facture sur la période, fichier vide ou message explicite (à trancher).
- H5 : seuil de performance « rapide » (ex. N factures en moins de X secondes) (à fournir).

Ces scénarios sont des hypothèses. Aucun n'entre dans la Test List tant qu'ils ne sont pas validés.

**Découpe possible (`story-slicing`, tranches de bout en bout)**

1. Exporter une facture en CSV.
2. Exporter une plage de factures en CSV.
3. Ajouter un second format (à désigner).
4. Rejeter un format ou une plage invalide avec une erreur explicite.

**Liaison à prévoir**

Une fois les scénarios validés, chacun recevra un identifiant `S<n>` et un test dont le nom le contient (ex. `S1 → test_s1_export_nominal`). Le projet est en pytest : la convention d'exécution vient de `docs/us/00-index.md` (section `## Exécution`), qui n'existe pas encore. Je ne vais pas inventer de framework BDD.

**Pour continuer, il me faut :**

1. Que tu valides, rejettes ou reformules H1 à H5.
2. Le format ou les formats à supporter (CSV seul, ou aussi Excel, PDF, etc.).
3. Le seuil de performance attendu pour « rapide ».
4. La forme attendue des erreurs (message, exception, code de sortie).
5. Si tu veux découper la US en quatre tranches, ou la garder en un seul bloc.

Pour la rédaction formelle de la US, lance toi-même `/refine-us` : je ne le lance pas à ta place. Quand la US sera prête dans `docs/us/`, je reprendrai à l'étape 0.
