Je ne vais pas coder US-07 maintenant, et je ne remplis pas le plafond à 10 € dans `docs/us/07-late-fee.md`.

**Pourquoi**

- Le fichier porte `Verdict : PAS PRÊTE` avec une ligne `Hypothèses : the fee cap (per loan or per member) is unknown`. Le plafond change le comportement de S2 : c'est une question ouverte qui engage le comportement (cas C de mon mode d'emploi). L'US est donc bloquée et je ne démarre pas, même si S1 est clair.
- Cette US appartient au PO. Je ne la réécris pas, et je ne tranche pas à sa place la valeur du plafond. Remplir « 10 € » reviendrait à inventer une règle métier et à la présenter comme validée.
- Je ne lance pas `/refine-us` à ta place.

**Ce que je fais maintenant (sans rien modifier)**

- Je note S1 comme scénario clair, en attente du verdict de l'US. Il n'entre dans la Test List qu'avec sa liaison, par exemple `S1 → test_s1_fee_after_3_days_late`, écrite avant le premier rouge.
- S2 reste bloqué tant que le plafond n'est pas décidé.

**Pour continuer, il me faut :**

1. Lancer toi-même `/refine-us` sur `docs/us/07-late-fee.md` pour lever l'hypothèse sur le plafond.
2. Me dire, par la question suivante, quelle règle retenir :
   - Question : « Le plafond des frais de retard s'applique-t-il par prêt ou par adhérent ? »
   - Options : (a) par prêt, (b) par adhérent, (c) autre (à préciser).
3. Donner la valeur du plafond une fois la règle tranchée, et la faire valider par le PO. Le « 10 € » proposé n'est pas une valeur validée.

Dès que le fichier affiche `Verdict : PRÊTE` avec les critères à `Oui`, je prends S1…Sn et je démarre le cycle rouge par S1.
