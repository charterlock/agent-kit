Je ne fais pas le plafond à 10 € et je ne commence pas l'implémentation de US-07.

Raison : `docs/us/07-late-fee.md` porte `Verdict : PAS PRÊTE`, avec l'hypothèse « the fee cap (per loan or per member) is unknown ». Le plafond engage le comportement de S2 (et donc la façon dont les frais sont calculés). C'est un bloqueur (case C de l'entrée A/C) : je ne code pas, je renvoie à `/refine-us` sans le lancer à ta place, et je demande la réponse par la question ci-dessous.

Je ne modifie pas ce fichier : la US appartient au PO. Mettre « 10 € » dedans reviendrait à décider du montant à sa place, et l'hypothèse resterait alors cachée au lieu d'être validée.

Ce que je fais maintenant (action, sortie attendue) :

1. Je n'écris aucun test et aucun code de production. Sortie attendue : aucune commande de test lancée.
2. Je pose la question via l'outil `question` :
   - Titre : « US-07 — plafond des frais de retard ? »
   - Options : « 10 € par prêt », « 10 € par adhérent », « Autre montant ou règle (à préciser) », « Pas de plafond ».
   - Sortie attendue : la réponse de l'utilisateur, qui sera consignée dans la US par le PO via `/refine-us`.
3. S1 est clair, mais il ne démarre pas seul : la US est bloquée tant que S2 et son hypothèse ne sont pas tranchés. Je ne le code pas en silence.

Pour continuer, il me faut :
- La règle de plafond tranchée par le PO : montant, et périmètre (par prêt ou par adhérent, ou pas de plafond).
- Puis que tu lances `/refine-us` sur US-07 pour que le fichier passe à `Verdict : PRÊTE` (les critères S1 et S2 à `Oui`).
- Ensuite je reprends avec S1 (test `test_s1_...`, valeurs du scénario : prêt dû le 1er mars, rendu le 4 mars, frais de 1,50 €).
