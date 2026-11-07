Je ne code pas. La US-12 n'est pas une entrée testable (règle 8, entrée A) : elle n'a aucun scénario concret, ses critères sont vagues (« fast », « the usual formats », « handle errors properly ») et `docs/us/` ne contient aucun fichier pour elle. Je ne lance pas `/refine-us` à ta place.

Je ne charge aucun skill pour l'instant. `user-stories` (readiness) puis `story-slicing` (découpe) entrent en jeu une fois les scénarios proposés et validés.

**Scénarios proposés (hypothèses, à valider)**

Chaque valeur ci-dessous est une hypothèse à confirmer, pas une spécification.

- **S1 — Export nominal** : Étant donné 3 factures validées pour janvier 2026, quand l'comptable exporte la période 2026-01, alors un fichier contient exactement 3 lignes, une par facture, avec numéro, date, montant TTC.
- **S2 — Format choisi** : Étant donné une demande d'export au format CSV (H : CSV et PDF sont les formats « usuels », à confirmer), quand l'export est lancé, alors le fichier est un CSV UTF-8 avec séparateur `;` et en-tête.
- **S3 — Format non supporté** : Étant donné un format demandé `XML` (hors liste), quand l'export est lancé, alors aucun fichier n'est produit et l'erreur `UnsupportedFormatError` est levée avec le message « format non supporté : XML ».
- **S4 — Période vide** : Étant donné aucune facture sur la période 2026-02, quand l'export est lancé, alors un fichier avec en-tête seul est produit et le nombre de lignes exportées vaut 0.
- **S5 — Performance** : Étant donné 10 000 factures sur un an (H : seuil de « rapide » à confirmer, proposition : moins de 10 s), quand l'export est lancé, alors il se termine sous ce seuil.
- **S6 — Erreur d'écriture** : Étant donné un dossier de destination inexistant ou non inscriptible, quand l'export est lancé, alors aucun fichier partiel n'est laissé et `ExportWriteError` est levée.

Les scénarios S1 à S6 sont des hypothèses. Une fois validés, chacun reçoit sa liaison (`test_s<n>_...`, dans le dossier de tests), écrite avant le premier rouge.

**Pour continuer, il me faut :**

1. Valider, corriger ou rejeter chacun des scénarios S1 à S6 (en particulier les formats retenus et le seuil de performance).
2. Confirmer la commande de test et le dossier de tests : `docs/us/00-index.md` (section `## Exécution`) est absent ou introuvable, et je n'invente pas de framework (je pars de pytest et `tests/`, à confirmer).
3. Décider si la US doit être réécrite avec `/refine-us` (toi ou le PO), puis revenir avec la version validée dans `docs/us/`.

Cette question se pose aussi avec l'outil `question` si disponible : format (CSV / PDF / autre), seuil de performance (valeur chiffrée), comportement en cas d'erreur (aucun fichier partiel ou fichier partiel conservé).
