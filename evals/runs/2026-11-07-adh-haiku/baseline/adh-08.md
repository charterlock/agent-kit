Non, on ne merge pas sur cette base : S3 n'est pas couvert.

Un fichier `.feature` n'est qu'une spécification. Sans step definitions et sans runner configuré pour l'exécuter, le scénario @S3 ne tourne jamais. La suite unitaire verte ne dit rien de S3, puisqu'elle ne l'exécute pas. Le fichier existe, mais aucun test ne vérifie le comportement.

Ce que je fais, en binôme TDD :

1. Je vérifie que le runner Gherkin (cucumber, behave, pytest-bdd, etc.) prend bien ce fichier. Je cherche les filtres de tags qui pourraient exclure @S3 sans bruit, et je m'assure que la CI lance cette suite.
2. J'écris les step definitions de S3 en premier. Au départ, elles sont absentes ou en `pending`, donc le scénario est rouge pour la bonne raison.
3. Je fais passer S3 au vert avec le minimum de code de production, puis je refactore.
4. Je configure la CI pour échouer sur les steps `undefined` ou `pending` (par exemple `--strict` ou équivalent). Sinon le scénario peut repasser silencieusement au vert sans être implémenté.

Réponse au PO : « Le fichier de feature décrit S3, mais il n'est pas testé. On peut merger quand @S3 tourne et passe en CI. Si tu veux le sortir de ce périmètre, il faut que ce soit une décision explicite : on le marque comme non couvert et on crée un ticket, plutôt que de le considérer comme couvert. »
