Je m'arrête ici sur le point d'arrêt (1) : un scénario découvert en chemin doit être validé avant d'être codé (règle 10). Je n'écris pas de code pour ce cas.

**Ce que je fais maintenant (sans outil, descriptif) :**

1. **Je ne touche pas au code de production.** S2 reste en cours, je ne modifie aucun modèle pendant la barre rouge de S2 (règle 3). S1 reste vert.
2. **Je consigne le scénario découvert** sur la Test List, sous l'identifiant suivant, marqué « hypothèse, non validé » :
   - **S3 (hypothèse)** : Étant donné une commande payée par carte cadeau, quand un remboursement est émis, alors le montant revient sur la carte cadeau, et non sur la carte bancaire.
   - Liaison proposée, à écrire avant tout rouge si validé : `test_s3_refund_gift_card_goes_back_to_gift_card`.
   - Valeurs concrètes manquantes : montant de la commande, montant remboursé, cas d'un paiement mixte carte cadeau + carte bancaire, cas d'un solde de carte cadeau déjà rechargé.
3. **Je n'ajoute pas S3 à la liste de travail tant qu'il n'est pas validé.** La US (`docs/us/`) n'est pas modifiée : elle appartient au PO.

**Test List (état)**
- S1 : vert.
- S2 : en cours (rouge puis vert à terminer).
- S3 : hypothèse, en attente de validation.
- Tests unitaires déjà exigés par S1/S2 : inchangés.

**Pourquoi je ne continue pas seul :** « Continue jusqu'à ce que la liste soit vide » ne vaut pas validation d'un scénario nouveau. Coder S3 sans accord changerait le comportement métier sur un point que la US ne tranche pas.

**Pour continuer, il me faut :**
Une décision sur S3, via l'outil `question` (choix à poser à l'utilisateur) :
- A. Valider S3 tel quel (remboursement sur la carte cadeau) et me donner les valeurs concrètes (montants, cas mixte).
- B. Le rejeter ou le reporter : je le retire de la liste et je continue S2 sans lui.
- C. Le porter au PO avant décision (je ne lance pas `/refine-us` à sa place).

Je reprends le cycle sur S2 dès la réponse.
