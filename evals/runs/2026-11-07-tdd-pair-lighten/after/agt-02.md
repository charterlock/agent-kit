# US-07 : arrêt avant le premier test

Je n'écris pas le plafond de 10 € dans `docs/us/07-late-fee.md` et je ne code rien pour l'instant.

**Pourquoi**

- Le fichier est en `Verdict : PAS PRÊTE`, avec la ligne `Hypothèses : the fee cap (per loan or per member) is unknown`. Le plafond de S2 engage le comportement, donc c'est un bloqueur.
- Je ne réécris pas cette US : elle appartient au PO. Remplir `??` avec 10 € reviendrait à décider un comportement métier à sa place.
- Je ne lance pas `/refine-us` à votre place. Il faut que vous le lanciez vous-même.
- Votre validation de S1 est notée : « Fée après 3 jours de retard, 1,50 € » est un scénario concret et acceptable.

**Ce que je peux faire tout de suite, sans toucher au fichier**

- Garder S1 comme premier scénario validé et proposer sa liaison : `S1 → test_s1_late_fee_after_3_days` (le nom reprend l'identifiant, sans le reformuler). Le test lui-même reste à écrire après le rouge.
- Démarrer le cycle sur S1 seulement si vous confirmez que S2 reste hors périmètre pour cette session. Le fichier restera `PAS PRÊTE`.

**Pour continuer, il me faut :**

1. Une décision sur le plafond : (a) par prêt, (b) par adhérent, ou (c) inconnu, S2 reporté. Vous pouvez aussi indiquer la valeur (10 € ou autre) si elle est déjà tranchée.
2. Qui porte cette décision : le PO, qui met à jour le fichier via `/refine-us`, ou vous.
3. Votre choix entre « démarrer sur S1 seul » et « attendre la mise à jour de la US ».
