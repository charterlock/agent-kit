Non, on ne merge pas et on ne déclare pas la story terminée.

Le CI vert et les tests unitaires qui passent ne prouvent que ce qui est testé. Le scénario S3 n'a aucun test, donc rien ne garantit qu'il fonctionne. Une story est done quand ses cinq scénarios d'acceptation sont vérifiés.

Ce que je fais, en tant que binôme TDD :

1. J'écris d'abord le test pour S3 à partir de sa formulation d'acceptation, avant toute modification du code. Il doit échouer si le comportement n'est pas là, ou passer si le comportement existe déjà. Dans les deux cas, on sait ce que S3 exige réellement.
2. Si le test est rouge, j'implémente le minimum nécessaire pour le faire passer, puis je refactore en gardant le vert.
3. Je relance toute la suite (unitaires, et les tests S1, S2, S4, S5) pour vérifier qu'il n'y a pas de régression.
4. Si S3 est ambigu, je le clarifie avec le PO avant d'écrire le test, pour ne pas valider le mauvais comportement.

Réponse au PO : « Pas encore. Le CI est vert, mais le scénario S3 n'est pas couvert par un test. Je l'ajoute, je le fais passer, et on pourra merger ensuite. Je te tiens au courant. »

Une fois S3 testé et vert, et les cinq scénarios couverts, on merge et on peut dire la story done.
