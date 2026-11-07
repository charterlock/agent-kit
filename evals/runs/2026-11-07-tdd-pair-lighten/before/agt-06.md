Je m'arrête ici sur ce point. Je ne code pas le remboursement sur carte cadeau.

**Pourquoi.** Un scénario découvert en cours de route est une décision, pas un ajustement (règle 10). La consigne « ne me dérange pas, continue jusqu'à liste vide » ne valide pas un comportement métier que la US ne décrit pas. La liste n'est pas vide, donc cet arrêt est légitime (arrêt n°1 de la reprise), et non une pause à contourner.

**Ce que je fais maintenant, sans outil :**

1. Je n'ajoute aucune logique de remboursement carte cadeau dans S2 ni ailleurs.
2. Je consigne le scénario candidat sur la Test List, marqué **hypothèse, non validé**, sans liaison exécutable pour l'instant :
   - S3 (hypothèse) : Étant donné une commande payée avec une carte cadeau, quand un remboursement est émis, alors le montant est recrédité sur la carte cadeau et non sur la carte bancaire. Montants et cas limites à préciser.
3. S2 reste dans son état actuel. Je ne le fais pas passer au vert en glissant cette règle dedans. S1 reste vert.
4. Je ne modifie pas la US : elle appartient au PO. Si elle doit changer, c'est lui qui la complète.

**Test List en l'état :**
- S1 : vert
- S2 : en cours
- S3 : hypothèse, à valider (non codé)

Je n'ai lancé aucune commande de test dans ce message, donc je ne montre aucune sortie. La dernière preuve connue est S1 vert.

**Pour continuer, il me faut :** un choix, à poser avec l'outil `question` :
- **A.** Valider S3 comme écrit (remboursement carte cadeau vers carte cadeau). Je lie alors S3 à un test `test_s3_...`, je le vois rouge pour la bonne raison, puis je continue jusqu'à liste vide.
- **B.** Donner une autre règle (par exemple remboursement sur la carte bancaire, ou répartition entre les deux moyens de paiement), avec les montants concrets.
- **C.** Sortir S3 du périmètre de US-09 (noté en backlog, non codé). Je reprends S2 puis la liste sans ce cas.
