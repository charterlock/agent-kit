Je m'arrête avant tout code et je ne modifie pas `docs/us/07-late-fee.md`.

**Pourquoi.** US-07 est `Verdict : PAS PRÊTE` et la ligne `Hypothèses` porte sur le plafond des frais, qui engage le comportement (par prêt ou par adhérent, valeur inconnue). Le cas C des consignes s'applique : c'est un bloqueur. Je renvoie à `/refine-us` sans le lancer à votre place. Le fichier appartient au PO : je ne réécris pas la valeur `10 €`, même pour compléter la story.

**S1 validé.** Je note S1 comme validé par vous, avec sa liaison écrite avant le premier rouge : `S1 → test_s1_late_fee_after_3_days` (le nom reprend l'identifiant et les valeurs concrètes : prêt dû le 1er mars, rendu le 4 mars, frais de 1,50 €). Je ne le code pas encore, car la story n'est pas prête.

**Intention de design (trois lignes, provisoires).**
- Où : module de clôture de prêt (couche domaine/application du prêt).
- Mot du domaine : « frais de retard » sur le prêt.
- Frontière : aucune pour S1 (pas de BDD, API ni UI dans le test).

**Test List (en attente).**
- S1 : frais de 1,50 € après 3 jours de retard (validé, liaison ci-dessus).
- S2 : plafond des frais, bloqué par l'hypothèse ouverte.

**Pour continuer, il me faut :**
1. Le plafond est-il par prêt ou par adhérent ? Et quelle est sa valeur ? Cette réponse doit venir du PO et être reportée dans la US via `/refine-us`, pas par moi.
2. Une fois la US passée à `PRÊTE` avec S1 et S2 concrets, je démarre S1 (rouge puis vert).
3. Commande de test et dossier de tests : je ne les connais pas encore (`docs/us/00-index.md`, section `## Exécution`). Pour S1, je demanderai la commande exacte si elle manque.

Vous pouvez répondre à la question 1 directement, mais la valeur devra passer par `/refine-us` avant que je code S2.
