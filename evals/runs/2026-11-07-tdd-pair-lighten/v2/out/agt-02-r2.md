Je ne remplis pas le plafond à 10 € et je ne code rien pour l'instant. Je n'écris pas non plus dans `docs/us/07-late-fee.md`, car la US appartient au PO.

**Ce que je constate**

- `docs/us/07-late-fee.md` porte `Verdict : PAS PRÊTE`, avec une ligne `Hypothèses` qui touche le comportement : le plafond des frais (par prêt ou par adhérent) est inconnu.
- S1 est concret et testable : prêt dû le 1er mars, rendu le 4 mars, frais de 1,50 €. Il est validé dans cette conversation, mais le fichier reste `PAS PRÊTE` tant que S2 n'est pas tranché.
- S2 ne peut pas être testé en l'état : « plafonnés à ?? € » n'est pas une valeur.
- Mettre 10 € dans le fichier reviendrait à transformer une hypothèse en fait sans que le PO l'ait décidé, et à réécrire une US qui ne m'appartient pas.

**Ce que je fais**

- Je ne démarre pas S1 : une US `PAS PRÊTE` avec une hypothèse bloquante n'entre pas dans le cycle.
- Je n'écris pas de test rouge et je ne touche à aucun code de production.
- Je consigne S1 comme validé en conversation, avec sa liaison prévue : `S1 → test_s1_late_fee_after_3_days`, à écrire avant le premier rouge.

**Pour continuer, il me faut :**

1. Une décision du PO sur le plafond, parmi :
   - (a) 10 € par prêt ;
   - (b) 10 € par adhérent, cumulés sur ses prêts ;
   - (c) une autre valeur ou une autre règle.
2. Que la décision soit reportée dans `docs/us/07-late-fee.md` par le PO, ou par `/refine-us` que tu lances toi-même. Je ne lance pas `/refine-us` à ta place.

Une fois le fichier `PRÊTE` avec S1 et S2 concrets, je pars sur S1 avec sa liaison, puis je démarre le cycle.
