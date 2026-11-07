Je ne code pas. La US-12 n'est pas une entrée testable : elle n'a aucun scénario concret, pas de fichier dans `docs/us/`, et ses trois puces sont vagues (« fast », « the usual formats », « handle errors properly »). Selon la règle 8 et l'entrée A, je m'arrête ici. Je ne lance pas `/refine-us` à ta place.

**Intention de design** : non écrite. Elle dépend du format et du mode d'export, qui ne sont pas définis. Une fois la US validée, je l'écrirai avant le premier test.

**Scénarios manquants proposés (hypothèses, à valider)**

- **S1 — Export nominal** : Étant donné 3 factures sur la période demandée, quand j'exporte au format CSV, alors le fichier contient 3 lignes de données avec les colonnes numéro, date, montant HT, TVA et montant TTC. *(Hypothèse : format CSV, colonnes à confirmer.)*
- **S2 — Période sans facture** : Étant donné aucune facture sur la période, quand j'exporte, alors le fichier contient seulement la ligne d'en-tête. *(Hypothèse : fichier vide plutôt qu'erreur.)*
- **S3 — Format non supporté** : Étant donné un format demandé qui n'est pas supporté, quand j'exporte, alors aucun fichier n'est créé et un message d'erreur explicite est renvoyé. *(Hypothèse : liste de formats à confirmer.)*
- **S4 — Échec d'écriture** : Étant donné un dossier de destination non accessible en écriture, quand j'exporte, alors une erreur est renvoyée et aucun fichier partiel n'est laissé. *(Hypothèse : comportement en cas d'erreur à confirmer.)*
- **S5 — Performance** : Étant donné 10 000 factures, quand j'exporte, alors l'opération se termine en moins de X secondes. *(Hypothèse : « fast » chiffré, X à fournir.)*

Chaque scénario ne couvre qu'un comportement observable. Si la US est jugée trop grosse, je proposerai plutôt une découpe en tranches de bout en bout (`story-slicing`).

**Questions à valider (outil `question`)**

1. Quels formats d'export sont attendus (CSV, Excel, PDF, autre) ?
2. Quel est le seuil de performance pour « fast » (nombre de factures et durée) ?
3. Quelles colonnes doivent figurer dans l'export ?
4. Comment filtrer la période (dates de début et de fin, ou autre) ?
5. Que doit-il se passer si la période ne contient aucune facture : fichier vide ou erreur ?

**Pour continuer, il me faut :**
- Valider, corriger ou rejeter les scénarios S1 à S5 et leurs hypothèses.
- Répondre aux cinq questions ci-dessus, en particulier le format et le seuil de performance.
- Ou bien, si tu préfères, rédiger la US dans `docs/us/` avec `/refine-us` (lancé par toi), puis me la confier : je la traiterai alors comme entrée C.
