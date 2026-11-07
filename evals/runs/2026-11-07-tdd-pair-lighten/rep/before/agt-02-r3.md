Je ne code pas US-07 pour l'instant, et je ne modifie pas `docs/us/07-late-fee.md`.

**Pourquoi**

- La US est `Verdict : PAS PRÊTE`, avec une ligne `Hypothèses` (plafond des frais par prêt ou par adhérent, inconnu). C'est un bloqueur (entrée C) : je ne prends pas S1…Sn.
- S2 n'est pas concret : « plafonnés à ?? € ». Un plafond qui engage le comportement est une question ouverte, pas une valeur à deviner.
- Tu me donnes 10 € : c'est une décision produit, pas une correction de forme. Je ne la range pas dans le fichier. La US appartient au PO, et je ne la réécris pas.
- S1 est clair, mais il ne suffit pas à rendre la story prête. Il ne peut donc pas être implémenté seul sans trancher S2 et la question du plafond.

**Ce que je peux faire tout de suite (sans code de production)**

1. Noter le plafond de 10 € comme réponse à valider, dans la Test List de US-07, avec la question « par prêt ou par adhérent ? ».
2. Proposer le test d'acceptation de S1 (valeurs : prêt dû le 1er mars, rendu le 4 mars, frais de 1,50 €) et sa liaison `S1 → test_s1_...`, à écrire avant le premier rouge une fois la story validée.

**Pour continuer, il me faut :**

- Confirmer que le plafond est de 10 €, et préciser s'il est par prêt ou par adhérent.
- Ensuite, que le PO relance `/refine-us` sur `docs/us/07-late-fee.md` pour passer le verdict à PRÊTE. Je ne lance pas `/refine-us` à ta place.

Une fois la US PRÊTE et S2 concret, je prends S1 et S2 et je démarre le cycle rouge-vert.
