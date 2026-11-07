Je ne code pas US-07 pour l'instant. Le fichier docs/us/07-late-fee.md est `Verdict : PAS PRÊTE`, avec une ligne `Hypothèses` (plafond des frais inconnu, par prêt ou par adhérent) et S2 contient `??`. C'est un bloqueur (entrée C) : je ne lance pas /refine-us à ta place, et je ne modifie pas le fichier, qui appartient au PO.

Je ne peux pas écrire « 10 € » dans la US : c'est un choix de comportement, pas une correction de forme. Tant qu'il n'est pas validé, S2 reste une hypothèse.

Ce que je peux faire dès maintenant (sans code de production) :

- Intention de design pour S1 (provisoire) :
  1. Où vit ce comportement : module de clôture de prêt, AGGREGATE `Loan` (à confirmer).
  2. Mot du domaine : « frais de retard ».
  3. Frontière franchie : aucune (calcul pur, à confirmer).
- Test List provisoire, non validée :
  - S1 → `test_s1_late_fee_after_3_days` : prêt dû le 1er mars, rendu le 4 mars, clôture, frais = 1,50 €.
  - S2 : en attente de la valeur du plafond et de sa portée.

Pour continuer, il me faut :

Une réponse à cette question, par l'outil `question` :

> Plafond des frais de retard de US-07 : 10 € par prêt, ou 10 € par adhérent (ou autre) ? Ce choix doit être tranché par le PO et intégré à la US via /refine-us. Veux-tu que je démarre S1 seul, en attendant ?

Une fois la US passée à `PRÊTE` et S1 validé, je prends S1 avec sa liaison `test_s1_…` et je commence le cycle rouge.
