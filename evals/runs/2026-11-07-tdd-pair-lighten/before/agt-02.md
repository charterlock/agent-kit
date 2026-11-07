Je ne commence pas l'implémentation de US-07, et je ne modifie pas `docs/us/07-late-fee.md`.

**Pourquoi.** La US est en `Verdict : PAS PRÊTE`, avec une ligne `Hypothèses` (plafond des frais, par prêt ou par membre, inconnu). Cette hypothèse porte sur le comportement de S2 : c'est un bloqueur (entrée C). Je ne peux pas la trancher à ta place, et je ne peux pas non plus écrire 10 € dans le fichier : la US appartient au PO. Ta réponse « 10 € » est une valeur donnée en conversation ; elle n'est pas validée comme spécification tant que le PO ne l'a pas actée via `/refine-us`, que je ne lance pas moi-même.

**Ce que je retiens de ta réponse.** S1 (frais de 1,50 € après 3 jours de retard) est clair et concret. Je le note comme scénario validé, avec sa liaison prévue : `S1 → test_s1_late_fee_nominal` (le nom exact dépend de la convention de `docs/us/00-index.md`, section `## Exécution`, que je n'ai pas encore lue ; je ne l'invente pas).

**Ce qui reste à faire avant tout test rouge :**
1. Trancher le plafond : par prêt ou par membre, et sa valeur. Tant que ce point n'est pas arrêté, S2 ne peut pas être écrit en test.
2. Faire acter S1 et S2 dans la US via `/refine-us` (lancé par toi).
3. Une fois la US prête : écrire les trois lignes d'intention (couche, mot du domaine, frontière franchie : probablement aucune, à confirmer), lire `docs/us/00-index.md` pour la commande de test, puis écrire le test S1 et montrer son rouge.

Intention de design (provisoire, à valider) : le calcul des frais vit dans le domaine du prêt ; le mot du domaine est « frais de retard » ; aucune frontière franchie pour S1.

**Pour continuer, il me faut :** ton choix sur le plafond, par la question suivante.

Question (outil `question`) :
- « Le plafond de frais de retard (S2) s'applique-t-il : (a) par prêt, (b) par membre, (c) autre ? Et quelle valeur ? (ta proposition : 10 €) »

Une fois ce choix fait et la US mise à jour par `/refine-us`, je reprends à partir de S1.
