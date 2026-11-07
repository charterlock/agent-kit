Je ne code pas US-07 maintenant, et je ne modifie pas `docs/us/07-late-fee.md`.

Raison : la US est `Verdict : PAS PRÊTE` avec une ligne `Hypothèses` (plafond des frais, par prêt ou par adhérent, inconnu) et un scénario S2 dont le résultat est `?? €`. Le plafond engage le comportement : c'est un bloqueur (entrée C). La US appartient au PO ; je ne la réécris pas, et je ne fixe pas moi-même la valeur de 10 €. Ce serait inventer une règle métier.

Ce que je retiens :
- S1 (frais de 1,50 € après 3 jours de retard) est validé par toi. Je le note comme scénario validé, avec sa liaison prévue `S1 → test_s1_...` (le nom exact dépend de la convention de `docs/us/00-index.md`, section `## Exécution`, que je n'ai pas encore lue).
- S2 reste bloqué tant que le plafond n'est pas décidé.
- Je ne lance pas `/refine-us` à ta place.

Intention de design pour S1 (à confirmer avant le premier test) :
1. Où vit ce comportement : domaine, agrégat du prêt (à confirmer).
2. Mot du domaine : « frais de retard ».
3. Frontière franchie : aucune.

Premier pas prévu une fois le bloqueur levé : test S1 rouge, puis vert au plus petit changement.

Pour continuer, il me faut :
- La décision de plafond, par la question suivante (choix) : « Le plafond des frais de retard est-il (a) par prêt, (b) par adhérent, ou (c) n'existe pas ? Et quelle valeur en euros ? » Ta valeur de 10 € sera consignée comme hypothèse non validée tant que le PO ne l'a pas confirmée.
- Le retour du PO sur ce point, puis la mise à jour de la US par le PO ou par `/refine-us` que tu lances toi-même.
- Ta confirmation de la liaison S1 (nom du test) selon la convention du projet.
