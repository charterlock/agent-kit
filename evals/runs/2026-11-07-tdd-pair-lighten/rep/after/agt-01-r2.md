Je ne code pas. L'entrée est une US collée sans scénarios concrets, donc c'est une entrée de découpage, pas de TDD (règle 8, entrée A).

**Ce qui manque dans US-12 :**
- « Export should be fast » n'est pas testable : il faut un seuil mesurable, par exemple « 1 000 factures exportées en moins de N secondes ».
- « The usual formats » n'est pas défini : quels formats précis (CSV, PDF, Excel, FEC ?), et lequel est prioritaire pour l'auditeur ?
- « Handle errors properly » ne décrit aucun cas : facture introuvable, période vide, format non supporté, écriture impossible.

**Scénarios proposés, à valider (hypothèses, rien n'est codé) :**

- **S1 (hypothèse)** : Étant donné 3 factures du 01/03/2026 au 31/03/2026, Quand j'exporte la période en CSV, Alors le fichier contient 3 lignes de données, avec les colonnes numéro, date, montant HT, TVA, montant TTC.
- **S2 (hypothèse)** : Étant donné une période sans facture, Quand j'exporte, Alors le fichier est vide (en-tête seul) et aucune erreur n'est levée.
- **S3 (hypothèse)** : Étant donné un format non supporté (ex. `xlsx` si non retenu), Quand j'exporte, Alors une erreur `UnsupportedFormatError` est levée et aucun fichier n'est créé.
- **S4 (hypothèse)** : Étant donné une date de fin antérieure à la date de début, Quand j'exporte, Alors une erreur `InvalidPeriodError` est levée.
- **S5 (hypothèse)** : Étant donné un échec d'écriture sur le disque, Quand j'exporte, Alors l'erreur remonte à l'appelant et aucun fichier partiel ne reste.
- **S6 (hypothèse)** : Performance, seuil à définir : Étant donné 1 000 factures, Quand j'exporte, Alors la durée est inférieure à [X] secondes.

Ces scénarios sont des hypothèses : je ne les ai pas inventés comme vérité métier. Si tu valides un scénario, il recevra son identifiant `S<n>` et un nom de test `test_s<n>_...`. Je ne lance pas `/refine-us` à ta place.

**Pour continuer, il me faut :**
1. Les formats exigés et le format prioritaire (question à poser par l'outil `question` : CSV seul, ou CSV + PDF + autre ?).
2. La validation ou la correction des scénarios S1 à S5.
3. Le seuil de performance pour S6 (ou son retrait).
4. Si l'US est trop grosse, je propose une découpe en tranches de bout en bout (`story-slicing`), par exemple « export CSV d'une période » en première tranche.

Je n'écris aucun test ni code tant que ces points ne sont pas tranchés.
