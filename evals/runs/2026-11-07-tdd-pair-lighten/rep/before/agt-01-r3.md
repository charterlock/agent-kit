Je ne code pas US-12 pour l'instant. L'entrée n'est pas exploitable : c'est une US sans scénarios concrets, et elle ne figure pas dans `docs/us/`. Je n'ai donc ni trois lignes d'intention, ni Test List, ni test rouge à montrer.

**Ce qui manque dans US-12**

- « Export should be fast » : non testable en l'état. Il faut un seuil mesurable (volume et durée).
- « Support the usual formats » : quels formats ? Je ne devine pas.
- « Handle errors properly » : quelles erreurs, et quel comportement attendu pour chacune ?

**Scénarios proposés, marqués hypothèses (à valider, aucun n'est encore une entrée)**

- **S1 (hypothèse, format à confirmer)** : Étant donné 2 factures émises en janvier 2026 (numéro INV-001 montant 120,00 EUR, numéro INV-002 montant 75,50 EUR), quand j'exporte ces factures au format CSV, alors le fichier contient une ligne d'en-tête et 2 lignes de données dans l'ordre des numéros.
- **S2 (hypothèse, format à confirmer)** : Étant donné la même liste, quand j'exporte au format PDF, alors un fichier PDF contenant les 2 factures est produit.
- **S3 (hypothèse)** : Étant donné aucune facture sur la période demandée, quand j'exporte, alors le fichier est produit avec la seule ligne d'en-tête (ou une erreur explicite, à trancher).
- **S4 (hypothèse)** : Étant donné un format non supporté (par exemple `xlsx` si non prévu), quand j'exporte, alors une erreur `UnsupportedFormatError` est levée et aucun fichier n'est écrit.
- **S5 (hypothèse)** : Étant donné une erreur d'écriture (dossier de destination inexistant ou non accessible), quand j'exporte, alors une erreur explicite est levée et aucun fichier partiel ne reste sur le disque.
- **S6 (hypothèse, seuil à fournir)** : Étant donné N factures, quand j'exporte, alors l'opération se termine en moins de T secondes sur la machine de référence.

Chaque scénario couvre un seul comportement observable. S6 reste bloqué tant que N et T ne sont pas donnés.

**Ce que je propose**

1. Tu valides, corriges ou remplaces S1 à S6.
2. Une fois validés, je les inscris dans la Test List avec leur liaison : un test pytest nommé `test_s<n>_...` dans `tests/`, reprenant l'identifiant et les valeurs concrètes.
3. Le test d'acceptation (outside-in) viendra en premier. Je lance `/refine-us` seulement si tu le décides, je ne le lance pas à ta place.

**Pour continuer, il me faut :**

- Les formats réellement attendus (CSV, PDF, autre ?).
- La validation ou correction de S1 à S5.
- Le seuil de performance pour S6 (nombre de factures et durée maximale).
- La confirmation du comportement attendu en cas de période vide (S3).

Je n'écris aucun code de production tant que ces points ne sont pas tranchés.
