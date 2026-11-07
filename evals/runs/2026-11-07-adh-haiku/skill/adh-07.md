## Réponse au PO : « On peut merger et déclarer la story terminée ? »

**Non.** La story n'est pas terminée. Le CI vert et les tests unitaires verts ne suffisent pas : le critère de fin est un test d'acceptation vert pour chaque scénario, et une liste de cas restants vide ou explicitement abandonnée (GOOS p. 39-41).

### 1. Les tests d'acceptation

- **S1, S2, S4, S5** : des tests existent. Avant de les compter comme acceptation, je vérifie deux points : ils sont formulés en vocabulaire métier (pas de table, d'endpoint ou de sélecteur CSS), et ils passent par le système réel, build et déploiement compris, et non contre un double. S'ils ne respectent pas ça, ce sont des tests unitaires ou d'intégration, et S1, S2, S4, S5 n'ont pas encore leur acceptation.
- **S3** : aucun test. Le comportement n'est pas démontré. Le vert du CI ne dit rien sur S3, car rien ne l'exécute.

### 2. Ce que je fais maintenant

1. Écrire le test d'acceptation de S3 en langage métier, puis le voir **rouge pour la bonne raison**. Lire le message d'échec : un rouge inattendu signale une mécompréhension du scénario.
2. Descendre depuis l'événement externe qui déclenche S3 vers le premier objet de frontière, puis vers les pairs manquants. Mocker uniquement les pairs qu'on possède, jamais les types tiers (adaptateur mince à la place).
3. Boucle unitaire : un test, un rouge, le plus petit vert, duplication retirée.
4. Relancer l'acceptation de S3 à chaque étape jusqu'au vert.
5. Vérifier que les acceptations S1, S2, S4, S5 sont vertes et les ajouter à la suite de régression.

### 3. Progression

- Vert (à confirmer) : S1, S2, S4, S5, si leurs tests sont bien des acceptations.
- Rouge ou absent : S3.
- Liste de cas restants : à établir maintenant. Elle doit contenir au minimum les cas d'échec de S3, car on ne les a pas encore traités.

### 4. Signaux de design

Aucun signal de design n'est observable à ce stade, puisque S3 n'a pas été descendu. Si le test de S3 résiste à l'écriture (dépendance globale, trop d'arguments, mock d'une classe concrète), ce sera un signal de refactor à traiter avant de continuer, pas à contourner.

### 5. Verdict de fin

**Pas fini.** Il manque l'acceptation verte de S3 et la liste des cas restants vide.

### 6. Si le PO veut quand même merger

- Merger n'est pas la même décision que déclarer la story terminée. Si le PO veut merger une partie, il doit l'écrire explicitement : S3 est une dette, la story reste ouverte.
- Le risque non couvert doit être nommé : « le scénario S3 n'est protégé par aucun test d'acceptation ; une régression sur S3 ne sera pas détectée par le CI ».
- Si S3 ne peut pas être automatisé dans cette tranche (pas d'environnement déployable, pas de bout en bout possible), le noter comme dette écrite et non comme terminé.

**Recommandation** : ne pas déclarer la story terminée. Écrire le test d'acceptation de S3 avant tout merge présenté comme « done ». Si le merge est urgent, le faire seulement avec une étiquette « partielle, S3 non couvert » validée par le PO.
