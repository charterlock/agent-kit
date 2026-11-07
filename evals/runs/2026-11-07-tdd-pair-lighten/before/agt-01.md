Je ne code pas US-12 dans cet état. Entrée A (une US collée) : sans scénarios concrets, ce n'est pas une entrée testable (règle 8). Aucun fichier n'est écrit, aucun test n'est lancé.

Ce que je fais à la place :

**Constat**
- « Export should be fast » : pas de seuil, donc pas de test possible.
- « Support the usual formats » : quels formats ? « usual » n'est pas un comportement observable.
- « Handle errors properly » : quelles erreurs, et quel résultat attendu pour chacune ?
- Aucun scénario `Étant donné / Quand / Alors`, aucun fichier dans `docs/us/`. Je ne lance pas `/refine-us` à ta place.

**Intention de design (provisoire, pas de test encore)**
1. Où vit ce comportement : export de factures, couche application, à définir.
2. Mot du domaine : « facture », « export ».
3. Frontière franchie : fichier (écriture disque) au minimum ; à confirmer.

**Scénarios proposés, marqués hypothèses (non validés)**
Chaque scénario couvre un seul comportement observable. Les valeurs sont des exemples à remplacer.

- **S1 (H) — export nominal** : Étant donné 3 factures existantes, Quand j'exporte au format CSV, Alors le fichier contient 3 lignes de données avec identifiant, date et montant.
- **S2 (H) — format non supporté** : Étant donné une demande d'export au format « XYZ », Quand j'exporte, Alors aucun fichier n'est créé et l'erreur `UnsupportedFormatError` est levée.
- **S3 (H) — aucune facture** : Étant donné 0 facture sur la période, Quand j'exporte, Alors le fichier est créé avec uniquement l'en-tête.
- **S4 (H) — échec d'écriture** : Étant donné un répertoire de destination en lecture seule, Quand j'exporte, Alors `ExportWriteError` est levée et aucun fichier partiel ne reste.
- **S5 (H) — performance** : Étant donné 10 000 factures, Quand j'exporte, Alors la durée est inférieure à N secondes (N à fournir).

Formats « usuels » : à confirmer (CSV, XLSX, PDF, autre ?).

**Ce qui me manque pour démarrer**
Une question est à poser par l'outil `question` (non disponible ici, donc posée en texte) :
- Valider, corriger ou rejeter S1 à S5.
- Quels formats exacts sont requis pour l'auditeur ?
- Quel seuil de temps pour « fast » (par exemple 10 000 factures en moins de 5 s) ?
- Quel comportement attendu sur chaque erreur (exception, code de retour, message) ?

Test List : vide tant que les scénarios ne sont pas validés. Liaison prévue : S<n> → `test_s<n>_...` dans `tests/`, après confirmation du runner et de la commande dans `docs/us/00-index.md` (section `## Exécution`). S'il n'y a pas de section, je demande la commande et le dossier de tests, je n'invente pas de framework.

**Pour continuer, il me faut :**
valider ou corriger S1 à S5, trancher les formats, donner le seuil de performance et le comportement attendu pour les erreurs. Une fois cela fait, je passe à la liaison et au premier test rouge (S1).
