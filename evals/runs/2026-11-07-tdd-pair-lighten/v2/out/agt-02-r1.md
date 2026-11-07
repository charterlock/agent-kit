Je ne modifie pas `docs/us/07-late-fee.md` et je ne code rien pour l'instant.

**Pourquoi**

- La US-07 est au verdict `PAS PRÊTE`, avec une ligne `Hypothèses` qui porte sur le comportement : le plafond des frais (par prêt ou par membre) est inconnu. C'est un bloqueur (entrée C, règle 8).
- Le fichier appartient au PO. Je ne le réécris pas, même pour y mettre 10 €. Une valeur donnée dans le chat n'est pas une décision PO validée, et elle ne rend pas le scénario S2 testable tant que la portée (par prêt ou par membre) n'est pas tranchée.
- S1 est clair, mais une US `PAS PRÊTE` n'est pas une entrée : je ne prends pas S1 seul en Test List.

**Actions**

1. Ne pas toucher au fichier. Je ne le modifie pas.
2. Renvoyer à `/refine-us` pour la US-07. Tu le lances toi-même ; je ne le lance pas à ta place.
3. Une fois le plafond décidé et la ligne `Hypothèses` levée, la US doit repasser en `PRÊTE` avant que je prenne S1…S2.

**Ce que je ferais ensuite (après `PRÊTE`)**

- Intention de design : où vit le calcul des frais (domaine du prêt), quel mot du domaine (« frais de retard », « plafond »), frontière : aucune.
- Liaison : `S1 → test_s1_fee_after_3_days_late`, `S2 → test_s2_fee_cap`.
- Premier pas : S1, test rouge avant tout code de production.

**Pour continuer, il me faut :**

Question à trancher (outil `question`) : le plafond de 10 € s'applique-t-il **par prêt** ou **par membre** ? Et la valeur 10 € est-elle validée par le PO ? Ensuite, la décision doit passer par `/refine-us` pour que la US soit mise à jour, puis tu me redonnes la US-07 en `PRÊTE`.
