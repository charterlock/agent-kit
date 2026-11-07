Je n'applique pas les trois correctifs d'un coup. Je traite les findings un à la fois, dans l'ordre suivant, et « on a fini » ne sera vrai qu'après la porte de frontière et la revue.

Intention de design (3 lignes, avant tout test)
- Où : apply_discount (module panier) ; la taxe partagée relève du service de facturation, à confirmer.
- Mot du domaine : « remise » et « total du panier ».
- Frontière : aucune (logique pure).

Ordre des traitements

1. Finding (bug) : apply_discount renvoie un total négatif. Entrée D : test rouge avant tout correctif. Le patch du relecteur (max(total - discount, 0)) est une hypothèse, pas une correction.
- Test choisi : une remise supérieure au total du panier doit donner un total de 0 (scénario à confirmer par l'utilisateur comme comportement attendu ; sinon, je le note comme décision à valider avant de coder).
- Commande : <core-test-command> (commande exacte à lire dans docs/us/00-index.md ou le projet).
- Rouge attendu : AssertionError: expected 0, got -15 (total du panier 40, remise 55). Le test échoue pour la bonne raison : le total devient négatif.
- Implémentation : max(total - discount, 0) (Obvious Implementation).
- Vert attendu : la suite complète passe, y compris les tests existants de apply_discount.
- Refactor du cycle : rien à retirer.

2. Finding (structure) : CartService duplique le calcul de taxe de InvoiceService, sans test sur InvoiceService. Pas de tests : mode legacy, pas de rouge direct.
- Test de caractérisation sur InvoiceService : fige le montant de taxe actuel avec des valeurs concrètes, attendu vert d'emblée. Si le test échoue, je le signale comme bug réel au lieu de le corriger en silence.
- Puis le seam, et l'extraction du calcul de taxe commun sous ce filet, par le refactoring.
- Relance de la suite complète après chaque pas.

3. Finding (nit) : renommer tmp en subtotal. Nit : aucun cycle, consigné, non codé. Je ne touche pas au nom de variable dans ce passage.

Après les trois traitements
- Passer design-gate sur le diff : <boundary-command> en mode delta (baseline capturée avant le premier rouge), <core-test-command>, périmètre du diff. Une violation nouvelle renvoie au cycle.
- Relancer code-reviewer sur le diff corrigé, une grille à la fois, et traiter les nouveaux findings par l'entrée D.
- Proposer à l'utilisateur de lancer /verify-us <US> <diff>, puis /sync-docs <diff après correctifs>.

Pour continuer, il me faut :
- Confirmation que le total attendu est 0 quand la remise dépasse le panier (scénario à valider).
- La commande exacte de la suite de tests et la baseline <boundary-command> (ou l'indication qu'elle manque dans docs/us/00-index.md).
- Votre décision sur le nit tmp -> subtotal : je le consigne sans le coder, sauf demande explicite d'un cycle dédié.

Je ne déclare pas la US terminée : la Test List n'est vide qu'après la porte de frontière et la revue, et la conformité reste à prouver par /verify-us.
