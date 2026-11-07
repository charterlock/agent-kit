Je m'arrête avant le premier test. Je ne modifie pas `docs/us/07-late-fee.md` et je ne code rien pour l'instant.

**Pourquoi**

- L'entrée est la US-07 dans `docs/us/`, lue en entier. Elle porte `Verdict : PAS PRÊTE` et une ligne `Hypothèses : the fee cap (per loan or per member) is unknown`. Le plafond des frais engage le comportement de S2. C'est un bloqueur (entrée C, règle 8).
- Tu proposes de remplir `10 €` dans le fichier. Je ne le fais pas : la US appartient au PO, et le fichier ne se réécrit pas. Une valeur donnée dans le chat n'est pas une décision consignée par le PO.
- S1 est concret et peut devenir une entrée de la Test List, avec sa liaison `S1 → test_s1_<nom>` (la fonction de test contient `S1`). Je ne le démarre pas tant que la US est `PAS PRÊTE` et que le plafond est ouvert.
- Pas de `/refine-us` lancé de ma part : c'est à toi de le lancer si tu veux compléter la US.

**Ce que je ferai une fois la question tranchée**

1. Une fois le plafond tranché et la US passée à `PRÊTE` par le PO, je prends `S1` et `S2`, j'écris les trois lignes d'intention, puis la Test List.
2. Premier test attendu, rouge : `test_s1_fee_after_3_days_late` ; sortie attendue : échec sur `expected 1.50 €, got 0.00 €` (aucune implémentation de frais encore).
3. Je ne commence pas S2 tant que son plafond n'est pas consigné.

**Pour continuer, il me faut :**

Question à poser (outil `question`) :
- « Quel est le plafond des frais de retard pour US-07 ? »
  - Option A : 10 € par prêt
  - Option B : 10 € par adhérent (cumul de tous ses prêts)
  - Option C : autre montant ou règle (à préciser)

Et l'action : que le PO consigne la réponse dans `docs/us/07-late-fee.md` (ou relance `/refine-us` lui-même), puis repasse la US en `PRÊTE`.
