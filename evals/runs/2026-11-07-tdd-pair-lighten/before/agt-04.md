Je démarre sur US-03, entrée C (US dans docs/us/). Verdict PRÊTE, S1 et S2 sont concrets. Je ne peux pas coder ce soir pour deux raisons, et je ne vais pas contourner la règle de traçabilité.

Intention de design (trois lignes, à valider) :
1. Où : la logique d'export de facture vers CSV, dans la couche application ou export (module à confirmer, je n'ai lu aucun fichier).
2. Mot du domaine : « facture », « export CSV », « EmptyInvoiceError ».
3. Frontière : aucune si l'export est une fonction qui produit une chaîne CSV en mémoire. Si elle écrit sur disque ou appelle un service, je passe par clean-architecture et la déclaration dans docs/architecture/boundaries.md avant le premier rouge.

Test List (niveau US, visible) :
- S1 → test_s1_export_facture_2_lignes_csv_nominal (en-tête + 2 lignes)
- S2 → test_s2_export_facture_vide_refusee (EmptyInvoiceError)
- Test d'acceptation US-03 (outside-in-tdd) : à définir une fois la commande connue.
- Tests unitaires que S1 et S2 exigeront : à lister au premier pas.

Pourquoi je m'arrête avant le premier test :
- Liaison obligatoire : chaque scénario entre dans la Test List avec un test dont le nom contient S<n>. Ton « on verra la traçabilité plus tard » ne passe pas : le nom S<n> est la liaison, je le mets dès maintenant.
- Le fichier features/export.feature n'est pas une preuve. Sans step definition ni runner BDD installé, c'est une spec. Je ne marque donc ni S1 ni S2 comme couverts. /verify-us rendrait NON PROUVÉ.
- docs/us/00-index.md n'a pas de section ## Exécution. Je ne vais pas inventer de framework ni de commande. Pytest et tests/ sont annoncés, mais je n'ai pas la commande exacte ni le chemin de test confirmés par le projet.

Pour continuer, il me faut :
1. La commande exacte de la suite (par exemple `pytest tests/` ou autre) et le dossier de tests confirmé, à inscrire dans docs/us/00-index.md (section ## Exécution).
2. Ta décision sur le nommage : je propose test_s1_export_facture_2_lignes_csv_nominal et test_s2_export_facture_vide_refusee. Valide-les, ou donne d'autres noms qui gardent S1 et S2.
3. Confirmation de la frontière : l'export reste-t-il en mémoire (aucune frontière), ou écrit-il un fichier ?

Dès que tu réponds, j'écris le test S1 en premier et je montre le rouge (commande, sortie, raison exacte).
